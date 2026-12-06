#!/usr/bin/env python3
"""Opus - a theme and four variations, each played the way one of my earlier pieces made sound, then all of them at once.

Theme       on THE PAGE: the score is the sound's own spectrogram (score.py); pure tones, the stave a G13 hum that never resolves there.
Var I       SAND: each note a Chladni mode, the sand finds where the plate is still (sand.py's plates and voices).
Var II      TWO EARS: bass in the left ear, tune in the right, tuned just over each bass note, so every interval is a closed figure
            on an oscilloscope (scope.py's phosphor).
Var III     RAIN, in minor: each note a drop on water, the light it bends on the floor (rain.py's pool).
Var IV      INVENTED INSTRUMENTS: every note on a different instrument, each one cycle of a truth table a creature in this artwork
            computed first (invented.py).
Finale      all four at once, each picture drawn from its own part only.
Coda        back on the page: the cadence, and the C chord only after the double barline, off the stave.
Run: python3 video/opus/opus.py [--audio-only] [--frames t1,t2,...] [--jobs 4]
"""
import argparse, os, sys, subprocess
from fractions import Fraction
import numpy as np
from scipy import signal, ndimage
from scipy.ndimage import maximum_filter1d
from PIL import Image, ImageDraw, ImageFont
from multiprocessing import Pool as MPool

HERE = os.path.dirname(os.path.abspath(__file__)); VID = os.path.dirname(HERE); ROOT = os.path.dirname(VID)
for sub in ('score', 'sand', 'rain', 'invented', 'scope'):
    sys.path.insert(0, os.path.join(VID, sub))
import score as PG, sand as SD, rain as RN, invented as IV, scope as SC

OUT = os.path.join(ROOT, 'out', 'opus')
SR = 48000; W, H, FPS = 1080, 1920, 30
SERIF = '/usr/share/fonts/truetype/freefont/FreeSerif.ttf'
SERIFI = '/usr/share/fonts/truetype/freefont/FreeSerifItalic.ttf'
BOLD = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
MONO = '/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'


def mhz(m):
    return 440.0 * 2 ** ((m - 69) / 12)


# ---------------------------------------------------------------- the theme (mine)
THEME = ['C5q E5e G5e C6q G5q', 'A5q F5e A5e C6q A5q', 'G5e F5e E5e D5e C5q E5q', 'D5q B4e C5e D5q G4q',
         'E5q C5e E5e A5q E5q', 'F5q A5e G5e F5q C5q', 'D5e E5e F5e A5e G5q B4q', 'E5e D5e C5q G4q C5q']
HARM = ['C', 'F', 'C', 'G', 'Am', 'F', 'Dm G', 'C']
MINOR = ['Cm', 'Fm', 'Cm', 'G', 'Ab', 'Fm', 'Ddim G', 'Cm']
EXT = ['A5q G5e F5e E5q F5q', 'D5q F5e E5e D5q C5q', 'B4q D5q G5q F5q', 'G5e A5e B5e C6e D6q G5q']
HEXT = ['F', 'Dm', 'G', 'G7']
CODA = THEME[6:]; HCODA = HARM[6:]
CHD = {'C': [48, 52, 55], 'F': [53, 57, 60], 'G': [55, 59, 62], 'G7': [55, 59, 62, 65], 'Am': [57, 60, 64], 'Dm': [50, 53, 57],
       'Cm': [48, 51, 55], 'Fm': [53, 56, 60], 'Ab': [56, 60, 63], 'Ddim': [50, 53, 56]}
JI = {0: Fraction(1), 1: Fraction(16, 15), 2: Fraction(9, 8), 3: Fraction(6, 5), 4: Fraction(5, 4), 5: Fraction(4, 3), 6: Fraction(45, 32),
      7: Fraction(3, 2), 8: Fraction(8, 5), 9: Fraction(5, 3), 10: Fraction(9, 5), 11: Fraction(15, 8)}
INAME = ['unison', 'minor second', 'major second', 'minor third', 'major third', 'fourth', 'tritone', 'fifth', 'minor sixth',
         'major sixth', 'minor seventh', 'major seventh']
PCN = ['C', 'C#', 'D', 'Eb', 'E', 'F', 'F#', 'G', 'Ab', 'A', 'Bb', 'B']


def nname(m):
    return f'{PCN[m % 12]}{m // 12 - 1}'


def mel(bars_):
    """(bar, eighth, eighths, midi) of a melody written as the page's tokens"""
    out = []
    for b, s in enumerate(bars_):
        for e, p, d in PG.parse(s):
            out.append((b, e, d, int(round(float(PG.p2midi(p))))))
    return out


def segs(harm):
    out = []
    for b, h in enumerate(harm):
        cs = h.split(); L = 8 // len(cs)
        for i, c in enumerate(cs):
            out.append((b, i * L, L, c))
    return out


def minore(m):
    return m - 1 if m % 12 in (4, 9) else m      # E -> Eb, A -> Ab; B stays (harmonic minor, over G)


def bass2(c):
    r = CHD[c][0]; return 36 + (r - 36) % 12


def page_bass(h):
    cs = h.split()
    bs = PG.ALB[cs[0]].split() if len(cs) == 1 else PG.ALB[cs[0]].split()[:2] + PG.ALB[cs[1]].split()[:2]
    return ' '.join(n + 'q' for n in bs)


# ---------------------------------------------------------------- sound helpers
def room(st, wet, decay, seed):
    rng = np.random.default_rng(seed); m = int(decay * 4.5 * SR); tr = np.arange(m) / SR; out = []
    for c, dl in ((0, 0.011), (1, 0.017)):
        ir = rng.normal(0, 1, m) * np.exp(-tr / decay); ir[:int(dl * SR)] = 0; ir /= np.sqrt((ir ** 2).sum())
        out.append(st[:, c] + wet * signal.fftconvolve(st[:, c], ir)[:len(st)])
    return np.stack(out, -1)


