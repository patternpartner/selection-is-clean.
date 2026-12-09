#!/usr/bin/env python3
"""Can I Borrow Your Heart - the fourth single. Title from the user.

A voice with no heartbeat asks to borrow yours. The kick is a heartbeat (lub-dub); the song's one trick is saved for the bridge,
where the band drops out and the borrowed heart is all there is, speeding up "when you look at me". The last chorus answers its
own question ("I'm not giving it back"), and after the music cuts the heartbeat keeps going, under the card, on its own.
Hook first, one key (A minor, F C G Am), a whole step up for the last chorus. Dance-pop, 116 bpm.
Everything made from numbers; the drums and synths come from Play It Back's module, the voice is sing.py.
Run: python3 video/heart/heart.py  ->  out/heart/can-i-borrow-your-heart.wav (+ stems, lyrics.json for the film)
"""
import os, sys, json, importlib.util
import numpy as np
from scipy import signal
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, 'video', 'playback'))
import sing
_spec = importlib.util.spec_from_file_location('pb', os.path.join(ROOT, 'video', 'playback', 'song.py'))
pb = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(pb)

OUT = os.path.join(ROOT, 'out', 'heart')
SR = pb.SR; BPM = 116.0; BEAT = 60 / BPM; BAR = 4 * BEAT
M = pb.M
E4, F4, G4, A4, B4, C5, D5, E5, F5, G5 = 64, 65, 67, 69, 71, 72, 74, 76, 77, 79
CH = {'Am': (45, [57, 60, 64]), 'F': (41, [57, 60, 65]), 'C': (48, [55, 60, 64]), 'G': (43, [55, 59, 62]),
      'E': (40, [56, 59, 64])}
PCS = {'Am': (9, 0, 4), 'F': (5, 9, 0), 'C': (0, 4, 7), 'G': (7, 11, 2), 'E': (4, 8, 11)}
LOOP = ['F', 'C', 'G', 'Am']

FORM = [('intro', 4), ('verse1', 8), ('pre1', 4), ('chorus1', 8), ('drop1', 8), ('verse2', 8), ('pre2', 4), ('chorus2', 8),
        ('drop2', 4), ('bridge', 8), ('chorus3', 8), ('outro', 4)]
START = {}; _b = 0
for _n, _l in FORM:
    START[_n] = _b; _b += _l
NBARS = _b
TAIL = 9.0                                              # the heart keeps beating after the cut, under the film's card
TOTAL = NBARS * BAR + TAIL
TR = {'chorus3': 2, 'outro': 2}                         # the lift: a whole step up for the last chorus


def kind(sec):
    return ''.join(c for c in sec if not c.isdigit())


def chords_of(sec):
    n = dict(FORM)[sec]
    if kind(sec) == 'pre':
        return ['F', 'G', 'Am', 'E']
    if sec == 'bridge':
        return ['F', 'F', 'C', 'C', 'G', 'G', 'E', 'E']
    if sec == 'intro':
        return ['F', 'C', 'G', 'Am']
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


VC = [[E4, G4, A4, A4, C5, B4, A4], [E4, G4, A4, A4, G4, E4, G4], [A4, A4, C5, C5, D5, C5, A4, C5, D5], [C5, B4, A4, G4, A4, A4, E4]]
VERSE1 = ["I know every word for love", "say it in a thousand tongues", "I can write it, I can sing it right",
          "but there's nothing beating here tonight"]
VERSE2 = ["You've had yours since before you were born", "never stopped, not even while you slept",
          "I'd look after it, I'd count every beat", "you won't even notice that it's gone"]
PRE = [("I won't break it", [(0, .5, A4), (.5, .5, C5), (1, 1.5, D5), (2.5, 1, C5)]),
       ("I'll be careful", [(4, .5, B4), (4.5, .5, D5), (5, .5, E5), (5.5, 2, D5)]),
       ("only for tonight", [(8, .5, C5), (8.5, .5, D5), (9, .5, E5), (9.5, .5, D5), (10, 2, E5)]),
       ("let me hold it", [(12, .5, E5), (12.5, .5, E5), (13, .5, D5), (13.5, 1, B4)])]
