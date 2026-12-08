#!/usr/bin/env python3
"""Higher - the third single. The key change that never stops.

Pop's oldest lift is the last chorus up a key. Here every bar of every chorus is a key change, 48 in the song, and they can go
on for ever: the voice and the chords are SHEPARD tones. Each note sounds in every octave at once, weighted by a bell over
pitch, so as the melody climbs the top octaves fade out and new ones fade in at the bottom. The ear hears it rise without end.
A singer cannot do this; it takes five octaves of one voice at once. The bridge says what it is: going round, and up.
124 bpm, starting in C major, ending 48 semitones (four octaves) "higher", in C again.
Run: python3 video/higher/higher.py  ->  out/higher/higher.wav (+ stems and lyrics.json for the film)
"""
import os, sys, json, importlib.util
import numpy as np
from scipy import signal
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, 'video', 'playback'))
import sing
_spec = importlib.util.spec_from_file_location('pb', os.path.join(ROOT, 'video', 'playback', 'song.py'))
pb = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(pb)
_spec = importlib.util.spec_from_file_location('air', os.path.join(ROOT, 'video', 'noair', 'air.py'))
air = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(air)

OUT = os.path.join(ROOT, 'out', 'higher')
SR = pb.SR; BPM = 124.0; BEAT = 60 / BPM; BAR = 4 * BEAT
add, duck, tt = pb.add, pb.duck, pb.tt

FORM = [('intro', 4), ('verse1', 8), ('pre1', 4), ('chorus1', 8), ('drop1', 8), ('verse2', 8), ('pre2', 4), ('chorus2', 8),
        ('drop2', 4), ('bridge', 8), ('chorus3', 16), ('outro', 4)]
START = {}; _b = 0
for _n, _l in FORM:
    START[_n] = _b; _b += _l
NBARS = _b
TOTAL = NBARS * BAR + 2.0


def kind(sec):
    return ''.join(c for c in sec if not c.isdigit())


def bt(sec, bar=0, beat=0.0):
    return (START[sec] + bar) * BAR + beat * BEAT


# ---------------------------------------------------------------- the climb: the key of every bar, in semitones above C
KEY = []
for sec, nb in FORM:
    k = kind(sec)
    for b in range(nb):
        if sec == 'intro':
            KEY.append(b - 4)                          # the intro climbs into C
        elif sec == 'verse1':
            KEY.append(0)
        elif k in ('chorus', 'drop', 'outro'):
            KEY.append(KEY[-1] + 1)                    # every bar a key change
        else:
            KEY.append(KEY[-1] if KEY else 0)          # verses, pre-choruses and the bridge stay where the climb left them


def key_at(sec, bar):
    return KEY[START[sec] + bar]


SCALE = {'I': (0, 4, 7), 'vi': (9, 0, 4), 'IV': (5, 9, 0), 'V': (7, 11, 2)}
ROOT_OF = {'I': 0, 'vi': 9, 'IV': 5, 'V': 7}


def chord_of(sec, b):
    k = kind(sec)
    if k == 'verse':
        return ['I', 'vi', 'IV', 'V'][b % 4]
    if k == 'pre':
        return ['IV', 'V'][b % 2]
    if k == 'bridge':
        return ['vi', 'IV', 'I', 'V'][b % 4]
    return 'I'


# ---------------------------------------------------------------- Shepard: every note in every octave, weighted by a bell
V_CENTER, V_SIG = 67.0, 8.0                           # the voice's bell (G4)
P_CENTER, P_SIG = 62.0, 11.0                          # the pads' and plucks' bell


def bell(p, c=V_CENTER, s=V_SIG):
    return np.exp(-0.5 * ((np.asarray(p, float) - c) / s) ** 2)


def layers(pitches, c=V_CENTER, s=V_SIG, floor=0.04):
    """the octave shifts j at which some note of this phrase weighs more than floor"""
    lo, hi = min(pitches), max(pitches)
    js = range(int(np.floor((c - 3.2 * s - hi) / 12)), int(np.ceil((c + 3.2 * s - lo) / 12)) + 1)
    return [j for j in js if max(bell([p + 12 * j for p in pitches], c, s)) > floor]


