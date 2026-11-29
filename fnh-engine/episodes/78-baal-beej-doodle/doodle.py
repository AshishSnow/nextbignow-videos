"""Cute doodle style for 78 seeds reel: wobbly thick outlines, seed characters with faces, cream paper, our emerald/yellow cards + Anek."""
import math, numpy as np, cairo, cv2, functools
from PIL import Image
INK = (0x1E / 255, 0x10 / 255, 0x2C / 255)
def h2(h, a=1.0): return (int(h[0:2], 16) / 255, int(h[2:4], 16) / 255, int(h[4:6], 16) / 255, a)
W, H = 1080, 1920

def wob_pts(pts, T, amp=2.2, seed=0):
    step = int(T * 8)   # 8 fps line boil
    rng = np.random.default_rng(abs(int(seed)) * 997 + step)
    return [(x + rng.normal(0, amp), y + rng.normal(0, amp)) for x, y in pts]
def path(c, pts, close=True):
    c.move_to(*pts[0])
    for p in pts[1:]: c.line_to(*p)
    if close: c.close_path()
def ink(c, fill, T, pts, seed=0, lw=7, close=True, amp=2.2):
    p = wob_pts(pts, T, amp, seed); path(c, p, close)
    if fill: c.set_source_rgba(*h2(fill)); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(lw); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
def ellipse_pts(cx, cy, rx, ry, n=40, rot=0.0):
    out = []
    for i in range(n):
        a = 2 * math.pi * i / n; x, y = rx * math.cos(a), ry * math.sin(a)
        out.append((cx + x * math.cos(rot) - y * math.sin(rot), cy + x * math.sin(rot) + y * math.cos(rot)))
    return out
def drop_pts(cx, cy, w, h, rot=0.0, n=48, tip=1.0):
    """teardrop / seed: pointed at the top"""
    out = []
    for i in range(n):
        a = 2 * math.pi * i / n; x = w * math.sin(a) * (0.55 + .45 * (1 - math.cos(a)) / 2) ** tip; y = -h * math.cos(a)
        x *= (1 - .35 * max(0, -math.cos(a)) ** 2)
        out.append((cx + x * math.cos(rot) - y * math.sin(rot), cy + x * math.sin(rot) + y * math.cos(rot)))
    return out
def shadow(c, x, y, rx):
    c.save(); c.translate(x, y); c.scale(1, .18); c.arc(0, 0, rx, 0, 2 * math.pi); c.restore(); c.set_source_rgba(0, 0, 0, .13); c.fill()