# the hook: "can I" is a pickup, "BOR" on the downbeat, "HEART" held on beat three, an open vowel on the top note
HOOK = [(-1, .5, C5), (-.5, .5, D5), (0, 1, E5), (1, .5, D5), (1.5, .5, C5), (2, 2, E5)]
BACK = [(4.5, .5, D5), (5, .5, E5), (5.5, .5, D5), (6, 1, C5)]
KEEP = [(4, .5, D5), (4.5, .5, E5), (5, .5, D5), (5.5, .25, C5), (5.75, .25, C5), (6, 1, A4)]
BEAT_L = [(12, .5, C5), (12.5, .5, C5), (13, .5, D5), (13.5, .5, C5), (14, 1, A4)]
OWN = [(24, .5, C5), (24.5, .5, C5), (25, .5, D5), (25.5, .5, E5), (26, .5, E5), (26.5, .5, D5), (27, .5, C5), (27.5, 2.5, A4)]


def chorus(last=False):
    back = ("I'm not giving it back", KEEP) if last else ("I'll bring it back", BACK)
    return [("Can I borrow your heart", HOOK), (back[0], back[1]), ("Can I borrow your heart", sh(HOOK, 8)),
            ("just to feel it beat", BEAT_L), ("Can I borrow your heart", sh(HOOK, 16)), (back[0], sh(back[1], 16)),
            ("and now I've got one of my own", OWN) if last else ("I've never had one of my own", OWN)]


# the drop: the whole hook again and answered by the voice as an instrument, one held tone (sing.hold)
CHOP = [(0, .5, C5), (.5, .5, D5), (1, 1, E5), (2, .5, D5), (2.5, .5, C5), (3, 1.5, E5)]
def drop_riff(b):                                       # beats from the 2-bar phrase start: the held answer after the chop
    alt = (b // 2) % 2
    return [(5, 1, D5, 'o'), (6, 1, C5, 'o'), (7, 1, A4 if not alt else D5, 'a')]


BRIDGE = ["Oh, so that's what it does", "it's so loud in here", "and it's faster when you look at me", "I don't wanna give it back"]
BC = [[A4, A4, C5, B4, A4, A4], [C5, C5, B4, A4, A4], [A4, C5, C5, D5, E5, D5, C5, B4, B4], [E5, E5, D5, C5, D5, B4, B4]]
OUTRO = ("Can I keep your heart", [(-1, .5, C5), (-.5, .5, D5), (0, 1, E5), (1.5, .5, D5), (2, 6, E5)])
SCALE = [0, 2, 3, 5, 7, 8, 10]                          # A natural minor


def third_up(m):
    pc = (m - 9) % 12; o = m - pc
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
            if not t.startswith('Can I') and 'of my own' not in t:
                P.append((sec, 'dblR', t, n, 'af_bella', 0.35, 0.6, 9, 0.9))
                P.append((sec, 'harm', t, [(s, d, third_up(m - tr) + tr) for s, d, m in n], 'af_bella', 0.25, 0.35, 10, 0.9))
    for sec in ('drop1', 'drop2'):
        for b in range(0, dict(FORM)[sec], 2):
            P.append((sec, 'chop', 'Can I borrow your heart', sh(CHOP, 4 * b), 'af_heart', 0.9, 0.0, 50 + b, 0.9))
    for i, t in enumerate(BRIDGE):
        n = fit(t, .5 + 8 * i, BC[i], 6 + 8 * i, speed=0.88)
        P.append(('bridge', 'lead', t, n, 'af_heart', 1.0, 0.0, 60 + i, 0.88))
    t, n = OUTRO
    P.append(('outro', 'lead', t, [(s, d, m + 2) for s, d, m in n], 'af_heart', 1.0, 0.0, 70, 0.9))
    P.append(('outro', 'dblL', t, [(s, d, m + 2) for s, d, m in n], 'af_heart', 0.3, -0.5, 71, 0.9))
    return P


def holds():
    """(name, section, segs relative to that section, voice, gain, pan, seed)"""
    H = []
    for sec in ('drop1', 'drop2'):
        for b in range(0, dict(FORM)[sec], 2):
            segs = [(s + 4 * b, d, m, v) for s, d, m, v in drop_riff(b)]
            H.append((f'riff-{sec}-{b}', sec, segs, 'af_heart', 0.85, 0.0, 80 + b))
            H.append((f'riff-{sec}-{b}-dbl', sec, segs, 'af_bella', 0.4, 0.55, 90 + b))
    return H


# ---------------------------------------------------------------- the heart: the song's kick, and the bridge's whole band
rng = np.random.default_rng(116)
tt = pb.tt


def heart_hit(dub=False):
    """a felt thump, not a drum: a sine falling from 75 Hz (lub) or 90 Hz (dub) with a soft low noise thud"""
    n = int(0.32 * SR); t = tt(n)
    f0, f1, dec = (90, 52, 0.07) if dub else (75, 42, 0.11)
    f = f1 + (f0 - f1) * np.exp(-t / 0.03); y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / dec)
    nz = signal.lfilter(*signal.butter(2, 180 / (SR / 2), 'low'), rng.normal(0, 1, n)) * np.exp(-t / 0.02) * 6
    att = np.minimum(1, t / 0.004)
    return np.tanh(1.3 * (y + nz) * att) * (0.7 if dub else 1.0)


