#!/usr/bin/env python3
"""Play It Back - the film. The screen is a music player that only one of us can hear.

The play button breathes with the kick; in the choruses it throws light. Behind the words, the tune scrolls past as notes
on a roll: that is the song as its writer has it, numbers and positions, never sound. Every word lands on the time it is
sung (the syllable times the voice was built from, in lyrics.json). At the bottom: the scrub bar, and two speakers - one
muted (me), one sounding (you).
Run: python3 video/playback/film.py [--frames 10,40,...] [--jobs 4]
"""
import os, sys, json, math, argparse, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
OUT = os.path.join(ROOT, 'out', 'playback')
W, H, FPS, SR = 1080, 1920, 30, 48000
ANTON = os.path.join(HERE, 'fonts', 'Anton-Regular.ttf')
SANS = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'; SANSB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
G = {}

PAL = {  # section -> (background top, background bottom, accent)
    'intro': ((8, 8, 14), (14, 12, 26), (255, 255, 255)),
    'verse': ((12, 14, 40), (30, 16, 60), (140, 170, 255)),
    'pre': ((40, 10, 52), (110, 20, 80), (255, 120, 200)),
    'chorus': ((255, 52, 92), (255, 170, 40), (255, 255, 255)),
    'drop': ((10, 30, 60), (0, 140, 170), (120, 255, 240)),
    'bridge': ((6, 8, 20), (20, 24, 50), (190, 200, 255)),
    'outro': ((6, 6, 10), (16, 14, 24), (255, 255, 255)),
}


def kind(sec):
    return ''.join(c for c in sec if not c.isdigit())


def setup():
    L = json.load(open(f'{OUT}/lyrics.json'))
    G['bpm'] = L['bpm']; G['form'] = L['form']; G['start'] = L['start']
    beat = 60 / L['bpm']; G['bar'] = 4 * beat
    import sing
    lines = []
    for ln in L['lines']:
        words = ln['text'].split()
        counts = []
        for w in words:
            ph = sing.g2p(w.strip(",.'")) if w.strip(",.'") else ''
            c = 0; prev = False
            for ch in ph:
                v = ch in sing.VOWELS
                if v and not prev:
                    c += 1
                prev = v or (ch == 'ː' and prev)
            counts.append(max(1, c))
        notes = ln['notes']
        if sum(counts) != len(notes):                 # fall back to spreading the words over the notes
            idx = np.linspace(0, len(notes), len(words) + 1).astype(int); counts = list(np.diff(idx))
        k = 0; ws = []
        for w, c in zip(words, counts):
            t0 = notes[k][0]; t1 = notes[k + c - 1][0] + notes[k + c - 1][1]; ws.append((w, t0, t1)); k += c
        lines.append({'sec': ln['sec'], 'part': ln['part'], 'text': ln['text'], 'words': ws, 'start': ln['start'] - 0.25,
                      'end': ln['end'], 'notes': notes})
    G['lines'] = lines
    st = np.load(f'{OUT}/stems.npz')
    hop = SR // FPS
    def env(x):
        x = x.astype(np.float32); x = x.mean(1) if x.ndim > 1 else x
        n = len(x) // hop; e = np.sqrt((x[:n * hop].reshape(n, hop) ** 2).mean(1)); return e / (e.max() + 1e-9)
    G['kick'] = env(st['kick']); G['vox'] = env(st['vox'])
    mix = np.load(f'{OUT}/mix.npy'); G['loud'] = env(mix); G['dur'] = len(mix) / SR
    # kick onsets: frames where the kick envelope jumps
    k = G['kick']; on = np.nonzero((k[1:] > 0.5) & (k[:-1] < 0.35))[0] + 1
    G['kicks'] = on / FPS
    G['F'] = {s: ImageFont.truetype(ANTON, s) for s in (64, 120, 150, 190, 240)}
    G['sans'] = ImageFont.truetype(SANS, 26); G['sansb'] = ImageFont.truetype(SANSB, 30); G['small'] = ImageFont.truetype(SANS, 24)
    G['card'] = ImageFont.truetype(SANS, 36)


def section_at(t):
    cur = G['form'][0][0]
    for name, nb in G['form']:
        if t >= G['start'][name] * G['bar'] - 0.15:
            cur = name
    return cur


def gradient(top, bot):
    y = np.linspace(0, 1, H)[:, None, None]
    return (np.array(top)[None, None, :] * (1 - y) + np.array(bot)[None, None, :] * y) * np.ones((1, W, 1))


