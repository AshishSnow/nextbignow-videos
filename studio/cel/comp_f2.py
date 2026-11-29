"""Ferrari cel reel: frames on twos -> 30 fps, small italic serif subtitles (key word yellow), series tag + O. badge, VO."""
import os, glob, json, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont
D = '/home/claude/studio/cel/ffull'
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
INK = (29, 21, 48)
BOX = {int(k): v for k, v in json.load(open('/home/claude/studio/cel/serif_boxes.json')).items()}
AB = FD + 'Archivo-Bold.ttf'
frames = sorted(glob.glob(D + '/f_*.png')); fmap = {int(os.path.basename(f)[2:6]): f for f in frames}
def src(n):
    k = n if n % 2 == 1 else n - 1
    while k not in fmap and k > 1: k -= 2
    return fmap[k]
N = 1003; rng = np.random.default_rng(1)
def card(d, x0, y0, x1, y1, fill, r=18, ink=True):
    d.rounded_rectangle((x0 + 7, y0 + 9, x1 + 7, y1 + 9), r, fill=(10, 6, 20, 120))
    d.rounded_rectangle((x0, y0, x1, y1), r, fill=fill, outline=INK if ink else None, width=5 if ink else 0)
def draw_serif(im, n):
    k = n if n % 2 == 1 else n - 1
    rows = BOX.get(k, [])
    if not rows: return
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for (w, col, x0, y0, x1, y1) in rows:
        gold = col.lower() == '#ffd166'
        bw, bh = x1 - x0, y1 - y0; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        size = 40; f = ImageFont.truetype(SI, size)
        # fit text to ~108% of old width, capped by height
        size = int(size * (bw * 1.08) / f.getlength(w)); size = min(size, int(bh * 1.9)); f = ImageFont.truetype(SI, size)
        tw = f.getlength(w); asc, desc = f.getmetrics()
        px, py = 0.28 * size, 0.12 * size
        cw = max(tw + 2 * px, bw + 24); chh = max(asc * 0.95 + 2 * py, bh + 18)
        X0, X1, Y0, Y1 = cx - cw / 2, cx + cw / 2, cy - chh / 2, cy + chh / 2
        card(d, X0, Y0, X1, Y1, INK + (255,) if gold else CRM + (255,), r=int(chh * 0.28), ink=not gold)
        d.text((cx, cy + asc * 0.30), w, font=f, fill=(YEL if gold else INK) + (255,), anchor='ms')
    im.alpha_composite(lay)
def draw_sub(im, txt, k):
    f = ImageFont.truetype(AB, 44)
    out = []
    for j, seg in enumerate(txt.split('*')):
        for w in seg.split():
            out.append((w, j % 2 == 1))
    sp = f.getlength(' '); tw = sum(f.getlength(w) for w, _ in out) + sp * (len(out) - 1)
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    y = 1462 + (1 - k) * 18; padx = 30
    card(d, 540 - tw / 2 - padx, y - 50, 540 + tw / 2 + padx, y + 20, CRM + (255,), r=20)
    x = 540 - tw / 2
    for w, hi in out:
        ww = f.getlength(w)
        if hi: d.rounded_rectangle((x - 7, y - 40, x + ww + 7, y + 10), 8, fill=YEL + (255,))
        d.text((x, y), w, font=f, fill=INK + (255,), anchor='ls'); x += ww + sp
    a = lay.getchannel('A').point(lambda v: int(v * k)); lay.putalpha(a)
    im.alpha_composite(lay)
def frame(n):
    t = (n - 1) / 30; im = Image.open(src(n)).convert('RGBA')
    draw_serif(im, n)
    for (a, b, txt) in SUB:
        if a <= t < b:
            draw_sub(im, txt, min(1.0, (t - a) / 0.15))
    d = ImageDraw.Draw(im)
    tw = G.getlength('MONEY EXPLAINED'); d.rounded_rectangle((60, 262, 60 + tw + 32, 306), 8, fill=(84, 144, 244)); d.text((76, 268), 'MONEY EXPLAINED', font=G, fill=(255, 255, 255)); d.text((60 + tw + 48, 268), 'N° 07', font=G, fill=(255, 255, 255))
    d.ellipse((930, 250, 1020, 340), fill=(20, 16, 24), outline=(250, 248, 242), width=4); d.text((975, 296), 'O.', font=B, fill=(250, 248, 242), anchor='mm')
    arr = np.asarray(im.convert('RGB')).astype(np.int16) + rng.integers(-5, 6, (1920, 1080, 1), dtype=np.int16)
    return arr.clip(0, 255).astype(np.uint8)
if os.environ.get('TEST'):
    for n in map(int, os.environ['TEST'].split(',')): Image.fromarray(frame(n)).save(f'/tmp/claude-0/-home-claude/1a824842-216a-5fb4-b7aa-c9d772e6909f/scratchpad/k_{n:04d}.png')
    raise SystemExit
p = subprocess.Popen(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1920', '-r', '30', '-i', '-', '-i', PRJ + '/work/vo.wav',
                '-c:v', 'libx264', '-crf', '17', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest',
                '/home/claude/studio/cel/ferrari_reel.mp4'], stdin=subprocess.PIPE)
for n in range(1, N + 1): p.stdin.write(frame(n).tobytes())
p.stdin.close(); assert p.wait() == 0
print('OK')
