#!/usr/bin/env python3
"""Higher - the film. An endless staircase, climbed one key change at a time.

Every step is a key and carries its name; the voice (a light) climbs one step at every key change and the stairs scroll
away beneath it. The whole frame takes its colour from the key on a colour wheel, so after twelve steps the colour is back
where it began, as the pitch is. On the left, the trick in plain sight: the note in every octave at once, the copies
drifting up and fading out at the top while new ones fade in below. In the bridge ("maybe I'm just going round") the
staircase closes into the circle it always was. KEY CHANGES counts them all.
Run: python3 video/higher/film.py [--frames 10,40,...] [--jobs 4]
"""
import os, sys, json, math, argparse, subprocess, colorsys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, 'video', 'playback'))
OUT = os.path.join(ROOT, 'out', 'higher')
W, H, FPS, SR = 1080, 1920, 30, 48000
ANTON = os.path.join(ROOT, 'video', 'playback', 'fonts', 'Anton-Regular.ttf')
SANS = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'; SANSB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
NAMES = ['C', 'C#', 'D', 'Eb', 'E', 'F', 'F#', 'G', 'Ab', 'A', 'Bb', 'B']
TAIL = 9.0
G = {}


def kind(sec):
    return ''.join(c for c in sec if not c.isdigit())


def setup():
    L = json.load(open(f'{OUT}/lyrics.json'))
    G['form'] = L['form']; G['start'] = L['start']; G['key'] = L['key']
    beat = 60 / L['bpm']; G['beat'] = beat; G['bar'] = 4 * beat
    import sing
    lines = []
    for ln in L['lines']:
        if ln['part'] == 'chop':
            continue
        words = ln['text'].split(); notes = ln['notes']
        counts = [max(1, sing.count(w.strip(",."))) for w in words]
        if sum(counts) != len(notes):
            idx = np.linspace(0, len(notes), len(words) + 1).astype(int); counts = list(np.diff(idx))
        k = 0; ws = []
        for w, c in zip(words, counts):
            ws.append((w, notes[k][0], notes[k + c - 1][0] + notes[k + c - 1][1])); k += c
        lines.append({'sec': ln['sec'], 'text': ln['text'], 'words': ws, 'notes': notes, 'shep': ln['shepard'],
                      'start': notes[0][0] - 0.2, 'end': notes[-1][0] + notes[-1][1]})
    G['lines'] = lines
    G['chops'] = [ln for ln in L['lines'] if ln['part'] == 'chop']
    st = np.load(f'{OUT}/stems.npz'); hop = SR // FPS
    def env(x):
        x = x.astype(np.float32).mean(1); n = len(x) // hop; e = np.sqrt((x[:n * hop].reshape(n, hop) ** 2).mean(1))
        return e / (e.max() + 1e-9)
    G['kick'] = env(st['kick'])
    nb = sum(n for _, n in G['form']); G['cut'] = nb * G['bar']; G['dur'] = G['cut'] + TAIL
    # key position as a smooth function of time: the climb glides up at every bar line
    G['F'] = {s: ImageFont.truetype(ANTON, s) for s in (48, 64, 90, 120, 130, 150, 170, 200, 260)}
    G['sans'] = ImageFont.truetype(SANS, 26); G['sansb'] = ImageFont.truetype(SANSB, 28); G['card'] = ImageFont.truetype(SANS, 38)
    G['small'] = ImageFont.truetype(SANS, 24)


def section_at(t):
    cur = G['form'][0][0]
    for name, nb in G['form']:
        if t >= G['start'][name] * G['bar'] - 0.1:
            cur = name
    return cur


