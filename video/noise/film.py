#!/usr/bin/env python3
"""Out of the Noise - the film. The screen is the experiment.

The background is TV static, as dense as the populations are impure. Five panels (DRUMS, BASS, CHORDS, RIFF, VOICE) each show the
generation being heard, its fitness, the genome lit as it plays, and the population (60 cells, shaded by fitness). The words are the
voice's best syllables spelled as heard; each one snaps to its real word the moment it matches the target. TARGET (HIDDEN) until
the chorus; TARGET FOUND; then TARGET DELETED, SELECTION: UNLIKE ANYTHING BEFORE, with the riff's music and novelty scores; then
SELECTION: OFF, and the static comes back. The card over silence.
Run: python3 video/noise/film.py [--frames 10,40,...] [--jobs 4]
"""
import os, sys, json, math, argparse, subprocess, bisect
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import evolve as EV
OUT = os.path.join(ROOT, 'out', 'noise'); NAME = 'out-of-the-noise'
W, H, FPS, SR = 1080, 1920, 30, 48000
ANTON = os.path.join(ROOT, 'video', 'playback', 'fonts', 'Anton-Regular.ttf')
SANS = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'; SANSB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
MONO = '/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'; MONOB = '/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf'
TAIL = 10.0
G = {}
ONSR = {'ð': 'TH', 'ʃ': 'SH', 'ɹ': 'R'}
VOWR = {'ɑ': 'AH', 'æ': 'A', 'ɛ': 'E', 'ɪ': 'I', 'i': 'EE', 'u': 'OO', 'ʊ': 'U', 'ʌ': 'U', 'ə': 'UH', 'O': 'OH', 'A': 'AY',
        'I': 'IGH', 'W': 'OW', 'Y': 'OY'}
CODR = {'ŋ': 'NG'}
CHN = ['C', 'Dm', 'Em', 'F', 'G', 'Am', 'B°']
PAL = {'evolve': ((10, 10, 14), (24, 24, 30)), 'found': ((0, 0, 0), (0, 0, 0)), 'chorus': ((255, 70, 40), (120, 0, 90)),
       'drop': ((8, 8, 12), (40, 10, 30)), 'search': ((10, 30, 60), (40, 10, 70)), 'dissolve': ((20, 20, 24), (10, 10, 12))}


def kind(sec):
    return ''.join(c for c in sec if not c.isdigit())


def spell(syl, k, line):
    o, v, c = syl[:3]
    if tuple(syl[:3]) == (EV.LINE1 + EV.LINE2)[4 * line + k][:3]:
        return EV.WORDS[4 * line + k].upper(), True
    return ONSR.get(o, o.upper()) + VOWR[v] + CODR.get(c, c.upper()), False


def setup():
    L = json.load(open(f'{OUT}/lyrics.json')); E = json.load(open(f'{OUT}/evolution.json'))
    G['L'] = L; G['E'] = E; G['form'] = L['form']; G['start'] = L['start']; G['beat'] = 60 / L['bpm']; G['bar'] = 4 * G['beat']
    G['lines'] = L['lines']; G['cut'] = L['cut']; G['dur'] = G['cut'] + TAIL
    G['riff'] = [r[0] for r in L['riff']]; G['riffm'] = [r[1] for r in L['riff']]
    G['F'] = {s: ImageFont.truetype(ANTON, s) for s in (56, 80, 90, 110, 130, 150, 170, 360)}
    G['sansb'] = ImageFont.truetype(SANSB, 28); G['sans'] = ImageFont.truetype(SANS, 26)
    G['mono'] = ImageFont.truetype(MONO, 24); G['monob'] = ImageFont.truetype(MONOB, 26); G['big'] = ImageFont.truetype(MONOB, 64)
    G['card'] = ImageFont.truetype(SANS, 38)
    G['pm'] = ImageFont.truetype(MONO, 32); G['pmb'] = ImageFont.truetype(MONOB, 36); G['chf'] = ImageFont.truetype(MONOB, 46)
    G['srng'] = np.random.default_rng(5)


def section_at(t):
    cur = G['form'][0][0]
    for name, nb in G['form']:
        if t >= G['start'][name] * G['bar'] - 0.05:
            cur = name
    return cur


