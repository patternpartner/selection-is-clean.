#!/usr/bin/env python3
"""Sand - a sand orchestra. One score makes both the music and the picture.

The music: A minor, 112 bpm, 56 bars (two minutes). A plucked arpeggio (Karplus-Strong), a bass, a pad and chord stabs (detuned
saws through a low-pass), an FM lead with the hook, and drums (a falling-sine kick, a noise snare, hats), the pad and bass
ducked by the kick. Intro, verse, build, chorus, breakdown, last chorus, outro.
The picture: each instrument has a square plate of simulated sand. A note sets its plate vibrating in a Chladni mode (higher
notes, more intricate modes); grains are kicked about in proportion to how much the plate moves where they lie, so they leave
the moving parts and collect on the NODAL LINES, where it is still. Chords are their modes added together. The drums' plate
jumps on the kick and scatters on the snare.
Run: python3 video/sand/sand.py [--frames 10,40,70] [--workers 4] [--audio-only]
"""
import argparse, os, subprocess
import numpy as np
from scipy import signal
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, 'out', 'sand')
FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
SR = 48000
BPM = 112; BEAT = 60 / BPM; BAR = 4 * BEAT
NBARS = 56
SONG = NBARS * BAR
CARD = 7.0
DUR = SONG + CARD
W, H, FPS = 1080, 1920, 30


def mhz(m):
    return 440.0 * 2 ** ((m - 69) / 12)


# ---------------------------------------------------------------- the score
# sections (bars): intro 0-7, verse 8-15, verse+ 16-23, build 24-27, chorus 28-35, breakdown 36-43, last chorus 44-51, outro 52-55
VERSE = ['Am', 'F', 'C', 'G']
CHORUS = ['F', 'G', 'Am', 'C']
CH = {'Am': [57, 60, 64], 'F': [53, 57, 60], 'C': [48, 52, 55], 'G': [55, 59, 62], 'E': [52, 56, 59]}
ROOT_ = {'Am': 45, 'F': 41, 'C': 48, 'G': 43, 'E': 40}


def chord_at(bar):
    if 28 <= bar < 36 or 44 <= bar < 52:
        return CHORUS[bar % 4]
    if 24 <= bar < 28:
        return ['F', 'G', 'E', 'E'][bar - 24]
    return VERSE[bar % 4]


NOTES = {k: [] for k in ('lead', 'arp', 'bass', 'chords', 'drums')}    # (t, dur, midi, vel) ; drums midi: 36 kick 38 snare 42 hat


def add(inst, bar, beat, dur_beats, midi, vel=1.0):
    NOTES[inst].append((bar * BAR + beat * BEAT, dur_beats * BEAT, midi, vel))


HOOK = [[(0, 1, 76), (1, .5, 77), (1.5, .5, 76), (2, 1, 74), (3, 1, 72)],
        [(0, 1.5, 74), (1.5, .5, 76), (2, 1, 74), (3, 1, 71)],
        [(0, 1, 72), (1, 1, 76), (2, 2, 81)],
        [(0, 1, 79), (1, 1, 76), (2, 1, 72), (3, 1, 76)]]
HOOK_END = [(0, 1, 79), (1, .5, 77), (1.5, .5, 76), (2, 2, 69)]
VMEL = [[(0, 2, 69), (2, 1, 72), (3, 1, 76)], [(0, 3, 77), (3, 1, 76)], [(0, 1, 76), (1, 1, 74), (2, 2, 72)], [(0, 3, 71), (3, 1, 74)],
        [(0, 1.5, 76), (1.5, .5, 74), (2, 2, 72)], [(0, 2, 72), (2, 1, 74), (3, 1, 72)], [(0, 1, 67), (1, 1, 72), (2, 2, 76)], [(0, 4, 74)]]