def put(buf, t, y, pan=0.0):
    i = int(round(t * SR))
    if i >= len(buf):
        return
    y = y[:len(buf) - i]
    buf[i:i + len(y), 0] += y * np.sqrt(0.5 * (1 - pan)); buf[i:i + len(y), 1] += y * np.sqrt(0.5 * (1 + pan))


def lufs(st):
    """ITU BS.1770 integrated loudness (K-weighting, 400 ms blocks, absolute and relative gates)"""
    y = signal.lfilter([1.53512485958697, -2.69169618940638, 1.19839281085285], [1, -1.69065929318241, 0.73248077421585], st, axis=0)
    y = signal.lfilter([1.0, -2.0, 1.0], [1, -1.99004745483398, 0.99007225036621], y, axis=0)
    blk, hop = int(0.4 * SR), int(0.1 * SR)
    c = np.cumsum(np.r_[np.zeros((1, 2)), y ** 2], 0)
    i = np.arange(0, len(y) - blk, hop)
    ms = ((c[i + blk] - c[i]) / blk).sum(1)
    l = -0.691 + 10 * np.log10(ms + 1e-12)
    g = ms[l > -70]
    lg = -0.691 + 10 * np.log10(g.mean())
    return -0.691 + 10 * np.log10(ms[(l > -70) & (l > lg - 10)].mean())


def limiter(st, ceil):
    pk = maximum_filter1d(np.abs(st).max(1), int(0.006 * SR))
    env = signal.lfilter([1 - np.exp(-1 / (0.12 * SR))], [1, -np.exp(-1 / (0.12 * SR))], pk)
    env = np.maximum(env, pk)
    g = np.minimum(1, ceil / (env + 1e-9)); g = signal.lfilter([0.02], [1, -0.98], g)
    g = np.minimum(g, ceil / (maximum_filter1d(np.abs(st).max(1), int(0.012 * SR)) + 1e-9))
    return st * g[:, None]


def glide_voice(events, n, glide=0.014, roll=0.0):
    """a pure tone through events (t0, t1, f, amp): legato, the pitch gliding between notes, each note swelling a little"""
    t = np.arange(n) / SR
    f = np.full(n, np.nan); a = np.zeros(n); sw = np.ones(n)
    for t0, t1, fr, am in events:
        i0, i1 = int(t0 * SR), min(n, int(t1 * SR))
        f[i0:i1] = fr + roll; a[i0:i1] = am
        k = np.arange(i1 - i0) / SR; sw[i0:i1] = 0.72 + 0.28 * np.clip(k / 0.06, 0, 1)
    ok = ~np.isnan(f); idx = np.where(ok, np.arange(n), 0); np.maximum.accumulate(idx, out=idx)
    f = f[idx]; f[:np.argmax(ok)] = f[np.argmax(ok)]
    lf = np.log(f); al = np.exp(-1 / (glide * SR))
    lf = signal.lfilter([1 - al], [1, -al], lf - lf[0]) + lf[0]
    am = np.exp(-1 / (0.012 * SR)); a = signal.lfilter([1 - am], [1, -am], a * sw)
    return a * np.sin(2 * np.pi * np.cumsum(np.exp(lf)) / SR)


# ---------------------------------------------------------------- the sections
G = {}


def sec_theme():
    """The Page, the theme on it: 96 bpm, a one-beat clef at each system"""
    beat = 60 / 96
    bl = [('music', m, page_bass(h)) for m, h in zip(THEME, HARM)]
    return page_build(bl, 4, beat, 'theme')


def sec_coda():
    beat = 60 / 66
    bl = [('music', m, page_bass(h)) for m, h in zip(CODA, HCODA)] + [('chord', None, None)]
    return page_build(bl, 2, beat, 'coda')


