#!/usr/bin/env python3
"""A voice that sings, made locally from a voice that speaks.

Kokoro-82M (open weights, CPU) speaks a lyric line and reports how long it held each phoneme. The line is split into
syllables at its vowels; WORLD (pyworld) takes the speech apart into pitch, spectral envelope (the shape of the mouth)
and aperiodicity (the breath), and puts it back together on the melody: each syllable's consonants land just before
its note, its vowel is stretched to the note's length, and the pitch is the note's, with a glide in and vibrato on long
notes. Speech-to-singing conversion; no singing model, no samples, nothing downloaded but the speaking voice.
"""
import os, sys, types, functools
import numpy as np
os.environ.setdefault('ESPEAK_DATA_PATH', '/usr/local/lib/python3.13/site-packages/espeakng_loader/espeak-ng-data')
sys.modules.setdefault('spacy', types.ModuleType('spacy'))          # kokoro's English front end wants spaCy; we give it phonemes
import espeakng_loader
from phonemizer.backend.espeak.wrapper import EspeakWrapper
EspeakWrapper.set_library(espeakng_loader.get_library_path()); EspeakWrapper.set_data_path(espeakng_loader.get_data_path())
import torch, pyworld as pw
from misaki import espeak as _esp
from scipy import signal

SR = 24000
FP = 5.0                                        # WORLD frame period (ms)
CONS_GAIN = 1.7                                 # consonants forward, as a pop vocal is mixed (+4.6 dB)
OBSTRUENTS = set('ptkbdgfθsʃʧʤhç')       # not v ð z ʒ: voiced fricatives carry pitch, so they are sung
VOWELS = set('aeiouæɑɐɒɔəɛɜɪʊʌɚɝᵻᵊAIOWY')
_G2P = None; _MODEL = None; _PACKS = {}


def g2p(text):
    global _G2P
    if _G2P is None:
        _G2P = _esp.EspeakG2P(language='en-us')
    return _G2P(text)[0] if isinstance(_G2P(text), tuple) else _G2P(text)


def model():
    global _MODEL
    if _MODEL is None:
        from kokoro.model import KModel
        _MODEL = KModel().eval()
    return _MODEL


def pack(voice):
    if voice not in _PACKS:
        from huggingface_hub import hf_hub_download
        _PACKS[voice] = torch.load(hf_hub_download('hexgrad/Kokoro-82M', f'voices/{voice}.pt'), weights_only=True)
    return _PACKS[voice]


@functools.lru_cache(maxsize=None)
def speak(phon, voice='af_heart', speed=0.9):
    """speech audio and each phoneme's span in samples"""
    m = model(); ps = pack(voice)
    with torch.no_grad():
        out = m(phon, ps[len(phon) - 1], speed, return_output=True)
    audio = out.audio.numpy().astype(np.float64); dur = out.pred_dur.numpy().astype(int)
    hop = len(audio) / dur.sum()
    toks = ['^'] + [c for c in phon if c in m.vocab] + ['$']   # pred_dur includes the start and end pads
    assert len(toks) == len(dur), (len(toks), len(dur))
    edges = np.r_[0, np.cumsum(dur)] * hop
    # the voice starts ~45 ms before the predicted end of the start pad, so every edge sits late by that much; a line-initial
    # "I" lost the first half of its diphthong and was heard as "you" (sung WER 0.114 -> 0.079 on 22 lines when corrected)
    env = np.sqrt(np.convolve(audio ** 2, np.ones(240) / 240, 'same')); on = np.nonzero(env > 0.05 * env.max())[0][0]
    edges[1:-1] = np.maximum(edges[1:-1] + min(0.0, on - edges[1]), 0)
    return audio, toks, edges