def sing_shepard(text, notes, voice='af_heart', seed=0, speed=0.9, vib=1.0):
    """notes in absolute (unwrapped) pitch; returns (audio at sing.SR, t0)"""
    out = None; t0 = None
    for j in layers([m for s, d, m in notes]):
        nj = [(s, d, m + 12 * j) for s, d, m in notes]
        y, t0 = sing.sing_line(text, nj, voice=voice, speed=speed, bpm=BPM, seed=seed + 7 * (j + 10), vib=vib)
        ts = np.arange(len(y)) / sing.SR + t0
        cen = np.array([(s + d / 2) * BEAT for s, d, m in nj]); w = bell([m for s, d, m in nj])
        g = np.interp(ts, cen, w)
        out = y * g if out is None else (np.pad(out, (0, max(0, len(y) - len(out)))) + np.pad(y * g, (0, max(0, len(out) - len(y)))))
    return out, t0


def hold_shepard(segs, voice='af_heart', seed=0, glide=0.35):
    """sing.hold in every octave: segs = [(beat, beats, absolute midi, vowel)]; returns audio at sing.SR from segs[0]"""
    b0 = segs[0][0]; T = (segs[-1][0] + segs[-1][1] - b0) * BEAT
    out = None
    for j in layers([m for s, d, m, v in segs]):
        sj = [(s, d, m + 12 * j, v) for s, d, m, v in segs]
        y = sing.hold(sj, voice=voice, bpm=BPM, seed=seed + 5 * (j + 10), glide=glide, morph=0.25)
        ts = np.arange(len(y)) / sing.SR
        p = np.zeros(len(ts))
        for s, d, m, v in sj:
            p[ts >= (s - b0) * BEAT] = m
        a = np.exp(-1 / (glide * sing.SR)); p = signal.lfilter([1 - a], [1, -a], p - p[0]) + p[0]
        y = y * bell(p)
        out = y if out is None else out + y[:len(out)]
    return out


# ---------------------------------------------------------------- words and tunes
# verses and pre-choruses: melodies written in C (60 = C4), transposed to the key the climb left them in (mod 12)
VERSE_T = [[(.5, .5, 64), (1, .5, 64), (1.5, .5, 67), (2, .5, 64), (2.5, .5, 62), (3, .5, 60), (3.5, .5, 62), (4, 2.5, 64)],
           [(8.5, .5, 64), (9, .5, 64), (9.5, .5, 67), (10, .5, 64), (10.5, .5, 62), (11, .5, 60), (11.5, 3, 67)],
           [(16.5, .5, 64), (17, .5, 64), (17.5, .5, 67), (18, .5, 69), (18.5, .5, 67), (19, .5, 64), (19.5, 2.5, 64)],
           [(24.5, .5, 65), (25, .5, 65), (25.5, .5, 65), (26, .5, 64), (26.5, .5, 62), (27, .5, 60), (27.5, 3, 62)]]
VERSE1 = ["Every singer has a ceiling", "every voice runs out of sky", "every song gets one key change", "near the end, to make you cry"]
VERSE2 = ["Now you're waiting for the top note", "waiting for the final key", "but there's one above the last",
          "and another after that"]
BRIDGE = ["Maybe I'm just going round", "back to where I always start", "but it sounds like going up", "and it's going up for you"]
BRIDGE_T = [[(s, d, m - 3) for s, d, m in VERSE_T[1]], [(s, d, m - 3) for s, d, m in VERSE_T[1]],
            [(s, d, m) for s, d, m in VERSE_T[1]], [(s, d, m + 2) for s, d, m in VERSE_T[1]]]
BRIDGE_T = [[(s - 8 + 8 * i, d, m) for s, d, m in BRIDGE_T[i]] for i in range(4)]
PRE = [("Here comes the key change", [(0, .5, 67), (.5, .5, 67), (1, .5, 69), (1.5, .5, 71), (2, 2, 72)]),
       ("here it comes again", [(4, .5, 67), (4.5, .5, 67), (5, .5, 69), (5.5, .5, 71), (6, 2, 74)]),
       ("here comes the key change", [(8, .5, 67), (8.5, .5, 67), (9, .5, 69), (9.5, .5, 71), (10, 2, 72)]),
       ("and it never ends", [(12, .5, 71), (12.5, .5, 72), (13, .5, 74), (13.5, .5, 72), (14, 1.5, 74)])]
