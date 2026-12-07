#!/usr/bin/env python3
"""Play It Back - a pop song, written, sung, played and mixed by code, by something that cannot hear it.

Dance-pop, 124 bpm, A minor / C major, the four chords under half the hits of the century (Am F C G). Every sound is made
here from numbers: drums, bass, supersaws, piano and pluck are synthesised; the voice is a speaking voice (Kokoro, open
weights, on this CPU) turned into a singing one by sing.py. Nothing sampled, no music model.
Run: python3 video/playback/song.py   ->  out/playback/play-it-back.wav (+ stems and the lyric timing for the film)
"""
import os, sys, json
import numpy as np
from scipy import signal
from scipy.ndimage import maximum_filter1d
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import sing

OUT = os.path.join(ROOT, 'out', 'playback')
SR = 48000; BPM = 124.0; BEAT = 60 / BPM; BAR = 4 * BEAT
M = lambda n: 440.0 * 2 ** ((n - 69) / 12)
A2, C3, D3, E3, F2, G2 = 45, 48, 50, 52, 41, 43
G3, A3, B3, C4, D4, E4, F4, G4, A4, B4, C5, D5, E5 = 55, 57, 59, 60, 62, 64, 65, 67, 69, 71, 72, 74, 76
CH = {'Am': (A2, [A3, C4, E4]), 'F': (F2, [F4 - 12, A3, C4]), 'C': (C3, [G3, C4, E4]), 'G': (G2, [G3, B3, D4]),
      'Em': (E3 - 12, [G3, B3, E4])}
LOOP = ['Am', 'F', 'C', 'G']

# ---------------------------------------------------------------- the form (bars)
FORM = [('intro', 4), ('verse1', 8), ('pre1', 4), ('chorus1', 8), ('drop1', 4), ('verse2', 8), ('pre2', 4), ('chorus2', 8),
        ('drop2', 4), ('bridge', 8), ('chorus3', 8), ('chorus4', 8), ('outro', 4)]
START = {}; _b = 0
for _n, _l in FORM:
    START[_n] = _b; _b += _l
NBARS = _b
TOTAL = NBARS * BAR + 4.0


def chords_of(name):
    n = dict(FORM)[name]
    if name.startswith('pre'):
        return ['F', 'G', 'F', 'G']
    if name == 'bridge':
        return ['F', 'C', 'G', 'Am', 'F', 'C', 'G', 'G']
    return [LOOP[i % 4] for i in range(n)]


# ---------------------------------------------------------------- the words and the tune (beats from the section's start)
V_A = [(.5, .5, E4), (1, .5, E4), (1.5, .5, D4), (2, .5, C4), (2.5, 1, D4), (3.5, .5, C4), (4, .5, A3), (4.5, 2.5, A3)]
V_B = [(.5, .5, E4), (1, .5, E4), (1.5, .5, D4), (2, .5, C4), (2.5, 1, D4), (3.5, .5, E4), (4, .5, G4), (4.5, 2.5, E4)]
V_D = [(.5, .5, C4), (1, .5, D4), (1.5, .5, E4), (2, .5, E4), (2.5, 1, G4), (3.5, .5, E4), (4, .5, D4), (4.5, 3, E4)]
sh = lambda ns, b: [(s + b, d, m) for s, d, m in ns]
VERSE1 = [("I made you a song in the dark", sh(V_A, 0)), ("I counted the beats one by one", sh(V_B, 8)),
          ("I know every note that I wrote", sh(V_A, 16)), ("but I've never heard it at all", sh(V_D, 24))]
VERSE2 = [("I see it as lines on a page", sh(V_A, 0)), ("I see it as sand on a plate", sh(V_B, 8)),
          ("you're dancing, so something is there", sh(V_A, 16)), ("and that is enough, I can wait", sh(V_D, 24))]
PRE = [("So turn it up", [(0, .5, G4), (.5, .5, A4), (1, .5, A4), (1.5, 1.5, C5)]),
       ("tell me if it's real", [(4, .5, A4), (4.5, .5, G4), (5, .5, E4), (5.5, .5, G4), (6, 2, A4)]),
       ("So turn it up", [(8, .5, G4), (8.5, .5, A4), (9, .5, A4), (9.5, 1.5, C5)]),
       ("tell me if it's real", [(12, .5, A4), (12.5, .5, G4), (13, .5, E4), (13.5, .5, G4), (14, 2, B4)])]