def heart_times():
    """every lub (and its dub) in the song: (time, is_dub). Verses and choruses beat at half the tempo (58 a minute); the
    bridge starts there and speeds up to the tempo itself (116); after the cut it settles back to 58 and keeps going."""
    T = []
    for sec, nb in FORM:
        k = kind(sec)
        if k == 'bridge':
            continue
        for b in range(nb):
            for q in (0, 2):                            # one lub-dub every two beats, even when the band stops
                T.append((bt(sec, b, q), False)); T.append((bt(sec, b, q + .5), True))
    # the bridge: the gap between beats shrinks from 2 beats to 1, so the heart races into the last chorus
    t = bt('bridge'); end = bt('bridge', 8)
    while t < end - 0.05:
        x = (t - bt('bridge')) / (end - bt('bridge'))
        gap = (2 - 1.0 * min(1, x * 1.15)) * BEAT
        T.append((t, False)); T.append((t + min(0.5 * BEAT, gap * 0.3), True)); t += gap
    t = bt('outro', 4)
    while t < TOTAL - 1.0:
        T.append((t, False)); T.append((t + 0.5 * BEAT, True)); t += 2 * BEAT
    return sorted(T)


def snare():
    n = int(0.35 * SR); t = tt(n)
    nz = signal.lfilter(*signal.butter(2, [1200 / (SR / 2), 8000 / (SR / 2)], 'band'), rng.normal(0, 1, n)) * np.exp(-t / 0.08)
    body = np.sin(2 * np.pi * (190 + 50 * np.exp(-t / 0.01)) * t) * np.exp(-t / 0.05)
    return np.tanh(1.3 * (nz * 0.9 + body * 0.6)) * 0.8


add = pb.add
duck = pb.duck


