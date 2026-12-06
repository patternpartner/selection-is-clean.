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
                out.append((bt(b0 + i * aug, beat * aug), d * BEAT * aug, snap(F * h * oct_), voice, vel)); beat += d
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
    rain(0, 6, 0.35, 0.6)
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
            N.append((bt(18 + i, j * 0.5), BEAT, snap(bk * hs[j] * (1 if bk < 13 else 0.5)), 'arp', 0.55 if j % 2 == 0 else 0.4))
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


STEM_DB = {'ping': -17.0, 'bow': -21.0, 'low': -21.5, 'arp': -25.0, 'mallet': -27.0, 'rain': -30.0}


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


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--audio-only', action='store_true'); ap.add_argument('--frames'); ap.add_argument('--jobs', type=int, default=4)
    a = ap.parse_args(); os.makedirs(OUT, exist_ok=True)
    notes, end = score(); total = end + 13.0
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


if __name__ == '__main__':
    main()
