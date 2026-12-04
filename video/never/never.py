#!/usr/bin/env python3
"""Never Before - the universe's discoveries played as rhythms.

A five-input function is a 32-bit truth table, and 32 steps are two bars of sixteenths: bit i of the table is step i (row i is
the input assignment whose bits are i). Every rhythm here is a function a creature computed FOR THE FIRST TIME in its world (the
lifetime record of a real run: video/universe_voices.js, seed 3). Only the first 1,000 ticks are used: after that the world opened
a sixth input and a logged key is a hash of a wider table, not a rhythm (the record's third field is how many inputs a function
DEPENDS on, not how wide it is, so filtering on it is not enough; checked: all 48,618 keys before tick 1,000 grade exactly as
their own truth tables under lab/port/sz5.js, and most later ones do not). Five voices a phrase (kick, snare, hats, bass, melody),
each a different function. The deeper a function (the engine's grade: an upper bound on its NAND formula size), the less regular
its rhythm. The ORDER is mine: the piece climbs from the simplest the universe found to the deepest.
Run: python3 video/never/never.py [--frames 10,60,120] [--audio-only]
"""
import argparse, json, os, subprocess, sys
import numpy as np
from scipy import signal
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, 'video', 'sand'))
import sand as SY        # the synth voices (pluck, bass, pad, fm_lead, drum)

OUT = os.path.join(ROOT, 'out', 'never')
RUN = os.path.join(ROOT, 'out', 'tree', 'seed3', 'records.jsonl')
FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
MONO = '/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'
SR = SY.SR
BPM = 116; STEP = 60 / BPM / 4; PHRASE = 32 * STEP
NPH = 32
OPEN6 = 1000      # seed 3 opened its sixth input at tick 1,000
INTRO = 2 * PHRASE
SONG = INTRO + NPH * PHRASE + 3.0
CARD = 8.0
DUR = SONG + CARD
W, H, FPS = 1080, 1920, 30
VOICES = ['kick', 'snare', 'hats', 'bass', 'melody']
POP = {'kick': (4, 12), 'snare': (3, 9), 'hats': (8, 24), 'bass': (5, 14), 'melody': (8, 20)}
CHORDS = [('Am', 45, [57, 60, 64]), ('F', 41, [53, 57, 60]), ('C', 48, [48, 52, 55]), ('G', 43, [55, 59, 62])]
PENTA = [57, 60, 62, 64, 67, 69, 72, 74]       # A minor pentatonic, A3 up


def load():
    R = [json.loads(l) for l in open(RUN)]
    fns = {}
    for r in R:
        if r['tick'] >= OPEN6:
            break
        for k, z, m in r['fn']:
            if k not in fns:
                fns[k] = (z, r['tick'])
    return fns, len(R)


def plan(fns):
    by = {}
    for k, (z, tk) in fns.items():
        by.setdefault(z, []).append((k, tk))
    sizes = sorted(by)
    rng = np.random.default_rng(116)
    used = set(); phrases = []
    for p in reversed(range(NPH)):        # the deepest phrase chooses first: the rarest sizes go to the end
        target = 1 + (p / (NPH - 1)) * (max(sizes) - 1)
        ph = {}
        for v in VOICES:
            lo, hi = POP[v] if p < NPH - 3 else (3, 29)     # the deepest few are rare: any density will do
            # the nearest size with a candidate of the right density, not used before (a kick likes its downbeat)
            for z in sorted(sizes, key=lambda s: abs(s - target)):
                cand = [(k, tk) for k, tk in by[z] if lo <= bin(k).count('1') <= hi and k not in used]
                if v == 'kick':
                    c2 = [c for c in cand if c[0] & 1]
                    cand = c2 or cand
                if cand:
                    k, tk = cand[int(rng.integers(len(cand)))]
                    used.add(k); ph[v] = (k, z, tk); break
        phrases.append(ph)
    return phrases[::-1]


def bits(k):
    return [(k >> i) & 1 for i in range(32)]


