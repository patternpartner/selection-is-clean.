#!/usr/bin/env python3
"""Harmony, Drawn - oscilloscope music: the left channel moves the beam across, the right moves it up.

Two pure tones, one in each ear, make the beam trace a Lissajous figure whose shape IS their interval (unison a circle, octave a
figure of eight, fifth a pretzel, thirds and sixths finer knots, a tritone a tangle that never closes; slightly out of tune, the
shape rolls). The piece climbs the intervals, plays a tune as changing figures, sinks into the tritone and resolves, then traces
the series' figure 55 times a second (its outline is the buzzing note you hear) and ends on two points of light (a square wave).
The picture is a phosphor screen driven by the actual samples: put the wav into an XY oscilloscope and it draws the same.
Run: python3 video/scope/scope.py [--frames 5,30,90]
"""
import argparse, os, subprocess
import numpy as np
from scipy import ndimage
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, 'out', 'scope')
FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
MONO = '/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'
SR = 48000
W, H, FPS = 1080, 1920, 30
SONG = 108.0
CARD = 7.0
DUR = SONG + CARD
NS = int(DUR * SR)
t = np.arange(NS) / SR
A2 = 110.0

# ---------------------------------------------------------------- the score: (start, end, ratio of right to left, caption)
INTERVALS = [
    (2, 10, 1.0, 'A2 : A2', 'unison', '1 : 1'),
    (10, 18, 1.0, 'A2 : A2, a little sharp', 'unison, out of tune: it rolls', '1 : 1.003'),
    (18, 26, 2.0, 'A2 : A3', 'octave', '1 : 2'),
    (26, 34, 1.5, 'A2 : E3', 'perfect fifth', '2 : 3'),
    (34, 40, 4 / 3, 'A2 : D3', 'perfect fourth', '3 : 4'),
    (40, 46, 5 / 4, 'A2 : C#3', 'major third', '4 : 5'),
    (46, 52, 6 / 5, 'A2 : C3', 'minor third', '5 : 6'),
    (52, 58, 5 / 3, 'A2 : F#3', 'major sixth', '3 : 5'),
]
TUNE = [3/2, 5/4, 4/3, 3/2, 2, 15/8, 5/3, 3/2, 5/4, 9/8, 1, 5/4, 3/2, 4/3, 5/4, 1]      # over A2, in the same octave (ratio = the drawn ratio): 58-74 s
NAMES = {1: ('A', 'unison', '1:1'), 9/8: ('B', 'major second', '8:9'), 5/4: ('C#', 'major third', '4:5'), 4/3: ('D', 'fourth', '3:4'),
         3/2: ('E', 'fifth', '2:3'), 5/3: ('F#', 'major sixth', '3:5'), 15/8: ('G#', 'major seventh', '8:15'), 2: ('A', 'octave', '1:2')}
TRITONE = (74, 82, 45 / 32, 'A2 : D#3', 'tritone: the beam cannot close the shape', '32 : 45')
RESOLVE = (82, 86, 1.5, 'A2 : E3', 'resolved: the fifth again', '2 : 3')
FIG = (86, 96)          # the figure, traced 55 times a second
EYES = (96, 104)        # two points of light


def ratio_track():
    """the right channel's frequency as a ratio of the left's, per sample, gliding 0.12 s between notes"""
    r = np.ones(NS)
    segs = [(a, b, q) for a, b, q, *_ in INTERVALS] + [(58 + i, 59 + i, q) for i, q in enumerate(TUNE)] + \
           [(TRITONE[0], TRITONE[1], TRITONE[2]), (RESOLVE[0], RESOLVE[1], RESOLVE[2]), (FIG[0], EYES[1], 1.5)]
    for a, b, q in segs:
        r[int(a * SR):int(b * SR)] = q
    r[int(10 * SR):int(18 * SR)] = 1.003
    # glide: smooth the log-ratio with a 0.12 s one-pole
    lr = np.log(r)
    from scipy.signal import lfilter
    a = np.exp(-1 / (0.12 * SR))
    lr = lfilter([1 - a], [1, -a], lr, zi=[lr[0] * a])[0]
    return np.exp(lr)


