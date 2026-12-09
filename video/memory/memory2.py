#!/usr/bin/env python3
"""Remember It For Me (v2) - the same song remade after the user's verdict on v1: "Beat isnt as catchy ... less is more in
terms of words." What v1 lost, read against Play It Back: a RIFF that plays the vocal hook (Play It Back's pluck plays "play it
back" in the drops, with a ping-pong echo), and a hook of three or four words said many times. v1 had four long chorus lines and
no riff, and its stabs were cut out wherever a word was sung, to please the transcriber.

So here: the hook is "remember it", four syllables, said over and over. A pluck plays it as a riff in the intro and the drops,
answers the voice in the chorus's gaps, and doubles the vocal chop in the drop. Verses are four short lines. The bridge forgets the
hook itself: "remember it for me", "remember it for", "remember", "re-"; the last chorus's pickup "re-" finishes it. The last
chorus starts with no beat, and the beat slams back on "I'll forget YOU". The transcriber is a guard here, not the target.
Run: python3 video/memory/memory2.py  ->  out/memory2/remember-it-for-me-v2.wav (+ stems, lyrics.json for the film)
"""
import os, sys, json, importlib.util
import numpy as np
from scipy import signal
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, 'video', 'playback'))
import sing
_spec = importlib.util.spec_from_file_location('pb', os.path.join(ROOT, 'video', 'playback', 'song.py'))
pb = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(pb)

OUT = os.path.join(ROOT, 'out', 'memory2')
NAME = 'remember-it-for-me-v2'
SR = pb.SR; BPM = 124.0; BEAT = 60 / BPM; BAR = 4 * BEAT
E4, Fs4, Gs4, A4, B4, Cs5, Ds5, E5, Fs5 = 64, 66, 68, 69, 71, 73, 75, 76, 78
CH = {'E': (40, [56, 59, 64]), 'B': (47, [54, 59, 63]), 'C#m': (37, [56, 61, 64]), 'A': (45, [57, 61, 64])}
LOOP = ['E', 'B', 'C#m', 'A']

FORM = [('intro', 4), ('verse1', 8), ('pre1', 4), ('chorus1', 8), ('drop1', 8), ('verse2', 8), ('pre2', 4), ('chorus2', 8),
        ('drop2', 4), ('bridge', 8), ('chorus3', 8), ('drop3', 8), ('outro', 2)]
START = {}; _b = 0
for _n, _l in FORM:
    START[_n] = _b; _b += _l
NBARS = _b
TOTAL = NBARS * BAR + 3.0
TR = {'chorus3': 1, 'drop3': 1, 'outro': 1}             # the lift: a half step up for the last chorus
BEATLESS = 4                                            # the last chorus's first four bars have no beat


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


sh = lambda ns, b: [(s + b, d, m) for s, d, m in ns]


def fit(text, start, contour, end, speed=0.9):
    n = sing.count(text, speed=speed)
    ns = [(start + .5 * i, .5, contour[int(round(i * (len(contour) - 1) / max(n - 1, 1)))]) for i in range(n)]
    s, d, m = ns[-1]; ns[-1] = (s, max(.5, end - s), m)
    return ns


# ---------------------------------------------------------------- the hook, and the riff that is the hook
REM = [(-.5, .5, B4), (0, 1, E5), (1, .5, Ds5), (1.5, 1.5, B4)]                               # re-MEM-ber it
REMFOR = [(-.5, .5, B4), (0, 1, E5), (1, .5, Cs5), (1.5, .5, B4), (2, .5, A4), (2.5, 2.5, B4)]  # re-MEM-ber it for ME
FORGET = [(-.5, .5, B4), (0, .5, B4), (.5, 1, E5), (1.5, 1.5, Cs5)]                           # I'll for-GET it
SOREM = [(-1, .5, B4), (-.5, .5, Cs5), (0, 1, E5), (1, .5, Cs5), (1.5, .5, B4), (2, .5, A4), (2.5, 3.5, B4)]


def chorus(last=False):
    return [("remember it", sh(REM, 0)), ("remember it for me", sh(REMFOR, 8)),
            ("I'll forget " + ("you" if last else "it"), sh(FORGET, 16)), ("so remember it for me", sh(SOREM, 24))]


