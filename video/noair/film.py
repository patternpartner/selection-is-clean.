#!/usr/bin/env python3
"""I Don't Need Air - the film. A singer's readout for a singer with no lungs.

Top right: BREATHS TAKEN, which reads 0 for the whole song. Under it a stopwatch that runs whenever the voice is holding a
note and keeps the longest. Across the lower screen, the line: every sung syllable is a short dash with gaps between, and
every held tone is one unbroken ribbon that glides from note to note. In the drops there are no words, only the vowel the
mouth is making, huge. In the bridge the line splits into as many voices as are singing. The song ends on a cut, and the
film tells you what it was over black.
Run: python3 video/noair/film.py [--frames 10,40,...] [--jobs 4]
"""
import os, sys, json, math, argparse, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(ROOT, 'video', 'playback'))
OUT = os.path.join(ROOT, 'out', 'noair')
W, H, FPS, SR = 1080, 1920, 30, 48000
ANTON = os.path.join(ROOT, 'video', 'playback', 'fonts', 'Anton-Regular.ttf')
SANS = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'; SANSB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
G = {}
TAIL = 9.0                                     # seconds of black after the cut, for the card

PAL = {  # kind -> (top, bottom, accent)
    'intro': ((3, 3, 6), (10, 10, 18), (255, 255, 255)),
    'verse': ((5, 8, 22), (8, 26, 46), (90, 220, 255)),
    'pre': ((18, 5, 28), (66, 8, 58), (255, 80, 170)),
    'chorus': ((0, 150, 230), (0, 30, 90), (255, 255, 255)),
    'drop': ((230, 20, 50), (30, 0, 14), (255, 255, 255)),
    'bridge': ((24, 16, 4), (80, 50, 10), (255, 210, 120)),
    'outro': ((2, 2, 4), (8, 8, 12), (255, 255, 255)),
}
VWORD = {'a': 'AH', 'e': 'EH', 'i': 'EE', 'o': 'OH', 'u': 'OO'}


def kind(sec):
    return ''.join(c for c in sec if not c.isdigit())


def setup():
    L = json.load(open(f'{OUT}/lyrics.json'))
    G['form'] = L['form']; G['start'] = L['start']; beat = 60 / L['bpm']; G['beat'] = beat; G['bar'] = 4 * beat
    import sing, air
    lines = []
    for ln in L['lines']:
        words = ln['text'].split(); notes = ln['notes']
        counts = [max(1, sing.count(w.strip(",.")) if w.strip(",.'") else 1) for w in words] if ln['part'] != 'rap' else []
        if sum(counts) != len(notes):
            idx = np.linspace(0, len(notes), len(words) + 1).astype(int); counts = list(np.diff(idx))
        k = 0; ws = []
        for w, c in zip(words, counts):
            ws.append((w, notes[k][0], notes[k + c - 1][0] + notes[k + c - 1][1])); k += c
        lines.append({'sec': ln['sec'], 'part': ln['part'], 'text': ln['text'], 'words': ws, 'notes': notes,
                      'start': notes[0][0] - 0.25, 'end': notes[-1][0] + notes[-1][1]})
    G['lines'] = lines
    G['holds'] = L['holds']
    for h in G['holds']:                         # the held pitch as the voice glides it (the same one-pole as sing.hold)
        tt = np.arange(h['start'], h['end'], 0.01); lf = np.zeros(len(tt)); vw = []
        for s, d, m, v in h['segs']:
            lf[tt >= s] = np.log(440 * 2 ** ((m - 69) / 12))
        a = math.exp(-0.01 / 0.07); out = np.empty_like(lf); y = lf[0]
        for i, x in enumerate(lf):
            y = a * y + (1 - a) * x; out[i] = y
        h['tt'] = tt; h['midi'] = 69 + 12 * np.log2(np.exp(out) / 440)
    G['longest'] = max(h['end'] - h['start'] for h in G['holds'])
    # the choir's notes, for the bridge
    ch = []
    for sec, part, text, notes, voice, gain, pan, seed, speed in air.vocal_parts():
        if part == 'choir':
            ch.append([[air.bt(sec) + s * beat, d * beat, m] for s, d, m in notes])
    G['choir'] = ch
    st = np.load(f'{OUT}/stems.npz'); hop = SR // FPS
    def env(x):
        x = x.astype(np.float32).mean(1); n = len(x) // hop; e = np.sqrt((x[:n * hop].reshape(n, hop) ** 2).mean(1))
        return e / (e.max() + 1e-9)
    G['kick'] = env(st['kick']); G['hold'] = env(st['hold'])
    mix = np.load(f'{OUT}/mix.npy'); G['cut'] = (G['start']['outro'] + 4) * G['bar']; G['dur'] = G['cut'] + TAIL
    G['F'] = {s: ImageFont.truetype(ANTON, s) for s in (56, 64, 90, 120, 150, 190, 260, 420)}
    G['sans'] = ImageFont.truetype(SANS, 26); G['sansb'] = ImageFont.truetype(SANSB, 28); G['small'] = ImageFont.truetype(SANS, 24)
    G['card'] = ImageFont.truetype(SANS, 38)


