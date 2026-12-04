#!/usr/bin/env python3
"""The Page - a piece whose spectrogram is its own sheet music.

Staff notation is nearly a spectrogram already: pitch up, time across. So every mark on these pages is SOUND, and the pages you see
are the sound's own spectrogram (a constant-Q transform of the finished audio, its frequency axis spaced as a grand stave: one row per
diatonic step, notes between steps interpolated, so a line sits exactly where its pitch sits). The stave lines are pure tones at their
pitches; an empty grand stave (G2 B2 D3 F3 A3 / E4 G4 B4 D5 F5) is a G13 chord, the dominant of C, so the whole piece hangs over a
chord that does not resolve until the music leaves the page. Noteheads are plucked PURE tones (an overtone would draw a ghost note an
octave up); barlines are short bursts across both staves (a drum), stems short bursts across their span (ticks), beams glides, and the
clefs, time signature and rests are painted as sound. Spacing is proportional (x is time), so the page is legible and playable.
Run: python3 video/score/score.py [--systems 2] [--frames ...] [--audio-only]
"""
import argparse, os, subprocess
import numpy as np
from scipy import signal
from scipy.ndimage import maximum_filter1d
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from multiprocessing import Pool

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, 'out', 'score')
SERIF = '/usr/share/fonts/truetype/freefont/FreeSerif.ttf'
SERIFB = '/usr/share/fonts/truetype/freefont/FreeSerifBold.ttf'
SR = 16000                       # everything lives under 1.3 kHz
BPM = 72; BEAT = 60 / BPM; BAR = 4 * BEAT; E8 = BEAT / 2
CLEF = 1.2
SYS = CLEF + 2 * BAR
DT = 0.002                       # image column (s)
P0, P1, DP = -12.5, 15.5, 0.1    # stave positions (0 = middle C, 1 = one diatonic step), row step
ROWS = int(round((P1 - P0) / DP)) + 1
PR = P1 - np.arange(ROWS) * DP   # row r -> position (top row highest)
TREB = [2, 4, 6, 8, 10]; BASS = [-2, -4, -6, -8, -10]
STEP = [0, 2, 4, 5, 7, 9, 11, 12]
W, H, FPS = 1080, 1920, 30
HEAD = os.environ.get('HEAD', 'warble')


def p2midi(p):
    p = np.asarray(p, float); o = np.floor(p / 7); s = p - 7 * o
    i = np.floor(s).astype(int); fr = s - i
    sem = np.array(STEP)[i] * (1 - fr) + np.array(STEP)[i + 1] * fr
    return 60 + 12 * o + sem


def p2f(p):
    return 440.0 * 2 ** ((p2midi(p) - 69) / 12)


NAMES = 'CDEFGAB'
def npos(n):                    # 'E5' -> stave position
    return NAMES.index(n[0]) + 7 * (int(n[-1]) - 4)


# ---------------------------------------------------------------- the score (mine)
A = ['E5q G5q E5e D5e C5q', 'A4q C5q E5q A5q', 'F5q E5e D5e C5q A4q', 'B4q D5q G5q F5q',
     'E5q C5q G4e A4e C5q', 'E5q D5q C5e B4e A4q', 'D5q F5e E5e D5q B4q', 'C5q E4q G4q C5q']
A2 = ['E5e F5e G5e E5e C5q G4q', 'A4e B4e C5e E5e A5q G5q', 'F5e E5e D5e C5e A4q C5q', 'B4e C5e D5e F5e G5q B4q',
      'C5e E5e G5e C6e G5q E5q', 'A5q E5q C5e D5e E5q', 'F5q D5q B4e C5e D5q', 'C5q G4q E4q G4q']
B = ['A5q G5e F5e E5q C5q', 'F5q E5e D5e C5q A4q', 'G4q C5q E5q G5q', 'F5q D5q B4q G4q',
     'A4e C5e E5e A5e G5e E5e C5e A4e', 'F4q A4q C5q F5q', 'G5e F5e E5e D5e C5e B4e A4e B4e', 'D5q G5q D5q B4q']
