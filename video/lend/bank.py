#!/usr/bin/env python3
"""Lend Me Your Voice: the sample bank. The listener's word is sung by the page itself, on their device; this renders everything
else: the machine voice's four lines (sing.py, each 5 of 5 heard right by whisper when sung whole), drums, bass, pads, piano and a
reverb. One stereo MP3 sprite and a JSON map (each sung line carries t0, where its first beat falls)."""
import os, sys, json, subprocess, numpy as np, soundfile as sf
from scipy import signal
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(HERE, '..', 'playback')); sys.path.insert(0, os.path.join(HERE, '..', 'noise'))
import sing, song as pb
OUT = os.path.join(ROOT, 'out', 'lend'); os.makedirs(OUT, exist_ok=True)
SR = pb.SR; BPM = 92.0; BEAT = 60 / BPM; BAR = 4 * BEAT
# "lend me your voice" alone was heard as "let me hear your voice" 10 of 10; with "just" in front, 5 of 5. "I'll give it back"
# on even quavers was heard as "keep it" 3 of 5; with a long first note, 5 of 5.
VOX = {
    'lend': ("just lend me your voice", [(0, .5), (.5, 1), (1.5, .5), (2, .5), (2.5, 2.5)], [60, 64, 67, 65, 64]),
    'one': ("one word is enough", [(0, .5), (.5, .5), (1, .5), (1.5, .5), (2, 2)], [64, 64, 65, 67, 64]),
    'give': ("I'll give it back", [(0, 1), (1, .5), (1.5, .5), (2, 2)], [72, 71, 69, 69]),
    'yours': ("now it's yours", [(0, 1), (1, .5), (1.5, 2.5)], [67, 64, 69]),
}
CHORDS = {'Am': [57, 60, 64], 'F': [57, 60, 65], 'C': [55, 60, 64], 'G': [55, 59, 62]}
ROOTS = {'Am': 45, 'F': 41, 'C': 48, 'G': 43}


def main():
    items = {}; meta = {'bpm': BPM, 'vox': {}, 'chords': CHORDS, 'roots': ROOTS}
    def put(name, y):
        y = np.asarray(y, float)
        if y.ndim == 1:
            y = np.stack([y, y], -1)
        items[name] = y
    for k, (text, rhy, mel) in VOX.items():
        y, t0 = sing.sing_line(text, [(b, d, p) for (b, d), p in zip(rhy, mel)], voice='af_heart', speed=0.9, bpm=BPM, seed=11 + sum(mel) % 50)
        y = signal.resample_poly(y, 2, 1); y = pb.vocal_chain(y[:, None])[:, 0]
        put('v_' + k, y * 0.9); meta['vox'][k] = {'text': text, 'rhy': rhy, 'mel': mel, 't0': round(float(t0), 4)}
        print(k, text, mel, 't0', round(float(t0), 3), flush=True)
    for ch, r in ROOTS.items():                                  # one bar of bass per chord
        n = int((BAR + 0.5) * SR); y = np.zeros((n, 2))
        for b, d, m in [(0, 1.5, r), (1.5, .5, r), (2, 1, r + 12), (3, .5, r + 7), (3.5, .5, r)]:
            a = int(b * BEAT * SR); s = pb.bass_note(m, int(d * BEAT * SR * 0.95), 650)
            s = s if s.ndim == 2 else np.stack([s, s], -1); y[a:a + len(s)] += s[:n - a]
        put('bass' + ch, y)
    from noise import snare, shaker
    n = int((BAR + 0.5) * SR); kk = np.zeros((n, 2)); sn = np.zeros((n, 2)); hh = np.zeros((n, 2))
    def add(buf, s, t, g=1.0):
        s = np.asarray(s, float); s = s if s.ndim == 2 else np.stack([s, s], -1); a = int(t * SR); buf[a:a + len(s)] += g * s[:n - a]
    for b in (0, 1.75, 2.5):
        add(kk, pb.kick(), b * BEAT, 1.0 if b != 1.75 else 0.6)
    for b in (1, 3):
        add(sn, snare(), b * BEAT, 0.8); add(sn, pb.clap(), b * BEAT, 0.55)
    for i in range(8):
        add(hh, pb.hat(i % 2 == 1), i * .5 * BEAT, 0.35 if i % 2 else 0.5)
    put('kick', kk); put('snare', sn); put('hats', hh)
    for ch, tri in CHORDS.items():
        n = int((BAR + 0.6) * SR)
        put('pad' + ch, pb.supersaw_chord(tri + [tri[0] - 12], n, 1300) * pb.adsr(n, 0.35, 0.5, 0.9, 0.5, BAR)[:, None])
        n = int((BAR + 1.5) * SR)                                # piano low, under the voices
        put('pno' + ch, sum(pb.piano(m, n, 0.5) for m in [ROOTS[ch]] + [m - 12 for m in tri]))
    for m in (57, 60, 64, 67, 69, 72, 76):                       # a soft pluck for the intro's figure
        put(f'pl{m}', pb.pluck(m + 12, int(1.2 * SR)) * 0.8)
    put('ir', pb.reverb_ir(2.6, 5200))
    gap = int(0.25 * SR); pos = int(0.5 * SR); mp = {}
    for k, y in items.items():
        mp[k] = [round(pos / SR, 5), round(len(y) / SR, 5)]; pos += len(y) + gap
    buf = np.zeros((pos, 2)); buf[int(0.25 * SR), :] = 0.9
    for k, y in items.items():
        a = int(round(mp[k][0] * SR)); buf[a:a + len(y)] = y
    pk = np.abs(buf).max(); print('peak', pk, 'seconds', pos / SR)
    buf = buf / max(pk, 1.0) * 0.98
    meta['items'] = mp; meta['click'] = 0.25; meta['gain'] = round(float(max(pk, 1.0) / 0.98), 4)
    wav = os.path.join(OUT, 'bank.wav'); sf.write(wav, buf, SR, subtype='PCM_16')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', wav, '-c:a', 'libmp3lame', '-b:a', '160k', os.path.join(OUT, 'bank.mp3')], check=True)
    json.dump(meta, open(os.path.join(OUT, 'bank.json'), 'w'))
    print('mp3', os.path.getsize(os.path.join(OUT, 'bank.mp3')) // 1000, 'kB')


if __name__ == '__main__':
    main()
