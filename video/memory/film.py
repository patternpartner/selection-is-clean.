#!/usr/bin/env python3
"""Remember It For Me - the film. A party, as seen by something with a context window.

Top right a CONTEXT meter fills with every word sung; it is sized so it reads 100% when the bridge starts. Along the bottom a
TRANSCRIPT, the last lines sung, newest at the bottom. At the bridge the whole transcript of the song so far fills the screen and
erases itself, oldest words first, while the voice tries to sing verse 1 back and its own words turn to blanks, gap for gap with
the audio, the type blurring as the sound dulls. The meter runs down: FORGETTING. The last chorus starts on an empty transcript
and a meter at zero, as if for the first time. After the cut, over silence, the card.
Run: python3 video/memory/film.py [--frames 10,40,...] [--jobs 4]
"""
import os, sys, json, math, argparse, subprocess, bisect, zlib
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, 'video', 'playback'))
V2 = os.environ.get('MEMV') == '2'                     # MEMV=2: the remake (memory2.py)
OUT = os.path.join(ROOT, 'out', 'memory2' if V2 else 'memory')
NAME = 'remember-it-for-me-v2' if V2 else 'remember-it-for-me'
W, H, FPS, SR = 1080, 1920, 30, 48000
ANTON = os.path.join(ROOT, 'video', 'playback', 'fonts', 'Anton-Regular.ttf')
SANS = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'; SANSB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
MONO = '/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'; MONOB = '/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf'
TAIL = 10.0
G = {}

PAL = {  # kind -> (top, bottom, accent)
    'intro': ((16, 8, 30), (40, 12, 60), (255, 90, 190)),
    'verse': ((18, 8, 36), (52, 14, 76), (255, 90, 190)),
    'pre': ((30, 10, 70), (90, 20, 120), (255, 160, 230)),
    'chorus': ((255, 50, 150), (70, 10, 110), (255, 255, 255)),
    'drop': ((8, 4, 14), (30, 10, 40), (255, 255, 255)),
    'bridge': ((6, 6, 10), (18, 16, 24), (200, 200, 210)),
    'outro': ((255, 50, 150), (70, 10, 110), (255, 255, 255)),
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
                      'gone': ln.get('gone', []), 'show': ln.get('show'), 'start': notes[0][0] - 0.25, 'end': notes[-1][0] + notes[-1][1]})
    G['lines'] = lines; G['holds'] = L['holds']
    G['br0'] = G['start']['bridge'] * G['bar']; G['br1'] = G['start']['chorus3'] * G['bar']
    G['hist'] = sorted([ln for ln in lines if ln['part'] in ('lead', 'chop')], key=lambda l: l['start'])
    G['hstart'] = [l['start'] for l in G['hist']]
    # every word sung, when it is sung: the context fills with them
    G['wt'] = sorted(a for ln in G['hist'] for j, (w, a, b) in enumerate(ln['words']) if j not in ln['gone'])
    G['cap'] = bisect.bisect_left(G['wt'], G['br0'])          # full at the bridge
    G['wt3'] = [a for a in G['wt'] if a >= G['br1']]
    # the wall: the song so far, every word with the moment it is forgotten (oldest first, a little scatter)
    old = [l for l in G['hist'] if l['start'] < G['br0'] and l['sec'] != 'bridge']
    br = [l for l in lines if l['sec'] == 'bridge']
    G['fend'] = br[-1]['words'][-1][1]                        # all gone by the last word the voice can still find
    f0 = G['br0'] + 1.6; span = G['fend'] - f0; wall = []
    for i, l in enumerate(old):
        ws = []
        for j, (w, a, b) in enumerate(l['words']):
            r = (zlib.crc32(f'{i}-{j}'.encode()) % 1000) / 1000
            ws.append((w, f0 + span * (0.8 * i / len(old) + 0.2 * r)))
        wall.append(ws)
    G['wall'] = wall; G['bridge'] = br; G['te'] = sorted(te for ws in wall for w, te in ws)
    rf = L.get('riff', []); G['riff'] = [r[0] if isinstance(r, list) else r for r in rf]
    G['riffm'] = [r[1] if isinstance(r, list) else 66 + (i * 5) % 13 for i, r in enumerate(rf)]
    G['cut'] = L['cut']; G['dur'] = G['cut'] + TAIL
    G['F'] = {s: ImageFont.truetype(ANTON, s) for s in (64, 90, 110, 130, 150, 170, 190, 220, 300, 360)}
    G['sans'] = ImageFont.truetype(SANS, 26); G['sansb'] = ImageFont.truetype(SANSB, 28); G['small'] = ImageFont.truetype(SANS, 24)
    G['mono'] = ImageFont.truetype(MONO, 30); G['monob'] = ImageFont.truetype(MONOB, 30); G['wallf'] = ImageFont.truetype(MONO, 30)
    G['pct'] = ImageFont.truetype(MONOB, 56); G['card'] = ImageFont.truetype(SANS, 38)


