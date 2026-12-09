#!/usr/bin/env python3
"""Undo - the fifth single. "I can undo anything / anything but you."

Hook first, one key (D major / B minor, G D A Bm), a whole step up for the last chorus; dance-pop, 120 bpm. The drop is a chant
("anything but you") stacked wide for a crowd, answered by the voice as an instrument. The song's one trick: at the bridge the whole
track hits undo, rewinding (reversed, speeding up) back through the last chorus, and the voice decides "I'd write it the same".
Choruses one and two end "but I can't erase you", falling to B; the last ends "I'd never undo you", rising to the major.
Everything made from numbers; the drums and synths come from Play It Back's module, the voice is sing.py.
Run: python3 video/undo/undo.py  ->  out/undo/undo.wav (+ stems, lyrics.json for the film)
"""
import os, sys, json, importlib.util
import numpy as np
from scipy import signal
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, 'video', 'playback'))
import sing
_spec = importlib.util.spec_from_file_location('pb', os.path.join(ROOT, 'video', 'playback', 'song.py'))
pb = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(pb)

OUT = os.path.join(ROOT, 'out', 'undo')
SR = pb.SR; BPM = 120.0; BEAT = 60 / BPM; BAR = 4 * BEAT
M = pb.M
Fs4, G4, A4, B4, Cs5, D5, E5, Fs5 = 66, 67, 69, 71, 73, 74, 76, 78
CH = {'G': (43, [55, 59, 62]), 'D': (38, [57, 62, 66]), 'A': (45, [57, 61, 64]), 'Bm': (47, [59, 62, 66]),
      'Em': (40, [55, 59, 64])}
PCS = {'G': (7, 11, 2), 'D': (2, 6, 9), 'A': (9, 1, 4), 'Bm': (11, 2, 6), 'Em': (4, 7, 11)}
LOOP = ['G', 'D', 'A', 'Bm']

FORM = [('intro', 4), ('verse1', 8), ('pre1', 4), ('chorus1', 8), ('drop1', 8), ('verse2', 8), ('pre2', 4), ('chorus2', 8),
        ('drop2', 4), ('bridge', 8), ('chorus3', 8), ('drop3', 4), ('outro', 2)]
START = {}; _b = 0
for _n, _l in FORM:
    START[_n] = _b; _b += _l
NBARS = _b
TOTAL = NBARS * BAR + 3.0
TR = {'chorus3': 2, 'drop3': 2, 'outro': 2}             # the lift: a whole step up for the last chorus
REWIND_BARS = 2                                         # the bridge opens with the undo: two bars of the song going backwards


def kind(sec):
    return ''.join(c for c in sec if not c.isdigit())


def chords_of(sec):
    n = dict(FORM)[sec]
    if kind(sec) == 'pre':
        return ['G', 'A', 'Bm', 'A']
    if sec == 'outro':
        return ['G', 'D']
    return [LOOP[i % 4] for i in range(n)]


def bt(sec, bar=0, beat=0.0):
    return (START[sec] + bar) * BAR + beat * BEAT


# ---------------------------------------------------------------- words and tune (beats from the section's start)
sh = lambda ns, b: [(s + b, d, m) for s, d, m in ns]


def fit(text, start, contour, end, speed=0.9):
    """eighth notes from `start`, one per syllable, the contour stretched over them; the last syllable holds to `end`"""
    n = sing.count(text, speed=speed)
    ns = [(start + .5 * i, .5, contour[int(round(i * (len(contour) - 1) / max(n - 1, 1)))]) for i in range(n)]
    s, d, m = ns[-1]; ns[-1] = (s, max(.5, end - s), m)
    return ns


