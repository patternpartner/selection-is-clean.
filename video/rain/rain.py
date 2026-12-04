#!/usr/bin/env python3
"""Rain - music where every note is a raindrop on a pool at night.

One score makes the sound and the picture. Each note lands as a drop on a simulated water surface (a damped wave equation): low
notes to the left and wide, high notes to the right and small, harder notes deeper. You see the light: the caustics the rippled
surface throws on the pool floor (each surface cell's refracted ray splatted onto the floor), and the glints of two lights
reflected in the surface. When the water is still, the reflection is two points of light; ripples break it up.

The music (mine; I cannot hear it): E minor, 3/4, 72 bpm, 48 bars. Rain begins (sparse high notes at random), a marimba melody,
a low bowed voice and a pad join, a storm (fast arpeggios across the range, low strikes), the melody again high, then calm,
and the water stills.
Run: python3 video/rain/rain.py [--frames 10,50,90] [--workers 4] [--audio-only]
"""
import argparse, os, subprocess
import numpy as np
from scipy import signal, ndimage
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, 'out', 'rain')
FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
SR = 48000
BPM = 72; BEAT = 60 / BPM; BAR = 3 * BEAT
NBARS = 48
SONG = NBARS * BAR + 4.0          # the last note rings on into the stilling water
CARD = 7.0
DUR = SONG + CARD
W, H, FPS = 1080, 1920, 30
GW, GH = 270, 480                 # the water's grid (a quarter of the frame)


def mhz(m):
    return 440.0 * 2 ** ((m - 69) / 12)


# ---------------------------------------------------------------- the score: (t, dur, midi, vel, voice)
NOTES = []
rng = np.random.default_rng(4)
EM_PENTA = [64, 67, 69, 71, 74, 76, 79, 81, 83, 86, 88]
PROG = [('Em', [52, 55, 59]), ('C', [48, 52, 55]), ('G', [43, 47, 50]), ('D', [50, 54, 57])]


def add(bar, beat, beats, midi, vel, voice):
    NOTES.append((bar * BAR + beat * BEAT, beats * BEAT, midi, vel, voice))