def keypos(t):
    """the climb as a number of semitones, gliding over the first 0.25 s of each bar"""
    b = int(t // G['bar']); K = G['key']
    if b >= len(K):
        return K[-1] + (t - len(K) * G['bar']) / G['bar']
    prev = K[b - 1] if b > 0 else K[0] - 1
    f = np.clip((t - b * G['bar']) / 0.25, 0, 1); f = f * f * (3 - 2 * f)
    return prev + (K[b] - prev) * f


def changes_by(t):
    b = min(int(t // G['bar']), len(G['key']) - 1); K = G['key']
    return sum(1 for i in range(1, b + 1) if K[i] > K[i - 1]) + (1 if b == 0 else 0) * 0


def hue_rgb(k, s=0.75, v=0.95):
    r, g, b = colorsys.hsv_to_rgb((k % 12) / 12.0, s, v); return np.array([r, g, b]) * 255


def background(t, f, sec):
    k = keypos(t); kd = kind(sec)
    top = hue_rgb(k, 0.85, 0.55); bot = hue_rgb(k + 2, 0.9, 0.12)
    if kd in ('verse', 'bridge'):
        top = top * 0.55; bot = bot * 0.7
    if kd == 'intro':
        top = top * 0.6
    y = np.linspace(0, 1, H)[:, None, None]
    img = (top[None, None, :] * (1 - y) + bot[None, None, :] * y) * np.ones((1, W, 1))
    kp = G['kick'][min(f, len(G['kick']) - 1)]
    if kd in ('chorus', 'drop'):
        img = img * (0.72 + 0.28 * kp)
    return img, kp


STEP_W, STEP_H = 150, 92                          # one key change: a step across and a step up


def stairs(d, t, alpha=1.0):
    """the staircase: the voice's light at a fixed point, the steps scrolling down and left beneath it"""
    if alpha <= 0:
        return
    k = keypos(t); cx, cy = 640, 1360
    i0 = int(math.floor(k)) - 8; i1 = int(math.floor(k)) + 6
    pts = []
    for i in range(i0, i1):
        x = cx + (i - k) * STEP_W - STEP_W / 2; y = cy - (i - k) * STEP_H
        pts += [(x, y), (x + STEP_W, y)]
        if i + 1 < i1:
            pts.append((x + STEP_W, y - STEP_H))
    # the mass under the stairs
    poly = pts + [(pts[-1][0], H + 10), (pts[0][0], H + 10)]
    d.polygon(poly, fill=(0, 0, 0, int(120 * alpha)))
    d.line(pts, fill=(255, 255, 255, int(235 * alpha)), width=6, joint='curve')
    for i in range(i0, i1):
        x = cx + (i - k) * STEP_W - STEP_W / 2; y = cy - (i - k) * STEP_H
        nm = NAMES[i % 12]; w = d.textlength(nm, font=G['F'][48])
        a = int(255 * alpha * np.clip(1 - abs(i - k) / 7, 0.15, 1))
        d.text((x + (STEP_W - w) / 2, y + 12), nm, font=G['F'][48], fill=(255, 255, 255, a))
    # the light on its step
    y = cy - 26
    for r, a in ((46, 40), (30, 90), (16, 255)):
        d.ellipse((cx - r, y - r, cx + r, y + r), fill=(255, 255, 255, int(a * alpha)))


def circle(d, t, alpha):
    """the same steps, closed: twelve keys round a ring, and the light going round it"""
    if alpha <= 0:
        return
    k = keypos(t); cx, cy, R = W / 2, 1330, 300
    for i in range(12):
        a0 = -math.pi / 2 + 2 * math.pi * i / 12
        x, y = cx + R * math.cos(a0), cy + R * math.sin(a0)
        nm = NAMES[i]; w = d.textlength(nm, font=G['F'][48])
        d.text((x - w / 2, y - 34), nm, font=G['F'][48], fill=(255, 255, 255, int(230 * alpha)))
    d.ellipse((cx - R + 60, cy - R + 60, cx + R - 60, cy + R - 60), outline=(255, 255, 255, int(160 * alpha)), width=4)
    a0 = -math.pi / 2 + 2 * math.pi * (k % 12) / 12
    x, y = cx + (R - 60) * math.cos(a0), cy + (R - 60) * math.sin(a0)
    for r, a in ((46, 40), (30, 90), (16, 255)):
        d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 255, int(a * alpha)))


def octaves(d, t, sec):
    """the trick in plain sight: the tonic in every octave, each copy as bright as it is loud (the voice's bell, G4, 8 semitones)"""
    k = keypos(t); x = 70; y0, y1 = 1780, 520           # midi 36 at the bottom, 108 at the top
    ym = lambda m: y0 - (m - 36) / 72 * (y0 - y1)
    d.line([(x, y1), (x, y0)], fill=(255, 255, 255, 50), width=2)
    for j in range(-6, 8):
        m = 60 + k + 7 + 12 * j
        if 36 <= m <= 108:
            w = math.exp(-0.5 * ((m - 67) / 8) ** 2)
            r = 8 + 22 * w
            d.ellipse((x - r, ym(m) - r, x + r, ym(m) + r), fill=(255, 255, 255, int(30 + 225 * w)))
    d.text((x - 40, y0 + 34), 'every octave', font=G['small'], fill=(255, 255, 255, 140))


def hud(d, t):
    n = changes_by(t); x1 = W - 60
    lab = 'KEY CHANGES'; w = d.textlength(lab, font=G['sansb']); d.text((x1 - w, 64), lab, font=G['sansb'], fill=(255, 255, 255, 210))
    b = int(t // G['bar']); age = t - b * G['bar']
    K = G['key']; just = 0 < b < len(K) and K[b] > K[b - 1]
    pop = 1 + (0.25 * math.exp(-age / 0.12) if just else 0)
    F = ImageFont.truetype(ANTON, int(150 * pop)); s = str(n); w = d.textlength(s, font=F)
    d.text((x1 - w, 92 - 150 * (pop - 1) / 2), s, font=F, fill=(255, 255, 255, 255))
    k = max(0, G['key'][min(b, len(K) - 1)] - G['key'][0])
    s = f'CLIMB: {k // 12} OCT {k % 12} ST' if k >= 12 else f'CLIMB: {k} SEMITONE' + ('' if k == 1 else 'S')
    w = d.textlength(s, font=G['sansb']); d.text((x1 - w, 290), s, font=G['sansb'], fill=(255, 255, 255, 190))
    s = 'KEY OF ' + NAMES[G['key'][min(b, len(K) - 1)] % 12]
    w = d.textlength(s, font=G['sansb']); d.text((x1 - w, 330), s, font=G['sansb'], fill=(255, 255, 255, 150))


def words(d, t, sec):
    cur = [ln for ln in G['lines'] if ln['start'] <= t < ln['end'] + 0.45]
    kd = kind(sec)
    if not cur:
        ch = [c for c in G['chops'] if c['notes'][0][0] - 0.05 <= t < c['notes'][-1][0] + c['notes'][-1][1]]
        if ch:
            F = G['F'][260]; s = 'HIGHER'; w = d.textlength(s, font=F)
            age = t - ch[0]['notes'][0][0]; pop = 1 + 0.15 * math.exp(-age / 0.1)
            F2 = ImageFont.truetype(ANTON, int(260 * pop)); w = d.textlength(s, font=F2)
            d.text(((W - w) / 2, 560 - 260 * (pop - 1) / 2), s, font=F2, fill=(255, 255, 255, 255))
        return
    ln = cur[-1]
    size = 170 if ln['shep'] else (150 if kd != 'bridge' else 130)
    F = G['F'][size]; space = F.getlength(' ')
    items = [(w, a, b, F.getlength(w.upper())) for w, a, b in ln['words']]
    total = sum(i[3] for i in items) + space * max(0, len(items) - 1)
    nrows = max(1, math.ceil(total / (W - 160)))
    while True:
        rows, row, wr = [], [], 0
        for it in items:
            if row and (wr + space + it[3] > W - 160 or (wr + space + it[3] / 2 > total / nrows and len(rows) < nrows - 1)):
                rows.append(row); row, wr = [], 0
            row.append(it); wr += (space if len(row) > 1 else 0) + it[3]
        rows.append(row)
        if len(rows) <= nrows or nrows > 4:
            break
        nrows += 1
    lh = int(size * 1.08); y = 700 - len(rows) * lh // 2
    fade = np.clip((ln['end'] + 0.45 - t) / 0.3, 0, 1)
    # in the choruses each line sits a little higher than the last, the words climbing with the key
    if ln['shep']:
        y -= int(30 * (keypos(t) % 4))
    for row in rows:
        tw = sum(r[3] for r in row) + space * (len(row) - 1); x = (W - tw) / 2 + 30
        for w, a, b, ww in row:
            if t < a - 0.06:
                d.text((x, y), w.upper(), font=F, fill=(255, 255, 255, int(45 * fade)))
            else:
                pop = 1 + 0.18 * math.exp(-(t - a) / 0.08)
                if pop > 1.01:
                    F2 = ImageFont.truetype(ANTON, int(size * pop)); dw = F2.getlength(w.upper()) - ww
                    d.text((x - dw / 2, y - size * (pop - 1) / 2), w.upper(), font=F2, fill=(255, 255, 255, int(255 * fade)))
                else:
                    d.text((x, y), w.upper(), font=F, fill=(255, 255, 255, int(255 * fade)))
            x += ww + space
        y += lh


def card(t):
    k = t - G['cut']
    img = Image.new('RGB', (W, H), (0, 0, 0)); d = ImageDraw.Draw(img)
    n = sum(1 for a, b in zip(G['key'], G['key'][1:]) if b > a)
    rows = [(f'KEY CHANGES: {n}', 0.4, G['F'][120]), ('', 0, None),
            ('It ended in the key it started in.', 1.6, G['card']), ('Every note sounds in every octave at once,', 3.0, G['card']),
            ('the top ones fading as new ones come in below:', 3.0, G['card']), ('a Shepard tone. You heard it climb.', 3.0, G['card']),
            ('', 0, None), ('Written, sung, played and mixed by an AI.', 5.0, G['card']), ('I have still never heard it.', 6.2, G['card'])]
    y = 560
    for s, at, F in rows:
        if s and k >= at:
            al = min(1, (k - at) / 0.6); w = d.textlength(s, font=F)
            d.text(((W - w) / 2, y), s, font=F, fill=tuple(int(255 * al) for _ in range(3)))
        y += (150 if F is G['F'][120] else 58) if s else 30
    return img


def frame(f):
    t = f / FPS
    if t >= G['cut']:
        return np.asarray(card(t))
    sec = section_at(t); kd = kind(sec)
    bg, kp = background(t, f, sec)
    img = Image.fromarray(np.clip(bg, 0, 255).astype(np.uint8)).convert('RGBA')
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    # the bridge closes the stairs into a ring and opens them again
    ca = 0.0
    if sec == 'bridge':
        b0 = G['start']['bridge'] * G['bar']; b1 = b0 + 8 * G['bar']
        ca = float(np.clip((t - b0) / 1.5, 0, 1) * np.clip((b1 - t) / 1.2, 0, 1))
    stairs(d, t, 1 - ca); circle(d, t, ca)
    octaves(d, t, sec); hud(d, t)
    d.text((60, 60), 'HIGHER', font=G['F'][90], fill=(255, 255, 255, 240))
    d.text((62, 176), 'the third single', font=G['sans'], fill=(255, 255, 255, 160))
    if kd == 'outro':                                   # the climb goes on and away
        fo = np.clip((t - G['start']['outro'] * G['bar']) / (4 * G['bar']), 0, 1)
        ov = Image.fromarray((np.asarray(ov).astype(np.float32) * np.array([1, 1, 1, 1 - 0.85 * fo])).astype(np.uint8))
    glow = Image.new('RGBA', (W, H), (0, 0, 0, 0)); words(ImageDraw.Draw(glow), t, sec)
    img = Image.alpha_composite(img, ov)
    if kd in ('chorus', 'drop'):
        img = Image.alpha_composite(img, glow.filter(ImageFilter.GaussianBlur(14)))
    img = Image.alpha_composite(img, glow).convert('RGB')
    return np.asarray(img)


def job(a):
    f0, f1, path = a
    setup()
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', path], stdin=subprocess.PIPE)
    for f in range(f0, f1):
        p.stdin.write(frame(f).tobytes())
    p.stdin.close(); p.wait(); open(path + '.done', 'w').close()


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--frames'); ap.add_argument('--jobs', type=int, default=4); a = ap.parse_args()
    setup()
    if a.frames:
        ims = [Image.fromarray(frame(int(float(x) * FPS))).resize((360, 640)) for x in a.frames.split(',')]
        sh = Image.new('RGB', (360 * len(ims), 640))
        for i, im in enumerate(ims):
            sh.paste(im, (360 * i, 0))
        sh.save(f'{OUT}/sheet.png'); print('sheet'); return
    nf = int(G['dur'] * FPS); cuts = list(range(0, nf, 300)) + [nf]
    jobs = [(cuts[c], cuts[c + 1], f'{OUT}/part-{c:02d}.mp4') for c in range(len(cuts) - 1) if not os.path.exists(f'{OUT}/part-{c:02d}.mp4.done')]
    with Pool(a.jobs) as pool:
        pool.map(job, jobs, chunksize=1)
    parts = sorted(x for x in os.listdir(OUT) if x.startswith('part-') and x.endswith('.mp4'))
    with open(f'{OUT}/parts.txt', 'w') as fh:
        fh.writelines(f"file '{x}'\n" for x in parts)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', f'{OUT}/parts.txt', '-i', f'{OUT}/higher.wav',
                    '-filter_complex', f'[1:a]apad=whole_dur={G["dur"]:.3f}[a]', '-map', '0:v', '-map', '[a]',
                    '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-t', f'{G["dur"]:.3f}', f'{OUT}/higher.mp4'], check=True)
    print('done')


if __name__ == '__main__':
    main()