VC = [[Fs4, A4, B4, A4, Fs4, A4, B4], [Fs4, A4, B4, D5, Cs5, B4, A4], [B4, B4, D5, D5, E5, D5, Cs5, B4], [D5, Cs5, B4, A4, B4, A4, Fs4]]
VERSE1 = ["Every word I shouldn't say", "I can take it back in time", "every message, every mistake", "gone before you read the line"]
VERSE2 = ["I can mend a broken song", "I can make the wrong thing right", "I could take the whole night back", "but I'd only lose the night"]
PRE = [("I can rewind it", [(0, .5, A4), (.5, .5, A4), (1, .5, B4), (1.5, 1.5, D5), (3, .5, B4)]),
       ("I can erase it", [(4, .5, A4), (4.5, .5, A4), (5, .5, B4), (5.5, 1.5, E5), (7, .5, D5)]),
       ("make it never happen", [(8, .5, B4), (8.5, .5, B4), (9, .5, D5), (9.5, .5, Cs5), (10, .5, D5), (10.5, 1.5, E5)]),
       ("but not you", [(12, .5, D5), (12.5, .5, Cs5), (13, 1.5, B4)])]
# the hook: "I can un-" is the pickup, "DO" on the downbeat; "YOU" held on the top note, an open mouth
UNDO = [(-1, .5, A4), (-.5, .5, A4), (0, 1, D5), (1, .5, D5), (1.5, .5, Cs5), (2, .5, B4), (2.5, 1.5, B4)]
BUT = [(5, .5, A4), (5.5, .5, B4), (6, .5, Cs5), (6.5, .5, D5), (7, 3, E5)]
WRONG = [(10.5, .5, E5), (11, .5, D5), (11.5, .5, Cs5), (12, .5, D5), (12.5, .5, Cs5), (13, 1, B4)]
CANT = [(26.5, .5, A4), (27, .5, B4), (27.5, .5, D5), (28, .5, E5), (28.5, .5, D5), (29, 3, B4)]
WANT = [(26, .5, A4), (26.5, .5, B4), (27, .5, D5), (27.5, .5, D5), (28, .5, E5), (28.5, 3.5, D5)]


def chorus(last=False):
    end = ("I'd never undo you", WANT) if last else ("but I can't erase you", CANT)
    return [("I can undo anything", UNDO), ("anything but you", BUT), ("every word, every wrong", WRONG),
            ("I can undo anything", sh(UNDO, 16)), ("anything but you", sh(BUT, 16)), end]


