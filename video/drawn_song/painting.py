#!/usr/bin/env python3
"""The Painting You Heard - a song that is a picture, seen whole only when it ends.

The screen is the soundtrack's own spectrogram, STEREO and MIRRORED: the left channel on the left half and the right on the
right, low frequencies at the centre line and high ones at the edges (50 Hz to 6.4 kHz, 77 px an octave). While it plays,
the sound is printed down from a playhead at 200 px a second. When it ends, the camera pulls back and the whole song, 150
seconds, fits the frame as one picture (12.8 px a second, the beginning at the bottom): a figure sitting at the foot of a
tree under a night sky.

  painted by me as shapes, made sound by masking noise (what is painted bright is loud there): the ground (a wash of all
  frequencies), the trunk and its roots (low noise around the centre line), the seated figure's body (breath, left only)
  drawn as tones by me: the figure's head (two tones gliding out and back), its eyes (two pings), a slow melody to the right
  (soft notes, right only), a drone in the trunk, and at the very end two points of light (one low tone, both sides)
  the universe's (the recording of `video/universe_voices.js`, seed 3): the crown (its 12 largest lineages as voices, pitch
  by mean behaviour on D minor pentatonic over four octaves, loudness by population, forking from their parents), the
  stars (its first-computed functions, two a frame at random, further out the deeper they are), and two moons (bell rings)
  at the two moments it opened an input.
Run: python3 video/drawn_song/painting.py out/tree/seed3 [--frames 20,80,160] [--workers 4]
"""
import argparse, json, os, subprocess, sys
import numpy as np
from scipy import signal, ndimage
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, 'out', 'painting')
FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
SR = 48000
W, H, FPS = 1080, 1920, 30
SONG = 150.0
RY = H / SONG                     # reveal: px a second (12.8)
PXS = 200                         # playback: px a second
PLAY_Y = 300
F0, PXO = 50.0, 77.0              # frequency at the centre line; px an octave
HALF = W // 2
REVEAL0 = SONG + 0.8              # the pull-back starts
REVEAL = 7.0                      # and takes
HOLD = 5.0
CARD = 9.0
DUR = REVEAL0 + REVEAL + HOLD + CARD
U0, U1 = 48.0, 140.0              # the universe's stretch of the song
PENTA = [0, 3, 5, 7, 10]


def x_of(f, side):                # side -1 left, +1 right
    return HALF + side * PXO * np.log2(np.maximum(f, 1e-6) / F0)


def f_of(d):                      # distance from the centre line (px) -> Hz
    return F0 * 2 ** (np.asarray(d) / PXO)


def y_of(t):                      # reveal coordinates: the end at the top
    return H - 1 - np.asarray(t) * RY


# ---------------------------------------------------------------- the painted layer (noise), in reveal coordinates
def painted():
    """two greyscale images (left channel, right channel) painted in screen space at the reveal scale"""
    L = Image.new('F', (W, H), 0.0); dl = ImageDraw.Draw(L)
    # the ground: a wash of everything, 0-3.6 s, fading at the high edges
    for y in range(int(y_of(3.6)), H):
        a = np.clip((H - 1 - y) / (0.9 * RY), 0, 1) * np.clip((y - y_of(3.6)) / (1.2 * RY), 0, 1)
        dl.line([(0, y), (W, y)], fill=float(0.55 * a))
    # the trunk and roots: low noise about the centre line, 2-50 s; roots spread wide at the bottom
    for t in np.arange(1.5, 52, 0.05):
        y = y_of(t)
        w = 62 + 70 * np.exp(-(t - 1.5) / 6.0) + 10 * np.sin(t * 0.7)
        top = np.clip((52 - t) / 6, 0, 1) ** 0.7
        w *= np.sqrt(np.clip((53.5 - t) / 6, 0, 1))                       # the top rounds off into the crown
        dl.line([(HALF - w, y), (HALF + w, y)], fill=float(0.36 * top))
    for k, (dx, t1) in enumerate([(-210, 9), (-150, 7), (160, 8), (230, 10), (-260, 6), (270, 6)]):   # root tendrils
        pts = [(HALF + dx * u ** 0.7, y_of(1.5 + (t1 - 1.5) * (1 - u))) for u in np.linspace(0, 1, 30)]
        dl.line(pts, fill=0.42, width=9)
    R = L.copy()
    # the figure, seated on the ground to the left of the tree, facing it (left half only)
    fx = HALF - 250                                              # its body's centre, px
    body = [(fx - 70, y_of(4)), (fx + 60, y_of(4)), (fx + 120, y_of(6)), (fx + 132, y_of(10)), (fx + 60, y_of(11.5)),
            (fx + 40, y_of(13)), (fx + 32, y_of(22)), (fx + 18, y_of(25.5)), (fx - 18, y_of(25.5)), (fx - 40, y_of(22)),
            (fx - 58, y_of(14)), (fx - 76, y_of(8))]
    dl.polygon(body, fill=0.62)
    hx, hy, hr = fx + 8, y_of(29.5), 34                          # head (painted faintly; its rim is tones)
    dl.ellipse((hx - hr, hy - hr, hx + hr, hy + hr), fill=0.22)
    Lm = ndimage.gaussian_filter(np.asarray(L, np.float32), 3)
    Rm = ndimage.gaussian_filter(np.asarray(R, np.float32), 3)
    return Lm, Rm, (hx, hy, hr)