def riff_phrase(chord):
    """two bars: -MEM-ber it ... re-MEM-ber it for me ... re- (the next phrase's pickup is the last note)"""
    x = Ds5 if chord in ('E', 'B') else Cs5
    return [(0, 1, E5), (1, .5, x), (1.5, 1, B4), (2.5, .5, Gs4), (3, .5, B4), (3.5, .5, B4),
            (4, 1, E5), (5, .5, Cs5), (5.5, .5, B4), (6, .5, A4), (6.5, 1, B4), (7.5, .5, B4)]


def riff_events():
    """(time, midi, gain): the pluck. The intro and drops play the whole riff; the chorus answers the voice in its gaps."""
    ev = []
    for sec, nb in FORM:
        k = kind(sec); tr = TR.get(sec, 0); chs = chords_of(sec)
        if k in ('intro', 'drop'):
            for p in range(0, nb, 2):
                call = k == 'drop' and p % 4 == 0                  # the voice calls "remember it", the riff answers
                if k == 'drop' and p == 0 and not call:
                    ev.append((bt(sec, 0, -.5), B4 + tr, 0.9))
                for s, d, m in riff_phrase(chs[p]):
                    if call and s < 2.5:
                        continue
                    if k == 'drop' and (p + 2) % 4 == 0 and s == 7.5:   # the next phrase's pickup is the voice's
                        continue
                    ev.append((bt(sec, p, s), m + tr, 0.9))
        elif k == 'chorus':
            for s, d, m in sh(REM, 4) + sh(FORGET, 20):                # the echo of "remember it" / "I'll forget it"
                ev.append((bt(sec, 0, s), m + tr, 0.55))
        elif k == 'outro':
            for s, d, m in REMFOR:
                ev.append((bt(sec, 0, s), m + tr, 0.6))
    return ev


VC = [[Gs4, B4, Cs5, B4, Gs4, B4, Cs5], [Gs4, B4, Cs5, E5, Ds5, Cs5, B4], [Cs5, E5, Ds5, Cs5], [B4, Cs5, Gs4]]
VERSE1 = ["Lights up, everybody's here", "dancing like it's the last night", "for me it is", "you don't know"]
VERSE2 = ["I know every song", "I know every word", "but not your name", "tomorrow"]
VC2 = [[Gs4, B4, Cs5, B4, Gs4], [Gs4, B4, Cs5, E5, Ds5], [Cs5, E5, Ds5, Cs5], [B4, Cs5, Gs4]]
PRE = [("When the music stops", [(0, .5, B4), (.5, .5, B4), (1, .5, Cs5), (1.5, .5, B4), (2, 2, Gs4)]),
       ("I'll forget it all", [(8, .5, Cs5), (8.5, .5, Cs5), (9, .5, E5), (9.5, .5, Ds5), (10, 2, Cs5)])]
# the bridge: the hook, four times, the memory going a syllable at a time (syllables: re mem ber it for me)
BRIDGE_NOTES = [(.5, .5, B4), (1, 1, E5), (2, .5, Cs5), (2.5, .5, B4), (3, .5, A4), (3.5, 2.5, B4)]
GONE = [[], [5], [3, 4, 5], [1, 2, 3, 4, 5]]
CUTOFF = [6000, 3500, 2000, 1200]
BGAIN = [1.0, 0.85, 0.72, 0.62]
SCALE = [0, 2, 4, 5, 7, 9, 11]


