"""Ferrari cel reel: frames on twos -> 30 fps, small italic serif subtitles (key word yellow), series tag + O. badge, VO."""
import os, glob, json, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont
D = '/home/claude/studio/cel/ffull'; OUT = '/home/claude/studio/cel/fcomp'; os.makedirs(OUT, exist_ok=True)
PRJ = '/home/claude/studio/projects/ferrari-scarcity'
FD = '/home/claude/studio/fonts/doc/'
SI = FD + 'InstrumentSerif-Italic.ttf'; G = ImageFont.truetype(FD + 'Archivo-Bold.ttf', 30); B = ImageFont.truetype(FD + 'ArchivoCond-Black.ttf', 58)
AL = json.load(open(PRJ + '/comic/cd/align.json'))
# display chunks: (first align index, last align index, text with *key* words)
CH = [(9, 11, 'In *2012*,'), (12, 19, 'Ferrari sold a *record 7,300* cars.'), (20, 25, 'So the chairman did something *crazy.*'),
      (26, 28, 'He *cut* production.'), (29, 31, 'Below *7,000.*'), (32, 32, '*Why?*'), (33, 35, 'In his words,'),
      (36, 42, '*exclusivity* is the strength of the brand.'), (43, 49, 'It goes back to the *founder,*'), (50, 51, 'Enzo Ferrari,'),
      (52, 55, 'who liked to say:'), (56, 59, 'Ferrari will always deliver'), (60, 66, '*one car less* than the market demand.'),
      (67, 69, 'So buyers *wait.*'), (70, 74, 'And the longer they wait,'), (75, 79, 'the more they *want it.*'), (80, 81, '*Fewer cars.*'), (82, 83, '*More desire.*')]
words = [w for w, s, e in AL]; assert words[9] == 'In' and words[12] == 'Ferrari' and words[82] == 'More', words[9:13]
SUB = []
for i, (a, b, txt) in enumerate(CH):
    t0 = AL[a][1] - 0.05; t1 = AL[b][2] + 0.25
    if i + 1 < len(CH): t1 = min(t1 + 0.4, AL[CH[i + 1][0]][1] - 0.06)
    SUB.append((t0, t1, txt))
YEL, CRM = (255, 209, 102), (255, 246, 230)
frames = sorted(glob.glob(D + '/f_*.png')); fmap = {int(os.path.basename(f)[2:6]): f for f in frames}
def src(n):
    k = n if n % 2 == 1 else n - 1
    while k not in fmap and k > 1: k -= 2
    return fmap[k]
N = 1003; rng = np.random.default_rng(1)
def draw_sub(im, txt, k):
    size = 66; f = ImageFont.truetype(SI, size)
    out = []
    for j, seg in enumerate(txt.split('*')):
        for w in seg.split():
            out.append((w, j % 2 == 1))
    sp = f.getlength(' '); tw = sum(f.getlength(w) for w, _ in out) + sp * (len(out) - 1)
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    y = 1478; pad = 30; a = int(255 * k)
    d.rounded_rectangle((540 - tw / 2 - pad, y - 62, 540 + tw / 2 + pad, y + 22), 26, fill=(14, 10, 30, int(170 * k)))
    x = 540 - tw / 2 + (1 - k) * 0
    for w, hi in out:
        c = YEL if hi else CRM; d.text((x, y + (1 - k) * 14), w, font=f, fill=c + (a,), anchor='ls'); x += f.getlength(w) + sp
    im.alpha_composite(lay)
for n in range(1, N + 1):
    t = (n - 1) / 30; im = Image.open(src(n)).convert('RGBA')
    for (a, b, txt) in SUB:
        if a <= t < b:
            draw_sub(im, txt, min(1.0, (t - a) / 0.15))
    d = ImageDraw.Draw(im)
    tw = G.getlength('MONEY EXPLAINED'); d.rounded_rectangle((60, 262, 60 + tw + 32, 306), 8, fill=(84, 144, 244)); d.text((76, 268), 'MONEY EXPLAINED', font=G, fill=(255, 255, 255)); d.text((60 + tw + 48, 268), 'N° 07', font=G, fill=(255, 255, 255))
    d.ellipse((930, 250, 1020, 340), fill=(20, 16, 24), outline=(250, 248, 242), width=4); d.text((975, 296), 'O.', font=B, fill=(250, 248, 242), anchor='mm')
    arr = np.asarray(im.convert('RGB')).astype(np.int16) + rng.integers(-5, 6, (1920, 1080, 1), dtype=np.int16)
    Image.fromarray(arr.clip(0, 255).astype(np.uint8)).save(f'{OUT}/c_{n:04d}.png')
subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-framerate', '30', '-i', f'{OUT}/c_%04d.png', '-i', PRJ + '/work/vo.wav',
                '-c:v', 'libx264', '-crf', '17', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest',
                '/home/claude/studio/cel/ferrari_reel.mp4'], check=True)
print('OK')
