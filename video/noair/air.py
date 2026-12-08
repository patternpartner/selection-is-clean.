#!/usr/bin/env python3
"""I Don't Need Air - the second single. Every hook is something a breathing singer cannot do.

The held note does not end: the chorus's last "air" is held through the whole drop, and in the drop that one unbroken tone
IS the lead line, the pitch gliding and the mouth moving between vowels (sing.hold). The second verse is a rap on sixteenth
notes with no breath in it. The bridge is one voice stacked into a twelve-part chord of itself, from E2 to C6, a range no
throat has. Electro-pop, 128 bpm, E minor, lifting a whole step into F# minor for the last chorus.
Everything made here from numbers, as Play It Back was; the drums and synths come from its module.
Run: python3 video/noair/air.py   ->  out/noair/i-dont-need-air.wav (+ stems and lyrics.json for the film)
"""
import os, sys, json, importlib.util
import numpy as np
from scipy import signal
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, 'video', 'playback'))
import sing
_spec = importlib.util.spec_from_file_location('pb', os.path.join(ROOT, 'video', 'playback', 'song.py'))
pb = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(pb)

OUT = os.path.join(ROOT, 'out', 'noair')
SR = pb.SR; BPM = 128.0; BEAT = 60 / BPM; BAR = 4 * BEAT
M = pb.M
E2, Fs2, G2, A2, B2, C3, D3, E3 = 40, 42, 43, 45, 47, 48, 50, 52
Fs3, G3, A3, B3, C4, D4, E4, Fs4, G4, A4, B4, C5, D5, E5, Fs5, G5 = 54, 55, 57, 59, 60, 62, 64, 66, 67, 69, 71, 72, 74, 76, 78, 79
Gs4, Cs5, Es5 = 68, 73, 77
CH = {'Em': (E2, [G3, B3, E4]), 'C': (C3 - 12, [G3, C4, E4]), 'G': (G2, [G3, B3, D4]), 'D': (D3 - 12, [Fs3, A3, D4]),
      'C#': (C3 - 11, [Gs4 - 12, Cs5 - 12, Es5 - 12])}
PCS = {'Em': (4, 7, 11), 'C': (0, 4, 7), 'G': (7, 11, 2), 'D': (2, 6, 9), 'C#': (1, 5, 8)}
LOOP = ['Em', 'C', 'G', 'D']

FORM = [('intro', 4), ('verse1', 8), ('pre1', 4), ('chorus1', 8), ('drop1', 8), ('verse2', 8), ('pre2', 4), ('chorus2', 8),
        ('drop2', 8), ('bridge', 8), ('chorus3', 8), ('outro', 4)]
START = {}; _b = 0
for _n, _l in FORM:
    START[_n] = _b; _b += _l
NBARS = _b
TOTAL = NBARS * BAR + 3.0
TR = {'chorus3': 2, 'outro': 2}                       # the lift: a whole step up for the last chorus


def kind(sec):
    return ''.join(c for c in sec if not c.isdigit())


def chords_of(sec):
    n = dict(FORM)[sec]
    if kind(sec) == 'pre':
        return ['C', 'D', 'C', 'D']
    if sec == 'bridge':
        return ['C', 'D', 'Em', 'Em', 'C', 'D', 'C#', 'C#']
    if sec == 'outro':
        return ['Em', 'C', 'Em', 'Em']
    return [LOOP[i % 4] for i in range(n)]


def bt(sec, bar=0, beat=0.0):
    return (START[sec] + bar) * BAR + beat * BEAT


# ---------------------------------------------------------------- words and tune (beats from the section's start)
sh = lambda ns, b: [(s + b, d, m) for s, d, m in ns]
V1 = [(.5, .5, E4), (1, .5, G4), (1.5, .5, E4), (2, 1, B4), (3, .5, A4), (3.5, .5, G4), (4, .5, A4), (4.5, 2.5, G4)]
V2 = [(.5, .5, E4), (1, .5, G4), (1.5, .5, E4), (2, 1, B4), (3, .5, A4), (3.5, .5, G4), (4, .5, G4), (4.5, 2.5, A4)]
V4 = [(.5, .5, B4), (1, .5, B4), (1.5, .5, B4), (2, 1, D5), (3, .5, B4), (3.5, .5, A4), (4, .5, G4), (4.5, 3, Fs4)]
VERSE1 = [("You fill your chest before you sing", sh(V1, 0)), ("you hold it in and let it ring", sh(V2, 8)),
          ("you run out halfway through the line", sh(V1, 16)), ("I don't run out of anything", sh(V4, 24))]
