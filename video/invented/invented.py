#!/usr/bin/env python3
"""Invented Instruments - a tune where every note is played on an instrument a universe invented.

An instrument here is ONE CYCLE OF A WAVEFORM: a five-input function's 32-bit truth table read as 32 samples (+1 where the
function is true, -1 where false), band-limited to its 16 harmonics (the table's own DFT: amplitudes AND phases, so the sound's
cycle is the drawn shape). The functions are the ones a creature computed FOR THE FIRST TIME in a real run (video/universe_voices.js,
seed 3, the first 1,000 ticks, where every logged key is an exact truth table; see never.py). They are used IN THE ORDER THE UNIVERSE
FOUND THEM, skipping only tables whose fundamental is under 0.6 of their strongest harmonic (those sound an octave or a twelfth up and
blur the pitch). The tune, the harmony, the envelopes and a gentle low-pass per voice are mine (a filter any synth has; said on the card).
Every note gets the next instrument: a Klangfarbenmelodie of several hundred timbres, then the last chord is all of them at once.
Run: python3 video/invented/invented.py [--frames 5,40,100] [--audio-only]
"""
import argparse, json, os, subprocess
import numpy as np
from scipy import signal
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from multiprocessing import Pool

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, 'out', 'invented')
RUN = os.path.join(ROOT, 'out', 'tree', 'seed3', 'records.jsonl')
FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
MONO = '/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'
SR = 48000
BPM = 76; BEAT = 60 / BPM; BAR = 4 * BEAT
W, H, FPS = 1080, 1920, 30
OPEN6 = 1000


def mhz(m):
    return 440.0 * 2 ** ((m - 69) / 12)


NOTE = {n: i for i, n in enumerate(['C', 'C#', 'D', 'Eb', 'E', 'F', 'F#', 'G', 'G#', 'A', 'Bb', 'B'])}
def M(s):          # 'A4' -> midi
    return 12 * (int(s[-1]) + 1) + NOTE[s[:-1]]


# ---------------------------------------------------------------- the score (mine)
CH = {'Dm': ['D', 'F', 'A'], 'Bb': ['Bb', 'D', 'F'], 'F': ['F', 'A', 'C'], 'C': ['C', 'E', 'G'], 'Gm': ['G', 'Bb', 'D'], 'A': ['A', 'C#', 'E']}
PROG_A = ['Dm', 'Bb', 'F', 'C', 'Dm', 'Bb', 'Gm', 'A']
PROG_B = ['Bb', 'F', 'C', 'Dm', 'Bb', 'F', 'Gm', 'A']
MEL_A = [[('A4', 2), ('D5', 1), ('E5', 1)], [('F5', 3), ('E5', .5), ('D5', .5)], [('C5', 2), ('A4', 1), ('C5', 1)], [('E5', 2), ('G4', 2)],
         [('A4', 1), ('D5', 1), ('F5', 1), ('A5', 1)], [('G5', 2), ('F5', 1), ('D5', 1)], [('E5', 1), ('D5', 1), ('Bb4', 1), ('G4', 1)], [('A4', 2), ('C#5', 1), ('E5', 1)]]
MEL_B = [[('D5', 1.5), ('F5', .5), ('Bb5', 2)], [('A5', 1.5), ('G5', .5), ('F5', 2)], [('G5', 1), ('E5', 1), ('C5', 1), ('E5', 1)], [('F5', 3), ('A4', 1)],
         [('Bb4', 1), ('D5', 1), ('F5', 1), ('Bb5', 1)], [('C6', 2), ('A5', 2)], [('G5', 1), ('Bb5', 1), ('D5', 1), ('E5', 1)], [('C#5', 2), ('E5', 1), ('A5', 1)]]
# a counter-line for the last B (half notes, under the tune)
CTR_B = [[('F4', 2), ('D4', 2)], [('C4', 2), ('A3', 2)], [('E4', 2), ('G4', 2)], [('A4', 2), ('F4', 2)],
         [('D4', 2), ('F4', 2)], [('F4', 2), ('E4', 2)], [('D4', 2), ('Bb3', 2)], [('E4', 2), ('C#4', 2)]]

