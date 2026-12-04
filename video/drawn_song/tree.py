#!/usr/bin/env python3
"""The Tree, Heard - the universe's own music, and a film that is nothing but its spectrogram.

From a recording of the real universe (video/universe_voices.js): the largest living lineages are each a pure tone.
Its PITCH is where its members' mean behaviour (tend[0]) falls among all lineages over the run, snapped to D minor
pentatonic over three octaves, with a glide between notes; its LOUDNESS is the square root of its share of the living.
A new lineage starts at its PARENT's pitch (where the engine records a parent; a lineage minted from a cluster has none,
and starts at the nearest sounding voice) and glides to its own, so speciation draws a fork. Every function the world
computes for the FIRST TIME is a star: in each frame the deepest one or two sound as short high pings, pitched by depth
(the engine's grade). So the spectrogram is the run's family tree, and the rain above it is its novelty.
Run:  python3 video/drawn_song/tree.py RUN_DIR [--frames 5,40] [--workers 4]
"""
import argparse, json, os, subprocess, sys
import numpy as np
from scipy import signal
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import compose as C            # the spectrogram, colours and the playhead renderer

ROOT = C.ROOT
OUT = os.path.join(ROOT, 'out', 'tree')
SR = C.SR
RPS = 40.0                     # records a second of film (3 ticks each: 120 ticks a second)
K = 12                         # voices
CARD = 6.5
PENTA = [0, 3, 5, 7, 10]       # D minor pentatonic: D F G A C
D3 = 146.83


def load(run):
    R = [json.loads(l) for l in open(os.path.join(run, 'records.jsonl'))]
    return R


