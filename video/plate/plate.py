#!/usr/bin/env python3
"""A Plate Has No Fifth - music for one simulated metal plate, in the plate's own tuning.

THE INSTRUMENT. A thin square plate, simply supported at its edges (Kirchhoff). Its modes are sin(m pi x) sin(n pi y) for m, n >= 1,
ringing at u (m^2 + n^2): every pitch it can make is a harmonic k of one hidden fundamental u, but only the k that are sums of two
squares. So there is no k = 3, 6, 7, 11, 12, 64..., and no two of its pitches are ever an exact fifth (a 3:2 ratio needs an odd power
of 3, and a sum of two squares holds 3 only to an even power). Its harmony is thirds (5/4), thirteenths and seventeenths. A melody
moved anywhere on it lands on the plate's nearest mode, and where the plate has no such mode the tune bends.

THE SOUND is the plate: modal synthesis (the exact solution of the linear plate as a sum of damped modes). Every note is a FORCE at
a point - a bow (a Helmholtz sawtooth, sustained), a short bow stroke that leaves the modes ringing (a ping), a mallet or a raindrop
(a short half-sine pulse) - and the plate's response at two pickups (left ear, right ear) is the sum, over ~1,100 modes, of
phi(force point) phi(pickup) times the mode's damped ring. A bow excites the modes that sit on its harmonics, so each note's timbre is
which multiples of its mode the plate happens to have. Degenerate pairs (m,n)/(n,m) are split a little (as on a real plate), and they
beat.

THE PICTURE is the same modes (built separately, at frame rate): sand shaken by the plate's RMS displacement gathers on what is still;
the light is the surface seen with a slowed strobe; the two-ear circle draws the pickups; the stave strip is the mix's spectrogram.
The tune, the harmony and the form are mine; the scale is the plate's. Run: python3 video/plate/plate.py [--audio-only|--frames ...]
"""
import argparse, os, sys, subprocess, math
for _v in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ.setdefault(_v, '1')        # four workers, one thread each
import numpy as np
from scipy import signal, ndimage
from scipy.ndimage import maximum_filter1d
from PIL import Image, ImageDraw, ImageFont
from multiprocessing import Pool as MPool

HERE = os.path.dirname(os.path.abspath(__file__)); VID = os.path.dirname(HERE); ROOT = os.path.dirname(VID)
for sub in ('score', 'scope'):
    sys.path.insert(0, os.path.join(VID, sub))
import score as PG, scope as SC

OUT = os.path.join(ROOT, 'out', 'plate')
SR = 48000; W, H, FPS = 1080, 1920, 30
U = 6.5                                   # the hidden fundamental (Hz); mode (1,1) rings at 13 Hz
FMAX = 9000.0

# ---------------------------------------------------------------- the plate
def build_modes(seed=11):
    r = np.random.default_rng(seed); out = []
    for m in range(1, 60):
        for n in range(1, 60):
            k = m * m + n * n
            if U * k > FMAX:
                continue
            det = 1 + r.normal(0, 0.0003) + (0.0004 if m > n else -0.0004 if m < n else 0)   # split the (m,n)/(n,m) pair
            f = U * k * det
            out.append((m, n, k, f))
    out.sort(key=lambda x: x[3])
    return out


MODES = build_modes()
MM = np.array([x[0] for x in MODES]); NN = np.array([x[1] for x in MODES]); KK = np.array([x[2] for x in MODES]); FF = np.array([x[3] for x in MODES])
SIG = 2.0 + 2.5e-7 * FF ** 2                       # damping (1/s): low modes ring ~3 s, 4 kHz ~1 s, 8 kHz ~0.4 s
AVAIL = sorted(set(KK.tolist()))
AVSET = set(AVAIL)


def phi(x, y, idx=None):
    m = MM if idx is None else MM[idx]; n = NN if idx is None else NN[idx]
    return 2 * np.sin(m * np.pi * x) * np.sin(n * np.pi * y)


def snap(kf):
    """the plate's nearest mode to a wished-for harmonic number"""
    if kf in AVSET:
        return int(kf)
    return min(AVAIL, key=lambda k: (abs(math.log(k / kf)), k))


BOWS = [(0.23, 0.31), (0.61, 0.17), (0.79, 0.58), (0.41, 0.73), (0.13, 0.86), (0.55, 0.44), (0.88, 0.21), (0.33, 0.52)]
PICK = [(0.19, 0.57), (0.68, 0.12)]                 # left ear, right ear
RS = np.random.default_rng(4)
STRIKES = [tuple(RS.uniform(0.06, 0.94, 2)) for _ in range(14)]
MALLET = (0.47, 0.36)


def target_mode(k, pt):
    """of the modes at harmonic k, the one this force point moves most"""
    idx = np.nonzero(KK == k)[0]
    v = np.abs(phi(pt[0], pt[1], idx))
    return int(idx[np.argmax(v)]), float(v.max())


def best_bow(k):
    best = None
    for b, pt in enumerate(BOWS):
        i, v = target_mode(k, pt)
        if best is None or v > best[2]:
            best = (b, i, v)
    return best


# ---------------------------------------------------------------- the score (mine), in the plate's harmonic numbers
BPM = 72; BEAT = 60 / BPM; BAR = 4 * BEAT; T0 = 0.5
HOME = 5.0                                          # melody harmonics are over u*5 (32.5 Hz)

