#!/usr/bin/env python3
"""Out of the Noise - the eighth single. A song that evolves out of static while you listen.

Every sound in the first minute is the best individual of a real population at that generation (video/noise/evolve.py): drums,
bass, chords, a riff and a babbling voice, each with a PURITY gene that crossfades its notes from band-passed noise to a clean
instrument. They converge one by one on a target I wrote and hid. The voice's syllables condense into "out of the noise / I found
my voice", and on the generation it matches the chorus drops (the hit, produced). Then the target is deleted: a population of riffs
is selected for "sounds like a hook" times "unlike the hook I wrote", and the last chorus is sung on what it found. Then selection
switches OFF: the same genomes mutate with nothing choosing, and everything goes back to noise. Cut.
120 bpm, A minor (Am F C G). Run: python3 video/noise/evolve.py && python3 video/noise/noise.py -> out/noise/out-of-the-noise.wav
"""
import os, sys, json, importlib.util
import numpy as np
from scipy import signal
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, 'video', 'playback')); sys.path.insert(0, HERE)
import sing
import evolve as EV
_spec = importlib.util.spec_from_file_location('pb', os.path.join(ROOT, 'video', 'playback', 'song.py'))
pb = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(pb)

OUT = os.path.join(ROOT, 'out', 'noise'); NAME = 'out-of-the-noise'
SR = pb.SR; BPM = 120.0; BEAT = 60 / BPM; BAR = 4 * BEAT; S16 = BEAT / 4; S8 = BEAT / 2
FORM = [('evolve', 32), ('found', 1), ('chorus1', 8), ('drop1', 8), ('search', 12), ('found2', 1), ('chorus2', 8), ('drop2', 8),
        ('dissolve', 4)]
START = {}; _b = 0
for _n, _l in FORM:
    START[_n] = _b; _b += _l
NBARS = _b; TOTAL = NBARS * BAR + 2.0
SCHED = {'drums': (0, 12), 'chords': (4, 18), 'bass': (4, 20), 'riff': (8, 26), 'voice': (12, 31)}   # (first bar, bar it converges)
SC = [0, 2, 4, 5, 7, 9, 11]
rng = np.random.default_rng(8)
tt = pb.tt; add = pb.add; duck = pb.duck


def kind(sec):
    return ''.join(c for c in sec if not c.isdigit())


def bt(sec, bar=0, beat=0.0):
    return (START[sec] + bar) * BAR + beat * BEAT


