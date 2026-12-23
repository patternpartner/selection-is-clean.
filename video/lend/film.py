#!/usr/bin/env python3
"""Lend Me Your Voice: the film of one lent word becoming a song. The word is a stand-in (a synthetic voice), and the card says so.
The page draws every frame and its own end card (capture.js DONOR frames; CARD=... capture.js DONOR) and renders its own song;
this appends the card, masters the audio to the series' level and muxes. python3 film.py DONOR_NAME"""
import os, sys, json, subprocess, numpy as np, soundfile as sf
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(HERE, '..', 'playback')); import song as pb
NAME0 = sys.argv[1] if len(sys.argv) > 1 else 'tomorrow-am_michael'; TAKE = os.path.join(ROOT, 'out', 'lend', 'take-' + NAME0)
OUT = os.path.join(ROOT, 'out', 'lend'); NAME = 'lend-me-your-voice'; FPS = 30; CARD = 9.0
BG = (11, 51, 48)


def main():
    info = json.load(open(os.path.join(TAKE, 'info.json')))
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