def noise_from_paint(img, side, n):
    """mask a random-phase spectrum by the painting (one half of the screen) and invert"""
    nfft, hop = 4096, 512
    nfr = n // hop + 1
    f = np.fft.rfftfreq(nfft, 1 / SR)
    t = np.arange(nfr) * hop / SR
    x = x_of(f, side)
    ok = (f > F0 * 0.9) & ((x >= 0) & (x < W)) if side < 0 else (f > F0 * 0.9) & (x < W)
    xi = np.clip(np.round(x).astype(int), 0, W - 1)
    yi = np.clip(np.round(y_of(t)).astype(int), 0, H - 1)
    M = img[yi][:, xi].T * ok[:, None]                         # (freq, time)
    M = M * np.where(t < SONG, 1, 0)[None]
    rng = np.random.default_rng(11 + side)
    Z = M * np.exp(2j * np.pi * rng.random(M.shape))
    _, y = signal.istft(Z, SR, nperseg=nfft, noverlap=nfft - hop)
    return y[:n] * 2.2


# ---------------------------------------------------------------- tones
TONES = []   # dict(t0, t1, f(t), a(t), L, R)


def tone(t0, t1, f, a, side=0, harm=((1, 1.0),)):
    gL, gR = {-1: (1.0, 0.0), 1: (0.0, 1.0), 0: (0.71, 0.71)}[side]
    TONES.append(dict(t0=t0, t1=t1, f=f, a=a, L=gL, R=gR, harm=harm))


def env(t, t0, t1, att, rel):
    return np.clip((t - t0) / att, 0, 1) * np.clip((t1 - t) / rel, 0, 1)


def note_at(t0, dur, freq, gain, side, vib=0.0, att=0.08, rel=0.5):
    tone(t0, t0 + dur + rel, lambda t, f0=freq, t0=t0: f0 * 2 ** (vib * np.sin(2 * np.pi * 5 * (t - t0)) / 12),
         lambda t, t0=t0, d=dur: gain * env(t, t0, t0 + d + rel, att, rel), side)


