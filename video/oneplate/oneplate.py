#!/usr/bin/env python3
"""One Plate - everything I learned in the earlier pieces, as one instrument instead of one section each.

One square plate under a film of water. Every note is ONE thing seen five ways at once:
- its TIMBRE is an invented instrument (invented.py): 16 harmonics with the amplitudes of a truth table a creature in this artwork
  computed first; every note a different one.
- its SHAPE is that timbre on the plate (sand.py): each harmonic is a Chladni mode, so the note's figure is the sum of its harmonics'
  modes weighted by the truth table. Sand gathers on whatever stays still.
- it ARRIVES as a drop (rain.py): a struck note is a drop landing where its figure moves most; a held note is a slow drive. The
  light on the floor is the water bending it (caustics of the surface: drop ripples plus the standing figures).
- the two EARS are two pickups on the plate (scope.py): each harmonic reaches each ear by its mode's value at that pickup, so the
  stereo signal is the plate's motion at two points, and the circle draws one against the other. Tuned just (5-limit, on D), so a
  held chord closes its figure.
- it WRITES ITS OWN SCORE (score.py): the stave strip is the constant-Q spectrogram of the finished mix on stave rows; the faint
  marks above each note are its overtones, i.e. the truth table, written down.
The tune, the harmony and the form are mine. Run: python3 video/oneplate/oneplate.py [--audio-only] [--frames t,t,..]
"""
import argparse, os, sys, subprocess
import numpy as np
from scipy import signal, ndimage
from scipy.ndimage import maximum_filter1d
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from multiprocessing import Pool as MPool

HERE = os.path.dirname(os.path.abspath(__file__)); VID = os.path.dirname(HERE); ROOT = os.path.dirname(VID)
for sub in ('score', 'sand', 'invented', 'scope'):
    sys.path.insert(0, os.path.join(VID, sub))
import score as PG, sand as SD, invented as IV, scope as SC

OUT = os.path.join(ROOT, 'out', 'oneplate')
SR = 48000; W, H, FPS = 1080, 1920, 30
SERIF = '/usr/share/fonts/truetype/freefont/FreeSerif.ttf'
SERIFI = '/usr/share/fonts/truetype/freefont/FreeSerifItalic.ttf'
BOLD = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
MONO = '/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'

# ---------------------------------------------------------------- tuning: 5-limit just intonation on D
NOTE = {n: i for i, n in enumerate(['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B'])}
def M(s):
    return NOTE[s[:-1]] + 12 * (int(s[-1]) + 1)
JI = {0: 1, 2: 9 / 8, 4: 5 / 4, 5: 4 / 3, 7: 3 / 2, 9: 5 / 3, 11: 15 / 8}
def hz(m):
    d = m - 38; o, s = divmod(d, 12)
    return 440 * 2 ** ((38 - 69) / 12) * 2 ** o * JI[s]

BPM = 76; BEAT = 60 / BPM; BAR = 4 * BEAT; E8 = BEAT / 2; T0 = 1.0

CH = {'D': ['D', 'F#', 'A'], 'Bm': ['B', 'D', 'F#'], 'G': ['G', 'B', 'D'], 'A': ['A', 'C#', 'E'], 'F#m': ['F#', 'A', 'C#']}
A_H = ['D', 'Bm', 'G', 'A', 'D', 'F#m', 'G', 'A']
B_H = ['Bm', 'G', 'D', 'A', 'Bm', 'G', 'A', 'A']
F_H = ['D', 'Bm', 'G', 'A', 'D', 'F#m', 'G', 'A', 'D']
A_M = [[('F#5', 2), ('A5', 2), ('D6', 3), ('C#6', 1)], [('B5', 4), ('F#5', 2), ('D5', 2)], [('G5', 2), ('B5', 2), ('D6', 2), ('B5', 2)],
       [('A5', 6), ('E5', 2)], [('F#5', 2), ('A5', 2), ('D6', 3), ('E6', 1)], [('F#6', 4), ('C#6', 2), ('A5', 2)],
       [('B5', 3), ('A5', 1), ('G5', 2), ('B5', 2)], [('A5', 8)]]
