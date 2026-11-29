"""Composite the cel-shaded test: frames rendered on twos -> 30 fps, punchy 1-2 word captions (key word yellow),
series tag + O. badge, Heart voice from heinz-57 (first 11 s). Output: cel_sample.mp4"""
import os, glob, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D = '/home/claude/studio/cel/full'; OUT = '/home/claude/studio/cel/comp'; os.makedirs(OUT, exist_ok=True)
FD = '/home/claude/studio/fonts/doc/'
F = ImageFont.truetype(FD + 'ArchivoCond-Black.ttf', 128); G = ImageFont.truetype(FD + 'Archivo-Bold.ttf', 30); B = ImageFont.truetype(FD + 'ArchivoCond-Black.ttf', 58)
CAPS = [(0.0, 1.5, [('THE', 0), ('57', 1)]), (1.55, 2.8, [('HEINZ', 0), ('BOTTLE', 0)]), (2.8, 4.3, [('MEANS', 0), ('NOTHING?', 1)]),
        (4.35, 5.9, [('IN', 0), ('1892', 1)]), (5.9, 7.4, [('HE SAW', 0), ('AN AD', 0)]), (7.4, 9.45, [('21', 1), ('STYLES', 0)]),
        (9.45, 11.1, [('HIS OWN', 0), ('NUMBER', 1)])]
YEL, CRM, INK = (255, 207, 64), (255, 248, 235), (24, 14, 34)
frames = sorted(glob.glob(D + '/f_*.png')); fmap = {int(os.path.basename(f)[2:6]): f for f in frames}
def src(n):  # n = 1-based output frame; rendered on twos (odd numbers)
    k = n if n % 2 == 1 else n - 1
    while k not in fmap and k > 1: k -= 2
    return fmap[k]
N = 333
grain = np.random.default_rng(1)
for n in range(1, N + 1):
    t = (n - 1) / 30; im = Image.open(src(n)).convert('RGB')
    d = ImageDraw.Draw(im)
    for (a, b, words) in CAPS:
        if a <= t < b:
            k = min(1.0, (t - a) / 0.12); sc = 1.25 - 0.25 * k
            f = ImageFont.truetype(FD + 'ArchivoCond-Black.ttf', int(128 * sc))
            parts = [(w, YEL if hi else CRM) for w, hi in words]; space = f.getlength(' ') * 1.8
            tw = sum(f.getlength(w) for w, _ in parts) + space * (len(parts) - 1); x = 540 - tw / 2; y = 1475
            for w, c in parts:
                d.text((x + 5, y + 7), w, font=f, fill=(0, 0, 0), anchor='ls', stroke_width=10, stroke_fill=(0, 0, 0))
                d.text((x, y), w, font=f, fill=c, anchor='ls', stroke_width=8, stroke_fill=INK); x += f.getlength(w) + space
    # series tag + badge
    if t > 0.6:
        d.rounded_rectangle((60, 262, 300, 306), 8, fill=(160, 92, 240)); d.text((76, 268), 'MIND TRICKS', font=G, fill=(255, 255, 255)); d.text((316, 268), 'N° 09', font=G, fill=(255, 255, 255))
    d.ellipse((930, 250, 1020, 340), fill=(20, 16, 24), outline=(250, 248, 242), width=4); d.text((975, 296), 'O.', font=B, fill=(250, 248, 242), anchor='mm')
    a = np.asarray(im).astype(np.int16) + grain.integers(-6, 7, (1920, 1080, 1), dtype=np.int16)
    Image.fromarray(a.clip(0, 255).astype(np.uint8)).save(f'{OUT}/c_{n:04d}.png')
vo = '/home/claude/studio/projects/heinz-57/work/vo.wav'
subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-framerate', '30', '-i', f'{OUT}/c_%04d.png', '-i', vo, '-t', f'{N / 30:.2f}',
                '-af', 'afade=t=out:st=10.6:d=0.5', '-c:v', 'libx264', '-crf', '17', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k',
                '-shortest', '/home/claude/studio/cel/cel_sample.mp4'], check=True)
print('OK')