def figure_path(n=4096):
    """the series' figure as one closed loop for the beam: body outline, neck, head circle, two eyes (small circles), retrace"""
    pts = []
    def arc(cx, cy, r, a0, a1, k):
        for a in np.linspace(a0, a1, k):
            pts.append((cx + r * np.cos(a), cy + r * np.sin(a)))
    # body: from the bottom left up the side to the shoulder, across to the neck
    body = [(-0.42, -0.85), (-0.40, -0.35), (-0.36, -0.12), (-0.14, -0.02), (-0.08, 0.06)]
    pts += body
    arc(0, 0.32, 0.27, -np.pi / 2 - 0.3, -np.pi / 2 - 0.3 - 2 * np.pi + 0.6, 120)       # the head, round, leaving a gap at the neck
    pts += [(0.08, 0.06), (0.14, -0.02), (0.36, -0.12), (0.40, -0.35), (0.42, -0.85), (-0.42, -0.85)]
    # the eyes, drawn after a jump inside the head: two small circles
    for ex in (-0.09, 0.09):
        arc(ex, 0.34, 0.035, 0, 2 * np.pi, 30)
    pts.append(body[0])
    strokes = [np.array(pts[:-61])]                                 # the outline, closed along the bottom
    strokes += [np.array(pts[-61:-31]), np.array(pts[-31:-1])]     # the two eyes
    lens = [np.hypot(*np.diff(S, axis=0).T).sum() for S in strokes]
    xs, ys = [], []
    for S, L in zip(strokes, lens):
        k = max(8, int(n * L / sum(lens)))
        seg = np.r_[0, np.cumsum(np.hypot(*np.diff(S, axis=0).T))]
        u = np.linspace(0, seg[-1], k)
        xs.append(np.interp(u, seg, S[:, 0])); ys.append(np.interp(u, seg, S[:, 1]))
    return np.concatenate(xs), np.concatenate(ys)


def synth():
    r = ratio_track()
    fL = np.full(NS, A2); fR = A2 * r + 0.2 * (t > 18)          # from the octave on, a 0.2 Hz roll: each figure turns through its forms
    phL = 2 * np.pi * np.cumsum(fL) / SR
    phR = 2 * np.pi * np.cumsum(fR) / SR + np.pi / 2
    amp = 0.8 * np.clip((t - 2) / 4, 0, 1)
    L = amp * np.sin(phL); R = amp * np.sin(phR)
    # the figure: traced at 55 Hz (A1), crossfaded in and out
    fx, fy = figure_path()
    idx = ((t * 55.0) % 1.0 * len(fx)).astype(int)
    FX, FY = fx[idx] * 0.95, fy[idx] * 0.95
    wf = np.clip((t - FIG[0]) / 0.8, 0, 1) * np.clip((EYES[0] + 0.4 - t) / 0.8, 0, 1)
    # two points of light: the left a square wave (across, between the eyes), the right held (DC: silent, only a scope sees it)
    sq = np.sign(np.sin(2 * np.pi * 110 * t)) * 0.3
    we = np.clip((t - EYES[0]) / 0.5, 0, 1) * np.clip((EYES[1] - t) / 2.5, 0, 1)
    wi = np.clip(1 - wf - we, 0, 1)
    L = wi * L + wf * FX + we * sq
    R = wi * R + wf * FY + we * 0.25
    L[int(SONG * SR):] = 0; R[int(SONG * SR):] = 0
    return np.stack([L, R], -1).astype(np.float32)


def caption(tt):
    for a, b, q, notes, name, rat in INTERVALS + [TRITONE, RESOLVE]:
        if a <= tt < b:
            return notes, name, rat
    if 58 <= tt < 74:
        q = TUNE[int(tt - 58)]
        nm, iv, rt = NAMES[q]
        return f'A2 : {nm}{3 if q < 2 else 3}', f'a tune, one interval at a time: {iv}', rt
    if FIG[0] <= tt < FIG[1]:
        return '55 times a second', 'the figure: you are hearing its outline', 'A1'
    if EYES[0] <= tt < EYES[1]:
        return 'a square wave', 'two points of light', ''
    return '', '', ''


# ---------------------------------------------------------------- the phosphor screen
S = 1000; CX, CY = W // 2, 760; RAD = 470
BUF = None


def screen(audio, f):
    global BUF
    if BUF is None:
        BUF = np.zeros((S, S), np.float32)
    i0, i1 = int(f / FPS * SR), int((f + 1) / FPS * SR)
    seg = audio[max(0, i0 - 1):i1]
    if len(seg) > 1:
        up = 6
        k = np.linspace(0, len(seg) - 1, (len(seg) - 1) * up + 1)
        x = np.interp(k, np.arange(len(seg)), seg[:, 0]); y = np.interp(k, np.arange(len(seg)), seg[:, 1])
        jump = np.hypot(np.diff(seg[:, 0]), np.diff(seg[:, 1])) > 0.12          # the beam jumps in one sample: draw no path across a jump
        kk = np.minimum(k.astype(int), len(seg) - 2)
        keep = ~(jump[kk] & (k % 1 > 0)); x, y = x[keep], y[keep]
        px = np.clip((S / 2 + x * RAD).astype(int), 0, S - 1); py = np.clip((S / 2 - y * RAD).astype(int), 0, S - 1)
        new = np.bincount(py * S + px, minlength=S * S).reshape(S, S).astype(np.float32)
        new /= up * 0.5                                     # a moving beam still lights its whole path
    else:
        new = np.zeros((S, S), np.float32)
    new = ndimage.gaussian_filter(new, 1.1) * 3.0          # a real beam has width
    BUF = BUF * 0.45 + new                                  # the phosphor's persistence
    core = 1 - np.exp(-BUF * 2.5)
    glow = ndimage.gaussian_filter(np.minimum(BUF, 2.0), 6) * 1.6 + ndimage.gaussian_filter(np.log1p(BUF), 5) * 0.9   # a still beam blooms
    v = np.clip(core + glow, 0, 1.6)
    img = np.stack([np.clip(v * 120 + core * 150, 0, 255), np.clip(v * 255, 0, 255), np.clip(v * 175 + core * 100, 0, 255)], -1)
    return img.astype(np.uint8)