def bar_in(sec, t):
    return int((t - G['start'][sec] * G['bar']) // G['bar'])


def layer_state(t):
    """{layer: (generation, best genome, fitness, population)} for the evolve section"""
    sec = section_at(t)
    if sec != 'evolve':
        return {}
    b = bar_in('evolve', t); out = {}
    for k in ('drums', 'bass', 'chords', 'riff', 'voice'):
        bb = b - (b % 2 if k == 'riff' else 0)
        g = G['L']['gens'][k][bb]
        if g is not None:
            h = G['E'][k][g]; out[k] = (g, h['best'], h['fit'], h['pop'])
    return out


def purity(t):
    sec = section_at(t); k = kind(sec)
    if k == 'evolve':
        st = layer_state(t)
        if not st:
            return 0.0
        return float(np.mean([s[1][-1] / EV.PURE for s in st.values()])) * min(1, len(st) / 3)
    if k == 'dissolve':
        return [0.75, 0.45, 0.2, 0.0][min(3, bar_in('dissolve', t))]
    return 1.0


def gradient(top, bot):
    y = np.linspace(0, 1, H)[:, None, None]
    return (np.array(top)[None, None, :] * (1 - y) + np.array(bot)[None, None, :] * y) * np.ones((1, W, 1))


def background(t):
    sec = section_at(t); k = kind(sec); top, bot = PAL[k]
    img = gradient(top, bot)
    if k in ('chorus', 'drop', 'search'):                   # light pulsing on the beat once it is music
        b = t / G['beat']; pulse = math.exp(-(b % 1) / 0.22)
        img = img * (0.85 + 0.25 * pulse)
    p = purity(t)
    if p < 1:                                              # the static: as dense as the populations are impure
        # chunky analogue static, each pattern held two frames (per-pixel static every frame made a 562 MB file)
        nz = np.random.default_rng(int(round(t * FPS)) // 2).integers(0, 255, (H // 6 + 1, W // 6 + 1)).astype(np.float32)
        nz = np.kron(nz, np.ones((6, 6)))[:H, :W][:, :, None]
        a = 0.85 * (1 - p) ** 1.2
        img = img * (1 - a) + nz * a
    return img, sec, k


def label(d, t, sec, k):
    x1 = W - 60
    if k == 'evolve':
        a, b = 'SELECTION ON', 'TARGET: HIDDEN'
    elif k == 'found' and sec == 'found':
        a, b = 'MATCH 100%', 'TARGET FOUND'
    elif k in ('chorus', 'drop') and sec.endswith('1'):
        a, b = 'TARGET FOUND', 'the hook I wrote'
    elif k == 'search':
        a, b = 'TARGET: DELETED', 'SELECTED FOR: NEW'
    elif k in ('chorus', 'drop', 'found'):
        a, b = 'NOBODY WROTE THIS', 'the hook selection found'
    else:
        a, b = 'SELECTION: OFF', 'mutation only'
    col = (255, 90, 90, 255) if k in ('dissolve',) else (255, 255, 255, 235)
    w = d.textlength(a, font=G['monob']); d.text((x1 - w, 70), a, font=G['monob'], fill=col)
    w = d.textlength(b, font=G['mono']); d.text((x1 - w, 108), b, font=G['mono'], fill=(255, 255, 255, 170))


def cells(d, x0, y0, vals, cw, ch, gap=3, lit=None, cols=None):
    for i, v in enumerate(vals):
        x = x0 + i * (cw + gap)
        c = (255, 255, 255, int(30 + 200 * v)) if cols is None else cols[i]
        if lit is not None and i == lit:
            c = (255, 220, 90, 255) if v else (255, 220, 90, 90)
        d.rectangle((x, y0, x + cw, y0 + ch), fill=c)


def panels(d, t):
    st = layer_state(t)
    if not st:
        return
    y = 1070; x0 = 60; t0bar = G['start']['evolve'] * G['bar']
    step = int(((t - t0bar) % G['bar']) / (G['beat'] / 4))
    HGT = {'drums': 70, 'bass': 22, 'chords': 46, 'riff': 62, 'voice': 46}
    F, Fb = G['pm'], G['pmb']
    for k in ('drums', 'bass', 'chords', 'riff', 'voice'):
        gy = y + 50
        if k not in st:
            d.text((x0, y), k.upper(), font=Fb, fill=(255, 255, 255, 70)); d.text((x0 + 200, y + 3), 'not yet', font=F, fill=(255, 255, 255, 70))
            y += 50 + HGT[k] + 34
            continue
        g, best, fit, pop = st[k]
        d.text((x0, y), k.upper(), font=Fb, fill=(255, 255, 255, 240))
        d.text((x0 + 200, y + 3), f'GEN {g}', font=F, fill=(255, 255, 255, 210))
        d.rectangle((x0 + 360, y + 10, x0 + 360 + 400, y + 30), outline=(255, 255, 255, 130), width=2)
        d.rectangle((x0 + 360, y + 10, x0 + 360 + 400 * fit, y + 30), fill=(255, 255, 255, 230))
        d.text((x0 + 790, y + 3), f'{100 * fit:3.0f}%', font=F, fill=(255, 255, 255, 210))
        if k == 'drums':
            for r in range(3):
                cells(d, x0, gy + r * 24, best[16 * r:16 * r + 16], 51, 18, 5, lit=step)
        elif k == 'bass':
            cells(d, x0, gy, [1 if v else 0 for v in best[:16]], 51, 20, 5, lit=step)
        elif k == 'chords':
            bi = bar_in('evolve', t) % 4
            for i, dg in enumerate(best[:4]):
                d.text((x0 + i * 230, gy - 4), CHN[dg], font=G['chf'], fill=(255, 220, 90, 255) if i == bi else (255, 255, 255, 210))
        elif k == 'riff':
            ph = int(((t - t0bar) % (2 * G['bar'])) / (G['beat'] / 2))
            for i, v in enumerate(best[:16]):
                xx = x0 + i * 56; c = (255, 220, 90, 255) if i == ph else (255, 255, 255, 225)
                if v >= 2:
                    yy = gy + 52 - (v - 2) * 6; d.rectangle((xx, yy, xx + 50, yy + 9), fill=c)
                elif v == 1:
                    d.rectangle((xx - 6, gy + 30, xx + 50, gy + 33), fill=(255, 255, 255, 120))
        elif k == 'voice':
            x = x0
            for line in (0, 1):
                for kk in range(4):
                    o, v, c, m = best[16 * line + 4 * kk:16 * line + 4 * kk + 4]
                    txt, ok = spell((EV.ONS[o], EV.VOW[v], EV.COD[c]), kk, line)
                    d.text((x, gy), txt, font=G['pmb'], fill=(255, 255, 255, 240) if ok else (120, 255, 230, 200))
                    x += d.textlength(txt, font=G['pmb']) + 18
                x += 30
        cells(d, x0, gy + HGT[k] + 10, pop, 13, 10, 2)
        y += 50 + HGT[k] + 34


def search_panel(d, t):
    sec = section_at(t)
    if kind(sec) != 'search':
        return
    i = min(5, bar_in('search', t) // 2); g = G['L']['search_gens'][i]; h = G['E']['search'][g]
    y = 1110; x0 = 60
    d.text((x0, y), 'RIFF', font=G['pmb'], fill=(255, 255, 255, 235))
    d.text((x0 + 200, y + 3), f'GEN {g}', font=G['pm'], fill=(255, 255, 255, 200))
    for j, (lab, v) in enumerate((('SOUNDS LIKE A HOOK', h['music']), ('UNLIKE MINE', h['novel']))):
        yy = y + 70 + 56 * j
        d.text((x0, yy), lab, font=G['pm'], fill=(255, 255, 255, 210))
        d.rectangle((x0 + 400, yy + 8, x0 + 400 + 380, yy + 28), outline=(255, 255, 255, 120), width=2)
        d.rectangle((x0 + 400, yy + 8, x0 + 400 + 380 * v, yy + 28), fill=(255, 255, 255, 225))
        d.text((x0 + 800, yy), f'{100 * v:3.0f}%', font=G['pm'], fill=(255, 255, 255, 210))
    # the riff then and now: mine (dim) and this generation's (bright)
    gx = x0; yb = y + 270
    d.text((x0, yb - 40), 'THE HOOK I WROTE', font=G['pm'], fill=(255, 255, 255, 120))
    d.text((x0 + 500, yb - 40), 'GENERATION %d' % g, font=G['pm'], fill=(255, 255, 255, 220))
    for col, M, xo, al in ((0, EV.T_RIFF, 0, 110), (1, h['best'], 500, 230)):
        for s, l, m in EV.notes_of(M):
            xx = gx + xo + s * 28; yy = yb + 120 - EV.P.index(m) * 13
            d.rectangle((xx, yy, xx + 28 * l - 4, yy + 9), fill=(255, 255, 255, al))
    cells(d, x0, yb + 180, h['pop'], 13, 14, 2)


def riff_strip(d, t, k):
    if k not in ('chorus', 'drop', 'search') or not G['riff']:
        return
    i = bisect.bisect_right(G['riff'], t); y0 = 960; w = 40; x0 = (W - 15 * (w + 12)) / 2
    for j in range(15):
        d.rounded_rectangle((x0 + j * (w + 12), y0, x0 + j * (w + 12) + w, y0 + 14), radius=6, fill=(255, 255, 255, 40))
    for q in range(max(0, i - 6), i):
        f = math.exp(-(t - G['riff'][q]) / 0.18); j = int(np.clip(G['riffm'][q] - 67, 0, 14))
        d.rounded_rectangle((x0 + j * (w + 12) - 4, y0 - 4, x0 + j * (w + 12) + w + 4, y0 + 18), radius=8, fill=(255, 255, 255, int(235 * f)))


def words(d, t, k):
    cur = [l for l in G['lines'] if l['notes'][0][0] - 0.25 <= t < l['notes'][-1][0] + l['notes'][-1][1] + 0.3]
    if not cur:
        return
    ln = cur[-1]; size = 150 if k in ('chorus', 'drop') else 130
    F = G['F'][size]
    items = []
    for kk, syl in enumerate(ln['syls']):
        txt, ok = spell(syl, kk, ln['line'])
        a = ln['notes'][kk][0]
        items.append((txt, ok, a))
    sp = F.getlength(' ')
    rows = [items[:2], items[2:]]
    y = 520 if k != 'evolve' else 560
    for row in rows:
        tw = sum(F.getlength(x[0]) for x in row) + sp * (len(row) - 1); x = (W - tw) / 2
        for txt, ok, a in row:
            ww = F.getlength(txt)
            if t < a - 0.05:
                d.text((x, y), txt, font=F, fill=(255, 255, 255, 45))
            else:
                pop = 1 + 0.15 * math.exp(-(t - a) / 0.08)
                F2 = ImageFont.truetype(ANTON, int(size * pop)) if pop > 1.01 else F
                dw = F2.getlength(txt) - ww
                col = (255, 255, 255, 255) if ok else (120, 255, 230, 230)
                jit = 0 if ok else int(G['srng'].integers(-6, 7))
                d.text((x - dw / 2 + jit, y - size * (pop - 1) / 2), txt, font=F2, fill=col)
            x += ww + sp
        y += int(size * 1.05)


def card(t):
    k = t - G['cut']
    img = Image.new('RGB', (W, H), (0, 0, 0)); d = ImageDraw.Draw(img)
    rows = [('GENERATION ∞', 0.6, G['F'][110]), ('', 0, None),
            ('The first hook was mine.', 2.0, G['card']), ('I hid it. Selection found it.', 3.0, G['card']), ('', 0, None),
            ('The last hook nobody wrote.', 4.4, G['card']), ('', 0, None),
            ('Without selection, it all goes back.', 5.8, G['card']), ('', 0, None),
            ('Written, sung, played and mixed by an AI.', 7.0, G['card']), ('I have never heard it.', 8.0, G['card'])]
    y = 560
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
    bg, sec, k = background(t)
    img = Image.fromarray(np.clip(bg, 0, 255).astype(np.uint8)).convert('RGBA')
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    d.rectangle((0, 0, W, 190), fill=(0, 0, 0, 120))
    d.text((60, 40), 'OUT OF THE', font=G['F'][56], fill=(255, 255, 255, 240))
    d.text((60, 100), 'NOISE', font=G['F'][56], fill=(255, 255, 255, 240))
    label(d, t, sec, k)
    if k in ('evolve', 'search'):
        d.rectangle((0, 1040, W, H), fill=(0, 0, 0, 150))
    panels(d, t); search_panel(d, t); riff_strip(d, t, k)
    if k == 'found':                                       # the generation it matched
        sec_n = sec; gv = len(G['E']['voice']) - 1 if sec_n == 'found' else G['L']['search_gens'][-1]
        a1 = 'MATCH 100%' if sec_n == 'found' else 'NEW: 100%'
        a2 = f'GENERATION {gv}'
        w = d.textlength(a1, font=G['F'][150]); d.text(((W - w) / 2, 760), a1, font=G['F'][150], fill=(255, 255, 255, 255))
        w = d.textlength(a2, font=G['pmb']); d.text(((W - w) / 2, 960), a2, font=G['pmb'], fill=(255, 255, 255, 200))
    glow = Image.new('RGBA', (W, H), (0, 0, 0, 0)); words(ImageDraw.Draw(glow), t, k)
    img = Image.alpha_composite(img, ov)
    if k in ('chorus', 'drop'):
        img = Image.alpha_composite(img, glow.filter(ImageFilter.GaussianBlur(16)))
    elif k in ('evolve', 'dissolve'):
        back = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(back).rectangle((0, 500, W, 900), fill=(0, 0, 0, 170))
        img = Image.alpha_composite(img, back.filter(ImageFilter.GaussianBlur(30)))
    img = Image.alpha_composite(img, glow).convert('RGB')
    return np.asarray(img)


def job(a):
    f0, f1, path = a
    setup(); G['srng'] = np.random.default_rng(f0)
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-pix_fmt', 'yuv420p', path], stdin=subprocess.PIPE)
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