CODA = ['G5q E5q C5q E5q', 'A5q F5q C5q A4q', 'C5e D5e E5e G5e C6q G5q', 'A5e G5e F5e E5e D5q C5q', 'B4q D5q G5q F5q', 'D5q B4q G4q B4q']
HA = ['C', 'Am', 'F', 'G', 'C', 'Am', 'Dm G', 'C']; HB = ['Am', 'F', 'C', 'G', 'Am', 'F', 'G', 'G']; HC = ['C', 'F', 'C', 'F', 'G', 'G']
ALB = {'C': 'C3 G3 E3 G3', 'Am': 'A2 E3 C3 E3', 'F': 'F2 C3 A2 C3', 'G': 'G2 D3 B2 D3', 'Dm': 'D3 A3 F3 A3'}


def bars():
    out = [('rest', None, None)]
    for mel, har in ((A, HA), (A2, HA), (B, HB), (A, HA), (CODA, HC)):
        for m, h in zip(mel, har):
            ch = h.split()
            bass = ALB[ch[0]].split() if len(ch) == 1 else ALB[ch[0]].split()[:2] + ALB[ch[1]].split()[:2]
            out.append(('music', m, ' '.join(n + 'q' for n in bass)))      # the left hand in quarters: the bass region smears
    out.append(('chord', None, None))
    return out


def parse(s):
    t = 0; r = []
    for tok in s.split():
        d = {'q': 2, 'e': 1}[tok[-1]]
        r.append((t, npos(tok[:-1]), d)); t += d
    assert t == 8, s
    return r