for bar in range(NBARS):
    ch = chord_at(bar); tones = CH[ch]
    # the arpeggio: sixteenths over two octaves (all but the build's last bar and the breakdown's first half)
    if bar < 52 or bar >= 52:
        pat = [0, 1, 2, 3, 2, 1, 0, 1, 2, 3, 2, 1, 0, 2, 1, 3]
        pool = [tones[0] + 12, tones[1] + 12, tones[2] + 12, tones[0] + 24]
        dens = 16 if (bar >= 4 and not (36 <= bar < 40)) else 8
        for s in range(0, 16, 16 // dens):
            v = 0.55 + 0.25 * (s % 4 == 0)
            if bar < 4:
                v *= 0.5 + bar / 8
            if 52 <= bar:
                v *= 1 - (bar - 52) / 5
            add('arp', bar, s / 4, 0.5, pool[pat[s]], v)
    # bass
    if 8 <= bar < 36 or 44 <= bar < 54:
        r = ROOT_[ch]
        if 28 <= bar < 36 or 44 <= bar < 52:
            for b, d, o in ((0, .75, 0), (.75, .75, 0), (1.5, .5, 12), (2, .75, 0), (2.75, .75, 0), (3.5, .5, 7)):
                add('bass', bar, b, d, r + o, 0.9)
        else:
            add('bass', bar, 0, 1.5, r, 0.85); add('bass', bar, 1.5, 0.5, r, 0.6); add('bass', bar, 2, 2, r, 0.8)
    # chords: a pad in the verses and the breakdown, stabs in the choruses
    if 8 <= bar < 28 or 36 <= bar < 44 or 52 <= bar < 54:
        for m in tones:
            add('chords', bar, 0, 4, m + 12, 0.5)
    if 28 <= bar < 36 or 44 <= bar < 52:
        for b in (0.5, 1.5, 2.5, 3.5):
            for m in tones:
                add('chords', bar, b, 0.35, m + 12, 0.75)
    # lead
    if 12 <= bar < 28:
        for b, d, m in VMEL[(bar - 12) % 8]:
            add('lead', bar, b, d * 0.95, m, 0.75)
    if 28 <= bar < 36 or 44 <= bar < 52:
        k = (bar - 28) % 4 if bar < 36 else (bar - 44) % 4
        ph = HOOK_END if (bar in (35, 51)) else HOOK[k]
        for b, d, m in ph:
            add('lead', bar, b, d * 0.92, m + (12 if bar >= 48 else 0) * 0, 1.0)
    if 36 <= bar < 44:
        for b, d, m in VMEL[(bar - 36) % 8]:
            add('lead', bar, b, d * 0.95, m - 12, 0.55)
    # drums
    if 8 <= bar < 24:
        add('drums', bar, 0, .25, 36, 0.8); add('drums', bar, 2, .25, 36, 0.7)
        if bar >= 16:
            add('drums', bar, 1, .25, 38, 0.6); add('drums', bar, 3, .25, 38, 0.6)
        for e in range(8):
            add('drums', bar, e / 2, .1, 42, 0.35 + 0.15 * (e % 2 == 0))
    if 24 <= bar < 28:                       # the build: snare roll, faster each bar
        n = [4, 8, 16, 16][bar - 24]
        for s in range(n):
            add('drums', bar, 4 * s / n, .1, 38, 0.3 + 0.6 * ((bar - 24) * 16 + s * 16 / n) / 64)
    if 28 <= bar < 36 or 44 <= bar < 52:
        for b in range(4):
            add('drums', bar, b, .25, 36, 1.0)
        add('drums', bar, 1, .25, 38, 0.9); add('drums', bar, 3, .25, 38, 0.9)
        for s in range(16):
            add('drums', bar, s / 4, .08, 42, 0.25 + 0.3 * (s % 2 == 1) + 0.15 * (s % 4 == 2))
    if 40 <= bar < 44:                       # the breakdown's return: kick only, getting louder
        add('drums', bar, 0, .25, 36, 0.4 + 0.15 * (bar - 40)); add('drums', bar, 2, .25, 36, 0.4 + 0.15 * (bar - 40))


# ---------------------------------------------------------------- synthesis
rng = np.random.default_rng(1)


def adsr(n, a, d, s, r, dur_n):
    t = np.arange(n)
    e = np.where(t < a, t / max(a, 1), np.where(t < a + d, 1 - (1 - s) * (t - a) / max(d, 1), s))
    rel = np.clip(1 - (t - dur_n) / max(r, 1), 0, 1)
    return np.where(t < dur_n, e, e[min(dur_n, n - 1)] * rel)


def pluck(f, dur, vel):
    N = SR / f; Ni = int(N)
    n = int((dur + 1.2) * SR)
    x = np.zeros(n); burst = rng.uniform(-1, 1, Ni); x[:Ni] = burst - burst.mean()
    g = 0.996 - 0.0006 * (f / 440)
    a = np.zeros(Ni + 2); a[0] = 1; a[Ni] = -g * 0.5; a[Ni + 1] = -g * 0.5
    y = signal.lfilter([1.0], a, x)
    y *= np.clip(1 - (np.arange(n) - (dur + 0.9) * SR) / (0.3 * SR), 0, 1)
    return y * vel * 0.5


def saws(f, n, detune=(-0.07, 0, 0.07)):
    t = np.arange(n) / SR
    y = 0
    for dt in detune:
        ph = (f * 2 ** (dt / 12) * t + rng.random()) % 1
        y = y + (2 * ph - 1)
    return y / len(detune)


def lowpass(y, fc):
    return signal.sosfilt(signal.butter(2, fc, 'lp', fs=SR, output='sos'), y)


def bass(f, dur, vel):
    n = int((dur + 0.3) * SR); t = np.arange(n) / SR
    y = 0.75 * np.sin(2 * np.pi * f * t) + 0.35 * lowpass(saws(f, n, (0,)), 600)
    y = np.tanh(1.6 * y)
    return y * adsr(n, int(0.005 * SR), int(0.15 * SR), 0.7, int(0.08 * SR), int(dur * SR)) * vel * 0.55


def pad(f, dur, vel, stab=False):
    n = int((dur + (0.15 if stab else 1.2)) * SR)
    y = lowpass(saws(f, n), 1400 if stab else 2200)
    e = adsr(n, int((0.004 if stab else 0.5) * SR), int(0.12 * SR), 0.55 if stab else 0.85, int((0.12 if stab else 1.0) * SR), int(dur * SR))
    return y * e * vel * (0.22 if stab else 0.13)


def fm_lead(f, dur, vel):
    n = int((dur + 0.5) * SR); t = np.arange(n) / SR
    vib = 1 + 0.004 * np.sin(2 * np.pi * 5.5 * t) * np.clip((t - 0.25) / 0.3, 0, 1)
    idx = 2.2 * np.exp(-t / 0.25) + 0.6
    ph = 2 * np.pi * np.cumsum(f * vib) / SR
    y = np.sin(ph + idx * np.sin(2 * ph))
    return y * adsr(n, int(0.01 * SR), int(0.2 * SR), 0.75, int(0.35 * SR), int(dur * SR)) * vel * 0.26


def drum(kind, vel):
    if kind == 36:
        n = int(0.45 * SR); t = np.arange(n) / SR
        f = 45 + 90 * np.exp(-t / 0.035)
        y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.18)
        y += 0.3 * rng.normal(0, 1, n) * np.exp(-t / 0.003)
        return np.tanh(1.8 * y) * vel * 0.75
    if kind == 38:
        n = int(0.3 * SR); t = np.arange(n) / SR
        nz = signal.sosfilt(signal.butter(2, [1500, 7000], 'bp', fs=SR, output='sos'), rng.normal(0, 1, n))
        y = 0.7 * nz * np.exp(-t / 0.07) + 0.4 * np.sin(2 * np.pi * 185 * t) * np.exp(-t / 0.05)
        return y * vel * 0.55
    n = int(0.06 * SR); t = np.arange(n) / SR
    nz = signal.sosfilt(signal.butter(2, 8000, 'hp', fs=SR, output='sos'), rng.normal(0, 1, n))
    return nz * np.exp(-t / 0.012) * vel * 0.3


