#!/usr/bin/env python3
"""Is Anybody Here: the sample bank the page plays from.

The song is split across every device that has the page open at once, so the page cannot carry one recording: each device plays
only its own part, live, in step with the others. This renders the parts: every sung line WHOLE (sing.py) at the pitches each voice
sings it at (the leader's question; each answering device's own harmony), the riff, bass, kick, snare and hats, pads, a soft piano
for a device alone, and a reverb. One stereo MP3 sprite and a JSON map (each sung item carries t0, where its first beat falls).
"""
import os, sys, json, subprocess, numpy as np, soundfile as sf
from scipy import signal
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(HERE, '..', 'playback')); sys.path.insert(0, os.path.join(HERE, '..', 'noise'))
import sing, song as pb
OUT = os.path.join(ROOT, 'out', 'here'); os.makedirs(OUT, exist_ok=True)
SR = pb.SR; BPM = 84.0; BEAT = 60 / BPM; BAR = 4 * BEAT
# every line 5 of 5 heard right by whisper small when sung whole ("nobody here" was heard as an obscenity 4 of 5: "nobody's here")
R6 = [(0, .5), (.5, .5), (1, .5), (1.5, .5), (2, .5), (2.5, 3)]
VOX = {
    'call': ("is anybody here", R6, [62, 65, 69, 67, 65, 70]),
    'can': ("can anybody hear", R6, [62, 65, 69, 72, 70, 69]),
    'nobody': ("nobody's here", [(0, 1), (1, .5), (1.5, .5), (2, 3.5)], [69, 67, 65, 62]),
    'allL': ("we're all here", [(0, 1), (1, 1), (2, 3.5)], [69, 69, 70]),
}
IM = [[69, 72], [65, 69], [62, 65], [57, 60], [64, 67], [70, 74]]                 # "I'm here" over F, one pair per answering voice
IH = [[72, 69, 67], [69, 65, 64], [65, 62, 60], [60, 57, 55], [67, 64, 64], [74, 72, 72]]   # "I hear you", F into C
AL = [[65, 65, 65], [62, 62, 62], [57, 57, 58], [74, 72, 74], [60, 60, 62], [67, 67, 65]]   # "we're all here" under the leader
CH = [72, 67, 60, 64, 69, 55]                                                     # the choir's held "here", over F and C
for k in range(6):
    VOX[f'im{k}'] = ("I'm here", [(0, 1), (1, 3)], IM[k])
    VOX[f'ih{k}'] = ("I hear you", [(0, 1), (1, 1), (2, 4)], IH[k])
    VOX[f'al{k}'] = ("we're all here", [(0, 1), (1, 1), (2, 3.5)], AL[k])
    VOX[f'ch{k}'] = ("here", [(0, 7.5)], [CH[k]])
CHORDS = {'Dm': [62, 65, 69], 'Bb': [62, 65, 70], 'F': [65, 69, 72], 'C': [64, 67, 72]}
ROOTS = {'Dm': 38, 'Bb': 46, 'F': 41, 'C': 48}
RIFF = [(0, 65, .5), (.5, 69, .5), (1, 72, .5), (1.5, 70, .5), (2, 69, .5), (2.5, 74, 1.5), (4, 72, .5), (4.5, 70, .5), (5, 67, 3)]


def main():
    items = {}; meta = {'bpm': BPM, 'vox': {}, 'chords': CHORDS}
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
    # the riff: pluck an octave up plus piano, one two-bar phrase
    n = int((2 * BAR + 1.2) * SR); y = np.zeros(n)
    for b, m, d in RIFF:
        a = int(b * BEAT * SR); L = int((d * BEAT + 0.6) * SR); s = pb.pluck(m + 12, L) * 0.9 + 0.5 * pb.piano(m, L, 0.8)
        y[a:a + L] += s[:n - a]
    put('riff', y)
    # two-bar bass, kick and snare+hats loops for each chord pair
    for nm, (c1, c2) in {'A': ('Dm', 'Bb'), 'B': ('F', 'C')}.items():
        n = int((2 * BAR + 0.5) * SR); y = np.zeros((n, 2))
        for bar, ch in enumerate((c1, c2)):
            r = ROOTS[ch]
            for b, d, m in [(0, 1, r), (1.5, .5, r), (2, 1, r + 12), (3, .5, r + 7), (3.5, .5, r)]:
                a = int((bar * 4 + b) * BEAT * SR); s = pb.bass_note(m, int(d * BEAT * SR * 0.95), 600)
                s = s if s.ndim == 2 else np.stack([s, s], -1); y[a:a + len(s)] += s[:n - a]
        put('bass' + nm, y)
    from noise import snare, shaker
    n = int((2 * BAR + 0.5) * SR); kk = np.zeros((n, 2)); sn = np.zeros((n, 2))
    def add(buf, s, t, g=1.0):
        s = np.asarray(s, float); s = s if s.ndim == 2 else np.stack([s, s], -1); a = int(t * SR); buf[a:a + len(s)] += g * s[:n - a]
    for bar in range(2):
        for b in (0, 2.5):
            add(kk, pb.kick(), (bar * 4 + b) * BEAT)
        for b in (1, 3):
            add(sn, snare(), (bar * 4 + b) * BEAT, 0.8); add(sn, pb.clap(), (bar * 4 + b) * BEAT, 0.5)
        for i in range(8):
            add(sn, pb.hat(i % 2 == 1), (bar * 4 + i * .5) * BEAT, 0.35 if i % 2 else 0.5)
    put('kick', kk); put('snare', sn)
    for ch, tri in CHORDS.items():
        n = int((BAR + 0.6) * SR)
        y = pb.supersaw_chord(tri + [tri[0] - 12], n, 1400) * pb.adsr(n, 0.3, 0.5, 0.9, 0.5, BAR)[:, None]
        put('pad' + ch, y)
        # the piano stays under the voice: on the triad an octave up it sat on the lone answer's notes and hid it ("I'll cheer you on")
        n = int((BAR + 1.5) * SR); put('pno' + ch, sum(pb.piano(m, n, 0.5) for m in [ROOTS[ch] if ROOTS[ch] < 45 else ROOTS[ch] - 12] + [m - 12 for m in tri]))
    put('ir', pb.reverb_ir(2.8, 5000))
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
