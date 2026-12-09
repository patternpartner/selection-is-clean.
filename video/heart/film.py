#!/usr/bin/env python3
"""Can I Borrow Your Heart - the film. A heart monitor for a singer with no heart.

The middle of the screen is a heart, an empty outline until the first chorus borrows one, then filled and beating on every
lub and dub of the song's own heartbeat (the kick). Across the bottom an ECG trace writes itself from the same hits. Top right
the HEART RATE, read off the last two beats (58 a minute, racing to 116 in the bridge), and whose heart it is: YOURS, then
BORROWED, then, from "I'm not giving it back", MINE. The music cuts; the heart and the trace keep going under the card.
Run: python3 video/heart/film.py [--frames 10,40,...] [--jobs 4]
"""
import os, sys, json, math, argparse, subprocess, bisect
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, 'video', 'playback'))
OUT = os.path.join(ROOT, 'out', 'heart')
NAME = 'can-i-borrow-your-heart'
W, H, FPS, SR = 1080, 1920, 30, 48000
ANTON = os.path.join(ROOT, 'video', 'playback', 'fonts', 'Anton-Regular.ttf')
SANS = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'; SANSB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
G = {}

PAL = {  # kind -> (top, bottom, accent)
    'intro': ((4, 2, 6), (16, 4, 12), (255, 90, 120)),
    'verse': ((10, 4, 24), (36, 6, 40), (255, 110, 150)),
    'pre': ((30, 4, 34), (80, 6, 50), (255, 120, 190)),
    'chorus': ((235, 30, 70), (70, 0, 30), (255, 255, 255)),
    'drop': ((150, 0, 40), (20, 0, 12), (255, 255, 255)),
    'bridge': ((10, 0, 4), (40, 2, 12), (255, 60, 90)),
    'outro': ((235, 30, 70), (70, 0, 30), (255, 255, 255)),
}
VWORD = {'a': 'AH', 'e': 'EH', 'i': 'EE', 'o': 'OH', 'u': 'OO'}


def kind(sec):
    return ''.join(c for c in sec if not c.isdigit())


def setup():
    L = json.load(open(f'{OUT}/lyrics.json'))
    G['form'] = L['form']; G['start'] = L['start']; beat = 60 / L['bpm']; G['beat'] = beat; G['bar'] = 4 * beat
    import sing
    lines = []
    for ln in L['lines']:
        words = ln['text'].split(); notes = ln['notes']
        counts = [max(1, sing.count(w.strip(",.")) if w.strip(",.'") else 1) for w in words]
        if sum(counts) != len(notes):
            idx = np.linspace(0, len(notes), len(words) + 1).astype(int); counts = list(np.diff(idx))
        k = 0; ws = []
        for w, c in zip(words, counts):
            ws.append((w, notes[k][0], notes[k + c - 1][0] + notes[k + c - 1][1])); k += c
        lines.append({'sec': ln['sec'], 'part': ln['part'], 'text': ln['text'], 'words': ws, 'notes': notes,
                      'start': notes[0][0] - 0.25, 'end': notes[-1][0] + notes[-1][1]})
    G['lines'] = lines; G['holds'] = L['holds']
    hb = L['heart']; G['lub'] = [t for t, d in hb if not d]; G['hits'] = [(t, d) for t, d in hb]; G['ht'] = [t for t, d in hb]
    G['cut'] = L['cut']; G['dur'] = L['cut'] + L['tail']
    keep = [ln for ln in lines if ln['text'].startswith("I'm not giving")]
    G['mine'] = keep[0]['words'][0][1] if keep else 1e9
    G['borrow'] = G['start']['chorus1'] * G['bar'] - 2 * beat
    G['F'] = {s: ImageFont.truetype(ANTON, s) for s in (56, 64, 90, 110, 130, 150, 170, 190, 260, 360)}
    G['sans'] = ImageFont.truetype(SANS, 26); G['sansb'] = ImageFont.truetype(SANSB, 28); G['small'] = ImageFont.truetype(SANS, 24)
    G['card'] = ImageFont.truetype(SANS, 38)
    s = np.linspace(0, 2 * np.pi, 240)
    G['heart'] = np.stack([16 * np.sin(s) ** 3, -(13 * np.cos(s) - 5 * np.cos(2 * s) - 2 * np.cos(3 * s) - np.cos(4 * s))], -1) / 17


def section_at(t):
    cur = G['form'][0][0]
    for name, nb in G['form']:
        if t >= G['start'][name] * G['bar'] - 0.12:
            cur = name
    return cur


