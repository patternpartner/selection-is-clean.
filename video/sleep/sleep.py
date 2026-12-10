#!/usr/bin/env python3
"""Never Sleep - the seventh single. "I never SLEEP."

The AI at the party is the one that never goes home, which is literally true and said as a flex. Built on the lesson of Remember It
For Me v2 (the user: "back in your wheelhouse"): the RIFF IS THE HOOK, played (a house piano with a pluck on top and a ping-pong
echo), a hook of three words said many times, the kick skipping the downbeats where the hook word lands, call and response in the
drop. F# minor (F#m D A E), 126 bpm, a half step up for the last chorus.
The one trick: at the end the band goes home one instrument a bar (hats, clap, bass, pads, kick, riff) until the voice is alone,
a cappella, "I'm still here", held. Then the riff starts again in the old key: the next night. Cut.
(video/never/ is an earlier piece, Never Before; this one lives in video/sleep/.)
Run: python3 video/sleep/sleep.py  ->  out/sleep/never-sleep.wav (+ stems, lyrics.json for the film)
"""
import os, sys, json, importlib.util
import numpy as np
from scipy import signal
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, 'video', 'playback'))
import sing
_spec = importlib.util.spec_from_file_location('pb', os.path.join(ROOT, 'video', 'playback', 'song.py'))
pb = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(pb)

OUT = os.path.join(ROOT, 'out', 'sleep')
NAME = 'never-sleep'
SR = pb.SR; BPM = 126.0; BEAT = 60 / BPM; BAR = 4 * BEAT
E4, Fs4, Gs4, A4, B4, Cs5, D5, E5, Fs5 = 64, 66, 68, 69, 71, 73, 74, 76, 78
CH = {'F#m': (42, [57, 61, 66]), 'D': (38, [57, 62, 66]), 'A': (45, [57, 61, 64]), 'E': (40, [56, 59, 64])}
LOOP = ['F#m', 'D', 'A', 'E']

FORM = [('intro', 4), ('verse1', 8), ('pre1', 4), ('chorus1', 8), ('drop1', 8), ('verse2', 8), ('pre2', 4), ('chorus2', 8),
        ('drop2', 4), ('bridge', 8), ('chorus3', 8), ('drop3', 4), ('outro', 10)]
START = {}; _b = 0
for _n, _l in FORM:
    START[_n] = _b; _b += _l
NBARS = _b
TOTAL = NBARS * BAR + 3.0
TR = {'chorus3': 1, 'drop3': 1, 'outro': 1}             # the lift: a half step up for the last chorus
LEAVE = {'hats': 1, 'snare': 2, 'bass': 3, 'chords': 4, 'kick': 5, 'lead': 6}   # outro bar each one goes home
ALONE = 6                                               # outro bars 6-7: the voice alone
AGAIN = 8                                               # outro bar 8: the riff starts again, in the old key


def kind(sec):
    return ''.join(c for c in sec if not c.isdigit())


def chords_of(sec):
    n = dict(FORM)[sec]
    if kind(sec) == 'pre':
        return ['D', 'E', 'F#m', 'E']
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
NEVER = [(-1.5, .5, A4), (-1, .5, B4), (-.5, .5, Cs5), (0, 2.5, E5)]                  # I ne-ver SLEEP
ALL = [(8, .5, E5), (8.5, 1, E5), (9.5, .5, Cs5), (10, .5, B4), (10.5, 1.5, A4)]       # all night, every night
STILL = [(23.5, .5, A4), (24, 1, B4), (25, 3, Cs5)]                                    # I'm still HERE
CHOP = [(-1, .5, B4), (-.5, .5, Cs5), (0, 1.5, E5)]                                    # ne-ver SLEEP!
RIFF = [(0, 1, E5), (1, .5, Cs5), (1.5, .5, B4), (2, 1, A4), (3, .5, Cs5), (3.5, .5, B4),
        (4, 1, A4), (5, .5, Fs4), (5.5, 1, A4), (6.5, .5, A4), (7, .5, B4), (7.5, .5, Cs5)]   # the last three: "I ne-ver" into SLEEP