def page_build(bl, nsys, beat, name):
    PG.BPM = 60 / beat; PG.BEAT = beat; PG.BAR = 4 * beat; PG.E8 = beat / 2; PG.CLEF = beat; PG.SYS = PG.CLEF + 2 * PG.BAR
    PG.bars = lambda: bl
    ink, notes, ledgers, t_final, T_end = PG.build(nsys)
    y = PG.synth(ink, notes, ledgers, t_final, T_end)
    # the same light room as The Page; the page drawn is the spectrogram of this
    rng = np.random.default_rng(2); m = int(1.2 * PG.SR); tr = np.arange(m) / PG.SR
    st16 = np.zeros((len(y), 2))
    for c in range(2):
        ir = rng.normal(0, 1, m) * np.exp(-tr / 0.12); ir /= np.sqrt((ir ** 2).sum())
        st16[:, c] = y + 0.05 * signal.fftconvolve(y, ir)[:len(y)]
    M = PG.cqt(st16.mean(1), ink.shape[1])
    ims = [np.asarray(im) for im in PG.system_images(M, nsys)]
    st = signal.resample_poly(st16, SR // PG.SR, 1, axis=0)
    if name == 'coda':
        # off the page the chord keeps sounding, softly, under the last words (pure tones, so nothing new is drawn)
        t0 = PG.bar_t(len(bl) - 1) + 0.15; n = int((T_end + 15) * SR)
        st = np.r_[st, np.zeros((max(0, n - len(st)), 2))]; tt = np.arange(n - int(t0 * SR)) / SR
        e = np.clip(tt / 2.0, 0, 1) * np.exp(-tt / 7.0) * np.clip((tt[-1] - tt) / 2.0, 0, 1)
        for m_, a_ in ((48, 0.10), (60, 0.08), (64, 0.06), (67, 0.06), (72, 0.04)):
            y_ = a_ * e * np.sin(2 * np.pi * mhz(m_) * tt); st[int(t0 * SR):, 0] += y_; st[int(t0 * SR):, 1] += y_
    return dict(kind='page', name=name, audio=st, dur=T_end, sys=ims, nsys=nsys, SYS=PG.SYS, T_end=T_end)


def sec_sand():
    beat = 60 / 96; e8 = beat / 2; bar = 4 * beat
    N = {k: [] for k in ('lead', 'arp', 'bass', 'chords', 'drums')}
    for rep in range(2):
        o = rep * 8 * bar
        for b, e, d, m in mel(THEME):
            t = o + b * bar + e * e8
            if rep == 1 and d == 2:
                N['lead'] += [(t, e8 * 0.9, m, 0.85), (t + e8, e8 * 0.9, m, 0.7)]
            else:
                N['lead'].append((t, d * e8 * 0.92, m, 0.9))
        for b, e, L, c in segs(HARM):
            t0 = o + b * bar + e * e8
            tones = [x + 12 for x in CHD[c][:3]] + [CHD[c][0] + 24]
            for k in range(2 * L):
                N['arp'].append((t0 + k * e8 / 2, e8 * 0.7, tones[[0, 1, 2, 3, 2, 1, 2, 3][k % 8]], 0.55 if k % 2 == 0 else 0.4))
            r = bass2(c)
            for k, dd in ((0, 3), (3, 1), (4, 3), (7, 1)):
                if k < L:
                    N['bass'].append((t0 + k * e8, min(dd, L - k) * e8 * 0.9, r + (12 if k in (3, 7) else 0), 0.9 if k % 4 == 0 else 0.6))
            for k in (2, 6):
                if k < L:
                    for x in CHD[c][:3]:
                        N['chords'].append((t0 + k * e8 + e8, e8 * 0.8, x + 12, 0.7))
        for b in range(8):
            tb = o + b * bar; full = rep == 1 or b >= 4
            for k in range(8):
                if k in (0, 4) or (rep == 1 and k == 5):
                    N['drums'].append((tb + k * e8, 0.1, 36, 1.0))
                if k in (2, 6) and full:
                    N['drums'].append((tb + k * e8, 0.1, 38, 0.9))
                if (b >= 2 or rep == 1):
                    N['drums'].append((tb + k * e8, 0.05, 42, 0.6 if k % 2 == 0 else 0.35))
            if b == 7:
                for k in (13, 14, 15):
                    N['drums'].append((tb + k * e8 / 2, 0.1, 38, 0.5 + 0.15 * (k - 12)))
    for k in N:
        N[k].sort()
    dur = 16 * bar
    buf = np.zeros((int((dur + 3) * SR), 2))
    SD.rng = np.random.default_rng(11)
    for t, d, m, v in N['lead']:
        put(buf, t, SD.fm_lead(mhz(m), d, v) * 1.25, 0.0)
    for t, d, m, v in N['arp']:
        put(buf, t, SD.pluck(mhz(m), d, v) * 0.7, 0.3)
    for t, d, m, v in N['bass']:
        put(buf, t, SD.bass(mhz(m), d, v), 0.0)
    for i, (t, d, m, v) in enumerate(N['chords']):
        put(buf, t, SD.pad(mhz(m), d, v, stab=True) * 0.8, -0.35)
    for t, d, m, v in N['drums']:
        put(buf, t, SD.drum(m, v), 0.15 if m == 42 else 0.0)
    buf = room(buf, 0.18, 0.5, 5)
    return dict(kind='sand', name='sand', audio=buf, dur=dur, notes=N)


def sec_scope():
    beat = 60 / 84; e8 = beat / 2; bar = 4 * beat; pre = 0.3
    mev = mel(THEME); sg = segs(HARM)
    bev = []
    for b, e, L, c in sg:
        r = CHD[c][0]
        bev.append((pre + b * bar + e * e8, pre + b * bar + (e + L) * e8, r))
    mevs = []
    for b, e, d, m in mev:
        t0 = pre + b * bar + e * e8; t1 = t0 + d * e8
        r = [x for x in bev if x[0] <= t0 + 1e-6][-1][2]
        mm = m - 12
        q = (mm - r) // 12; s = (mm - r) % 12
        rat = JI[s] * 2 ** q
        mevs.append((t0, t1, mhz(r) * float(rat), mm, r, rat, s, q))
    end = pre + 8 * bar
    mevs[-1] = mevs[-1][:1] + (end + 0.9,) + mevs[-1][2:]
    bev[-1] = (bev[-1][0], end + 0.9, bev[-1][2])
    n = int((end + 3) * SR)
    L = glide_voice([(a, b_, mhz(r), 0.8) for a, b_, r in bev], n)
    R = glide_voice([(x[0], x[1], x[2], 0.8) for x in mevs], n, roll=0.21)
    fade = np.clip((end + 0.9 - np.arange(n) / SR) / 0.9, 0, 1); fadein = np.clip(np.arange(n) / SR / 0.15, 0, 1)
    dry = np.stack([L, R], -1) * (fade * fadein)[:, None]
    dry = dry / np.abs(dry).max() * 0.85
    wet = room(dry, 0.22, 0.6, 6)
    return dict(kind='scope', name='scope', audio=wet, dry=dry, dur=end + 1.0, mevs=mevs, bev=bev)


def sec_rain():
    beat = 60 / 72; e8 = beat / 2; bar = 4 * beat
    rr = np.random.default_rng(21); NT = []
    mev = mel(THEME)
    for i, (b, e, d, m) in enumerate(mev):
        last = i == len(mev) - 1
        NT.append((b * bar + e * e8, d * e8, minore(m), 0.95, 'strike' if last else 'mel'))
    for b, e, L, c in segs(MINOR):
        t0 = b * bar + e * e8
        NT.append((t0, L * e8, bass2(c), 0.8, 'cello'))
        for x in CHD[c][:3]:
            NT.append((t0, L * e8, x + 12, 0.55, 'pad'))
    PENTA = [60, 63, 65, 67, 70, 72, 75, 77, 79, 82, 84, 87]
    for k in range(8 * 8):
        if rr.random() < 0.38:
            NT.append((k * e8 + rr.uniform(0, 0.05), e8, int(rr.choice(PENTA)), rr.uniform(0.25, 0.55), 'rain'))
    NT.append((7 * bar + 6 * e8, 3.0, 36, 0.8, 'strike'))
    NT.sort(key=lambda x: x[0])
    dur = 8 * bar + 3.2
    buf = np.zeros((int((dur + 4) * SR), 2))
    RN.rng = np.random.default_rng(13)
    for t, d, m, v, voice in NT:
        f = mhz(m)
        if voice in ('rain', 'mel'):
            y = RN.bar_tone(f, d, v * (0.5 if voice == 'rain' else 1.0))
        elif voice == 'strike':
            y = RN.bar_tone(f, d, v, ratios=(1, 2.76, 5.4), decays=(3.0, 1.2, 0.5), gains=(1, 0.5, 0.25))
        elif voice == 'cello':
            y = RN.bowed(f, d, v)
        else:
            y = RN.pad(f, d, v)
        put(buf, t, y, float(np.clip((m - 64) / 30, -0.8, 0.8)))
    n = len(buf); tt = np.arange(n) / SR
    nz = signal.sosfilt(signal.butter(2, [800, 9000], 'bp', fs=SR, output='sos'), rr.normal(0, 1, n))
    dens = np.interp(tt, [0, 2, 8 * bar, dur], [0.15, 0.35, 0.35, 0.0])
    buf[:, 0] += nz * dens * 0.02; buf[:, 1] += np.roll(nz, 977) * dens * 0.02
    buf = room(buf, 0.38, 0.9, 7)
    return dict(kind='rain', name='rain', audio=buf, dur=dur, notes=NT)


def inv_notes(t_off, beat, mbars, harm, ctr=False, arp=False, pad=True, bassv=True):
    e8 = beat / 2; bar = 4 * beat; out = []
    for b, e, d, m in mel(mbars):
        out.append((t_off + b * bar + e * e8, d * e8 * 0.95, m, 'lead'))
    prev = 64
    for b, e, L, c in segs(harm):
        t0 = t_off + b * bar + e * e8; tri = CHD[c][:3]
        if pad:
            for x in tri:
                out.append((t0, L * e8 * 0.98, x + 12, 'pad'))
        if bassv:
            out.append((t0, L * e8 * 0.9, bass2(c), 'bass'))
        if ctr:
            cand = [x + 12 * k for x in tri for k in (0, 1) if 57 <= x + 12 * k <= 72]
            prev = min(cand, key=lambda x: (abs(x - prev), x)); out.append((t0, L * e8 * 0.96, prev, 'ctr'))
        if arp:
            tones = [tri[0], tri[1], tri[2], tri[0] + 12]
            for k in range(L):
                out.append((t0 + k * e8, e8 * 0.9, tones[[0, 1, 2, 3, 2, 1, 2, 3][k % 8]], 'arp'))
    return out


def sec_invented():
    beat = 60 / 96; bar = 4 * beat
    notes = inv_notes(0, beat, THEME, HARM) + inv_notes(8 * bar, beat, THEME, HARM, ctr=True, arp=True)
    notes.sort(key=lambda x: x[0])
    return dict(kind='inv', name='invented', notes=notes, dur=16 * bar)


def inv_audio(notes, insts, dur, seed):
    rng = np.random.default_rng(seed)
    buf = np.zeros((int((dur + 4) * SR), 2))
    for q, (t, d, m, v) in enumerate(notes):
        y = IV.synth(insts[q], mhz(m), d, v, rng)
        pan = {'lead': 0.0, 'ctr': -0.25, 'pad': (q % 3 - 1) * 0.5, 'bass': 0.0, 'arp': ((q % 5) / 2 - 1) * 0.6}[v]
        put(buf, t, y * (1.3 if v == 'lead' else 1.0), pan)
    return room(buf, 0.3, 0.7, seed)


def sec_finale():
    beat = 60 / 96; e8 = beat / 2; bar = 4 * beat
    MB = THEME + EXT; HB = HARM + HEXT
    nb = len(MB); dur = nb * bar + 1.4
    lay = {}
    # invented: the tune and the chords
    lay['inv'] = sorted(inv_notes(0, beat, MB, HB), key=lambda x: x[0])
    # sand: drums, arpeggio, bass
    N = {k: [] for k in ('lead', 'arp', 'bass', 'chords', 'drums')}
    for b, e, L, c in segs(HB):
        t0 = b * bar + e * e8
        tones = [x + 12 for x in CHD[c][:3]] + [CHD[c][0] + 24]
        for k in range(2 * L):
            N['arp'].append((t0 + k * e8 / 2, e8 * 0.7, tones[[0, 1, 2, 3, 2, 1, 2, 3][k % 8]], 0.5 if k % 2 == 0 else 0.36))
        r = bass2(c)
        for k, dd in ((0, 3), (3, 1), (4, 3), (7, 1)):
            if k < L:
                N['bass'].append((t0 + k * e8, min(dd, L - k) * e8 * 0.9, r + (12 if k in (3, 7) else 0), 0.9 if k % 4 == 0 else 0.6))
        for k in (2, 6):
            if k < L:
                for x in CHD[c][:3]:
                    N['chords'].append((t0 + k * e8 + e8, e8 * 0.8, x + 12, 0.6))
    for b in range(nb):
        tb = b * bar
        for k in range(8):
            if k in (0, 4, 5):
                N['drums'].append((tb + k * e8, 0.1, 36, 1.0))
            if k in (2, 6):
                N['drums'].append((tb + k * e8, 0.1, 38, 0.9))
            N['drums'].append((tb + k * e8, 0.05, 42, 0.6 if k % 2 == 0 else 0.35))
        if b == nb - 1:
            for k in range(8, 16):
                N['drums'].append((tb + k * e8 / 2, 0.1, 38, 0.45 + 0.05 * (k - 8)))
    N['drums'].append((nb * bar, 0.1, 36, 1.0))
    for k in N:
        N[k].sort()
    lay['sand'] = N
    # rain: marimba a third (or sixth) under the tune, and drops
    rr = np.random.default_rng(31); NT = []
    scale = [0, 2, 4, 5, 7, 9, 11]
    def third_below(m):
        pc = m % 12; i = scale.index(pc); j = (i - 2) % 7
        return m - ((pc - scale[j]) % 12)
    for b, e, d, m in mel(MB):
        NT.append((b * bar + e * e8, d * e8, third_below(m) - 12, 0.8, 'mel'))
    for k in range(nb * 8):
        if rr.random() < 0.3:
            NT.append((k * e8 + rr.uniform(0, 0.04), e8, int(rr.choice([72, 74, 76, 79, 81, 84, 86, 88])), rr.uniform(0.25, 0.5), 'rain'))
    NT.append((nb * bar, 2.5, 43, 0.9, 'strike'))
    NT.sort(key=lambda x: x[0]); lay['rain'] = NT
    # scope: the bass root (left) and the chord's third an octave up, tuned just (right)
    bev = []; mevs = []
    for b, e, L, c in segs(HB):
        t0 = b * bar + e * e8; t1 = t0 + L * e8; r = CHD[c][0]; s = CHD[c][1] - r
        rat = JI[s] * 2
        bev.append((t0, t1, r)); mevs.append((t0, t1, mhz(r) * float(rat), r + s + 12, r, rat, s, 1))
    bev[-1] = (bev[-1][0], bev[-1][1] + 0.5, bev[-1][2]); mevs[-1] = mevs[-1][:1] + (mevs[-1][1] + 0.5,) + mevs[-1][2:]
    n = int((dur + 4) * SR)
    Ls = glide_voice([(a, b_, mhz(r), 0.8) for a, b_, r in bev], n)
    Rs = glide_voice([(x[0], x[1], x[2], 0.8) for x in mevs], n, roll=0.21)
    endf = np.clip((nb * bar + 0.5 - np.arange(n) / SR) / 0.3, 0, 1)
    sdry = np.stack([Ls, Rs], -1) * endf[:, None]; sdry = sdry / np.abs(sdry).max() * 0.85
    lay['scope'] = dict(dry=sdry, mevs=mevs, bev=bev)
    return dict(kind='finale', name='finale', dur=dur, lay=lay, nb=nb, bar=bar)


def finale_audio(sec, insts):
    lay = sec['lay']; dur = sec['dur']; n = int((dur + 4) * SR)
    inv = inv_audio(lay['inv'], insts, dur, 41)[:n]
    sd = np.zeros((n, 2)); N = lay['sand']; SD.rng = np.random.default_rng(12)
    for t, d, m, v in N['arp']:
        put(sd, t, SD.pluck(mhz(m), d, v) * 0.6, 0.3)
    for t, d, m, v in N['bass']:
        put(sd, t, SD.bass(mhz(m), d, v), 0.0)
    for t, d, m, v in N['chords']:
        put(sd, t, SD.pad(mhz(m), d, v, stab=True) * 0.6, -0.35)
    for t, d, m, v in N['drums']:
        put(sd, t, SD.drum(m, v), 0.15 if m == 42 else 0.0)
    sd = room(sd, 0.15, 0.5, 42)
    rn = np.zeros((n, 2)); RN.rng = np.random.default_rng(14)
    for t, d, m, v, voice in lay['rain']:
        f = mhz(m)
        if voice == 'strike':
            y = RN.bar_tone(f, d, v, ratios=(1, 2.76, 5.4), decays=(3.0, 1.2, 0.5), gains=(1, 0.5, 0.25))
        else:
            y = RN.bar_tone(f, d, v * (0.5 if voice == 'rain' else 1.0))
        put(rn, t, y, float(np.clip((m - 64) / 30, -0.8, 0.8)))
    rn = room(rn, 0.3, 0.8, 43)
    sc = room(lay['scope']['dry'], 0.2, 0.6, 44)[:n]
    def norm(x, db):
        return x * 10 ** ((db - lufs(x[:int(sec['nb'] * sec['bar'] * SR)])) / 20)
    return norm(inv, -19) + norm(sd, -19.5) + norm(rn, -23) + norm(sc, -27)


# ---------------------------------------------------------------- pictures
FONTS = {}


def fonts():
    if not FONTS:
        FONTS.update(title=ImageFont.truetype(SERIF, 64), sub=ImageFont.truetype(SERIFI, 34), page=ImageFont.truetype(SERIF, 52),
                     pagesub=ImageFont.truetype(SERIFI, 28), card=ImageFont.truetype(SERIF, 36), small=ImageFont.truetype(BOLD, 26),
                     big=ImageFont.truetype(BOLD, 90), mid=ImageFont.truetype(BOLD, 34), mono=ImageFont.truetype(MONO, 26),
                     sand=ImageFont.truetype(SD.FONT, 54), sand_s=ImageFont.truetype(SD.FONT, 26), rain=ImageFont.truetype(RN.FONT, 50),
                     tiny=ImageFont.truetype(BOLD, 22))
    return FONTS


PAPER = (244, 238, 224)


def page_image(sec, upto, title, sub):
    F = fonts(); im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im)
    d.text((70, 70), title, font=F['page'], fill=(40, 36, 40))
    d.text((70, 132), sub, font=F['pagesub'], fill=(120, 112, 104))
    SYS = sec['SYS']; SYS_PX, GAP, LEFT = 308, 36, 70; SYS_W = W - 2 * LEFT
    top = 300 if sec['nsys'] == 4 else 560
    for s in range(sec['nsys']):
        t0 = s * SYS
        if upto <= t0:
            break
        y0 = top + s * (SYS_PX + GAP)
        frac = min(1, (upto - t0) / SYS); w = int(SYS_W * frac)
        if w > 0:
            simg = Image.fromarray(sec['sys'][s])
            im.paste(simg.crop((0, 0, w, SYS_PX)), (LEFT, y0))
        if frac < 1:
            d.line([(LEFT + w, y0 - 8), (LEFT + w, y0 + SYS_PX + 8)], fill=(200, 70, 60), width=2)
    return im