def diat(m, k):
    pc = m % 12; o = m - pc; i = min(range(7), key=lambda j: abs(SC[j] - pc)); j = i + k
    return o + SC[j % 7] + 12 * (j // 7)


def triad(d):
    base = 60 + SC[d]
    if base > 64:
        base -= 12
    return [base, diat(base, 2), diat(base, 4)], (base % 12) + 36 + (12 if (base % 12) + 36 < 40 else 0)


# ---------------------------------------------------------------- which genome plays when
E = None


def load():
    global E
    E = json.load(open(f'{OUT}/evolution.json'))


def gen_at(layer, bar):
    """the generation a layer is heard at, on this bar of the evolve section (None before it enters)"""
    b0, b1 = SCHED[layer]; G = len(E[layer]) - 1
    if bar < b0:
        return None
    x = min(1.0, (bar - b0) / (b1 - b0))
    return int(round(G * x ** 1.5))


def genome(layer, bar):
    g = gen_at(layer, bar)
    return None if g is None else E[layer][g]['best']


B_FINAL = None


def search_gens():
    """phase B: six phrases, sampled from generation 0 to the first generation that reaches the final best"""
    H = E['search']; last = next(i for i, h in enumerate(H) if h['best'] == H[-1]['best'])
    return [int(round(last * i / 5)) for i in range(6)]


def found_riff():
    return E['search'][-1]['best']


# ---------------------------------------------------------------- sounds, and noise versions of them
def env_of(y):
    a = np.abs(y if y.ndim == 1 else y.max(1)); n = max(1, int(0.006 * SR))
    return np.convolve(a, np.ones(n) / n, 'same')


def noisy(y, p, f0=None, bw=1.0):
    """purity p (0..1): a clean sound crossfaded into noise shaped by its own envelope (band-passed round its pitch)"""
    if p >= 1:
        return y
    n = len(y); nz = rng.normal(0, 1, n)
    if f0:
        lo, hi = max(40, f0 / (1 + bw)), min(SR * 0.45, f0 * (1 + bw) * 2)
        nz = signal.lfilter(*signal.butter(2, [lo / (SR / 2), hi / (SR / 2)], 'band'), nz)
    nz = nz / (np.sqrt((nz ** 2).mean()) + 1e-9)
    e = env_of(y); z = nz * e * 1.2
    if y.ndim == 2:
        z = np.stack([z, rng.permutation(z) * 0 + z], -1)
    return p * y + (1 - p) * z


def snare():
    n = int(0.35 * SR); t = tt(n)
    nz = signal.lfilter(*signal.butter(2, [1200 / (SR / 2), 8000 / (SR / 2)], 'band'), rng.normal(0, 1, n)) * np.exp(-t / 0.08)
    body = np.sin(2 * np.pi * (190 + 50 * np.exp(-t / 0.01)) * t) * np.exp(-t / 0.05)
    return np.tanh(1.3 * (nz * 0.9 + body * 0.6)) * 0.8


def stomp():
    n = int(0.4 * SR); t = tt(n)
    y = np.sin(2 * np.pi * (60 + 80 * np.exp(-t / 0.02)) * t) * np.exp(-t / 0.12)
    nz = signal.lfilter(*signal.butter(2, [900 / (SR / 2), 6000 / (SR / 2)], 'band'), rng.normal(0, 1, n)) * np.exp(-t / 0.05)
    return np.tanh(1.5 * (y + 0.7 * nz)) * 0.8


def shaker():
    n = int(0.07 * SR); t = tt(n)
    nz = signal.lfilter(*signal.butter(2, [4000 / (SR / 2), 12000 / (SR / 2)], 'band'), rng.normal(0, 1, n))
    return nz * np.minimum(1, t / 0.01) * np.exp(-t / 0.025) * 0.6


K, SN, CL, HC, HO, ST, SH = pb.kick(), snare(), pb.clap(), pb.hat(), pb.hat(True), stomp(), shaker()


def riff_note(m, n=None):
    n = n or int(0.6 * SR)
    return pb.pluck(m + 12, n) * 0.9 + 0.5 * pb.piano(m, n, 0.8)


def riff_events(M, t0, tr=0, bars=(0, 1), shift=None):
    """(time, midi, slots) of a riff genome, optionally only one of its two bars, optionally shifted diatonically"""
    ev = []
    for s, l, m in EV.notes_of(M):
        if s // 8 not in bars:
            continue
        mm = diat(m, shift) if shift else m
        ev.append((t0 + (s - 8 * bars[0]) * S8, mm + tr, l))
    return ev


# ---------------------------------------------------------------- the voice
PH = {}
_orig_g2p = sing.g2p
sing.g2p = lambda t: PH[t] if t in PH else _orig_g2p(t)


def syl_of(gen, line):
    """the (onset, vowel, coda, midi) of one line's four syllables in a voice genome"""
    out = []
    for k in range(4):
        o, v, c, m = gen[16 * line + 4 * k:16 * line + 4 * k + 4]
        out.append((EV.ONS[o], EV.VOW[v], EV.COD[c], EV.P[m]))
    return out


def phon_of(syls, line):
    return ' '.join(o + ('ˈ' if k in EV.STRESS[line] else '') + v + c for k, (o, v, c, m) in enumerate(syls))


RHY = [(0, 1), (1, .5), (1.5, .5), (2, 2)]                # OUT, of, the, NOISE: the line's rhythm (beats in its bar)


def voice_line(syls, line, t0, seed, gain=1.0, purity=1.0, pitches=None, part='lead', tag=''):
    ph = phon_of(syls, line); key = f'#{tag}{seed}{ph}'; PH[key] = ph
    ms = pitches or [m for o, v, c, m in syls]
    if line == 0:          # "out of the noise" is sung an octave down: at E5 the OI of NOISE has no harmonics to sit on (heard
        ms = [m - 12 for m in ms]   # "ways" 14/20 in the band); an octave down it is heard 20/20. Same notes, the voice's chest octave.
    notes = [(s, d, m) for (s, d), m in zip(RHY, ms)]
    try:
        y, off = sing.sing_line(key, notes, voice='af_heart', speed=0.9, bpm=BPM, seed=seed, vib=1.0 if part == 'lead' else 0.6)
    except AssertionError:                                                # a syllable the splitter reads differently: drop codas
        ph2 = ' '.join(o + v for o, v, c, m in syls); PH[key] = ph2
        y, off = sing.sing_line(key, notes, voice='af_heart', speed=0.9, bpm=BPM, seed=seed, vib=1.0)
    y = signal.resample_poly(y, 2, 1)
    if purity < 1:                                                         # a whisper of noise shaped by the voice
        nz = signal.lfilter(*signal.butter(2, [600 / (SR / 2), 7000 / (SR / 2)], 'band'), rng.normal(0, 1, len(y)))
        nz /= np.sqrt((nz ** 2).mean()) + 1e-9
        y = purity * y + (1 - purity) * nz * env_of(y) * 1.4
    return y * gain, t0 + off, [[t0 + s * BEAT, d * BEAT, m] for s, d, m in notes]


# ---------------------------------------------------------------- the arrangement
def put_drums(S, gen, t0, pump, pure, skip=(), clapq=None):
    p = gen[-1] / EV.PURE if pure is None else pure
    for s in range(16):
        t = t0 + s * S16
        if gen[s] and s not in skip:
            add(S['kick'], noisy(K, p, 70, 1.5), t); duck(pump, t)
        if gen[16 + s]:
            add(S['snare'], noisy(SN, p), t, 0.8); add(S['snare'], noisy(CL, p), t, 0.5, 0.2)
        if gen[32 + s]:
            add(S['hats'], noisy(HO, p), t, 0.75, 0.25)


def put_bass(S, gen, t0, root, pure=None):
    p = gen[-1] / EV.PURE if pure is None else pure
    for s in range(16):
        x = gen[s]
        if x:
            m = root + {1: 0, 2: 7, 3: 12}[x]
            add(S['bass'], noisy(pb.bass_note(m, int(S16 * 1.6 * SR), 700), p, pb.M(m), 0.6), t0 + s * S16, 1.0)


def put_chord(S, deg, t0, p, cut=2600, g=0.7):
    tri, root = triad(deg)
    y = pb.supersaw_chord([m + 12 for m in tri], int(BAR * SR), cut)
    add(S['chords'], noisy(y, p, pb.M(tri[0] + 12), 1.5), t0, g)
    return root


def put_riff(S, ev, p, g=0.9):
    for t, m, l in ev:
        add(S['lead'], noisy(riff_note(m, int(max(0.35, l * S8 + 0.2) * SR)), p, pb.M(m + 12), 0.5), t, g)


def arrange(V):
    n = int(TOTAL * SR); S = {k: np.zeros((n, 2)) for k in ('kick', 'snare', 'hats', 'bass', 'chords', 'lead', 'fx')}
    pump = np.ones(n); RIFFEV = []
    T = {k: E[k][-1]['best'] for k in ('drums', 'bass', 'chords', 'riff')}
    FOUND = found_riff()
    # -------- EVOLVE: every layer is its population's best, generation by generation
    for b in range(32):
        t0 = bt('evolve', b)
        g = genome('drums', b)
        if g:
            put_drums(S, g, t0, pump, None)
        gc = genome('chords', b); root = None
        if gc:
            root = put_chord(S, gc[b % 4], t0, gc[-1] / EV.PURE, 1800, 0.6)
        gb = genome('bass', b)
        if gb and root is not None:
            put_bass(S, gb, t0, root)
        if b % 2 == 0:
            gr = genome('riff', b)
            if gr:
                ev = riff_events(gr[:-1], t0); put_riff(S, ev, gr[-1] / EV.PURE, 0.8); RIFFEV += [(t, m) for t, m, l in ev]
    r = pb.noise_riser(int(2 * BAR * SR)); add(S['fx'], np.stack([r, r], -1), bt('evolve', 30), 0.5)
    # -------- the two choruses and drops: the hit, produced
    def chorus(sec, riff, tr=0):
        for b in range(8):
            t0 = bt(sec, b); deg = T['chords'][b % 4]; root = put_chord(S, deg, t0, 1.0, 2600, 0.7)
            line_bar = b % 2 == 0
            put_drums(S, T['drums'], t0, pump, 1.0, skip=(0, 8) if line_bar else ())
            for q in range(16):
                add(S['hats'], SH, t0 + q * S16, 0.25 + 0.2 * (q % 4 == 2), -0.35)
            put_bass(S, T['bass'], t0, root, 1.0)
            if not line_bar:                                    # the riff answers each line, moved to the chord
                ev = riff_events(riff[:-1] if len(riff) > 16 else riff, t0, bars=(1,), shift=1 if deg == 4 else 0)
                put_riff(S, ev, 1.0, 0.65); RIFFEV.extend((t, m) for t, m, l in ev)
        imp = signal.lfilter(*signal.butter(2, 1200 / (SR / 2), 'low'), pb.impact(int(3 * SR)))
        add(S['fx'], imp, bt(sec), 0.8)

    def drop(sec, riff):
        for b in range(8):
            t0 = bt(sec, b); deg = T['chords'][b % 4]; root = put_chord(S, deg, t0, 1.0, 3200, 0.75)
            call = b % 4 == 0
            put_drums(S, T['drums'], t0, pump, 1.0, skip=(0, 8) if call else ())
            if call:
                add(S['snare'], ST, t0, 0.9)
            for q in range(16):
                add(S['hats'], SH, t0 + q * S16, 0.3 + 0.25 * (q % 4 == 2), -0.35)
            put_bass(S, T['bass'], t0, root, 1.0)
            if b % 2 == 0:
                bars = (1,) if call else (0, 1)
                tq = t0 + (BAR if call else 0)
                ev = riff_events(riff[:-1] if len(riff) > 16 else riff, tq, bars=bars)
                put_riff(S, ev, 1.0, 0.9); RIFFEV.extend((t, m) for t, m, l in ev)
        imp = signal.lfilter(*signal.butter(2, 1200 / (SR / 2), 'low'), pb.impact(int(3 * SR)))
        add(S['fx'], imp, bt(sec), 1.1)
    chorus('chorus1', T['riff']); drop('drop1', T['riff'])
    # -------- SEARCH: the target is deleted; the riff is whatever phase B's best is now; the beat holds, thinner
    for i, g in enumerate(search_gens()):
        M = E['search'][g]['best']
        for bb in range(2):
            b = 2 * i + bb; t0 = bt('search', b); deg = T['chords'][b % 4]
            root = put_chord(S, deg, t0, 1.0, 1400, 0.55)
            put_drums(S, T['drums'], t0, pump, 1.0, skip=(0, 8) if bb == 0 else ())
            put_bass(S, T['bass'], t0, root, 1.0)
        ev = riff_events(M, bt('search', 2 * i), bars=(1,)); ev = [(t + BAR, m, l) for t, m, l in ev]
        put_riff(S, ev, 1.0, 0.75); RIFFEV.extend((t, m) for t, m, l in ev)
    r = pb.noise_riser(int(2 * BAR * SR)); add(S['fx'], np.stack([r, r], -1), bt('search', 10), 0.5)
    chorus('chorus2', FOUND, 0); drop('drop2', FOUND)
    # -------- DISSOLVE: selection off; the genomes mutate with nothing choosing, purity falls
    dr = np.random.default_rng(99)
    gd, gbs, gr = list(T['drums']), list(T['bass']), list(FOUND)
    for b in range(4):
        t0 = bt('dissolve', b); rate = [0.12, 0.3, 0.55, 0.85][b]; p = [0.75, 0.45, 0.2, 0.0][b]
        gd = [x if dr.random() > rate else int(dr.integers(0, 2)) for x in gd]
        gbs = [x if dr.random() > rate else int(dr.integers(0, 4)) for x in gbs]
        gr = [x if dr.random() > rate else int(dr.integers(0, 11)) for x in gr]
        put_drums(S, gd, t0, pump, p)
        root = put_chord(S, T['chords'][b % 4] if dr.random() > rate else int(dr.integers(0, 7)), t0, p, 1800, 0.6)
        put_bass(S, gbs, t0, root, p)
        if b % 2 == 0:
            put_riff(S, riff_events(gr, t0), p, 0.8)
    for k in ('chords', 'bass', 'lead'):
        S[k] *= pump[:, None] if k != 'lead' else (0.55 + 0.45 * pump)[:, None]
    d = int(0.75 * BEAT * SR); L = S['lead'].copy(); echo = np.zeros_like(L)
    for i, g in enumerate((0.42, 0.28, 0.18, 0.1)):
        s_ = d * (i + 1); echo[s_:, i % 2] += L[:-s_, (i + 1) % 2] * g
    S['lead'] += echo
    return S, sorted(RIFFEV), gd, gr


def vocals():
    n = int(TOTAL * SR); V = {'vox': np.zeros((n, 2)), 'dry': np.zeros((n, 2)), 'chop': np.zeros((n, 2))}; lines = []
    T = E['voice'][-1]['best']; FOUND = found_riff()
    fnotes = EV.notes_of(FOUND)
    def at_slot(s):                                       # the found riff's sounding pitch at an eighth slot
        cur = [m for s0, l, m in fnotes if s0 <= s]
        return cur[-1] if cur else fnotes[0][2]
    F1 = [at_slot(s) for s in (0, 2, 3, 4)]                # the new melody, read off the found riff's first bar
    F2 = [diat(m, 2) for m in F1]
    def put(trk, y, t, pan=0.0):
        add(V[trk], y, t, 1.0, pan)
    # EVOLVE: one line a bar, the best voice of that generation, babble condensing into words
    for b in range(SCHED['voice'][0], 32):
        g = gen_at('voice', b); gen = E['voice'][g]['best']; line = b % 2
        syls = syl_of(gen, line)
        y, t, nt = voice_line(syls, line, bt('evolve', b), seed=100 + b, purity=gen[-1] / EV.PURE, tag='e')
        put('vox', y * 0.95, t)
        lines.append({'sec': 'evolve', 'part': 'lead', 'gen': g, 'line': line, 'syls': syls, 'notes': nt,
                      'match': [syls[k][:3] == (EV.LINE1 + EV.LINE2)[4 * line + k][:3] for k in range(4)]})
    # CHORUSES: the found words; chorus 1 on my melody, chorus 2 on the found one
    for sec, mel in (('chorus1', None), ('chorus2', (F1, F2))):
        for b in (0, 2, 4, 6):
            line = (b // 2) % 2; syls = syl_of(T, line)
            pit = None if mel is None else mel[line]
            sd = 200 + b + (50 if mel else 0)
            y, t, nt = voice_line(syls, line, bt(sec, b), seed=sd, gain=1.25, pitches=pit, tag=sec)
            trk = 'dry' if line == 0 else 'vox'             # "out of the noise": no harmony, no echo (they turned NOISE into "ways")
            put(trk, y, t)
            if line == 1:                                   # the hook line is ONE voice: a double (another render) smears NOISE
                y2, t2, _ = voice_line(syls, line, bt(sec, b), seed=300 + b + (50 if mel else 0), gain=0.35, pitches=pit, part='dbl', tag=sec + 'd')
                put(trk, y2, t2 + 0.012, -0.5)
                hp = [diat(m, 2) for m in (pit or [s[3] for s in syls])]
                y3, t3, _ = voice_line(syls, line, bt(sec, b), seed=400 + b + (50 if mel else 0), gain=0.22, pitches=hp, part='dbl', tag=sec + 'h')
                put('vox', y3, t3 - 0.01, 0.45)
            lines.append({'sec': sec, 'part': 'lead', 'line': line, 'syls': syls, 'notes': nt, 'match': [True] * 4})
    # DROPS: the shout "out of the noise!" on the calls
    for sec, mel in (('drop1', None), ('drop2', F1)):
        for b in (0, 4):
            syls = syl_of(T, 0)
            y, t, nt = voice_line(syls, 0, bt(sec, b), seed=500 + b + (50 if mel else 0), gain=1.25, pitches=mel, tag=sec)
            put('chop', y, t)
            lines.append({'sec': sec, 'part': 'chop', 'line': 0, 'syls': syls, 'notes': nt, 'match': [True] * 4})
    # SEARCH: the words now fixed, sung on each phrase's best riff - the song rewriting its own melody
    for i, g in enumerate(search_gens()):
        M = E['search'][g]['best']; nn = EV.notes_of(M)
        def at(s):
            cur = [m for s0, l, m in nn if s0 <= s]
            return cur[-1] if cur else (nn[0][2] if nn else 72)
        pit = [at(s) for s in (0, 2, 3, 4)]
        syls = syl_of(T, 0)
        y, t, nt = voice_line(syls, 0, bt('search', 2 * i), seed=700 + i, gain=1.1, pitches=pit, tag='s')
        put('dry', y, t)
        lines.append({'sec': 'search', 'part': 'lead', 'gen': g, 'line': 0, 'syls': syls, 'notes': nt, 'match': [True] * 4})
    # DISSOLVE: selection off - the words mutate back into babble
    dr = np.random.default_rng(77); gv = list(T)
    for b in range(4):
        rate = [0.12, 0.3, 0.55, 0.85][b]; p = [0.8, 0.5, 0.25, 0.05][b]
        gv = [x if dr.random() > rate else int(dr.integers(0, EV.VSIZES[i % 32])) for i, x in enumerate(gv[:-1])] + [gv[-1]]
        syls = syl_of(gv, 0)
        y, t, nt = voice_line(syls, 0, bt('dissolve', b), seed=800 + b, purity=p, pitches=F1, tag='x')
        put('vox', y, t)
        lines.append({'sec': 'dissolve', 'part': 'lead', 'line': 0, 'syls': syls, 'notes': nt,
                      'match': [syls[k][:3] == EV.LINE1[k][:3] for k in range(4)]})
    return V, lines, F1


LEVEL = {'kick': -14.5, 'snare': -20.0, 'hats': -25.5, 'bass': -17.0, 'chords': -23.5, 'lead': -18.0, 'fx': -27.0,
         'vox': -11.5, 'chop': -12.0}
AUTO = {'evolve': {'vox': 0.9}, 'chorus1': {'lead': 0.85, 'vox': 1.19}, 'chorus2': {'lead': 0.85, 'vox': 1.26}, 'search': {'chords': 0.8},
        'drop1': {'chop': 1.12}, 'drop2': {'chop': 1.12}}


def main():
    load(); os.makedirs(OUT, exist_ok=True)
    print('bars', NBARS, 'length', round(TOTAL, 1), 's', flush=True)
    V, lines, F1 = vocals(); print('sung', len(lines), 'lines', flush=True)
    S, RIFFEV, gd, gr = arrange(V); print('arranged', flush=True)
    n = int(TOTAL * SR); plate = pb.reverb_ir(2.4, 7000); dl = int(0.75 * BEAT * SR)
    def bus(x, wet_amt, dly_amt):
        x = pb.vocal_chain(x)
        wet = np.stack([signal.fftconvolve(x[:, c], plate[:, c])[:len(x)] for c in range(2)], -1)
        d = np.zeros_like(x); d[dl:] = x[:-dl][:, ::-1] * 0.5; d[2 * dl:] += x[:-2 * dl] * 0.25
        return x + wet_amt * wet + dly_amt * d
    S['vox'] = bus(V['vox'], 0.15, 0.05) + bus(V['dry'], 0.06, 0.0); S['chop'] = bus(V['chop'], 0.06, 0.0)
    lead = np.abs(V['vox'] + V['dry'] + V['chop']).max(1); env = pb.maximum_filter1d(lead, int(0.03 * SR))
    env = signal.lfilter([0.02], [1, -0.98], env); env = np.clip(env / (np.percentile(env[env > 1e-4], 50) + 1e-9), 0, 1)
    for k, db in (('kick', 5), ('snare', 5), ('hats', 5), ('fx', 5), ('chords', 4), ('lead', 3)):
        hi = signal.lfilter(*signal.butter(2, 1000 / (SR / 2), 'high'), S[k], axis=0)
        S[k] = S[k] - hi * (1 - 10 ** (-db * env / 20))[:, None]
    # the pad and the bass together bury the N and the OI of NOISE (each alone does not): their low-mids give way to the voice
    for k, band, db in (('chords', [250, 2500], 7), ('bass', [250, None], 6)):
        b_ = signal.butter(2, [band[0] / (SR / 2), band[1] / (SR / 2)], 'band') if band[1] else signal.butter(2, band[0] / (SR / 2), 'high')
        mid = signal.lfilter(*b_, S[k], axis=0)
        S[k] = S[k] - mid * (1 - 10 ** (-db * env / 20))[:, None]
    def mask(kinds):
        m = np.zeros(n, bool)
        for sec, nb in FORM:
            if kind(sec) in kinds:
                m[int(bt(sec) * SR):min(n, int(bt(sec, nb) * SR))] = True
        return m
    CM, DM = mask(('chorus',)), mask(('drop',))
    AU = {k: np.ones(n) for k in S}
    for sec, nb in FORM:
        for k, v in AUTO.get(sec, {}).items():
            AU[k][int(bt(sec) * SR):min(n, int(bt(sec, nb) * SR))] = v
    mix = np.zeros((n, 2)); gains = {}
    for k, st in S.items():
        ref = st[CM] if k in ('kick', 'snare', 'hats', 'bass', 'chords', 'vox') else (st[DM] if k in ('chop', 'lead') else st)
        g = 10 ** ((LEVEL[k] - pb.lufs(ref)) / 20); gains[k] = round(float(20 * np.log10(g)), 1)
        S[k] = st * g * AU[k][:, None]; mix += S[k]
    room = pb.reverb_ir(1.2, 5000, seed=5); music = mix - S['vox'] - S['chop']
    mix = mix + 0.07 * np.stack([signal.fftconvolve(music[:, c], room[:, c])[:n] for c in range(2)], -1)
    lev = signal.lfilter([0.0005], [1, -0.9995], np.abs(mix).max(1)) + 1e-6; thr = np.percentile(lev, 70)
    mix = mix * np.where(lev > thr, (lev / thr) ** (1 / 2 - 1), 1.0)[:, None]
    mix = signal.lfilter(*signal.butter(2, 32 / (SR / 2), 'high'), mix, axis=0)
    lo = signal.lfilter(*signal.butter(2, 70 / (SR / 2), 'low'), mix, axis=0)
    hi = signal.lfilter(*signal.butter(1, 5000 / (SR / 2), 'high'), mix, axis=0)
    mix = mix - 0.25 * lo + 0.5 * hi
    # a crescendo out of the static: the evolve section rises from -9 dB, the dissolve falls away
    sg = np.zeros(n)
    for b in range(32):
        sg[int(bt('evolve', b) * SR):int(bt('evolve', b + 1) * SR)] = -9 + 7 * b / 31
    for b in range(4):
        sg[int(bt('dissolve', b) * SR):int(bt('dissolve', b + 1) * SR)] = -3 - 2 * b
    sg = np.convolve(sg, np.ones(int(0.2 * SR)) / int(0.2 * SR), 'same')
    mix = mix * (10 ** (sg / 20))[:, None]
    for _ in range(3):
        mix = pb.limiter(mix * 10 ** ((-10.0 - pb.lufs(mix)) / 20), 0.89)
    cut = int(bt('dissolve', 4) * SR); r = int(0.01 * SR)
    mix[cut:cut + r] *= np.linspace(1, 0, r)[:, None]; mix[cut + r:] = 0
    json.dump({'bpm': BPM, 'form': FORM, 'start': START, 'sched': SCHED, 'lines': lines, 'cut': (cut + r) / SR,
               'riff': [[round(t, 4), m] for t, m in RIFFEV], 'search_gens': search_gens(), 'found_melody': F1,
               'gens': {k: [gen_at(k, b) for b in range(32)] for k in SCHED}},
              open(f'{OUT}/lyrics.json', 'w'), indent=1, ensure_ascii=False)
    np.save(f'{OUT}/mix.npy', mix.astype(np.float32))
    np.savez_compressed(f'{OUT}/stems.npz', **{k: v.astype(np.float16) for k, v in S.items()})
    import soundfile as sf
    sf.write(f'{OUT}/{NAME}.wav', mix, SR, subtype='PCM_24')
    print('gains dB', gains); print('LUFS', round(pb.lufs(mix), 2), 'peak', round(float(np.abs(mix).max()), 3))


if __name__ == '__main__':
    main()