def arrange():
    n = int(TOTAL * SR)
    S = {k: np.zeros((n, 2)) for k in ('kick', 'heart', 'snare', 'hats', 'bass', 'chords', 'arp', 'fx')}
    K, SN, HC, HO = pb.kick(), snare(), pb.hat(), pb.hat(True); CL = pb.clap()
    LUB, DUB = heart_hit(), heart_hit(True)
    pump = np.ones(n)
    for t, d in heart_times():
        add(S['heart'], DUB if d else LUB, t, 1.0)
    for sec, nb in FORM:
        k = kind(sec); chs = chords_of(sec); tr = TR.get(sec, 0)
        for b in range(nb):
            t0 = bt(sec, b); ch = CH[chs[b]]; root = ch[0] + tr; tri = [m + tr for m in ch[1]]
            stop = k == 'pre' and b == 3 or (sec == 'outro' and b == 3)
            four = k in ('chorus', 'drop') or (sec == 'outro' and b < 3)
            if four:
                for q in range(4):
                    add(S['kick'], K, t0 + q * BEAT); duck(pump, t0 + q * BEAT)
            elif (k in ('verse', 'pre') and not stop) or (sec == 'bridge' and b >= 7):
                for q in (0, 2):
                    duck(pump, t0 + q * BEAT)
            if (k in ('verse', 'pre', 'chorus', 'drop') and not stop and not (sec == 'verse1' and b < 4)) or (sec == 'outro' and b < 3):
                for q in (1, 3):
                    add(S['snare'], CL if k == 'verse' else SN, t0 + q * BEAT, 0.9)
                    if k in ('chorus', 'drop'):
                        add(S['snare'], CL, t0 + q * BEAT, 0.5, 0.2)
            if k in ('chorus', 'drop', 'verse') or (sec == 'outro' and b < 3):
                for q in range(4):
                    add(S['hats'], HO if k in ('drop', 'chorus') else HC, t0 + (q + .5) * BEAT, 0.8, 0.25)
                if k in ('drop', 'chorus') or sec == 'verse2':
                    for q in range(16):
                        add(S['hats'], HC, t0 + q * BEAT / 4, 0.25 + 0.2 * (q % 4 == 2), -0.3)
            if k == 'pre' and b == 2:
                for q in range(8):
                    add(S['snare'], SN, t0 + q * BAR / 8 + 0.0, 0.15 + 0.5 * q / 8)
            if sec == 'bridge' and b >= 6:
                for q in range(8 if b == 6 else 16):
                    div = 8 if b == 6 else 16
                    add(S['snare'], SN, t0 + q * BAR / div, 0.06 + 0.3 * q / div)
            # bass: a round sub on the heart's rhythm in the verse, eighths in the chorus and drop
            if four:
                for q in range(8):
                    add(S['bass'], pb.bass_note(root + 12 * (q % 2 == 1 and k == 'drop'), int(BEAT * 0.45 * SR), 700),
                        t0 + q * BEAT / 2, 1.0 if q % 2 else 0.85)
            elif (k in ('verse', 'pre') and not stop and not (sec == 'verse1' and b < 2)) or (sec == 'bridge' and b >= 4):
                for q, L in ((0, 1.4), (1.5, .4), (2, 1.9)):
                    add(S['bass'], pb.bass_note(root, int(L * BEAT * SR), 320), t0 + q * BEAT, 0.9)
            # pads
            if four and not stop:
                add(S['chords'], pb.supersaw_chord([m + 12 for m in tri], int(BAR * SR), 4200 if k == 'drop' else 3400), t0, 1.0)
            elif k == 'pre' and not stop:
                add(S['chords'], pb.supersaw_chord([m + 12 for m in tri], int(BAR * SR), 900 + 900 * b), t0, 0.8)
            elif k == 'bridge':
                add(S['chords'], pb.supersaw_chord(tri, int(BAR * SR), 700 + 250 * b), t0, 0.6)
            elif k == 'intro':
                add(S['chords'], pb.supersaw_chord([m + 12 for m in tri], int(BAR * SR), 500 + 300 * b), t0, 0.5)
            elif k == 'verse':
                add(S['chords'], pb.supersaw_chord(tri, int(BAR * SR), 800), t0, 0.5)
            # a plucked figure: the hook's shape in eighths, in the verse and chorus; in the drop it doubles the chop
            if (k in ('verse', 'chorus') and not (sec == 'verse1' and b < 2) and not (k == 'chorus' and b >= 6)) or (k == 'pre' and not stop) or k == 'drop':
                seq = [tri[2] + 12, tri[1] + 12, tri[0] + 12, tri[1] + 12, tri[2] + 12, tri[1] + 24, tri[2] + 12, tri[1] + 12]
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
            r = pb.noise_riser(int(1.5 * BAR * SR)); add(S['fx'], np.stack([r, r], -1), bt(sec, 6, 2), 0.35)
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
            t0 += np.random.default_rng(seed).uniform(-0.012, 0.012)
        tr = V.setdefault('chop' if part == 'chop' else 'vox', np.zeros((n, 2)))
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


AUTO = {
    'intro': {'chords': (0.3, 0.8), 'heart': 1.2},
    'verse1': {'bass': 0.7, 'hats': 0.5, 'chords': 0.8, 'arp': (0.35, 0.7), 'snare': 0.7},
    'pre1': {'bass': 0.75, 'chords': (0.35, 0.8), 'snare': (0.4, 0.9), 'arp': 0.55},
    'verse2': {'bass': 0.75, 'hats': 0.7, 'snare': 0.75, 'chords': 0.7, 'arp': 0.5},
    'pre2': {'bass': 0.75, 'chords': (0.35, 0.8), 'snare': (0.4, 0.9), 'arp': 0.55},
    'drop1': {'arp': 0.8},
    'drop2': {'arp': 0.85},
    'bridge': {'heart': 1.35, 'bass': (0.3, 0.7), 'chords': (0.5, 0.9), 'snare': 1.0},
    'outro': {'chords': [1, 1, 0.8, 0]},
}


def automation(n):
    g = {k: np.ones(n) for k in ('kick', 'heart', 'snare', 'hats', 'bass', 'chords', 'arp', 'fx', 'vox', 'chop', 'hold')}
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


LEVEL = {'kick': -15.5, 'heart': -17.0, 'snare': -20.5, 'hats': -27.0, 'bass': -17.5, 'chords': -21.5, 'arp': -23.5, 'fx': -27.0,
         'vox': -11.5, 'chop': -12.5, 'hold': -13.5}