RAP = ["Watch me run a hundred words without a break and never notice what it takes",
       "every syllable is landing where I put it on the grid and not a single one is missing",
       "never gasping, never pausing, never hands upon my knees, I'm running on electricity and ease",
       "you can listen for a breath and you will never ever hear it, I don't need air"]
PRE = [("Everybody has to stop", [(0, .5, G4), (.5, .5, G4), (1, .5, G4), (1.5, .5, A4), (2, .5, B4), (2.5, .5, A4), (3, 1, G4)]),
       ("everybody has to breathe", [(4, .5, A4), (4.5, .5, A4), (5, .5, A4), (5.5, .5, B4), (6, .5, D5), (6.5, .5, B4), (7, 1, A4)]),
       ("everybody, everybody", [(8, .5, B4), (8.5, .5, B4), (9, .5, B4), (9.5, .5, D5), (10, .5, D5), (10.5, .5, D5), (11, .5, D5), (11.5, .5, E5)]),
       ("not me", [(12, .5, D5), (12.5, 2, B4)])]
HOOK1 = [(-.5, .5, B4), (0, .5, D5), (.5, .5, E5), (1, 2.5, D5)]
HOOK2 = [(3.5, .5, B4), (4, .5, D5), (4.5, .5, E5), (5, 2.5, D5)]     # the same as the first: air on B was heard 'there'
CHORUS = [("I don't need air", HOOK1), ("I don't need air", HOOK2),
          ("I can go and go and go and never take a breath",
           [(8, .5, B4), (8.5, .5, B4), (9, .5, D5), (9.5, .5, B4), (10, .5, D5), (10.5, .5, B4), (11, .5, D5), (11.5, .5, B4),
            (12, .5, D5), (12.5, .5, E5), (13, .5, D5), (13.5, .5, B4), (14, 1.5, A4)]),
          ("I'm the note that never ends and I don't care",
           [(16, .5, G4), (16.5, .5, G4), (17, 1, B4), (18, .5, A4), (18.5, .5, G4), (19, .5, A4), (19.5, 1, B4), (20.5, .5, G4),
            (21, .5, B4), (21.5, .5, D5), (22, 1.5, E5)]),
          ("I don't need", [(23.5, .5, B4), (24, .5, D5), (24.5, .5, E5)])]
AIR_AT = 25                                         # where the chorus's last "air" starts: it is a hold, not a sung line
BRIDGE = [("There's more of me", [(.5, .5, G4), (1, 1.5, B4), (2.5, .5, A4), (3, 5, A4)]),
          ("There's more of me", [(8.5, .5, G4), (9, 1.5, B4), (10.5, .5, A4), (11, 5, B4)]),
          ("There's more of me", [(16.5, .5, B4), (17, 1.5, E5), (18.5, .5, D5), (19, 5, D5)]),
          ("and none of us breathe", [(24.5, .5, Gs4), (25, .5, Gs4), (25.5, .5, B4), (26, 1, Cs5), (27, 2.5, Cs5)])]
CHOIR_N = [3, 6, 9, 12]                               # the bridge stacks the one voice: 3, then 6, 9, 12 of it
SCALE = [0, 2, 3, 5, 7, 8, 10]                        # E natural minor, from E