def bar_t(b):
    """start time of bar b (two bars a system, CLEF seconds of clef at each system's start)"""
    return (b // 2) * SYS + CLEF + (b % 2) * BAR


# ---------------------------------------------------------------- everything on the page, as sound
def build(nsys):
    bl = bars()[:2 * nsys]
    T_end = nsys * SYS
    final_bar = len(bl) - 1 if bl[-1][0] == 'chord' else None
    t_final = bar_t(final_bar) if final_bar is not None else T_end
    ncol = int(T_end / DT) + 1
    ink = Image.new('L', (ncol, ROWS), 0); d = ImageDraw.Draw(ink)
    X = lambda t: t / DT
    Y = lambda p: (P1 - p) / DP
    notes = []      # (t, p, amp)
    ledgers = []    # (t0, t1, p)
    LV = {'bar': 150, 'stem': 120, 'beam': 70, 'clef': 60, 'sig': 70, 'rest': 110}
    # clefs and the time signature, painted
    fnt = ImageFont.truetype(SERIF, 400)
    def paint(ch, t0, w_s, p_top, p_bot, level, font=fnt):
        g = Image.new('L', (600, 800), 0); gd = ImageDraw.Draw(g)
        gd.text((50, 50), ch, font=font, fill=255, stroke_width=7, stroke_fill=255)
        bb = g.getbbox(); g = g.crop(bb)
        cw = max(1, int(w_s / DT)); rh = max(1, int((p_top - p_bot) / DP))
        g = g.resize((cw, rh), Image.LANCZOS).point(lambda v: v * level // 255)
        ink.paste(g, (int(X(t0)), int(Y(p_top))), g)
    for s in range(nsys):
        t0 = s * SYS
        if not (final_bar is not None and 2 * s >= final_bar):
            paint('\U0001D11E', t0 + 0.08, 0.5, 13.0, -0.5, LV['clef'])
            paint('\U0001D122', t0 + 0.08, 0.5, -1.6, -7.2, LV['clef'])
        # the system's left edge joins the staves
        d.rectangle((X(t0), Y(10), X(t0) + 4, Y(-10)), fill=LV['bar'])
        if s == 0:
            fb = ImageFont.truetype(SERIFB, 400)
            for top in (10, -2):
                paint('4', t0 + 0.72, 0.3, top, top - 3.9, LV['sig'], fb)
                paint('4', t0 + 0.72, 0.3, top - 4.1, top - 8, LV['sig'], fb)
    for b, (kind, mel, bass) in enumerate(bl):
        tb = bar_t(b)
        if kind == 'chord':
            # the final chord, past the end of the stave: sustained, off the page's lines
            for n in ('C3', 'C4', 'E4', 'G4', 'C5'):
                notes.append((tb + 0.15, npos(n), 0.34, 'hold'))
            continue
        # the barline at the end of the bar (a double one at the end of the music)
        te = tb + BAR
        if b + 1 == final_bar:
            d.rectangle((X(te) - 16, Y(10), X(te) - 13, Y(-10)), fill=LV['bar'])
            d.rectangle((X(te) - 8, Y(10), X(te), Y(-10)), fill=255)
        else:
            d.rectangle((X(te) - 4, Y(10), X(te), Y(-10)), fill=LV['bar'])
        if kind == 'rest':
            tm = tb + BAR / 2 - 0.15
            for line in (8, -4):          # a whole rest hangs from the fourth line of each staff
                d.rectangle((X(tm), Y(line), X(tm + 0.3), Y(line - 0.9)), fill=LV['rest'])
            continue
        for part, s_, mid, amp in ((mel, 'T', 6, 0.5), (bass, 'B', -6, 0.38)):
            ev = parse(part)
            # groups: a quarter alone; eighths beamed within each half bar
            groups = []; cur = []
            for (e, p, du) in ev:
                if du == 2:
                    if cur: groups.append(cur); cur = []
                    groups.append([(e, p, du)])
                else:
                    if cur and (cur[0][0] // 4 != e // 4):
                        groups.append(cur); cur = []
                    cur.append((e, p, du))
            if cur: groups.append(cur)
            for g in groups:
                up = (np.mean([p for _, p, _ in g]) < mid) or s_ == 'B'
                ts = [tb + e * E8 for e, _, _ in g]; ps = [p for _, p, _ in g]
                for t, p in zip(ts, ps):
                    notes.append((t, p, amp, 'pluck'))
                    lines = TREB if s_ == 'T' else BASS
                    lo, hi = min(lines), max(lines)
                    for lp in range(hi + 2, int(p) + 1, 2):
                        ledgers.append((t - 0.06, t + 0.3, lp))
                    for lp in range(lo - 2, int(np.ceil(p)) - 1, -2):
                        ledgers.append((t - 0.06, t + 0.3, lp))
                sx = [t + (0.21 if up else 0.0) for t in ts]
                if len(g) == 1:
                    tip = [ps[0] + (3.5 if up else -3.5)]
                else:
                    a, z = ps[0] + (3.5 if up else -3.5), ps[-1] + (3.5 if up else -3.5)
                    slope = np.clip((z - a) / (sx[-1] - sx[0]), -1.2, 1.2)
                    line = lambda x, c: c + slope * (x - sx[0])
                    if up: c = max(p + 3.0 - slope * (x - sx[0]) for x, p in zip(sx, ps)); c = max(c, a)
                    else: c = min(p - 3.0 - slope * (x - sx[0]) for x, p in zip(sx, ps)); c = min(c, a)
                    tip = [line(x, c) for x in sx]
                    th = 0.55 * (1 if up else -1)
                    d.polygon([(X(sx[0]), Y(tip[0])), (X(sx[-1]) + 3, Y(tip[-1])), (X(sx[-1]) + 3, Y(tip[-1] - th)), (X(sx[0]), Y(tip[0] - th))], fill=LV['beam'])
                for x, p, tp in zip(sx, ps, tip):
                    p_from = p + (0.4 if up else -0.4)
                    d.rectangle((X(x), Y(max(p_from, tp)), X(x) + 3, Y(min(p_from, tp))), fill=LV['stem'])
    return np.asarray(ink, np.float32) / 255.0, notes, ledgers, t_final, T_end


def synth(ink, notes, ledgers, t_final, T_end):
    n = int((T_end + 6.0) * SR); t = np.arange(n) / SR
    y = np.zeros(n); rng = np.random.default_rng(7)
    # the ink: every row a pure tone at its pitch, its loudness the ink across time
    ink = signal.convolve2d(ink, np.ones((1, 5)) / 5, mode='same')       # 10 ms edges: no clicks
    tc = np.arange(ink.shape[1]) * DT
    GAIN = 0.11
    for r in range(ROWS):
        row = ink[r]
        if row.max() < 1e-3:
            continue
        env = np.interp(t, tc, row, right=0)
        y += GAIN * env * np.sin(2 * np.pi * p2f(PR[r]) * t + rng.uniform(0, 6.283))
    # the stave: ten pure tones, from the start to the final barline
    st = np.clip(t / 1.5, 0, 1) * np.clip((t_final - t) / 0.03, 0, 1)
    for p in TREB + BASS:
        y += 0.045 * st * np.sin(2 * np.pi * p2f(p) * t + rng.uniform(0, 6.283))
    for t0, t1, p in ledgers:
        i0, i1 = int(t0 * SR), int(t1 * SR); tt = np.arange(i1 - i0) / SR
        e = np.clip(tt / 0.01, 0, 1) * np.clip((t1 - t0 - tt) / 0.01, 0, 1)
        y[i0:i1] += 0.045 * e * np.sin(2 * np.pi * p2f(p) * (tt + t0))
    # the notes
    for t0, p, amp, kind in notes:
        f = p2f(p); i0 = int(t0 * SR)
        if kind == 'pluck':
            m = int(0.9 * SR); tt = np.arange(m) / SR
            if HEAD == 'warble':
                # an oval: the pitch swings +-0.65 of a step at 17 Hz, the swing's depth shaped like an ellipse across 0.26 s
                u = np.clip(1 - ((tt - 0.13) / 0.13) ** 2, 0, 1)
                e = np.sin(np.pi * np.clip(tt / 0.26, 0, 1)) ** 0.7
                fp = p2f(p + 0.65 * np.sqrt(u) * np.sin(2 * np.pi * 17 * tt))
                seg = amp * e * np.sin(2 * np.pi * np.cumsum(fp) / SR)
                seg = seg[:n - i0]; y[i0:i0 + len(seg)] += seg; continue
            e = (0.5 - 0.5 * np.cos(np.pi * np.clip(tt / 0.025, 0, 1))) * np.exp(-np.clip(tt - 0.025, 0, None) / 0.05)
        else:
            m = int(6.0 * SR); tt = np.arange(m) / SR
            e = np.clip(tt / 0.08, 0, 1) * np.where(tt < 2.2, 1, np.exp(-(tt - 2.2) / 1.1))
        seg = amp * e * np.sin(2 * np.pi * f * tt)
        seg = seg[:n - i0]; y[i0:i0 + len(seg)] += seg
    return y


# ---------------------------------------------------------------- the page: the sound's own spectrogram
def cqt1(x, fs, ncol, cyc, cap):
    tt = np.arange(len(x)) / fs; hop = 4
    out = np.zeros((ROWS, ncol), np.float32)
    for r in range(ROWS):
        f = p2f(PR[r])
        L = int(min(cyc / f, cap) * fs) | 1
        w = signal.windows.gaussian(L, L / 6); w /= w.sum()
        c = signal.fftconvolve(x * np.exp(-2j * np.pi * f * tt), w, mode='same')[::hop]
        out[r] = np.interp(np.arange(ncol) * DT, np.arange(len(c)) * hop / fs, np.abs(c))
    return out


def cqt(y, ncol):
    """the sound's spectrogram on the stave rows: two constant-Q transforms (Gaussian windows of 14 and 70 cycles), and at every
    point the lower of the two (each normalised), so a line is as thin as the long window and an edge as sharp as the short"""
    fs = 4000
    x = signal.resample_poly(y, 1, SR // fs)
    a = cqt1(x, fs, ncol, 14, 0.12); b = cqt1(x, fs, ncol, 70, 0.3)
    return np.minimum(a / a.max(), b / b.max())


def ink_rgb(M):
    db = 20 * np.log10(M / M.max() + 1e-9)
    a = np.clip((db + 50) / 34, 0, 1) ** 1.3             # paper below -50 dB, full ink at -16
    paper = np.array([244, 238, 224], np.float32); inkc = np.array([22, 20, 26], np.float32)
    return (paper * (1 - a[..., None]) + inkc * a[..., None]).astype(np.uint8)


PER_PAGE = 5; SYS_PX = 308; GAP = 36; TOP = 176; LEFT = 70; SYS_W = W - 2 * LEFT


def system_images(M, nsys):
    rgb = ink_rgb(M); out = []
    for s in range(nsys):
        c0, c1 = int(s * SYS / DT), int((s + 1) * SYS / DT)
        im = Image.fromarray(rgb[:, c0:c1]).resize((SYS_W, SYS_PX), Image.LANCZOS)
        out.append(im)
    return out


G = {}
def page_frame(f):
    t = f / FPS
    sysims, nsys, T_end, total = G['sys'], G['nsys'], G['T_end'], G['total']
    paper = (244, 238, 224)
    def page(pg, upto):
        im = Image.new('RGB', (W, H), paper); d = ImageDraw.Draw(im)
        d.text((LEFT, 62), 'The Page', font=G['ft'], fill=(40, 36, 40))
        d.text((LEFT, 120), 'every mark is the sound you are hearing', font=G['fs'], fill=(120, 112, 104))
        d.text((W - LEFT - d.textlength(f'{pg + 1}', font=G['fs']), 1870), f'{pg + 1}', font=G['fs'], fill=(120, 112, 104))
        for k in range(PER_PAGE):
            s = pg * PER_PAGE + k
            if s >= nsys:
                break
            t0 = s * SYS
            if upto <= t0:
                break
            y0 = TOP + k * (SYS_PX + GAP)
            frac = min(1, (upto - t0) / SYS)
            w = int(SYS_W * frac)
            if w > 0:
                im.paste(sysims[s].crop((0, 0, w, SYS_PX)), (LEFT, y0))
            if frac < 1:
                d.line([(LEFT + w, y0 - 8), (LEFT + w, y0 + SYS_PX + 8)], fill=(200, 70, 60), width=2)
        return im
    npg = (nsys + PER_PAGE - 1) // PER_PAGE
    if t < T_end:
        pg = int((t // SYS) // PER_PAGE)
        im = page(pg, t)
        # turn the page: the last half second of a page's last system fades into the next (blank) page
        return np.asarray(im)
    k = t - T_end
    if k < 1.0 or npg == 1:
        return np.asarray(page(npg - 1, T_end + 1))
    # all the pages at once
    im = Image.new('RGB', (W, H), (30, 28, 32))
    cols = 2; rows = (npg + 1) // 2; sc = min((W - 60) / cols / W, (H - 200) / rows / H)
    pw, ph = int(W * sc), int(H * sc)
    for i in range(npg):
        pim = page(i, T_end + 1).resize((pw, ph), Image.LANCZOS)
        x = 30 + (i % cols) * (pw + (W - 60 - cols * pw) // max(1, cols - 1) if cols > 1 else 0)
        y = 100 + (i // cols) * (ph + 20)
        im.paste(pim, (x, y))
    a = min(1, (k - 1.0) / 1.0)
    base = np.asarray(page(npg - 1, T_end + 1)).astype(np.float32)
    arr = base * (1 - a) + np.asarray(im).astype(np.float32) * a
    if k > 6.0:
        c = min(1, (k - 6.0) / 1.0)
        arr = arr * (1 - 0.85 * c)
        cim = Image.fromarray(arr.astype(np.uint8)); d = ImageDraw.Draw(cim)
        lines = [('Every mark on these pages is the sound you heard,', 0.3), ('drawn by the sound itself: its spectrogram,', 0.3), ('pitch upward, time across.', 0.3), ('', 0),
                 ('The stave lines are a hum. An empty grand stave', 1.8), ('is a chord: G thirteen, the dominant of C.', 1.8), ('', 0),
                 ('The barlines are the drum, the stems the ticks.', 3.2), ('It resolves only when the music leaves the page.', 4.4), ('', 0),
                 ('Play the pages on a piano and you play the tune.', 5.6), ('I have never heard it.', 6.8)]
        y = 600
        for s, at in lines:
            if s and k - 6.0 >= at:
                al = min(1, (k - 6.0 - at) / 0.6); w = d.textlength(s, font=G['fc'])
                d.text(((W - w) / 2, y), s, font=G['fc'], fill=tuple(int(v * al) for v in (240, 232, 218)))
            y += 52 if s else 30
        return np.asarray(cim)
    return arr.astype(np.uint8)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--systems', type=int, default=20); ap.add_argument('--frames'); ap.add_argument('--audio-only', action='store_true')
    a = ap.parse_args(); os.makedirs(OUT, exist_ok=True)
    ink, notes, ledgers, t_final, T_end = build(a.systems)
    y = synth(ink, notes, ledgers, t_final, T_end)
    total = T_end + 15.0
    y = np.r_[y, np.zeros(max(0, int(total * SR) - len(y)))]
    # a light room, then a slow limiter (gain only, no overtones); the page is the spectrogram of THIS, the sound you hear
    rng = np.random.default_rng(2); m = int(1.2 * SR); tr = np.arange(m) / SR
    st = np.zeros((len(y), 2))
    for c in range(2):
        ir = rng.normal(0, 1, m) * np.exp(-tr / 0.12); ir /= np.sqrt((ir ** 2).sum())
        st[:, c] = y + 0.05 * signal.fftconvolve(y, ir)[:len(y)]
    st /= np.abs(st).max()
    env = signal.lfilter([1 - np.exp(-1 / (0.12 * SR))], [1, -np.exp(-1 / (0.12 * SR))], maximum_filter1d(np.abs(st).max(1), int(0.006 * SR)))
    env = np.maximum(env, maximum_filter1d(np.abs(st).max(1), int(0.006 * SR)))
    g = np.minimum(1, 0.62 / (env + 1e-9)); g = signal.lfilter([0.02], [1, -0.98], g)   # smooth
    g = np.minimum(g, 0.62 / (maximum_filter1d(np.abs(st).max(1), int(0.012 * SR)) + 1e-9))
    st = st * g[:, None]; st = st / np.abs(st).max() * 0.89
    M = cqt(st.mean(1), ink.shape[1])
    np.save(f'{OUT}/cqt.npy', M.astype(np.float16))
    wav = f'{OUT}/the-page.wav'
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-ar', '48000', wav], input=st.astype(np.float32).tobytes(), check=True)
    print('notes', len(notes), 'duration', round(T_end, 1))
    if a.audio_only:
        return
    G.update(sys=system_images(M, a.systems), nsys=a.systems, T_end=T_end, total=total,
             ft=ImageFont.truetype(SERIF, 56), fs=ImageFont.truetype(SERIF, 28), fc=ImageFont.truetype(SERIF, 34))
    if a.frames:
        ims = [Image.fromarray(page_frame(int(float(x) * FPS))).resize((540, 960)) for x in a.frames.split(',')]
        sh = Image.new('RGB', (540 * len(ims), 960))
        for k, im in enumerate(ims):
            sh.paste(im, (540 * k, 0))
        sh.save(f'{OUT}/sheet.png')
        G['sys'][0].save(f'{OUT}/system0.png')
        return
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', wav,
                          '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '224k', '-shortest',
                          f'{OUT}/the-page.mp4'], stdin=subprocess.PIPE)
    with Pool(4) as pool:
        for fr in pool.imap(page_frame, range(int(total * FPS)), chunksize=8):
            p.stdin.write(fr.tobytes())
    p.stdin.close(); p.wait(); print('done')


if __name__ == '__main__':
    main()