def render_audio():
    n = int(DUR * SR) + SR * 2
    bus = {k: np.zeros(n) for k in NOTES}
    for inst, lst in NOTES.items():
        for t, d, m, v in lst:
            f = mhz(m)
            y = {'arp': lambda: pluck(f, d, v), 'bass': lambda: bass(f, d, v), 'lead': lambda: fm_lead(f, d, v),
                 'chords': lambda: pad(f, d, v, stab=d < 0.6), 'drums': lambda: drum(m, v)}[inst]()
            i = int(t * SR); y = y[:n - i]
            bus[inst][i:i + len(y)] += y
    # the kick ducks the bass, pad and arp
    duck = np.ones(n)
    for t, d, m, v in NOTES['drums']:
        if m == 36:
            i = int(t * SR); k = int(0.3 * SR)
            duck[i:i + k] = np.minimum(duck[i:i + k], 1 - 0.55 * v * np.exp(-np.arange(min(k, n - i)) / (0.09 * SR)))
    for k in ('bass', 'chords', 'arp'):
        bus[k] *= duck
    pans = {'arp': 0.35, 'bass': 0.0, 'lead': -0.1, 'chords': -0.3, 'drums': 0.0}
    L = np.zeros(n); R = np.zeros(n)
    for k, y in bus.items():
        p = pans[k]; L += y * np.sqrt(0.5 * (1 - p)); R += y * np.sqrt(0.5 * (1 + p))
    m = int(2.4 * SR); tt = np.arange(m) / SR
    wet = []
    for ch, dly in ((L, 0.012), (R, 0.019)):
        ir = rng.normal(0, 1, m) * np.exp(-tt / 0.5); ir[:int(dly * SR)] = 0; ir /= np.sqrt((ir ** 2).sum())
        send = ch - bus['drums'] * 0.7 * 0.71 - bus['bass'] * 0.71
        wet.append(signal.fftconvolve(send, ir)[:n])
    out = np.stack([L + 0.28 * wet[0], R + 0.28 * wet[1]], -1)[:int(DUR * SR)]
    out[int((SONG + 2.0) * SR):] *= 0
    fo = int(2.0 * SR); e = int((SONG + 2.0) * SR); out[e - fo:e] *= np.linspace(1, 0, fo)[:, None]
    out = np.tanh(out / np.abs(out).max() * 1.4) / np.tanh(1.4) * 0.89
    return out, bus