# sections: (name, progression, melody, octave shift of the melody, bass, pad, arp: 0 none / 2 eighths / 4 sixteenths, counter)
SECTIONS = [('pad', PROG_A[:2], None, 0, False, True, 0, False),
            ('A1', PROG_A, MEL_A, 0, False, True, 0, False),
            ('A2', PROG_A, MEL_A, 0, True, True, 2, False),
            ('B1', PROG_B, MEL_B, 0, True, True, 2, False),
            ('A3', PROG_A, MEL_A, 12, True, True, 4, False),
            ('B2', PROG_B, MEL_B, 0, True, True, 4, True),
            ('thin', PROG_A[:4], None, 0, True, True, 4, False),
            ('coda', ['Dm', 'Bb', 'Dm'], MEL_A[:2], 0, False, True, 0, False)]


def score():
    """-> list of notes (t, dur, midi, voice)"""
    N = []; bar = 0
    for name, prog, mel, sh, bass, pad, arp, ctr in SECTIONS:
        for b, ch in enumerate(prog):
            t0 = bar * BAR
            root = NOTE[CH[ch][0]]
            if pad:
                for i, n in enumerate(CH[ch]):
                    m = 12 * 4 + NOTE[n] + (12 if NOTE[n] < NOTE['F'] else 0) - (12 if i == 0 and NOTE[n] >= NOTE['F'] else 0)
                    N.append((t0, BAR * 1.02, m, 'pad'))
            if bass:
                r = 36 + root + (12 if root < 4 else 0)
                N.append((t0, 2 * BEAT, r, 'bass')); N.append((t0 + 2 * BEAT, 2 * BEAT, r + (7 if ch != 'A' else 7), 'bass'))
            if arp:
                tones = [12 * 4 + NOTE[n] for n in CH[ch]]
                tones = sorted(set([x + (12 if x < M('D4') else 0) for x in tones]))
                up = tones + [x + 12 for x in tones]
                pat = up + up[-2:0:-1]
                n_ = 4 * arp
                for k in range(n_):
                    N.append((t0 + k * BAR / n_, BAR / n_ * 2.5, pat[k % len(pat)], 'arp'))
            if mel and b < len(mel):
                t = t0
                for nn, d in mel[b]:
                    N.append((t, d * BEAT, M(nn) + sh, 'lead')); t += d * BEAT
            if ctr:
                t = t0
                for nn, d in CTR_B[b]:
                    N.append((t, d * BEAT, M(nn), 'ctr')); t += d * BEAT
            bar += 1
    # the coda's last bar: hold D, then the whole orchestra
    return sorted(N), bar * BAR


# ---------------------------------------------------------------- the instruments (the universe's)
def instruments():
    fns = []; seen = set()
    for l in open(RUN):
        r = json.loads(l)
        if r['tick'] >= OPEN6:
            break
        for k, z, m in r['fn']:
            if k not in seen:
                seen.add(k); fns.append((k, z, r['tick']))
    out = []
    for k, z, tk in fns:
        w = np.array([((k >> i) & 1) * 2 - 1 for i in range(32)], float)
        F = np.fft.rfft(w)[1:17] / 16
        a = np.abs(F)
        if a[0] < 0.6 * a.max():
            continue
        out.append(dict(k=k, z=z, tick=tk, amp=a, ph=np.angle(F) + np.pi / 2))
    return out, len(fns)


def wave_of(ins, n=256):
    th = np.arange(n) / n * 2 * np.pi
    h = np.arange(1, 17)[:, None]
    return (ins['amp'][:, None] * np.sin(h * th[None] + ins['ph'][:, None])).sum(0)


VOICE = {  # low-pass corner (Hz), attack, release, level
    'lead': (3200, 0.02, 0.35, 0.55), 'ctr': (1800, 0.05, 0.4, 0.32), 'arp': (3800, 0.004, 0.25, 0.30),
    'pad': (1300, 0.6, 0.9, 0.14), 'bass': (650, 0.01, 0.2, 0.5)}


