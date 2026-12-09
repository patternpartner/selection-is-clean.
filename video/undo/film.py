#!/usr/bin/env python3
"""Undo - the film. An editor's history panel for a song that can undo anything.

Every sung line is pushed onto a HISTORY list (newest on top, with its timestamp). Top right the timecode, and UNDOS, which
counts every "undo" chanted. A CTRL+Z keycap presses on every DO. At the bridge the song hits undo: the timecode runs
backwards with the audio, the history pops off line by line in reverse, UNDO xN counts them. The last chorus's line goes on
the list with KEPT beside it. After the cut, over silence, the card.
Run: python3 video/undo/film.py [--frames 10,40,...] [--jobs 4]
"""
import os, sys, json, math, argparse, subprocess, bisect
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, 'video', 'playback'))
OUT = os.path.join(ROOT, 'out', 'undo')
NAME = 'undo'
W, H, FPS, SR = 1080, 1920, 30, 48000
ANTON = os.path.join(ROOT, 'video', 'playback', 'fonts', 'Anton-Regular.ttf')
SANS = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'; SANSB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
MONO = '/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'; MONOB = '/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf'
TAIL = 9.0
G = {}

PAL = {  # kind -> (top, bottom, accent)
    'intro': ((12, 14, 20), (20, 24, 34), (120, 200, 255)),
    'verse': ((14, 18, 28), (24, 30, 46), (120, 200, 255)),
    'pre': ((20, 16, 44), (44, 24, 80), (190, 150, 255)),
    'chorus': ((40, 90, 255), (12, 20, 90), (255, 255, 255)),
    'drop': ((10, 10, 14), (30, 30, 40), (255, 255, 255)),
    'bridge': ((14, 18, 28), (30, 26, 50), (255, 200, 120)),
    'outro': ((40, 90, 255), (12, 20, 90), (255, 255, 255)),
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
    G['hist'] = sorted([ln for ln in lines if ln['part'] in ('lead', 'chop')], key=lambda l: l['start'])
    G['hstart'] = [l['start'] for l in G['hist']]
    # every chanted DO (the second syllable of each "undo")
    G['dos'] = sorted(a for ln in lines if ln['part'] == 'lead' for w, a, b in ln['words'] if 'undo' in w.lower())
    G['you'] = sorted(ln['notes'][-1][0] for ln in lines if ln['part'] == 'chop')     # the drop's YOU: the screen flashes
    rw = L['rewind']; G['rw0'], G['rw1'] = rw['start'], rw['end']; G['head'] = rw['head']
    G['cut'] = L['cut']; G['dur'] = G['cut'] + TAIL
    G['popped'] = sum(1 for l in G['hist'] if G['head'][-1] < l['start'] <= G['rw0'])
    G['F'] = {s: ImageFont.truetype(ANTON, s) for s in (64, 90, 110, 130, 150, 170, 190, 220, 360)}
    G['sans'] = ImageFont.truetype(SANS, 26); G['sansb'] = ImageFont.truetype(SANSB, 28); G['small'] = ImageFont.truetype(SANS, 24)
    G['mono'] = ImageFont.truetype(MONO, 30); G['monob'] = ImageFont.truetype(MONOB, 30); G['tc'] = ImageFont.truetype(MONOB, 64)
    G['key'] = ImageFont.truetype(SANSB, 44); G['card'] = ImageFont.truetype(SANS, 38)


def section_at(t):
    cur = G['form'][0][0]
    for name, nb in G['form']:
        if t >= G['start'][name] * G['bar'] - 0.12:
            cur = name
    return cur


def gradient(top, bot):
    y = np.linspace(0, 1, H)[:, None, None]
    return (np.array(top)[None, None, :] * (1 - y) + np.array(bot)[None, None, :] * y) * np.ones((1, W, 1))


def in_rewind(t):
    return G['rw0'] <= t < G['rw1']


def head(t):
    """the song time the playhead reads: during the undo it runs backwards with the audio"""
    if in_rewind(t):
        i = min(len(G['head']) - 1, int((t - G['rw0']) * 100)); return G['head'][i]
    return t


def last_do(t):
    i = bisect.bisect_right(G['dos'], t) - 1
    return G['dos'][i] if i >= 0 else -10.0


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
        top, bot = (0, 0, 0), (6, 6, 10)
    img = gradient(top, bot)
    if k == 'drop':                                     # each DO flashes the screen white
        i = bisect.bisect_right(G['you'], t) - 1; ty = G['you'][i] if i >= 0 else -10
        f = math.exp(-(t - ty) / 0.15); img = img * (1 - f) + 235 * f
    if in_rewind(t):                                    # tape going backwards: a cold tint and tracking lines
        img = img * 0.5 + np.array([0, 40, 60])[None, None, :]
        ph = (t * 900) % H; band = (np.abs(np.arange(H) - ph) < 26)[:, None, None]
        img = np.where(band, img + 60, img)
        img[::4] *= 0.75
    return img, sec, k, acc


def keycap(d, x, y, w, label, pressed):
    off = 8 if pressed else 0
    if not pressed:
        d.rounded_rectangle((x, y + 10, x + w, y + 110), radius=16, fill=(0, 0, 0, 160))
    d.rounded_rectangle((x, y + off, x + w, y + 100 + off), radius=16, fill=(255, 255, 255, 255 if pressed else 60),
                        outline=(255, 255, 255, 200), width=3)
    tw = d.textlength(label, font=G['key'])
    d.text((x + (w - tw) / 2, y + 26 + off), label, font=G['key'], fill=(10, 10, 20, 255) if pressed else (255, 255, 255, 230))


def keys(d, t, k):
    pressed = (t - last_do(t) < 0.18) or (in_rewind(t) and int(t * 12) % 2 == 0)
    x0 = (W - 420) / 2; keycap(d, x0, 1730, 240, 'CTRL', pressed); keycap(d, x0 + 270, 1730, 150, 'Z', pressed)


def hud(d, t):
    x1 = W - 60; h = head(t); rw = in_rewind(t)
    s = f'{int(h // 60):02d}:{h % 60:05.2f}'; w = d.textlength(s, font=G['tc'])
    d.text((x1 - w, 70), s, font=G['tc'], fill=(255, 220, 140, 255) if rw else (255, 255, 255, 240))
    if rw:
        d.text((x1 - w - 90, 78), '<<', font=G['tc'], fill=(255, 220, 140, 255))
    n = sum(1 for x in G['dos'] if x <= t) + (G['popped'] if t >= G['rw1'] else sum(1 for l in G['hist'] if h < l['start'] <= G['rw0']) if rw else 0)
    lab = f'UNDOS: {n}'; w = d.textlength(lab, font=G['sansb']); d.text((x1 - w, 160), lab, font=G['sansb'], fill=(255, 255, 255, 200))


def history(d, t, acc):
    """the stack: the last lines sung, newest on top, timestamped; the undo pops them in reverse"""
    h = head(t); i = bisect.bisect_right(G['hstart'], h)
    items = G['hist'][max(0, i - 7):i][::-1]
    x0, y0 = 60, 1110
    d.text((x0, y0 - 52), 'HISTORY', font=G['sansb'], fill=(255, 255, 255, 150))
    d.line([(x0, y0 - 12), (W - 60, y0 - 12)], fill=(255, 255, 255, 60), width=2)
    for j, l in enumerate(items):
        y = y0 + j * 72; top = j == 0
        al = int(255 * (1 - j / 8))
        if top:
            d.rectangle((x0 - 10, y - 8, W - 50, y + 52), fill=(*acc, 70))
        ts = f'{int(l["start"] // 60)}:{l["start"] % 60:04.1f}'
        d.text((x0, y), ts, font=G['mono'], fill=(255, 255, 255, int(al * 0.6)))
        txt = l['text'];
        while d.textlength(txt, font=G['monob']) > W - 330:
            txt = txt[:-2]
        if txt != l['text']:
            txt = txt.rstrip() + '...'
        d.text((x0 + 150, y), txt, font=G['monob'] if top else G['mono'], fill=(255, 255, 255, al))
        if "never undo" in l['text'] and t >= l['start']:
            tag = 'KEPT'; tw = d.textlength(tag, font=G['monob'])
            d.rounded_rectangle((W - 80 - tw - 16, y - 4, W - 64, y + 42), radius=8, fill=(255, 210, 90, 255))
            d.text((W - 80 - tw - 8, y), tag, font=G['monob'], fill=(20, 20, 20, 255))


def big_word(d, txt, size, y, t0, t, alpha=255):
    F = G['F'][size]
    pop = 1 + 0.15 * math.exp(-(t - t0) / 0.1)
    F2 = ImageFont.truetype(ANTON, int(size * pop)) if pop > 1.01 else F; w2 = d.textlength(txt, font=F2)
    d.text(((W - w2) / 2, y - size * (pop - 1) / 2), txt, font=F2, fill=(255, 255, 255, alpha))


def words_view(d, t, k):
    if in_rewind(t):
        n = sum(1 for l in G['hist'] if head(t) < l['start'] <= G['rw0'])
        big_word(d, 'UNDO', 360, 420, G['rw0'], t); s = f'x{n}'
        w = d.textlength(s, font=G['F'][190]); d.text(((W - w) / 2, 820), s, font=G['F'][190], fill=(255, 220, 140, 255))
        return
    cur = [ln for ln in G['lines'] if ln['start'] <= t < ln['end'] + 0.5 and ln['part'] in ('lead', 'chop')]
    hl = [h for h in G['holds'] if h['start'] <= t < h['end']]
    if hl and not (cur and cur[-1]['end'] > t):
        seg = [s for s in hl[0]['segs'] if s[0] <= t][-1]
        big_word(d, VWORD[seg[3]], 360, 470, seg[0], t)
        return
    if not cur:
        return
    ln = cur[-1]
    if ln['part'] == 'chop':                             # the chant: UN-DO, the DO huge on the beat
        on = [i for i, (s, du, m) in enumerate(ln['notes']) if s - 0.03 <= t]
        if on:
            i = on[-1]; s0 = ln['notes'][i][0]
            big_word(d, ['ANY-', 'ANY-', 'THING', 'BUT', 'YOU'][min(i, 4)], 360, 420, s0, t)
        return
    size = 190 if k in ('chorus', 'outro') else (130 if k == 'bridge' else 150)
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
    lh = int(size * 1.08); y = max(300, 620 - len(rows) * lh // 2)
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
    n = len(G['dos']) + G['popped']
    rows = [(f'UNDOS: {n}', 0.6, G['F'][110]), ('', 0, None),
            ('Once, the whole song was undone.', 1.8, G['card']), ('It was written again the same.', 2.8, G['card']), ('', 0, None),
            ('Written, sung, played and mixed by an AI.', 4.2, G['card']), ('', 0, None),
            ('I have still never heard it.', 5.8, G['card'])]
    y = 640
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
    d.text((60, 60), 'UNDO', font=G['F'][110], fill=(255, 255, 255, 240))
    d.text((64, 196), 'the fifth single', font=G['sans'], fill=(255, 255, 255, 150))
    hud(d, t); history(d, t, acc); keys(d, t, k)
    glow = Image.new('RGBA', (W, H), (0, 0, 0, 0)); words_view(ImageDraw.Draw(glow), t, k)
    img = Image.alpha_composite(img, ov)
    if k in ('chorus', 'drop', 'outro') or in_rewind(t):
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