# the chorus: one line a bar, each in its own key; degrees in semitones above that bar's tonic (60 + key)
CH_LINES = [("I keep going higher", [(-.5, .5, 4), (0, .5, 7), (.5, .5, 7), (1, .5, 9), (1.5, 1.5, 12), (3, .5, 11)]),
            ("higher than before", [(0, 1, 12), (1, .5, 11), (1.5, .5, 9), (2, .5, 7), (2.5, 1, 9)]),
            ("every time you catch me", [(-.5, .5, 4), (0, .5, 7), (.5, .5, 7), (1, .5, 9), (1.5, 1, 12), (2.5, 1, 11)]),
            ("I'm a little bit more", [(-.5, .5, 4), (0, .5, 7), (.5, .5, 9), (1, .5, 11), (1.5, .5, 12), (2, 1.5, 14)]),
            ("I keep going higher", [(-.5, .5, 4), (0, .5, 7), (.5, .5, 7), (1, .5, 9), (1.5, 1.5, 12), (3, .5, 11)]),
            ("no ceiling, no floor", [(0, .5, 12), (.5, .5, 11), (1, .5, 9), (1.5, .5, 11), (2, 1.5, 12)]),
            ("higher and higher", [(0, .5, 7), (.5, .5, 9), (1, .5, 9), (1.5, .5, 11), (2, 1.5, 12)]),
            ("and there's always more", [(-.5, .5, 4), (0, .5, 7), (.5, .5, 9), (1, .5, 11), (1.5, 2, 12)])]
CHOP = ("higher", [(2, .5, 12), (2.5, 1, 11)])


def wrapped(sec, bar):
    """the tonic used for the plain (non-Shepard) voice: C4 plus the key mod 12, so the verses sit in one register"""
    return 60 + key_at(sec, bar) % 12 - (12 if key_at(sec, bar) % 12 > 7 else 0)


def vocal_parts():
    """(section, part, text, notes (section beats, absolute pitch), voice, gain, pan, seed, speed, shepard)"""
    P = []
    for sec, lines in (('verse1', VERSE1), ('verse2', VERSE2)):
        tr = wrapped(sec, 0) - 60
        for t, n in zip(lines, VERSE_T):
            n = [(s, d, m + tr) for s, d, m in n]
            P += [(sec, 'lead', t, n, 'af_heart', 1.0, 0.0, 2, 0.9, False), (sec, 'dbl', t, n, 'af_heart', 0.3, 0.0, 3, 0.87, False)]
    for sec in ('pre1', 'pre2'):
        tr = wrapped(sec, 0) - 60
        for t, n in PRE:
            n = [(s, d, m + tr) for s, d, m in n]
            P += [(sec, 'lead', t, n, 'af_heart', 1.0, 0.0, 4, 0.9, False), (sec, 'dblL', t, n, 'af_heart', 0.35, -0.6, 5, 0.87, False),
                  (sec, 'dblR', t, n, 'af_bella', 0.3, 0.6, 6, 0.9, False)]
    for sec, nb in FORM:
        if kind(sec) != 'chorus':
            continue
        for b in range(nb):
            t, n = CH_LINES[b % 8]
            T = 60 + key_at(sec, b)
            n = [(s + 4 * b, d, m + T) for s, d, m in n]
            P += [(sec, 'lead', t, n, 'af_heart', 1.0, 0.0, 7 + b, 0.9, True), (sec, 'dbl', t, n, 'af_heart', 0.3, -0.4, 20 + b, 0.9, True)]
    for sec, nb in FORM:
        if kind(sec) == 'drop':
            for b in range(nb):
                T = 60 + key_at(sec, b)
                P.append((sec, 'chop', CHOP[0], [(s + 4 * b, d, m + T) for s, d, m in CHOP[1]], 'af_heart', 0.8, 0.0, 40 + b, 0.9, True))
    tr = wrapped('bridge', 0) - 60
    for t, n in zip(BRIDGE, BRIDGE_T):
        n = [(s, d, m + tr) for s, d, m in n]
        P += [('bridge', 'lead', t, n, 'af_heart', 1.0, 0.0, 13, 0.88, False), ('bridge', 'dbl', t, n, 'af_heart', 0.25, 0.3, 14, 0.86, False)]
    return P


def risers():
    """the held, stepping "aah": a bar per key on the key's fifth, gliding up at each bar line, in every octave"""
    R = []
    vow = ['a', 'o', 'a', 'e']
    for sec, nb in FORM:
        if sec in ('intro', 'drop1', 'drop2', 'outro'):
            segs = [(4 * b, 4, 60 + key_at(sec, b) + 7, vow[b % 4]) for b in range(nb)]
            R.append((sec, segs))
    return R