# ---------------------------------------------------------------- the plates
MODES = sorted([(n, m) for n in range(1, 14) for m in range(n + 1, 15)], key=lambda p: p[0] ** 2 + p[1] ** 2)
LOW = {'lead': 62, 'arp': 54, 'bass': 36, 'chords': 58}


def mode_of(inst, midi):
    k = int(np.clip(midi - LOW[inst], 0, len(MODES) - 1))
    return MODES[k], (midi % 2)


def Z(x, y, nm, sym):
    n, m = nm
    a = np.cos(n * np.pi * x) * np.cos(m * np.pi * y); b = np.cos(m * np.pi * x) * np.cos(n * np.pi * y)
    return a + b if sym else a - b


class Plate:
    def __init__(self, inst, grains, seed):
        self.inst = inst
        r = np.random.default_rng(seed)
        self.P = r.random((grains, 2))
        self.r = r
        self.notes = sorted(NOTES[inst])

    def active(self, t):
        """(mode, sym, amplitude) of the notes sounding (with a 0.25 s ring after release)"""
        out = []
        for t0, d, m, v in self.notes:
            if t0 > t:
                break
            if t < t0 + d + 0.6:
                age = t - t0
                a = v * min(1, age / 0.01 + 0.0) * (np.exp(-max(0, age - d) / 0.25) if age > d else 1)
                out.append((m, v, a))
        return out

    def step(self, t, dt):
        P = self.P
        if self.inst == 'drums':
            amp = np.zeros(len(P))
            # each kick a low mode, each snare a higher one, cycling, so the plate changes on every beat; hats shiver
            KM = [((1, 2), 1), ((1, 3), 0), ((2, 3), 1), ((1, 4), 0)]
            SM = [((3, 7), 0), ((2, 7), 1), ((4, 7), 0)]
            nk = ns = 0
            for t0, d, m, v in self.notes:
                if t0 > t:
                    break
                if m == 36:
                    nk += 1
                elif m == 38:
                    ns += 1
                age = t - t0
                if age > d + 0.6 or m == 42:
                    continue
                a = v * (np.exp(-max(0, age - d) / 0.25) if age > d else 1)
                if m == 36:
                    nm, sym = KM[(nk - 1) % 4]; amp += a * 1.2 * np.abs(Z(P[:, 0], P[:, 1], nm, sym))
                else:
                    nm, sym = SM[(ns - 1) % 3]; amp += a * 0.9 * np.abs(Z(P[:, 0], P[:, 1], nm, sym))
            amp += 0.03
            amp *= 0 if t >= SONG else 1
        else:
            amp = np.zeros(len(P)); f = np.zeros(len(P))
            for m, v, a in self.active(t):
                nm, sym = mode_of(self.inst, m)
                amp += a * Z(P[:, 0], P[:, 1], nm, sym)
            amp = np.abs(amp)
        sig = 0.035 * amp * np.sqrt(dt * 30)
        P += self.r.normal(0, 1, P.shape) * sig[:, None]
        # reflect at the edges
        P[:] = np.abs(P); P[:] = 1 - np.abs(1 - P)
        np.clip(P, 0, 1, out=P)

    def image(self, size):
        hgram, _, _ = np.histogram2d(self.P[:, 1], self.P[:, 0], bins=size, range=[[0, 1], [0, 1]])
        return hgram