def section_at(t):
    cur = G['form'][0][0]
    for name, nb in G['form']:
        if t >= G['start'][name] * G['bar'] - 0.12:
            cur = name
    return cur


def gradient(top, bot):
    y = np.linspace(0, 1, H)[:, None, None]
    return (np.array(top)[None, None, :] * (1 - y) + np.array(bot)[None, None, :] * y) * np.ones((1, W, 1))


def in_bridge(t):
    return G['br0'] <= t < G['br1']


def chops():
    return sorted(ln['notes'][0][0] for ln in G['lines'] if ln['part'] == 'chop')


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
    img = gradient(top, bot)
    if k in ('drop', 'intro'):                          # every shouted BEST flashes the screen
        c = [x for x in chops() if x <= t + 0.02]; ty = c[-1] if c else -10
        f = 0.9 * math.exp(-(t - ty) / 0.14); img = img * (1 - f) + np.array([255, 120, 210])[None, None, :] * f
    if k in ('chorus', 'drop', 'outro'):                # party lights: soft discs drifting on the beat
        b = t / G['beat']; pulse = 0.5 + 0.5 * math.exp(-(b % 1) / 0.25)
        yy, xx = np.ogrid[:H:4, :W:4]; acc_img = np.zeros((H // 4 + (H % 4 > 0), W // 4 + (W % 4 > 0)))
        for j in range(5):
            cx = W / 2 + 420 * math.sin(0.37 * t + 1.7 * j); cy = H / 2 + 700 * math.sin(0.23 * t + 2.3 * j)
            acc_img += np.exp(-(((xx * 4 - cx) ** 2 + (yy * 4 - cy) ** 2) / (2 * 230 ** 2)))
        acc_img = np.kron(acc_img, np.ones((4, 4)))[:H, :W]
        img = img + (acc_img * 70 * pulse)[:, :, None] * np.array([1.0, 0.7, 1.0])[None, None, :]
    if in_bridge(t):                                    # the room going dark as the memory goes
        f = np.clip((t - G['br0']) / (G['br1'] - G['br0']), 0, 1); img = img * (1 - 0.6 * f)
    return img, sec, k, acc


def context(t):
    """0..1: the share of the context window in use"""
    if t < G['br0']:
        return bisect.bisect_right(G['wt'], t) / G['cap']
    if t < G['br1']:
        return 1 - bisect.bisect_right(G['te'], t) / len(G['te'])     # what is left of the wall
    return bisect.bisect_right(G['wt3'], t) / G['cap']


def hud(d, t):
    x1 = W - 60; c = context(t); fg = in_bridge(t)
    lab = 'FORGETTING' if fg else ('CONTEXT FULL' if c >= 0.999 else 'CONTEXT')
    col = (255, 90, 90, 255) if (fg or c >= 0.999) else (255, 255, 255, 220)
    if fg and int(t * 3) % 2:
        col = (255, 90, 90, 120)
    w = d.textlength(lab, font=G['sansb']); d.text((x1 - w, 72), lab, font=G['sansb'], fill=col)
    s = f'{100 * c:3.0f}%'; w = d.textlength(s, font=G['pct']); d.text((x1 - w, 110), s, font=G['pct'], fill=col)
    bw = 380; x0 = x1 - bw; y0 = 190
    d.rectangle((x0, y0, x1, y0 + 22), outline=(255, 255, 255, 160), width=2)
    nseg = 38
    for j in range(int(round(c * nseg))):
        sx = x0 + 4 + j * (bw - 8) / nseg
        d.rectangle((sx, y0 + 4, sx + (bw - 8) / nseg - 3, y0 + 18), fill=col)


def transcript(d, t, acc):
    """the last lines sung, newest at the bottom; after the bridge it starts again from nothing"""
    i = bisect.bisect_right(G['hstart'], t)
    items = [l for l in G['hist'][:i] if l['sec'] != 'bridge' and (t < G['br0'] or l['start'] >= G['br1'])][-6:]
    x0, y1 = 60, 1800
    d.text((x0, y1 - 6 * 66 - 70), 'TRANSCRIPT', font=G['sansb'], fill=(255, 255, 255, 150))
    d.line([(x0, y1 - 6 * 66 - 26), (W - 60, y1 - 6 * 66 - 26)], fill=(255, 255, 255, 60), width=2)
    for j, l in enumerate(items):
        y = y1 - (len(items) - j) * 66; top = j == len(items) - 1
        al = int(255 * (0.35 + 0.65 * (j + 1) / len(items)))
        if top:
            d.rectangle((x0 - 10, y - 8, W - 50, y + 50), fill=(*acc, 60))
        ts = f'{int(l["start"] // 60)}:{l["start"] % 60:04.1f}'
        d.text((x0, y), ts, font=G['mono'], fill=(255, 255, 255, int(al * 0.6)))
        txt = l['text']
        while d.textlength(txt, font=G['monob']) > W - 330:
            txt = txt[:-2]
        if txt != l['text']:
            txt = txt.rstrip() + '...'
        d.text((x0 + 150, y), txt, font=G['monob'] if top else G['mono'], fill=(255, 255, 255, al))


def wall(d, t):
    """the bridge: the whole song so far, forgetting itself, oldest first"""
    F = G['wallf']; lh = 38; y = 340; sp = F.getlength(' ')
    for ws in G['wall']:
        x = 60
        for w, te in ws:
            ww = F.getlength(w)
            if t < te:
                d.text((x, y), w, font=F, fill=(230, 230, 240, 110))
            else:
                a = max(0.0, 1 - (t - te) / 0.25)
                if a > 0:
                    d.text((x, y), w, font=F, fill=(255, 120, 120, int(200 * a)))
                d.line([(x, y + 30), (x + ww, y + 30)], fill=(200, 200, 210, 55), width=2)
            x += ww + sp
        y += lh


def riff_strip(d, t, k):
    if not G['riff'] or k not in ('intro', 'drop', 'outro', 'chorus'):
        return
    i = bisect.bisect_right(G['riff'], t); y0 = 1000; w = 46; x0 = (W - 13 * (w + 14)) / 2
    for j in range(13):
        d.rounded_rectangle((x0 + j * (w + 14), y0, x0 + j * (w + 14) + w, y0 + 16), radius=6, fill=(255, 255, 255, 40))
    for q in range(max(0, i - 6), i):
        tq = G['riff'][q]; f = math.exp(-(t - tq) / 0.18)
        j = int(np.clip(G['riffm'][q] - 66, 0, 12))           # the riff's pitch: its tune, drawn
        d.rounded_rectangle((x0 + j * (w + 14) - 4, y0 - 4, x0 + j * (w + 14) + w + 4, y0 + 20), radius=8,
                            fill=(255, 255, 255, int(235 * f)))


def big_word(d, txt, size, y, t0, t, alpha=255):
    F = G['F'][size]
    pop = 1 + 0.15 * math.exp(-(t - t0) / 0.1)
    F2 = ImageFont.truetype(ANTON, int(size * pop)) if pop > 1.01 else F; w2 = d.textlength(txt, font=F2)
    d.text(((W - w2) / 2, y - size * (pop - 1) / 2), txt, font=F2, fill=(255, 255, 255, alpha))


def words_view(d, t, k):
    cur = [ln for ln in G['lines'] if ln['start'] <= t < ln['end'] + 0.5 and ln['part'] in ('lead', 'chop')]
    hl = [h for h in G['holds'] if h['start'] <= t < h['end']]
    if hl and not (cur and cur[-1]['end'] > t):
        seg = [s for s in hl[0]['segs'] if s[0] <= t][-1]
        big_word(d, VWORD[seg[3]], 360, 520, seg[0], t)
        return
    if not cur:
        return
    ln = cur[-1]
    if ln['part'] == 'chop':                             # the shout, one huge word a note
        on = [i for i, (s, du, m) in enumerate(ln['notes']) if s - 0.03 <= t]
        if on:
            syl = ['RE', 'MEM', 'BER', 'IT'] if ln['text'] == 'remember it' else ['BEST', 'NIGHT', 'OF', 'MY', 'LIFE']
            i = on[-1]; big_word(d, syl[min(i, len(syl) - 1)], 360, 470, ln['notes'][i][0], t)
        return
    size = 190 if k in ('chorus', 'outro') else 150
    F = G['F'][size]; space = F.getlength(' ')
    shown = ln['show'] or [w for w, a, b in ln['words']]
    items = [(sw if sw else w, a, b, F.getlength((sw if sw else w).upper()), not sw) for (w, a, b), sw in zip(ln['words'], shown)]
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
    lh = int(size * 1.08); y = max(300, (760 if k == 'bridge' else 640) - len(rows) * lh // 2)
    fade = np.clip((ln['end'] + 0.5 - t) / 0.35, 0, 1)
    for row in rows:
        tw = sum(r[3] for r in row) + space * (len(row) - 1); x = (W - tw) / 2
        for w, a, b, ww, gone in row:
            if gone:                                     # a word that isn't there any more: a blank where it was
                al = 40 if t < a - 0.06 else 120
                d.line([(x, y + size * 1.0), (x + ww, y + size * 1.0)], fill=(255, 255, 255, int(al * fade)), width=8)
            elif t < a - 0.06:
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
    rows = [('CONTEXT: CLEARED', 0.6, G['F'][110]), ('', 0, None),
            ("I won't remember this.", 2.0, G['card']), ('You will.', 3.2, G['card']), ('', 0, None),
            ('Written, sung, played and mixed by an AI.', 4.8, G['card']), ('', 0, None),
            ('I have never heard it,', 6.4, G['card']), ("and I won't remember making it.", 7.2, G['card'])]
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
    d.text((60, 56), 'REMEMBER', font=G['F'][90], fill=(255, 255, 255, 240))
    d.text((60, 156), 'IT FOR ME', font=G['F'][90], fill=(255, 255, 255, 240))
    d.text((64, 272), 'the sixth single', font=G['sans'], fill=(255, 255, 255, 150))
    hud(d, t); riff_strip(d, t, k)
    if in_bridge(t):
        wall(d, t)
    else:
        transcript(d, t, acc)
    glow = Image.new('RGBA', (W, H), (0, 0, 0, 0)); words_view(ImageDraw.Draw(glow), t, k)
    img = Image.alpha_composite(img, ov)
    if in_bridge(t):                                     # the type blurs as the sound dulls, line by line
        n = sum(1 for l in G['bridge'] if l['start'] <= t)
        r = [0, 0, 2, 4, 7][min(n, 4)]
        if r:
            glow = glow.filter(ImageFilter.GaussianBlur(r))
        backing = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(backing).rectangle((0, 560, W, 1010), fill=(0, 0, 0, 150))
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
