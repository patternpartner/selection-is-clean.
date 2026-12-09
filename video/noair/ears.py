#!/usr/bin/env python3
"""What I have in place of ears, for I Don't Need Air.
1. Every sung line, cut out of the full mix and transcribed (faster-whisper small, CPU): what a listener would make out.
2. Every held tone, read from its own stem: is it unbroken (voiced in every frame) and on pitch (cents off each note).
3. Loudness per section of the mix, and of each stem, so the arc is read off numbers.
Run after air.py: python3 video/noair/ears.py [mix|vox]
"""
import os, sys, json, re
import numpy as np
from scipy.signal import resample_poly
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, 'out', os.environ.get('SONG', 'noair')); SR = 48000     # SONG=higher etc.
L = json.load(open(f'{OUT}/lyrics.json'))
mix = np.load(f'{OUT}/mix.npy').astype(np.float64)
st = np.load(f'{OUT}/stems.npz')
norm = lambda s: re.sub(r"[^a-z' ]", " ", s.lower().replace("’", "'")).split()


def wer(r, h):
    D = np.zeros((len(r) + 1, len(h) + 1), int); D[:, 0] = range(len(r) + 1); D[0, :] = range(len(h) + 1)
    for i in range(1, len(r) + 1):
        for j in range(1, len(h) + 1):
            D[i, j] = min(D[i - 1, j] + 1, D[i, j - 1] + 1, D[i - 1, j - 1] + (r[i - 1] != h[j - 1]))
    return D[-1, -1]


def lines():
    from faster_whisper import WhisperModel
    m = WhisperModel('small', device='cpu', compute_type='int8')
    src = mix if (len(sys.argv) < 2 or sys.argv[1] == 'mix') else st['vox'].astype(np.float64)
    errs = 0; words = 0
    for l in L['lines']:
        if l['part'] not in ('lead', 'rap', 'chop'):
            continue
        a = l['notes'][0][0] - 0.35; b = l['notes'][-1][0] + l['notes'][-1][1] + 0.3
        nxt = [m['notes'][0][0] for m in L['lines'] if m['part'] in ('lead', 'rap', 'chop') and m['notes'][0][0] > l['notes'][-1][0]]
        if nxt:
            b = min(b, min(nxt) - 0.05)              # stop before the next line, or its words are counted against this one
        x = src[int(max(a, 0) * SR):int(b * SR)].mean(1); x = resample_poly(x, 1, 3).astype(np.float32)
        segs, _ = m.transcribe(x, language='en', condition_on_previous_text=False, vad_filter=False, beam_size=5)
        hyp = ' '.join(s.text for s in segs).strip()
        r, h = norm(l.get('sung', l['text'])), norm(hyp); e = wer(r, h); errs += e; words += len(r)
        print(f"{l['sec']:8s} {e:2d}/{len(r):2d}  {l['text']!r:60s} heard {hyp!r}")
    print(f'WORD ERROR RATE {errs}/{words} = {errs / words:.3f}')


def holds():
    import pyworld as pw
    h = st['hold'].astype(np.float64).mean(1)
    for s in L.get('holds', []):
        x = resample_poly(h[int(s['start'] * SR):int(s['end'] * SR)], 1, 2)
        f0, t = pw.harvest(np.ascontiguousarray(x), 24000, f0_floor=70, f0_ceil=900, frame_period=5)
        cents = []; gaps = 0
        for sb, d, midi, v in s['segs']:
            i0, i1 = int((sb - s['start'] + 0.12) * 200), int((sb - s['start'] + d - 0.03) * 200)
            ff = f0[i0:i1]
            if len(ff) == 0:
                continue
            gaps += int((ff == 0).sum())
            ff = ff[ff > 0]
            if len(ff):
                cents.append(float(np.median(1200 * np.log2(ff / (440 * 2 ** ((midi - 69) / 12))))))
        cents = [((c + 600) % 1200) - 600 for c in cents]     # the stem holds doubles an octave apart: fold octaves
        y = h[int(s['start'] * SR):int(s['end'] * SR)]; hop = int(0.01 * SR); nf = len(y) // hop
        rms = np.sqrt((y[:nf * hop].reshape(nf, hop) ** 2).mean(1))[5:-5]
        dip = 20 * np.log10(rms.min() / np.median(rms) + 1e-12)
        print(f"hold {s['name']:14s} {s['end'] - s['start']:5.1f} s  {len(s['segs'])} notes  quietest 10 ms {dip:+.1f} dB of median"
              f"  pitch (octave-folded) median {np.median(np.abs(cents)):.1f} c, worst {np.max(np.abs(cents)):.1f} c")


def lufs_of(x):
    sys.path.insert(0, os.path.join(ROOT, 'video', 'playback'))
    import importlib.util
    sp = importlib.util.spec_from_file_location('pb', os.path.join(ROOT, 'video', 'playback', 'song.py'))
    pb = importlib.util.module_from_spec(sp); sp.loader.exec_module(pb)
    return pb.lufs(x)


def levels():
    bar = 4 * 60 / L['bpm']
    print('section    mix LUFS   ' + '  '.join(f'{k:>6s}' for k in st.files))
    for sec, nb in L['form']:
        a, b = int(L['start'][sec] * bar * SR), int((L['start'][sec] + nb) * bar * SR)
        row = []
        for k in st.files:
            y = st[k][a:b].astype(np.float64)
            row.append(f'{lufs_of(y):6.1f}' if np.abs(y).max() > 1e-4 else '     -')
        print(f'{sec:10s} {lufs_of(mix[a:b]):6.1f}     ' + '  '.join(row))


if __name__ == '__main__':
    holds(); levels(); lines()
