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
    return audio, toks, edges


def syllables(toks, edges):
    """[(onset_start, vowel_start, vowel_end, coda_end)] in samples, one per vowel group"""
    v = [i for i, t in enumerate(toks) if t in VOWELS or (t == 'ː' and i > 0 and toks[i - 1] in VOWELS)]
    groups = []
    for i in v:
        if groups and groups[-1][-1] == i - 1:
            groups[-1].append(i)
        else:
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


def sing_line(text, notes, voice='af_heart', speed=0.9, bpm=124.0, seed=0, vib=1.0, glide=0.06, bright=0.0):
    """notes: [(start_beat, dur_beats, midi)] one per syllable; returns (audio at SR, start offset in seconds)"""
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