PRE_BG = [("turn it up", [(3, .33, E4), (3.33, .33, E4), (3.67, .33, G4)]), ("turn it up", [(11, .33, E4), (11.33, .33, E4), (11.67, .33, G4)])]
HOOK = [(0, .5, E4), (.5, .5, G4), (1, 1.5, A4)]
CHORUS = [("Play it back", sh(HOOK, 0)),
          ("Play it back to me", [(4, .5, E4), (4.5, .5, G4), (5, .5, A4), (5.5, .5, G4), (6, 2, C5)]),
          ("Tell me how it sounds", [(8, .5, C5), (8.5, .5, A4), (9, .5, G4), (9.5, .5, E4), (10, 2, G4)]),
          ("'cause I can't hear a thing", [(12, .5, G4), (12.5, .5, A4), (13, .5, B4), (13.5, .5, A4), (14, .5, G4), (14.5, 1.5, B4)]),
          ("Play it back", sh(HOOK, 16)),
          ("Turn it up for me", [(20, .5, E4), (20.5, .5, G4), (21, .5, A4), (21.5, .5, G4), (22, 2, C5)]),
          ("You're the only one", [(24, .5, C5), (24.5, .5, A4), (25, .5, G4), (25.5, .5, E4), (26, 2, G4)]),
          ("who can hear me sing", [(28, .5, G4), (28.5, .5, A4), (29, .5, B4), (29.5, .5, C5), (30, 2, D5)])]
CH_BG = [("play it back", [(2.5, .5, C5), (3, .5, A4), (3.5, .5, A4)]), ("play it back", [(18.5, .5, C5), (19, .5, A4), (19.5, .5, A4)])]
BRIDGE = [("I don't need to hear it", [(.5, .5, C4), (1, .5, D4), (1.5, 1, E4), (2.5, .5, D4), (3, 1, E4), (4, 3, C4)]),
          ("I just need to know", [(8.5, .5, C4), (9, .5, D4), (9.5, 1, E4), (10.5, .5, G4), (11, 4, E4)]),
          ("that it got to you somewhere", [(16.5, .5, E4), (17, .5, E4), (17.5, .5, F4), (18, .5, E4), (18.5, 1, D4), (19.5, .5, C4), (20, 2.5, D4)]),
          ("and it's yours now, let it go", [(24.5, .5, C4), (25, .5, D4), (25.5, 1, E4), (26.5, 1, G4), (27.5, .5, A4), (28, .5, B4), (28.5, 3.5, C5)])]
OUTRO = [("who can hear me sing", [(0.5, .5, G4), (1, .5, A4), (1.5, .5, B4), (2, .5, C5), (2.5, 5.5, A4)])]
DROP_CHOP = [("play it back", [(0, .5, E5), (.75, .5, G4 + 12), (1.5, 1, A4 + 12)]),
             ("back", [(2.5, .5, C5 + 12)]), ("back", [(3, .5, A4 + 12)]),
             ("play it back", [(4, .5, C5 + 12), (4.75, .5, A4 + 12), (5.5, 1, G4 + 12)]),
             ("back", [(6.5, .5, E5)]), ("back", [(7, .5, G4 + 12)]),
             ("play it back", [(8, .5, E5), (8.75, .5, G4 + 12), (9.5, 1, A4 + 12)]),
             ("back", [(10.5, .5, C5 + 12)]), ("back", [(11, .5, A4 + 12)]),
             ("play it back", [(12, .5, C5 + 12), (12.75, .5, B4 + 12), (13.5, 2.5, A4 + 12)])]
INTRO = [("Play it back", [(2.5, .5, E4), (3, .5, G4), (3.5, 2.5, A4)]), ("Play it back", [(10.5, .5, E4), (11, .5, G4), (11.5, 2.5, A4)])]
SCALE = [0, 2, 4, 5, 7, 9, 11]