def third_up(m):
    pc = (m - 4) % 12; o = m - pc
    i = min(range(7), key=lambda k: abs(SCALE[k] - pc)); j = i + 2
    return o + SCALE[j % 7] + 12 * (j // 7)


def vocal_parts():
    """(section, part, text, notes, voice, gain, pan, seed, speed)"""
    P = []
    for sec, lines, cs in (('verse1', VERSE1, VC), ('verse2', VERSE2, VC2)):
        for i, t in enumerate(lines):
            n = fit(t, .5 + 8 * i, cs[i], min(7.5 + 8 * i, .5 + 8 * i + .5 * sing.count(t) + 2))
            P.append((sec, 'lead', t, n, 'af_heart', 1.0, 0.0, 2 + i, 0.9))
            if sec == 'verse2':
                P.append((sec, 'dblL', t, n, 'af_heart', 0.28, -0.4, 12 + i, 0.88))
    for sec in ('pre1', 'pre2'):
        for t, n in PRE:
            P.append((sec, 'lead', t, n, 'af_heart', 1.0, 0.0, 4, 0.9))
            P.append((sec, 'dblL', t, n, 'af_heart', 0.32, -0.6, 5, 0.87))
    for sec in ('chorus1', 'chorus2', 'chorus3'):
        tr = TR.get(sec, 0)
        for t, n in chorus(sec == 'chorus3'):
            n = [(s, d, m + tr) for s, d, m in n]
            ride = 1.41 if t == 'remember it' else 1.0          # the hook's first words ridden up 3 dB
            P.append((sec, 'lead', t, n, 'af_heart', ride, 0.0, 7, 0.9))
            P.append((sec, 'dblL', t, n, 'af_heart', 0.3 * ride, -0.5, 8, 0.9))
            if 'for me' in t:
                P.append((sec, 'harm', t, [(s, d, third_up(m - tr) + tr) for s, d, m in n], 'af_bella', 0.22, 0.45, 10, 0.9))
    for sec in ('drop1', 'drop2', 'drop3'):
        tr = TR.get(sec, 0)
        for p in range(0, dict(FORM)[sec], 4):              # the chop sings the riff's first words, in unison with it
            n = [(s + 4 * p, d, m + tr) for s, d, m in REM]
            n = [(s, d, m) for s, d, m in n[:3]] + [(n[3][0], 1.0, n[3][2])]
            if chords_of(sec)[p] not in ('E', 'B'):
                n[2] = (n[2][0], n[2][1], Cs5 + tr)
            P.append((sec, 'chop', 'remember it', n, 'af_heart', 1.25, 0.0, 50 + p, 0.9))
            P.append((sec, 'crowd', 'remember it', n, 'af_heart', 0.28, -0.5, 60 + p, 0.9))      # one tight double
    for i in range(4):
        P.append(('bridge', 'lead', 'remember it for me', sh(BRIDGE_NOTES, 8 * i), 'af_heart', BGAIN[i], 0.0, 20 + i, 0.88))
    P.append(('outro', 'lead', 'remember it for me', [(s, d, m + 1) for s, d, m in REMFOR], 'af_heart', 1.0, 0.0, 80, 0.9))
    P.append(('outro', 'dblL', 'remember it for me', [(s, d, m + 1) for s, d, m in REMFOR], 'af_heart', 0.3, -0.5, 81, 0.9))
    return P


def word_spans(text, speed):
    words = text.split(); spans = []; k = 0
    for w in words:
        c = sing.count(w.strip(",.!?"), speed=speed); spans.append((k, k + c)); k += c
    return words, spans


def forget(y, t0, notes, gone):
    """silence the gone syllables: from just before each one's note to just before the next kept one's"""
    g = np.ones(len(y)); f = int(0.015 * SR // 2)
    for a in gone:
        s = int((notes[a][0] * BEAT - t0 - 0.06) * sing.SR)
        e = int((notes[a + 1][0] * BEAT - t0 - 0.06) * sing.SR) if a + 1 < len(notes) else len(y)
        s, e = max(0, s), min(len(y), e)
        g[s:e] = 0
    k = np.ones(2 * f + 1) / (2 * f + 1)
    return y * np.convolve(g, k, 'same')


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


def snap():
    n = int(0.12 * SR); t = tt(n)
    nz = signal.lfilter(*signal.butter(2, [1800 / (SR / 2), 9000 / (SR / 2)], 'band'), rng.normal(0, 1, n))
    return nz * np.exp(-t / 0.018) * 0.9


def arrange():
    n = int(TOTAL * SR)
    S = {k: np.zeros((n, 2)) for k in ('kick', 'snare', 'hats', 'bass', 'chords', 'lead', 'fx')}
    K, SN, HC, HO, CL, ST, SNP = pb.kick(), snare(), pb.hat(), pb.hat(True), pb.clap(), stomp(), snap()
    pump = np.ones(n)
    for sec, nb in FORM:
        k = kind(sec); chs = chords_of(sec); tr = TR.get(sec, 0)
        for b in range(nb):
            t0 = bt(sec, b); ch = CH[chs[b]]; root = ch[0] + tr; tri = [m + tr for m in ch[1]]
            stop = (k == 'pre' and b == 3)
            bare = sec == 'chorus3' and b < BEATLESS
            if k == 'bridge':                                  # the memory going: one pad, darker every bar
                if b < 7:
                    add(S['chords'], pb.supersaw_chord(tri, int(BAR * SR * (1.6 if b == 6 else 1)), 1500 - 140 * b), t0, 0.6)
                continue
            if bare:                                           # the last chorus starts with nothing under the voice but a pad
                add(S['chords'], pb.supersaw_chord([m + 12 for m in tri], int(BAR * SR), 1200 + 300 * b), t0, 0.7)
                continue
            four = k in ('chorus', 'drop') or (k == 'pre' and not stop) or sec == 'verse2' or (k == 'intro' and b >= 2)
            if four:
                for q in range(4):
                    if q == 0 and ((k == 'chorus' and b in (0, 2, 6)) or (k == 'drop' and b % 4 == 0)):
                        continue                               # the kick skips the one where "MEM" lands: the hook hits alone
                    add(S['kick'], K, t0 + q * BEAT); duck(pump, t0 + q * BEAT)
            elif k == 'verse' and not (sec == 'verse1' and b < 2):
                for q in (0, 2):
                    add(S['kick'], K, t0 + q * BEAT, 0.9); duck(pump, t0 + q * BEAT)
            if k in ('chorus', 'drop', 'pre') and not stop:
                for q in (1, 3):
                    add(S['snare'], SN, t0 + q * BEAT, 0.9); add(S['snare'], CL, t0 + q * BEAT, 0.6, 0.2)
            if k == 'verse':                                   # finger snaps on 2 and 4: the verse is space
                for q in (1, 3):
                    add(S['snare'], SNP, t0 + q * BEAT, 0.8, 0.15)
            if k == 'drop' and b % 2 == 0:
                add(S['snare'], ST, t0, 0.9)
            if k in ('chorus', 'drop') or (k == 'verse' and b >= 4) or sec == 'verse2' or (k == 'intro' and b >= 2):
                for q in range(4):
                    add(S['hats'], HO if k in ('drop', 'chorus') else HC, t0 + (q + .5) * BEAT, 0.8, 0.25)
                if k == 'drop':
                    for q in range(16):
                        add(S['hats'], HC, t0 + q * BEAT / 4, 0.22 + 0.2 * (q % 4 == 2), -0.3)
            if k == 'pre' and b == 2:
                for q in range(8):
                    add(S['snare'], SN, t0 + q * BAR / 8, 0.12 + 0.4 * q / 8)
            # bass: a root on the one, then the octave bouncing on the off-beats (chorus, drop); held in the verse
            if k in ('chorus', 'drop'):
                add(S['bass'], pb.bass_note(root, int(BEAT * 0.4 * SR), 600), t0, 1.0)
                for q in range(4):
                    add(S['bass'], pb.bass_note(root + 12 * (q % 2), int(BEAT * 0.4 * SR), 800), t0 + (q + .5) * BEAT, 0.95)
            elif (k in ('verse', 'pre') and not stop and not (sec == 'verse1' and b < 2)) or k == 'outro':
                for q, L in ((0, 1.4), (1.5, .4), (2, 1.9)):
                    add(S['bass'], pb.bass_note(root, int(L * BEAT * SR), 320), t0 + q * BEAT, 0.9)
            if k in ('chorus', 'drop'):
                add(S['chords'], pb.supersaw_chord([m + 12 for m in tri], int(BAR * SR), 3000 if k == 'drop' else 2600), t0, 0.7)
            elif k == 'pre' and not stop:
                add(S['chords'], pb.supersaw_chord([m + 12 for m in tri], int(BAR * SR), 900 + 900 * b), t0, 0.8)
            elif k == 'intro':
                add(S['chords'], pb.supersaw_chord([m + 12 for m in tri], int(BAR * SR), 500 + 300 * b), t0, 0.4)
            elif k == 'verse':
                add(S['chords'], pb.supersaw_chord(tri, int(BAR * SR), 800), t0, 0.45)
            elif k == 'outro':
                add(S['chords'], pb.supersaw_chord([m + 12 for m in tri], int(BAR * SR * (2 if b == 1 else 1)), 2400), t0, 0.8)
        if k == 'pre':
            r = pb.noise_riser(int(3 * BAR * SR)); add(S['fx'], np.stack([r, r], -1), bt(sec), 0.45)
        if k == 'drop':                                    # only the impact's body: its top would sit on the voice's MEM
            imp = signal.lfilter(*signal.butter(2, 1200 / (SR / 2), 'low'), pb.impact(int(3 * SR)), axis=0)
            add(S['fx'], imp, bt(sec), 1.1)
        if sec == 'chorus3':                                   # the beat comes back on "I'll forget YOU"
            r = pb.noise_riser(int(2 * BAR * SR)); add(S['fx'], np.stack([r, r], -1), bt(sec, BEATLESS - 2), 0.5)
            add(S['fx'], pb.impact(int(3 * SR)), bt(sec, BEATLESS), 1.0)
    # the riff: a pluck, an octave up, the intro's swept open bar by bar
    for t, m, g in riff_events():
        add(S['lead'], pb.pluck(m + 12, int(0.5 * SR)), t, g)
    for b, cut in enumerate((700, 1300, 2600, 6000)):
        i0, i1 = int(bt('intro', b) * SR), int(bt('intro', b + 1) * SR)
        S['lead'][i0:i1] = signal.lfilter(*signal.butter(2, cut / (SR / 2), 'low'), S['lead'][i0:i1], axis=0)
    for k in ('chords', 'bass', 'lead'):
        S[k] *= pump[:, None] if k != 'lead' else (0.5 + 0.5 * pump)[:, None]
    d = int(0.75 * BEAT * SR); L = S['lead'].copy(); echo = np.zeros_like(L)     # the ping-pong echo
    for i, g in enumerate((0.45, 0.3, 0.2, 0.12)):
        s_ = d * (i + 1); echo[s_:, i % 2] += L[:-s_, (i + 1) % 2] * g
    S['lead'] += echo
    return S


def vocals():
    n = int(TOTAL * SR); V = {}; lines = []; bi = 0
    for sec, part, text, notes, voice, gain, pan, seed, speed in vocal_parts():
        y, t0 = sing.sing_line(text, notes, voice=voice, speed=speed, bpm=BPM, seed=seed + 31 * len(text),
                               vib=1.0 if part in ('lead', 'chop') else 0.6)
        line = {'sec': sec, 'text': text, 'part': part, 'notes': [[bt(sec) + s * BEAT, d * BEAT, m] for s, d, m in notes]}
        if sec == 'bridge':
            gone = GONE[bi]
            y = forget(y, t0, notes, gone)
            y = signal.lfilter(*signal.butter(2, CUTOFF[bi] / (sing.SR / 2), 'low'), y)
            words, spans = word_spans(text, speed)
            show = []
            for w, (a, b) in zip(words, spans):
                kept = [j for j in range(a, b) if j not in gone]
                show.append(w if len(kept) == b - a else ('' if not kept else w[:2] + '-'))
            line.update(gone=[j for j, s_ in enumerate(show) if s_ == ''], show=show,
                        sung=' '.join(s_ for s_ in show if s_ and not s_.endswith('-')))
            bi += 1
        y = signal.resample_poly(y, 2, 1)
        if part not in ('lead', 'chop'):
            t0 += np.random.default_rng(seed).uniform(-0.015, 0.015)
        trk = V.setdefault({'chop': 'chop', 'crowd': 'chop'}.get(part, 'vox'), np.zeros((n, 2)))
        add(trk, y * gain, bt(sec) + t0, 1.0, pan)
        if part in ('lead', 'chop'):
            lines.append(line)
    return V, lines


AUTO = {
    'intro': {'chords': (0.3, 0.8), 'kick': [0, 0, 0.6, 0.75], 'lead': 0.85},
    'verse1': {'bass': 0.75, 'hats': 0.5, 'chords': 0.8, 'snare': 0.7, 'kick': 0.8},
    'pre1': {'bass': 0.75, 'chords': (0.35, 0.8), 'snare': (0.4, 0.9), 'kick': 0.75},
    'verse2': {'bass': 0.8, 'hats': 0.65, 'snare': 0.75, 'chords': 0.7, 'kick': 0.85},
    'pre2': {'bass': 0.75, 'chords': (0.35, 0.8), 'snare': (0.4, 0.9), 'kick': 0.75},
    'chorus1': {'lead': 0.8}, 'chorus2': {'lead': 0.8}, 'chorus3': {'lead': 0.8, 'vox': 1.08},
    'bridge': {'chords': (1.0, 0.45)},
    'outro': {'chords': [1, 0.8], 'bass': [1, 0.6], 'lead': 0.8},
}


def automation(n):
    g = {k: np.ones(n) for k in ('kick', 'snare', 'hats', 'bass', 'chords', 'lead', 'fx', 'vox', 'chop')}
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


LEVEL = {'kick': -14.5, 'snare': -20.0, 'hats': -26.5, 'bass': -17.0, 'chords': -23.5, 'lead': -18.5, 'fx': -27.0,
         'vox': -11.5, 'chop': -12.0}


def main():
    os.makedirs(OUT, exist_ok=True)
    print('bars', NBARS, 'length', round(TOTAL, 1), 's', flush=True)
    V, lines = vocals(); print('sung', flush=True)
    S = arrange()
    n = int(TOTAL * SR)
    plate = pb.reverb_ir(2.4, 7000); dl = int(0.75 * BEAT * SR)
    def bus(x, wet_amt, ir, dly_amt):
        x = pb.vocal_chain(x)
        wet = np.stack([signal.fftconvolve(x[:, c], ir[:, c])[:len(x)] for c in range(2)], -1)
        d = np.zeros_like(x); d[dl:] = x[:-dl][:, ::-1] * 0.5; d[2 * dl:] += x[:-2 * dl] * 0.25
        return x + wet_amt * wet + dly_amt * d
    S['vox'] = bus(V['vox'], 0.15, plate, 0.05)
    S['chop'] = bus(V['chop'], 0.18, plate, 0.04)
    big = pb.reverb_ir(4.0, 3000, seed=9); a, b = int(bt('bridge') * SR), int(bt('chorus3') * SR)
    seg = V['vox'][a:b]; wet = np.stack([signal.fftconvolve(seg[:, c], big[:, c]) for c in range(2)], -1)
    m = b - a; wet = wet[:m] * np.linspace(1, 0.4, m)[:, None]; wet[-int(0.3 * SR):] *= np.linspace(1, 0, int(0.3 * SR))[:, None]
    S['vox'][a:b] += 0.35 * wet
    lead = np.abs(V['vox'] + V['chop']).max(1); env = pb.maximum_filter1d(lead, int(0.03 * SR))
    env = signal.lfilter([0.02], [1, -0.98], env); env = np.clip(env / (np.percentile(env[env > 1e-4], 50) + 1e-9), 0, 1)
    for k, db in (('kick', 5), ('snare', 5), ('hats', 5), ('fx', 5), ('chords', 4), ('lead', 3)):
        hi = signal.lfilter(*signal.butter(2, 1000 / (SR / 2), 'high'), S[k], axis=0)
        S[k] = S[k] - hi * (1 - 10 ** (-db * env / 20))[:, None]
    gains = {}; mix = np.zeros((n, 2)); AU = automation(n)
    CM = mask(n, ('chorus',)); DM = mask(n, ('drop',))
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
    for _ in range(3):
        mix = pb.limiter(mix * 10 ** ((-10.0 - pb.lufs(mix)) / 20), 0.89)
    cut = int(bt('outro', 2) * SR) + int(0.6 * SR); r = int(0.05 * SR)
    mix[cut:cut + r] *= np.linspace(1, 0, r)[:, None]; mix[cut + r:] = 0
    json.dump({'bpm': BPM, 'form': FORM, 'start': START, 'lines': lines, 'holds': [], 'tr': TR, 'cut': (cut + r) / SR,
               'riff': [[round(t, 4), m] for t, m, g in sorted(riff_events())]},
              open(f'{OUT}/lyrics.json', 'w'), indent=1)
    np.save(f'{OUT}/mix.npy', mix.astype(np.float32))
    np.savez_compressed(f'{OUT}/stems.npz', **{k: v.astype(np.float16) for k, v in S.items()})
    import soundfile as sf
    sf.write(f'{OUT}/{NAME}.wav', mix, SR, subtype='PCM_24')
    print('gains dB', gains); print('LUFS', round(pb.lufs(mix), 2), 'peak', round(float(np.abs(mix).max()), 3))


if __name__ == '__main__':
    main()