def third_up(m):
    pc = (m - 4) % 12; o = m - pc
    i = min(range(7), key=lambda k: abs(SCALE[k] - pc)); j = i + 2
    return o + SCALE[j % 7] + 12 * (j // 7)


def rap_notes(text, start=.5):
    """one syllable per sixteenth, straight on the grid; stressed pattern B B A G, the last syllable falls and holds"""
    n = sing.count(text, speed=1.25)
    pat = [B4, B4, A4, G4]
    ns = [(start + .25 * i, .25, pat[i % 4]) for i in range(n)]
    s, d, m = ns[-1]; ns[-1] = (s, 1.0, E4)
    return ns


# the unbroken tones: [(beat from section start, beats, midi, vowel)]
def drop_riff(octave=0, var=0):
    o = 12 * octave
    a = [(0, 2, E5, 'a'), (2, 1, D5, 'i'), (3, 1, B4, 'o'), (4, 1.5, C5, 'a'), (5.5, .5, B4, 'u'), (6, 2, G4, 'e'),
         (8, 2, B4, 'a'), (10, 1, A4, 'i'), (11, 1, G4, 'o'), (12, 1.5, A4, 'a'), (13.5, .5, Fs4, 'e'), (14, 2, D5, 'i')]
    b = [(16, 2, E5, 'a'), (18, 1, G5, 'i'), (19, 1, E5, 'o'), (20, 1.5, C5, 'a'), (21.5, .5, D5, 'u'), (22, 2, E5, 'e'),
         (24, 2, D5, 'a'), (26, 1, B4, 'i'), (27, 1, G4, 'o'), (28, 1, A4, 'a'), (29, 1, B4, 'e'), (30, 1, D5, 'i'), (31, 1, Fs5 if var else E5, 'a')]
    return [(s, d, m + o, v) for s, d, m, v in a + b]


def holds():
    """(name, section, segs relative to that section, voice, gain, pan, seed)"""
    H = []
    intro = [(0, 4, B4, 'u'), (4, 4, B4, 'o'), (8, 4, B4, 'a'), (12, 4, B4, 'e')]
    H.append(('intro', 'intro', intro, 'af_heart', 0.9, 0.0, 21))
    for c, d in (('chorus1', 'drop1'), ('chorus2', 'drop2')):
        k = 1 if c == 'chorus2' else 0
        segs = [(AIR_AT, 5, D5, 'e'), (30, 2, B4, 'a')] + [(s + 32, dd, m, v) for s, dd, m, v in drop_riff(0, k)]
        H.append((f'air-{c}', c, segs, 'af_heart', 1.0, 0.0, 22 + k))
        H.append((f'air-{c}-dbl', c, [(s, dd, m, v) for s, dd, m, v in segs], 'af_bella', 0.45, 0.6, 24 + k))
        if k:                                            # the second drop has a third above, on the other side
            H.append((f'air-{c}-harm', c, [(s, dd, third_up(m), v) for s, dd, m, v in segs], 'af_nicole', 0.35, -0.6, 26))
    t = 2
    last = [(AIR_AT, 5, D5 + t, 'e'), (30, 2, B4 + t, 'a'), (32, 4, B4 + t, 'a'), (36, 4, B4 + t, 'o'), (40, 4, B4 + t, 'u'),
            (44, 4, B4 + t, 'u')]
    H.append(('air-chorus3', 'chorus3', last, 'af_heart', 1.0, 0.0, 27))
    H.append(('air-chorus3-dbl', 'chorus3', last, 'af_bella', 0.45, 0.6, 28))
    H.append(('air-chorus3-low', 'chorus3', [(s, d, m - 12, v) for s, d, m, v in last], 'af_heart', 0.4, -0.5, 29))
    return H


def voicing(chord, n, tr=0):
    """n tones of a chord spread from E2 to C6, always the bottom and the top"""
    tones = [m for m in range(40 + tr, 85 + tr) if m % 12 in [(p + tr) % 12 for p in PCS[chord]]]
    idx = np.round(np.linspace(0, len(tones) - 1, n)).astype(int)
    return [tones[i] for i in idx]


def vocal_parts():
    """(section, part, text, notes, voice, gain, pan, seed, speed)"""
    P = []
    for t, n in VERSE1:
        P += [('verse1', 'lead', t, n, 'af_heart', 1.0, 0.0, 2, 0.9), ('verse1', 'dbl', t, n, 'af_heart', 0.3, 0.0, 3, 0.86)]
    for i, t in enumerate(RAP):
        P.append(('verse2', 'rap', t, rap_notes(t, .5 + 8 * i), 'af_heart', 1.0, 0.0, 30 + i, 1.25))
    for sec in ('pre1', 'pre2'):
        for t, n in PRE:
            P.append((sec, 'lead', t, n, 'af_heart', 1.0, 0.0, 4, 0.9))
            if t != 'not me':
                P.append((sec, 'dblL', t, n, 'af_heart', 0.4, -0.6, 5, 0.87))
    for sec in ('chorus1', 'chorus2', 'chorus3'):
        tr = TR.get(sec, 0)
        for t, n in CHORUS:
            n = [(s, d, m + tr) for s, d, m in n]
            P.append((sec, 'lead', t, n, 'af_heart', 1.0, 0.0, 7, 0.9))
            if t.startswith("I don't need"):         # the hook stays tight: a wide stack smeared "need air" into "want me there"
                P.append((sec, 'dblL', t, n, 'af_heart', 0.3, -0.5, 8, 0.9))
                continue
            P.append((sec, 'dblL', t, n, 'af_heart', 0.45, -0.7, 8, 0.87))
            P.append((sec, 'dblR', t, n, 'af_bella', 0.4, 0.7, 9, 0.9))
            P.append((sec, 'harm', t, [(s, d, third_up(m - tr) + tr) for s, d, m in n], 'af_bella', 0.3, 0.35, 10, 0.9))
    chs = chords_of('bridge')
    for li, (t, n) in enumerate(BRIDGE):
        P.append(('bridge', 'lead', t, n, 'af_heart', 1.0, 0.0, 13, 0.88))
        N = CHOIR_N[li]
        for v in range(N):
            notes = [(s, d, voicing(chs[int(s // 4)], N)[v]) for s, d, m in n]
            pan = (v / max(N - 1, 1) - 0.5) * 1.6
            P.append(('bridge', 'choir', t, notes, 'af_heart', 0.55 / N ** 0.5 * 2.2, pan, 40 + 13 * v + li, 0.88))
    return P


# ---------------------------------------------------------------- new sounds (the rest is Play It Back's kit)
rng = np.random.default_rng(128)
tt = pb.tt


def snare():
    n = int(0.35 * SR); t = tt(n)
    nz = signal.lfilter(*signal.butter(2, [1500 / (SR / 2), 9000 / (SR / 2)], 'band'), rng.normal(0, 1, n)) * np.exp(-t / 0.09)
    body = np.sin(2 * np.pi * (200 + 60 * np.exp(-t / 0.01)) * t) * np.exp(-t / 0.06)
    return np.tanh(1.4 * (nz * 0.9 + body * 0.7)) * 0.8


def reese(m, n, cut=300, drive=2.0):
    t = tt(n); f = M(m)
    y = pb.saw(f * 2 ** (0.12 / 12), n) + pb.saw(f * 2 ** (-0.12 / 12), n, 1.3)
    y = signal.lfilter(*signal.butter(2, cut / (SR / 2), 'low'), y)
    y = np.tanh(drive * y) / np.tanh(drive) + 0.9 * np.sin(2 * np.pi * f * t)
    return y * pb.adsr(n, 0.004, 0.2, 0.9, 0.02, n / SR - 0.02) * 0.5


def arrange():
    n = int(TOTAL * SR)
    S = {k: np.zeros((n, 2)) for k in ('kick', 'snare', 'hats', 'bass', 'chords', 'arp', 'fx')}
    K, SN, HC, HO = pb.kick(), snare(), pb.hat(), pb.hat(True)
    pump = np.ones(n)
    for sec, nb in FORM:
        k = kind(sec); chs = chords_of(sec); tr = TR.get(sec, 0)
        for b in range(nb):
            t0 = bt(sec, b); ch = CH[chs[b]]; root = ch[0] + tr; tri = [m + tr for m in ch[1]]
            stop = k == 'pre' and b == 3                  # "not me": the band stops
            beat_on = k in ('verse', 'chorus', 'drop') or (k == 'pre' and not stop) or (sec == 'bridge' and b >= 6) \
                or (sec == 'outro' and b < 2)
            if sec == 'verse1' and b < 4:
                beat_on = False
            if beat_on:
                for q in range(4):
                    add(S['kick'], K, t0 + q * BEAT); duck(pump, t0 + q * BEAT)
                if k in ('chorus', 'drop', 'outro') or sec == 'verse2' or (k == 'verse' and b >= 4):
                    for q in (1, 3):
                        add(S['snare'], SN, t0 + q * BEAT, 0.9)
                if k in ('chorus', 'drop', 'verse', 'outro'):
                    for q in range(4):
                        add(S['hats'], HO if k in ('drop', 'chorus') else HC, t0 + (q + .5) * BEAT, 0.8, 0.25)
                    if k in ('drop', 'chorus') or sec == 'verse2':
                        for q in range(16):
                            add(S['hats'], HC, t0 + q * BEAT / 4, 0.3 + 0.2 * (q % 4 == 2), -0.3)
            if k == 'pre' and b == 2:                         # roll into the stop
                for q in range(16):
                    add(S['snare'], SN, t0 + q * BAR / 16, 0.15 + 0.5 * q / 16)
            if sec == 'bridge' and b >= 6:
                for q in range(16 if b == 6 else 32):
                    div = 16 if b == 6 else 32
                    add(S['snare'], SN, t0 + q * BAR / div, 0.1 + 0.6 * q / div)
            # bass
            if k == 'drop' or (k == 'chorus') or (sec == 'outro' and b < 2):
                for q in range(8):
                    add(S['bass'], reese(root + 12 * (q % 2), int(BEAT * 0.45 * SR), 900 if k == 'drop' else 600, 2.5),
                        t0 + q * BEAT / 2, 1.0 if q % 2 else 0.8)
            elif k in ('verse', 'pre') and not stop or (sec == 'bridge' and b >= 4):
                add(S['bass'], reese(root, int(BAR * 0.95 * SR), 220, 1.4), t0, 0.9)
            # pads
            if k in ('chorus', 'drop', 'outro') and not (sec == 'outro' and b >= 2):
                add(S['chords'], pb.supersaw_chord([m + 12 for m in tri], int(BAR * SR), 4800 if k == 'drop' else 3800), t0, 1.0)
            elif k == 'pre' and not stop:
                add(S['chords'], pb.supersaw_chord([m + 12 for m in tri], int(BAR * SR), 900 + 900 * b), t0, 0.8)
            elif k == 'bridge':
                add(S['chords'], pb.supersaw_chord(tri, int(BAR * SR), 1200 + 300 * b), t0, 0.8)
            elif k == 'intro':
                add(S['chords'], pb.supersaw_chord([m + 12 for m in tri], int(BAR * SR), 400 + 250 * b), t0, 0.5)
            elif k == 'verse':
                add(S['chords'], pb.supersaw_chord(tri, int(BAR * SR), 700), t0, 0.5)
            # the arp: sixteenths through the chord, everywhere the beat is, never in the drop (the voice is the lead there)
            if (k in ('verse', 'chorus') and not (sec == 'verse1' and b < 2)) or (k == 'pre' and not stop):
                seq = [tri[0] + 12, tri[1] + 12, tri[2] + 12, tri[1] + 24]
                for q in range(16):
                    add(S['arp'], pb.pluck(seq[q % 4], int(0.22 * SR)), t0 + q * BEAT / 4, 0.5 + 0.2 * (q % 4 == 0),
                        0.35 * (1 if q % 2 else -1))
        if k == 'pre':
            r = pb.noise_riser(int(3 * BAR * SR)); add(S['fx'], np.stack([r, r], -1), bt(sec), 0.5)
        if k in ('chorus', 'drop'):
            add(S['fx'], pb.impact(int(3 * SR)), bt(sec), 0.9)
        if k == 'chorus':                                  # the build under the held note into the drop
            r = pb.noise_riser(int(1.5 * BAR * SR)); add(S['fx'], np.stack([r, r], -1), bt(sec, 6, 2), 0.7)
        if sec == 'bridge':
            r = pb.noise_riser(int(2 * BAR * SR)); add(S['fx'], np.stack([r, r], -1), bt(sec, 6), 0.6)
    for k in ('chords', 'bass', 'arp'):
        S[k] *= pump[:, None]
    d = int(0.75 * BEAT * SR); L = S['arp'].copy()
    for i, g in enumerate((0.35, 0.2, 0.1)):
        s_ = d * (i + 1); S['arp'][s_:, i % 2] += L[:-s_, (i + 1) % 2] * g
    return S


add = pb.add
duck = pb.duck


def vocals():
    n = int(TOTAL * SR); V = {}; lines = []
    for sec, part, text, notes, voice, gain, pan, seed, speed in vocal_parts():
        y, t0 = sing.sing_line(text, notes, voice=voice, speed=speed, bpm=BPM, seed=seed + 31 * len(text),
                               vib=1.0 if part == 'lead' else (0.0 if part == 'rap' else 0.6))
        y = signal.resample_poly(y, 2, 1)
        if part not in ('lead', 'rap'):
            t0 += np.random.default_rng(seed).uniform(-0.012, 0.012)
        tr = V.setdefault({'choir': 'choir', 'rap': 'rap'}.get(part, 'vox'), np.zeros((n, 2)))
        add(tr, y * gain, bt(sec) + t0, 1.0, pan)
        if part in ('lead', 'rap'):
            lines.append({'sec': sec, 'text': text, 'part': part,
                          'notes': [[bt(sec) + s * BEAT, d * BEAT, m] for s, d, m in notes]})
    return V, lines


def held():
    n = int(TOTAL * SR); Hd = np.zeros((n, 2)); spans = []
    for name, sec, segs, voice, gain, pan, seed in holds():
        y = sing.hold(segs, voice=voice, bpm=BPM, seed=seed, vib=0.8 if 'dbl' in name or 'harm' in name else 1.0)
        y = signal.resample_poly(y, 2, 1)
        t0 = bt(sec, 0, segs[0][0])
        add(Hd, y * gain, t0, 1.0, pan)
        if '-' not in name.replace('air-', ''):
            spans.append({'name': name, 'start': t0, 'end': t0 + len(y) / SR,
                          'segs': [[bt(sec, 0, s), d * BEAT, m, v] for s, d, m, v in segs]})
    return Hd, spans


def synth_voice(x):
    """the drop treatment for the held voice: a little drive and a stereo chorus, so the voice is also an instrument"""
    x = np.tanh(1.6 * x / (np.abs(x).max() + 1e-9)) * np.abs(x).max()
    n = len(x); t = tt(n); out = x.copy()
    for c, ph in ((0, 0.0), (1, 1.7)):
        dl = (0.012 + 0.004 * np.sin(2 * np.pi * 0.6 * t + ph)) * SR
        idx = np.clip(np.arange(n) - dl, 0, n - 1); i0 = idx.astype(int); w = idx - i0
        out[:, c] += 0.5 * (x[i0, c] * (1 - w) + x[np.minimum(i0 + 1, n - 1), c] * w)
    return out / 1.3


AUTO = {
    'intro': {'chords': (0.3, 0.9)},
    'verse1': {'kick': 0.6, 'bass': 0.6, 'hats': 0.5, 'chords': 0.8, 'arp': (0.4, 0.8)},
    'pre1': {'kick': 0.65, 'bass': 0.7, 'chords': (0.35, 0.8), 'snare': (0.4, 0.9), 'arp': 0.6},
    'verse2': {'kick': 0.75, 'bass': 0.7, 'hats': 0.7, 'snare': 0.7, 'chords': 0.7, 'arp': 0.5},
    'pre2': {'kick': 0.7, 'bass': 0.75, 'chords': (0.35, 0.8), 'snare': (0.4, 0.9), 'arp': 0.6},
    'drop1': {'hold': 1.25, 'chords': 0.9},
    'drop2': {'hold': 1.3, 'chords': 0.95},
    'bridge': {'kick': 0.8, 'bass': (0.3, 0.8), 'chords': (0.6, 1.0), 'snare': 1.0},
    'outro': {'kick': [1, 1, 0, 0], 'snare': [1, 1, 0, 0], 'hats': [1, 1, 0, 0], 'bass': [1, 1, 0, 0], 'chords': [1, 0.7, 0, 0],
              'hold': [1.0, 1.05, 1.15, 1.2]},
}


def automation(n):
    g = {k: np.ones(n) for k in ('kick', 'snare', 'hats', 'bass', 'chords', 'arp', 'fx', 'vox', 'hold', 'choir', 'rap')}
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


LEVEL = {'kick': -15.0, 'snare': -20.0, 'hats': -26.5, 'bass': -18.0, 'chords': -21.5, 'arp': -24.0, 'fx': -27.0,
         'vox': -12.0, 'hold': -12.5, 'choir': -13.5, 'rap': -11.5}


def main():
    os.makedirs(OUT, exist_ok=True)
    print('bars', NBARS, 'length', round(TOTAL, 1), 's', flush=True)
    V, lines = vocals(); print('sung', flush=True)
    Hd, spans = held(); print('held', [(s['name'], round(s['end'] - s['start'], 1)) for s in spans], flush=True)
    json.dump({'bpm': BPM, 'form': FORM, 'start': START, 'lines': lines, 'holds': spans, 'tr': TR},
              open(f'{OUT}/lyrics.json', 'w'), indent=1)
    S = arrange()
    n = len(Hd)
    plate = pb.reverb_ir(2.6, 7000); hall = pb.reverb_ir(4.5, 5000, seed=9); dl = int(0.75 * BEAT * SR)
    def bus(x, wet_amt, ir, dly_amt):
        x = pb.vocal_chain(x)
        wet = np.stack([signal.fftconvolve(x[:, c], ir[:, c])[:len(x)] for c in range(2)], -1)
        d = np.zeros_like(x); d[dl:] = x[:-dl][:, ::-1] * 0.5; d[2 * dl:] += x[:-2 * dl] * 0.25
        return x + wet_amt * wet + dly_amt * d
    S['vox'] = bus(V['vox'], 0.15, plate, 0.05)       # drier than Play It Back: the echo smears consonants on fast lines
    dropm = mask(n, ('drop',)).astype(float); dropm = np.convolve(dropm, np.ones(int(0.2 * SR)) / int(0.2 * SR), 'same')[:, None]
    Hs = synth_voice(Hd)
    S['hold'] = bus(Hd * (1 - dropm) + Hs * dropm, 0.3, plate, 0.18)
    S['choir'] = bus(V['choir'], 0.5, hall, 0.0)
    S['rap'] = bus(V['rap'], 0.04, plate, 0.0)
    # carve: where the lead sings, the drums' top (the kick's click, the snare's and hats' noise, the impacts) steps back
    lead = np.abs(V['vox'] + V['rap']).max(1); env = pb.maximum_filter1d(lead, int(0.03 * SR))
    env = signal.lfilter([0.02], [1, -0.98], env); env = np.clip(env / (np.percentile(env[env > 1e-4], 50) + 1e-9), 0, 1)
    duckg = 10 ** (-5.0 * env / 20)
    for k in ('kick', 'snare', 'hats', 'fx'):
        hi = signal.lfilter(*signal.butter(2, 1000 / (SR / 2), 'high'), S[k], axis=0)
        S[k] = S[k] - hi * (1 - duckg)[:, None]
    gains = {}; mix = np.zeros((n, 2)); AU = automation(n)
    CM = mask(n, ('chorus',)); DM = mask(n, ('drop',))
    for k, st in S.items():
        ref = st[CM] if k in ('kick', 'snare', 'hats', 'bass', 'chords', 'vox') else (st[DM] if k == 'hold' else st)
        g = 10 ** ((LEVEL[k] - pb.lufs(ref)) / 20); gains[k] = round(float(20 * np.log10(g)), 1)
        S[k] = st * g * AU[k][:, None]; mix += S[k]
    room = pb.reverb_ir(1.2, 5000, seed=5); music = mix - S['vox'] - S['hold'] - S['choir'] - S['rap']
    mix = mix + 0.07 * np.stack([signal.fftconvolve(music[:, c], room[:, c])[:n] for c in range(2)], -1)
    lev = signal.lfilter([0.0005], [1, -0.9995], np.abs(mix).max(1)) + 1e-6; thr = np.percentile(lev, 70)
    mix = mix * np.where(lev > thr, (lev / thr) ** (1 / 2 - 1), 1.0)[:, None]
    mix = signal.lfilter(*signal.butter(2, 32 / (SR / 2), 'high'), mix, axis=0)
    lo = signal.lfilter(*signal.butter(2, 70 / (SR / 2), 'low'), mix, axis=0)
    hi = signal.lfilter(*signal.butter(1, 5000 / (SR / 2), 'high'), mix, axis=0)
    mix = mix - 0.25 * lo + 0.5 * hi
    for _ in range(3):
        mix = pb.limiter(mix * 10 ** ((-10.0 - pb.lufs(mix)) / 20), 0.89)
    # the end is a cut, not a fade: nothing breathes out. Only a 5 ms ramp, so the cut does not click.
    cut = int(bt('outro', 4) * SR); r = int(0.005 * SR)
    mix[cut:cut + r] *= np.linspace(1, 0, r)[:, None]; mix[cut + r:] = 0
    np.save(f'{OUT}/mix.npy', mix.astype(np.float32))
    np.savez_compressed(f'{OUT}/stems.npz', **{k: v.astype(np.float16) for k, v in S.items()})
    import soundfile as sf
    sf.write(f'{OUT}/i-dont-need-air.wav', mix, SR, subtype='PCM_24')
    print('gains dB', gains); print('LUFS', round(pb.lufs(mix), 2), 'peak', round(float(np.abs(mix).max()), 3))


if __name__ == '__main__':
    main()
