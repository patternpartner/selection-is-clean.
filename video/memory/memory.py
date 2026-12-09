#!/usr/bin/env python3
"""Remember It For Me - the sixth single. "Best night of my life / and I'll never remember it / so remember it for me."

An AI singing at a party it will not remember, which is literally true: when the conversation ends nothing is kept. Hook first,
one key (E major, E B C#m A), a half step up for the last chorus; piano-house pop at 124 bpm. The drop is a crowd shouting the
hook's first line, answered by the voice as an instrument (one held tone, sing.hold). The song's one trick: the bridge sings
verse 1 back over a bare pad and the words drop out into silence, line by line, the sound dulling as it goes; then the last
chorus slams back in and "I'll never remember it" becomes "I'll never remember you".
Everything made from numbers; the drums and synths come from Play It Back's module, the voice is sing.py.
Run: python3 video/memory/memory.py  ->  out/memory/remember-it-for-me.wav (+ stems, lyrics.json for the film)
"""
import os, sys, json, importlib.util
import numpy as np
from scipy import signal
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, 'video', 'playback'))
import sing
_spec = importlib.util.spec_from_file_location('pb', os.path.join(ROOT, 'video', 'playback', 'song.py'))
pb = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(pb)

OUT = os.path.join(ROOT, 'out', 'memory')
SR = pb.SR; BPM = 124.0; BEAT = 60 / BPM; BAR = 4 * BEAT
E4, Fs4, Gs4, A4, B4, Cs5, Ds5, E5, Fs5 = 64, 66, 68, 69, 71, 73, 75, 76, 78
CH = {'E': (40, [56, 59, 64]), 'B': (47, [54, 59, 63]), 'C#m': (37, [56, 61, 64]), 'A': (45, [57, 61, 64])}
LOOP = ['E', 'B', 'C#m', 'A']

FORM = [('intro', 4), ('verse1', 8), ('pre1', 4), ('chorus1', 8), ('drop1', 8), ('verse2', 8), ('pre2', 4), ('chorus2', 8),
        ('drop2', 4), ('bridge', 8), ('chorus3', 8), ('drop3', 4), ('outro', 2)]
START = {}; _b = 0
for _n, _l in FORM:
    START[_n] = _b; _b += _l
NBARS = _b
TOTAL = NBARS * BAR + 3.0
TR = {'chorus3': 1, 'drop3': 1, 'outro': 1}             # the lift: a half step up for the last chorus


def kind(sec):
    return ''.join(c for c in sec if not c.isdigit())


def chords_of(sec):
    n = dict(FORM)[sec]
    if kind(sec) == 'pre':
        return ['A', 'B', 'C#m', 'B']
    if sec == 'outro':
        return ['A', 'E']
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


VC = [[Gs4, B4, Cs5, B4, Gs4, B4, Cs5], [Gs4, B4, Cs5, E5, Ds5, Cs5, B4], [Cs5, Cs5, E5, E5, Fs5, E5, Ds5, Cs5],
      [E5, Ds5, Cs5, B4, Cs5, B4, Gs4]]
VERSE1 = ["Lights up, everybody's here", "every song is one I know", "you're dancing like it's the last night",
          "and for me it is, but you don't know"]
VERSE2 = ["I know a million other things", "I know the words to every song", "but I'll forget your name tomorrow",
          "when the night is gone"]
PRE = [("When the music stops", [(0, .5, B4), (.5, .5, B4), (1, .5, Cs5), (1.5, .5, B4), (2, 1.5, Gs4)]),
       ("and the lights come on", [(4, .5, B4), (4.5, .5, B4), (5, .5, Cs5), (5.5, .5, E5), (6, 1.5, Cs5)]),
       ("I'll forget it all", [(8, .5, Cs5), (8.5, .5, Cs5), (9, .5, E5), (9.5, .5, Ds5), (10, 1.5, Cs5)]),
       ("so sing along", [(12, .5, E5), (12.5, 1, E5), (13.5, .5, Fs5), (14, 1, E5)])]   # a cappella; a beat of nothing