def syllables(toks, edges):
    """[(onset_start, vowel_start, vowel_end, coda_end)] in samples, one per vowel group"""
    v = [i for i, t in enumerate(toks) if t in VOWELS or (t == 'ː' and i > 0 and toks[i - 1] in VOWELS)]
    groups = []
    for i in v:
        if groups and groups[-1][-1] == i - 1 and (toks[i] == 'ː' or (toks[i] == 'ə' and toks[i - 1] == 'ː')):
            groups[-1].append(i)          # a length mark belongs to its vowel, and so does a schwa after a long vowel (real);
        else:                             # otherwise two vowels side by side are two syllables (go-ing, high-er)
            groups.append([i])
    syl = []
    for g_i, g in enumerate(groups):
        prev_end = groups[g_i - 1][-1] + 1 if g_i else 1
        nxt = groups[g_i + 1][0] if g_i + 1 < len(groups) else len(toks) - 1
        cons_before = [i for i in range(prev_end, g[0]) if toks[i] not in ' ,.!?ˈˌ']
        cons_after = [i for i in range(g[-1] + 1, nxt) if toks[i] not in ' ,.!?ˈˌ']
        if g_i + 1 < len(groups):                    # between two vowels: last consonant goes forward, rest stay as coda
            coda = cons_after[:-1] if len(cons_after) > 1 else []
        else:
            coda = cons_after
        on0 = edges[cons_before[0]] if (cons_before and g_i == 0) else None
        syl.append([g[0], g[-1] + 1, coda[-1] + 1 if coda else g[-1] + 1])
    out = []
    for k, (v0, v1, c1) in enumerate(syl):
        start = edges[1] if k == 0 else edges[syl[k - 1][2]]
        out.append((start, edges[v0], edges[v1], edges[c1]))
    return out