LAYOUT = {'lead': (110, 120, 860), 'arp': (110, 1040, 410), 'chords': (560, 1040, 410), 'bass': (110, 1500, 410), 'drums': (560, 1500, 410)}
NAMES = {'lead': 'LEAD', 'arp': 'ARPEGGIO', 'chords': 'CHORDS', 'bass': 'BASS', 'drums': 'DRUMS'}
GRAINS = {'lead': 60000, 'arp': 22000, 'chords': 22000, 'bass': 22000, 'drums': 22000}


def sand_colour(hg, scale):
    x = np.clip(hg / scale, 0, 1) ** 0.6
    r = 60 + 195 * x; g = 48 + 172 * x ** 1.1; b = 34 + 120 * x ** 1.6
    return np.stack([r, g, b], -1)


def run_sim(f_upto, plates, t_state):
    """advance every plate to frame f_upto (5 sub-steps a frame)"""
    while t_state[0] < f_upto:
        f = t_state[0]
        for s in range(5):
            t = (f + s / 5) / FPS
            for p in plates.values():
                p.step(t, 1 / (5 * FPS))
        t_state[0] += 1


def draw(plates, f, font, font_s):
    t = f / FPS
    img = np.zeros((H, W, 3), np.float32) + np.array([8, 7, 9], np.float32)
    for inst, (x0, y0, sz) in LAYOUT.items():
        p = plates[inst]
        hg = p.image(sz)
        dens = len(p.P) / (sz * sz)
        col = sand_colour(hg, dens * 6)
        # the plate: dark steel with a faint sheen
        yy, xx = np.mgrid[0:sz, 0:sz] / sz
        base = 22 + 16 * np.exp(-((xx - 0.35) ** 2 + (yy - 0.3) ** 2) / 0.15)
        plate = np.stack([base, base, base * 1.08], -1)
        a = np.clip(hg / (dens * 1.2), 0, 1)[..., None]
        img[y0:y0 + sz, x0:x0 + sz] = plate * (1 - a) + col * a
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im)
    for inst, (x0, y0, sz) in LAYOUT.items():
        d.rectangle((x0 - 2, y0 - 2, x0 + sz + 1, y0 + sz + 1), outline=(70, 66, 60), width=2)
        d.text((x0 + 12, y0 + 10), NAMES[inst], font=font_s, fill=(120, 112, 98))
    d.text((110, 40), 'SAND', font=font, fill=(220, 200, 160))
    if t >= SONG + 1.0:
        k = min(1, (t - SONG - 1.0) / 1.2)
        arr = (np.asarray(im).astype(np.float32) * (1 - 0.7 * k)).astype(np.uint8)
        im = Image.fromarray(arr); d = ImageDraw.Draw(im)
        lines = [('Every pattern is a note.', 1.3), ('The sand only rests', 2.5), ('where the plate is still.', 2.5), ('', 0),
                 ('I wrote the music.', 4.0), ('I have never heard it.', 5.0)]
        y = 760
        for s, at in lines:
            if s and t - SONG - 1.0 >= at:
                al = min(1, (t - SONG - 1.0 - at) / 0.6); w = d.textlength(s, font=font)
                d.text(((W - w) / 2, y), s, font=font, fill=tuple(int(c * al) for c in (255, 236, 205)))
            y += 78 if s else 40
    return np.asarray(im)