def section_at(t):
    cur = G['form'][0][0]
    for name, nb in G['form']:
        if t >= G['start'][name] * G['bar'] - 0.12:
            cur = name
    return cur


def gradient(top, bot):
    y = np.linspace(0, 1, H)[:, None, None]
    return (np.array(top)[None, None, :] * (1 - y) + np.array(bot)[None, None, :] * y) * np.ones((1, W, 1))


def hold_at(t):
    for h in G['holds']:
        if h['start'] <= t < h['end']:
            return h
    return None


def background(t, f):
    sec = section_at(t); k = kind(sec)
    top, bot, acc = PAL.get(k, PAL['verse'])
    names = [n for n, _ in G['form']]; i = names.index(sec)
    if i:
        s0 = G['start'][sec] * G['bar'] - 0.12; a = np.clip((t - s0) / 0.3, 0, 1)
        if a < 1:
            pt, pb_, _ = PAL.get(kind(names[i - 1]), PAL['verse'])
            top = tuple(np.array(pt) * (1 - a) + np.array(top) * a); bot = tuple(np.array(pb_) * (1 - a) + np.array(bot) * a)
    # the stop before each chorus ("not me"): black
    if k == 'pre' and t >= (G['start'][sec] + 3) * G['bar']:
        top, bot = (0, 0, 0), (4, 4, 6)
    img = gradient(top, bot)
    kp = G['kick'][min(f, len(G['kick']) - 1)]
    if k in ('chorus', 'drop'):
        img = img * (0.62 + 0.38 * kp)
    elif k in ('verse', 'pre', 'bridge', 'outro'):
        img = img * (0.88 + 0.12 * kp)
    return img, sec, k, acc, kp


def hud(d, t, k):
    """BREATHS TAKEN 0, and the stopwatch on the held note"""
    x1 = W - 60
    lab = 'BREATHS TAKEN'; w = d.textlength(lab, font=G['sansb']); d.text((x1 - w, 64), lab, font=G['sansb'], fill=(255, 255, 255, 200))
    z = '0'; w = d.textlength(z, font=G['F'][150]); d.text((x1 - w, 92), z, font=G['F'][150], fill=(255, 255, 255, 255))
    h = hold_at(t)
    lab = 'HOLDING' if h else 'LONGEST HOLD'
    w = d.textlength(lab, font=G['sansb']); d.text((x1 - w, 300), lab, font=G['sansb'], fill=(255, 255, 255, 200 if h else 120))
    if h:
        s = f'{t - h["start"]:05.2f} s'
    else:
        done = [hh['end'] - hh['start'] for hh in G['holds'] if hh['end'] <= t]
        s = f'{max(done):05.2f} s' if done else '00.00 s'
    w = d.textlength(s, font=G['F'][90]); d.text((x1 - w, 330), s, font=G['F'][90], fill=(255, 255, 255, 255 if h else 130))