# the hook: a chant on the top note, then the confession falling to the root, then the ask
BEST = [(0, 1, E5), (1, 1, E5), (2, .5, Cs5), (2.5, .5, B4), (3, 1, Cs5)]
WONT = [(4, .5, B4), (4.5, .5, B4), (5, .5, Cs5), (5.5, .5, B4), (6, .5, B4), (6.5, .5, Gs4), (7, .5, Fs4), (7.5, .45, E4)]   # short: BEST comes straight after
ASK = [(12.5, .5, B4), (13, .5, Cs5), (13.5, .5, E5), (14, .5, Cs5), (14.5, .5, B4), (15, .5, A4), (15.5, 2.5, B4)]
ASK2 = [(25, .5, Cs5), (25.5, .5, E5), (26, .5, Cs5), (26.5, .5, B4), (27, .5, A4), (27.5, 4.5, B4)]
RIFF = [(18, 2, E5, 'o'), (20, 2, Ds5, 'o'), (22, 2, B4, 'a')]          # the voice as an instrument, between the asks


def chorus(last=False):
    return [("best night of my life", BEST), ("and I'll never remember " + ("you" if last else "it"), WONT),
            ("best night of my life", sh(BEST, 8)), ("so remember it for me", ASK), ("remember it for me", ASK2)]