def plan(R):
    """per record: voiced lineages with target pitch (Hz) and amplitude; stars"""
    allv = np.concatenate([[x[2] for x in r['lin']] for r in R])
    allw = np.concatenate([[x[1] for x in r['lin']] for r in R]).astype(float)
    o = np.argsort(allv); cw = np.cumsum(allw[o]); cw /= cw[-1]
    def hz_of(k):
        return D3 * 2 ** ((12 * (k // 5) + PENTA[k % 5]) / 12) if k < 15 else D3 * 8
    def note_of(v, cur=None):
        q = np.interp(v, allv[o], cw) * 15
        if cur is not None and abs(q - cur) < 0.85:      # hysteresis: a lineage changes note only when it clearly moves
            return cur
        return int(round(q))
    parent = {}
    for r in R:
        for l, p, t, src in r['nl']:
            parent[l] = p
    voiced = {}           # lineage -> current smoothed state
    tracks = {}           # lineage -> list of (record index, freq, amp)
    for i, r in enumerate(R):
        lin = sorted(r['lin'], key=lambda x: -x[1])
        tot = sum(x[1] for x in lin) or 1
        kth = lin[K - 1][1] if len(lin) >= K else 0
        keep = set(x[0] for x in lin[:K])
        for x in lin[K:]:
            if x[0] in voiced and x[1] >= 0.6 * kth and x[1] >= 3:
                keep.add(x[0])
        cnt = {x[0]: x for x in lin}
        for l in keep:
            x = cnt[l]
            if x[1] < 2:
                continue
            kn = note_of(x[2], voiced[l].get('k') if l in voiced else None)
            target = hz_of(kn); amp = np.sqrt(x[1] / tot)
            if l not in voiced:
                p = parent.get(l, 0)
                if p in voiced:
                    f0 = voiced[p]['f']
                elif voiced:
                    f0 = min((v['f'] for v in voiced.values()), key=lambda f: abs(np.log(f / target)))
                else:
                    f0 = target
                voiced[l] = dict(f=f0, a=0.0)
                tracks[l] = []
            v = voiced[l]
            v['tf'] = target; v['ta'] = amp; v['k'] = kn
        for l in list(voiced):
            if l not in keep or cnt.get(l, (0, 0))[1] < 2:
                voiced[l]['ta'] = 0.0
        # smoothing at the record rate: pitch glides (~0.3 s), loudness attack 0.3 s / release 0.6 s
        for l, v in list(voiced.items()):
            v['f'] = float(np.exp(np.log(v['f']) + (np.log(v.get('tf', v['f'])) - np.log(v['f'])) * (1 - np.exp(-1 / (0.8 * RPS)))))
            tau = 0.3 if v['ta'] > v['a'] else 0.6
            v['a'] += (v['ta'] - v['a']) * (1 - np.exp(-1 / (tau * RPS)))
            tracks[l].append((i, v['f'], v['a']))
            if v['ta'] == 0 and v['a'] < 1e-3:
                del voiced[l]
    # stars: the deepest one or two first-computed functions per film frame
    stars = []
    per = RPS / C.FPS
    for fi in range(int(len(R) / per)):
        fns = [f for r in R[int(fi * per):int((fi + 1) * per)] for f in r['fn']]
        if not fns:
            continue
        rs = np.random.default_rng(fi)
        for j in rs.choice(len(fns), min(2, len(fns)), replace=False):
            k, z, m = fns[j]
            stars.append((fi / C.FPS, z, k, len(fns)))
    # the world opening an input: the first function that depends on more inputs than any before
    opens = []; mx = 5
    for i, r in enumerate(R):
        for k, z, m in r['fn']:
            if m > mx:
                mx = m; opens.append((i / RPS, m))
    return tracks, stars, opens


def synth(R, tracks, stars, opens):
    song = len(R) / RPS
    dur = song + CARD
    n = int(dur * SR)
    L = np.zeros(n); Rr = np.zeros(n)
    for l, tr in tracks.items():
        if len(tr) < 2:
            continue
        idx = np.array([x[0] for x in tr]) / RPS
        f = np.array([x[1] for x in tr]); a = np.array([x[2] for x in tr])
        i0, i1 = int(idx[0] * SR), min(n, int(idx[-1] * SR))
        if i1 <= i0 + 10:
            continue
        t = np.arange(i0, i1) / SR
        ff = np.interp(t, idx, f); aa = np.interp(t, idx, a)
        ph = 2 * np.pi * np.cumsum(ff) / SR + (l * 2.399) % (2 * np.pi)
        y = (np.sin(ph) + 0.06 * np.sin(2 * ph)) * aa * 0.22
        pan = np.sin(l * 1.7) * 0.6
        L[i0:i1] += y * np.sqrt(0.5 * (1 - pan)); Rr[i0:i1] += y * np.sqrt(0.5 * (1 + pan))
    for t, z, k, cnt in stars:
        f = 1300 * 2 ** (np.clip(np.log(z / 5) / np.log(65 / 5), 0, 1) * 2.6)
        i = int(t * SR); m = int(0.09 * SR)
        tt = np.arange(m) / SR
        y = np.sin(2 * np.pi * f * tt) * np.clip(tt / 0.006, 0, 1) * np.exp(-tt / 0.03) * 0.05
        pan = ((k * 2654435761) % 1000) / 500 - 1
        L[i:i + m] += y * np.sqrt(0.5 * (1 - pan * 0.8)); Rr[i:i + m] += y * np.sqrt(0.5 * (1 + pan * 0.8))
    for t, mm in opens:     # a low bell: D2 with inharmonic partials, long
        i = int(t * SR); m = int(4.0 * SR); tt = np.arange(m) / SR
        y = sum(g * np.sin(2 * np.pi * 73.42 * r_ * tt) * np.exp(-tt / d) for r_, g, d in
                ((1, 1.0, 2.2), (2.76, 0.5, 1.2), (5.4, 0.3, 0.7), (8.93, 0.15, 0.4))) * np.clip(tt / 0.004, 0, 1) * 0.35
        L[i:i + m] += y[:len(L[i:i + m])]; Rr[i:i + m] += y[:len(Rr[i:i + m])]
    rng = np.random.default_rng(5)
    m = int(2.2 * SR); tt = np.arange(m) / SR
    irs = []
    for d in (0.011, 0.016):
        ir = rng.normal(0, 1, m) * np.exp(-tt / 0.55); ir[:int(d * SR)] = 0; irs.append(ir / np.sqrt((ir ** 2).sum()))
    out = np.stack([L + 0.25 * signal.fftconvolve(L, irs[0])[:n], Rr + 0.25 * signal.fftconvolve(Rr, irs[1])[:n]], -1)
    fo = int(1.5 * SR); e = int(song * SR)
    out[e - fo:e] *= np.linspace(1, 0, fo)[:, None]; out[e:] = 0
    out /= np.abs(out).max() / 0.89
    return out, song, dur


CARD_LINES = [('Every line was a lineage', 0.5), ('of the universe.', 0.5), ('', 0), ('Every fork, one splitting off.', 1.6),
              ('', 0), ('Every star, a function', 2.8), ('no creature had computed before.', 2.8), ('', 0),
              ('I chose the scale.', 4.2), ('The universe wrote the rest.', 4.2)]


def render_frame(f, IMG, font, song):
    t = f / C.FPS
    frame = np.zeros((C.H, C.W, 3), np.uint8) + np.array([6, 6, 10], np.uint8)
    now = int(min(t, song) * C.PXS)
    lo = max(0, now - (C.H - C.PLAY_Y))
    seg = IMG[lo:now][::-1]
    frame[C.PLAY_Y:C.PLAY_Y + len(seg)] = seg
    frame[C.PLAY_Y - 1:C.PLAY_Y + 1] = np.maximum(frame[C.PLAY_Y - 1:C.PLAY_Y + 1], 40)
    img = Image.fromarray(frame)
    if t >= song:
        k = min(1, (t - song) / 1.2)
        img = Image.fromarray((np.asarray(img).astype(np.float32) * (1 - 0.78 * k)).astype(np.uint8)); d = ImageDraw.Draw(img)
        y = 600
        for s, at in CARD_LINES:
            if s and t - song >= at:
                al = min(1, (t - song - at) / 0.6)
                w = d.textlength(s, font=font)
                d.text(((C.W - w) / 2, y), s, font=font, fill=tuple(int(c * al) for c in (255, 236, 205)))
            y += 70 if s else 36
    return np.asarray(img)


def worker(f0, f1, path, IMG, song):
    font = ImageFont.truetype(C.FONT, 54)
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{C.W}x{C.H}', '-r', str(C.FPS),
                          '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '15', '-pix_fmt', 'yuv420p', path], stdin=subprocess.PIPE)
    for f in range(f0, f1):
        p.stdin.write(render_frame(f, IMG, font, song).tobytes())
    p.stdin.close(); p.wait()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('run'); ap.add_argument('--workers', type=int, default=4); ap.add_argument('--frames')
    a = ap.parse_args()
    os.makedirs(OUT, exist_ok=True)
    R = load(a.run)
    tracks, stars, opens = plan(R)
    audio, song, dur = synth(R, tracks, stars, opens)
    name = os.path.basename(a.run.rstrip('/'))
    wav = f'{OUT}/the-tree-heard-{name}.wav'
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', wav],
                   input=audio.astype(np.float32).tobytes(), check=True)
    C.FMIN, C.FMAX = 110.0, 8500.0
    S, _ = C.spectrogram(audio.mean(1))
    IMG = C.colour(S ** 1.15)
    print(f'opens {opens}; {len(R)} records, {len(tracks)} lineages voiced, {len(stars)} stars, {sum(len(r["fn"]) for r in R)} new functions, song {song:.1f}s')
    if a.frames:
        font = ImageFont.truetype(C.FONT, 54)
        ims = [Image.fromarray(render_frame(int(float(x) * C.FPS), IMG, font, song)).resize((360, 640)) for x in a.frames.split(',')]
        sh = Image.new('RGB', (360 * len(ims), 640))
        for k, im in enumerate(ims):
            sh.paste(im, (360 * k, 0))
        sh.save(f'{OUT}/sheet-{name}.png')
        return
    from multiprocessing import Process
    NF = int(dur * C.FPS)
    cuts = np.linspace(0, NF, a.workers + 1).astype(int)
    parts = [f'{OUT}/part{i}.mp4' for i in range(a.workers)]
    ps = [Process(target=worker, args=(cuts[i], cuts[i + 1], parts[i], IMG, song)) for i in range(a.workers)]
    [p.start() for p in ps]; [p.join() for p in ps]
    with open(f'{OUT}/parts.txt', 'w') as fh:
        fh.writelines(f"file '{p}'\n" for p in parts)
    silent = f'{OUT}/the-tree-heard-silent.mp4'
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', f'{OUT}/parts.txt', '-c', 'copy', silent], check=True)
    # +4.5 dB with a limiter on the bells' peaks (-19 LUFS otherwise); a uniform gain, so the picture is unchanged
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', silent, '-i', wav, '-c:v', 'copy', '-af',
                    'volume=4.5dB,alimiter=limit=0.89:attack=5:release=80:level=false', '-c:a', 'aac', '-b:a', '256k', '-shortest',
                    f'{OUT}/the-tree-heard.mp4'], check=True)
    print('done')


if __name__ == '__main__':
    main()