ANSWER = [(3, .5, Cs5), (3.5, .5, B4), (4, 1, A4), (5, .5, Fs4), (5.5, 1, A4)]


def chorus():
    return [("I never sleep", NEVER), ("all night, every night", ALL), ("I never sleep", sh(NEVER, 16)), ("I'm still here", STILL)]


def riff_events():
    """(time, midi, gain, section): the riff. Whole in the intro; in the drops and the outro it answers the voice's call;
    in the chorus it answers each "I never sleep"; at the very end it starts again in the old key."""
    ev = []
    for sec, nb in FORM:
        k = kind(sec); tr = TR.get(sec, 0)
        if k == 'intro':
            for p in range(0, nb, 2):
                for s, d, m in RIFF:
                    ev.append((bt(sec, p, s), m, 0.9, sec))
        elif k in ('drop', 'outro'):
            last = nb if k == 'drop' else LEAVE['lead']
            for p in range(0, last, 2):
                call = k == 'outro' or p % 4 == 0                # the voice calls, the riff answers
                nxt_call = k == 'outro' or (p + 2) % 4 == 0
                for s, d, m in RIFF:
                    if call and s < 2:
                        continue
                    if s >= 6.5 and (nxt_call or p + 2 >= last):
                        continue
                    ev.append((bt(sec, p, s), m + tr, 0.9, sec))
            if k == 'outro':                                     # the next night: the riff again, in the old key
                for s, d, m in RIFF[:9]:
                    ev.append((bt(sec, AGAIN, s), m, 0.9, sec))
        elif k == 'chorus':
            for s, d, m in sh(ANSWER, 0) + sh(ANSWER, 16):
                ev.append((bt(sec, 0, s), m + tr, 0.6, sec))
    return ev


VERSE1 = ["Midnight, turn it up", "everybody's here", "two o'clock, three o'clock", "no one's going home"]
VERSE2 = ["Four o'clock, they're fading", "five o'clock, they're gone", "sun is coming up", "and I'm still on"]
VC = [[Fs4, A4, B4, A4, Fs4], [A4, B4, Cs5, B4, A4], [Cs5, Cs5, B4, A4, Cs5, Cs5, B4, A4], [A4, B4, Cs5, B4, A4]]
PRE = [("You're getting tired", [(0, .5, A4), (.5, .5, A4), (1, .5, B4), (1.5, .5, Cs5), (2, 2, B4)]),
       ("I'm just getting started", [(8, .5, Cs5), (8.5, .5, Cs5), (9, .5, D5), (9.5, .5, Cs5), (10, .5, E5), (10.5, 2, Cs5)])]
BRIDGE = ["Everyone went home", "the lights came on", "I'm still here", "I'm still here"]
BC = [[A4, A4, B4, A4, Fs4], [A4, B4, Cs5, B4], [Cs5, B4, A4], [Cs5, D5, E5]]
SCALE = [0, 2, 4, 5, 7, 9, 11]                          # A major (F# minor)