B_M = [[('D6', 3), ('C#6', 1), ('B5', 2), ('F#5', 2)], [('G5', 2), ('B5', 2), ('E6', 2), ('D6', 2)], [('D6', 3), ('A5', 1), ('F#5', 2), ('A5', 2)],
       [('E5', 2), ('A5', 2), ('C#6', 4)], [('D6', 2), ('F#6', 2), ('E6', 2), ('D6', 2)], [('B5', 3), ('D6', 1), ('G6', 4)],
       [('F#6', 2), ('E6', 2), ('D6', 2), ('C#6', 2)], [('E6', 4), ('A5', 2), ('C#6', 2)]]
F_M = A_M[:7] + [[('A5', 4), ('C#6', 2), ('E6', 2)], [('D6', 8)]]


def score():
    """notes: (t, dur, midi, kind, vel). kinds: mel (drop, then held), drop (rain), arp (drop), drive (held), stone (low drop)"""
    rng = np.random.default_rng(5); N = []
    def bt(b, e):
        return T0 + b * BAR + e * E8
    def melody(b0, bars, vel=0.9):
        for i, bar in enumerate(bars):
            e = 0
            for n, d in bar:
                N.append((bt(b0 + i, e), d * E8, M(n), 'mel', vel)); e += d
    def harmony(b0, harm, bass=True, pad=True, ctr=False, arp=0, octs=(5,)):
        prev = M('A4')
        for i, c in enumerate(harm):
            t = bt(b0 + i, 0); tones = CH[c]
            last = i == len(harm) - 1
            if bass:
                r = M(tones[0] + '2'); r = r + 12 if r < M('C#2') else r
                N.append((t, BAR * (2.0 if last and b0 + i >= 40 else 1.0), r, 'drive', 0.8))
            if pad:
                for s in tones:
                    m = M(s + '4'); m = m - 12 if m > M('A4') else m
                    N.append((t, BAR, m, 'drive', 0.45))
            if ctr:
                cand = [M(s + o) for s in tones for o in '45' if M('E4') <= M(s + o) <= M('E5')]
                prev = min(cand, key=lambda x: (abs(x - prev), x)); N.append((t, BAR, prev, 'drive', 0.55))
            if arp:
                pool = sorted(M(s + str(o)) for s in tones for o in octs)
                pat = pool + pool[-2:0:-1]
                step = 1 if arp == 1 else 0.5
                k = 0
                while k * step < 8:
                    N.append((bt(b0 + i, k * step), step * E8 * 1.5, pat[k % len(pat)], 'arp', 0.5 if (k * step) % 2 == 0 else 0.35)); k += 1
    def rain(b0, nb, p, lo='D5', hi='D7', vs=1.0):
        penta = [m for m in range(M(lo), M(hi) + 1) if (m - 38) % 12 in (0, 2, 4, 7, 9)]
        for k in range(nb * 16):
            if rng.random() < p:
                N.append((bt(b0, k * 0.5) + rng.uniform(0, 0.04), 0.4, int(rng.choice(penta)), 'drop', vs * rng.uniform(0.2, 0.45)))
    # intro: rain alone, then the low D held under it
    rain(0, 4, 0.28, vs=1.5)
    N.append((bt(2, 0), 2 * BAR, M('D2'), 'drive', 0.7))
    # A: the tune, the bass and the chords
    melody(4, A_M); harmony(4, A_H); rain(4, 8, 0.08)
    # A': a counter line and an arpeggio join
    melody(12, A_M); harmony(12, A_H, ctr=True, arp=1, octs=(4, 5)); rain(12, 8, 0.1)
    # B: higher, the arpeggio climbs, stones begin
    melody(20, B_M); harmony(20, B_H, ctr=True, arp=1, octs=(5, 6)); rain(20, 8, 0.14)
    for b in range(24, 28):
        N.append((bt(b, 0), 0.5, M('D2'), 'stone', 0.8))
    # A'': everything, sixteenth arpeggio, stones on 1 and 3, the cadence
    melody(28, F_M, 1.0); harmony(28, F_H, ctr=True, arp=2, octs=(4, 5)); rain(28, 9, 0.22, 'A5', 'A7')
    for b in range(28, 36):
        for e in (0, 4):
            N.append((bt(b, e), 0.5, M('D2'), 'stone', 0.9 if e == 0 else 0.6))
    # coda: the chord held; one last drop
    end = bt(37, 0)
    for m in ('D3', 'A3', 'D4', 'F#4', 'A4'):
        N.append((end, 7.0, M(m), 'drive', 0.5))
    N.append((end, 9.0, M('D2'), 'drive', 0.8))
    N.append((end + 3 * BEAT, 2.0, M('D6'), 'mel', 0.6))
    rain(37, 2, 0.06)
    N.sort(key=lambda x: x[0])
    return N, end + 9.0