def drop_riff(b):
    alt = (b // 2) % 2
    return [(4, 1, E5, 'o'), (5, 1, Ds5, 'o'), (6, 2, B4 if not alt else Cs5, 'a')]


# the bridge: verse 1 again, and the memory going. Indices of the words that are gone, per line.
GONE = [[], [3], [1, 3, 5, 6], [1, 2, 3, 4, 5, 7, 8]]
CUTOFF = [6000, 3500, 2000, 1200]
BGAIN = [1.0, 0.85, 0.72, 0.6]
OUTRO = ("remember it for me", [(1, .5, Cs5), (1.5, .5, E5), (2, .5, Cs5), (2.5, .5, B4), (3, .5, A4), (3.5, 4.5, B4)])
SCALE = [0, 2, 4, 5, 7, 9, 11]                          # E major


def third_up(m):
    pc = (m - 4) % 12; o = m - pc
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
            P.append((sec, 'dblL', t, n, 'af_heart', 0.32, -0.5, 8, 0.9))       # the hook stays tight
            if 'remember it for me' in t:
                P.append((sec, 'dblR', t, n, 'af_bella', 0.33, 0.6, 9, 0.9))
                P.append((sec, 'harm', t, [(s, d, third_up(m - tr) + tr) for s, d, m in n], 'af_bella', 0.22, 0.35, 10, 0.9))
    P.append(('intro', 'chop', 'best night of my life', sh(BEST, 8), 'af_heart', 0.8, 0.0, 40, 0.9))
    for sec in ('drop1', 'drop2', 'drop3'):
        tr = TR.get(sec, 0)
        for b in range(0, dict(FORM)[sec], 2):
            n = [(s + 4 * b, d, m + tr) for s, d, m in BEST]
            P.append((sec, 'chop', 'best night of my life', n, 'af_heart', 0.9, 0.0, 50 + b, 0.9))
            for j, (v, pan) in enumerate((('af_bella', -0.8), ('af_heart', 0.8), ('af_nicole', -0.4))):
                P.append((sec, 'crowd', 'best night of my life', [(s, d, m - (12 if j == 3 else 0)) for s, d, m in n], v, 0.17,
                          pan, 60 + 7 * j + b, 0.88 + 0.02 * j))
    for i, t in enumerate(VERSE1):
        n = fit(t, .5 + 8 * i, VC[i], 7.5 + 8 * i, speed=0.88)
        P.append(('bridge', 'lead', t, n, 'af_heart', BGAIN[i], 0.0, 2 + i, 0.88))
    t, n = OUTRO
    P.append(('outro', 'lead', t, [(s, d, m + 1) for s, d, m in n], 'af_heart', 1.0, 0.0, 80, 0.9))
    P.append(('outro', 'dblL', t, [(s, d, m + 1) for s, d, m in n], 'af_heart', 0.3, -0.5, 81, 0.9))
    return P


def holds():
    """(name, section, segs relative to that section, voice, gain, pan, seed)"""
    H = []
    for sec in ('chorus1', 'chorus2', 'chorus3'):
        tr = TR.get(sec, 0); segs = [(s, d, m + tr, v) for s, d, m, v in RIFF]
        H.append((f'riff-{sec}', sec, segs, 'af_heart', 0.8, 0.0, 85))
        H.append((f'riff-{sec}-dbl', sec, segs, 'af_bella', 0.35, 0.55, 86))
    for sec in ('drop1', 'drop2', 'drop3'):
        tr = TR.get(sec, 0)
        for b in range(0, dict(FORM)[sec], 2):
            segs = [(s + 4 * b, d, m + tr, v) for s, d, m, v in drop_riff(b)]
            H.append((f'riff-{sec}-{b}', sec, segs, 'af_heart', 0.85, 0.0, 90 + b))
            H.append((f'riff-{sec}-{b}-dbl', sec, segs, 'af_bella', 0.4, 0.55, 100 + b))
    return H


def word_spans(text, notes, speed):
    """per word: (first syllable index, last+1) into the notes"""
    words = text.split(); spans = []; k = 0
    for w in words:
        c = sing.count(w.strip(",.!?"), speed=speed); spans.append((k, k + c)); k += c
    assert k == len(notes), (text, k, len(notes))
    return words, spans


def forget(y, t0, text, notes, gone, speed):
    """silence the gone words of a sung line: from just before each gone word's first note to just before the next word's"""
    words, spans = word_spans(text, notes, speed)
    g = np.ones(len(y)); f = int(0.015 * SR)
    for w in gone:
        a, b = spans[w]
        s = int((notes[a][0] * BEAT - t0 - 0.06) * SR)
        e = int((notes[b][0] * BEAT - t0 - 0.06) * SR) if b < len(notes) else len(y)
        s, e = max(0, s), min(len(y), e)
        g[s:e] = 0
        g[max(0, s - f):s] = np.minimum(g[max(0, s - f):s], np.linspace(1, 0, s - max(0, s - f)))
        if e < len(y):
            g[e:e + f] = np.minimum(g[e:e + f], np.linspace(0, 1, len(g[e:e + f])))
    return y * g


# ---------------------------------------------------------------- the band
rng = np.random.default_rng(124)
tt = pb.tt
add = pb.add
duck = pb.duck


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


def stab(tri):
    """the house piano: a short bright chord on the off-beat"""
    n = int(0.42 * BEAT * SR)
    y = sum(pb.piano(m + 24, n, 0.8) for m in tri) + 0.5 * pb.piano(tri[0] + 36, n, 0.6)   # above the voice, not on it
    y = y if y.ndim == 2 else np.stack([y, y], -1)
    return y * np.minimum(1, (n - np.arange(n)) / (0.02 * SR))[:, None] / 3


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
            if k == 'bridge':                                  # the memory going: one pad, darker every bar, nothing else
                if b < 7:
                    add(S['chords'], pb.supersaw_chord(tri, int(BAR * SR * (1.6 if b == 6 else 1)), 1500 - 140 * b), t0, 0.6)
                continue
            four = k in ('chorus', 'drop') or (k == 'pre' and not stop) or sec == 'verse2' or (sec == 'verse1' and b >= 4) \
                or (k == 'intro' and b >= 2)
            if four:
                for q in range(4):
                    add(S['kick'], K, t0 + q * BEAT); duck(pump, t0 + q * BEAT)
            elif k == 'verse':
                for q in (0, 2.5):
                    add(S['kick'], K, t0 + q * BEAT, 0.9); duck(pump, t0 + q * BEAT)
            if k in ('verse', 'pre', 'chorus', 'drop') and not stop and not (sec == 'verse1' and b < 2):
                for q in (1, 3):
                    add(S['snare'], CL if k == 'verse' else SN, t0 + q * BEAT, 0.9)
                    if k in ('chorus', 'drop'):
                        add(S['snare'], CL, t0 + q * BEAT, 0.5, 0.2)
            if k == 'drop' and b % 2 == 0:
                add(S['snare'], ST, t0, 0.9)                       # a stomp under each shouted BEST
            if k in ('chorus', 'drop', 'verse', 'intro') and not (k == 'intro' and b < 2):
                for q in range(4):
                    add(S['hats'], HO if k in ('drop', 'chorus') else HC, t0 + (q + .5) * BEAT, 0.8, 0.25)
                if k in ('drop', 'chorus') or sec == 'verse2':
                    for q in range(16):
                        add(S['hats'], HC, t0 + q * BEAT / 4, 0.25 + 0.2 * (q % 4 == 2), -0.3)
            if k == 'pre' and b == 2:
                for q in range(8):
                    add(S['snare'], SN, t0 + q * BAR / 8, 0.12 + 0.4 * q / 8)
            if k in ('chorus', 'drop'):
                for q in range(8):
                    add(S['bass'], pb.bass_note(root + 12 * (q % 2 == 1 and k == 'drop'), int(BEAT * 0.45 * SR), 700),
                        t0 + q * BEAT / 2, 1.0 if q % 2 else 0.8)
            elif (k in ('verse', 'pre') and not stop and not (sec == 'verse1' and b < 2)) or k == 'outro':
                for q, L in ((0, 1.4), (1.5, .4), (2, 1.9)):
                    add(S['bass'], pb.bass_note(root, int(L * BEAT * SR), 320), t0 + q * BEAT, 0.9)
            # pads, and the piano stab on every off-beat in the chorus and drop
            if k in ('chorus', 'drop'):
                add(S['chords'], pb.supersaw_chord([m + 12 for m in tri], int(BAR * SR), 3800 if k == 'drop' else 3000), t0, 0.8)
                if (k == 'drop' and b % 2 == 1) or (k == 'chorus' and b in (4, 5)):    # only where nobody is singing words
                    for q in (range(2, 4) if k == 'chorus' and b == 4 else range(4)):
                        add(S['arp'], stab(tri), t0 + (q + .5) * BEAT, 0.7 if k == 'drop' else 0.5)
            elif k == 'pre' and not stop:
                add(S['chords'], pb.supersaw_chord([m + 12 for m in tri], int(BAR * SR), 900 + 900 * b), t0, 0.8)
            elif k == 'intro':
                add(S['chords'], pb.supersaw_chord([m + 12 for m in tri], int(BAR * SR), 500 + 400 * b), t0, 0.5)
            elif k == 'verse':
                add(S['chords'], pb.supersaw_chord(tri, int(BAR * SR), 800), t0, 0.5)
            elif k == 'outro':
                add(S['chords'], pb.supersaw_chord([m + 12 for m in tri], int(BAR * SR * (2 if b == 1 else 1)), 2400), t0, 0.8)
            # the pluck: up through the chord; rests under the chorus's last line, and under the drop's shouts
            if (k in ('verse', 'intro') and not (sec == 'verse1' and b < 2)) or (k == 'chorus' and b < 6) \
                    or (k == 'pre' and not stop):
                seq = [tri[0] + 12, tri[1] + 12, tri[2] + 12, tri[1] + 24, tri[2] + 12, tri[1] + 12, tri[2] + 12, tri[0] + 24]
                for q in range(8):
                    add(S['arp'], pb.pluck(seq[q], int(0.3 * SR)), t0 + q * BEAT / 2, 0.45 + 0.2 * (q % 4 == 0),
                        0.35 * (1 if q % 2 else -1))
        if k == 'pre':
            r = pb.noise_riser(int(3 * BAR * SR)); add(S['fx'], np.stack([r, r], -1), bt(sec), 0.45)
        if k in ('chorus', 'drop'):
            add(S['fx'], pb.impact(int(3 * SR)), bt(sec), 0.9)
    for k in ('chords', 'bass', 'arp'):
        S[k] *= pump[:, None]
    return S


def vocals():
    n = int(TOTAL * SR); V = {}; lines = []
    for sec, part, text, notes, voice, gain, pan, seed, speed in vocal_parts():
        sung = text.replace('night of my', 'night ov my')          # the synth's 'of' reads as 'in'; 'ov' (ah-v) reads as 'of'
        y, t0 = sing.sing_line(sung, notes, voice=voice, speed=speed, bpm=BPM, seed=seed + 31 * len(text),
                               vib=1.0 if part in ('lead', 'chop') else 0.6)
        line = {'sec': sec, 'text': text, 'part': part, 'notes': [[bt(sec) + s * BEAT, d * BEAT, m] for s, d, m in notes]}
        if sec == 'bridge':
            i = VERSE1.index(text); gone = GONE[i]
            y = forget(y, t0, text, notes, gone, speed)
            y = signal.lfilter(*signal.butter(2, CUTOFF[i] / (sing.SR / 2), 'low'), y)
            words, spans = word_spans(text, notes, speed)
            line.update(gone=gone, sung=' '.join(w for j, w in enumerate(words) if j not in gone),
                        words=[[w, bt(sec) + notes[a][0] * BEAT] for w, (a, _) in zip(words, spans)])
        y = signal.resample_poly(y, 2, 1)
        if part not in ('lead', 'chop'):
            t0 += np.random.default_rng(seed).uniform(-0.015, 0.015)
        tr = V.setdefault({'chop': 'chop', 'crowd': 'chop'}.get(part, 'vox'), np.zeros((n, 2)))
        add(tr, y * gain, bt(sec) + t0, 1.0, pan)
        if part in ('lead', 'chop'):
            lines.append(line)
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


AUTO = {
    'intro': {'chords': (0.3, 0.8), 'kick': [0, 0, 0.6, 0.7], 'hats': 0.5},
    'verse1': {'bass': 0.7, 'hats': 0.5, 'chords': 0.8, 'arp': (0.35, 0.7), 'snare': 0.7, 'kick': 0.75},
    'pre1': {'bass': 0.75, 'chords': (0.35, 0.8), 'snare': (0.4, 0.9), 'arp': 0.55, 'kick': 0.75},
    'verse2': {'bass': 0.75, 'hats': 0.7, 'snare': 0.75, 'chords': 0.7, 'arp': 0.5, 'kick': 0.8},
    'pre2': {'bass': 0.75, 'chords': (0.35, 0.8), 'snare': (0.4, 0.9), 'arp': 0.55, 'kick': 0.75},
    'chorus1': {'arp': 0.8}, 'chorus2': {'arp': 0.8}, 'chorus3': {'arp': 0.72, 'vox': 1.12, 'chords': 0.9},
    'bridge': {'chords': (1.0, 0.45)},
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


LEVEL = {'kick': -15.0, 'snare': -20.5, 'hats': -27.0, 'bass': -17.5, 'chords': -22.5, 'arp': -26.0, 'fx': -27.0,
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
    # in the bridge the voice sits in a bigger, emptier room: what's left of a line rings into the gap where the next word was
    big = pb.reverb_ir(4.0, 3000, seed=9); a, b = int(bt('bridge') * SR), int(bt('chorus3') * SR)
    seg = V['vox'][a:b]; wet = np.stack([signal.fftconvolve(seg[:, c], big[:, c]) for c in range(2)], -1)
    m = b - a; wet = wet[:m] * np.linspace(1, 0.4, m)[:, None]; wet[-int(0.3 * SR):] *= np.linspace(1, 0, int(0.3 * SR))[:, None]
    S['vox'][a:b] += 0.35 * wet
    lead = np.abs(V['vox'] + V['chop']).max(1); env = pb.maximum_filter1d(lead, int(0.03 * SR))
    env = signal.lfilter([0.02], [1, -0.98], env); env = np.clip(env / (np.percentile(env[env > 1e-4], 50) + 1e-9), 0, 1)
    duckg = 10 ** (-5.0 * env / 20)
    for k in ('kick', 'snare', 'hats', 'fx', 'arp', 'chords'):     # the band's top end makes room for every word
        hi = signal.lfilter(*signal.butter(2, 1000 / (SR / 2), 'high'), S[k], axis=0)
        dg = duckg if k not in ('arp', 'chords') else 10 ** (-7.0 * env / 20)
        S[k] = S[k] - hi * (1 - dg)[:, None]
    gains = {}; mix = np.zeros((n, 2)); AU = automation(n)
    CM = mask(n, ('chorus',)); DM = mask(n, ('drop',))
    for k, st in S.items():
        ref = st[CM] if k in ('kick', 'snare', 'hats', 'bass', 'chords', 'vox') else (st[DM] if k in ('hold', 'chop', 'arp') else st)
        g = 10 ** ((LEVEL[k] - pb.lufs(ref)) / 20); gains[k] = round(float(20 * np.log10(g)), 1)
        S[k] = st * g * AU[k][:, None]; mix += S[k]
    room = pb.reverb_ir(1.2, 5000, seed=5); music = mix - S['vox'] - S['chop'] - S['hold']
    mix = mix + 0.07 * np.stack([signal.fftconvolve(music[:, c], room[:, c])[:n] for c in range(2)], -1)
    lev = signal.lfilter([0.0005], [1, -0.9995], np.abs(mix).max(1)) + 1e-6; thr = np.percentile(lev, 70)
    mix = mix * np.where(lev > thr, (lev / thr) ** (1 / 2 - 1), 1.0)[:, None]
    mix = signal.lfilter(*signal.butter(2, 32 / (SR / 2), 'high'), mix, axis=0)
    lo = signal.lfilter(*signal.butter(2, 70 / (SR / 2), 'low'), mix, axis=0)
    hi = signal.lfilter(*signal.butter(1, 5000 / (SR / 2), 'high'), mix, axis=0)
    mix = mix - 0.25 * lo + 0.5 * hi
    for _ in range(3):
        mix = pb.limiter(mix * 10 ** ((-10.0 - pb.lufs(mix)) / 20), 0.89)
    cut = int(bt('outro', 2) * SR) + int(0.6 * SR); r = int(0.05 * SR)        # it stops, mid-ring: gone
    mix[cut:cut + r] *= np.linspace(1, 0, r)[:, None]; mix[cut + r:] = 0
    json.dump({'bpm': BPM, 'form': FORM, 'start': START, 'lines': lines, 'holds': spans, 'tr': TR, 'cut': (cut + r) / SR},
              open(f'{OUT}/lyrics.json', 'w'), indent=1)
    np.save(f'{OUT}/mix.npy', mix.astype(np.float32))
    np.savez_compressed(f'{OUT}/stems.npz', **{k: v.astype(np.float16) for k, v in S.items()})
    import soundfile as sf
    sf.write(f'{OUT}/remember-it-for-me.wav', mix, SR, subtype='PCM_24')
    print('gains dB', gains); print('LUFS', round(pb.lufs(mix), 2), 'peak', round(float(np.abs(mix).max()), 3))


if __name__ == '__main__':
    main()