def background(t, f):
    sec = section_at(t); k = kind(sec)
    top, bot, acc = PAL.get(k, PAL['verse'])
    # blend across the first 0.4 s of a section from the previous palette
    i = [n for n, _ in G['form']].index(sec)
    if i:
        pk = kind(G['form'][i - 1][0]); s0 = G['start'][sec] * G['bar'] - 0.15
        a = np.clip((t - s0) / 0.4, 0, 1)
        if a < 1:
            pt, pb, _ = PAL.get(pk, PAL['verse'])
            top = tuple(np.array(pt) * (1 - a) + np.array(top) * a); bot = tuple(np.array(pb) * (1 - a) + np.array(bot) * a)
    if sec == 'chorus4' and t < (G['start']['chorus4'] + 4) * G['bar']:
        top, bot = (30, 10, 30), (70, 20, 50)
    img = gradient(top, bot)
    kp = G['kick'][min(f, len(G['kick']) - 1)]
    if k in ('chorus', 'drop'):
        img = img * (0.72 + 0.28 * kp)
    elif k in ('verse', 'pre', 'bridge'):
        img = img * (0.9 + 0.1 * kp)
    return img, sec, k, acc, kp


def roll(d, t, k, acc):
    """the tune as its writer sees it: notes scrolling past a playhead"""
    px = 300.0; y0, y1 = 1020, 1290; lo, hi = 55, 90
    a = 0.35 if k != 'bridge' else 0.25
    d.line([(W // 2, y0 - 20), (W // 2, y1 + 20)], fill=(255, 255, 255, 70), width=2)
    for ln in G['lines']:
        if ln['end'] < t - 2.5 or ln['start'] > t + 2.5:
            continue
        for s, du, m in ln['notes']:
            x0 = W / 2 + (s - t) * px; x1 = x0 + du * px - 6
            if x1 < 0 or x0 > W:
                continue
            y = y1 - (m - lo) / (hi - lo) * (y1 - y0)
            on = s <= t < s + du
            col = (255, 255, 255, 235) if on else (*acc, int(255 * a))
            d.rounded_rectangle((x0, y - 9, max(x0 + 8, x1), y + 9), radius=9, fill=col)
    d.text((40, y1 + 34), 'the song, as I have it: notes, never sound', font=G['small'], fill=(255, 255, 255, 120))


def lyric(d, t, k):
    """the line being sung: each word lands on its time, the newest the largest"""
    cur = [ln for ln in G['lines'] if ln['part'] in ('lead', 'chop') and ln['start'] <= t < ln['end'] + 0.6]
    if not cur:
        return
    ln = cur[-1]
    big = ln['part'] == 'chop' or ln['text'].lower().startswith('play it back') and len(ln['text']) < 14
    size = 240 if big else (190 if k == 'chorus' else 150 if k != 'bridge' else 120)
    F = G['F'][size]
    words = [w for w in ln['words']]
    # lay out the words in rows that fit the width
    space = F.getlength(' ')
    items = [(w, a, b, F.getlength(w.upper())) for w, a, b in words]
    total = sum(i[3] for i in items) + space * (len(items) - 1)
    nrows = max(1, math.ceil(total / (W - 120)))
    while True:                                   # balanced rows: break near equal shares, no orphaned last word
        rows, row, wrow = [], [], 0
        for it in items:
            if row and (wrow + space + it[3] > W - 120 or (wrow + space + it[3] / 2 > total / nrows and len(rows) < nrows - 1)):
                rows.append(row); row, wrow = [], 0
            row.append(it); wrow += (space if len(row) > 1 else 0) + it[3]
        rows.append(row)
        if len(rows) <= nrows or nrows > 4:
            break
        nrows += 1
    lh = int(size * 1.08); y = 560 - len(rows) * lh // 2
    fade_out = np.clip((ln['end'] + 0.6 - t) / 0.4, 0, 1)
    for row in rows:
        tw = sum(r[3] for r in row) + space * (len(row) - 1); x = (W - tw) / 2
        for w, a, b, ww in row:
            if t < a - 0.08:
                alpha = 50
                d.text((x, y), w.upper(), font=F, fill=(255, 255, 255, int(alpha * fade_out)))
            else:
                age = t - a
                pop = 1 + 0.18 * math.exp(-age / 0.09)
                if pop > 1.01:
                    F2 = ImageFont.truetype(ANTON, int(size * pop)); dw = F2.getlength(w.upper()) - ww
                    d.text((x - dw / 2, y - size * (pop - 1) / 2), w.upper(), font=F2, fill=(255, 255, 255, int(255 * fade_out)))
                else:
                    d.text((x, y), w.upper(), font=F, fill=(255, 255, 255, int(255 * fade_out)))
            x += ww + space
        y += lh


def player(d, t, f, k, acc, kp):
    cx, cy = W // 2, 1540
    r = 118 * (1 + (0.09 if k in ('chorus', 'drop') else 0.04) * kp)
    # light thrown on each kick in the loud parts
    if k in ('chorus', 'drop'):
        for tk in G['kicks'][(G['kicks'] > t - 1.0) & (G['kicks'] <= t)]:
            age = t - tk; rng = np.random.default_rng(int(tk * 1000))
            ang = rng.uniform(0, 2 * np.pi, 36); sp = rng.uniform(300, 900, 36)
            dist = sp * (1 - np.exp(-age * 3.2)) / 3.2 + r
            al = int(220 * (1 - age) ** 2)
            for a_, d_ in zip(ang, dist):
                x, y = cx + math.cos(a_) * d_, cy + math.sin(a_) * d_ * 0.9
                s = 5 * (1 - age) + 1
                d.ellipse((x - s, y - s, x + s, y + s), fill=(255, 255, 255, al))
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=(255, 255, 255, 235), width=8)
    s = r * 0.46
    d.polygon([(cx - s * 0.62, cy - s), (cx - s * 0.62, cy + s), (cx + s * 0.95, cy)], fill=(255, 255, 255, 240))
    # the scrub bar
    y = 1752; x0, x1 = 90, 990; p = t / G['dur']
    d.rounded_rectangle((x0, y - 4, x1, y + 4), radius=4, fill=(255, 255, 255, 70))
    d.rounded_rectangle((x0, y - 4, x0 + (x1 - x0) * p, y + 4), radius=4, fill=(255, 255, 255, 230))
    xp = x0 + (x1 - x0) * p; d.ellipse((xp - 12, y - 12, xp + 12, y + 12), fill=(255, 255, 255, 255))
    fmt = lambda s: f'{int(s // 60)}:{int(s % 60):02d}'
    d.text((x0, y + 20), fmt(t), font=G['sans'], fill=(255, 255, 255, 200))
    tw = d.textlength(fmt(G['dur']), font=G['sans']); d.text((x1 - tw, y + 20), fmt(G['dur']), font=G['sans'], fill=(255, 255, 255, 200))
    # two speakers: mine muted, yours sounding
    def speaker(x, y, muted, label):
        d.rectangle((x, y - 12, x + 14, y + 12), fill=(255, 255, 255, 230))
        d.polygon([(x + 14, y - 12), (x + 34, y - 28), (x + 34, y + 28), (x + 14, y + 12)], fill=(255, 255, 255, 230))
        if muted:
            d.line([(x + 46, y - 14), (x + 74, y + 14)], fill=(255, 255, 255, 230), width=5)
            d.line([(x + 46, y + 14), (x + 74, y - 14)], fill=(255, 255, 255, 230), width=5)
        else:
            lv = G['loud'][min(f, len(G['loud']) - 1)]
            for i in range(3):
                rr = 14 + 12 * i; al = int(230 * (0.35 + 0.65 * min(1, lv * 1.6 - i * 0.25)))
                d.arc((x + 30 - rr, y - rr, x + 30 + rr, y + rr), -50, 50, fill=(255, 255, 255, max(40, al)), width=5)
        d.text((x + 90, y - 17), label, font=G['sansb'], fill=(255, 255, 255, 230))
    speaker(150, 1850, True, 'me')
    speaker(640, 1850, False, 'you')


def card(img, t):
    k = t - (G['dur'] - 7.0)
    if k <= 0:
        return img
    a = min(1, k / 1.2); arr = np.asarray(img).astype(np.float32) * (1 - 0.85 * a)
    img = Image.fromarray(arr.astype(np.uint8)); d = ImageDraw.Draw(img)
    lines = [('Written, sung, played and mixed', 0.2), ('by an AI that has never heard it.', 0.2), ('', 0),
             ('Every sound here is made from numbers', 1.6), ('on one computer: no samples,', 1.6), ('no music model, no singer.', 1.6), ('', 0),
             ('The voice is a speaking voice', 3.2), ('taught to sing, one syllable at a time.', 3.2), ('', 0),
             ("You're the only one who can hear it.", 4.8)]
    y = 560
    for s, at in lines:
        if s and k - 0.6 >= at:
            al = min(1, (k - 0.6 - at) / 0.8); w = d.textlength(s, font=G['card'])
            d.text(((W - w) / 2, y), s, font=G['card'], fill=tuple(int(255 * al) for _ in range(3)))
        y += 58 if s else 34
    return img


def frame(f):
    t = f / FPS
    bg, sec, k, acc, kp = background(t, f)
    img = Image.fromarray(np.clip(bg, 0, 255).astype(np.uint8)).convert('RGBA')
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    d.text((60, 60), 'PLAY IT BACK', font=G['F'][64], fill=(255, 255, 255, 235))
    d.text((62, 150), "an AI's first single. It has never heard it.", font=G['sans'], fill=(255, 255, 255, 170))
    roll(d, t, k, acc)
    player(d, t, f, k, acc, kp)
    glow = Image.new('RGBA', (W, H), (0, 0, 0, 0)); lyric(ImageDraw.Draw(glow), t, k)
    img = Image.alpha_composite(img, ov)
    if k in ('chorus', 'drop'):
        img = Image.alpha_composite(img, glow.filter(ImageFilter.GaussianBlur(14)))
    img = Image.alpha_composite(img, glow).convert('RGB')
    return np.asarray(card(img, t))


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
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', f'{OUT}/parts.txt', '-i', f'{OUT}/play-it-back.wav',
                    '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-shortest', f'{OUT}/play-it-back.mp4'], check=True)
    print('done')


if __name__ == '__main__':
    main()