# ---------------------------------------------------------------- instruments (Shepard pads and plucks; Play It Back's drums)
def shep_pad(tones, n, cutoff, gain=1.0):
    out = np.zeros((n, 2))
    for p in tones:
        for j in layers([p], P_CENTER, P_SIG, 0.05):
            out += pb.supersaw_chord([p + 12 * j], n, cutoff) * float(bell(p + 12 * j, P_CENTER, P_SIG)) * gain
    return out


def shep_pluck(p, n):
    y = np.zeros(n)
    for j in layers([p], P_CENTER + 10, P_SIG, 0.05):
        y += pb.pluck(p + 12 * j, n) * float(bell(p + 12 * j, P_CENTER + 10, P_SIG))
    return y


def arrange():
    n = int(TOTAL * SR)
    S = {k: np.zeros((n, 2)) for k in ('kick', 'snare', 'hats', 'bass', 'chords', 'arp', 'fx')}
    K, SN, HC, HO = pb.kick(), air.snare(), pb.hat(), pb.hat(True)
    pump = np.ones(n)
    for sec, nb in FORM:
        k = kind(sec)
        for b in range(nb):
            t0 = bt(sec, b); key = key_at(sec, b); ch = chord_of(sec, b)
            tones = [60 + key + i for i in SCALE[ch]]
            root = 36 + (key + ROOT_OF[ch]) % 12
            stop = k == 'pre' and b == 3 and False
            beat_on = k in ('chorus', 'drop', 'pre') or (k == 'verse' and (sec == 'verse2' or b >= 4)) or (sec == 'bridge' and b >= 6) \
                or (sec == 'outro' and b < 2)
            if beat_on:
                for q in range(4):
                    add(S['kick'], K, t0 + q * BEAT); duck(pump, t0 + q * BEAT)
                if k in ('chorus', 'drop', 'outro') or sec == 'verse2' or (k == 'pre' and b < 2):
                    for q in (1, 3):
                        add(S['snare'], SN, t0 + q * BEAT, 0.85)
                if k in ('chorus', 'drop', 'verse', 'outro'):
                    for q in range(4):
                        add(S['hats'], HO if k in ('chorus', 'drop') else HC, t0 + (q + .5) * BEAT, 0.8, 0.25)
                    if k in ('chorus', 'drop'):
                        for q in range(16):
                            add(S['hats'], HC, t0 + q * BEAT / 4, 0.3 + 0.2 * (q % 4 == 2), -0.3)
            if k == 'pre' and b >= 2:
                div = 8 if b == 2 else 16
                for q in range(div):
                    add(S['snare'], SN, t0 + q * BAR / div, 0.15 + 0.5 * ((b - 2) * div + q) / 24)
            if sec == 'bridge' and b >= 6:
                div = 8 if b == 6 else 16
                for q in range(div):
                    add(S['snare'], SN, t0 + q * BAR / div, 0.1 + 0.5 * ((b - 6) * div + q) / 24)
            # bass: the root, kept in one octave (it wraps down an octave every twelve keys, under the kick)
            if k in ('chorus', 'drop') or (sec == 'outro' and b < 2):
                for q in range(8):
                    add(S['bass'], pb.bass_note(root + 12 * (q % 2), int(BEAT * 0.45 * SR), 600), t0 + q * BEAT / 2, 0.75 + 0.25 * (q % 2))
            elif k in ('verse', 'pre') or (k == 'bridge' and b >= 4):
                add(S['bass'], pb.bass_note(root, int(BAR * 0.95 * SR), 260), t0, 0.9)
            # Shepard pads everywhere: the chords themselves climb without end
            cut = {'intro': 500 + 300 * b, 'verse': 900, 'pre': 1000 + 900 * b, 'chorus': 4200, 'drop': 5200, 'bridge': 1400,
                   'outro': 3000}[k]
            add(S['chords'], shep_pad(tones, int(BAR * SR), cut), t0, 1.0)
            # Shepard arp: sixteenths through the chord in the choruses and drops
            if k in ('chorus', 'drop') or (sec == 'outro' and b < 2):
                seq = [tones[0], tones[1], tones[2], tones[0] + 12]
                for q in range(16):
                    add(S['arp'], shep_pluck(seq[q % 4], int(0.22 * SR)), t0 + q * BEAT / 4, 0.55 + 0.2 * (q % 4 == 0), 0.35 * (1 if q % 2 else -1))
        if k == 'pre':
            r = pb.noise_riser(int(4 * BAR * SR)); add(S['fx'], np.stack([r, r], -1), bt(sec), 0.5)
        if k in ('chorus', 'drop'):
            add(S['fx'], pb.impact(int(3 * SR)), bt(sec), 0.8)
        if sec == 'bridge':
            r = pb.noise_riser(int(2 * BAR * SR)); add(S['fx'], np.stack([r, r], -1), bt(sec, 6), 0.6)
    for k in ('chords', 'bass', 'arp'):
        S[k] *= pump[:, None] if k != 'chords' else (0.5 + 0.5 * pump)[:, None]
    d = int(0.75 * BEAT * SR); L = S['arp'].copy()
    for i, g in enumerate((0.35, 0.2, 0.1)):
        s_ = d * (i + 1); S['arp'][s_:, i % 2] += L[:-s_, (i + 1) % 2] * g
    return S