A = [[(16, 1), (20, .5), (26, .5), (18, 2)], [(20, 1), (26, .5), (29, .5), (32, 2)],
     [(29, 1), (26, .5), (20, .5), (25, 1), (26, 1)], [(20, 3), (16, 1)]]
B = [[(32, 1), (29, .5), (26, .5), (34, 2)], [(32, 1), (26, 1), (20, 2)],
     [(18, 1), (20, .5), (26, .5), (25, 1), (20, 1)], [(16, 4)]]
HA = [10, 8, 18, 10]; HB = [8, 13, 18, 10]           # bass modes (k): C, Ab (4/5), Bb (9/5, up: there is no k=9), Eb+ (13/10)
CHORD = (4, 5, 8, 10, 13)                            # harmonics of the bass the chord takes


WISH = {}


def score():
    N = []                                           # (t, dur, k, voice, vel, point) ; voice: bow, ping, arp, low, mallet, rain
    rng = np.random.default_rng(7)
    def bt(b, beat=0.0):
        return T0 + b * BAR + beat * BEAT
    def mel(b0, bars, F=HOME, vel=1.0, oct_=1.0, voice='ping', aug=1.0):
        out = []
        for i, bar in enumerate(bars):
            beat = 0.0
            for h, d in bar:
                kf = F * h * oct_; out.append((bt(b0 + i * aug, beat * aug), d * BEAT * aug, snap(kf), voice, vel))
                WISH[(round(out[-1][0], 4), voice, out[-1][2])] = kf; beat += d
        return out
    def harmony(b0, basses, pad=0.5, bass=0.8, low=None):
        for i, bk in enumerate(basses):
            t = bt(b0 + i)
            N.append((t, BAR, snap(bk * 2), 'bow', bass))
            for h in CHORD:
                N.append((t, BAR, snap(bk * h), 'bow', pad * (0.8 if h > 8 else 1.0)))
    def rain(b0, nb, p, vel=0.5):
        for k in range(int(nb * 16)):
            if rng.random() < p:
                N.append((bt(b0, k * 0.25) + rng.uniform(0, 0.05), 0.002, 0, 'rain', vel * rng.uniform(0.4, 1.0)))
    # I. the plate is found: rain, then the bow finds its modes one by one (2:4:8:10:13 of u*5)
    rain(0, 6, 0.26, 0.5)
    for i, (k, b) in enumerate([(10, 1.5), (20, 2.5), (40, 3.0), (50, 3.5), (65, 4.0), (80, 4.5)]):
        N.append((bt(b), bt(6.0) - bt(b), k, 'bow', 0.55 if k > 20 else 0.8))
    # II. the theme
    N.extend(mel(6, A)); harmony(6, HA, pad=0.35); rain(6, 4, 0.06)
    N.extend(mel(10, B)); harmony(10, HB, pad=0.35); rain(10, 4, 0.06)
    # III. development: the head (16 20 26) carried up by 13/10 a bar; the plate bends it where it has no mode
    F = HOME
    for i in range(4):
        N.extend(mel(14 + i, [[(16, 1), (20, .5), (26, .5), (16, 1), (20, .5), (26, .5)]], F=F, vel=0.9))
        N.append((bt(14 + i), BAR, snap(2 * F * 1.0), 'bow', 0.8)); N.append((bt(14 + i), BAR, snap(4 * F), 'bow', 0.45))
        F *= 13 / 10
    rain(14, 4, 0.12)
    # the theme inverted (mirrored about h = 20) and slowed, low and bowed, under arpeggios of the plate's chord
    inv = [[(400 / h, d) for h, d in bar] for bar in A[:2]]
    N.extend(mel(18, inv, F=HOME / 2, voice='low', vel=0.9, aug=2.0))
    for i, bk in enumerate([10, 8, 13, 10]):
        N.append((bt(18 + i), BAR, snap(bk * 2), 'bow', 0.75))
        hs = [8, 10, 13, 16, 20, 26, 20, 16]
        for j in range(8):
            N.append((bt(18 + i, j * 0.5), BEAT, snap(bk * hs[j] * (1 if bk < 13 else 0.5)), 'arp', 0.36 if j % 2 == 0 else 0.26))
    rain(18, 4, 0.16)
    # stretto: the theme's head entering every two beats at x1, x5/4, x13/10, x8/5; a mallet on each downbeat
    for i, ratio in enumerate([1, 5 / 4, 13 / 10, 8 / 5, 1, 5 / 4, 13 / 10, 2]):
        N.extend(mel(22 + i * 0.5, [[(16, 1), (20, .5), (26, .5), (18, 1)]], F=HOME * ratio, vel=0.85))
    for i, bk in enumerate([10, 13, 8, 18]):
        N.append((bt(22 + i), BAR, snap(bk * 2), 'bow', 0.8))
        for h in (4, 5, 8):
            N.append((bt(22 + i), BAR, snap(bk * h), 'bow', 0.4))
        N.append((bt(22 + i), 0.003, 0, 'mallet', 0.6 + 0.1 * i))
    rain(22, 4, 0.22)
    # IV. the theme returns, in two octaves, over everything; a mallet on each downbeat
    N.extend(mel(26, A, vel=1.0)); N.extend(mel(26, A, vel=0.6, oct_=2))
    N.extend(mel(30, B, vel=1.0)); N.extend(mel(30, B, vel=0.6, oct_=2))
    harmony(26, HA, pad=0.5); harmony(30, HB, pad=0.5)
    for i in range(8):
        N.append((bt(26 + i), 0.003, 0, 'mallet', 0.9 if i in (0, 4) else 0.6))
        hs = [16, 20, 26, 32, 26, 20, 16, 20]
        bk = (HA + HB)[i]
        for j in range(8):
            N.append((bt(26 + i, j * 0.5), BEAT, snap(bk * hs[j] * (0.5 if bk > 10 else 1)), 'arp', 0.45 if j % 2 == 0 else 0.3))
    rain(26, 8, 0.3)
    # V. coda: the head, slower; then the first mode the bow found, alone, while the sand settles
    N.extend(mel(34, [[(16, 2), (20, 1), (26, 1)], [(18, 4)]], vel=0.8))
    N.append((bt(34), 2 * BAR, 20, 'bow', 0.6)); N.append((bt(34), 2 * BAR, 10, 'bow', 0.7))
    N.append((bt(36), 10.0, 10, 'bow', 0.85))
    rain(34, 3, 0.08, 0.4)
    end = bt(36) + 10.0
    out = []
    for t, d, k, v, vel in N:
        if v in ('rain',):
            pt = STRIKES[int(rng.integers(len(STRIKES)))]; out.append((t, d, 0, v, vel, ('s', STRIKES.index(pt)), -1))
        elif v == 'mallet':
            out.append((t, d, 0, v, vel, ('m', 0), -1))
        else:
            b, i, _ = best_bow(k); out.append((t, d, k, v, vel, ('b', b), i))
    out.sort(key=lambda x: x[0])
    return out, end