# ---------------------------------------------------------------- the plate: modes, figures, pickups
GR = 200                                     # figure grid
YY, XX = (np.mgrid[0:GR, 0:GR] + 0.5) / GR
NH = 16
PL, PR = (0.17, 0.62), (0.71, 0.13)          # the two pickups (left ear, right ear), chosen off the diagonals


def modes(m):
    """the Chladni mode of each harmonic of note m: higher partials, finer figures"""
    out = []
    for h in range(1, NH + 1):
        k = int(np.clip((m - 38) * 0.55 + 12 * np.log2(h) * 0.9, 0, len(SD.MODES) - 1))
        out.append((SD.MODES[k], (m + h) % 2))
    return out


def harm_amps(ins, f, fc):
    h = np.arange(1, NH + 1)
    a = ins['amp'] * (h * f < 15000) / np.sqrt(1 + (h * f / fc) ** 2)
    return a / np.sqrt((a ** 2).sum() + 1e-12)


FC = {'mel': 2600, 'drop': 3800, 'arp': 3200, 'drive': 1200, 'stone': 500}


def figure(m, a):
    F = np.zeros((GR, GR), np.float32); hw_ = 1.0
    for (nm, sym), w in zip(modes(m), a):
        if w > 1e-3:
            F += w * SD.Z(XX, YY, nm, sym).astype(np.float32) * hw_
        hw_ /= 1.6
    return F / (np.abs(F).max() + 1e-9)


def synth_note(ins, m, dur, kind, vel, rng):
    f = hz(m); a = harm_amps(ins, f, FC[kind])
    rel = {'mel': 0.6, 'drop': 0.0, 'arp': 0.0, 'drive': 1.0, 'stone': 0.0}[kind]
    ring = {'mel': 2.5, 'drop': 1.6, 'arp': 1.4, 'drive': 0.2, 'stone': 1.2}[kind]
    n = int((dur + rel + ring) * SR); t = np.arange(n) / SR
    vib = np.ones(n)
    if kind == 'mel':
        vib = 1 + 0.004 * np.sin(2 * np.pi * 5.1 * t) * np.clip((t - 0.35) / 0.4, 0, 1)
    ph = 2 * np.pi * f * np.cumsum(vib) / SR
    L = np.zeros(n); R = np.zeros(n)
    hold = np.clip(t / (0.7 if kind == 'drive' else 0.12), 0, 1) * np.where(t < dur, 1, np.exp(-(t - dur) / max(rel / 3, 1e-3)))
    for j, ((nm, sym), w) in enumerate(zip(modes(m), a)):
        if w < 1e-4:
            continue
        hj = j + 1
        if kind == 'drive':
            e = hold
        elif kind == 'mel':
            e = 0.55 * np.exp(-t * (1.6 + 0.5 * hj)) + 0.45 * hold
        elif kind == 'stone':
            e = np.exp(-t * (3.0 + 2.0 * hj))
        else:
            e = np.exp(-t * (2.2 + 0.8 * hj))
        y = w * e * np.sin(hj * ph + ins['ph'][j])
        if kind == 'drive':
            y = y + 0.6 * w * e * np.sin(hj * ph * 1.0026 + rng.uniform(0, 6.28))
        gl = 0.1 + 0.45 * float(SD.Z(np.array(PL[0]), np.array(PL[1]), nm, sym))
        gr = 0.1 + 0.45 * float(SD.Z(np.array(PR[0]), np.array(PR[1]), nm, sym))
        L += gl * y; R += gr * y
    att = np.clip(t / 0.002, 0, 1)
    if kind == 'stone':
        nz = rng.normal(0, 1, n) * np.exp(-t / 0.004) * 0.25
        L += nz; R += nz
    lev = {'mel': 0.62, 'drop': 0.75, 'arp': 0.55, 'drive': 0.16, 'stone': 1.15}[kind]
    return np.stack([L, R], -1) * (att * lev * vel)[:, None]