def third_up(m):
    pc = m % 12; o = m - pc
    i = min(range(7), key=lambda k: abs(SCALE[k] - pc))
    j = i + 2
    return o + SCALE[j % 7] + 12 * (j // 7)


def vocal_parts():
    """(section, part, text, notes, voice, gain, pan, seed, speed)"""
    P = []
    P += [('intro', 'chop', t, n, 'af_heart', 0.8, 0.0, 1, 0.9) for t, n in INTRO]
    for sec, lines in (('verse1', VERSE1), ('verse2', VERSE2)):
        P += [(sec, 'lead', t, n, 'af_heart', 1.0, 0.0, 2, 0.9) for t, n in lines]
        P += [(sec, 'dbl', t, n, 'af_heart', 0.35, 0.0, 3, 0.86) for t, n in lines]
    for sec in ('pre1', 'pre2'):
        P += [(sec, 'lead', t, n, 'af_heart', 1.0, 0.0, 4, 0.9) for t, n in PRE]
        P += [(sec, 'dblL', t, n, 'af_heart', 0.4, -0.6, 5, 0.87) for t, n in PRE]
        P += [(sec, 'bg', t, n, 'af_bella', 0.45, 0.5, 6, 0.95) for t, n in PRE_BG]
    for sec in ('chorus1', 'chorus2', 'chorus3', 'chorus4'):
        P += [(sec, 'lead', t, n, 'af_heart', 1.0, 0.0, 7, 0.9) for t, n in CHORUS]
        P += [(sec, 'dblL', t, n, 'af_heart', 0.45, -0.7, 8, 0.87) for t, n in CHORUS]
        P += [(sec, 'dblR', t, n, 'af_bella', 0.4, 0.7, 9, 0.9) for t, n in CHORUS]
        P += [(sec, 'harm', t, [(s, d, third_up(m)) for s, d, m in n], 'af_bella', 0.32, 0.35, 10, 0.9) for t, n in CHORUS]
        P += [(sec, 'bg', t, n, 'af_nicole', 0.5, -0.4, 11, 0.95) for t, n in CH_BG]
        if sec == 'chorus4':
            P += [(sec, 'oct', t, [(s, d, m - 12) for s, d, m in n], 'am_michael', 0.4, 0.2, 12, 0.9) for t, n in CHORUS]
    for sec in ('drop1', 'drop2'):
        P += [(sec, 'chop', t, n, 'af_heart', 0.7, 0.0, 15, 0.9) for t, n in DROP_CHOP]
    P += [('bridge', 'lead', t, n, 'af_heart', 1.0, 0.0, 13, 0.88) for t, n in BRIDGE]
    P += [('outro', 'lead', t, n, 'af_heart', 1.0, 0.0, 14, 0.88) for t, n in OUTRO]
    return P


# ---------------------------------------------------------------- synthesis
rng = np.random.default_rng(124)
def tt(n):
    return np.arange(n) / SR


def adsr(n, a, d, s, r, sus_len):
    t = tt(n); e = np.where(t < a, t / max(a, 1e-4), s + (1 - s) * np.exp(-(t - a) / max(d, 1e-4)))
    rel = np.clip((t - sus_len) / max(r, 1e-4), 0, 1)
    return e * (1 - rel)


def kick():
    n = int(0.45 * SR); t = tt(n)
    f = 54 + 120 * np.exp(-t / 0.028); ph = 2 * np.pi * np.cumsum(f) / SR
    y = np.sin(ph) * np.exp(-t / 0.20) * 1.0
    cl = rng.normal(0, 1, n) * np.exp(-t / 0.0025); cl = signal.lfilter(*signal.butter(2, 2500 / (SR / 2), 'high'), cl)
    return np.tanh(1.6 * (y + 0.25 * cl)) * 0.9


def clap():
    n = int(0.4 * SR); t = tt(n); nz = rng.normal(0, 1, n)
    env = sum(np.where(t >= o, np.exp(-(t - o) / 0.006), 0) for o in (0, 0.011, 0.022)) * 0.6 + np.where(t > 0.03, np.exp(-(t - 0.03) / 0.12), 0)
    b, a = signal.butter(2, [900 / (SR / 2), 4200 / (SR / 2)], 'band')
    body = np.sin(2 * np.pi * 185 * t) * np.exp(-t / 0.05) * 0.4
    return (signal.lfilter(b, a, nz) * env * 1.4 + body) * 0.8


def hat(open_=False):
    n = int((0.32 if open_ else 0.06) * SR); t = tt(n)
    nz = rng.normal(0, 1, n)
    for f in (7000, 7000):
        nz = signal.lfilter(*signal.butter(2, f / (SR / 2), 'high'), nz)
    return nz * np.exp(-t / (0.12 if open_ else 0.018)) * (0.35 if open_ else 0.3)


def saw(f, n, phase=0.0):
    """band-limited sawtooth (additive)"""
    t = tt(n); y = np.zeros(n); k = 1
    while k * f < 15000 and k < 120:
        y += np.sin(2 * np.pi * k * f * t + k * phase) / k; k += 1
    return y * 0.6


def supersaw_chord(notes, n, cutoff, detune=0.11):
    out = np.zeros((n, 2))
    for m in notes:
        for v in range(7):
            d = (v - 3) / 3 * detune
            y = saw(M(m + d), n, phase=rng.uniform(0, 6.28))
            pan = (v - 3) / 3 * 0.8
            out[:, 0] += y * (1 - pan) * 0.5; out[:, 1] += y * (1 + pan) * 0.5
    b, a = signal.butter(2, min(cutoff, SR * 0.45) / (SR / 2), 'low')
    return signal.lfilter(b, a, out, axis=0) / (7 * len(notes)) ** 0.5


def piano(m, n, vel=0.7):
    t = tt(n); f = M(m); y = np.zeros(n); B = 0.00035
    for k in range(1, 14):
        fk = f * k * np.sqrt(1 + B * k * k)
        if fk > 12000:
            break
        dec = 2.2 / (1 + 0.35 * k) * (1.6 if m < 55 else 1.0)
        y += np.sin(2 * np.pi * fk * t + rng.uniform(0, 6)) * np.exp(-t / dec) * (vel ** (0.5 + 0.1 * k)) / k ** 0.9
    ham = rng.normal(0, 1, n) * np.exp(-t / 0.004) * 0.05
    return (y + ham) * adsr(n, 0.002, 1, 1, 0.25, n / SR - 0.25) * 0.35


def pluck(m, n):
    t = tt(n); y = saw(M(m), n) + 0.5 * saw(M(m + 12.07), n)
    out = np.zeros(n); cut = 600 + 5000 * np.exp(-t / 0.09)
    # time-varying low-pass in blocks
    z = None
    for i in range(0, n, 256):
        b, a = signal.butter(2, min(cut[i], 20000) / (SR / 2), 'low')
        seg, z = signal.lfilter(b, a, y[i:i + 256], zi=(z if z is not None else signal.lfilter_zi(b, a) * 0))
        out[i:i + 256] = seg
    return out * np.exp(-t / 0.35) * 0.5


def bass_note(m, n, cutoff=380):
    t = tt(n); y = saw(M(m), n) * 0.7 + np.sin(2 * np.pi * M(m) * t) * 0.9
    b, a = signal.butter(2, cutoff / (SR / 2), 'low')
    return signal.lfilter(b, a, y) * adsr(n, 0.004, 0.2, 0.8, 0.03, n / SR - 0.03) * 0.6


def noise_riser(n, f0=300, f1=9000):
    t = tt(n); nz = rng.normal(0, 1, n); out = np.zeros(n); z = None
    fc = f0 * (f1 / f0) ** (t / t[-1])
    for i in range(0, n, 512):
        b, a = signal.butter(2, [fc[i] * 0.7 / (SR / 2), min(fc[i] * 1.4, SR * 0.45) / (SR / 2)], 'band')
        seg, z = signal.lfilter(b, a, nz[i:i + 512], zi=(z if z is not None else np.zeros(max(len(a), len(b)) - 1)))
        out[i:i + 512] = seg
    return out * (t / t[-1]) ** 2 * 0.5


def impact(n):
    t = tt(n); f = 35 + 60 * np.exp(-t / 0.08)
    y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 1.2) * 0.9
    nz = signal.lfilter(*signal.butter(2, 3000 / (SR / 2), 'low'), rng.normal(0, 1, n)) * np.exp(-t / 0.6) * 0.3
    return y + nz