def compose_mine(head):
    hx, hy, hr = head
    # the trunk's drone: D1, A1, D2 rising in and out under the trunk
    for f, g, a0, a1 in ((36.71, 0.10, 1.5, 50), (55.0, 0.07, 6, 50), (73.42, 0.06, 12, 52)):
        tone(a0, a1 + 2, lambda t, f=f: f + 0 * t, lambda t, a0=a0, a1=a1, g=g: g * env(t, a0, a1 + 2, 4.0, 4.0), 0)
    # the head: two tones from its bottom, gliding out to its sides and back to its top (a circle)
    t_bot, t_top = (H - 1 - (hy + hr)) / RY, (H - 1 - (hy - hr)) / RY
    dc = HALF - hx
    for s in (-1, 1):
        def fpath(t, s=s):
            u = np.clip((t - t_bot) / (t_top - t_bot), 0, 1)
            return f_of(dc + s * hr * np.sqrt(np.clip(1 - (2 * u - 1) ** 2, 0, 1)))
        tone(t_bot, t_top + 0.3, fpath, lambda t: 0.07 * env(t, t_bot, t_top + 0.3, 0.3, 0.3), -1)
    # its eyes: two pings, the two points of light
    te = (H - 1 - (hy - 4)) / RY
    for dx in (-11, 11):
        note_at(te, 0.9, float(f_of(dc + dx)), 0.10, -1, att=0.05, rel=0.6)
    # my melody, soft, to the right of the tree (right channel only), 6-46 s
    D3 = 146.83
    mel = [(6, 2, 7), (8.5, 1.5, 5), (10.5, 3, 3), (15, 2, 5), (17.5, 1.5, 7), (19.5, 4, 10), (25, 2, 12), (27.5, 1.5, 10),
           (29.5, 3, 7), (34, 2, 5), (36.5, 2, 3), (39, 5, 0), (45, 1, 7)]
    for t0, d, semi in mel:
        note_at(t0, d, D3 * 2 * 2 ** (semi / 12), 0.05, 1, vib=0.15, att=0.15, rel=0.9)
    # the end: two points of light, one low tone heard on both sides (a mirrored pair at the top)
    note_at(SONG - 5.0, 3.2, 80.0, 0.12, 0, att=0.4, rel=1.2)