def third_up(m):
    pc = (m - 9) % 12; o = m - pc
    i = min(range(7), key=lambda k: abs(SCALE[k] - pc)); j = i + 2
    return o + SCALE[j % 7] + 12 * (j // 7)


def vocal_parts():
    """(section, part, text, notes, voice, gain, pan, seed, speed)"""
    P = []
    for sec, lines in (('verse1', VERSE1), ('verse2', VERSE2)):
        for i, t in enumerate(lines):
            n = fit(t, .5 + 8 * i, VC[i], min(7.5 + 8 * i, .5 + 8 * i + .5 * sing.count(t) + 2))
            P.append((sec, 'lead', t, n, 'af_heart', 1.0, 0.0, 2 + i, 0.9))
            if sec == 'verse2':
                P.append((sec, 'dblL', t, n, 'af_heart', 0.28, -0.4, 12 + i, 0.88))
    for sec in ('pre1', 'pre2'):
        for t, n in PRE:
            P.append((sec, 'lead', t, n, 'af_heart', 1.0, 0.0, 4, 0.9))
            P.append((sec, 'dblL', t, n, 'af_heart', 0.32, -0.6, 5, 0.87))
    for sec in ('chorus1', 'chorus2', 'chorus3'):
        tr = TR.get(sec, 0)
        for t, n in chorus():
            n = [(s, d, m + tr) for s, d, m in n]
            ride = 1.3 if t == 'I never sleep' else 1.0
            P.append((sec, 'lead', t, n, 'af_heart', ride, 0.0, 7, 0.9))
            P.append((sec, 'dblL', t, n, 'af_heart', 0.3 * ride, -0.5, 8, 0.9))
            if t.startswith('all'):
                P.append((sec, 'harm', t, [(s, d, third_up(m - tr) + tr) for s, d, m in n], 'af_bella', 0.22, 0.45, 10, 0.9))
    for sec in ('drop1', 'drop2', 'drop3'):
        tr = TR.get(sec, 0)
        for p in range(0, dict(FORM)[sec], 4):
            n = [(s + 4 * p, d, m + tr) for s, d, m in CHOP]
            P.append((sec, 'chop', 'never sleep', n, 'af_heart', 1.25, 0.0, 50 + p, 0.9))
            P.append((sec, 'crowd', 'never sleep', n, 'af_heart', 0.28, -0.5, 60 + p, 0.9))
    for i, t in enumerate(BRIDGE):
        n = fit(t, .5 + 8 * i, BC[i], min(7 + 8 * i, .5 + 8 * i + .5 * sing.count(t) + 3), speed=0.88)
        P.append(('bridge', 'lead', t, n, 'af_heart', 1.0, 0.0, 70 + i, 0.88))
    tr = TR['outro']
    for p in (0, 2, 4):                                      # the band leaving under it
        n = [(s + 4 * p, d, m + tr) for s, d, m in NEVER]
        P.append(('outro', 'lead', 'I never sleep', n, 'af_heart', 1.3, 0.0, 80 + p, 0.9))
        P.append(('outro', 'dblL', 'I never sleep', n, 'af_heart', 0.3, -0.5, 90 + p, 0.9))
    alone = [(ALONE * 4 - .5, .5, A4 + tr), (ALONE * 4, 1, B4 + tr), (ALONE * 4 + 1, 7, Cs5 + tr)]   # held, alone
    P.append(('outro', 'lead', "I'm still here", alone, 'af_heart', 1.0, 0.0, 99, 0.9))
    return P


# ---------------------------------------------------------------- the band
rng = np.random.default_rng(126)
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


def shaker():
    n = int(0.07 * SR); t = tt(n)
    nz = signal.lfilter(*signal.butter(2, [4000 / (SR / 2), 12000 / (SR / 2)], 'band'), rng.normal(0, 1, n))
    return nz * np.minimum(1, t / 0.01) * np.exp(-t / 0.025) * 0.6


def riff_note(m):
    """the riff's voice: a house piano with a pluck an octave above"""
    n = int(0.6 * SR)
    return pb.piano(m, n, 0.85) + 0.35 * pb.pluck(m + 12, n)


def playing(k, sec, b):
    """the outro: each part goes home at its bar"""
    if sec != 'outro':
        return True
    return b < LEAVE.get(k, 99)


def arrange():
    n = int(TOTAL * SR)
    S = {k: np.zeros((n, 2)) for k in ('kick', 'snare', 'hats', 'bass', 'chords', 'lead', 'fx')}
    K, SN, HC, HO, CL, ST, SH = pb.kick(), snare(), pb.hat(), pb.hat(True), pb.clap(), stomp(), shaker()
    pump = np.ones(n)
    for sec, nb in FORM:
        k = kind(sec); chs = chords_of(sec); tr = TR.get(sec, 0)
        for b in range(nb):
            t0 = bt(sec, b); ch = CH[chs[b]]; root = ch[0] + tr; tri = [m + tr for m in ch[1]]
            stop = (k == 'pre' and b == 3)
            half = (sec == 'drop3' and b == nb - 1)           # the band starts to leave: a gap for the outro's first call
            if sec == 'outro' and b >= ALONE:
                continue
            if k == 'bridge':                                  # the room emptying: a pad and a soft piano, a build at the end
                add(S['chords'], pb.supersaw_chord(tri, int(BAR * SR), 900 + 120 * b), t0, 0.6)
                for q, m in enumerate(tri):
                    add(S['lead'], pb.piano(m, int(BAR * SR), 0.5), t0 + q * BEAT * 0.5, 0.35, (q - 1) * 0.3)
                if b >= 6:                                     # the roll stops for the pickup: "I ne-ver" in the silence
                    nr = 8 * (b - 5); last = nr if b == 6 else int(nr * 2.25 / 4)
                    for q in range(last):
                        add(S['snare'], SN, t0 + q * BAR / nr, 0.08 + 0.4 * q / nr)
                if b == 7:
                    for q in range(2):
                        add(S['kick'], K, t0 + q * BEAT, 0.8)
                continue
            four = k in ('chorus', 'drop', 'outro') or (k == 'pre' and not stop) or sec == 'verse2' or (k == 'intro' and b >= 2)
            hook_one = (k == 'chorus' and b in (0, 4)) or (k == 'drop' and b % 4 == 0) or (k == 'outro' and b in (0, 2, 4))
            if four and playing('kick', sec, b):
                for q in range(4):
                    if (q == 0 and hook_one) or (half and q >= 2):
                        continue                               # the kick skips the one where SLEEP lands
                    add(S['kick'], K, t0 + q * BEAT); duck(pump, t0 + q * BEAT)
            elif k == 'verse' and not (sec == 'verse1' and b < 2):
                for q in (0, 2.5):
                    add(S['kick'], K, t0 + q * BEAT, 0.9); duck(pump, t0 + q * BEAT)
            if (k in ('chorus', 'drop', 'pre', 'outro') and not stop and playing('snare', sec, b)):
                for q in ((1,) if half else (1, 3)):
                    add(S['snare'], SN, t0 + q * BEAT, 0.9); add(S['snare'], CL, t0 + q * BEAT, 0.6, 0.2)
                if k == 'drop' and b % 4 == 1:                 # a clap on the and of four: the swing in it, never on a pickup
                    add(S['snare'], CL, t0 + 3.5 * BEAT, 0.55, -0.2)
            if k == 'verse':
                for q in (1, 3):
                    add(S['snare'], CL, t0 + q * BEAT, 0.6, 0.15)
            if k == 'drop' and b % 4 == 0:
                add(S['snare'], ST, t0, 0.9)
            if (k in ('chorus', 'drop', 'outro') or (k == 'verse' and b >= 4) or sec == 'verse2' or (k == 'intro' and b >= 2)) \
                    and playing('hats', sec, b):
                for q in range(2 if half else 4):
                    add(S['hats'], HO if k in ('drop', 'chorus', 'outro') else HC, t0 + (q + .5) * BEAT, 0.8, 0.25)
                if k in ('drop', 'chorus', 'outro') or sec == 'verse2':
                    for q in range(4 if hook_one else 0, 8 if half else 16):     # the shaker rests under the S of SLEEP
                        add(S['hats'], SH, t0 + q * BEAT / 4, 0.3 + 0.25 * (q % 4 == 2) + 0.1 * (q % 2), -0.35)
            if k == 'pre' and b == 2:
                for q in range(8):
                    add(S['snare'], SN, t0 + q * BAR / 8, 0.12 + 0.4 * q / 8)
            # bass: a root on the one, then the octave bouncing on the off-beats; a held line in the verse
            if k in ('chorus', 'drop', 'outro') and playing('bass', sec, b):
                add(S['bass'], pb.bass_note(root, int(BEAT * 0.4 * SR), 600), t0, 1.0)
                for q in range(2 if half else 4):
                    add(S['bass'], pb.bass_note(root + 12 * (q % 2), int(BEAT * 0.4 * SR), 800), t0 + (q + .5) * BEAT, 0.95)
            elif k in ('verse', 'pre') and not stop and not (sec == 'verse1' and b < 2):
                for q, L in ((0, 1.4), (1.5, .4), (2, 1.9)):
                    add(S['bass'], pb.bass_note(root, int(L * BEAT * SR), 320), t0 + q * BEAT, 0.9)
            if k in ('chorus', 'drop', 'outro') and playing('chords', sec, b):
                add(S['chords'], pb.supersaw_chord([m + 12 for m in tri], int(BAR * SR * (0.5 if half else 1)), 3000 if k != 'chorus' else 2600), t0, 0.7)
            elif k == 'pre' and not stop:
                add(S['chords'], pb.supersaw_chord([m + 12 for m in tri], int(BAR * SR), 900 + 900 * b), t0, 0.8)
            elif k == 'intro':
                add(S['chords'], pb.supersaw_chord([m + 12 for m in tri], int(BAR * SR), 500 + 300 * b), t0, 0.4)
            elif k == 'verse':
                add(S['chords'], pb.supersaw_chord(tri, int(BAR * SR), 800), t0, 0.45)
        if k == 'pre':
            r = pb.noise_riser(int(3 * BAR * SR)); add(S['fx'], np.stack([r, r], -1), bt(sec), 0.45)
        if k in ('drop', 'chorus'):                           # only the impact's body: its top would sit on SLEEP
            imp = signal.lfilter(*signal.butter(2, 1200 / (SR / 2), 'low'), pb.impact(int(3 * SR)))
            add(S['fx'], imp, bt(sec), 1.1 if k == 'drop' else 0.8)
        if sec == 'bridge':
            r = pb.noise_riser(int(2 * BAR * SR)); add(S['fx'], np.stack([r, r], -1), bt(sec, 6), 0.5)
    for t, m, g, sec in riff_events():
        add(S['lead'], riff_note(m), t, g)
    for b, cut in enumerate((700, 1300, 2600, 6000)):        # the intro's riff swept open; the last night's riff dark
        i0, i1 = int(bt('intro', b) * SR), int(bt('intro', b + 1) * SR)
        S['lead'][i0:i1] = signal.lfilter(*signal.butter(2, cut / (SR / 2), 'low'), S['lead'][i0:i1], axis=0)
    i0 = int(bt('outro', AGAIN) * SR)
    S['lead'][i0:] = signal.lfilter(*signal.butter(2, 900 / (SR / 2), 'low'), S['lead'][i0:], axis=0)
    for k in ('chords', 'bass', 'lead'):
        S[k] *= pump[:, None] if k != 'lead' else (0.55 + 0.45 * pump)[:, None]
    d = int(0.75 * BEAT * SR); L = S['lead'].copy(); echo = np.zeros_like(L)     # the ping-pong echo
    for i, g in enumerate((0.42, 0.28, 0.18, 0.1)):
        s_ = d * (i + 1); echo[s_:, i % 2] += L[:-s_, (i + 1) % 2] * g
    S['lead'] += echo
    return S


def vocals():
    n = int(TOTAL * SR); V = {'vox': np.zeros((n, 2)), 'chop': np.zeros((n, 2))}; lines = []
    for sec, part, text, notes, voice, gain, pan, seed, speed in vocal_parts():
        y, t0 = sing.sing_line(text, notes, voice=voice, speed=speed, bpm=BPM, seed=seed + 31 * len(text),
                               vib=1.0 if part in ('lead', 'chop') else 0.6)
        y = signal.resample_poly(y, 2, 1)
        if part not in ('lead', 'chop'):
            t0 += np.random.default_rng(seed).uniform(-0.015, 0.015)
        trk = V['chop' if part in ('chop', 'crowd') else 'vox']
        add(trk, y * gain, bt(sec) + t0, 1.0, pan)
        if part in ('lead', 'chop'):
            lines.append({'sec': sec, 'text': text, 'part': part, 'notes': [[bt(sec) + s * BEAT, d * BEAT, m] for s, d, m in notes]})
    return V, lines


AUTO = {
    'intro': {'chords': (0.3, 0.8), 'lead': 0.85},
    'verse1': {'bass': 0.75, 'hats': 0.5, 'chords': 0.8, 'snare': 0.6, 'kick': 0.8},
    'pre1': {'bass': 0.75, 'chords': (0.35, 0.8), 'snare': (0.4, 0.9), 'kick': 0.75},
    'verse2': {'bass': 0.8, 'hats': 0.6, 'snare': 0.7, 'chords': 0.7, 'kick': 0.85},
    'pre2': {'bass': 0.75, 'chords': (0.35, 0.8), 'snare': (0.4, 0.9), 'kick': 0.75},
    'chorus1': {'lead': 0.8}, 'chorus2': {'lead': 0.8}, 'chorus3': {'lead': 0.8, 'vox': 1.08},
    'bridge': {'chords': 0.9, 'lead': 0.9, 'snare': 0.8},
}


def automation(n):
    g = {k: np.ones(n) for k in ('kick', 'snare', 'hats', 'bass', 'chords', 'lead', 'fx', 'vox', 'chop')}
    for sec, nb in FORM:
        i0, i1 = int(bt(sec) * SR), min(n, int(bt(sec, nb) * SR))
        for k, v in AUTO.get(sec, {}).items():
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


LEVEL = {'kick': -14.5, 'snare': -20.0, 'hats': -25.5, 'bass': -17.0, 'chords': -23.5, 'lead': -18.0, 'fx': -27.0,
         'vox': -11.5, 'chop': -12.0}


def main():
    os.makedirs(OUT, exist_ok=True)
    print('bars', NBARS, 'length', round(TOTAL, 1), 's', flush=True)
    V, lines = vocals(); print('sung', flush=True)
    S = arrange(); print('arranged', flush=True)
    n = int(TOTAL * SR)
    plate = pb.reverb_ir(2.4, 7000); dl = int(0.75 * BEAT * SR)
    def bus(x, wet_amt, ir, dly_amt):
        x = pb.vocal_chain(x)
        wet = np.stack([signal.fftconvolve(x[:, c], ir[:, c])[:len(x)] for c in range(2)], -1)
        d = np.zeros_like(x); d[dl:] = x[:-dl][:, ::-1] * 0.5; d[2 * dl:] += x[:-2 * dl] * 0.25
        return x + wet_amt * wet + dly_amt * d
    S['vox'] = bus(V['vox'], 0.15, plate, 0.05)
    S['chop'] = bus(V['chop'], 0.18, plate, 0.04)
    # alone at the end, the voice is in the empty room
    big = pb.reverb_ir(3.5, 4000, seed=9); a = int(bt('outro', ALONE - .25) * SR); b = int(bt('outro', AGAIN + 1) * SR)
    seg = pb.vocal_chain(V['vox'][a:b])
    S['vox'][a:b] += 0.4 * np.stack([signal.fftconvolve(seg[:, c], big[:, c])[:b - a] for c in range(2)], -1)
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
    cut = int(bt('outro', AGAIN + 1, 2.0) * SR); r = int(0.02 * SR)      # mid-riff: the next night has started
    mix[cut:cut + r] *= np.linspace(1, 0, r)[:, None]; mix[cut + r:] = 0
    json.dump({'bpm': BPM, 'form': FORM, 'start': START, 'lines': lines, 'holds': [], 'tr': TR, 'cut': (cut + r) / SR,
               'leave': {k: bt('outro', b) for k, b in LEAVE.items()}, 'alone': bt('outro', ALONE), 'again': bt('outro', AGAIN),
               'riff': [[round(t, 4), m] for t, m, g, s in sorted(riff_events())]},
              open(f'{OUT}/lyrics.json', 'w'), indent=1)
    np.save(f'{OUT}/mix.npy', mix.astype(np.float32))
    np.savez_compressed(f'{OUT}/stems.npz', **{k: v.astype(np.float16) for k, v in S.items()})
    import soundfile as sf
    sf.write(f'{OUT}/{NAME}.wav', mix, SR, subtype='PCM_24')
    print('gains dB', gains); print('LUFS', round(pb.lufs(mix), 2), 'peak', round(float(np.abs(mix).max()), 3))


if __name__ == '__main__':
    main()