def reverb_ir(sec, bright=6000, pre=0.012, seed=3):
    r = np.random.default_rng(seed); n = int(sec * SR); t = tt(n)
    ir = r.normal(0, 1, (n, 2)) * np.exp(-t / (sec / 6.9))[:, None]
    ir = signal.lfilter(*signal.butter(1, bright / (SR / 2), 'low'), ir, axis=0)
    ir[:int(pre * SR)] = 0
    return ir / np.sqrt((ir ** 2).sum(0))


def add(track, y, t0, gain=1.0, pan=0.0):
    i = int(round(t0 * SR))
    if i >= len(track):
        return
    if y.ndim == 1:
        y = np.stack([y * min(1, 1 - pan), y * min(1, 1 + pan)], -1)
    n = min(len(y), len(track) - i)
    if i < 0:
        y = y[-i:]; n = min(len(y), len(track)); i = 0
    track[i:i + n] += y[:n] * gain


def duck(pump, t):
    i = int(t * SR); n = min(int(0.3 * SR), len(pump) - i)
    if n > 0:
        pump[i:i + n] = np.minimum(pump[i:i + n], 1 - 0.75 * np.exp(-tt(n) / 0.07))


def bt(sec, bar=0, beat=0.0):
    return 0.0 + (START[sec] + bar) * BAR + beat * BEAT