def compose_universe(run, events):
    R = [json.loads(l) for l in open(os.path.join(run, 'records.jsonl'))]
    rps = len(R) / (U1 - U0)
    allv = np.concatenate([[x[2] for x in r['lin']] for r in R])
    allw = np.concatenate([[x[1] for x in r['lin']] for r in R]).astype(float)
    o = np.argsort(allv); cw = np.cumsum(allw[o]); cw /= cw[-1]
    NOTES = 23                                                  # four and a half octaves from D2, so the crown grows from the trunk's full width
    def hz(k):
        return 73.42 * 2 ** ((12 * (k // 5) + PENTA[k % 5]) / 12)
    parent = {l: p for r in R for l, p, t, s in r['nl']}
    voiced, tracks = {}, {}
    K = 12
    for i, r in enumerate(R):
        lin = sorted(r['lin'], key=lambda x: -x[1]); tot = sum(x[1] for x in lin) or 1
        kth = lin[K - 1][1] if len(lin) >= K else 0
        keep = set(x[0] for x in lin[:K]) | {x[0] for x in lin[K:] if x[0] in voiced and x[1] >= 0.6 * kth and x[1] >= 3}
        cnt = {x[0]: x for x in lin}
        for l in keep:
            x = cnt[l]
            if x[1] < 2:
                continue
            q = np.interp(x[2], allv[o], cw) * (NOTES - 1)
            cur = voiced.get(l, {}).get('k')
            k = cur if cur is not None and abs(q - cur) < 0.85 else int(round(q))
            if l not in voiced:
                p = parent.get(l, 0)
                f0 = voiced[p]['f'] if p in voiced else (min((v['f'] for v in voiced.values()), key=lambda f: abs(np.log(f / hz(k))))
                                                         if voiced else 90.0)    # the first ones fork out of the trunk's top
                voiced[l] = dict(f=f0, a=0.0); tracks[l] = []
            voiced[l].update(tf=hz(k), ta=np.sqrt(x[1] / tot), k=k)
        for l in voiced:
            if l not in keep or cnt.get(l, (0, 0))[1] < 2:
                voiced[l]['ta'] = 0.0
        for l, v in list(voiced.items()):
            v['f'] = float(np.exp(np.log(v['f']) + (np.log(v.get('tf', v['f'])) - np.log(v['f'])) * (1 - np.exp(-1 / (0.9 * rps)))))
            tau = 0.4 if v['ta'] > v['a'] else 0.8
            v['a'] += (v['ta'] - v['a']) * (1 - np.exp(-1 / (tau * rps)))
            tracks[l].append((U0 + i / rps, v['f'], v['a']))
            if v['ta'] == 0 and v['a'] < 1e-3:
                del voiced[l]
    fade = lambda t: np.clip((U1 + 3 - t) / 6, 0, 1)
    for l, tr in tracks.items():
        if len(tr) < 2:
            continue
        tt = np.array([x[0] for x in tr]); ff = np.array([x[1] for x in tr]); aa = np.array([x[2] for x in tr])
        tone(tt[0], tt[-1], lambda t, tt=tt, ff=ff: np.interp(t, tt, ff), lambda t, tt=tt, aa=aa: 0.17 * np.interp(t, tt, aa) * fade(t), 0)
    # stars: two of each frame's first-computed functions at random; further out the deeper; side from the key
    per = rps / FPS; n_st = 0
    for fi in range(int(len(R) / per)):
        fns = [f for r in R[int(fi * per):int((fi + 1) * per)] for f in r['fn']]
        if not fns:
            continue
        rs = np.random.default_rng(fi)
        for j in rs.choice(len(fns), min(2, len(fns)), replace=False):
            key, z, m = fns[j]
            t = U0 + fi / FPS + rs.random() / FPS
            d = 300 + 225 * np.clip(np.log(z / 5) / np.log(13), 0, 1) + rs.normal(0, 10)
            side = -1 if key & 1 else 1
            note_at(t, 0.05, float(f_of(d)), 0.035 * fade(t), side, att=0.006, rel=0.12)
            n_st += 1
    # moons: when the world opened an input, a bell drawn as a ring (two glides out and back) with a halo partial
    mx = 5; opens = []
    for i, r in enumerate(R):
        for key, z, m in r['fn']:
            if m > mx:
                mx = m; opens.append((U0 + i / rps, m))
    for n_, (t, m) in enumerate(opens):
        rad = 16 + 14 * n_; cx = 455 - 30 * n_
        dur = 2 * rad / RY
        for ratio, g in ((1.0, 0.10), (1.5, 0.035)):
            for s in (-1, 1):
                def fp(tt, t=t, s=s, ratio=ratio, rad=rad, cx=cx, dur=dur):
                    u = np.clip((tt - t) / dur, 0, 1)
                    return f_of(cx + s * rad * np.sqrt(np.clip(1 - (2 * u - 1) ** 2, 0, 1))) * ratio
                tone(t, t + dur + 0.4, fp, lambda tt, t=t, dur=dur, g=g: g * env(tt, t, t + dur + 0.4, 0.02, 0.4), 1)
    events.update(opens=opens, stars=n_st, lineages=len(tracks), records=len(R),
                  new_functions=sum(len(r['fn']) for r in R))


def synth(paint):
    n = int((SONG + 6) * SR)
    Lc = np.zeros(n); Rc = np.zeros(n)
    for T in TONES:
        i0, i1 = max(0, int(T['t0'] * SR)), min(n, int(T['t1'] * SR) + 1)
        if i1 <= i0 + 1:
            continue
        t = np.arange(i0, i1) / SR
        f = T['f'](t) * np.ones_like(t); a = T['a'](t) * np.ones_like(t)
        ph = 2 * np.pi * np.cumsum(f) / SR
        y = np.zeros_like(t)
        for k, g in T['harm']:
            y += g * np.sin(k * ph)
        y *= a
        Lc[i0:i1] += y * T['L']; Rc[i0:i1] += y * T['R']
    Lm, Rm, _ = paint
    Lc += noise_from_paint(Lm, -1, n) * 0.045
    Rc += noise_from_paint(Rm, 1, n) * 0.045
    rng = np.random.default_rng(5)
    m = int(2.6 * SR); tt = np.arange(m) / SR
    out = []
    for ch, d in ((Lc, 0.011), (Rc, 0.017)):
        ir = rng.normal(0, 1, m) * np.exp(-tt / 0.6); ir[:int(d * SR)] = 0; ir /= np.sqrt((ir ** 2).sum())
        out.append(ch + 0.22 * signal.fftconvolve(ch, ir)[:n])
    out = np.stack(out, -1)
    out /= np.abs(out).max() / 0.89
    return out


# ---------------------------------------------------------------- the picture: the stereo spectrogram, mirrored
def spectro_rows(audio):
    """(time rows at PXS a second, W, ) brightness 0..1: left half from the left channel, right from the right"""
    hop = SR // PXS
    xs = np.arange(W)
    d = np.abs(xs - HALF + 0.5)
    fcol = f_of(d)
    halves = []
    for ch, cols in ((0, xs < HALF), (1, xs >= HALF)):
        mono = audio[:, ch]
        acc = None
        for nfft in (8192, 2048):
            f, t, Z = signal.stft(mono, SR, nperseg=nfft, noverlap=nfft - hop, boundary='even', padded=True)
            M = np.abs(Z)
            idx = np.interp(fcol[cols], f, np.arange(len(f)))
            lo = np.floor(idx).astype(int); fr = idx - lo
            S = (M[lo] * (1 - fr)[:, None] + M[np.minimum(lo + 1, len(f) - 1)] * fr[:, None]).T
            b = np.clip((np.log2(fcol[cols]) - np.log2(400)) / 1.0, 0, 1)
            acc = S * (1 - b) if acc is None else acc[:len(S)] + S[:len(acc)] * b
        halves.append(acc)
    n = min(len(halves[0]), len(halves[1]))
    S = np.concatenate([halves[0][:n], halves[1][:n]], 1)
    db = 20 * np.log10(S / S.max() + 1e-9)
    return np.clip((db + 74) / 74, 0, 1) ** 1.15


def colour(x):
    stops = np.array([[0.0, 6, 6, 10], [0.28, 14, 22, 58], [0.5, 40, 70, 150], [0.68, 210, 120, 50], [0.85, 255, 200, 120], [1.0, 255, 250, 235]])
    out = np.zeros(x.shape + (3,), np.float32)
    for c in range(3):
        out[..., c] = np.interp(x, stops[:, 0], stops[:, c + 1])
    return out.astype(np.uint8)


def pyramid(Srows):
    """the song as one picture at several heights (max and mean pooled together, so thin lines and fills both survive)"""
    lv = [Srows]
    while lv[-1].shape[0] > 1200:
        a = lv[-1]; n = a.shape[0] // 2 * 2
        lv.append(0.55 * np.maximum(a[0:n:2], a[1:n:2]) + 0.45 * (a[0:n:2] + a[1:n:2]) / 2)
    return lv


class Film:
    def __init__(self, audio, events):
        S = spectro_rows(audio)
        self.S = S[:int(SONG * PXS)]
        self.IMG = colour(self.S)
        self.lv = pyramid(self.S)
        self.events = events
        self.font = ImageFont.truetype(FONT, 48)
        self.font_s = ImageFont.truetype(FONT, 38)

    def view(self, top_t, scale, top_y):
        """the song drawn with time top_t at screen y top_y, `scale` px a second, older below"""
        frame = np.zeros((H, W), np.float32)
        k = int(np.clip(np.floor(np.log2(PXS / scale)), 0, len(self.lv) - 1))
        src = self.lv[k]; rate = PXS / 2 ** k
        ys = np.arange(H)
        tt = top_t - (ys - top_y) / scale                   # time at each screen row
        r = np.round(tt * rate).astype(int)
        ok = (ys >= top_y) & (tt >= 0) & (r < len(src)) & (r >= 0)
        frame[ok] = src[r[ok]]
        return frame

    def render(self, f):
        t = f / FPS
        if t < REVEAL0:
            now = min(t, SONG)
            fr = self.view(now, PXS, PLAY_Y)
            img = colour(fr)
            img[PLAY_Y - 1:PLAY_Y + 1] = np.maximum(img[PLAY_Y - 1:PLAY_Y + 1], 40)
        else:
            a = np.clip((t - REVEAL0) / REVEAL, 0, 1); a = a * a * (3 - 2 * a)
            scale = float(np.exp(np.log(PXS) + (np.log(RY) - np.log(PXS)) * a))
            top_y = PLAY_Y * (1 - a)
            fr = self.view(SONG, scale, top_y)
            img = colour(fr)
        img = Image.fromarray(img)
        if t >= REVEAL0 + REVEAL + HOLD:
            tc = t - (REVEAL0 + REVEAL + HOLD)
            k = min(1, tc / 1.0)
            img = Image.fromarray((np.asarray(img).astype(np.float32) * (1 - 0.7 * k)).astype(np.uint8))
            d = ImageDraw.Draw(img)
            lines = [('This picture is the sound', 0.3, self.font), ('you just heard.', 0.3, self.font), ('', 0, None),
                     ('The tree is a real universe,', 1.8, self.font_s), ('growing. The stars, its new ideas.', 1.8, self.font_s),
                     ('The moons, the two times', 3.2, self.font_s), ('it opened.', 3.2, self.font_s), ('', 0, None),
                     ('I painted the rest.', 4.8, self.font), ('I have never heard it.', 6.0, self.font)]
            y = 640
            for s, at, fnt in lines:
                if s and tc >= at:
                    al = min(1, (tc - at) / 0.6)
                    w = d.textlength(s, font=fnt)
                    d.text(((W - w) / 2, y), s, font=fnt, fill=tuple(int(c * al) for c in (255, 236, 205)))
                y += 66 if s else 34
        return np.asarray(img)


def worker(f0, f1, path, film):
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'medium', '-crf', '15', '-pix_fmt', 'yuv420p', path], stdin=subprocess.PIPE)
    for f in range(f0, f1):
        p.stdin.write(film.render(f).tobytes())
    p.stdin.close(); p.wait()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('run'); ap.add_argument('--workers', type=int, default=4); ap.add_argument('--frames')
    ap.add_argument('--reveal-png', action='store_true')
    a = ap.parse_args()
    os.makedirs(OUT, exist_ok=True)
    paint = painted()
    events = {}
    compose_mine(paint[2]); compose_universe(a.run, events)
    audio = synth(paint)
    wav = f'{OUT}/the-painting-you-heard.wav'
    full = np.zeros((int(DUR * SR), 2), np.float32); full[:len(audio)] = audio[:len(full)]
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', wav], input=full.tobytes(), check=True)
    film = Film(audio, events)
    print(json.dumps(events), f'duration {DUR:.1f}s')
    Image.fromarray(colour(film.view(SONG, RY, 0))).save(f'{OUT}/reveal.png')
    if a.reveal_png:
        return
    if a.frames:
        ims = [Image.fromarray(film.render(int(float(x) * FPS))).resize((360, 640)) for x in a.frames.split(',')]
        sh = Image.new('RGB', (360 * len(ims), 640))
        for k, im in enumerate(ims):
            sh.paste(im, (360 * k, 0))
        sh.save(f'{OUT}/sheet.png')
        return
    from multiprocessing import Process
    NF = int(DUR * FPS)
    cuts = np.linspace(0, NF, a.workers + 1).astype(int)
    parts = [f'{OUT}/part{i}.mp4' for i in range(a.workers)]
    ps = [Process(target=worker, args=(cuts[i], cuts[i + 1], parts[i], film)) for i in range(a.workers)]
    [p.start() for p in ps]; [p.join() for p in ps]
    with open(f'{OUT}/parts.txt', 'w') as fh:
        fh.writelines(f"file '{p}'\n" for p in parts)
    silent = f'{OUT}/the-painting-you-heard-silent.mp4'
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', f'{OUT}/parts.txt', '-c', 'copy', silent], check=True)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', silent, '-i', wav, '-c:v', 'copy', '-af',
                    'volume=9dB,alimiter=limit=0.79:attack=3:release=60:level=false', '-c:a', 'aac', '-b:a', '256k', '-shortest',
                    f'{OUT}/the-painting-you-heard.mp4'], check=True)
    print('done')


if __name__ == '__main__':
    main()