def sing_line(text, notes, voice='af_heart', speed=0.9, bpm=124.0, seed=0, vib=1.0, glide=0.06, bright=0.0, speech=None):
    """notes: [(start_beat, dur_beats, midi)] one per syllable; returns (audio at SR, start offset in seconds).
    speech=midi: rap. The syllables still land on the notes' times, but the pitch is the speaking voice's own contour,
    transposed so its median sits at that midi note (a sung pitch on every syllable of a fast line turns it to mush)."""
    rng = np.random.default_rng(seed)
    phon = g2p(text)
    audio, toks, edges = speak(phon, voice, speed)
    syl = syllables(toks, edges)
    assert len(syl) == len(notes), f'{text!r}: {len(syl)} syllables, {len(notes)} notes ({phon})'
    f0, sp, ap = _analyse(voice, phon, speed)
    beat = 60.0 / bpm
    fr = lambda s: s / SR * 1000 / FP                           # samples -> source frame
    t0 = notes[0][0] * beat - (syl[0][1] - syl[0][0]) / SR - 0.02
    T = notes[-1][0] * beat + notes[-1][1] * beat + 0.4 - t0
    nT = int(T * 1000 / FP)
    src = np.zeros(nT); tgt_f0 = np.zeros(nT); voiced = np.zeros(nT, bool)
    # build the warp: for each syllable, onset consonants at natural speed ending at the note, vowel stretched, coda at natural speed
    knots_t, knots_s = [], []
    for k, ((a, v0, v1, c1), (nb, nd, mid)) in enumerate(zip(syl, notes)):
        ns = nb * beat - t0; ne = (nb + nd) * beat - t0
        if k + 1 < len(notes):
            ne = min(ne, notes[k + 1][0] * beat - t0 - (syl[k + 1][1] - syl[k + 1][0]) / SR)
        cod = (c1 - v1) / SR
        ons = (v0 - a) / SR
        vlen = (v1 - v0) / SR
        ve = max(ns + 0.04, ne - cod)
        # keep 30% of the vowel's natural length at each end (transitions), stretch the middle
        edge = min(0.3 * vlen, 0.05)
        knots_t += [ns - ons, ns, ns + edge, ve - edge, ve, ve + cod]
        knots_s += [a, v0, v0 + edge * SR, v1 - edge * SR, v1, c1]
    knots_t = np.array(knots_t); knots_s = np.array(knots_s)
    order = np.argsort(knots_t, kind='stable'); knots_t = np.maximum.accumulate(knots_t[order]); knots_s = knots_s[order]
    tt = np.arange(nT) * FP / 1000
    srcf = np.interp(tt, knots_t, fr(knots_s), left=-1, right=-1)
    inside = srcf >= 0
    srcf = np.clip(srcf, 0, len(f0) - 1)
    # pitch: each note from its vowel start, a glide from the previous note, vibrato that grows on long notes
    for k, (nb, nd, mid) in enumerate(notes):
        ns = nb * beat - t0 - 0.03
        ne = (notes[k + 1][0] * beat - t0 - 0.03) if k + 1 < len(notes) else T
        m = (tt >= ns) & (tt < ne)
        hz = 440 * 2 ** ((mid - 69) / 12)
        tl = tt[m] - ns
        prev = 440 * 2 ** ((notes[k - 1][2] - 69) / 12) if k else hz
        g = np.exp(-tl / glide) if k else 0 * tl
        cents = 1200 * np.log2(prev / hz) * g
        vdepth = vib * 28 * np.clip((tl - 0.28) / 0.35, 0, 1)
        cents = cents + vdepth * np.sin(2 * np.pi * (5.3 + 0.3 * rng.random()) * tl)
        tgt_f0[m] = hz * 2 ** (cents / 1200)
    drift = signal.lfilter([0.02], [1, -0.98], rng.normal(0, 1, nT)) * 6     # a few cents of slow wander
    tgt_f0 *= 2 ** (drift / 1200)
    i0 = np.floor(srcf).astype(int); i1 = np.minimum(i0 + 1, len(f0) - 1); w = (srcf - i0)[:, None]
    SP = sp[i0] * (1 - w) + sp[i1] * w; AP = ap[i0] * (1 - w) + ap[i1] * w
    voiced = (f0[np.rint(srcf).astype(int)] > 0) & inside
    # sustained vowels are voiced even where the speech whispered them off at the end of a word
    if speech is not None:
        sf0 = np.interp(srcf, np.arange(len(f0)), np.where(f0 > 0, f0, np.nan))
        sf0 = np.where(np.isfinite(sf0), sf0, 0.0); vv = voiced & (sf0 > 0)
        k = 440 * 2 ** ((speech - 69) / 12) / np.median(sf0[vv]) if vv.any() else 1.0
        tgt_f0 = sf0 * k; voiced = vv
    F0 = np.where(voiced, tgt_f0, 0.0)
    SP[~inside] = SP.min(); AP[~inside] = 1.0
    if bright:
        fq = np.linspace(0, SR / 2, SP.shape[1]); SP = SP * (1 + bright * np.clip((fq - 2000) / 3000, 0, 1)) ** 2
    y = pw.synthesize(np.ascontiguousarray(F0), np.ascontiguousarray(SP), np.ascontiguousarray(AP), SR, FP)
    # crisp consonants: where the source is unvoiced (p t k s f th sh ch), play the ORIGINAL speech there, which the warp copies
    # at natural speed anyway; the resynthesis smears plosive bursts ("play" was heard as "lay", "tell" as "help")
    ts = np.arange(len(y)) / SR
    smap = np.interp(ts, knots_t, knots_s, left=-1, right=-1)
    fi = np.clip(np.rint(smap / SR * 1000 / FP).astype(int), 0, len(f0) - 1)
    obs = np.zeros(len(audio), bool)                              # every obstruent by its phoneme, plus anything unvoiced
    for i, tk in enumerate(toks):
        if tk in OBSTRUENTS:
            obs[int(edges[i]):int(edges[i + 1])] = True
    unv = (smap >= 0) & ((f0[fi] == 0) | obs[np.clip(np.rint(smap).astype(int), 0, len(audio) - 1)])
    slope = np.gradient(smap) if len(smap) > 1 else np.ones(1)
    unv &= np.abs(slope - 1) < 0.05                              # only where the warp is a copy
    w = signal.lfilter([0.02], [1, -0.98], unv.astype(float)); w = np.minimum(1, w[::-1]); w = signal.lfilter([0.02], [1, -0.98], w)[::-1]
    w = np.clip(w * 1.2, 0, 1)
    orig = audio[np.clip(np.rint(smap).astype(int), 0, len(audio) - 1)]
    y = y * (1 - w) + orig * w * CONS_GAIN
    return y, t0


@functools.lru_cache(maxsize=None)
def _analyse(voice, phon, speed):
    audio, _, _ = speak(phon, voice, speed)
    x = np.ascontiguousarray(audio)
    f0, t = pw.harvest(x, SR, f0_floor=70, f0_ceil=600, frame_period=FP)
    sp = pw.cheaptrick(x, f0, t, SR); ap = pw.d4c(x, f0, t, SR)
    return f0, sp, ap


# ---------------------------------------------------------------- a voice that does not stop (added for "I Don't Need Air")
VOWEL_WORDS = {'a': 'ah', 'e': 'air', 'i': 'ee', 'o': 'oh', 'u': 'oo'}


