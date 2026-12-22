#!/usr/bin/env python3
"""Is Anybody Here: the film of a room filling up, one device to six (the plan is mine, and the card says I played every device).
The page draws every frame and its own end card (capture.js frames; CARD=1 capture.js) and renders every device's part offline;
this appends the card, masters the audio to the series' level and muxes. python3 film.py [PLAN]"""
import os, sys, json, subprocess, numpy as np, soundfile as sf
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(HERE, '..', 'playback')); import song as pb
PLAN = sys.argv[1] if len(sys.argv) > 1 else '1.1.2.2.3.4.5.6'; TAKE = os.path.join(ROOT, 'out', 'here', 'take-' + PLAN)
OUT = os.path.join(ROOT, 'out', 'here'); NAME = 'is-anybody-here'; FPS = 30; CARD = 9.0
BG = (9, 11, 24)


def main():
    info = json.load(open(os.path.join(TAKE, 'plan.json')))
    nf = int(np.ceil(info['end'] * FPS))           # the page's own frames; anything after them is an old card, rewritten here
    assert os.path.exists(os.path.join(TAKE, f'f{nf - 1:05d}.jpg')), 'frames missing'
    c = Image.open(os.path.join(TAKE, 'card.jpg')).convert('RGB'); nc = int(CARD * FPS)
    for i in range(nc):
        Image.blend(Image.new('RGB', c.size, BG), c, min(1, i / 15)).save(os.path.join(TAKE, f'f{nf + i:05d}.jpg'), quality=90)
    y, sr = sf.read(os.path.join(TAKE, 'song.wav'))
    y = np.r_[y, np.zeros((int((nf + nc) / FPS * sr) - len(y) + 10, 2))][:int((nf + nc) / FPS * sr)]
    l0 = pb.lufs(y); y = y * 10 ** ((-10 - l0) / 20); y = pb.limiter(y, 0.89)
    print('LUFS', round(l0, 2), '->', round(pb.lufs(y), 2), 'peak', round(float(np.abs(y).max()), 3), 'frames', nf + nc)
    wav = os.path.join(OUT, NAME + '.wav'); sf.write(wav, y, sr, subtype='PCM_16')
    mp4 = os.path.join(OUT, NAME + '.mp4')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', os.path.join(TAKE, 'f%05d.jpg'), '-i', wav,
                    '-c:v', 'libx264', '-crf', '20', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '256k', '-shortest',
                    '-movflags', '+faststart', mp4], check=True)
    print(mp4, os.path.getsize(mp4) // 1000000, 'MB')


if __name__ == '__main__':
    main()
