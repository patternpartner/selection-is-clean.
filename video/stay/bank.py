#!/usr/bin/env python3
"""If You Stay: the sample bank the living page plays from (built as You'll Never Hear This Again's was).

The page breeds a new hook for every listener from the hooks earlier listeners stayed with, so it cannot carry a recording. It carries the
instruments: every line of the lyric SUNG (sing.py) at each of ten pitches on its fixed rhythm, cut at the syllables, so
the page can sing the words on any melody its search finds (a line assembled from cut syllables is heard as the line:
"You'll never hear this again", whisper small, the same as the line sung whole). Plus the pb kit's riff, bass, pads,
drums and a reverb, all rendered here so the page sounds like the singles. One stereo MP3 sprite and a JSON map.
"""
import os, sys, json, subprocess, numpy as np, soundfile as sf
from scipy import signal
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(HERE, '..', 'playback')); sys.path.insert(0, os.path.join(HERE, '..', 'noise'))
import sing, song as pb
OUT = os.path.join(ROOT, 'out', 'stay'); os.makedirs(OUT, exist_ok=True)
SR = pb.SR; BPM = 112.0; BEAT = 60 / BPM; BAR = 4 * BEAT
SC = [0, 2, 3, 5, 7, 8, 10]                        # D natural minor, from D
VP = [57, 58, 60, 62, 64, 65, 67, 69, 70, 72]     # the voice's ten pitches, A3..C5 (the chest octave: the lesson of NOISE)
# each line whole, 5 of 5 heard right by whisper small at random melodies ("if you stay I stay alive" lost the I, 5 of 5;
# "skip me and" was spelled out; "I am gone" heard "here I'm going")
LINES = {'A': ("if you stay I'll stay alive", [(0, .5), (.5, .5), (1, 1), (2, .5), (2.5, 1), (3.5, .5), (4, 3)], [2, 4, 6]),
         'B': ("if you skip me", [(0, .5), (.5, .5), (1, .5), (1.5, 3)], [2, 3]),   # SKIP short: held a beat it was heard "scared" (5 of 12 in the mix)
         'C': ("then I'm gone", [(0, 1), (1, 1), (2, 4)], [0, 2])}
TRIADS = {0: [62, 65, 69], 2: [65, 69, 72], 3: [67, 70, 74], 4: [64, 69, 72], 5: [62, 65, 70], 6: [64, 67, 72]}   # Dm F Gm Am Bb C (voiced near D4)
ROOTS = {0: 38, 2: 41, 3: 43, 4: 45, 5: 46, 6: 48}
rng = np.random.default_rng(7)


def onsets(text):
    audio, toks, edges = sing.speak(sing.g2p(text), 'af_heart', 0.9)
    return [(v0 - a) / sing.SR for a, v0, v1, c1 in sing.syllables(toks, edges)]


def main():
    items = {}; meta = {'bpm': BPM, 'vp': VP, 'lines': {}, 'triads': TRIADS, 'roots': ROOTS}
    def put(name, y):
        y = np.asarray(y, float)
        if y.ndim == 1:
            y = np.stack([y, y], -1)
        items[name] = y
    # the voice
    for L, (text, rhy, stress) in LINES.items():
        on = onsets(text); cuts = [rhy[k][0] * BEAT - on[k] - 0.01 for k in range(len(rhy))]
        t0s = {}
        for p in VP:
            y, t0 = sing.sing_line(text, [(b, d, p) for b, d in rhy], voice='af_heart', speed=0.9, bpm=BPM, seed=11 + p)
            y = signal.resample_poly(y, 2, 1)
            y = pb.vocal_chain(y[:, None])[:, 0]
            put(f'v{L}{p}', y * 0.9); t0s[p] = round(float(t0), 4)
        meta['lines'][L] = {'text': text, 'rhy': rhy, 'stress': stress, 'cuts': [round(c, 4) for c in cuts], 't0': t0s,
                            'syl': {'A': ['if', 'you', 'stay', "I'll", 'stay', 'a', 'live'], 'B': ['if', 'you', 'skip', 'me'],
                                    'C': ['then', "I'm", 'gone']}[L]}
        print(L, 'cuts', meta['lines'][L]['cuts'], flush=True)
    # the riff (pluck an octave up plus piano, as Out of the Noise), over two octaves of the scale
    for m in range(55, 77):
        if (m - 62) % 12 in SC:
            n = int(0.9 * SR); y = pb.pluck(m + 12, n) * 0.9 + 0.5 * pb.piano(m, n, 0.8)
            put(f'r{m}', y)
    for d, r in ROOTS.items():
        for m in (r, r + 12, r + 7):
            put(f'bs{m}', pb.bass_note(m, int(0.27 * SR), 700)); put(f'bl{m}', pb.bass_note(m, int(0.52 * SR), 500))
    for d, tri in TRIADS.items():
        n = int((BAR + 0.4) * SR)
        y = pb.supersaw_chord(tri + [tri[0] - 12], n, 2600) * pb.adsr(n, 0.02, 0.3, 0.85, 0.35, BAR)[:, None]
        put(f'c{d}', y)
        y = pb.supersaw_chord(tri, n, 850) * pb.adsr(n, 0.25, 0.5, 0.9, 0.4, BAR)[:, None]
        put(f'cd{d}', y)
        n = int(2.4 * SR); put(f'p{d}', sum(pb.piano(m, n, 0.6) for m in [tri[0] - 12] + tri))
    from noise import snare, stomp, shaker
    put('kick', pb.kick()); put('snare', snare()); put('clap', pb.clap()); put('hatc', pb.hat()); put('hato', pb.hat(True))
    put('stomp', stomp()); put('shaker', shaker()); put('riser', pb.noise_riser(int(4 * BAR * SR))); put('impact', pb.impact(int(2.2 * SR)))
    put('ir', pb.reverb_ir(2.2, 5500))
    # the sprite: a click at 0.25 s to find the decoder's offset, then each item with a gap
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