def worker(f0, f1, path, seed_offset=0):
    """each worker runs the sim from the start (the sim is cheap against drawing) and draws its own frames"""
    plates = {k: Plate(k, GRAINS[k], 7 + i) for i, k in enumerate(LAYOUT)}
    font = ImageFont.truetype(FONT, 54); font_s = ImageFont.truetype(FONT, 26)
    st = [0]
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', path], stdin=subprocess.PIPE) if path else None
    frames = []
    for f in range(f1):
        run_sim(f + 1, plates, st)
        if f >= f0:
            fr = draw(plates, f, font, font_s)
            if p:
                p.stdin.write(fr.tobytes())
            else:
                frames.append(fr)
    if p:
        p.stdin.close(); p.wait()
    return frames


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--workers', type=int, default=4); ap.add_argument('--frames'); ap.add_argument('--audio-only', action='store_true')
    a = ap.parse_args()
    os.makedirs(OUT, exist_ok=True)
    audio, bus = render_audio()
    wav = f'{OUT}/sand.wav'
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', wav], input=audio.astype(np.float32).tobytes(), check=True)
    print({k: len(v) for k, v in NOTES.items()}, f'song {SONG:.1f}s')
    if a.audio_only:
        return
    if a.frames:
        ts = [float(x) for x in a.frames.split(',')]
        ims = []
        plates = {k: Plate(k, GRAINS[k], 7 + i) for i, k in enumerate(LAYOUT)}
        font = ImageFont.truetype(FONT, 54); font_s = ImageFont.truetype(FONT, 26)
        st = [0]
        for t in ts:
            run_sim(int(t * FPS) + 1, plates, st)
            ims.append(Image.fromarray(draw(plates, int(t * FPS), font, font_s)).resize((360, 640)))
        sh = Image.new('RGB', (360 * len(ims), 640))
        for k, im in enumerate(ims):
            sh.paste(im, (360 * k, 0))
        sh.save(f'{OUT}/sheet.png')
        return
    from multiprocessing import Process
    NF = int(DUR * FPS)
    cuts = np.linspace(0, NF, a.workers + 1).astype(int)
    parts = [f'{OUT}/part{i}.mp4' for i in range(a.workers)]
    ps = [Process(target=worker, args=(cuts[i], cuts[i + 1], parts[i])) for i in range(a.workers)]
    [p.start() for p in ps]; [p.join() for p in ps]
    with open(f'{OUT}/parts.txt', 'w') as fh:
        fh.writelines(f"file '{p}'\n" for p in parts)
    silent = f'{OUT}/sand-silent.mp4'
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', f'{OUT}/parts.txt', '-c', 'copy', silent], check=True)
    # sand is nearly pure detail: crf 17 made 885 MB. A master at 8 Mbps and a share copy at 720x1280, 1.6 Mbps, lightly smoothed
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', silent, '-i', wav, '-c:v', 'libx264', '-tune', 'grain', '-b:v', '8M', '-maxrate', '10M',
                    '-bufsize', '16M', '-pix_fmt', 'yuv420p', '-af', 'volume=-1.2dB', '-c:a', 'aac', '-b:a', '256k', '-shortest',
                    f'{OUT}/sand-master.mp4'], check=True)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', f'{OUT}/sand-master.mp4', '-vf', 'scale=720:1280:flags=area,gblur=sigma=0.6',
                    '-c:v', 'libx264', '-preset', 'slow', '-tune', 'grain', '-b:v', '1600k', '-maxrate', '2200k', '-bufsize', '4M',
                    '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', f'{OUT}/sand-share.mp4'], check=True)
    print('done')


if __name__ == '__main__':
    main()