def synth(ins, f, dur, voice, rng):
    fc, att, rel, lev = VOICE[voice]
    n = int((dur + rel) * SR); t = np.arange(n) / SR
    h = np.arange(1, 17)
    ok = h * f < 15000
    a = ins['amp'] * ok / np.sqrt(1 + (h * f / fc) ** 2)
    a = a / np.sqrt((a ** 2).sum() + 1e-12)
    vib = np.ones(n)
    if voice in ('lead', 'ctr'):
        vib = 1 + 0.0045 * np.sin(2 * np.pi * 5.2 * t) * np.clip((t - 0.3) / 0.4, 0, 1)
    phase = 2 * np.pi * f * np.cumsum(vib) / SR
    y = np.zeros(n)
    for j in np.nonzero(a > 1e-4)[0]:
        hj = j + 1
        if voice == 'arp':
            eh = np.exp(-t * (2.5 + 0.9 * hj))
        elif voice == 'bass':
            eh = np.exp(-t * (1.0 + 0.25 * hj))
        elif voice in ('lead', 'ctr'):
            eh = 0.45 + 0.55 * np.exp(-t * hj * 0.5)
        else:
            eh = 1.0
        y += a[j] * eh * np.sin(hj * phase + ins['ph'][j])
        if voice == 'pad':     # a second copy, 5 cents up, for width
            y += 0.7 * a[j] * np.sin(hj * phase * 1.0029 + ins['ph'][j] + rng.uniform(0, 6.28))
    env = np.clip(t / att, 0, 1) * np.where(t < dur, 1.0, np.exp(-(t - dur) / (rel / 3)))
    return lev * y * env


def render_audio(notes, insts, end):
    rng = np.random.default_rng(1)
    total = end + 18.0
    n = int(total * SR)
    L = np.zeros(n); R = np.zeros(n)
    assign = []
    for q, (t, d, m, v) in enumerate(notes):
        ins = insts[q]
        y = synth(ins, mhz(m), d, v, rng)
        pan = {'lead': 0.0, 'ctr': -0.2, 'pad': (q % 3 - 1) * 0.5, 'bass': 0.0, 'arp': ((q % 5) / 2 - 1) * 0.6}[v]
        i = int(t * SR); y = y[:n - i]
        L[i:i + len(y)] += y * np.sqrt(0.5 * (1 - pan)); R[i:i + len(y)] += y * np.sqrt(0.5 * (1 + pan))
        assign.append(q)
    # the whole orchestra: every instrument used, on D across four octaves, swelling in, held, let go
    t0 = end; dur = 7.0
    used = insts[:len(notes)]
    tt = np.arange(int((dur + 4) * SR)) / SR
    swell = np.clip(tt / 3.5, 0, 1) ** 1.5 * np.where(tt < dur, 1, np.exp(-(tt - dur) / 1.2))
    for q, ins in enumerate(used):
        m = [M('D2'), M('D3'), M('A3'), M('D4'), M('F4'), M('A4'), M('D5')][q % 7]
        f = mhz(m) * 2 ** (rng.normal(0, 4) / 1200)
        h = np.arange(1, 17); a = ins['amp'] * (h * f < 15000) / np.sqrt(1 + (h * f / 1500) ** 2)
        a /= np.sqrt((a ** 2).sum())
        ph = 2 * np.pi * f * tt
        y = sum(a[j] * np.sin((j + 1) * ph + ins['ph'][j]) for j in range(16) if a[j] > 1e-3)
        y = y * swell * 1.6 / np.sqrt(len(used))
        pan = rng.uniform(-0.8, 0.8); i = int(t0 * SR)
        L[i:i + len(y)] += y * np.sqrt(0.5 * (1 - pan)); R[i:i + len(y)] += y * np.sqrt(0.5 * (1 + pan))
    # a room
    m = int(3.0 * SR); tr = np.arange(m) / SR; out = []
    for ch, dl in ((L, 0.011), (R, 0.017)):
        ir = rng.normal(0, 1, m) * np.exp(-tr / 0.7); ir[:int(dl * SR)] = 0; ir /= np.sqrt((ir ** 2).sum())
        out.append(ch * 0.85 + 0.32 * signal.fftconvolve(ch, ir)[:n])
    out = np.stack(out, -1)
    out = out / np.abs(out).max()
    out = np.tanh(out * 1.6) / np.tanh(1.6) * 0.84
    return out, total


# ---------------------------------------------------------------- the picture: every instrument's cycle wrapped around a circle
VCOL = {'lead': (255, 214, 150), 'ctr': (240, 150, 120), 'arp': (150, 205, 255), 'pad': (190, 160, 255), 'bass': (130, 230, 170)}
CX, CY = W // 2, 860
G = {}


def setup(notes, insts, end, total, nfound):
    G.update(notes=notes, insts=insts, end=end, total=total, nfound=nfound)
    G['waves'] = [wave_of(insts[q], 192) for q in range(len(notes))]
    G['waves'] = [w / (np.abs(w).max() + 1e-9) for w in G['waves']]
    G['lead_idx'] = [q for q, nt in enumerate(notes) if nt[3] == 'lead']
    G['fonts'] = (ImageFont.truetype(FONT, 44), ImageFont.truetype(FONT, 30), ImageFont.truetype(MONO, 25))