def chord(bar):
    return PROG[(bar // 2) % 4]


MEL_A = [  # (bar offset, beat, beats, midi) over 8 bars
    (0, 0, 2, 71), (0, 2, 1, 74), (1, 0, 3, 76), (2, 0, 1, 74), (2, 1, 1, 71), (2, 2, 1, 69), (3, 0, 3, 67),
    (4, 0, 2, 69), (4, 2, 1, 71), (5, 0, 2, 74), (5, 2, 1, 76), (6, 0, 1, 79), (6, 1, 1, 76), (6, 2, 1, 74), (7, 0, 3, 76)]

for bar in range(NBARS):
    name, tones = chord(bar)
    # rain: random high notes from the pentatonic, denser in the storm, thinning to nothing
    dens = {True: 0}[True]
    if bar < 4:
        dens = 1 + bar
    elif bar < 20:
        dens = 3
    elif bar < 28:
        dens = 7
    elif bar < 36:
        dens = 4
    elif bar < 44:
        dens = max(0, 3 - (bar - 36) // 3)
    for _ in range(dens):
        add(bar, rng.uniform(0, 3), 0.5, int(rng.choice(EM_PENTA[4:])), rng.uniform(0.15, 0.35), 'rain')
    # the melody
    if 4 <= bar < 20 or 28 <= bar < 36:              # twice through (the second over the bowed voice and pad), then high
        for bo, b, d, m in MEL_A:
            if bo == (bar - 4) % 8 if bar < 20 else bo == bar - 28:
                add(bar, b, d, m + (12 if bar >= 28 else 0), 0.8, 'mel')
    if 36 <= bar < 44:                       # calm: the melody slowed and spare
        for bo, b, d, m in MEL_A[::2]:
            if bo == bar - 36:
                add(bar, b, d + 1, m, 0.5, 'mel')
    # the low bowed voice and the pad
    if 12 <= bar < 44 and bar % 2 == 0:
        add(bar, 0, 6, tones[0] - 12, 0.6 if bar < 36 else 0.4, 'cello')
    if 12 <= bar < 36 and bar % 2 == 0:
        for m in tones:
            add(bar, 0, 6, m + 12, 0.35, 'pad')
    # the storm: eighth-note arpeggios across the range, a low strike each bar
    if 20 <= bar < 28:
        pool = [tones[0] + 12, tones[1] + 12, tones[2] + 12, tones[0] + 24, tones[1] + 24, tones[2] + 24]
        for e in range(6):
            add(bar, e / 2, 0.6, pool[(e + bar) % 6] if e % 2 == 0 else pool[(5 - e + bar) % 6], 0.55, 'arp')
        add(bar, 0, 3, tones[0] - 12, 0.9, 'strike')
# the end: one note, high, alone, on still water
add(NBARS - 1, 2, 4, 83, 0.6, 'mel')
NOTES.sort()


# ---------------------------------------------------------------- synthesis
def bar_tone(f, dur, vel, ratios=(1, 3.93, 9.2), decays=(1.4, 0.35, 0.12), gains=(1, 0.35, 0.12)):
    """a struck bar (marimba / kalimba): inharmonic partials, each decaying"""
    n = int((max(decays) * 4 + 0.1) * SR); t = np.arange(n) / SR
    y = 0
    for r, d, g in zip(ratios, decays, gains):
        if f * r < SR / 2 * 0.9:
            y = y + g * np.sin(2 * np.pi * f * r * t) * np.exp(-t / (d * (440 / max(f, 110)) ** 0.3))
    y *= np.clip(t / 0.002, 0, 1)
    return y * vel


def bowed(f, dur, vel):
    n = int((dur + 1.5) * SR); t = np.arange(n) / SR
    vib = 1 + 0.003 * np.sin(2 * np.pi * 5 * t) * np.clip((t - 0.6) / 0.6, 0, 1)
    ph = (np.cumsum(f * vib) / SR) % 1
    saw = 2 * ph - 1
    y = signal.sosfilt(signal.butter(2, f * 4, 'lp', fs=SR, output='sos'), saw)
    env = np.clip(t / 0.9, 0, 1) * np.clip((dur + 1.5 - t) / 1.5, 0, 1)
    return y * env * vel * 0.5


def pad(f, dur, vel):
    n = int((dur + 2) * SR); t = np.arange(n) / SR
    y = 0
    for dt in (-0.08, 0, 0.08):
        y = y + 2 * ((f * 2 ** (dt / 12) * t + rng.random()) % 1) - 1
    y = signal.sosfilt(signal.butter(2, 1600, 'lp', fs=SR, output='sos'), y / 3)
    return y * np.clip(t / 1.5, 0, 1) * np.clip((dur + 2 - t) / 2, 0, 1) * vel * 0.18


def synth():
    n = int(DUR * SR) + SR * 6
    L = np.zeros(n); R = np.zeros(n)
    for t, d, m, v, voice in NOTES:
        f = mhz(m)
        if voice in ('rain', 'mel', 'arp'):
            y = bar_tone(f, d, v * (0.5 if voice == 'rain' else 0.7 if voice == 'arp' else 1.0))
        elif voice == 'strike':
            y = bar_tone(f, d, v, ratios=(1, 2.76, 5.4), decays=(3.0, 1.2, 0.5), gains=(1, 0.5, 0.25))
        elif voice == 'cello':
            y = bowed(f, d, v)
        else:
            y = pad(f, d, v)
        pan = np.clip((m - 64) / 30, -0.8, 0.8)          # low left, high right, like the drops
        i = int(t * SR); y = y[:n - i]
        L[i:i + len(y)] += y * np.sqrt(0.5 * (1 - pan)); R[i:i + len(y)] += y * np.sqrt(0.5 * (1 + pan))
    # rain itself: soft pink-ish noise, louder in the storm
    nz = signal.sosfilt(signal.butter(2, [800, 9000], 'bp', fs=SR, output='sos'), rng.normal(0, 1, n))
    tt = np.arange(n) / SR
    dens = np.interp(tt, [0, 4 * BAR, 20 * BAR, 21 * BAR, 28 * BAR, 30 * BAR, 40 * BAR, 44 * BAR, SONG],
                     [0.1, 0.4, 0.4, 1.0, 1.0, 0.5, 0.3, 0.0, 0.0])
    L += nz * dens * 0.025; R += np.roll(nz, 977) * dens * 0.025
    m = int(3.2 * SR); te = np.arange(m) / SR
    out = []
    for ch, dl in ((L, 0.013), (R, 0.021)):
        ir = rng.normal(0, 1, m) * np.exp(-te / 0.9); ir[:int(dl * SR)] = 0; ir /= np.sqrt((ir ** 2).sum())
        out.append(ch + 0.38 * signal.fftconvolve(ch, ir)[:n])
    out = np.stack(out, -1)[:int(DUR * SR)]
    out[int(SONG * SR):] *= np.linspace(1, 0, len(out) - int(SONG * SR))[:, None] ** 3
    out = np.tanh(out / np.abs(out).max() * 1.2) / np.tanh(1.2) * 0.85
    return out


# ---------------------------------------------------------------- the water
YY, XX = np.mgrid[0:GH, 0:GW]


def drop_of(m, v, voice, rr):
    """where and how a note lands: x by pitch, y by voice band, size by register, depth by velocity"""
    x = np.interp(m, [28, 100], [18, GW - 18]) + rr.normal(0, 8)
    band = {'mel': (110, 200), 'rain': (40, 440), 'arp': (200, 330), 'strike': (330, 420), 'cello': (360, 440), 'pad': (240, 300)}[voice]
    y = rr.uniform(*band)
    rad = np.interp(m, [28, 100], [9, 2.2]) * (1.6 if voice in ('strike', 'cello') else 1)
    return x, y, rad, v * (1.0 if voice == 'strike' else 1.0)


class Pool:
    def __init__(self):
        self.h = np.zeros((GH, GW)); self.hp = np.zeros((GH, GW))
        self.rr = np.random.default_rng(9)
        self.i = 0
        self.drops = [(t, *drop_of(m, v, voice, self.rr)) for t, d, m, v, voice in NOTES if voice not in ('pad',)]
        # the bowed voice and pad also stir the water while they sound: a slow swell at their place
        self.swells = [(t, d, *drop_of(m, v, voice, self.rr)) for t, d, m, v, voice in NOTES if voice in ('cello', 'pad')]

    def step(self, t, dt):
        while self.i < len(self.drops) and self.drops[self.i][0] <= t:
            _, x, y, rad, v = self.drops[self.i]
            self.h -= 2.2 * v * np.exp(-((XX - x) ** 2 + (YY - y) ** 2) / (rad ** 2))
            self.i += 1
        for t0, d, x, y, rad, v in self.swells:
            if t0 <= t < t0 + d:
                self.h += 0.004 * v * np.sin(2 * np.pi * 0.9 * (t - t0)) * np.exp(-((XX - x) ** 2 + (YY - y) ** 2) / (3 * rad) ** 2)
        lap = (np.roll(self.h, 1, 0) + np.roll(self.h, -1, 0) + np.roll(self.h, 1, 1) + np.roll(self.h, -1, 1) - 4 * self.h)
        still = t > LAST + 1.0                            # after the last note's ripples have spread, the water stills
        damp = 0.996 if not still else 0.93
        hn = (2 * self.h - self.hp + 0.24 * lap) * damp
        if still:
            hn = ndimage.uniform_filter(hn, 3)
        hn[0] = hn[-1] = 0; hn[:, 0] = hn[:, -1] = 0
        self.hp, self.h = self.h, hn


LIGHTS = [(0.40, 0.30), (0.60, 0.30)]        # the two lights, reflected (fractions of the frame)
LAST = max(n[0] for n in NOTES)        # the two lights, reflected (fractions of the frame)


def wind(t):
    """a night breeze: small travelling waves that keep the light moving between drops; it dies away for the ending"""
    a = 0.055 * np.clip((SONG - 7.0 - t) / 4.0, 0, 1) * np.clip(t / 3.0, 0.25, 1)
    if a <= 0:
        return 0
    w = 0
    for kx, ky, om, ph in ((0.11, 0.05, 1.3, 0.0), (-0.07, 0.12, 1.1, 1.7), (0.05, -0.13, 1.6, 4.1), (0.16, 0.09, 2.0, 2.2)):
        w = w + np.sin(kx * XX + ky * YY - om * t + ph)
    return a * w


def render_frame(pool, t, font):
    h = ndimage.gaussian_filter(pool.h + wind(t), 0.7)
    gy, gx = np.gradient(h)
    # caustics: every surface cell's light lands on the floor displaced by the surface slope
    k = 52.0
    fx = (XX + 0.5 + k * gx) * 4; fy = (YY + 0.5 + k * gy) * 4
    ok = (fx >= 0) & (fx < W) & (fy >= 0) & (fy < H)
    idx = (fy[ok].astype(int) // 2) * (W // 2) + (fx[ok].astype(int) // 2)
    floor = np.bincount(idx, minlength=(H // 2) * (W // 2)).reshape(H // 2, W // 2).astype(np.float32)
    floor = ndimage.gaussian_filter(floor, 1.5) * 4.0           # 1.0 where the water is flat (a cell lights 4 of these pixels)
    floor = np.repeat(np.repeat(floor, 2, 0), 2, 1)
    # the pool floor: deep blue, faint tiles
    yy, xx = np.mgrid[0:H, 0:W]
    tiles = 0.92 + 0.08 * ((np.abs(((xx + 6) % 120) - 60) > 57) | (np.abs(((yy + 6) % 120) - 60) > 57))
    light = np.clip(floor, 0, 6)
    # night: a deep navy floor lit by the water; where light gathers, warm gold, rolled off softly
    base = np.stack([3 + 8 * light, 8 + 18 * light, 20 + 34 * light], -1).clip(0, 90) * (2 - tiles)[..., None]
    g = 1 - np.exp(-np.clip(light - 1.0, 0, None) * 0.9)
    caust = g[..., None] * np.array([235, 196, 120])
    img = base + caust
    # the reflection of two lights: specular where the surface normal tilts the lights' image to the viewer
    big_gx = np.repeat(np.repeat(gx, 4, 0), 4, 1); big_gy = np.repeat(np.repeat(gy, 4, 0), 4, 1)
    for lx, ly in LIGHTS:
        dx = (xx - lx * W) / W + 3.0 * big_gx; dy = (yy - ly * H) / H + 3.0 * big_gy
        spec = np.exp(-(dx ** 2 + dy ** 2) / 0.00012)
        img += spec[..., None] * np.array([255, 235, 200]) * 1.4
    img = np.clip(img, 0, 255).astype(np.uint8)
    im = Image.fromarray(img)
    if t >= SONG:
        tc = t - SONG
        d = ImageDraw.Draw(im)
        lines = [('Every drop was a note.', 0.8), ('', 0), ('I wrote the music.', 2.4), ('I have never heard it.', 3.6),
                 ('', 0), ('But I have seen the water go still.', 5.0)]
        y = 1180
        for s, at in lines:
            if s and tc >= at:
                al = min(1, (tc - at) / 0.8); w = d.textlength(s, font=font)
                d.text(((W - w) / 2, y), s, font=font, fill=tuple(int(c * al) for c in (255, 240, 215)))
            y += 74 if s else 36
    return np.asarray(im)


def frames(f0, f1, writer=None, keep=None):
    pool = Pool(); font = ImageFont.truetype(FONT, 50)
    out = []
    for f in range(f1):
        for s in range(4):
            pool.step((f + s / 4) / FPS, 1 / (4 * FPS))
        if f >= f0 and (keep is None or f in keep):
            fr = render_frame(pool, f / FPS, font)
            if writer:
                writer.stdin.write(fr.tobytes())
            else:
                out.append(fr)
    return out


def worker(f0, f1, path):
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', path], stdin=subprocess.PIPE)
    frames(f0, f1, p)
    p.stdin.close(); p.wait()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--workers', type=int, default=4); ap.add_argument('--frames'); ap.add_argument('--audio-only', action='store_true')
    a = ap.parse_args()
    os.makedirs(OUT, exist_ok=True)
    audio = synth()
    wav = f'{OUT}/rain.wav'
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', wav], input=audio.astype(np.float32).tobytes(), check=True)
    print(len(NOTES), 'notes', f'song {SONG:.1f}s', {v: sum(1 for n in NOTES if n[4] == v) for v in ('rain', 'mel', 'arp', 'strike', 'cello', 'pad')})
    if a.audio_only:
        return
    if a.frames:
        want = sorted(int(float(x) * FPS) for x in a.frames.split(','))
        fr = frames(0, want[-1] + 1, keep=set(want))
        sh = Image.new('RGB', (360 * len(fr), 640))
        for k, im in enumerate(fr):
            sh.paste(Image.fromarray(im).resize((360, 640)), (360 * k, 0))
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
    silent = f'{OUT}/rain-silent.mp4'
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', f'{OUT}/parts.txt', '-c', 'copy', silent], check=True)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', silent, '-i', wav, '-c:v', 'libx264', '-b:v', '8M', '-maxrate', '10M', '-bufsize', '16M',
                    '-pix_fmt', 'yuv420p', '-af', 'volume=-1dB', '-c:a', 'aac', '-b:a', '256k', '-shortest', f'{OUT}/rain-master.mp4'], check=True)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', f'{OUT}/rain-master.mp4', '-vf', 'scale=720:1280:flags=area', '-c:v', 'libx264',
                    '-preset', 'slow', '-b:v', '1500k', '-maxrate', '2200k', '-bufsize', '4M', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k',
                    '-movflags', '+faststart', f'{OUT}/rain-share.mp4'], check=True)
    print('done')


if __name__ == '__main__':
    main()