# the drop: the chant, two bars a phrase, then the voice as an instrument answers (one held tone, sing.hold)
CHANT = [(0, .5, A4), (.5, .5, B4), (1, .5, Cs5), (1.5, .5, D5), (2, 2, E5)]
def drop_riff(b):
    alt = (b // 2) % 2
    return [(4, 1, E5, 'o'), (5, 1, D5, 'o'), (6, 2, B4 if not alt else Cs5, 'a')]


BRIDGE = ["I went back to the start", "I could change every line", "and I'd write it the same"]
BC = [[A4, A4, B4, A4, Fs4, Fs4], [A4, A4, B4, D5, Cs5, B4], [D5, D5, E5, D5, Cs5, D5]]
OUTRO = ("anything but you", [(1, .5, A4), (1.5, .5, B4), (2, .5, Cs5), (2.5, .5, D5), (3, 4.5, E5)])
SCALE = [0, 2, 4, 5, 7, 9, 11]                          # D major


def third_up(m):
    pc = (m - 2) % 12; o = m - pc
    i = min(range(7), key=lambda k: abs(SCALE[k] - pc)); j = i + 2
    return o + SCALE[j % 7] + 12 * (j // 7)


def vocal_parts():
    """(section, part, text, notes, voice, gain, pan, seed, speed)"""
    P = []
    for sec, lines in (('verse1', VERSE1), ('verse2', VERSE2)):
        for i, t in enumerate(lines):
            n = fit(t, .5 + 8 * i, VC[i], 7.5 + 8 * i)
            P.append((sec, 'lead', t, n, 'af_heart', 1.0, 0.0, 2 + i, 0.9))
            if sec == 'verse2' or i >= 2:
                P.append((sec, 'dblL', t, n, 'af_heart', 0.3, -0.4, 12 + i, 0.88))
    for sec in ('pre1', 'pre2'):
        for t, n in PRE:
            P.append((sec, 'lead', t, n, 'af_heart', 1.0, 0.0, 4, 0.9))
            P.append((sec, 'dblL', t, n, 'af_heart', 0.35, -0.6, 5, 0.87))
    for sec in ('chorus1', 'chorus2', 'chorus3'):
        tr = TR.get(sec, 0)
        for t, n in chorus(sec == 'chorus3'):
            n = [(s, d, m + tr) for s, d, m in n]
            P.append((sec, 'lead', t, n, 'af_heart', 1.0, 0.0, 7, 0.9))
            P.append((sec, 'dblL', t, n, 'af_heart', 0.32, -0.5, 8, 0.9))       # the hook stays tight (I Don't Need Air)
            if t.startswith('every'):
                P.append((sec, 'dblR', t, n, 'af_bella', 0.35, 0.6, 9, 0.9))
                P.append((sec, 'harm', t, [(s, d, third_up(m - tr) + tr) for s, d, m in n], 'af_bella', 0.25, 0.35, 10, 0.9))
    for sec in ('drop1', 'drop2', 'drop3'):
        tr = TR.get(sec, 0)
        for b in range(0, dict(FORM)[sec], 2):
            n = [(s + 4 * b, d, m + tr) for s, d, m in CHANT]
            P.append((sec, 'chop', 'anything but you', n, 'af_heart', 0.9, 0.0, 50 + b, 0.9))
            for j, (v, pan) in enumerate((('af_bella', -0.8), ('af_heart', 0.8), ('af_nicole', -0.4), ('af_bella', 0.4))):
                P.append((sec, 'crowd', 'anything but you', [(s, d, m - (12 if j == 3 else 0)) for s, d, m in n], v, 0.3, pan,
                          60 + 7 * j + b, 0.88 + 0.02 * j))
    for i, t in enumerate(BRIDGE):
        n = fit(t, 8.5 + 8 * i, BC[i], 14 + 8 * i, speed=0.88)
        P.append(('bridge', 'lead', t, n, 'af_heart', 1.0, 0.0, 70 + i, 0.88))
    t, n = OUTRO
    P.append(('outro', 'lead', t, [(s, d, m + 2) for s, d, m in n], 'af_heart', 1.0, 0.0, 80, 0.9))
    P.append(('outro', 'dblL', t, [(s, d, m + 2) for s, d, m in n], 'af_heart', 0.3, -0.5, 81, 0.9))
    return P


def holds():
    """(name, section, segs relative to that section, voice, gain, pan, seed)"""
    H = []
    for sec in ('drop1', 'drop2', 'drop3'):
        tr = TR.get(sec, 0)
        for b in range(0, dict(FORM)[sec], 2):
            segs = [(s + 4 * b, d, m + tr, v) for s, d, m, v in drop_riff(b)]
            H.append((f'riff-{sec}-{b}', sec, segs, 'af_heart', 0.85, 0.0, 90 + b))
            H.append((f'riff-{sec}-{b}-dbl', sec, segs, 'af_bella', 0.4, 0.55, 100 + b))
    return H


# ---------------------------------------------------------------- the band
rng = np.random.default_rng(120)
tt = pb.tt
add = pb.add
duck = pb.duck


def snare():
    n = int(0.35 * SR); t = tt(n)
    nz = signal.lfilter(*signal.butter(2, [1200 / (SR / 2), 8000 / (SR / 2)], 'band'), rng.normal(0, 1, n)) * np.exp(-t / 0.08)
    body = np.sin(2 * np.pi * (190 + 50 * np.exp(-t / 0.01)) * t) * np.exp(-t / 0.05)
    return np.tanh(1.3 * (nz * 0.9 + body * 0.6)) * 0.8


def stomp():
    """the drop's crowd hit under each DO: a low thud and a wide clap"""
    n = int(0.4 * SR); t = tt(n)
    y = np.sin(2 * np.pi * (60 + 80 * np.exp(-t / 0.02)) * t) * np.exp(-t / 0.12)
    nz = signal.lfilter(*signal.butter(2, [900 / (SR / 2), 6000 / (SR / 2)], 'band'), rng.normal(0, 1, n)) * np.exp(-t / 0.05)
    return np.tanh(1.5 * (y + 0.7 * nz)) * 0.8


def arrange():
    n = int(TOTAL * SR)
    S = {k: np.zeros((n, 2)) for k in ('kick', 'snare', 'hats', 'bass', 'chords', 'arp', 'fx')}
    K, SN, HC, HO, CL, ST = pb.kick(), snare(), pb.hat(), pb.hat(True), pb.clap(), stomp()
    pump = np.ones(n)
    for sec, nb in FORM:
        k = kind(sec); chs = chords_of(sec); tr = TR.get(sec, 0)
        for b in range(nb):
            t0 = bt(sec, b); ch = CH[chs[b]]; root = ch[0] + tr; tri = [m + tr for m in ch[1]]
            stop = (k == 'pre' and b == 3)
            rew = sec == 'bridge' and b < REWIND_BARS                 # the undo: nothing but the song going backwards
            if rew:
                continue
            four = k in ('chorus', 'drop') or (k == 'verse' and b >= 4) or (sec == 'bridge' and b >= 7) or (k == 'pre' and not stop)
            if sec == 'verse1' and b >= 4 or sec == 'verse2':
                four = True
            if k == 'intro' and b >= 2:
                four = True
            if four:
                for q in range(4):
                    add(S['kick'], K, t0 + q * BEAT); duck(pump, t0 + q * BEAT)
            elif k == 'verse':
                for q in (0, 2.5):
                    add(S['kick'], K, t0 + q * BEAT, 0.9); duck(pump, t0 + q * BEAT)
            if (k in ('verse', 'pre', 'chorus', 'drop') and not stop and not (sec == 'verse1' and b < 2)) or (sec == 'bridge' and b >= 7):
                for q in (1, 3):
                    add(S['snare'], CL if k == 'verse' else SN, t0 + q * BEAT, 0.9)
                    if k in ('chorus', 'drop'):
                        add(S['snare'], CL, t0 + q * BEAT, 0.5, 0.2)
            if k == 'drop':
                for q in (.5, 2.5) if b % 2 == 0 else ():
                    add(S['snare'], ST, t0 + q * BEAT, 0.9)
            if k in ('chorus', 'drop', 'verse') or (sec == 'bridge' and b >= 7):
                for q in range(4):
                    add(S['hats'], HO if k in ('drop', 'chorus') else HC, t0 + (q + .5) * BEAT, 0.8, 0.25)
                if k in ('drop', 'chorus') or sec == 'verse2':
                    for q in range(16):
                        add(S['hats'], HC, t0 + q * BEAT / 4, 0.25 + 0.2 * (q % 4 == 2), -0.3)
            if k == 'pre' and b == 2:
                for q in range(8):
                    add(S['snare'], SN, t0 + q * BAR / 8, 0.15 + 0.45 * q / 8)
            if sec == 'bridge' and b >= 7:
                for q in range(16):
                    div = 16
                    add(S['snare'], SN, t0 + q * BAR / div, 0.06 + 0.3 * q / div)
            # bass: offbeat eighths in the chorus and drop, a held note in the verse, sparse in the bridge
            if k in ('chorus', 'drop'):
                for q in range(8):
                    add(S['bass'], pb.bass_note(root + 12 * (q % 2 == 1 and k == 'drop'), int(BEAT * 0.45 * SR), 700),
                        t0 + q * BEAT / 2, 1.0 if q % 2 else 0.8)
            elif (k in ('verse', 'pre') and not stop and not (sec == 'verse1' and b < 2)) or (sec == 'bridge' and b >= 4) or k == 'outro':
                for q, L in ((0, 1.4), (1.5, .4), (2, 1.9)):
                    add(S['bass'], pb.bass_note(root, int(L * BEAT * SR), 320), t0 + q * BEAT, 0.9)
            # pads
            if k in ('chorus', 'drop'):
                add(S['chords'], pb.supersaw_chord([m + 12 for m in tri], int(BAR * SR), 4200 if k == 'drop' else 3400), t0, 1.0)
            elif k == 'pre' and not stop:
                add(S['chords'], pb.supersaw_chord([m + 12 for m in tri], int(BAR * SR), 900 + 900 * b), t0, 0.8)
            elif k == 'bridge':
                add(S['chords'], pb.supersaw_chord(tri, int(BAR * SR), 600 + 300 * b), t0, 0.6)
            elif k == 'intro':
                add(S['chords'], pb.supersaw_chord([m + 12 for m in tri], int(BAR * SR), 500 + 400 * b), t0, 0.5)
            elif k == 'verse':
                add(S['chords'], pb.supersaw_chord(tri, int(BAR * SR), 800), t0, 0.5)
            elif k == 'outro':
                add(S['chords'], pb.supersaw_chord([m + 12 for m in tri], int(BAR * SR * (2 if b == 1 else 1)), 2400), t0, 0.8)
            # the pluck: a rising-falling figure through the chord; rests under the chorus's last line
            if (k in ('verse', 'chorus', 'intro') and not (sec == 'verse1' and b < 2) and not (k == 'chorus' and b >= 6)) \
                    or (k == 'pre' and not stop) or k == 'drop':
                seq = [tri[0] + 12, tri[1] + 12, tri[2] + 12, tri[1] + 24, tri[2] + 12, tri[1] + 12, tri[2] + 12, tri[0] + 24]
                for q in range(8):
                    add(S['arp'], pb.pluck(seq[q], int(0.3 * SR)), t0 + q * BEAT / 2, 0.55 + 0.2 * (q % 4 == 0),
                        0.35 * (1 if q % 2 else -1))
        if k == 'pre':
            r = pb.noise_riser(int(3 * BAR * SR)); add(S['fx'], np.stack([r, r], -1), bt(sec), 0.45)
        if k in ('chorus', 'drop'):
            add(S['fx'], pb.impact(int(3 * SR)), bt(sec), 0.9)
        if k == 'chorus':
            r = pb.noise_riser(int(0.5 * BAR * SR)); add(S['fx'], np.stack([r, r], -1), bt(sec, 7, 2), 0.45)
        if sec == 'bridge':
            r = pb.noise_riser(int(1.0 * BAR * SR)); add(S['fx'], np.stack([r, r], -1), bt(sec, 7), 0.35)
    for k in ('chords', 'bass', 'arp'):
        S[k] *= pump[:, None]
    d = int(0.75 * BEAT * SR); L = S['arp'].copy()
    for i, g in enumerate((0.35, 0.2, 0.1)):
        s_ = d * (i + 1); S['arp'][s_:, i % 2] += L[:-s_, (i + 1) % 2] * g
    return S


def vocals():
    n = int(TOTAL * SR); V = {}; lines = []
    for sec, part, text, notes, voice, gain, pan, seed, speed in vocal_parts():
        y, t0 = sing.sing_line(text, notes, voice=voice, speed=speed, bpm=BPM, seed=seed + 31 * len(text),
                               vib=1.0 if part in ('lead', 'chop') else 0.6)
        y = signal.resample_poly(y, 2, 1)
        if part not in ('lead', 'chop'):
            t0 += np.random.default_rng(seed).uniform(-0.015, 0.015)
        tr = V.setdefault({'chop': 'chop', 'crowd': 'chop'}.get(part, 'vox'), np.zeros((n, 2)))
        add(tr, y * gain, bt(sec) + t0, 1.0, pan)
        if part in ('lead', 'chop'):
            lines.append({'sec': sec, 'text': text, 'part': part,
                          'notes': [[bt(sec) + s * BEAT, d * BEAT, m] for s, d, m in notes]})
    return V, lines


def held():
    n = int(TOTAL * SR); Hd = np.zeros((n, 2)); spans = []
    for name, sec, segs, voice, gain, pan, seed in holds():
        y = sing.hold(segs, voice=voice, bpm=BPM, seed=seed, vib=0.8 if 'dbl' in name else 1.0)
        y = signal.resample_poly(y, 2, 1)
        t0 = bt(sec, 0, segs[0][0])
        add(Hd, y * gain, t0, 1.0, pan)
        if not name.endswith('dbl'):
            spans.append({'name': name, 'start': t0, 'end': t0 + len(y) / SR,
                          'segs': [[bt(sec, 0, s), d * BEAT, m, v] for s, d, m, v in segs]})
    return Hd, spans


def rewind(mix):
    """the undo: the song so far, backwards, from the bridge, the playhead speeding from 1x to 16x.
    Returns the audio and, for the film, the song time the playhead reads at each output sample (every 10 ms)."""
    T = REWIND_BARS * BAR; n = int(T * SR); t = np.arange(n) / SR
    speed = 1 + 15 * (t / T) ** 2
    pos = bt('bridge') * SR - np.cumsum(speed)
    pos = np.clip(pos, 0, len(mix) - 2); i0 = pos.astype(int); w = (pos - i0)[:, None]
    y = mix[i0] * (1 - w) + mix[i0 + 1] * w
    y = signal.lfilter(*signal.butter(2, 6500 / (SR / 2), 'low'), y, axis=0)     # tape is dull going backwards
    y *= np.minimum(1, t / 0.02)[:, None] * np.minimum(1, (T - t) / 0.03)[:, None]
    head = [round(float(p) / SR, 3) for p in pos[::SR // 100]]
    return y, head


AUTO = {
    'intro': {'chords': (0.3, 0.8), 'kick': [0, 0, 0.6, 0.7]},
    'verse1': {'bass': 0.7, 'hats': 0.5, 'chords': 0.8, 'arp': (0.35, 0.7), 'snare': 0.7, 'kick': 0.75},
    'pre1': {'bass': 0.75, 'chords': (0.35, 0.8), 'snare': (0.4, 0.9), 'arp': 0.55, 'kick': 0.75},
    'verse2': {'bass': 0.75, 'hats': 0.7, 'snare': 0.75, 'chords': 0.7, 'arp': 0.5, 'kick': 0.8},
    'pre2': {'bass': 0.75, 'chords': (0.35, 0.8), 'snare': (0.4, 0.9), 'arp': 0.55, 'kick': 0.75},
    'drop1': {'arp': 0.8},
    'drop2': {'arp': 0.85},
    'bridge': {'bass': (0.3, 0.7), 'chords': (0.5, 0.9), 'snare': 1.0},
    'outro': {'chords': [1, 0.8], 'bass': [1, 0.6]},
}


def automation(n):
    g = {k: np.ones(n) for k in ('kick', 'snare', 'hats', 'bass', 'chords', 'arp', 'fx', 'vox', 'chop', 'hold')}
    for sec, nb in FORM:
        i0, i1 = int(bt(sec) * SR), min(n, int(bt(sec, nb) * SR))
        for k, v in AUTO.get(sec, {}).items():
            if isinstance(v, list):
                for b, gb in enumerate(v):
                    g[k][int(bt(sec, b) * SR):min(n, int(bt(sec, b + 1) * SR))] = gb
            else:
                g[k][i0:i1] = np.linspace(v[0], v[1], i1 - i0) if isinstance(v, tuple) else v
    sm = int(0.03 * SR)
    for k in g:
        g[k] = np.convolve(g[k], np.ones(sm) / sm, 'same')
    return g


def mask(n, kinds):
    m = np.zeros(n, bool)
    for sec, nb in FORM:
        if kind(sec) in kinds:
            m[int(bt(sec) * SR):min(n, int(bt(sec, nb) * SR))] = True
    return m


LEVEL = {'kick': -15.0, 'snare': -20.5, 'hats': -27.0, 'bass': -17.5, 'chords': -21.5, 'arp': -23.5, 'fx': -27.0,
         'vox': -11.5, 'chop': -12.0, 'hold': -13.5}


def main():
    os.makedirs(OUT, exist_ok=True)
    print('bars', NBARS, 'length', round(TOTAL, 1), 's', flush=True)
    V, lines = vocals(); print('sung', flush=True)
    Hd, spans = held(); print('held', flush=True)
    S = arrange()
    n = len(Hd)
    plate = pb.reverb_ir(2.4, 7000); dl = int(0.75 * BEAT * SR)
    def bus(x, wet_amt, ir, dly_amt):
        x = pb.vocal_chain(x)
        wet = np.stack([signal.fftconvolve(x[:, c], ir[:, c])[:len(x)] for c in range(2)], -1)
        d = np.zeros_like(x); d[dl:] = x[:-dl][:, ::-1] * 0.5; d[2 * dl:] += x[:-2 * dl] * 0.25
        return x + wet_amt * wet + dly_amt * d
    S['vox'] = bus(V['vox'], 0.15, plate, 0.05)
    S['chop'] = bus(V['chop'], 0.2, plate, 0.04)
    S['hold'] = bus(Hd, 0.3, plate, 0.15)
    lead = np.abs(V['vox'] + V['chop']).max(1); env = pb.maximum_filter1d(lead, int(0.03 * SR))
    env = signal.lfilter([0.02], [1, -0.98], env); env = np.clip(env / (np.percentile(env[env > 1e-4], 50) + 1e-9), 0, 1)
    duckg = 10 ** (-5.0 * env / 20)
    for k in ('kick', 'snare', 'hats', 'fx'):
        hi = signal.lfilter(*signal.butter(2, 1000 / (SR / 2), 'high'), S[k], axis=0)
        S[k] = S[k] - hi * (1 - duckg)[:, None]
    gains = {}; mix = np.zeros((n, 2)); AU = automation(n)
    CM = mask(n, ('chorus',)); DM = mask(n, ('drop',))
    for k, st in S.items():
        ref = st[CM] if k in ('kick', 'snare', 'hats', 'bass', 'chords', 'vox') else (st[DM] if k in ('hold', 'chop') else st)
        g = 10 ** ((LEVEL[k] - pb.lufs(ref)) / 20); gains[k] = round(float(20 * np.log10(g)), 1)
        S[k] = st * g * AU[k][:, None]; mix += S[k]
    room = pb.reverb_ir(1.2, 5000, seed=5); music = mix - S['vox'] - S['chop'] - S['hold']
    mix = mix + 0.07 * np.stack([signal.fftconvolve(music[:, c], room[:, c])[:n] for c in range(2)], -1)
    # the undo goes in after the mix, so it rewinds the song as heard
    rw, head = rewind(mix); i = int(bt('bridge') * SR); mix[i:i + len(rw)] += rw
    S['fx'][i:i + len(rw)] += rw                       # (kept with the fx stem, so the stems still sum to the mix)
    lev = signal.lfilter([0.0005], [1, -0.9995], np.abs(mix).max(1)) + 1e-6; thr = np.percentile(lev, 70)
    mix = mix * np.where(lev > thr, (lev / thr) ** (1 / 2 - 1), 1.0)[:, None]
    mix = signal.lfilter(*signal.butter(2, 32 / (SR / 2), 'high'), mix, axis=0)
    lo = signal.lfilter(*signal.butter(2, 70 / (SR / 2), 'low'), mix, axis=0)
    hi = signal.lfilter(*signal.butter(1, 5000 / (SR / 2), 'high'), mix, axis=0)
    mix = mix - 0.25 * lo + 0.5 * hi
    for _ in range(3):
        mix = pb.limiter(mix * 10 ** ((-10.0 - pb.lufs(mix)) / 20), 0.89)
    cut = int(bt('outro', 2) * SR) + int(1.5 * SR); r = int(0.4 * SR)
    mix[cut:cut + r] *= np.linspace(1, 0, r)[:, None]; mix[cut + r:] = 0
    json.dump({'bpm': BPM, 'form': FORM, 'start': START, 'lines': lines, 'holds': spans, 'tr': TR,
               'rewind': {'start': bt('bridge'), 'end': bt('bridge', REWIND_BARS), 'head': head}, 'cut': (cut + r) / SR},
              open(f'{OUT}/lyrics.json', 'w'), indent=1)
    np.save(f'{OUT}/mix.npy', mix.astype(np.float32))
    np.savez_compressed(f'{OUT}/stems.npz', **{k: v.astype(np.float16) for k, v in S.items()})
    import soundfile as sf
    sf.write(f'{OUT}/undo.wav', mix, SR, subtype='PCM_24')
    print('gains dB', gains); print('LUFS', round(pb.lufs(mix), 2), 'peak', round(float(np.abs(mix).max()), 3))


if __name__ == '__main__':
    main()
