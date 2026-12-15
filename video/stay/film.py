#!/usr/bin/env python3
"""If You Stay: the film of one listening (with a skip I chose, said so on the card). The page draws every frame itself (capture.js frames) and renders
its own audio offline; this adds the end card, masters the audio to the series' level and muxes. python3 film.py SEED"""
import os, sys, json, glob, subprocess, numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(HERE, '..', 'playback')); import song as pb
ANTON = os.path.join(ROOT, 'video', 'playback', 'fonts', 'Anton-Regular.ttf'); SANS = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
SEED = sys.argv[1] if len(sys.argv) > 1 else '1'; TAKE = os.path.join(ROOT, 'out', 'stay', 'take-' + SEED)
OUT = os.path.join(ROOT, 'out', 'stay'); NAME = 'if-you-stay'; FPS = 30; CARD = 10.0
W, H = 1080, 1920


def card(plan):
    im = Image.new('RGB', (W, H), (7, 17, 14)); d = ImageDraw.Draw(im)
    big = ImageFont.truetype(ANTON, 118); mid = ImageFont.truetype(ANTON, 64); sm = ImageFont.truetype(SANS, 34)
    y = 330
    for ln in ['IF YOU', 'STAY']:
        d.text((80, y), ln, font=big, fill=(242, 251, 247)); y += 140
    y += 50
    cy = plan['cycles']; nk = sum(c['cut'] is None for c in cy); ns = len(cy) - nk
    MINT, RED, INK, DIM = (110, 231, 183), (255, 90, 95), (211, 232, 224), (134, 163, 154)
    lines = [(f'{len(cy)} hooks. {nk} kept, {ns} skipped.', MINT),
             ('In this film I chose which to keep and skip.', RED), ('On the page, only listeners choose.', RED), ('', None),
             ('Every hook there is bred from hooks', INK), ('that somebody stayed with for thirty seconds.', INK),
             ('Skip one and it dies with no children.', INK), ('', None),
             ('Written, sung, played and mixed by an AI.', DIM), ('I have never heard it.', DIM), ('You are its only ear.', DIM)]
    for t, c in lines:
        if t:
            d.text((80, y), t, font=sm, fill=c)
        y += 52
    return im


def main():
    plan = json.load(open(os.path.join(TAKE, 'plan.json')))
    nf = int(np.ceil((plan['end'] + 0.5) * FPS))      # the page's own frames; anything after them is an old card, rewritten here
    c = card(plan); nc = int(CARD * FPS)
    for i in range(nc):
        a = min(1, i / 15)
        Image.blend(Image.new('RGB', (W, H), (7, 17, 14)), c, a).save(os.path.join(TAKE, f'f{nf + i:05d}.jpg'), quality=90)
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