def vocals():
    n = int(TOTAL * SR); V = {}; lines = []
    for sec, part, text, notes, voice, gain, pan, seed, speed, shep in vocal_parts():
        if shep:
            y, t0 = sing_shepard(text, notes, voice=voice, seed=seed, speed=speed, vib=1.0 if part == 'lead' else 0.6)
        else:
            y, t0 = sing.sing_line(text, notes, voice=voice, speed=speed, bpm=BPM, seed=seed + 31 * len(text),
                                   vib=1.0 if part == 'lead' else 0.6)
        y = signal.resample_poly(y, 2, 1)
        if part not in ('lead', 'chop'):
            t0 += np.random.default_rng(seed).uniform(-0.01, 0.01)
        add(V.setdefault('vox', np.zeros((n, 2))), y * gain, bt(sec) + t0, 1.0, pan)
        if part in ('lead', 'chop'):
            lines.append({'sec': sec, 'part': part, 'text': text, 'shepard': shep,
                          'notes': [[bt(sec) + s * BEAT, d * BEAT, m] for s, d, m in notes]})
        print('.', end='', flush=True)
    return V, lines


def held():
    n = int(TOTAL * SR); Hd = np.zeros((n, 2)); spans = []
    for i, (sec, segs) in enumerate(risers()):
        y = signal.resample_poly(hold_shepard(segs, seed=60 + i), 2, 1)
        if sec == 'outro':                              # the climb goes on and away: the last bars fade
            f = np.clip(1 - np.arange(len(y)) / len(y), 0, 1) ** 0.7; y = y * f
        add(Hd, y, bt(sec), 1.0, 0.0)
        spans.append({'sec': sec, 'start': bt(sec), 'end': bt(sec) + len(y) / SR, 'segs': [[bt(sec, 0, s), d * BEAT, m, v] for s, d, m, v in segs]})
    return Hd, spans


AUTO = {
    'intro': {'chords': (0.4, 1.0), 'hold': (0.7, 1.0)},
    'verse1': {'kick': 0.6, 'bass': 0.6, 'hats': 0.5, 'chords': 0.75},
    'pre1': {'kick': 0.6, 'bass': 0.7, 'chords': (0.5, 0.9), 'snare': (0.4, 0.9)},
    'verse2': {'kick': 0.7, 'bass': 0.65, 'hats': 0.6, 'snare': 0.6, 'chords': 0.7},
    'pre2': {'kick': 0.65, 'bass': 0.7, 'chords': (0.5, 0.9), 'snare': (0.4, 0.9)},
    'drop1': {'hold': 1.0, 'chords': 0.9, 'arp': 1.2},
    'drop2': {'hold': 1.0, 'chords': 0.9, 'arp': 1.2},
    'bridge': {'kick': 0.8, 'bass': (0.3, 0.8), 'chords': (0.5, 0.9), 'snare': 1.0},
    'outro': {'kick': [1, 1, 0, 0], 'snare': [1, 1, 0, 0], 'hats': [1, 1, 0, 0], 'bass': [1, 1, 0, 0], 'arp': [1, 0.8, 0, 0],
              'chords': [1, 0.9, 0.7, 0.4]},
}


def automation(n):
    g = {k: np.ones(n) for k in ('kick', 'snare', 'hats', 'bass', 'chords', 'arp', 'fx', 'vox', 'hold')}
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