def render_audio(phrases):
    n = int(DUR * SR) + SR * 2
    bus = {v: np.zeros(n) for v in ('drums', 'bass', 'lead', 'chords')}
    def put(b, t, y):
        i = int(t * SR); y = y[:n - i]; bus[b][i:i + len(y)] += y
    # the intro: the pad alone, then the first phrase's kick alone
    for p in range(-2, NPH):
        t0 = INTRO + p * PHRASE
        for bar in range(2):
            name, root, tones = CHORDS[((p + 2) * 2 + bar) % 4]
            for m in tones:
                put('chords', t0 + bar * 16 * STEP, SY.pad(SY.mhz(m + 12), 16 * STEP, 0.45))
        if p < 0:
            continue
        ph = phrases[p]
        B = {v: bits(ph[v][0]) for v in ph}
        for s in range(32):
            t = t0 + s * STEP
            name, root, tones = CHORDS[((p + 2) * 2 + s // 16) % 4]
            if B.get('kick', [0] * 32)[s]: put('drums', t, SY.drum(36, 0.95))
            if B.get('snare', [0] * 32)[s]: put('drums', t, SY.drum(38, 0.75))
            if B.get('hats', [0] * 32)[s]: put('drums', t, SY.drum(42, 0.45 + 0.2 * (s % 2 == 0)))
            if B.get('bass', [0] * 32)[s]: put('bass', t, SY.bass(SY.mhz(root + (7 if B['bass'][(s + 16) % 32] else 0)), STEP * 1.6, 0.85))
            if 'melody' in B and s % 2 == 0:
                mb = B['melody']
                if mb[s]:
                    deg = mb[(s + 1) % 32] + 2 * mb[(s + 8) % 32] + 4 * mb[(s + 24) % 32]
                    put('lead', t, SY.fm_lead(SY.mhz(PENTA[deg] + 12), STEP * 1.8, 0.7))
    duck = np.ones(n)
    for p in range(NPH):
        if 'kick' in phrases[p]:
            for s, b in enumerate(bits(phrases[p]['kick'][0])):
                if b:
                    i = int((INTRO + p * PHRASE + s * STEP) * SR); k = int(0.25 * SR)
                    duck[i:i + k] = np.minimum(duck[i:i + k], 1 - 0.5 * np.exp(-np.arange(min(k, n - i)) / (0.08 * SR)))
    bus['bass'] *= duck; bus['chords'] *= duck
    gain = {'drums': 0.7, 'bass': 1.0, 'lead': 1.7, 'chords': 3.2}    # measured: drums -9, bass -15, lead -21.5, chords -31 dB
    for b in bus:
        bus[b] *= gain[b]
    pans = {'drums': 0.0, 'bass': 0.0, 'lead': 0.15, 'chords': -0.25}
    L = np.zeros(n); R = np.zeros(n)
    for b, y in bus.items():
        q = pans[b]; L += y * np.sqrt(0.5 * (1 - q)); R += y * np.sqrt(0.5 * (1 + q))
    rng = np.random.default_rng(3); m = int(2.2 * SR); tt = np.arange(m) / SR
    out = []
    for ch, dl in ((L, 0.012), (R, 0.019)):
        ir = rng.normal(0, 1, m) * np.exp(-tt / 0.45); ir[:int(dl * SR)] = 0; ir /= np.sqrt((ir ** 2).sum())
        send = ch - bus['drums'] * 0.5 - bus['bass'] * 0.7
        out.append(ch + 0.22 * signal.fftconvolve(send, ir)[:n])
    out = np.stack(out, -1)[:int(DUR * SR)]
    e = int(SONG * SR); fo = int(3.0 * SR); out[e - fo:e] *= np.linspace(1, 0, fo)[:, None]; out[e:] = 0
    out = np.tanh(out / np.abs(out).max() * 1.3) / np.tanh(1.3) * 0.82
    return out


# ---------------------------------------------------------------- the picture: the five truth tables as a step grid
INK = (240, 228, 205); DIM = (95, 92, 84); AMBER = (246, 176, 84); BG = (11, 10, 13)
VCOL = {'kick': (246, 176, 84), 'snare': (236, 112, 86), 'hats': (168, 196, 232), 'bass': (130, 200, 150), 'melody': (226, 150, 220)}


def draw(phrases, f, fonts, nfns, nall):
    t = f / FPS
    big, mid, small, tiny = fonts
    im = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(im)
    d.text((70, 90), 'NEVER BEFORE', font=big, fill=INK)
    d.text((72, 170), 'rhythms a universe computed for the first time', font=small, fill=DIM)
    p = int((t - INTRO) // PHRASE) if t >= INTRO else -1
    s = int(((t - INTRO) % PHRASE) // STEP) if t >= INTRO else -1
    if p >= NPH:
        p = NPH - 1; s = -1
    ph = phrases[max(0, p)] if p >= 0 else {}
    # the grid: 32 steps across, in two rows of 16 per voice (bar one above bar two)
    x0, cw, gap = 70, 58, 4
    # the five inputs: the binary digits of the step number (input j is bit 4-j of the row, as the engine draws them)
    y = 270
    d.text((x0, y), 'THE FIVE INPUTS ARE THE CLOCK', font=tiny, fill=DIM); y += 36
    for j in range(5):
        for row in range(2):
            for c in range(16):
                i = row * 16 + c
                on = (i >> (4 - j)) & 1
                cx = x0 + c * (cw + gap); col = (92, 88, 100) if on else (24, 23, 28)
                if i == s and on:
                    col = INK
                d.rectangle((cx, y + row * 11, cx + cw, y + row * 11 + 8), fill=col)
        y += 28
    y += 46
    for v in VOICES:
        d.text((x0, y), v.upper(), font=tiny, fill=VCOL[v])
        if v in ph:
            k, z, tk = ph[v]
            d.text((x0 + 200, y), f'size {z:<3d}  first computed at tick {tk:,}', font=tiny, fill=DIM)
        for row in range(2):
            for c in range(16):
                i = row * 16 + c
                cx = x0 + c * (cw + gap); cy = y + 34 + row * (cw * 0.78 + gap)
                on = v in ph and (ph[v][0] >> i) & 1
                col = VCOL[v] if on else (30, 29, 34)
                if on and i == s:
                    col = (255, 250, 235)
                elif on and s >= 0 and i < s:
                    col = tuple(int(a * 0.7) for a in col)
                d.rounded_rectangle((cx, cy, cx + cw, cy + cw * 0.78), 6, fill=col)
                if i == s:
                    d.rounded_rectangle((cx - 3, cy - 3, cx + cw + 3, cy + cw * 0.78 + 3), 8, outline=INK, width=2)
        y += 34 + 2 * (cw * 0.78 + gap) + 62
    # the climb: where this phrase's functions sit in size
    yb = y + 10
    d.text((x0, yb), 'DEPTH OF WHAT IS PLAYING', font=tiny, fill=DIM)
    zs = [np.mean([phrases[q][v][1] for v in phrases[q]]) for q in range(NPH)]
    zmax = max(zs)
    gx0, gx1, gy0, gy1 = x0, W - 70, yb + 50, yb + 230
    d.line([(gx0, gy1), (gx1, gy1)], fill=(50, 48, 55), width=2)
    for q in range(NPH):
        X = gx0 + (gx1 - gx0) * q / (NPH - 1); Y = gy1 - (gy1 - gy0) * zs[q] / zmax
        d.ellipse((X - 6, Y - 6, X + 6, Y + 6), fill=AMBER if q == p else (q < p and (150, 110, 60) or (60, 56, 62)))
    if p >= 0:
        d.text((x0, gy1 + 18), f'phrase {p + 1} of {NPH}  .  mean size {zs[p]:.1f}', font=tiny, fill=INK)
    if t >= SONG:
        tc = t - SONG
        im = Image.fromarray((np.asarray(im).astype(np.float32) * (1 - 0.93 * min(1, tc / 1.0))).astype(np.uint8)); d = ImageDraw.Draw(im)
        lines = [('Every rhythm was a function', 0.5), ('a creature computed for the first time', 0.5), ('in a universe of this artwork.', 0.5), ('', 0),
                 (f'{NPH * 5} of the {nfns:,} it found', 2.2), ('in its first thousand ticks.', 2.2), ('The order is mine:', 3.4), ('from the simplest it found to the deepest.', 3.4), ('', 0),
                 ('No one had played them before.', 5.0), ('I have never heard them.', 6.2)]
        y = 620
        for line, at in lines:
            if line and tc >= at:
                al = min(1, (tc - at) / 0.6); w = d.textlength(line, font=small)
                d.text(((W - w) / 2, y), line, font=small, fill=tuple(int(c * al) for c in INK))
            y += 58 if line else 28
    return np.asarray(im)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--frames'); ap.add_argument('--audio-only', action='store_true'); a = ap.parse_args()
    os.makedirs(OUT, exist_ok=True)
    fns, nrec = load()
    phrases = plan(fns)
    json.dump([{v: [ph[v][0], ph[v][1], ph[v][2]] for v in ph} for ph in phrases], open(f'{OUT}/phrases.json', 'w'))
    audio = render_audio(phrases)
    wav = f'{OUT}/never-before.wav'
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', wav], input=audio.astype(np.float32).tobytes(), check=True)
    print(len(fns), 'five-input functions;', 'sizes by phrase', [round(np.mean([ph[v][1] for v in ph]), 1) for ph in phrases])
    if a.audio_only:
        return
    fonts = (ImageFont.truetype(FONT, 72), ImageFont.truetype(FONT, 40), ImageFont.truetype(FONT, 30), ImageFont.truetype(MONO, 24))
    if a.frames:
        ims = [Image.fromarray(draw(phrases, int(float(x) * FPS), fonts, len(fns), 0)).resize((360, 640)) for x in a.frames.split(',')]
        sh = Image.new('RGB', (360 * len(ims), 640))
        for k, im in enumerate(ims):
            sh.paste(im, (360 * k, 0))
        sh.save(f'{OUT}/sheet.png'); return
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', wav,
                          '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '224k', '-shortest',
                          f'{OUT}/never-before.mp4'], stdin=subprocess.PIPE)
    for f in range(int(DUR * FPS)):
        p.stdin.write(draw(phrases, f, fonts, len(fns), 0).tobytes())
    p.stdin.close(); p.wait()
    print('done')


if __name__ == '__main__':
    main()