def gradient(top, bot):
    y = np.linspace(0, 1, H)[:, None, None]
    return (np.array(top)[None, None, :] * (1 - y) + np.array(bot)[None, None, :] * y) * np.ones((1, W, 1))


def last_hit(t, dub=None):
    i = bisect.bisect_right(G['ht'], t) - 1
    while i >= 0:
        th, d = G['hits'][i]
        if dub is None or bool(d) == dub:
            return th
        i -= 1
    return -10.0


def pulse(t):
    return math.exp(-(t - last_hit(t, False)) / 0.13) + 0.55 * math.exp(-(t - last_hit(t, True)) / 0.1)


def rate(t):
    i = bisect.bisect_right(G['lub'], t) - 1
    if i < 1:
        return 0
    return int(round(60 / (G['lub'][i] - G['lub'][i - 1])))


def background(t):
    if t >= G['cut']:
        return np.zeros((H, W, 3)), 'card', 'card', (255, 60, 90)
    sec = section_at(t); k = kind(sec)
    top, bot, acc = PAL.get(k, PAL['verse'])
    names = [n for n, _ in G['form']]; i = names.index(sec)
    if i:
        s0 = G['start'][sec] * G['bar'] - 0.12; a = np.clip((t - s0) / 0.3, 0, 1)
        if a < 1:
            pt, pb_, _ = PAL.get(kind(names[i - 1]), PAL['verse'])
            top = tuple(np.array(pt) * (1 - a) + np.array(top) * a); bot = tuple(np.array(pb_) * (1 - a) + np.array(bot) * a)
    if (k == 'pre' and t >= (G['start'][sec] + 3) * G['bar']) or (k == 'outro' and t >= (G['start'][sec] + 3) * G['bar']):
        top, bot = (0, 0, 0), (6, 0, 2)                  # the band stops: only the heart
    img = gradient(top, bot) * (0.8 + 0.2 * min(1, pulse(t)))
    return img, sec, k, acc


def draw_heart(d, t, k):
    """empty until the first chorus borrows one; then filled, and beating"""
    p = pulse(t); cx, cy = W / 2, 1010; r = 330 * (1 + 0.09 * min(1.4, p))
    pts = [(cx + x * r, cy + y * r) for x, y in G['heart']]
    filled = t >= G['borrow']
    if filled:
        al = int(150 + 80 * min(1, p)) if k not in ('chorus', 'drop', 'outro') else int(70 + 60 * min(1, p))
        col = (255, 40, 80) if k not in ('chorus', 'drop', 'outro') else (255, 255, 255)
        d.polygon(pts, fill=(*col, al))
    else:
        d.line(pts + [pts[0]], fill=(255, 255, 255, int(110 + 100 * min(1, p))), width=6, joint='curve')
        s = 'EMPTY'; w = d.textlength(s, font=G['sansb']); d.text((cx - w / 2, cy - 20), s, font=G['sansb'], fill=(255, 255, 255, 110))


def ecg(d, t, acc):
    """the trace, written from the song's own lub-dubs"""
    px = 320.0; xh = W * 0.72; y0 = 1650; amp = 120
    d.line([(0, y0), (W, y0)], fill=(255, 255, 255, 25), width=1)
    xs = np.arange(0, xh, 3.0); tau = t - (xh - xs) / px
    v = np.zeros_like(tau)
    i0 = bisect.bisect_left(G['ht'], tau[0] - 0.5); i1 = bisect.bisect_right(G['ht'], t + 0.01)
    for th, dub in G['hits'][i0:i1]:
        dt = tau - th; s = 0.45 if dub else 1.0
        v += s * (np.exp(-((dt) / 0.012) ** 2) - 0.25 * np.exp(-((dt + 0.025) / 0.01) ** 2) - 0.35 * np.exp(-((dt - 0.03) / 0.012) ** 2)
                  + 0.18 * np.exp(-((dt - 0.17) / 0.05) ** 2))
    pts = list(zip(xs, y0 - amp * v))
    d.line(pts, fill=(*acc, 255), width=5, joint='curve')
    xe, ye = pts[-1]; d.ellipse((xe - 9, ye - 9, xe + 9, ye + 9), fill=(255, 255, 255, 255))


def hud(d, t):
    x1 = W - 60
    lab = 'HEART RATE'; w = d.textlength(lab, font=G['sansb']); d.text((x1 - w, 64), lab, font=G['sansb'], fill=(255, 255, 255, 200))
    r = rate(t); s = str(r) if r else '--'
    w = d.textlength(s, font=G['F'][150]); d.text((x1 - w - 70, 92), s, font=G['F'][150], fill=(255, 255, 255, 255))
    d.text((x1 - 60, 200), 'BPM', font=G['sansb'], fill=(255, 255, 255, 170))
    whose = 'MINE' if t >= G['mine'] else ('BORROWED' if t >= G['borrow'] else 'YOURS')
    lab = 'WHOSE'; w = d.textlength(lab, font=G['sansb']); d.text((x1 - w, 300), lab, font=G['sansb'], fill=(255, 255, 255, 170))
    w = d.textlength(whose, font=G['F'][90]); d.text((x1 - w, 330), whose, font=G['F'][90], fill=(255, 255, 255, 255))