def face(c, x, y, s, mood='happy', T=0, blink=False):
    c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    for ex in (-22, 22):
        if blink or mood == 'squint':
            c.move_to(ex - 8, 0); c.line_to(ex + 8, 0); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
        else:
            c.arc(ex, 0, 6.5, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill()
    if mood == 'angry':
        c.move_to(-34, -18); c.line_to(-12, -10); c.move_to(34, -18); c.line_to(12, -10); c.set_line_width(5); c.stroke()
    if mood == 'sad':
        c.move_to(-32, -12); c.line_to(-14, -18); c.move_to(32, -12); c.line_to(14, -18); c.set_line_width(4); c.stroke()
        c.move_to(30, 8); c.curve_to(34, 20, 26, 26, 30, 34); c.set_source_rgba(.45, .7, 1, .9); c.set_line_width(6); c.stroke()   # tear
    for bx in (-34, 34):
        c.save(); c.translate(bx, 16); c.scale(1, .55); c.arc(0, 0, 10, 0, 2 * math.pi); c.restore(); c.set_source_rgba(1, .45, .5, .55); c.fill()
    c.set_source_rgb(*INK); c.set_line_width(4.5)
    if mood in ('happy', 'squint'): c.arc(0, 10, 9, .2, math.pi - .2); c.stroke()
    elif mood == 'sad': c.arc(0, 26, 9, math.pi + .3, 2 * math.pi - .3); c.stroke()
    elif mood == 'angry': c.move_to(-8, 18); c.line_to(8, 18); c.stroke()
    elif mood == 'wow': c.arc(0, 18, 7, 0, 2 * math.pi); c.fill()
    c.restore()

SEEDCOL = dict(pumpkin='F3E4BE', sesame='2E2A2B', sunflower='B9B2A4', flax='A0592C', methi='D9A441')
def seed_char(c, x, y, s, kind, T, mood='happy', rot=0.0, hop=0.0, arms=None, seed=1):
    yy = y - 60 * hop
    shadow(c, x, y + 112 * s, 70 * s * (1 - .3 * hop))
    c.save(); c.translate(x, yy); c.rotate(rot); c.scale(max(s, 1e-3), max(s, 1e-3))
    for lx in (-26, 26):                                                   # legs
        ink(c, None, T, [(lx, 85), (lx + (6 if lx > 0 else -6), 118), (lx + (20 if lx > 0 else -20), 118)], seed + lx, 6, close=False, amp=1.2)
    if arms:
        for (ax0, ay0, ax1, ay1) in arms: ink(c, None, T, [(ax0, ay0), ((ax0 + ax1) / 2, (ay0 + ay1) / 2 - 6), (ax1, ay1)], seed + int(ax1), 6, close=False, amp=1.2)
    w, h = {'pumpkin': (70, 105), 'sesame': (58, 92), 'sunflower': (52, 108), 'flax': (60, 98), 'methi': (62, 80)}[kind]
    ink(c, SEEDCOL[kind], T, drop_pts(0, 0, w, h, n=72), seed, 7, amp=1.1)
    if kind == 'pumpkin': ink(c, None, T, drop_pts(0, 4, w - 16, h - 18), seed + 3, 3, amp=1.2)
    if kind == 'sunflower':
        for sx in (-22, 0, 22): ink(c, None, T, [(sx, -70), (sx * 1.2, 0), (sx, 80)], seed + sx, 4, close=False, amp=1.0)
    if kind == 'flax':
        c.save(); c.translate(-20, -40); c.scale(1, 2.2); c.arc(0, 0, 9, 0, 2 * math.pi); c.restore(); c.set_source_rgba(1, 1, 1, .55); c.fill()
    dark = kind == 'sesame'
    if dark:
        c.arc(-22, 8, 13, 0, 2 * math.pi); c.arc(22, 8, 13, 0, 2 * math.pi); c.set_source_rgb(1, 1, 1); c.fill()
    face(c, 0, 10, 1.0, mood, T, blink=(int(T * 8) % 37 == 0))
    c.restore()

def card_img(txt, size, kind=0):
    """our headline card (Anek on cream/yellow/ink card)"""
    from PIL import ImageDraw, ImageFont
    ANEK = '/home/claude/studio/fonts/doc/anek-c-800.ttf'; ANEKL = '/home/claude/studio/fonts/doc/anek-latin-800.ttf'
    pieces = []
    for ch_run, lat in _runs(txt): pieces.append((ch_run, ImageFont.truetype(ANEKL if lat else ANEK, int(size * (.92 if lat else 1)), layout_engine=ImageFont.Layout.RAQM), lat))
    ws = [f.getlength(r) for r, f, _ in pieces]; tw = int(sum(ws))
    bg = {0: 'FBF7EE', 3: 'FFD65C', 2: '145C45'}[kind]; fg = '1E102C' if kind != 2 else 'FFD65C'
    px, py = 34, int(size * .2); hh = int(size * 1.45); w = tw + 2 * px
    im = Image.new('RGBA', (w + 20, hh + 22), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((10, 12, w + 10, hh + 12), 18, fill=(20, 10, 34, 255))
    d.rounded_rectangle((0, 0, w, hh), 18, fill=tuple(int(bg[i:i + 2], 16) for i in (0, 2, 4)) + (255,), outline=(30, 16, 44, 255), width=5)
    xx = px
    for (r, f, lat), wd in zip(pieces, ws):
        d.text((xx, py - int(size * .12) + (int(size * .06) if lat else 0)), r, font=f, fill=tuple(int(fg[i:i + 2], 16) for i in (0, 2, 4)) + (255,)); xx += wd
    return np.array(im)
def _runs(s):
    out = []; cur = ''; lat = None
    for ch in s:
        l = ord(ch) < 0x0900 and ch != ' '
        if ch == ' ': l = lat if lat is not None else False
        if lat is None or l == lat: cur += ch; lat = l
        else: out.append((cur, lat)); cur = ch; lat = l
    if cur: out.append((cur, lat))
    return out