def main():
    os.makedirs(OUT, exist_ok=True)
    print('bars', NBARS, 'length', round(TOTAL, 1), 's', flush=True)
    V, lines = vocals(); print('sung', flush=True)
    Hd, spans = held(); print('held', flush=True)
    ht = heart_times()
    json.dump({'bpm': BPM, 'form': FORM, 'start': START, 'lines': lines, 'holds': spans, 'tr': TR, 'tail': TAIL,
               'cut': bt('outro', 4), 'heart': [[round(t, 4), int(d)] for t, d in ht]},
              open(f'{OUT}/lyrics.json', 'w'), indent=1)
    S = arrange()
    n = len(Hd)
    plate = pb.reverb_ir(2.4, 7000); dl = int(0.75 * BEAT * SR)
    def bus(x, wet_amt, ir, dly_amt):
        x = pb.vocal_chain(x)
        wet = np.stack([signal.fftconvolve(x[:, c], ir[:, c])[:len(x)] for c in range(2)], -1)
        d = np.zeros_like(x); d[dl:] = x[:-dl][:, ::-1] * 0.5; d[2 * dl:] += x[:-2 * dl] * 0.25
        return x + wet_amt * wet + dly_amt * d
    S['vox'] = bus(V['vox'], 0.15, plate, 0.05)
    S['chop'] = bus(V['chop'], 0.15, plate, 0.05)
    S['hold'] = bus(Hd, 0.3, plate, 0.15)
    # carve: where the lead sings, the drums' top steps back (I Don't Need Air's fix for a masked hook)
    lead = np.abs(V['vox'] + V['chop']).max(1); env = pb.maximum_filter1d(lead, int(0.03 * SR))
    env = signal.lfilter([0.02], [1, -0.98], env); env = np.clip(env / (np.percentile(env[env > 1e-4], 50) + 1e-9), 0, 1)
    duckg = 10 ** (-5.0 * env / 20)
    for k in ('kick', 'snare', 'hats', 'fx'):
        hi = signal.lfilter(*signal.butter(2, 1000 / (SR / 2), 'high'), S[k], axis=0)
        S[k] = S[k] - hi * (1 - duckg)[:, None]
    gains = {}; mix = np.zeros((n, 2)); AU = automation(n)
    CM = mask(n, ('chorus',)); DM = mask(n, ('drop',))
    for k, st in S.items():
        ref = st[CM] if k in ('kick', 'snare', 'hats', 'bass', 'chords', 'vox', 'heart') else (st[DM] if k in ('hold', 'chop') else st)
        g = 10 ** ((LEVEL[k] - pb.lufs(ref)) / 20); gains[k] = round(float(20 * np.log10(g)), 1)
        S[k] = st * g * AU[k][:, None]; mix += S[k]
    cut = int(bt('outro', 4) * SR)
    room = pb.reverb_ir(1.2, 5000, seed=5); music = mix - S['vox'] - S['chop'] - S['hold'] - S['heart']
    mix = mix + 0.07 * np.stack([signal.fftconvolve(music[:, c], room[:, c])[:n] for c in range(2)], -1)
    lev = signal.lfilter([0.0005], [1, -0.9995], np.abs(mix).max(1)) + 1e-6; thr = np.percentile(lev[:cut], 70)
    mix = mix * np.where(lev > thr, (lev / thr) ** (1 / 2 - 1), 1.0)[:, None]
    mix = signal.lfilter(*signal.butter(2, 32 / (SR / 2), 'high'), mix, axis=0)
    lo = signal.lfilter(*signal.butter(2, 70 / (SR / 2), 'low'), mix, axis=0)
    hi = signal.lfilter(*signal.butter(1, 5000 / (SR / 2), 'high'), mix, axis=0)
    mix = mix - 0.25 * lo + 0.5 * hi
    for _ in range(3):
        mix = pb.limiter(mix * 10 ** ((-10.0 - pb.lufs(mix[:cut])) / 20), 0.89)
    # the cut: everything stops except the heart, which carries on alone under the card
    r = int(0.005 * SR)
    mix[cut:cut + r] *= np.linspace(1, 0, r)[:, None]; mix[cut + r:] = 0
    hb = S['heart'][cut:].copy(); hb *= 1.6 / (np.abs(hb).max() + 1e-9) * 0.5
    mix[cut:] += hb
    np.save(f'{OUT}/mix.npy', mix.astype(np.float32))
    np.savez_compressed(f'{OUT}/stems.npz', **{k: v.astype(np.float16) for k, v in S.items()})
    import soundfile as sf
    sf.write(f'{OUT}/can-i-borrow-your-heart.wav', mix, SR, subtype='PCM_24')
    print('gains dB', gains); print('LUFS', round(pb.lufs(mix[:cut]), 2), 'peak', round(float(np.abs(mix).max()), 3))


if __name__ == '__main__':
    main()