def lufs(st):
    y = signal.lfilter([1.53512485958697, -2.69169618940638, 1.19839281085285], [1, -1.69065929318241, 0.73248077421585], st, axis=0)
    y = signal.lfilter([1.0, -2.0, 1.0], [1, -1.99004745483398, 0.99007225036621], y, axis=0)
    blk, hop = int(0.4 * SR), int(0.1 * SR)
    c = np.cumsum(np.r_[np.zeros((1, 2)), y ** 2], 0); i = np.arange(0, len(y) - blk, hop)
    ms = ((c[i + blk] - c[i]) / blk).sum(1); l = -0.691 + 10 * np.log10(ms + 1e-12)
    g = ms[l > -70]; lg = -0.691 + 10 * np.log10(g.mean())
    return -0.691 + 10 * np.log10(ms[(l > -70) & (l > lg - 10)].mean())


def limiter(st, ceil):
    pk = maximum_filter1d(np.abs(st).max(1), int(0.006 * SR))
    env = np.maximum(signal.lfilter([1 - np.exp(-1 / (0.12 * SR))], [1, -np.exp(-1 / (0.12 * SR))], pk), pk)
    g = np.minimum(1, ceil / (env + 1e-9)); g = signal.lfilter([0.02], [1, -0.98], g)
    g = np.minimum(g, ceil / (maximum_filter1d(np.abs(st).max(1), int(0.012 * SR)) + 1e-9))
    return st * g[:, None]


G = {}