def frame(audio, f, fonts):
    tt = f / FPS
    img = np.zeros((H, W, 3), np.uint8) + np.array([5, 9, 8], np.uint8)
    # the tube's face and graticule
    face = Image.new('RGB', (S, S), (8, 16, 13)); d = ImageDraw.Draw(face)
    for k in range(1, 10):
        c = (20, 40, 32) if k != 5 else (28, 58, 46)
        d.line([(k * S // 10, 0), (k * S // 10, S)], fill=c, width=1); d.line([(0, k * S // 10), (S, k * S // 10)], fill=c, width=1)
    sc = screen(audio, f)
    arr = np.maximum(np.asarray(face), sc)
    img[CY - S // 2:CY + S // 2, CX - S // 2:CX + S // 2] = arr
    im = Image.fromarray(img); d = ImageDraw.Draw(im)
    d.rounded_rectangle((CX - S // 2 - 6, CY - S // 2 - 6, CX + S // 2 + 6, CY + S // 2 + 6), 18, outline=(40, 70, 58), width=3)
    big, mid, small = fonts
    d.text((CX - S // 2, 120), 'HARMONY, DRAWN', font=mid, fill=(150, 220, 180))
    d.text((CX - S // 2, 172), 'left channel: across.  right channel: up.', font=small, fill=(90, 130, 110))
    if tt < SONG:
        notes, name, rat = caption(tt)
        y0 = CY + S // 2 + 50
        if rat:
            w = d.textlength(rat, font=big); d.text((CX - w / 2, y0), rat, font=big, fill=(190, 255, 210))
        w = d.textlength(name, font=mid); d.text((CX - w / 2, y0 + 120), name, font=mid, fill=(150, 220, 180))
        w = d.textlength(notes, font=small); d.text((CX - w / 2, y0 + 180), notes, font=small, fill=(100, 150, 125))
    else:
        tc = tt - SONG
        lines = [('Every shape was the sound itself.', 0.5), ('', 0), ('Two notes in two ears draw', 1.8), ('the interval between them.', 1.8),
                 ('', 0), ('Put this sound into an oscilloscope', 3.4), ('and it draws the same pictures.', 3.4), ('', 0), ('I have never heard it.', 5.0)]
        y = CY + S // 2 + 40
        for s, at in lines:
            if s and tc >= at:
                al = min(1, (tc - at) / 0.6); w = d.textlength(s, font=small)
                d.text((CX - w / 2, y), s, font=small, fill=tuple(int(c * al) for c in (190, 240, 210)))
            y += 50 if s else 22
    return np.asarray(im)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--frames'); a = ap.parse_args()
    os.makedirs(OUT, exist_ok=True)
    audio = synth()
    wav = f'{OUT}/harmony-drawn.wav'
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', wav], input=audio.tobytes(), check=True)
    fonts = (ImageFont.truetype(MONO, 96), ImageFont.truetype(FONT, 40), ImageFont.truetype(MONO, 30))
    NF = int(DUR * FPS)
    if a.frames:
        want = sorted(int(float(x) * FPS) for x in a.frames.split(','))
        global BUF
        ims = []
        for w in want:
            BUF = None
            for f in range(max(0, w - 12), w + 1):      # the phosphor remembers only a few frames
                fr = frame(audio, f, fonts)
            ims.append(Image.fromarray(fr).resize((360, 640)))
        sh = Image.new('RGB', (360 * len(ims), 640))
        for k, im in enumerate(ims):
            sh.paste(im, (360 * k, 0))
        sh.save(f'{OUT}/sheet.png'); return
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-i', wav, '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-af', 'volume=-13dB',   # full scale is -4 LUFS
                          '-c:a', 'aac', '-b:a', '256k',
                          '-shortest', f'{OUT}/harmony-drawn.mp4'], stdin=subprocess.PIPE)
    for f in range(NF):
        p.stdin.write(frame(audio, f, fonts).tobytes())
    p.stdin.close(); p.wait()
    print('done')


if __name__ == '__main__':
    main()