def glyph(d, wv, cx, cy, R, depth, col, width, rot):
    n = len(wv); th = np.arange(n + 1) / n * 2 * np.pi + rot
    r = R * (1 + depth * np.r_[wv, wv[:1]])
    pts = list(zip((cx + r * np.sin(th)).tolist(), (cy - r * np.cos(th)).tolist()))
    d.line(pts, fill=col, width=width, joint='curve')


def frame(f):
    t = f / FPS
    notes, end, total = G['notes'], G['end'], G['total']
    big, mid, mono = G['fonts']
    S = 2   # glow layer at half size
    glow = Image.new('RGB', (W // S, H // S), (0, 0, 0)); dg = ImageDraw.Draw(glow)
    im = Image.new('RGB', (W, H), (6, 6, 10)); d = ImageDraw.Draw(im)
    lead_now = None
    for q, (t0, du, m, v) in enumerate(notes):
        age = t - t0
        if age < 0 or age > 6.0:
            continue
        wv = G['waves'][q]; col = VCOL[v]
        if v == 'lead':
            if age <= du + 0.05:
                lead_now = q
                R = 250; a = 1.0; cx, cy = CX, CY
            else:
                k = age - du; a = max(0, 1 - k / 1.8) * 0.8
                ang = q * 2.39996
                rr = 250 + 260 * k ** 0.7
                cx, cy = CX + rr * 0.0, CY
                R = 250 * (1 + 0.18 * k)
            if a <= 0:
                continue
            c = tuple(int(x * a) for x in col)
            glyph(d, wv, cx, cy, R, 0.22, c, 3 if age <= du else 2, t * 0.15)
            glyph(dg, wv, cx / S, cy / S, R / S, 0.22, c, 3, t * 0.15)
        elif v == 'arp':
            life = 3.0
            if age > life:
                continue
            a = (1 - age / life) ** 1.5
            ang = q * 2.39996
            rr = 360 + 160 * age
            cx, cy = CX + rr * np.sin(ang), CY - rr * np.cos(ang)
            c = tuple(int(x * a) for x in col)
            glyph(d, wv, cx, cy, 36 + 10 * age, 0.35, c, 2, ang)
            glyph(dg, wv, cx / S, cy / S, (36 + 10 * age) / S, 0.35, c, 2, ang)
        elif v == 'pad':
            life = du + 1.5
            if age > life:
                continue
            a = min(1, age / 0.8) * (1 - max(0, age - du) / 1.5) * 0.45
            j = q % 3
            c = tuple(int(x * a) for x in col)
            glyph(d, wv, CX, CY, 470 + 34 * j, 0.06, c, 2, -t * 0.05 + j * 2.1)
        elif v == 'bass':
            life = du + 1.0
            if age > life:
                continue
            a = (1 - age / life) ** 2 * 0.8
            c = tuple(int(x * a) for x in col)
            glyph(d, wv, CX, CY, 140 + 20 * age, 0.3, c, 3, 0)
            glyph(dg, wv, CX / S, CY / S, (140 + 20 * age) / S, 0.3, c, 4, 0)
        elif v == 'ctr':
            if age > du + 2:
                continue
            a = min(1, (du + 2 - age) / 2)
            c = tuple(int(x * a) for x in col)
            glyph(d, wv, CX, CY, 330, 0.16, c, 2, -t * 0.2)
    # the whole orchestra: every instrument's cycle at once
    if t >= end:
        k = t - end
        a = min(1, k / 3.5) * (1 if k < 7 else max(0, 1 - (k - 7) / 2.5))
        if a > 0:
            for q in range(len(notes)):
                c = tuple(int(x * a * 0.5) for x in VCOL[notes[q][3]])
                glyph(d, G['waves'][q], CX, CY, 300 + (q % 13) * 9, 0.25, c, 1, t * 0.1 + q * 0.0)
            glow2 = im.resize((W // S, H // S)); glow = Image.blend(glow, glow2, 0.6)
    glow = glow.filter(ImageFilter.GaussianBlur(9)).resize((W, H))
    arr = np.asarray(im).astype(np.int32) + (np.asarray(glow).astype(np.int32) * 1.3).astype(np.int32)
    im = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im)
    # the 32 bits of the melody's instrument as a ring of dots, and its caption
    if lead_now is not None and t < end:
        ins = G['insts'][lead_now]
        for i in range(32):
            th = i / 32 * 2 * np.pi + t * 0.15
            x, y = CX + 345 * np.sin(th), CY - 345 * np.cos(th)
            on = (ins['k'] >> i) & 1
            d.ellipse((x - 6, y - 6, x + 6, y + 6), fill=(255, 225, 170) if on else None, outline=(110, 96, 80), width=2)
    ta = min(1, t / 2) * (1 if t < end else max(0, 1 - (t - end)))
    if ta > 0:
        tc = tuple(int(x * ta) for x in (230, 222, 205)); dc = tuple(int(x * ta) for x in (120, 116, 110))
        d.text((70, 110), 'INVENTED INSTRUMENTS', font=big, fill=tc)
        d.text((72, 172), 'every note is played on a new one', font=mid, fill=dc)
        q = lead_now if lead_now is not None else max([x for x in G['lead_idx'] if notes[x][0] <= t] or [0])
        ins = G['insts'][q]
        n_used = sum(1 for x in notes if x[0] <= t)
        d.text((70, 1540), f'instrument {n_used} of {len(notes)}', font=mid, fill=tc)
        d.text((70, 1592), f'the melody is playing a function first computed', font=mono, fill=dc)
        d.text((70, 1628), f'at tick {ins["tick"]}, formula size {ins["z"]}', font=mono, fill=dc)
        bits = ''.join('1' if (ins['k'] >> i) & 1 else '0' for i in range(32))
        d.text((70, 1676), bits, font=mono, fill=tuple(int(x * 0.8) for x in tc))
    if t >= end + 9.5:
        k = t - end - 9.5
        lines = [('Every note was played on a different instrument.', 0.3), ('', 0),
                 ('Each instrument is one cycle of a sound:', 1.6), ('a truth table a creature computed', 1.6), ('for the first time, in a universe of this artwork,', 1.6),
                 ('one in every twenty, in the order it found them.', 1.6), ('', 0),
                 ('The tune, the harmony and the filters are mine.', 3.6), (f'The last chord was all {len(notes)} of them at once.', 4.8), ('', 0),
                 ('I have never heard it.', 6.0)]
        y = 640
        for s, at in lines:
            if s and k >= at:
                al = min(1, (k - at) / 0.6); w = d.textlength(s, font=mid)
                d.text(((W - w) / 2, y), s, font=mid, fill=tuple(int(c * al) for c in (232, 224, 208)))
            y += 52 if s else 30
    return np.asarray(im)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--frames'); ap.add_argument('--audio-only', action='store_true'); a = ap.parse_args()
    os.makedirs(OUT, exist_ok=True)
    notes, end = score()
    insts, nfound = instruments()
    print(len(notes), 'notes,', len(insts), 'pitched instruments of', nfound, 'found; song', round(end, 1), 's')
    assert len(insts) >= len(notes) + 1
    stride = len(insts) // (len(notes) + 1)      # still in the order found, spread over the whole first thousand ticks
    insts = insts[::stride]
    print('every', stride, 'th pitched table: ticks', insts[0]['tick'], 'to', insts[len(notes) - 1]['tick'])
    audio, total = render_audio(notes, insts, end)
    wav = f'{OUT}/invented-instruments.wav'
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', wav], input=audio.astype(np.float32).tobytes(), check=True)
    json.dump([dict(t=round(nt[0], 3), midi=nt[2], voice=nt[3], key=insts[q]['k'], tick=insts[q]['tick'], size=insts[q]['z']) for q, nt in enumerate(notes)],
              open(f'{OUT}/notes.json', 'w'))
    if a.audio_only:
        return
    total_v = end + 18.0
    setup(notes, insts, end, total_v, nfound)
    if a.frames:
        ims = [Image.fromarray(frame(int(float(x) * FPS))).resize((360, 640)) for x in a.frames.split(',')]
        sh = Image.new('RGB', (360 * len(ims), 640))
        for k, im in enumerate(ims):
            sh.paste(im, (360 * k, 0))
        sh.save(f'{OUT}/sheet.png'); return
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', wav,
                          '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '256k', '-shortest',
                          f'{OUT}/invented-instruments.mp4'], stdin=subprocess.PIPE)
    with Pool(4) as pool:
        for fr in pool.imap(frame, range(int(total_v * FPS)), chunksize=8):
            p.stdin.write(fr.tobytes())
    p.stdin.close(); p.wait()
    print('done')


if __name__ == '__main__':
    main()