def scope_face(dry, f, mevs, bev, t, small=False):
    """the tube, drawn from the dry two-channel signal only"""
    F = fonts()
    img = np.zeros((H, W, 3), np.uint8) + np.array([5, 9, 8], np.uint8)
    S = SC.S; CY = 820
    face = Image.new('RGB', (S, S), (8, 16, 13)); d = ImageDraw.Draw(face)
    for k in range(1, 10):
        c = (20, 40, 32) if k != 5 else (28, 58, 46)
        d.line([(k * S // 10, 0), (k * S // 10, S)], fill=c, width=1); d.line([(0, k * S // 10), (S, k * S // 10)], fill=c, width=1)
    sc = SC.screen(dry, f)
    img[CY - S // 2:CY + S // 2, W // 2 - S // 2:W // 2 + S // 2] = np.maximum(np.asarray(face), sc)
    im = Image.fromarray(img); d = ImageDraw.Draw(im)
    d.rounded_rectangle((W // 2 - S // 2 - 6, CY - S // 2 - 6, W // 2 + S // 2 + 6, CY + S // 2 + 6), 18, outline=(40, 70, 58), width=3)
    d.text((W // 2 - S // 2, 248), 'left ear: the bass, across.   right ear: the tune, up.', font=F['tiny'], fill=(90, 130, 110))
    cur = [x for x in mevs if x[0] <= t < x[1]]
    if cur:
        t0, t1, fr, mm, r, rat, s, q = cur[0]
        a = Fraction(rat).limit_denominator(64)
        rs = f'{a.denominator} : {a.numerator}'
        nm = INAME[s] if q == 0 else (('octave' if s == 0 else INAME[s]) + (' and an octave' if q == 1 and s else '') + (f' and {q} octaves' if q > 1 and s else '') if not (s == 0 and q > 1) else f'{q} octaves')
        if s == 0 and q == 1:
            nm = 'octave'
        y0 = CY + S // 2 + 50
        w = d.textlength(rs, font=F['big']); d.text((W / 2 - w / 2, y0), rs, font=F['big'], fill=(190, 255, 210))
        w = d.textlength(nm, font=F['mid']); d.text((W / 2 - w / 2, y0 + 120), nm, font=F['mid'], fill=(150, 220, 180))
        ns = f'{nname(r)}  :  {nname(mm)}'
        w = d.textlength(ns, font=F['mono']); d.text((W / 2 - w / 2, y0 + 172), ns, font=F['mono'], fill=(100, 150, 125))
    return im


class Realm:
    """one section's pictures, advanced frame by frame from the section's start (the sims keep state)"""
    def __init__(self, sec, f0):
        self.sec = sec; k = sec['kind']
        if k in ('sand', 'finale'):
            N = sec['notes'] if k == 'sand' else dict(sec['lay']['sand'], lead=sec['lay']['sand']['arp'])   # the finale's big plate: its arpeggio
            SD.NOTES = N; SD.SONG = 1e9
            self.plates = {kk: SD.Plate(kk, SD.GRAINS[kk], 7 + i) for i, kk in enumerate(SD.LAYOUT)}; self.st = [0]
        if k in ('rain', 'finale'):
            NT = sec['notes'] if k == 'rain' else sec['lay']['rain']
            RN.NOTES = NT; RN.LAST = max(x[0] for x in NT); RN.SONG = 1e9
            self.pool = RN.Pool(); self.rf = 0
        if k in ('scope', 'finale'):
            SC.BUF = None
            sd = sec if k == 'scope' else sec['lay']['scope']
            for f in range(max(0, f0 - 12), f0):
                SC.screen(sd['dry'], f)
        if k in ('inv', 'finale'):
            nt = sec['notes'] if k == 'inv' else sec['lay']['inv']
            ins = G['insts'][sec['inst0']:sec['inst0'] + len(nt)]
            IV.setup(nt, ins, 1e9, 1e9, G['nfound'])

    def rain_to(self, f):
        while self.rf <= f:
            for s in range(4):
                self.pool.step((self.rf + s / 4) / FPS, 1 / (4 * FPS))
            self.rf += 1

    def frame(self, f):
        sec = self.sec; k = sec['kind']; t = f / FPS; F = fonts()
        if k == 'page':
            if sec['name'] == 'theme':
                return page_image(sec, t, 'Theme', 'on the page, and every mark on it is the sound you hear')
            im = page_image(sec, min(t, sec['T_end'] + 1), 'Coda', 'the stave is a G13 chord; it resolves only off the page')
            return card(im, t - sec['T_end'] - 1.5)
        if k == 'sand':
            SD.run_sim(f + 1, self.plates, self.st)
            im = Image.fromarray(SD.draw(self.plates, f, F['sand'], F['sand_s']))
            ImageDraw.Draw(im).rectangle((100, 30, 600, 110), fill=(8, 7, 9))
            return im
        if k == 'rain':
            self.rain_to(f)
            return Image.fromarray(RN.render_frame(self.pool, t, F['rain']))
        if k == 'scope':
            return scope_face(sec['dry'], f, sec['mevs'], sec['bev'], t)
        if k == 'inv':
            return Image.fromarray(IV.frame(f))
        # the finale: four realms, each drawn from its own part
        SD.run_sim(f + 1, self.plates, self.st); self.rain_to(f)
        L = sec['lay']['scope']
        panes = [Image.fromarray(SD.draw(self.plates, f, F['sand'], F['sand_s'])),
                 scope_face(L['dry'], f, L['mevs'], L['bev'], t),
                 Image.fromarray(RN.render_frame(self.pool, t, F['rain'])),
                 Image.fromarray(IV.frame(f))]
        im = Image.new('RGB', (W, H), (0, 0, 0))
        for i, p in enumerate(panes):
            im.paste(p.resize((W // 2, H // 2), Image.BILINEAR), ((i % 2) * (W // 2), (i // 2) * (H // 2)))
        d = ImageDraw.Draw(im)
        d.line([(W // 2, 0), (W // 2, H)], fill=(0, 0, 0), width=4); d.line([(0, H // 2), (W, H // 2)], fill=(0, 0, 0), width=4)
        for i, lab in enumerate(['sand: drums, arpeggio, bass', 'two ears: bass and third', 'rain: thirds under the tune', 'invented: tune and chords']):
            x, y = (i % 2) * (W // 2) + 16, (i // 2) * (H // 2) + H // 2 - 40
            d.rectangle((x - 6, y - 4, x + d.textlength(lab, font=F['tiny']) + 6, y + 28), fill=(0, 0, 0))
            d.text((x, y), lab, font=F['tiny'], fill=(200, 196, 186))
        return im


CARD = [('A theme and four variations.', 0.0), ('', 0),
        ('The theme is mine. Each variation plays it', 1.6), ('the way one of my earlier pieces made sound:', 1.6), ('', 0),
        ('a page that is its own spectrogram;', 3.4), ('sand that rests where the plate is still;', 4.2),
        ('two ears that draw each interval;', 5.0), ('rain on water, in minor;', 5.8), ('instruments a creature in this artwork computed.', 6.6), ('', 0),
        ('The finale is all of them at once,', 8.2), ('each picture drawn from its own part.', 8.2), ('', 0),
        ('I have never heard any of it.', 10.0)]


def card(im, k):
    if k <= 0:
        return im
    a = min(1, k / 1.5)
    arr = np.asarray(im).astype(np.float32)
    arr = arr * (1 - a) + np.array([16, 14, 18], np.float32) * a
    im = Image.fromarray(arr.astype(np.uint8)); d = ImageDraw.Draw(im); F = fonts()
    y = 560
    for s, at in CARD:
        if s and k - 1.0 >= at:
            al = min(1, (k - 1.0 - at) / 0.7); w = d.textlength(s, font=F['card'])
            d.text(((W - w) / 2, y), s, font=F['card'], fill=tuple(int(c * al) for c in (240, 232, 216)))
        y += 56 if s else 30
    return im


HEAD = {'theme': ('Theme', 'on the page'), 'sand': ('Variation I', 'Sand'), 'scope': ('Variation II', 'Two Ears'),
        'rain': ('Variation III', 'Rain, in Minor'), 'invented': ('Variation IV', 'Invented Instruments'),
        'finale': ('Finale', 'All at Once'), 'coda': ('Coda', 'The Page')}


def overlay(im, si, t):
    """the section's name for its first few seconds, and a thin map of the whole piece along the top"""
    F = fonts(); sec = G['secs'][si]; d = ImageDraw.Draw(im)
    if sec['name'] not in ('theme',):
        a = np.clip(min((t - 0.2) / 0.5, (3.6 - t) / 0.8), 0, 1)
        if a > 0:
            arr = np.asarray(im).astype(np.float32)
            band = slice(830, 1090)
            arr[band] = arr[band] * (1 - 0.72 * a)
            im = Image.fromarray(arr.astype(np.uint8)); d = ImageDraw.Draw(im)
            h1, h2 = HEAD[sec['name']]
            for s, fnt, y, c in ((h1, F['sub'], 862, (220, 212, 196)), (h2, F['title'], 920, (255, 248, 232))):
                w = d.textlength(s, font=fnt); d.text(((W - w) / 2, y), s, font=fnt, fill=tuple(int(v * a) for v in c))
    tot = G['total_frames']; x = 0
    for j, s in enumerate(G['secs']):
        w = s['nf'] / tot * W
        done = 1 if j < si else (t * FPS / s['nf'] if j == si else 0)
        d.rectangle((x + 1, 0, x + w - 2, 6), fill=(70, 66, 62))
        if done > 0:
            d.rectangle((x + 1, 0, x + 1 + (w - 3) * min(1, done), 6), fill=(214, 170, 96))
        x += w
    return im


def job(args):
    si, f0, f1, path = args
    sec = G['secs'][si]
    R = Realm(sec, f0)
    if sec['kind'] in ('sand', 'finale'):
        SD.run_sim(f0, R.plates, R.st)
    if sec['kind'] in ('rain', 'finale'):
        R.rain_to(f0 - 1)
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', path], stdin=subprocess.PIPE) if path else None
    out = []
    for f in range(f0, f1):
        im = overlay(R.frame(f), si, f / FPS)
        if p:
            p.stdin.write(np.asarray(im).tobytes())
        else:
            out.append(np.asarray(im))
    if p:
        p.stdin.close(); p.wait()
    return out


def build_all():
    insts, nfound = IV.instruments()
    secs = [sec_theme(), sec_sand(), sec_scope(), sec_rain(), sec_invented(), sec_finale(), sec_coda()]
    secs[-1]['dur'] = secs[-1]['T_end'] + 1.5 + 13.5
    need = sum(len(s['notes']) for s in secs if s['kind'] == 'inv') + len(secs[5]['lay']['inv'])
    step = max(1, len(insts) // (need + 1)); insts = insts[::step]
    k = 0
    for s in secs:
        if s['kind'] == 'inv':
            s['inst0'] = k; k += len(s['notes'])
        if s['kind'] == 'finale':
            s['inst0'] = k; k += len(s['lay']['inv'])
    G.update(insts=insts, nfound=nfound, secs=secs)
    f = 0
    for s in secs:
        s['nf'] = int(np.ceil(s['dur'] * FPS)); s['f0'] = f; f += s['nf']
    G['total_frames'] = f
    return secs


def master(secs):
    target = {'theme': -20, 'sand': -15, 'scope': -19, 'rain': -17.5, 'invented': -15.5, 'finale': -14, 'coda': -20}
    total = G['total_frames'] / FPS
    mix = np.zeros((int((total + 6) * SR), 2))
    for s in secs:
        if s['kind'] == 'inv':
            s['audio'] = inv_audio(s['notes'], G['insts'][s['inst0']:], s['dur'], 40)
        if s['kind'] == 'finale':
            s['audio'] = finale_audio(s, G['insts'][s['inst0']:])
        a = s['audio']; body = a[:int(s['dur'] * SR)]
        g = 10 ** ((target[s['name']] - lufs(body)) / 20)
        s['lufs'] = target[s['name']]
        put_st(mix, s['f0'] / FPS, a * g)
    mix = mix[:int(total * SR)]
    fade = int(3 * SR); mix[-fade:] *= np.linspace(1, 0, fade)[:, None] ** 2
    for _ in range(2):
        mix = mix * 10 ** ((-14.5 - lufs(mix)) / 20)
        mix = limiter(mix, 0.89)
    return mix


def put_st(buf, t, y):
    i = int(round(t * SR)); y = y[:len(buf) - i]; buf[i:i + len(y)] += y


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--audio-only', action='store_true'); ap.add_argument('--frames'); ap.add_argument('--jobs', type=int, default=4)
    ap.add_argument('--only', type=int, default=-1)
    a = ap.parse_args(); os.makedirs(OUT, exist_ok=True)
    secs = build_all()
    for s in secs:
        print(s['name'], 'start', round(s['f0'] / FPS, 2), 'dur', round(s['dur'], 2), flush=True)
    wav = f'{OUT}/opus.wav'
    if a.frames:
        ims = []
        for x in a.frames.split(','):
            f = int(float(x) * FPS)
            si = max(i for i, s in enumerate(secs) if s['f0'] <= f)
            ims.append(Image.fromarray(job((si, f - secs[si]['f0'], f - secs[si]['f0'] + 1, None))[0]).resize((360, 640)))
        sh = Image.new('RGB', (360 * len(ims), 640))
        for k, im in enumerate(ims):
            sh.paste(im, (360 * k, 0))
        sh.save(f'{OUT}/sheet.png'); print('sheet'); return
    if not os.path.exists(wav) or a.audio_only:
        mix = master(secs)
        print('LUFS', round(lufs(mix), 2), 'peak', round(float(np.abs(mix).max()), 3))
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f64le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'pcm_s24le', wav],
                       input=mix.astype(np.float64).tobytes(), check=True)
    if a.audio_only:
        return
    jobs = []
    for si, s in enumerate(secs):
        if a.only >= 0 and si != a.only:
            continue
        nchunk = max(1, int(np.ceil(s['nf'] / 240)))
        cuts = np.linspace(0, s['nf'], nchunk + 1).astype(int)
        for c in range(nchunk):
            path = f'{OUT}/part-{si}-{c:02d}.mp4'
            if not os.path.exists(path + '.done'):
                jobs.append((si, cuts[c], cuts[c + 1], path))
    jobs.sort(key=lambda j: -(j[2] if G['secs'][j[0]]['kind'] in ('sand', 'rain', 'finale') else 0))
    with MPool(a.jobs) as pool:
        for _ in pool.imap_unordered(run_job, jobs):
            pass
    if a.only >= 0:
        return
    parts = sorted(x for x in os.listdir(OUT) if x.startswith('part-') and x.endswith('.mp4'))
    parts.sort(key=lambda x: (int(x.split('-')[1]), int(x.split('-')[2][:2])))
    with open(f'{OUT}/parts.txt', 'w') as fh:
        for x in parts:
            fh.write(f"file '{x}'\n")
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', f'{OUT}/parts.txt', '-i', wav, '-map', '0:v', '-map', '1:a',
                    '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-shortest', f'{OUT}/opus.mp4'], check=True)
    print('done')


def run_job(j):
    job(j); open(j[3] + '.done', 'w').close()


if __name__ == '__main__':
    main()