# ---------------------------------------------------------------- forces
def saw_force(f, n, vib=0.0, rng=None, jitter=0.0):
    """a bow's Helmholtz force: a band-limited sawtooth (harmonics to FMAX), slight vibrato, slight period jitter"""
    t = np.arange(n) / SR
    fi = f * (1 + vib * np.sin(2 * np.pi * 5.0 * t) * np.clip((t - 0.3) / 0.4, 0, 1))
    if jitter:
        fi = fi * (1 + jitter * signal.lfilter([0.002], [1, -0.998], rng.normal(0, 1, n)))
    ph = 2 * np.pi * np.cumsum(fi) / SR
    y = np.zeros(n)
    for j in range(1, int(FMAX / f) + 1):
        y += np.sin(j * ph) / j
    return y


VOICE_PTS = {}


def forces(notes, total):
    """the force signal at each (voice, point)"""
    n = int(total * SR); rng = np.random.default_rng(9); F = {}
    def get(v, pt):
        if (v, pt) not in F:
            F[(v, pt)] = np.zeros(n)
        return F[(v, pt)]
    for t, d, k, v, vel, pt, mi in notes:
        i0 = int(t * SR)
        if v in ('rain', 'mallet'):
            tau = 0.0006 if v == 'rain' else 0.0025
            m = max(2, int(tau * SR)); pulse = np.sin(np.pi * np.arange(m) / m) * vel
            g = get(v, pt); g[i0:i0 + m] += pulse[:n - i0] * (0.15 if v == 'rain' else 1.0)
            continue
        f = FF[mi]
        if v == 'ping' or v == 'arp':
            m = int(0.045 * SR); tt = np.arange(m) / SR
            env = np.sin(np.pi * tt / 0.045) ** 2
            y = saw_force(f, m, rng=rng) * env * vel * (5.0 if v == 'ping' else 3.5)
        else:
            m = int((d + 0.25) * SR); tt = np.arange(m) / SR
            att = 0.12 if v == 'low' else 0.5
            env = np.clip(tt / att, 0, 1) * np.clip((d + 0.25 - tt) / 0.25, 0, 1)
            y = saw_force(f, m, vib=0.0012 if v == 'low' else 0.0, rng=rng, jitter=0.0004) * env * vel
            y += signal.lfilter([0.05], [1, -0.95], rng.normal(0, 1, m)) * env * vel * 0.08      # bow noise
        g = get(v, pt); y = y[:n - i0]; g[i0:i0 + len(y)] += y
    return F


def point_xy(pt):
    kind, i = pt
    return BOWS[i] if kind == 'b' else STRIKES[i] if kind == 's' else MALLET


def impulse_response(pt, pick, dur):
    """velocity at the pickup for a unit impulse of force at pt: the sum of every mode's damped ring"""
    x, y = point_xy(pt); px, py = pick
    c = phi(x, y) * phi(px, py) * (FF / (FF + 300.0))            # plates radiate low modes weakly
    n = int(dur * SR); h = np.zeros(n, np.float32); t = np.arange(n, dtype=np.float32) / SR
    for j in np.nonzero(np.abs(c) > 1e-4)[0]:
        L = min(n, int(9.0 / SIG[j] * SR))
        h[:L] += (c[j] * np.exp(-SIG[j] * t[:L]) * np.cos(2 * np.pi * FF[j] * t[:L])).astype(np.float32)
    return h