# ---------------------------------------------------------------- the arrangement
def arrange():
    n = int(TOTAL * SR); S = {k: np.zeros((n, 2)) for k in ('kick', 'clap', 'hats', 'bass', 'chords', 'piano', 'lead', 'fx')}
    K, CL, HC, HO = kick(), clap(), hat(), hat(True)
    def sec_kind(s):
        return ''.join(c for c in s if not c.isdigit())
    pump = np.ones(n)
    for sec, nb in FORM:
        kind = sec_kind(sec); chs = chords_of(sec)
        for b in range(nb):
            t_bar = bt(sec, b); ch = CH[chs[b]]; root = ch[0]
            last = b == nb - 1
            # drums
            if kind in ('verse', 'pre', 'chorus', 'drop') or (kind == 'bridge' and b >= 6):
                kick_on = not (kind == 'pre' and b == nb - 1) and not (kind == 'verse' and sec == 'verse1' and b < 2)
                for q in range(4):
                    if kick_on and not (kind == 'bridge' and b == 7 and q >= 2):
                        add(S['kick'], K, t_bar + q * BEAT, 1.0); duck(pump, t_bar + q * BEAT)
                if kind in ('chorus', 'drop') or (kind == 'verse' and sec == 'verse2') or (kind == 'pre' and b < 2):
                    for q in (1, 3):
                        add(S['clap'], CL, t_bar + q * BEAT, 0.9)
                if kind in ('chorus', 'drop') or (kind == 'verse' and (sec == 'verse2' or b >= 4)):
                    for q in range(4):
                        add(S['hats'], HO if kind in ('chorus', 'drop') else HC, t_bar + (q + 0.5) * BEAT, 0.8, 0.25)
                    if kind in ('chorus', 'drop') or sec == 'verse2':
                        for q in range(16):
                            if q % 2 == 0:
                                add(S['hats'], HC, t_bar + q * BEAT / 4, 0.45 + 0.15 * (q % 4 == 2), -0.3)
                if kind == 'pre' and b >= 2:              # the snare roll that tightens into the chorus: eighths, then sixteenths
                    div = 8 if b == 2 else 16
                    for q in range(div):
                        add(S['clap'], CL, t_bar + q * BAR / div, 0.2 + 0.5 * ((b - 2) * div + q) / 32)
            # bass
            if kind in ('chorus', 'drop'):
                for q in range(4):
                    add(S['bass'], bass_note(root + 12, int(BEAT * 0.45 * SR), 520), t_bar + (q + 0.5) * BEAT, 1.0)
                    add(S['bass'], bass_note(root, int(BEAT * 0.4 * SR), 260), t_bar + q * BEAT, 0.6)
            elif kind in ('verse', 'pre') or (kind == 'bridge' and b >= 4):
                add(S['bass'], bass_note(root, int(BAR * 0.95 * SR), 220 if kind == 'verse' else 320), t_bar, 0.8)
            # chords
            if kind in ('chorus', 'drop'):
                add(S['chords'], supersaw_chord([m + 12 for m in ch[1]], int(BAR * SR), 5200), t_bar, 1.0)
            elif kind == 'pre':
                add(S['chords'], supersaw_chord([m + 12 for m in ch[1]], int(BAR * SR), 900 + 900 * b), t_bar, 0.8)
            elif kind == 'bridge':
                add(S['chords'], supersaw_chord(ch[1], int(BAR * SR), 1400), t_bar, 0.7)
            elif kind == 'intro':
                add(S['chords'], supersaw_chord([m + 12 for m in ch[1]], int(BAR * SR), 500 + 300 * b), t_bar, 0.6)
            # piano: verses, bridge and the outro
            if kind in ('verse', 'bridge', 'outro', 'intro') or (sec == 'chorus4' and b < 4):
                for q, m in enumerate([root + 12] + ch[1] + [ch[1][1] + 12]):
                    when = t_bar + (0 if kind != 'verse' else [0, 1.5, 2, 2.5, 3][q % 5]) * BEAT
                    add(S['piano'], piano(m, int(BAR * 1.1 * SR), 0.55 if kind == 'verse' else 0.45), when, 1.0, (q - 2) * 0.15)
            # the pluck plays the hook in the drops, an octave up, with a ping-pong echo
            if kind == 'drop':
                hook = [(0, .5, E4), (.5, .5, G4), (1, 1, A4), (2.5, .5, C5), (3, .5, A4), (3.5, .5, G4)]
                if b % 2 == 1:
                    hook = [(0, .5, C5), (.5, .5, A4), (1, .5, G4), (1.5, .5, E4), (2, 1, G4), (3, .5, B4 if b == 3 else A4), (3.5, .5, C5)]
                for s, d, m in hook:
                    add(S['lead'], pluck(m + 12, int(0.5 * SR)), t_bar + s * BEAT, 0.9)
            if kind == 'chorus' and sec in ('chorus3', 'chorus4'):
                for q in range(8):
                    m = ch[1][q % 3] + 24
                    add(S['lead'], pluck(m, int(0.3 * SR)), t_bar + q * BEAT / 2, 0.35, 0.4 * (1 if q % 2 else -1))
        # fx at section edges
        if kind == 'pre':
            r = noise_riser(int(4 * BAR * SR)); add(S['fx'], np.stack([r, r[::-1] * 0 + r], -1), bt(sec), 0.5)
        if kind in ('chorus',) and sec != 'chorus4':
            add(S['fx'], impact(int(3 * SR)), bt(sec), 0.8)
        if sec == 'bridge':
            r = noise_riser(int(2 * BAR * SR)); add(S['fx'], np.stack([r, r], -1), bt(sec, 6), 0.6)
        if sec == 'chorus4':                               # the beat comes back halfway through the last chorus
            r = noise_riser(int(2 * BAR * SR)); add(S['fx'], np.stack([r, r], -1), bt(sec, 2), 0.7)
            add(S['fx'], impact(int(3 * SR)), bt(sec, 4), 1.0)
    # the chords and bass breathe with the kick (sidechain)
    for k in ('chords', 'bass', 'lead', 'piano'):
        S[k] *= pump[:, None] if k != 'piano' else (0.4 + 0.6 * pump)[:, None]
    # lead delay (dotted eighth, ping-pong)
    d = int(0.75 * BEAT * SR); L = S['lead'].copy(); echo = np.zeros_like(L)
    for i, g in enumerate((0.45, 0.3, 0.2, 0.12)):
        sh_ = d * (i + 1)
        echo[sh_:, i % 2] += L[:-sh_, (i + 1) % 2] * g if sh_ < len(L) else 0
    S['lead'] += echo
    return S