def count(text, voice='af_heart', speed=0.9):
    """how many sung syllables sing_line will want for this text"""
    phon = g2p(text); audio, toks, edges = speak(phon, voice, speed)
    return len(syllables(toks, edges))


@functools.lru_cache(maxsize=None)
def vowel(voice, key):
    """the mouth shape of one vowel: mean log spectral envelope and aperiodicity over the steady middle of the spoken vowel"""
    phon = g2p(VOWEL_WORDS[key]); audio, toks, edges = speak(phon, voice, 0.8)
    f0, sp, ap = _analyse(voice, phon, 0.8)
    v = np.nonzero(f0 > 0)[0]                          # the voiced stretch (the phoneme edges drift on a one-word utterance)
    i0, i1 = v[0], v[-1] + 1
    keep = {'e': 0.45, 'o': 0.5}.get(key, 1.0)        # air ends in r, oh glides to u: keep the front of them
    i1 = i0 + max(4, int((i1 - i0) * keep))
    lo, hi = i0 + (i1 - i0) // 4, i0 + (i1 - i0) * 3 // 4
    return np.log(sp[lo:hi] + 1e-12).mean(0), ap[lo:hi].mean(0)


def hold(segs, voice='af_heart', bpm=128.0, seed=0, vib=1.0, glide=0.07, morph=0.12, fade_in=0.015, fade_out=0.04):
    """one unbroken sung tone: segs = [(start_beat, dur_beats, midi, vowel_key)], legato and contiguous.
    The pitch glides between notes and the mouth moves between vowels, and it never stops for breath.
    Returns audio at SR starting at segs[0]'s start."""
    rng = np.random.default_rng(seed); beat = 60.0 / bpm
    b0 = segs[0][0]; T = (segs[-1][0] + segs[-1][1] - b0) * beat
    nT = int(T * 1000 / FP) + 1; tt = np.arange(nT) * FP / 1000
    cents = np.zeros(nT); hz = np.zeros(nT); LSP = None; AP = None
    tgt_l = []; tgt_a = []
    for k, (sb, db, mid, vk) in enumerate(segs):
        s = (sb - b0) * beat; e = (sb + db - b0) * beat
        m = (tt >= s) & (tt < e) if k + 1 < len(segs) else (tt >= s)
        hz[m] = 440 * 2 ** ((mid - 69) / 12)
        l, a = vowel(voice, vk); tgt_l.append((m, l)); tgt_a.append((m, a))
    LSP = np.zeros((nT, tgt_l[0][1].size)); AP = np.zeros((nT, tgt_a[0][1].size))
    for (m, l), (_, a) in zip(tgt_l, tgt_a):
        LSP[m] = l; AP[m] = a
    # portamento on the pitch and on the mouth: one-pole smoothing in log-frequency and log-spectrum
    lf = np.log(hz); al = np.exp(-FP / 1000 / glide); am = np.exp(-FP / 1000 / morph)
    lf = signal.lfilter([1 - al], [1, -al], lf - lf[0]) + lf[0]
    LSP = signal.lfilter([1 - am], [1, -am], LSP - LSP[0], axis=0) + LSP[0]
    AP = signal.lfilter([1 - am], [1, -am], AP - AP[0], axis=0) + AP[0]
    # vibrato: continuous phase, depth rising on each held note, slow rate wander; a little drift
    onset = np.zeros(nT)
    for sb, db, mid, vk in segs:
        s = (sb - b0) * beat; onset[tt >= s] = s
    depth = vib * 30 * np.clip((tt - onset - 0.25) / 0.5, 0, 1)
    rate = 5.2 + 0.4 * signal.lfilter([0.002], [1, -0.998], rng.normal(0, 1, nT)) * 20
    vibr = depth * np.sin(2 * np.pi * np.cumsum(rate) * FP / 1000)
    drift = signal.lfilter([0.02], [1, -0.98], rng.normal(0, 1, nT)) * 5
    F0 = np.exp(lf) * 2 ** ((vibr + drift) / 1200)
    SP = np.exp(LSP)
    y = pw.synthesize(np.ascontiguousarray(F0), np.ascontiguousarray(SP), np.ascontiguousarray(np.clip(AP, 0, 1)), SR, FP)
    n = len(y); t = np.arange(n) / SR
    y *= np.clip(t / max(fade_in, 1e-3), 0, 1) * np.clip((T - t) / max(fade_out, 1e-3), 0, 1)
    return y