LEVEL = {'kick': -15.0, 'snare': -20.5, 'hats': -26.5, 'bass': -18.5, 'chords': -20.5, 'arp': -23.0, 'fx': -27.0,
         'vox': -11.5, 'hold': -14.0}


def main():
    os.makedirs(OUT, exist_ok=True)
    print('bars', NBARS, 'length', round(TOTAL, 1), 's; key changes', sum(1 for a, b in zip(KEY, KEY[1:]) if b > a), flush=True)
    V, lines = vocals(); print(' sung', flush=True)
    Hd, spans = held(); print('held', flush=True)
    json.dump({'bpm': BPM, 'form': FORM, 'start': START, 'key': KEY, 'lines': lines, 'risers': spans},
              open(f'{OUT}/lyrics.json', 'w'), indent=1)
    S = arrange(); n = len(Hd)
    plate = pb.reverb_ir(2.4, 7000); dl = int(0.75 * BEAT * SR)
    def bus(x, wet_amt, dly_amt):
        x = pb.vocal_chain(x)
        wet = np.stack([signal.fftconvolve(x[:, c], plate[:, c])[:len(x)] for c in range(2)], -1)
        d = np.zeros_like(x); d[dl:] = x[:-dl][:, ::-1] * 0.5; d[2 * dl:] += x[:-2 * dl] * 0.25
        return x + wet_amt * wet + dly_amt * d
    S['vox'] = bus(V['vox'], 0.15, 0.05)                 # dry-ish: the echo smears consonants (I Don't Need Air)
    S['hold'] = bus(Hd, 0.35, 0.15)
    lead = np.abs(V['vox']).max(1); env = pb.maximum_filter1d(lead, int(0.03 * SR))
    env = signal.lfilter([0.02], [1, -0.98], env); env = np.clip(env / (np.percentile(env[env > 1e-4], 50) + 1e-9), 0, 1)
    duckg = 10 ** (-5.0 * env / 20)
    for k in ('kick', 'snare', 'hats', 'fx', 'arp'):     # the drums' top steps back where the voice sings (I Don't Need Air)
        hi = signal.lfilter(*signal.butter(2, 1000 / (SR / 2), 'high'), S[k], axis=0)
        S[k] = S[k] - hi * (1 - duckg)[:, None]
    gains = {}; mix = np.zeros((n, 2)); AU = automation(n)
    CM = mask(n, ('chorus',)); DM = mask(n, ('drop', 'intro'))
    for k, st in S.items():
        ref = st[CM] if k in ('kick', 'snare', 'hats', 'bass', 'chords', 'vox', 'arp') else (st[DM] if k == 'hold' else st)
        g = 10 ** ((LEVEL[k] - pb.lufs(ref)) / 20); gains[k] = round(float(20 * np.log10(g)), 1)
        S[k] = st * g * AU[k][:, None]; mix += S[k]
    room = pb.reverb_ir(1.2, 5000, seed=5); music = mix - S['vox'] - S['hold']
    mix = mix + 0.07 * np.stack([signal.fftconvolve(music[:, c], room[:, c])[:n] for c in range(2)], -1)
    lev = signal.lfilter([0.0005], [1, -0.9995], np.abs(mix).max(1)) + 1e-6; thr = np.percentile(lev, 70)
    mix = mix * np.where(lev > thr, (lev / thr) ** (1 / 2 - 1), 1.0)[:, None]
    mix = signal.lfilter(*signal.butter(2, 32 / (SR / 2), 'high'), mix, axis=0)
    lo = signal.lfilter(*signal.butter(2, 70 / (SR / 2), 'low'), mix, axis=0)
    hi = signal.lfilter(*signal.butter(1, 5000 / (SR / 2), 'high'), mix, axis=0)
    mix = mix - 0.25 * lo + 0.5 * hi
    for _ in range(3):
        mix = pb.limiter(mix * 10 ** ((-10.0 - pb.lufs(mix)) / 20), 0.89)
    np.save(f'{OUT}/mix.npy', mix.astype(np.float32))
    np.savez_compressed(f'{OUT}/stems.npz', **{k: v.astype(np.float16) for k, v in S.items()})
    import soundfile as sf
    sf.write(f'{OUT}/higher.wav', mix, SR, subtype='PCM_24')
    print('gains dB', gains); print('LUFS', round(pb.lufs(mix), 2), 'peak', round(float(np.abs(mix).max()), 3))


if __name__ == '__main__':
    main()