def render_stems(notes, total):
    F = forces(notes, total)
    stems = {}
    irs = {}
    for (v, pt), f in F.items():
        for c, pick in enumerate(PICK):
            key = (pt, c)
            if key not in irs:
                irs[key] = impulse_response(pt, pick, 4.6)
            y = signal.oaconvolve(f, irs[key])[:len(f)]
            st = stems.setdefault(v, np.zeros((len(f), 2))); st[:, c] += y
    return stems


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


STEM_DB = {'ping': -17.0, 'bow': -21.0, 'low': -14.0, 'arp': -25.0, 'mallet': -27.0, 'rain': -30.0}


def mix_stems(stems, total):
    out = np.zeros_like(next(iter(stems.values())))
    gains = {}
    for v, st in stems.items():
        g = 10 ** ((STEM_DB[v] - lufs(st)) / 20); gains[v] = g; out += st * g
    dry = out.copy()
    rng = np.random.default_rng(2); m = int(2.5 * SR); tr = np.arange(m) / SR; wet = []
    for c, dl in ((0, 0.013), (1, 0.021)):
        ir = rng.normal(0, 1, m) * np.exp(-tr / 0.6); ir[:int(dl * SR)] = 0; ir /= np.sqrt((ir ** 2).sum())
        wet.append(out[:, c] + 0.18 * signal.fftconvolve(out[:, c], ir)[:len(out)])
    mix = np.stack(wet, -1)
    fade = int(2.0 * SR); mix[-fade:] *= np.linspace(1, 0, fade)[:, None] ** 2
    for _ in range(2):
        mix = limiter(mix * 10 ** ((-14.5 - lufs(mix)) / 20), 0.89)
    return dry, mix, gains


# ---------------------------------------------------------------- the plate's motion, at frame rate (for the picture)
_FP = None


