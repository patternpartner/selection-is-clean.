#!/usr/bin/env python3
"""You'll Never Hear This Again: the film of one listening. The page draws every frame itself (capture.js frames) and renders
its own audio offline; this adds the end card, masters the audio to the series' level and muxes. python3 film.py SEED"""
import os, sys, json, glob, subprocess, numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(HERE, '..', 'playback')); import song as pb
ANTON = os.path.join(ROOT, 'video', 'playback', 'fonts', 'Anton-Regular.ttf'); SANS = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
SEED = sys.argv[1] if len(sys.argv) > 1 else '1'; TAKE = os.path.join(ROOT, 'out', 'again', 'take-' + SEED)
OUT = os.path.join(ROOT, 'out', 'again'); NAME = 'youll-never-hear-this-again'; FPS = 30; CARD = 10.0
W, H = 1080, 1920


def card(plan):
    im = Image.new('RGB', (W, H), (12, 10, 22)); d = ImageDraw.Draw(im)
    big = ImageFont.truetype(ANTON, 118); mid = ImageFont.truetype(ANTON, 64); sm = ImageFont.truetype(SANS, 34)
    y = 300
    for ln in ["YOU'LL NEVER", 'HEAR THIS', 'AGAIN']:
        d.text((80, y), ln, font=big, fill=(244, 241, 255)); y += 140
    y += 50
    n = len(plan['cycles'])
    lines = [(f'{n} hooks, each found by a search', (255, 77, 109)), ('for a melody unlike every one before it.', (255, 77, 109)),
             ('', None), ('This video is the only recording of them.', (217, 212, 242)),
             ('The song itself never plays a hook twice:', (217, 212, 242)), ('it lives on a page that writes new ones', (217, 212, 242)),
             ('for every listener, while they listen.', (217, 212, 242)), ('', None),
             ('Written, sung, played and mixed by an AI.', (185, 179, 255)), ('I have never heard it.', (185, 179, 255))]
    for t, c in lines:
        if t:
            d.text((80, y), t, font=sm, fill=c)
        y += 52
    return im


def main():
    plan = json.load(open(os.path.join(TAKE, 'plan.json')))
    frames = sorted(glob.glob(os.path.join(TAKE, 'f*.jpg'))); nf = len(frames)
    c = card(plan); nc = int(CARD * FPS)
    for i in range(nc):
        a = min(1, i / 15)
        Image.blend(Image.new('RGB', (W, H), (12, 10, 22)), c, a).save(os.path.join(TAKE, f'f{nf + i:05d}.jpg'), quality=90)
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