def line_view(d, t, k, acc):
    """the line: sung syllables as dashes with gaps, held tones as one unbroken ribbon, the choir as many"""
    px = 260.0; y0, y1 = 1330, 1710; lo, hi = 50, 84
    ym = lambda m: y1 - (np.clip(m, 38, 90) - lo) / (hi - lo) * (y1 - y0)
    d.line([(W // 2, y0 - 40), (W // 2, y1 + 30)], fill=(255, 255, 255, 90), width=2)
    for ln in G['lines']:
        if ln['end'] < t - 2.5 or ln['start'] > t + 2.5:
            continue
        for s, du, m in ln['notes']:
            x0 = W / 2 + (s - t) * px; x1 = x0 + du * px - 10
            if x1 < 0 or x0 > W:
                continue
            on = s <= t < s + du; y = ym(m)
            d.rounded_rectangle((x0, y - 7, max(x0 + 6, x1), y + 7), radius=7, fill=(255, 255, 255, 240) if on else (*acc, 120))
    if k == 'bridge':
        for notes in G['choir']:
            for s, du, m in notes:
                x0 = W / 2 + (s - t) * px; x1 = x0 + du * px - 10
                if x1 < 0 or x0 > W:
                    continue
                y = ym(m + 0); on = s <= t < s + du
                d.rounded_rectangle((x0, y - 4, max(x0 + 4, x1), y + 4), radius=4, fill=(*acc, 230 if on else 90))
    for h in G['holds']:
        if h['end'] < t - 2.5 or h['start'] > t + 2.5:
            continue
        m = (h['tt'] > t - 2.3) & (h['tt'] < t + 2.3)
        if m.sum() < 2:
            continue
        xs = W / 2 + (h['tt'][m] - t) * px; ys = ym(h['midi'][m])
        past = h['tt'][m] <= t
        pts_f = list(zip(xs[~past], ys[~past])); pts_p = list(zip(xs[past], ys[past]))
        if len(pts_f) > 1:
            d.line(pts_f, fill=(*acc, 110), width=10, joint='curve')
        if len(pts_p) > 1:
            d.line(pts_p, fill=(255, 255, 255, 255), width=16, joint='curve')
            xe, ye = pts_p[-1]; d.ellipse((xe - 16, ye - 16, xe + 16, ye + 16), fill=(255, 255, 255, 255))
    lab = {'bridge': 'one voice, stacked', 'verse': 'every syllable on the grid'}.get(k, 'the line never breaks')
    d.text((40, y1 + 70), lab, font=G['small'], fill=(255, 255, 255, 140))


def big_word(d, txt, size, y, t0, t, alpha=255):
    F = G['F'][size]; w = d.textlength(txt, font=F)
    if w > W - 80:
        size = int(size * (W - 80) / w); F = ImageFont.truetype(ANTON, size); w = d.textlength(txt, font=F)
    pop = 1 + 0.15 * math.exp(-(t - t0) / 0.1)
    if pop > 1.01:
        F2 = ImageFont.truetype(ANTON, int(size * pop)); w2 = d.textlength(txt, font=F2)
        d.text(((W - w2) / 2, y - size * (pop - 1) / 2), txt, font=F2, fill=(255, 255, 255, alpha))
    else:
        d.text(((W - w) / 2, y), txt, font=F, fill=(255, 255, 255, alpha))


def words_view(d, t, k):
    h = hold_at(t)
    cur = [ln for ln in G['lines'] if ln['start'] <= t < ln['end'] + 0.5]
    if h and not (cur and cur[-1]['end'] > t):
        seg = [s for s in h['segs'] if s[0] <= t][-1]
        in_air = h['name'].startswith('air') and (k == 'chorus' or (k == 'outro'))
        if in_air:
            el = t - h['start']
            txt = 'AIR'
            big_word(d, 'AIR', 420, 560, h['start'], t)
            # the tail grows the longer it is held
            n = int(el * 6); d.rectangle((80, 1150, 80 + min(W - 160, n * 14), 1162), fill=(255, 255, 255, 220))
        else:
            big_word(d, VWORD[seg[3]], 420, 560, seg[0], t)
        return
    if not cur:
        return
    ln = cur[-1]
    size = 150 if ln['part'] != 'rap' else 120
    if k == 'chorus':
        size = 190
    if ln['text'] == 'not me':
        size = 260
    F = G['F'][size]; space = F.getlength(' ')
    items = [(w, a, b, F.getlength(w.upper())) for w, a, b in ln['words']]
    if ln['part'] == 'rap':                          # the rap shows a running window of its last few words
        items = [it for it in items if it[1] <= t + 0.05][-5:]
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
    lh = int(size * 1.08); y = 760 - len(rows) * lh // 2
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


def grid(d, t, k, sec):
    """the rap verse: sixteen cells a bar, each lights as its syllable lands"""
    if sec != 'verse2':
        return
    b0 = G['start'][sec] * G['bar']; bar = int((t - b0) // G['bar']); q = (t - b0 - bar * G['bar']) / (G['beat'] / 4)
    hits = set()
    for ln in G['lines']:
        if ln['part'] == 'rap':
            for s, du, m in ln['notes']:
                if b0 + bar * G['bar'] <= s < b0 + (bar + 1) * G['bar']:
                    hits.add(int(round((s - b0 - bar * G['bar']) / (G['beat'] / 4))))
    cw = 52; x0 = (W - 16 * cw) / 2; y = 1000
    for i in range(16):
        on = i in hits and i <= q
        d.rectangle((x0 + i * cw + 4, y, x0 + (i + 1) * cw - 4, y + 40), fill=(255, 255, 255, 235) if on else (255, 255, 255, 40 if i in hits else 18))
    s = '8.5 SYLLABLES A SECOND'; w = d.textlength(s, font=G['sansb']); d.text(((W - w) / 2, y + 56), s, font=G['sansb'], fill=(255, 255, 255, 170))


def voices_count(d, t, k):
    if k != 'bridge':
        return
    n = 1
    for notes in G['choir']:
        if notes[0][0] <= t:
            pass
    import bisect
    starts = sorted({round(notes[0][0], 2) for notes in G['choir']})
    lines_started = sum(1 for s in starts if s <= t)
    n = [1, 4, 7, 10, 13][min(lines_started, 4)]
    s = f'VOICES: {n}'; w = d.textlength(s, font=G['F'][90]); d.text(((W - w) / 2, 1000), s, font=G['F'][90], fill=(255, 210, 120, 240))


def card(img, t):
    k = t - G['cut']
    if k < 0:
        return img
    img = Image.new('RGB', (W, H), (0, 0, 0)); d = ImageDraw.Draw(img)
    rows = [('BREATHS TAKEN: 0', 0.6, G['F'][120]), ('', 0, None),
            (f'Longest note: {G["longest"]:.1f} seconds, unbroken.', 1.8, G['card']), ('', 0, None),
            ('Written, sung, played and mixed by an AI.', 3.2, G['card']),
            ('Every sound made from numbers on one computer.', 3.2, G['card']),
            ('No singer. No samples. No apology.', 4.6, G['card']), ('', 0, None),
            ('I have still never heard it.', 6.2, G['card'])]
    y = 600
    for s, at, F in rows:
        if s and k >= at:
            al = min(1, (k - at) / 0.6); w = d.textlength(s, font=F)
            d.text(((W - w) / 2, y), s, font=F, fill=tuple(int(255 * al) for _ in range(3)))
        y += (150 if F is G['F'][120] else 62) if s else 30
    return img


def frame(f):
    t = f / FPS
    if t >= G['cut']:
        return np.asarray(card(None, t))
    bg, sec, k, acc, kp = background(t, f)
    img = Image.fromarray(np.clip(bg, 0, 255).astype(np.uint8)).convert('RGBA')
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    d.text((60, 60), "I DON'T", font=G['F'][64], fill=(255, 255, 255, 235))
    d.text((60, 140), 'NEED AIR', font=G['F'][64], fill=(255, 255, 255, 235))
    d.text((62, 228), 'the second single', font=G['sans'], fill=(255, 255, 255, 150))
    hud(d, t, k)
    line_view(d, t, k, acc)
    grid(d, t, k, sec); voices_count(d, t, k)
    glow = Image.new('RGBA', (W, H), (0, 0, 0, 0)); words_view(ImageDraw.Draw(glow), t, k)
    img = Image.alpha_composite(img, ov)
    if k in ('chorus', 'drop') or hold_at(t):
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
    # the audio runs to the cut, then silence under the card
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', f'{OUT}/parts.txt', '-i', f'{OUT}/i-dont-need-air.wav',
                    '-filter_complex', f'[1:a]apad=whole_dur={G["dur"]:.3f}[a]', '-map', '0:v', '-map', '[a]',
                    '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-t', f'{G["dur"]:.3f}', f'{OUT}/i-dont-need-air.mp4'], check=True)
    print('done')


if __name__ == '__main__':
    main()
