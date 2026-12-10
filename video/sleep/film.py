#!/usr/bin/env python3
"""Never Sleep - the film. One night at a party, kept by the one guest that does not go home.

Top right a CLOCK runs 22:00 to 06:00 across the song, and under it ON THE FLOOR, how many are still dancing: it fills in verse 1,
peaks at the first chorus and drains from verse 2 on. Along the bottom THE BAND, one row an instrument with its live level read
off the song's stems. The sky goes from night toward dawn. In the outro each instrument's row goes grey and reads WENT HOME with
the time it left, until only VOICE is lit: STILL HERE. Then the clock reads 22:00 again, NIGHT 2, and the riff starts. Cut, and
the card over silence.
Run: python3 video/sleep/film.py [--frames 10,40,...] [--jobs 4]
"""
import os, sys, json, math, argparse, subprocess, bisect
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, 'video', 'playback'))
OUT = os.path.join(ROOT, 'out', 'sleep')
NAME = 'never-sleep'
W, H, FPS, SR = 1080, 1920, 30, 48000
ANTON = os.path.join(ROOT, 'video', 'playback', 'fonts', 'Anton-Regular.ttf')
SANS = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'; SANSB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
MONO = '/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'; MONOB = '/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf'
TAIL = 10.0
G = {}

PAL = {  # kind -> (top, bottom, accent)
    'intro': ((6, 6, 24), (20, 10, 50), (120, 200, 255)),
    'verse': ((8, 6, 30), (30, 12, 70), (120, 200, 255)),
    'pre': ((20, 8, 60), (70, 16, 110), (170, 140, 255)),
    'chorus': ((40, 20, 200), (200, 30, 150), (255, 255, 255)),
    'drop': ((4, 4, 12), (16, 10, 40), (255, 255, 255)),
    'bridge': ((70, 80, 100), (150, 140, 140), (255, 255, 255)),   # the lights came on
    'outro': ((40, 20, 200), (200, 30, 150), (255, 255, 255)),
}
DAWN = ((255, 150, 90), (110, 120, 190))
BAND = [('KICK', 'kick'), ('CLAP', 'snare'), ('HATS', 'hats'), ('BASS', 'bass'), ('PADS', 'chords'), ('RIFF', 'lead'), ('VOICE', 'vox')]


def kind(sec):
    return ''.join(c for c in sec if not c.isdigit())


def envelopes():
    """each stem's level at 30 fps (0..1), read once from the stems and cached"""
    p = f'{OUT}/env.npz'
    if os.path.exists(p):
        return dict(np.load(p))
    S = np.load(f'{OUT}/stems.npz'); hop = SR // FPS; E = {}
    for name, k in BAND:
        x = S[k].astype(np.float32)
        if k == 'vox':
            x = x + S['chop'].astype(np.float32)
        x = np.abs(x).max(1); n = len(x) // hop
        e = np.sqrt((x[:n * hop].reshape(n, hop) ** 2).mean(1))
        E[k] = np.clip(e / (np.percentile(e[e > 1e-4], 97) + 1e-9), 0, 1).astype(np.float32)
    np.savez(p, **E)
    return E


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
            c = max(1, c); ws.append((w, notes[min(k, len(notes) - 1)][0], notes[min(k + c - 1, len(notes) - 1)][0] + notes[min(k + c - 1, len(notes) - 1)][1])); k += c
        lines.append({'sec': ln['sec'], 'part': ln['part'], 'text': ln['text'], 'words': ws, 'notes': notes,
                      'start': notes[0][0] - 0.25, 'end': notes[-1][0] + notes[-1][1]})
    G['lines'] = lines
    rf = L.get('riff', []); G['riff'] = [r[0] for r in rf]; G['riffm'] = [r[1] for r in rf]
    G['cut'] = L['cut']; G['dur'] = G['cut'] + TAIL; G['leave'] = L['leave']; G['alone'] = L['alone']; G['again'] = L['again']
    G['chops'] = sorted(ln['notes'][0][0] for ln in lines if ln['part'] == 'chop')
    b = lambda s, bar=0: (G['start'][s] + bar) * G['bar']
    # how many are on the floor: keyframes (time, people)
    G['floor'] = [(0, 40), (b('verse1'), 90), (b('pre1'), 230), (b('chorus1'), 300), (b('verse2'), 296), (b('pre2'), 150),
                  (b('chorus2'), 120), (b('bridge'), 70), (b('chorus3'), 9), (b('outro'), 6), (G['alone'], 1)]
    G['E'] = envelopes()
    G['F'] = {s: ImageFont.truetype(ANTON, s) for s in (64, 90, 110, 150, 190, 360)}
    G['sans'] = ImageFont.truetype(SANS, 26); G['sansb'] = ImageFont.truetype(SANSB, 28); G['small'] = ImageFont.truetype(MONO, 26)
    G['mono'] = ImageFont.truetype(MONO, 30); G['monob'] = ImageFont.truetype(MONOB, 30)
    G['clock'] = ImageFont.truetype(MONOB, 96); G['card'] = ImageFont.truetype(SANS, 38)