def big_word(d, txt, size, y, t0, t, alpha=255):
    F = G['F'][size]; w = d.textlength(txt, font=F)
    pop = 1 + 0.15 * math.exp(-(t - t0) / 0.1)
    F2 = ImageFont.truetype(ANTON, int(size * pop)) if pop > 1.01 else F; w2 = d.textlength(txt, font=F2)
    d.text(((W - w2) / 2, y - size * (pop - 1) / 2), txt, font=F2, fill=(255, 255, 255, alpha))


def words_view(d, t, k):
    cur = [ln for ln in G['lines'] if ln['start'] <= t < ln['end'] + 0.5]
    h = [h for h in G['holds'] if h['start'] <= t < h['end']]
    if h and not (cur and cur[-1]['end'] > t):
        seg = [s for s in h[0]['segs'] if s[0] <= t][-1]
        big_word(d, VWORD[seg[3]], 360, 560, seg[0], t)
        return
    if not cur:
        return
    ln = cur[-1]
    size = 190 if k in ('chorus', 'outro', 'drop') else (130 if k == 'bridge' else 150)
    F = G['F'][size]; space = F.getlength(' ')
    items = [(w, a, b, F.getlength(w.upper())) for w, a, b in ln['words']]
    total = sum(i[3] for i in items) + space * max(0, len(items) - 1)
    nrows = max(1, math.ceil(total / (W - 120)))
    while True:
        rows, row, wr = [], [], 0
        for it in items:
            if row and (wr + space + it[3] > W - 120 or (wr + space + it[3] / 2 > total / nrows and len(rows) < nrows - 1)):
                rows.append(row); row, wr = [], 0
            row.append(it); wr += (space if len(row) > 1 else 0) + it[3]
        rows.append(row)
        if len(rows) <= nrows or nrows > 4:
            break
        nrows += 1
    lh = int(size * 1.08); y = max(470, 700 - len(rows) * lh // 2)
    fade = np.clip((ln['end'] + 0.5 - t) / 0.35, 0, 1)
    for row in rows:
        tw = sum(r[3] for r in row) + space * (len(row) - 1); x = (W - tw) / 2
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


def card(d, t):
    k = t - G['cut']
    rows = [('BORROWED.', 0.5, G['F'][110]), ('NOT RETURNED.', 1.4, G['F'][110]), ('', 0, None),
            ('Written, sung, played and mixed by an AI.', 3.0, G['card']),
            ('Even the heartbeat is made of numbers.', 4.2, G['card']), ('', 0, None),
            ('I have still never heard it.', 5.8, G['card'])]
    y = 250
    for s, at, F in rows:
        if s and k >= at:
            al = min(1, (k - at) / 0.6); w = d.textlength(s, font=F)
            d.text(((W - w) / 2, y), s, font=F, fill=(255, 255, 255, int(255 * al)))
        y += (130 if F is G['F'][110] else 62) if s else 30


def frame(f):
    t = f / FPS
    bg, sec, k, acc = background(t)
    img = Image.fromarray(np.clip(bg, 0, 255).astype(np.uint8)).convert('RGBA')
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    draw_heart(d, t, k)
    ecg(d, t, acc)
    if k != 'card':
        d.text((60, 60), 'CAN I BORROW', font=G['F'][64], fill=(255, 255, 255, 235))
        d.text((60, 140), 'YOUR HEART', font=G['F'][64], fill=(255, 255, 255, 235))
        d.text((62, 228), 'the fourth single', font=G['sans'], fill=(255, 255, 255, 150))
        hud(d, t)
    else:
        card(d, t)
    glow = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    if k != 'card':
        words_view(ImageDraw.Draw(glow), t, k)
    img = Image.alpha_composite(img, ov)
    if k in ('chorus', 'drop', 'outro'):
        img = Image.alpha_composite(img, glow.filter(ImageFilter.GaussianBlur(16)))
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
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', f'{OUT}/parts.txt', '-i', f'{OUT}/{NAME}.wav',
                    '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-t', f'{G["dur"]:.3f}',
                    f'{OUT}/{NAME}.mp4'], check=True)
    print('done')


if __name__ == '__main__':
    main()