def _modal_one(i):
    """mode i's complex envelope: the force projected on the mode, through the mode's own resonator, heard at its nominal pitch U*k"""
    g = (_FP[1][i] @ _FP[0]).astype(np.float64)
    a = np.exp((-SIG[i] + 2j * np.pi * FF[i]) / SR)
    y = signal.lfilter([1.0], [1.0, -a], g)
    n = len(g); nf = n // (SR // FPS)
    y = y[:nf * (SR // FPS)] * np.exp(-2j * np.pi * U * KK[i] * np.arange(nf * (SR // FPS)) / SR)
    return (y.reshape(nf, SR // FPS).mean(1) * (1.0 / SR)).astype(np.complex64)


def modal_envelopes(notes, total, jobs=4):
    global _FP
    F = forces(notes, total)
    pts = sorted(set(pt for (_, pt) in F))
    Fp = np.zeros((len(pts), int(total * SR)), np.float32)
    for (v, pt), f in F.items():
        Fp[pts.index(pt)] += f.astype(np.float32)
    del F
    Phi = np.stack([phi(*point_xy(pt)) for pt in pts], 1).astype(np.float32)      # (modes, points)
    _FP = (Fp, Phi)
    with MPool(jobs) as pool:
        Q = pool.map(_modal_one, range(len(MODES)), chunksize=8)
    return np.stack(Q, 1)                                                          # (frames, modes): modal velocity, complex


# ---------------------------------------------------------------- listening without ears
def roughness(x, hop=0.25):
    """Sethares/Plomp-Levelt roughness of each 250 ms frame, from its spectral peaks"""
    n = int(0.25 * SR); out = []
    win = np.hanning(n)
    for i in range(0, len(x) - n, int(hop * SR)):
        S = np.abs(np.fft.rfft(x[i:i + n] * win)); f = np.fft.rfftfreq(n, 1 / SR)
        pk = signal.find_peaks(S, height=S.max() * 0.03)[0]
        pk = pk[np.argsort(S[pk])[-24:]]
        fr, a = f[pk], S[pk] / (S.max() + 1e-12)
        R = 0.0
        for p in range(len(fr)):
            for q in range(p + 1, len(fr)):
                lo, hi = min(fr[p], fr[q]), max(fr[p], fr[q]); s = 0.24 / (0.021 * lo + 19)
                R += a[p] * a[q] * (np.exp(-3.5 * s * (hi - lo)) - np.exp(-5.75 * s * (hi - lo)))
        out.append(R)
    return np.array(out)


# ---------------------------------------------------------------- the picture
SERIF = '/usr/share/fonts/truetype/freefont/FreeSerif.ttf'
SERIFI = '/usr/share/fonts/truetype/freefont/FreeSerifItalic.ttf'
BOLD = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
MONO = '/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'
GR = 240
_xs = (np.arange(GR) + 0.5) / GR
SX = np.sin(np.outer(np.arange(1, 60), np.pi * _xs)).astype(np.float32)        # SX[m-1] = sin(m pi x) on the grid
PX0, PY0, PS = 70, 150, 940
G = {}
SECTIONS = [(0, 'I. the plate is found: rain, then a bow on each of six of its modes'),
            (6, 'II. a theme, in the plate\'s own tuning'),
            (14, 'III. its head, carried up by 13/10 each bar: the plate bends it'),
            (18, 'III. the theme upside down, twice as slow, bowed low'),
            (22, 'III. stretto: the head against itself at 1, 5/4, 13/10, 8/5'),
            (26, 'IV. the theme comes home, in two octaves'),
            (34, 'V. the first mode the bow found')]


def field(coef, idx):
    """sum of c_i phi_i on the grid (complex)"""
    return 2 * (SX[NN[idx] - 1].T * coef) @ SX[MM[idx] - 1]


def accel_rms(qf):
    """RMS acceleration of the surface over one frame: modes at one k beat together (coherent), different k average out"""
    A = qf * FF; e = np.abs(A) ** 2
    idx = np.argsort(e)[::-1][:220]; idx = idx[e[idx] > e[idx[0]] * 1e-5] if e.max() > 0 else idx[:0]
    E = np.zeros((GR, GR), np.float32)
    for k in np.unique(KK[idx]):
        j = idx[KK[idx] == k]
        E += np.abs(field(A[j], j)) ** 2
    return np.sqrt(0.5 * E)


def displacement(qf):
    """the surface seen by a strobe at u = 6.5 Hz: every mode is a harmonic of u, so each stands nearly still and drifts by its own mistuning"""
    D = qf / FF; e = np.abs(D) ** 2
    idx = np.argsort(e)[::-1][:60]
    return np.real(field(D[idx], idx)) if e.max() > 0 else np.zeros((GR, GR), np.float32)


def _pass1(f):
    q = G['Q'][f]
    return accel_rms(q).astype(np.float16), float(np.abs(displacement(q)).max())


class Sand:
    N = 60000
    def __init__(self):
        self.r = np.random.default_rng(8); self.P = self.r.random((self.N, 2)).astype(np.float32); self.f = 0
    def step(self):
        a = G['acc'][self.f].astype(np.float32) / G['ga'][self.f]
        for s in range(5):
            ix = np.clip((self.P[:, 0] * GR).astype(int), 0, GR - 1); iy = np.clip((self.P[:, 1] * GR).astype(int), 0, GR - 1)
            rel = a[iy, ix]
            sig = 0.035 * np.clip(rel - 0.08, 0, 3) / np.sqrt(5)      # a grain is thrown only where the plate's acceleration is high
            self.P += self.r.normal(0, 1, self.P.shape).astype(np.float32) * sig[:, None]
            self.P[:] = np.abs(self.P); self.P[:] = 1 - np.abs(1 - self.P)
            # the rim never moves (simply supported), so every mode leaves sand there: it falls off, and fresh sand is sprinkled from above
            off = (np.minimum(self.P, 1 - self.P).min(1) < 0.012) & (self.r.random(self.N) < 0.25)
            self.P[off] = self.r.random((int(off.sum()), 2)).astype(np.float32)
        self.f += 1


def pass1(jobs):
    """acceleration fields and display gains for every frame; the sand run once, checkpointed every 150 frames"""
    nf = len(G['Q'])
    if not os.path.exists(f'{OUT}/acc.npy'):
        with MPool(jobs) as pool:
            r = pool.map(_pass1, range(nf), chunksize=16)
        np.save(f'{OUT}/acc.npy', np.stack([x[0] for x in r])); np.save(f'{OUT}/dlev.npy', np.array([x[1] for x in r]))
    G['acc'] = np.load(f'{OUT}/acc.npy', mmap_mode='r'); dlev = np.load(f'{OUT}/dlev.npy')
    alev = np.array([float(G['acc'][f].max()) for f in range(nf)])
    # display gains (a knob turned for you): follow a peak at once, let go over two seconds, never below 4% of the loudest
    def gain(lev):
        g = np.zeros(nf); cur = 0.0; fl = 0.04 * lev.max(); rel = np.exp(-1 / (2.0 * FPS))
        for f in range(nf):
            cur = max(lev[f], cur * rel); g[f] = max(cur, fl)
        return g
    G['ga'] = gain(alev); G['gd'] = gain(dlev)
    if not os.path.exists(f'{OUT}/sand.npz'):
        sd = Sand(); ck = {}
        for f in range(nf):
            if f % 150 == 0:
                ck[f'c{f}'] = sd.P.copy(); sd.r = np.random.default_rng(1000 + f)     # the same draws a chunk starting here will use
            sd.step()
        np.savez(f'{OUT}/sand.npz', **ck)
    with np.load(f'{OUT}/sand.npz') as z:
        G['sand'] = {k: z[k] for k in z.files}        # in memory: forked workers must not share one zip handle


def stave_cqt(mix):
    PG.P0, PG.P1 = -15.5, 22.5
    PG.ROWS = int(round((PG.P1 - PG.P0) / PG.DP)) + 1; PG.PR = PG.P1 - np.arange(PG.ROWS) * PG.DP
    y16 = signal.resample_poly(mix.mean(1), 1, 3)
    return PG.ink_rgb(PG.cqt(y16, int(len(y16) / 16000 / PG.DT)))


FONTS = {}
def fonts():
    if not FONTS:
        FONTS.update(title=ImageFont.truetype(SERIF, 56), sub=ImageFont.truetype(SERIFI, 29), small=ImageFont.truetype(BOLD, 21),
                     mono=ImageFont.truetype(MONO, 23), monos=ImageFont.truetype(MONO, 18), card=ImageFont.truetype(SERIF, 34))
    return FONTS


RY0, RH = 1128, 150                       # the ruler of the plate's scale
K0, K1 = 8.0, 400.0
def rx(k):
    return 60 + (math.log(k) - math.log(K0)) / (math.log(K1) - math.log(K0)) * 960
SC_C, SC_R = (175, 1408), 112            # the two-ear circle
ST_Y0, ST_H = 1545, 350
WIN = 7.0


def plate_image(f, sandP):
    q = G['Q'][f]
    h = displacement(q) / G['gd'][f]
    hs = ndimage.gaussian_filter(h, 1.1)
    gy, gx = np.gradient(hs)
    k = 14.0; sc = PS / GR
    WY, WX = np.mgrid[0:GR, 0:GR]
    fx = (WX + 0.5 + k * gx * GR / 40) * sc; fy = (WY + 0.5 + k * gy * GR / 40) * sc
    ok = (fx >= 0) & (fx < PS) & (fy >= 0) & (fy < PS)
    hp = PS // 2
    idx = (fy[ok].astype(int) // 2) * hp + (fx[ok].astype(int) // 2)
    floor = np.bincount(idx, minlength=hp * hp).reshape(hp, hp).astype(np.float32)
    floor = ndimage.gaussian_filter(floor, 1.6) * (hp * hp / (GR * GR))
    floor = np.repeat(np.repeat(floor, 2, 0), 2, 1)
    light = np.clip(floor, 0, 6)
    # the light: a strobe-frozen surface focusing a lamp onto the floor beneath it
    base = np.stack([6 + 10 * light, 8 + 13 * light, 16 + 24 * light], -1).clip(0, 70)
    g = 1 - np.exp(-np.clip(light - 1.0, 0, None) * 0.8)
    img = base + g[..., None] * np.array([150, 170, 215])
    # the sand, warm, on top
    hg, _, _ = np.histogram2d(sandP[:, 1], sandP[:, 0], bins=hp, range=[[0, 1], [0, 1]])
    dens = len(sandP) / hp ** 2
    a = np.clip(hg / (dens * 3.2), 0, 1) ** 1.1
    a = np.repeat(np.repeat(a, 2, 0), 2, 1)[..., None]
    img = img * (1 - 0.88 * a) + np.array([240, 214, 160]) * a
    return np.clip(img, 0, 255).astype(np.uint8)


def sounding(t):
    out = []
    for n in G['notes']:
        t0, d, k, v, vel, pt, mi = n
        if t0 > t:
            break
        if v in ('ping', 'arp', 'rain', 'mallet'):
            if t - t0 < 0.35:
                out.append((n, (1 - (t - t0) / 0.35)))
        elif t - t0 < d + 0.25:
            out.append((n, vel * min(1, (t - t0) / 0.3)))
    return out


def frame(f, sandP):
    t = f / FPS; F = fonts()
    im = Image.new('RGB', (W, H), (6, 7, 11)); d = ImageDraw.Draw(im)
    im.paste(Image.fromarray(plate_image(f, sandP)), (PX0, PY0))
    d.rectangle((PX0 - 3, PY0 - 3, PX0 + PS + 2, PY0 + PS + 2), outline=(70, 74, 88), width=2)
    snd = sounding(t)
    # where the plate is touched: bows (squares), drops and the mallet (rings)
    for b, (bx, by) in enumerate(BOWS):
        e = max([w for n, w in snd if n[5] == ('b', b)] + [0])
        x, y = PX0 + bx * PS, PY0 + by * PS; c = tuple(int(60 + 190 * min(1, e)) for _ in range(1)) * 1
        col = (int(80 + 170 * min(e, 1)), int(70 + 120 * min(e, 1)), int(60 + 50 * min(e, 1)))
        d.rectangle((x - 6, y - 6, x + 6, y + 6), outline=col, width=2)
    for n, w in snd:
        if n[3] in ('rain', 'mallet'):
            x, y = point_xy(n[5]); x, y = PX0 + x * PS, PY0 + y * PS; r = (1 - w) * (26 if n[3] == 'rain' else 70) + 3
            cv = int(230 * w)
            d.ellipse((x - r, y - r, x + r, y + r), outline=(cv // 2, cv, cv), width=2 if n[3] == 'rain' else 3)
    for (px, py), lab in zip(PICK, 'LR'):
        x, y = PX0 + px * PS, PY0 + py * PS
        d.ellipse((x - 7, y - 7, x + 7, y + 7), outline=(140, 220, 180), width=2); d.text((x + 10, y - 12), lab, font=F['small'], fill=(140, 220, 180))
    d.text((PX0, 38), 'A Plate Has No Fifth', font=F['title'], fill=(236, 228, 210))
    sec = [s for b, s in SECTIONS if t >= T0 + b * BAR - 0.3]
    d.text((PX0, 104), sec[-1] if sec else SECTIONS[0][1], font=F['sub'], fill=(150, 146, 138))
    # the ruler: every pitch this plate has, 6.5 Hz x k, k a sum of two squares; gaps are the pitches it has not
    q = G['Q'][f]; acc = np.abs(q * FF) ** 2
    ek = {}
    for j in np.argsort(acc)[::-1][:80]:
        ek[int(KK[j])] = ek.get(int(KK[j]), 0) + acc[j]
    mx = max(ek.values()) if ek and max(ek.values()) > 0 else 1
    d.line([(60, RY0 + 80), (1020, RY0 + 80)], fill=(46, 50, 60), width=1)
    for k in range(int(K0), int(K1) + 1):
        x = rx(k)
        if k in AVSET:
            e = (ek.get(k, 0) / mx) ** 0.5
            col = (int(70 + 185 * e), int(74 + 160 * e), int(84 + 90 * e))
            d.line([(x, RY0 + 80 - 22 - 34 * e), (x, RY0 + 80)], fill=col, width=2 if e > 0.2 else 1)
        elif k < 60:
            d.ellipse((x - 1.5, RY0 + 86, x + 1.5, RY0 + 89), fill=(120, 60, 60))
    for k in (10, 20, 40, 80, 160, 320):
        d.text((rx(k) - 12, RY0 + 92), str(k), font=F['monos'], fill=(110, 110, 110))
    d.text((60, RY0 - 6), 'every pitch it has (6.5 Hz x k, k = m² + n²); red dots: k it has not', font=F['monos'], fill=(120, 118, 112))
    mel = [n for n, w in snd if n[3] in ('ping', 'low')]
    info = None
    if mel:
        n = mel[-1]; k = n[2]; x = rx(k)
        d.polygon([(x - 9, RY0 + 128), (x + 9, RY0 + 128), (x, RY0 + 112)], fill=(255, 214, 150))
        wish = WISH.get((round(n[0], 4), n[3], k))
        k5 = 1.5 * k
        if k5 <= K1:
            x5 = rx(k5); near = snap(k5)
            for yy in range(RY0 + 20, RY0 + 80, 8):
                d.line([(x5, yy), (x5, yy + 4)], fill=(220, 80, 70), width=2)
            d.text((x5 + 6, RY0 + 18), 'a fifth', font=F['monos'], fill=(220, 80, 70))
        info = (n, k, wish)
    # the two ears drawn against each other (the dry pickups)
    sc = SC.screen(G['scope'], f)
    sc = Image.fromarray(sc).resize((2 * SC_R, 2 * SC_R), Image.BILINEAR)
    mask = Image.new('L', (2 * SC_R, 2 * SC_R), 0); ImageDraw.Draw(mask).ellipse((0, 0, 2 * SC_R - 1, 2 * SC_R - 1), fill=255)
    face = Image.fromarray(np.maximum(np.asarray(Image.new('RGB', (2 * SC_R, 2 * SC_R), (8, 16, 13))), np.asarray(sc)))
    im.paste(face, (SC_C[0] - SC_R, SC_C[1] - SC_R), mask)
    d.ellipse((SC_C[0] - SC_R - 3, SC_C[1] - SC_R - 3, SC_C[0] + SC_R + 3, SC_C[1] + SC_R + 3), outline=(40, 70, 58), width=3)
    d.text((SC_C[0] - 64, SC_C[1] - SC_R - 30), 'L across, R up', font=F['monos'], fill=(90, 130, 110))
    # what the newest tune note is, in the plate's terms
    tx, ty = 345, 1318
    if info:
        n, k, wish = info; j = n[6]; m_, n_ = int(MM[j]), int(NN[j])
        d.text((tx, ty), f'mode ({m_},{n_})   k = {m_*m_} + {n_*n_} = {k}', font=F['mono'], fill=(255, 214, 150))
        d.text((tx, ty + 36), f'{FF[j]:7.1f} Hz = 6.5 Hz x {k}', font=F['mono'], fill=(200, 196, 186))
        if wish is not None and abs(1200 * math.log2(k / wish)) > 2:
            cents = 1200 * math.log2(k / wish)
            d.text((tx, ty + 72), f'the tune asked for k = {wish:.1f}', font=F['mono'], fill=(170, 166, 156))
            d.text((tx, ty + 104), f'the plate gave {k}: bent {cents:+.0f} cents', font=F['mono'], fill=(235, 150, 120))
        else:
            d.text((tx, ty + 72), 'the tune asked for exactly this', font=F['mono'], fill=(150, 146, 136))
        k5 = 1.5 * k; near = snap(k5)
        d.text((tx, ty + 140), f'a fifth up: k = {k5:g}, no such mode', font=F['mono'], fill=(220, 80, 70))
        d.text((tx, ty + 172), f'nearest {near}: {1200 * math.log2(near / k5):+.0f} cents', font=F['mono'], fill=(170, 110, 100))
    # the stave strip: the sound's own constant-Q spectrogram, scrolling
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
    d.text((16, ST_Y0 - 28), 'the stave: the sound, written by itself', font=F['small'], fill=(130, 128, 122))
    # the card, over the last mode
    kk = t - (G['end'] - 7.0)
    if kk > 0:
        al0 = min(1, kk / 1.5); arr = np.asarray(im).astype(np.float32)
        arr[:PY0 + PS + 10] *= (1 - 0.8 * al0); arr[PY0 + PS + 10:] *= (1 - 0.9 * al0)
        im = Image.fromarray(arr.astype(np.uint8)); d = ImageDraw.Draw(im)
        lines = [('One plate, simulated: 1,052 ringing modes.', 0.0),
                 ('Every pitch it has is 6.5 Hz times a sum', 0.9), ('of two squares. There is no 3, no 6, no 7,', 0.9),
                 ('so no two of its notes are ever a fifth apart.', 0.9), ('', 0),
                 ('The scale is the plate\'s. The tune, the harmony', 2.6), ('and the form are mine: a theme, carried up', 2.6),
                 ('till it bends, turned upside down, sung against', 2.6), ('itself, and brought home.', 2.6), ('', 0),
                 ('The sound is the plate at two points.', 4.4), ('The sand reads its acceleration, the light', 4.4),
                 ('its shape under a 6.5 Hz strobe.', 4.4), ('', 0),
                 ('I have never heard it.', 6.0)]
        y = 430
        for s_, at in lines:
            if s_ and kk - 0.6 >= at:
                al = min(1, (kk - 0.6 - at) / 0.8); w = d.textlength(s_, font=F['card'])
                d.text(((W - w) / 2, y), s_, font=F['card'], fill=tuple(int(c * al) for c in (240, 232, 216)))
            y += 52 if s_ else 28
    return np.asarray(im)


def job(args):
    f0, f1, path = args
    ck = (f0 // 150) * 150
    sd = Sand(); sd.P = G['sand'][f'c{ck}'].copy(); sd.f = ck
    sd.r = np.random.default_rng(1000 + ck)
    SC.BUF = None
    while sd.f < f0:
        sd.step()
    for f in range(max(0, f0 - 12), f0):
        SC.screen(G['scope'], f)
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', path], stdin=subprocess.PIPE) if path else None
    out = []
    for f in range(f0, f1):
        fr = frame(f, sd.P); sd.step()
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
    notes, end = score(); total = end + 6.0
    print('modes', len(MODES), 'notes', len(notes), 'end', round(end, 1), flush=True)
    bent = [(n[2]) for n in notes if n[3] in ('ping', 'low')]
    print('melody modes used', sorted(set(bent)))
    if a.audio_only or not os.path.exists(f'{OUT}/mix.npy'):
        stems = render_stems(notes, total)
        dry, mix, gains = mix_stems(stems, total)
        np.save(f'{OUT}/dry.npy', dry.astype(np.float32)); np.save(f'{OUT}/mix.npy', mix.astype(np.float32))
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f64le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'pcm_s24le', f'{OUT}/no-fifth.wav'],
                       input=mix.astype(np.float64).tobytes(), check=True)
        for v, st in stems.items():
            print('stem', v, 'LUFS raw', round(lufs(st), 1), 'gain dB', round(20 * np.log10(gains[v]), 1))
        print('LUFS', round(lufs(mix), 2))
    if a.audio_only:
        return
    if not os.path.exists(f'{OUT}/modal.npy'):
        Q = modal_envelopes(notes, total, a.jobs); np.save(f'{OUT}/modal.npy', Q)
        e = (np.abs(Q) ** 2).mean(0)
        for lab, w in (('displacement', 1 / FF), ('velocity', 1 + 0 * FF), ('acceleration', FF)):
            ew = e * w ** 2; top = np.argsort(ew)[::-1][:8]
            print(lab, 'top modes', [(int(MM[j]), int(NN[j]), int(KK[j])) for j in top], 'k<=360 share', round(ew[KK <= 360].sum() / ew.sum(), 3), flush=True)
    G['Q'] = np.load(f'{OUT}/modal.npy'); G['notes'] = notes; G['end'] = end
    pass1(a.jobs)
    if not os.path.exists(f'{OUT}/ink.npy'):
        np.save(f'{OUT}/ink.npy', stave_cqt(np.load(f'{OUT}/mix.npy')))
    PG.P0, PG.P1 = -15.5, 22.5
    PG.ROWS = int(round((PG.P1 - PG.P0) / PG.DP)) + 1; PG.PR = PG.P1 - np.arange(PG.ROWS) * PG.DP
    G['ink'] = np.load(f'{OUT}/ink.npy')
    dry = np.load(f'{OUT}/dry.npy')
    env = maximum_filter1d(np.abs(dry).max(1), int(0.05 * SR)); al = np.exp(-1 / (0.4 * SR))
    env = signal.lfilter([1 - al], [1, -al], env) + 0.02 * np.abs(dry).max()
    G['scope'] = np.clip(dry / env[:, None] * 0.85, -1, 1).astype(np.float32)     # the scope's gain knob, turned for you
    if a.frames:
        ims = []
        for x in a.frames.split(','):
            f = int(float(x) * FPS); ims.append(Image.fromarray(job((f, f + 1, None))[0]).resize((540, 960)))
        sh = Image.new('RGB', (540 * len(ims), 960))
        for k, im in enumerate(ims):
            sh.paste(im, (540 * k, 0))
        sh.save(f'{OUT}/sheet.png'); print('sheet'); return
    nf = len(G['Q']); cuts = list(range(0, nf, 300)) + [nf]
    jobs = [(cuts[c], cuts[c + 1], f'{OUT}/part-{c:02d}.mp4') for c in range(len(cuts) - 1) if not os.path.exists(f'{OUT}/part-{c:02d}.mp4.done')]
    jobs.sort(key=lambda j: -j[0])
    with MPool(a.jobs) as pool:
        for _ in pool.imap_unordered(job, jobs):
            pass
    parts = sorted(x for x in os.listdir(OUT) if x.startswith('part-') and x.endswith('.mp4'))
    with open(f'{OUT}/parts.txt', 'w') as fh:
        for x in parts:
            fh.write(f"file '{x}'\n")
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', f'{OUT}/parts.txt', '-i', f'{OUT}/no-fifth.wav', '-map', '0:v', '-map', '1:a',
                    '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-shortest', f'{OUT}/a-plate-has-no-fifth.mp4'], check=True)
    print('done')


if __name__ == '__main__':
    main()