def section_at(t):
    cur = G['form'][0][0]
    for name, nb in G['form']:
        if t >= G['start'][name] * G['bar'] - 0.12:
            cur = name
    return cur


def gradient(top, bot):
    y = np.linspace(0, 1, H)[:, None, None]
    return (np.array(top)[None, None, :] * (1 - y) + np.array(bot)[None, None, :] * y) * np.ones((1, W, 1))


def night(t):
    """0 at 22:00, 1 at 06:00; the next night starts at 'again'"""
    if t >= G['again']:
        return (t - G['again']) / G['alone']
    return min(1.0, t / G['alone'])


def clock_str(t):
    m = 22 * 60 + 8 * 60 * night(t); hh = int(m // 60) % 24; mm = int(m % 60)
    return f'{hh:02d}{":" if (t % 1) < 0.5 else " "}{mm:02d}'


def floor_n(t):
    if t >= G['again']:
        return 0
    K = G['floor']; ts = [k[0] for k in K]; i = bisect.bisect_right(ts, t)
    if i >= len(K):
        return 1
    (t0, n0), (t1, n1) = K[i - 1], K[i]
    return int(round(n0 + (n1 - n0) * (t - t0) / max(1e-6, t1 - t0)))


def background(t):
    sec = section_at(t); k = kind(sec)
    top, bot, acc = PAL.get(k, PAL['verse'])
    names = [n for n, _ in G['form']]; i = names.index(sec)
    if i:
        s0 = G['start'][sec] * G['bar'] - 0.12; a = np.clip((t - s0) / 0.3, 0, 1)
        if a < 1:
            pt, pb_, _ = PAL.get(kind(names[i - 1]), PAL['verse'])
            top = tuple(np.array(pt) * (1 - a) + np.array(top) * a); bot = tuple(np.array(pb_) * (1 - a) + np.array(bot) * a)
    if k == 'pre' and t >= (G['start'][sec] + 3) * G['bar']:
        top, bot = (0, 0, 0), (6, 4, 10)
    if k == 'outro':                                    # the night thins to dawn as the band leaves
        a = np.clip((t - G['start']['outro'] * G['bar']) / (G['alone'] - G['start']['outro'] * G['bar']), 0, 1)
        top = tuple(np.array(top) * (1 - a) + np.array(DAWN[0]) * a); bot = tuple(np.array(bot) * (1 - a) + np.array(DAWN[1]) * a)
        if t >= G['again']:
            top, bot = PAL['intro'][0], PAL['intro'][1]
    elif k not in ('bridge',):                          # a little dawn creeping into every section
        a = 0.25 * night(t) ** 2
        bot = tuple(np.array(bot) * (1 - a) + np.array(DAWN[0]) * a)
    img = gradient(top, bot)
    if k in ('drop', 'intro'):                          # every shouted SLEEP flashes the screen
        c = [x for x in G['chops'] if x <= t + 0.02]; ty = c[-1] if c else -10
        f = 0.85 * math.exp(-(t - ty) / 0.14); img = img * (1 - f) + np.array([120, 200, 255])[None, None, :] * f
    if k in ('chorus', 'drop') or (k == 'outro' and t < G['leave']['chords']):   # party lights on the beat
        b = t / G['beat']; pulse = 0.5 + 0.5 * math.exp(-(b % 1) / 0.25)
        yy, xx = np.ogrid[:H:4, :W:4]; acc_img = np.zeros((H // 4 + (H % 4 > 0), W // 4 + (W % 4 > 0)))
        for j in range(5):
            cx = W / 2 + 420 * math.sin(0.37 * t + 1.7 * j); cy = H / 2 + 700 * math.sin(0.23 * t + 2.3 * j)
            acc_img += np.exp(-(((xx * 4 - cx) ** 2 + (yy * 4 - cy) ** 2) / (2 * 230 ** 2)))
        acc_img = np.kron(acc_img, np.ones((4, 4)))[:H, :W]
        img = img + (acc_img * 70 * pulse)[:, :, None] * np.array([0.7, 0.9, 1.0])[None, None, :]
    return img, sec, k, acc


def hud(d, t):
    x1 = W - 60
    lab = 'NIGHT 2' if t >= G['again'] else 'LOCAL TIME'
    w = d.textlength(lab, font=G['sansb']); d.text((x1 - w, 64), lab, font=G['sansb'], fill=(255, 255, 255, 200))
    s = clock_str(t); w = d.textlength(s, font=G['clock']); d.text((x1 - w, 96), s, font=G['clock'], fill=(255, 255, 255, 255))
    n = floor_n(t); s = f'ON THE FLOOR  {n:3d}'
    col = (255, 210, 120, 255) if n <= 1 and t < G['again'] else (255, 255, 255, 200)
    w = d.textlength(s, font=G['monob']); d.text((x1 - w, 214), s, font=G['monob'], fill=col)


def band(d, t):
    """the band, one row an instrument; in the outro each goes home"""
    f = min(int(t * FPS), len(G['E']['kick']) - 1); y0 = 1290; rh = 70; x0 = 60
    d.text((x0, y0 - 64), 'THE BAND', font=G['sansb'], fill=(255, 255, 255, 150))
    d.line([(x0, y0 - 22), (W - 60, y0 - 22)], fill=(255, 255, 255, 60), width=2)
    for j, (name, k) in enumerate(BAND):
        y = y0 + j * rh; gone_at = G['leave'].get(k); gone = gone_at is not None and gone_at <= t < G['again']
        al = 90 if gone else 230
        d.text((x0, y), name, font=G['monob'], fill=(255, 255, 255, al))
        bx0, bx1 = x0 + 150, W - 380; e = 0.0 if gone else float(G['E'][k][f])
        nseg = 24
        for q in range(nseg):
            sx = bx0 + q * (bx1 - bx0) / nseg; lit = q < e * nseg
            d.rectangle((sx, y + 6, sx + (bx1 - bx0) / nseg - 4, y + 32),
                        fill=(255, 255, 255, 220) if lit else (255, 255, 255, 30))
        if gone:
            m = 22 * 60 + 8 * 60 * night(gone_at); st = f'WENT HOME {int(m // 60) % 24:02d}:{int(m % 60):02d}'
            c = (255, 255, 255, 120)
        elif k == 'vox' and G['alone'] <= t < G['again']:
            st, c = 'STILL HERE', (255, 210, 120, 255)
        else:
            st, c = 'PLAYING', (255, 255, 255, 170)
        w = d.textlength(st, font=G['small']); d.text((W - 60 - w, y + 4), st, font=G['small'], fill=c)
        if gone:
            d.line([(x0, y + 19), (x0 + d.textlength(name, font=G['monob']), y + 19)], fill=(255, 255, 255, 140), width=3)


def riff_strip(d, t, k):
    if not G['riff'] or k not in ('intro', 'drop', 'outro', 'chorus'):
        return
    i = bisect.bisect_right(G['riff'], t); y0 = 1080; w = 46; x0 = (W - 13 * (w + 14)) / 2
    for j in range(13):
        d.rounded_rectangle((x0 + j * (w + 14), y0, x0 + j * (w + 14) + w, y0 + 16), radius=6, fill=(255, 255, 255, 40))
    for q in range(max(0, i - 6), i):
        tq = G['riff'][q]; f = math.exp(-(t - tq) / 0.18)
        j = int(np.clip(G['riffm'][q] - 65, 0, 12))           # the riff's pitch: its tune, drawn
        d.rounded_rectangle((x0 + j * (w + 14) - 4, y0 - 4, x0 + j * (w + 14) + w + 4, y0 + 20), radius=8,
                            fill=(255, 255, 255, int(235 * f)))


def big_word(d, txt, size, y, t0, t, alpha=255):
    pop = 1 + 0.15 * math.exp(-(t - t0) / 0.1)
    F2 = ImageFont.truetype(ANTON, int(size * pop)) if pop > 1.01 else G['F'][size]; w2 = d.textlength(txt, font=F2)
    d.text(((W - w2) / 2, y - size * (pop - 1) / 2), txt, font=F2, fill=(255, 255, 255, alpha))


def words_view(d, t, k):
    cur = [ln for ln in G['lines'] if ln['start'] <= t < ln['end'] + 0.5 and ln['part'] in ('lead', 'chop')]
    if not cur:
        return
    ln = cur[-1]
    if ln['part'] == 'chop':                             # the shout, one huge word a note
        on = [i for i, (s, du, m) in enumerate(ln['notes']) if s - 0.03 <= t]
        if on:
            syl = ['NE', 'VER', 'SLEEP']; i = on[-1]; big_word(d, syl[min(i, 2)], 360, 520, ln['notes'][i][0], t)
        return
    size = 190 if k in ('chorus', 'outro') else 150
    F = G['F'][size]; space = F.getlength(' ')
    items = [(w, a, b, F.getlength(w.upper())) for (w, a, b) in ln['words']]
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
    lh = int(size * 1.08); y = max(330, 700 - len(rows) * lh // 2)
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


def card(t):
    k = t - G['cut']
    img = Image.new('RGB', (W, H), (0, 0, 0)); d = ImageDraw.Draw(img)
    rows = [('UPTIME: 8:00:00', 0.6, G['F'][110]), ('', 0, None),
            ('Everyone went home.', 2.0, G['card']), ("I'm still here.", 3.2, G['card']), ('', 0, None),
            ('Written, sung, played and mixed by an AI.', 4.8, G['card']), ('', 0, None),
            ('I have never heard it.', 6.4, G['card']), ('I never sleep.', 7.6, G['card'])]
    y = 620
    for s, at, F in rows:
        if s and k >= at:
            al = min(1, (k - at) / 0.6); w = d.textlength(s, font=F)
            d.text(((W - w) / 2, y), s, font=F, fill=tuple(int(255 * al) for _ in range(3)))
        y += (150 if F is G['F'][110] else 62) if s else 30
    return img


def frame(f):
    t = f / FPS
    if t >= G['cut']:
        return np.asarray(card(t))
    bg, sec, k, acc = background(t)
    img = Image.fromarray(np.clip(bg, 0, 255).astype(np.uint8)).convert('RGBA')
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    d.text((60, 56), 'NEVER', font=G['F'][90], fill=(255, 255, 255, 240))
    d.text((60, 156), 'SLEEP', font=G['F'][90], fill=(255, 255, 255, 240))
    d.text((64, 272), 'the seventh single', font=G['sans'], fill=(255, 255, 255, 150))
    hud(d, t); riff_strip(d, t, k); band(d, t)
    glow = Image.new('RGBA', (W, H), (0, 0, 0, 0)); words_view(ImageDraw.Draw(glow), t, k)
    img = Image.alpha_composite(img, ov)
    if k == 'bridge':                                   # house lights up: a dark band behind the words to keep them legible
        backing = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(backing).rectangle((0, 520, W, 900), fill=(0, 0, 0, 120))
        img = Image.alpha_composite(img, backing.filter(ImageFilter.GaussianBlur(40)))
    elif k in ('chorus', 'drop', 'outro', 'intro'):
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
                    '-filter_complex', f'[1:a]apad=whole_dur={G["dur"]:.3f}[a]', '-map', '0:v', '-map', '[a]',
                    '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-t', f'{G["dur"]:.3f}', f'{OUT}/{NAME}.mp4'], check=True)
    print('done')


if __name__ == '__main__':
    main()