def build():
    notes, end = score()
    insts, nfound = IV.instruments()
    step = max(1, len(insts) // (len(notes) + 1)); insts = insts[::step][:len(notes)]
    total = end + 13.0
    G.update(notes=notes, insts=insts, nfound=nfound, end=end, total=total)
    return notes, insts, end, total


def render_audio(notes, insts, total):
    rng = np.random.default_rng(3); n = int((total + 4) * SR)
    dry = np.zeros((n, 2))
    for q, (t, d, m, k, v) in enumerate(notes):
        y = synth_note(insts[q], m, d, k, v, rng); i = int(t * SR); y = y[:n - i]
        dry[i:i + len(y)] += y
    dry = dry[:int(total * SR)]
    # a room (the scope draws the DRY plate: the two pickups before the room)
    m = int(3.2 * SR); tr = np.arange(m) / SR; wet = []
    for c, dl in ((0, 0.012), (1, 0.019)):
        ir = rng.normal(0, 1, m) * np.exp(-tr / 0.8); ir[:int(dl * SR)] = 0; ir /= np.sqrt((ir ** 2).sum())
        wet.append(dry[:, c] + 0.3 * signal.fftconvolve(dry[:, c], ir)[:len(dry)])
    mix = np.stack(wet, -1)
    fade = int(2.5 * SR); mix[-fade:] *= np.linspace(1, 0, fade)[:, None] ** 2
    for _ in range(2):
        mix = limiter(mix * 10 ** ((-14.5 - lufs(mix)) / 20), 0.89)
    return dry / np.abs(dry).max() * 0.9, mix


# ---------------------------------------------------------------- the stave strip: the mix's own spectrogram
def stave_cqt(mix):
    PG.P0, PG.P1 = -14.5, 19.5
    PG.ROWS = int(round((PG.P1 - PG.P0) / PG.DP)) + 1; PG.PR = PG.P1 - np.arange(PG.ROWS) * PG.DP
    y16 = signal.resample_poly(mix.mean(1), 1, 3)
    ncol = int(len(y16) / 16000 / PG.DT)
    M_ = PG.cqt(y16, ncol)
    return PG.ink_rgb(M_)


# ---------------------------------------------------------------- pictures
PX0, PY0, PS = 70, 150, 940                  # the plate on screen
WG = 235                                     # water grid
WY, WX = np.mgrid[0:WG, 0:WG]


def env_at(t, nt):
    t0, d, m, k, v = nt; age = t - t0
    if age < 0:
        return 0.0
    if k in ('drive',):
        return v * min(1, age / 0.7) * (1 if age < d else np.exp(-(age - d) / 0.5))
    if k == 'mel':
        return v * (0.5 * np.exp(-age / 0.6) + 0.5 * (1 if age < d else np.exp(-(age - d) / 0.25)))
    return v * np.exp(-age / (0.35 if k in ('arp', 'drop') else 0.25))


class World:
    def __init__(self):
        self.h = np.zeros((WG, WG)); self.hp = np.zeros((WG, WG))
        r = np.random.default_rng(8); self.P = r.random((60000, 2)); self.r = r
        self.i = 0; self.f = 0
        notes = G['notes']; self.drops = []
        for q, nt in enumerate(notes):
            if nt[3] in ('mel', 'drop', 'arp', 'stone'):
                Fq = G['figs'][q]
                # the drop lands where its note's figure moves most (a random point among the top 3%)
                thr = np.quantile(np.abs(Fq), 0.97); ys, xs = np.nonzero(np.abs(Fq) >= thr)
                j = int(np.random.default_rng(q).integers(len(xs)))
                x, y = (xs[j] + 0.5) / GR, (ys[j] + 0.5) / GR
                if nt[3] == 'stone':
                    x, y = 0.5, 0.5
                rad = np.interp(nt[2], [38, 96], [10, 2.4]) * (1.8 if nt[3] == 'stone' else 1)
                self.drops.append((nt[0], x, y, rad, nt[4] * (1.4 if nt[3] == 'mel' else 1.0), q))

    def standing(self, t):
        """the signed sum of the sounding notes' figures (each weighted by its envelope) and the active notes"""
        A = np.zeros((GR, GR), np.float32); act = []
        for q, nt in enumerate(G['notes']):
            if nt[0] > t:
                break
            if t - nt[0] > nt[1] + 3.0:
                continue
            e = env_at(t, nt)
            if e > 0.01:
                A += e * G['figs'][q]; act.append((q, e))
        return A, act

    def step_to(self, f):
        while self.f <= f:
            for s in range(5):
                t = (self.f + s / 5) / FPS; dt = 1 / (5 * FPS)
                while self.i < len(self.drops) and self.drops[self.i][0] <= t:
                    _, x, y, rad, v, q = self.drops[self.i]
                    self.h -= 2.0 * v * np.exp(-((WX - x * WG) ** 2 + (WY - y * WG) ** 2) / rad ** 2); self.i += 1
                if s % 5 == 0:
                    A, _ = self.standing(t); self.A = np.clip(np.abs(A), 0, 2.5)
                # the sand: shaken where the plate moves, still on its nodal lines
                ix = np.clip((self.P[:, 0] * GR).astype(int), 0, GR - 1); iy = np.clip((self.P[:, 1] * GR).astype(int), 0, GR - 1)
                hw = np.abs(self.h[np.clip((self.P[:, 1] * WG).astype(int), 0, WG - 1), np.clip((self.P[:, 0] * WG).astype(int), 0, WG - 1)])
                sig = (0.06 * self.A[iy, ix] + 0.008 * np.minimum(hw, 1)) * np.sqrt(dt * 30)
                self.P += self.r.normal(0, 1, self.P.shape) * sig[:, None]
                self.P[:] = np.abs(self.P); self.P[:] = 1 - np.abs(1 - self.P)
                if s % 2 == 0:
                    lap = np.roll(self.h, 1, 0) + np.roll(self.h, -1, 0) + np.roll(self.h, 1, 1) + np.roll(self.h, -1, 1) - 4 * self.h
                    hn = (2 * self.h - self.hp + 0.24 * lap) * 0.994
                    hn[0] = hn[-1] = 0; hn[:, 0] = hn[:, -1] = 0
                    self.hp, self.h = self.h, hn
            self.f += 1

    def plate_image(self, t):
        A, act = self.standing(t)
        # the surface: drop ripples plus the standing figures, each breathing slowly (a visible stand-in for its vibration)
        S = np.zeros((GR, GR), np.float32)
        for q, e in act:
            nt = G['notes'][q]
            S += e * G['figs'][q] * np.cos(2 * np.pi * (0.7 + 0.13 * (nt[2] % 12)) * t + q)
        surf = ndimage.zoom(S, WG / GR, order=1) * 0.35 + self.h
        hs = ndimage.gaussian_filter(surf, 0.8)
        gy, gx = np.gradient(hs)
        k = 60.0; sc = PS / WG
        fx = (WX + 0.5 + k * gx) * sc; fy = (WY + 0.5 + k * gy) * sc
        ok = (fx >= 0) & (fx < PS) & (fy >= 0) & (fy < PS)
        hp = PS // 2
        idx = (fy[ok].astype(int) // 2) * hp + (fx[ok].astype(int) // 2)
        floor = np.bincount(idx, minlength=hp * hp).reshape(hp, hp).astype(np.float32)
        floor = ndimage.gaussian_filter(floor, 1.4) * (hp * hp / (WG * WG))
        floor = np.repeat(np.repeat(floor, 2, 0), 2, 1)
        light = np.clip(floor, 0, 6)
        base = np.stack([4 + 8 * light, 9 + 17 * light, 22 + 32 * light], -1).clip(0, 90)
        g = 1 - np.exp(-np.clip(light - 1.0, 0, None) * 0.9)
        img = base + g[..., None] * np.array([235, 196, 120])
        # the sand, pale, on top
        hg, _, _ = np.histogram2d(self.P[:, 1], self.P[:, 0], bins=PS // 2, range=[[0, 1], [0, 1]])
        dens = len(self.P) / (PS // 2) ** 2
        a = np.clip(hg / (dens * 3.0), 0, 1) ** 1.1
        a = np.repeat(np.repeat(a, 2, 0), 2, 1)[..., None]
        img = img * (1 - 0.85 * a) + np.array([238, 226, 200]) * a
        return np.clip(img, 0, 255).astype(np.uint8), act


FONTS = {}
def fonts():
    if not FONTS:
        FONTS.update(title=ImageFont.truetype(SERIF, 54), sub=ImageFont.truetype(SERIFI, 28), small=ImageFont.truetype(BOLD, 22),
                     mono=ImageFont.truetype(MONO, 22), card=ImageFont.truetype(SERIF, 35), clef=ImageFont.truetype(SERIF, 120))
    return FONTS


SC_C, SC_R = (70 + 190, 1110 + 190), 190        # the two-ear circle
ST_Y0, ST_H = 1520, 370                         # the stave strip
WIN = 7.0                                       # seconds across the strip


def frame(world, f):
    t = f / FPS; F = fonts()
    world.step_to(f)
    im = Image.new('RGB', (W, H), (6, 8, 12)); d = ImageDraw.Draw(im)
    plate, act = world.plate_image(t)
    im.paste(Image.fromarray(plate), (PX0, PY0))
    d.rectangle((PX0 - 3, PY0 - 3, PX0 + PS + 2, PY0 + PS + 2), outline=(60, 70, 86), width=2)
    for (px, py), lab in ((PL, 'L'), (PR, 'R')):
        x, y = PX0 + px * PS, PY0 + py * PS
        d.ellipse((x - 7, y - 7, x + 7, y + 7), outline=(140, 220, 180), width=2); d.text((x + 10, y - 12), lab, font=F['small'], fill=(140, 220, 180))
    d.text((PX0, 46), 'One Plate', font=F['title'], fill=(236, 228, 210))
    d.text((PX0 + 270, 66), 'every note is a drop, a shape, a sound, two ears and a mark', font=F['sub'], fill=(130, 128, 122))
    # the two ears, drawn against each other (the dry pickups)
    sc = SC.screen(G['scope'], f)
    S = SC.S; sc = Image.fromarray(sc).resize((2 * SC_R, 2 * SC_R), Image.BILINEAR)
    mask = Image.new('L', (2 * SC_R, 2 * SC_R), 0); ImageDraw.Draw(mask).ellipse((0, 0, 2 * SC_R - 1, 2 * SC_R - 1), fill=255)
    face = Image.new('RGB', (2 * SC_R, 2 * SC_R), (8, 16, 13))
    face = Image.fromarray(np.maximum(np.asarray(face), np.asarray(sc)))
    im.paste(face, (SC_C[0] - SC_R, SC_C[1] - SC_R), mask)
    d.ellipse((SC_C[0] - SC_R - 3, SC_C[1] - SC_R - 3, SC_C[0] + SC_R + 3, SC_C[1] + SC_R + 3), outline=(40, 70, 58), width=3)
    d.text((SC_C[0] - SC_R, SC_C[1] + SC_R + 10), 'L across, R up', font=F['small'], fill=(90, 130, 110))
    # the instrument of the newest note: its cycle, its bits
    notes = G['notes']
    cur = [q for q, e in act if notes[q][3] == 'mel']
    q = max(cur) if cur else (max(q for q, e in act) if act else None)
    gx, gy = 700, SC_C[1] - 75
    if q is not None:
        ins = G['insts'][q]; nt = notes[q]
        wv = IV.wave_of(ins, 192); wv = wv / (np.abs(wv).max() + 1e-9)
        col = {'mel': (255, 214, 150), 'drop': (150, 205, 255), 'arp': (150, 205, 255), 'drive': (190, 160, 255), 'stone': (130, 230, 170)}[nt[3]]
        IV.glyph(d, wv, gx, gy, 110, 0.25, col, 3, t * 0.2)
        names = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']
        ln = f"{names[nt[2] % 12]}{nt[2] // 12 - 1}  {'a drop' if nt[3] != 'drive' else 'held'}"
        d.text((gx - 150, gy + 140), ln, font=F['small'], fill=(200, 196, 186))
        d.text((gx - 150, gy + 172), f'instrument {q + 1}: tick {ins["tick"]}, size {ins["z"]}', font=F['mono'], fill=(120, 118, 112))
        bits = ''.join('1' if (ins['k'] >> i) & 1 else '0' for i in range(32))
        d.text((gx - 150, gy + 200), bits[:16], font=F['mono'], fill=(150, 146, 136)); d.text((gx - 150, gy + 226), bits[16:], font=F['mono'], fill=(150, 146, 136))
    # the stave strip: the sound's own spectrogram, scrolling; the playhead at three quarters
    ink = G['ink']; cps = 1 / PG.DT
    c_now = int(t * cps); c0 = c_now - int(0.75 * WIN * cps); c1 = c0 + int(WIN * cps)
    strip = np.zeros((ink.shape[0], c1 - c0, 3), np.uint8) + np.array([244, 238, 224], np.uint8)
    a0, a1 = max(0, c0), min(ink.shape[1], c_now)
    if a1 > a0:
        strip[:, a0 - c0:a1 - c0] = ink[:, a0:a1]
    simg = Image.fromarray(strip).resize((W, ST_H), Image.BILINEAR); sd = ImageDraw.Draw(simg)
    for p in PG.TREB + PG.BASS:
        y = (PG.P1 - p) / (PG.P1 - PG.P0) * ST_H
        sd.line([(0, y), (W, y)], fill=(178, 170, 156), width=1)
    xph = int(0.75 * W); sd.line([(xph, 0), (xph, ST_H)], fill=(200, 70, 60), width=2)
    im.paste(simg, (0, ST_Y0))
    d.text((16, ST_Y0 - 30), 'the stave: this sound, written by itself (the faint marks above a note are its overtones)', font=F['small'], fill=(130, 128, 122))
    # the card
    k = t - G['end'] + 1.5
    if k > 0:
        a = min(1, k / 1.5); arr = np.asarray(im).astype(np.float32) * (1 - 0.82 * a)
        im = Image.fromarray(arr.astype(np.uint8)); d = ImageDraw.Draw(im)
        lines = [('One plate. Every note is a drop, or a slow drive.', 0.3), ('', 0),
                 ('Its timbre is a truth table a creature in this', 1.6), ('artwork computed: every note a different one.', 1.6),
                 ('Its harmonics are the plate\'s modes, so its timbre', 3.0), ('is the shape the sand finds.', 3.0), ('', 0),
                 ('The light is the water bending it.', 4.6), ('The two ears are two points on the plate.', 5.8),
                 ('The stave is the sound writing itself down.', 7.0), ('', 0),
                 ('The tune is mine. I have never heard it.', 8.6)]
        y = 560
        for s, at in lines:
            if s and k - 0.8 >= at:
                al = min(1, (k - 0.8 - at) / 0.7); w = d.textlength(s, font=F['card'])
                d.text(((W - w) / 2, y), s, font=F['card'], fill=tuple(int(c * al) for c in (240, 232, 216)))
            y += 56 if s else 30
    return np.asarray(im)


def setup_visuals(notes, insts):
    G['figs'] = [figure(nt[2], harm_amps(insts[q], hz(nt[2]), FC[nt[3]])) for q, nt in enumerate(notes)]


def job(args):
    f0, f1, path = args
    world = World(); SC.BUF = None
    world.step_to(f0 - 1)
    for f in range(max(0, f0 - 12), f0):
        SC.screen(G['scope'], f)
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', path], stdin=subprocess.PIPE) if path else None
    out = []
    for f in range(f0, f1):
        fr = frame(world, f)
        if p:
            p.stdin.write(fr.tobytes())
        else:
            out.append(fr)
    if p:
        p.stdin.close(); p.wait(); open(path + '.done', 'w').close()
    return out


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--audio-only', action='store_true'); ap.add_argument('--frames'); ap.add_argument('--jobs', type=int, default=4)
    a = ap.parse_args(); os.makedirs(OUT, exist_ok=True)
    notes, insts, end, total = build()
    print('notes', len(notes), 'end', round(end, 1), 'total', round(total, 1), flush=True)
    wav = f'{OUT}/one-plate.wav'
    if a.audio_only or not os.path.exists(f'{OUT}/dry.npy'):
        dry, mix = render_audio(notes, insts, total)
        np.save(f'{OUT}/dry.npy', dry.astype(np.float32))
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f64le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'pcm_s24le', wav],
                       input=mix.astype(np.float64).tobytes(), check=True)
        np.save(f'{OUT}/ink.npy', stave_cqt(mix))
        print('LUFS', round(lufs(mix), 2), flush=True)
    if a.audio_only:
        return
    PG.P0, PG.P1 = -14.5, 19.5
    G['dry'] = np.load(f'{OUT}/dry.npy'); G['ink'] = np.load(f'{OUT}/ink.npy')
    # the scope's gain knob, turned for you: the dry pickups over their slow-moving level (a display gain, nothing added)
    env = maximum_filter1d(np.abs(G['dry']).max(1), int(0.05 * SR)); al = np.exp(-1 / (0.4 * SR))
    env = signal.lfilter([1 - al], [1, -al], env) + 0.02
    G['scope'] = np.clip(G['dry'] / env[:, None] * 0.55, -1, 1).astype(np.float32)
    setup_visuals(notes, insts)
    if a.frames:
        ims = []
        for x in a.frames.split(','):
            f = int(float(x) * FPS); ims.append(Image.fromarray(job((f, f + 1, None))[0]).resize((360, 640)))
        sh = Image.new('RGB', (360 * len(ims), 640))
        for k, im in enumerate(ims):
            sh.paste(im, (360 * k, 0))
        sh.save(f'{OUT}/sheet.png'); print('sheet'); return
    nf = int(np.ceil(total * FPS)); cuts = np.linspace(0, nf, int(np.ceil(nf / 300)) + 1).astype(int)
    jobs = [(cuts[c], cuts[c + 1], f'{OUT}/part-{c:02d}.mp4') for c in range(len(cuts) - 1) if not os.path.exists(f'{OUT}/part-{c:02d}.mp4.done')]
    jobs.sort(key=lambda j: -j[0])
    with MPool(a.jobs) as pool:
        for _ in pool.imap_unordered(job, jobs):
            pass
    parts = sorted(x for x in os.listdir(OUT) if x.startswith('part-') and x.endswith('.mp4'))
    with open(f'{OUT}/parts.txt', 'w') as fh:
        for x in parts:
            fh.write(f"file '{x}'\n")
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', f'{OUT}/parts.txt', '-i', wav, '-map', '0:v', '-map', '1:a',
                    '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-shortest', f'{OUT}/one-plate.mp4'], check=True)
    print('done')


if __name__ == '__main__':
    main()