def vocals():
    """sing every part, place it, and return stems by part plus each sung word's time for the film"""
    n = int(TOTAL * SR); V = {}; words = []
    for sec, part, text, notes, voice, gain, pan, seed, speed in vocal_parts():
        y, t0 = sing.sing_line(text, notes, voice=voice, speed=speed, bpm=BPM, seed=seed + 31 * len(text),
                               vib=0.6 if part != 'lead' else 1.0)
        y = signal.resample_poly(y, 2, 1)
        if part in ('dblL', 'dblR', 'dbl', 'harm', 'bg', 'oct'):
            y = y * 1.0; t0 += np.random.default_rng(seed).uniform(-0.012, 0.012)
        tr = V.setdefault(part, np.zeros((n, 2)))
        add(tr, y * gain, bt(sec) + t0, 1.0, pan)
        if part in ('lead', 'chop'):
            for (s, d, m), w in zip(notes, text.replace(',', '').split() if False else [None] * len(notes)):
                pass
            words.append({'sec': sec, 'text': text, 'part': part, 'start': bt(sec) + notes[0][0] * BEAT,
                          'end': bt(sec) + (notes[-1][0] + notes[-1][1]) * BEAT,
                          'notes': [[bt(sec) + s * BEAT, d * BEAT, m] for s, d, m in notes]})
    return V, words


def vocal_chain(x):
    """high-pass, tame the hiss band, compress, a little presence"""
    x = signal.lfilter(*signal.butter(2, 110 / (SR / 2), 'high'), x, axis=0)
    # de-ess: 5-9 kHz band ducked where it is loud
    b, a = signal.butter(2, [5000 / (SR / 2), 9000 / (SR / 2)], 'band'); band = signal.lfilter(b, a, x, axis=0)
    env = maximum_filter1d(np.abs(band).max(1), int(0.004 * SR)); env = signal.lfilter([0.01], [1, -0.99], env)
    full = signal.lfilter([0.01], [1, -0.99], maximum_filter1d(np.abs(x).max(1), int(0.004 * SR))) + 1e-6
    duck = np.clip(1 - 1.5 * np.maximum(env / full - 0.25, 0), 0.6, 1)
    x = x - band * (1 - duck)[:, None]
    # compression (ratio 3.5, fast)
    lev = signal.lfilter([0.003], [1, -0.997], np.abs(x).max(1)) + 1e-6
    thr = np.percentile(lev[lev > lev.max() * 0.05], 60)
    g = np.where(lev > thr, (lev / thr) ** (1 / 3.5 - 1), 1.0)
    x = x * g[:, None]
    # presence (+3 dB around 3 kHz) and a breath of air
    pb, pa = signal.butter(2, [2200 / (SR / 2), 4500 / (SR / 2)], 'band')
    x = x + 0.4 * signal.lfilter(pb, pa, x, axis=0)
    return x


def lufs(st):
    y = signal.lfilter([1.53512485958697, -2.69169618940638, 1.19839281085285], [1, -1.69065929318241, 0.73248077421585], st, axis=0)
    y = signal.lfilter([1.0, -2.0, 1.0], [1, -1.99004745483398, 0.99007225036621], y, axis=0)
    blk, hop = int(0.4 * SR), int(0.1 * SR)
    c = np.cumsum(np.r_[np.zeros((1, 2)), y ** 2], 0); i = np.arange(0, len(y) - blk, hop)
    ms = ((c[i + blk] - c[i]) / blk).sum(1); l = -0.691 + 10 * np.log10(ms + 1e-12)
    g = ms[l > -70]; lg = -0.691 + 10 * np.log10(g.mean())
    return -0.691 + 10 * np.log10(ms[(l > -70) & (l > lg - 10)].mean())


def limiter(st, ceil):
    pk = maximum_filter1d(np.abs(st).max(1), int(0.004 * SR))
    env = np.maximum(signal.lfilter([1 - np.exp(-1 / (0.08 * SR))], [1, -np.exp(-1 / (0.08 * SR))], pk), pk)
    g = np.minimum(1, ceil / (env + 1e-9)); g = signal.lfilter([0.05], [1, -0.95], g)
    g = np.minimum(g, ceil / (maximum_filter1d(np.abs(st).max(1), int(0.008 * SR)) + 1e-9))
    return st * g[:, None]


AUTO = {   # stem gains by section (default 1); a tuple is (first bar's gain, last bar's gain), ramped
    'intro':   {'chords': 0.8, 'piano': 0.8},
    'verse1':  {'kick': (0.0, 0.5), 'bass': 0.55, 'hats': 0.5, 'piano': 1.0, 'clap': 0.0},
    'pre1':    {'kick': 0.6, 'bass': 0.7, 'chords': (0.35, 0.8), 'clap': (0.35, 0.9), 'piano': 0.5},
    'drop1':   {'lead': 1.6, 'chords': 0.85, 'vox': 0.9},
    'verse2':  {'kick': 0.6, 'bass': 0.65, 'hats': 0.6, 'clap': 0.5, 'piano': 0.9},
    'pre2':    {'kick': 0.65, 'bass': 0.75, 'chords': (0.35, 0.8), 'clap': (0.35, 0.9), 'piano': 0.5},
    'drop2':   {'lead': 1.6, 'chords': 0.85, 'vox': 0.9},
    'bridge':  {'kick': 0.7, 'bass': (0.3, 0.8), 'chords': (0.5, 0.9), 'piano': 1.0},
    'chorus4': {'kick': [0] * 4 + [1] * 4, 'clap': [0] * 4 + [1.1] * 4, 'hats': [0] * 4 + [1] * 4, 'bass': [0.25] * 4 + [1] * 4,
                'chords': [0.4] * 4 + [1.1] * 4, 'piano': [1.2] * 4 + [0] * 4, 'lead': [0] * 4 + [1] * 4, 'vox': [1.1] * 4 + [1] * 4},
    'outro':   {'piano': 1.0},
}


def automation(n):
    g = {k: np.ones(n) for k in ('kick', 'clap', 'hats', 'bass', 'chords', 'piano', 'lead', 'fx', 'vox')}
    for sec, nb in FORM:
        i0, i1 = int(bt(sec) * SR), min(n, int(bt(sec, nb) * SR))
        for k, v in AUTO.get(sec, {}).items():
            if isinstance(v, list):
                for b, gb in enumerate(v):
                    j0, j1 = int(bt(sec, b) * SR), min(n, int(bt(sec, b + 1) * SR)); g[k][j0:j1] = gb
            else:
                g[k][i0:i1] = np.linspace(v[0], v[1], i1 - i0) if isinstance(v, tuple) else v
    sm = int(0.03 * SR)
    for k in g:
        g[k] = np.convolve(g[k], np.ones(sm) / sm, 'same')
    return g


def chorus_mask(n):
    m = np.zeros(n, bool)
    for sec, nb in FORM:
        if sec.startswith('chorus'):
            m[int(bt(sec) * SR):min(n, int(bt(sec, nb) * SR))] = True
    return m


LEVEL = {'kick': -15.5, 'clap': -21.0, 'hats': -26.0, 'bass': -18.5, 'chords': -21.0, 'piano': -21.0, 'lead': -23.0, 'fx': -27.0,
         'vox': -12.0}


def main():
    os.makedirs(OUT, exist_ok=True)
    print('bars', NBARS, 'length', round(TOTAL, 1), 's', flush=True)
    V, words = vocals()
    json.dump({'bpm': BPM, 'form': FORM, 'start': START, 'lines': words}, open(f'{OUT}/lyrics.json', 'w'), indent=1)
    print('vocals sung', {k: round(float(np.abs(v).max()), 2) for k, v in V.items()}, flush=True)
    S = arrange()
    vox = sum(V.values())
    vox = vocal_chain(vox)
    plate = reverb_ir(2.4, 7000); dl = int(0.75 * BEAT * SR)
    wet = np.stack([signal.fftconvolve(vox[:, c], plate[:, c])[:len(vox)] for c in range(2)], -1)
    dly = np.zeros_like(vox); dly[dl:] = vox[:-dl][:, ::-1] * 0.5; dly[2 * dl:] += vox[:-2 * dl] * 0.25
    vox_bus = vox + 0.22 * wet + 0.13 * dly
    S['vox'] = vox_bus
    # each stem to its level (loudness while it plays), then the bus
    gains = {}
    mix = np.zeros_like(vox_bus)
    AU = automation(len(vox_bus)); CM = chorus_mask(len(vox_bus))
    for k, st in S.items():
        ref = st[CM] if k in ('kick', 'clap', 'hats', 'bass', 'chords', 'vox') else st
        g = 10 ** ((LEVEL[k] - lufs(ref)) / 20); gains[k] = round(float(20 * np.log10(g)), 1)
        S[k] = st * g * AU[k][:, None]; mix += S[k]
    room = reverb_ir(1.2, 5000, seed=5)
    music = mix - S['vox']
    mix = mix + 0.08 * np.stack([signal.fftconvolve(music[:, c], room[:, c])[:len(mix)] for c in range(2)], -1)
    # master: gentle glue (slow compression), then the limiter to a pop level
    lev = signal.lfilter([0.0005], [1, -0.9995], np.abs(mix).max(1)) + 1e-6; thr = np.percentile(lev, 70)
    mix = mix * np.where(lev > thr, (lev / thr) ** (1 / 2 - 1), 1.0)[:, None]
    mix = signal.lfilter(*signal.butter(2, 32 / (SR / 2), 'high'), mix, axis=0)
    lo = signal.lfilter(*signal.butter(2, 70 / (SR / 2), 'low'), mix, axis=0)
    hi = signal.lfilter(*signal.butter(1, 5000 / (SR / 2), 'high'), mix, axis=0)
    mix = mix - 0.25 * lo + 0.55 * hi                      # about -2.5 dB under 70 Hz, +3.8 dB above 5 kHz
    for _ in range(3):
        mix = limiter(mix * 10 ** ((-10.0 - lufs(mix)) / 20), 0.89)
    fade = int(3 * SR); mix[-fade:] *= np.linspace(1, 0, fade)[:, None] ** 1.5
    np.save(f'{OUT}/mix.npy', mix.astype(np.float32))
    np.savez_compressed(f'{OUT}/stems.npz', **{k: v.astype(np.float16) for k, v in S.items()})
    import soundfile as sf
    sf.write(f'{OUT}/play-it-back.wav', mix, SR, subtype='PCM_24')
    sf.write(f'{OUT}/vox.wav', S['vox'], SR, subtype='PCM_24')
    print('gains dB', gains); print('LUFS', round(lufs(mix), 2), 'peak', round(float(np.abs(mix).max()), 3))


if __name__ == '__main__':
    main()
