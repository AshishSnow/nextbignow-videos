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
    face(c, 0, 10, 1.0, mood, T, blink=((int(T * 8) + 5 + seed) % 37 == 0))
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

def clamp(x, a=0., b=1.): return max(a, min(b, x))
def back(x, s=1.7):
    x = clamp(x); x -= 1; return x * x * ((s + 1) * x + s) + 1
# ================= v2: better characters (shading, sparkly eyes, waving arms, accessories) + mother plants
def _shade(c, pts, col_hi, col_lo):
    path(c, pts); c.save(); c.clip()
    c.save(); c.translate(-26, -40); c.scale(1, 1.6); c.arc(0, 0, 30, 0, 2 * math.pi); c.restore(); c.set_source_rgba(*h2(col_hi, .55)); c.fill()
    c.save(); c.translate(60, 70); c.scale(1.4, 1); c.arc(0, 0, 70, 0, 2 * math.pi); c.restore(); c.set_source_rgba(*h2(col_lo, .28)); c.fill()
    c.restore()
def face2(c, x, y, s, mood='happy', T=0, blink=False, dark=False):
    c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    for ex in (-24, 24):
        if dark: c.arc(ex, 0, 17, 0, 2 * math.pi); c.set_source_rgb(1, 1, 1); c.fill()
        if blink or mood == 'squint':
            c.arc(ex, 3, 9, math.pi + .3, 2 * math.pi - .3); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
        else:
            r = 11 if mood == 'wow' else 9.5
            c.save(); c.translate(ex, 0); c.scale(1, 1.18); c.arc(0, 0, r, 0, 2 * math.pi); c.restore(); c.set_source_rgb(*INK); c.fill()
            c.arc(ex - 3, -4, 3.6, 0, 2 * math.pi); c.set_source_rgb(1, 1, 1); c.fill(); c.arc(ex + 3, 4, 1.8, 0, 2 * math.pi); c.fill()
    c.set_source_rgb(*INK); c.set_line_width(4.5); c.set_line_cap(cairo.LINE_CAP_ROUND)
    if mood == 'angry': c.move_to(-38, -22); c.line_to(-12, -12); c.move_to(38, -22); c.line_to(12, -12); c.stroke()
    elif mood in ('sad',): c.move_to(-36, -14); c.line_to(-14, -22); c.move_to(36, -14); c.line_to(14, -22); c.stroke()
    else: c.move_to(-34, -22); c.curve_to(-28, -28, -18, -28, -12, -24); c.move_to(34, -22); c.curve_to(28, -28, 18, -28, 12, -24); c.stroke()
    for bx in (-40, 40):
        c.save(); c.translate(bx, 18); c.scale(1, .55); c.arc(0, 0, 12, 0, 2 * math.pi); c.restore(); c.set_source_rgba(1, .42, .5, .6); c.fill()
    c.set_source_rgb(*INK); c.set_line_width(4.5)
    if mood in ('happy', 'squint'):
        c.move_to(-12, 12); c.curve_to(-6, 24, 6, 24, 12, 12); c.close_path(); c.set_source_rgba(.75, .2, .25, 1); c.fill_preserve(); c.set_source_rgb(*INK); c.stroke()
    elif mood == 'sad': c.arc(0, 30, 9, math.pi + .3, 2 * math.pi - .3); c.stroke()
    elif mood == 'angry': c.move_to(-9, 20); c.curve_to(-3, 15, 3, 15, 9, 20); c.stroke()
    elif mood == 'wow': c.save(); c.translate(0, 20); c.scale(1, 1.3); c.arc(0, 0, 7, 0, 2 * math.pi); c.restore(); c.fill()
    if mood == 'sad':
        c.move_to(34, 10); c.curve_to(38, 22, 30, 28, 34, 36); c.set_source_rgba(.45, .7, 1, .9); c.set_line_width(6); c.stroke()
    c.set_line_cap(cairo.LINE_CAP_BUTT); c.restore()
HI = dict(pumpkin='FFF8E6', sesame='6E6668', sunflower='E6E1D6', flax='D9925A', methi='F5CF7A')
LO = dict(pumpkin='B89A5A', sesame='000000', sunflower='6E665A', flax='4A2410', methi='8A5A10')
def seed_char(c, x, y, s, kind, T, mood='happy', rot=0.0, hop=0.0, arms=None, seed=1, hat=None, wave=True):
    yy = y - 60 * hop; sq = 1 + .06 * math.sin(T * 6 + seed) if hop == 0 else 1 + .1 * hop
    shadow(c, x, y + 118 * s, 74 * s * (1 - .3 * hop))
    c.save(); c.translate(x, yy); c.rotate(rot); c.scale(max(s, 1e-3), max(s * sq, 1e-3))
    for lx in (-26, 26):                                                    # legs + little shoes
        ink(c, None, T, [(lx, 85), (lx, 110)], seed + lx, 6, close=False, amp=.8)
        ink(c, '1E102C', T, ellipse_pts(lx + (8 if lx > 0 else -8), 116, 16, 8), seed + lx + 2, 3, amp=.6)
    if arms is None and wave:
        sw = math.sin(T * 5 + seed) * 14; arms = [(-58, 10, -96, 30 + sw), (58, 10, 96, 30 - sw)]
    for (ax0, ay0, ax1, ay1) in arms or []:
        ink(c, None, T, [(ax0, ay0), ((ax0 + ax1) / 2, (ay0 + ay1) / 2 - 6), (ax1, ay1)], seed + int(ax1), 6, close=False, amp=.9)
        c.arc(ax1, ay1, 7, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill()
    w, h = {'pumpkin': (72, 108), 'sesame': (60, 94), 'sunflower': (54, 110), 'flax': (62, 100), 'methi': (64, 82)}[kind]
    body = drop_pts(0, 0, w, h, n=72)
    ink(c, SEEDCOL[kind], T, body, seed, 8, amp=1.0); _shade(c, wob_pts(body, T, 1.0, seed), HI[kind], LO[kind])
    p = wob_pts(body, T, 1.0, seed); path(c, p); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    if kind == 'pumpkin': ink(c, None, T, drop_pts(0, 4, w - 16, h - 18), seed + 3, 3, amp=1.0)
    if kind == 'sunflower':
        for sx in (-24, 0, 24): ink(c, None, T, [(sx, -72), (sx * 1.2, 0), (sx, 84)], seed + sx, 4, close=False, amp=.8)
    if kind == 'methi': ink(c, None, T, [(-10, -60), (0, -30), (10, -60)], seed + 9, 4, close=False, amp=.6)
    face2(c, 0, 10, 1.0, mood, T, blink=((int(T * 8) + 5 + seed) % 37 == 0), dark=(kind == 'sesame'))
    if hat == 'detective':
        dome = [(60 * math.cos(a), -84 - 58 * math.sin(a)) for a in np.linspace(0, math.pi, 24)]
        ink(c, 'B98A4E', T, dome, seed + 40, 6, amp=.6)
        ink(c, '6B4A22', T, [(-60, -84), (60, -84), (58, -100), (-58, -100)], seed + 41, 4, amp=.5)
        ink(c, 'B98A4E', T, [(30, -84), (96, -76), (92, -66), (24, -74)], seed + 44, 5, amp=.5)
    if hat == 'chef':
        ink(c, 'FFFFFF', T, ellipse_pts(0, -120, 50, 34), seed + 42, 6, amp=.8); ink(c, 'FFFFFF', T, [(-40, -100), (40, -100), (36, -80), (-36, -80)], seed + 43, 5, amp=.6)
    c.restore()

def _stem(c, T, pts, g, seed, col='3E8E4A', w=12):
    n = max(2, int(len(pts) * g)); ink(c, None, T, pts[:n], seed, w + 6, close=False, amp=.8)
    p = wob_pts(pts[:n], T, .8, seed); path(c, p, False); c.set_source_rgba(*h2(col)); c.set_line_width(w); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
def leaf(c, T, x, y, L, ang, k, seed, col='5DB04E'):
    if k <= 0: return
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(k, k)
    ink(c, col, T, [(0, 0), (L * .3, -L * .22), (L * .75, -L * .16), (L, 0), (L * .75, L * .16), (L * .3, L * .22)], seed, 5, amp=.8)
    ink(c, None, T, [(6, 0), (L * .85, 0)], seed + 1, 3, close=False, amp=.5); c.restore()
def flower(c, T, x, y, r, k, petal='FFFFFF', centre='F2C14E', n=5, seed=0):
    if k <= 0: return
    c.save(); c.translate(x, y); c.scale(k, k)
    for i in range(n):
        a = i * 2 * math.pi / n; ink(c, petal, T, ellipse_pts(r * .9 * math.cos(a), r * .9 * math.sin(a), r * .65, r * .4, 20, a), seed + i, 4, amp=.6)
    ink(c, centre, T, ellipse_pts(0, 0, r * .5, r * .5, 20), seed + 9, 4, amp=.6); c.restore()
def plant(c, kind, x, y, s, g, T):
    """mother plant growing from the ground at (x,y); g = growth 0..1"""
    if g <= 0: return
    c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    ink(c, '8A5A3A', T, ellipse_pts(0, 0, 150, 26), 300, 5, amp=.8)                       # soil mound
    if kind == 'pumpkin':
        vine = [(-140 + i * 20, -10 - 40 * math.sin(i * .5) * min(1, i / 4)) for i in range(16)]
        _stem(c, T, vine, g, 301, w=10)
        for i, (lx, ly) in enumerate(vine[2::4]): leaf(c, T, lx, ly, 90, -1.2 - i * .4, back(clamp(g * 3 - i * .4)), 310 + i, '4FA64A')
        k = back(clamp(g * 1.6 - .6))
        if k > 0:
            c.save(); c.translate(80, -50); c.scale(k, k)
            for dx, rx in ((-40, 50), (40, 50), (0, 56)): ink(c, 'F28C28', T, ellipse_pts(dx, 0, rx, 60, 30), 320 + dx, 6, amp=.9)
            ink(c, '3E8E4A', T, [(-6, -60), (6, -60), (10, -86), (-4, -86)], 325, 4, amp=.5); c.restore()
    elif kind == 'sesame':
        st = [(0, -i * 28) for i in range(14)]; _stem(c, T, st, g, 331)
        for i in range(5):
            yy = -60 - i * 70; kk = back(clamp(g * 3 - i * .45))
            leaf(c, T, 0, yy, 110, -.6 if i % 2 else math.pi + .6, kk, 335 + i, '5DB04E')
            if i >= 2:
                c.save(); c.translate(26 if i % 2 else -26, yy - 20); c.scale(max(kk, 1e-3), max(kk, 1e-3))
                ink(c, 'F7E6F0', T, [(-14, -30), (14, -30), (18, 10), (-18, 10)], 340 + i, 4, amp=.6); c.restore()
        if g > .95: ink(c, '6E8F3A', T, [(-12, -400), (12, -400), (14, -340), (-14, -340)], 349, 5, amp=.6)
    elif kind == 'sunflower':
        st = [(4 * math.sin(i * .5), -i * 34) for i in range(15)]; _stem(c, T, st, g, 351, w=14)
        for i in range(3): leaf(c, T, 0, -110 - i * 120, 130, -.5 if i % 2 else math.pi + .5, back(clamp(g * 3 - i * .5)), 355 + i, '4FA64A')
        k = back(clamp(g * 1.5 - .5))
        if k > 0:
            c.save(); c.translate(0, -490); c.scale(k, k); c.rotate(.1 * math.sin(T * 1.5))
            for i in range(16):
                a = i * math.pi / 8; ink(c, 'FFC93C', T, ellipse_pts(110 * math.cos(a), 110 * math.sin(a), 62, 22, 18, a), 360 + i, 4, amp=.6)
            ink(c, '6B3A1E', T, ellipse_pts(0, 0, 82, 82, 30), 380, 6, amp=.8)
            for i in range(30):
                a = i * 2.4; r = 9 * math.sqrt(i); c.arc(r * math.cos(a), r * math.sin(a), 4, 0, 2 * math.pi); c.set_source_rgba(.95, .8, .5, 1); c.fill()
            c.restore()
    elif kind == 'flax':
        for j, dx in enumerate((-50, 0, 50)):
            st = [(dx * i / 12 + 6 * math.sin(i + j), -i * 30) for i in range(13)]; _stem(c, T, st, g, 391 + j, w=7)
            for i in range(3): leaf(c, T, st[3 + i * 3][0], st[3 + i * 3][1], 50, -1.0 if i % 2 else math.pi + 1.0, back(clamp(g * 3 - i * .4)), 395 + j * 5 + i, '6DBA5A')
            flower(c, T, st[-1][0], st[-1][1], 34, back(clamp(g * 1.6 - .6 - j * .1)), '7FA7E8', 'F2C14E', 5, 400 + j * 10)
    elif kind == 'methi':
        for j, dx in enumerate((-80, -30, 30, 80)):
            st = [(dx * i / 8, -i * 26) for i in range(9)]; _stem(c, T, st, g, 431 + j, w=7)
            tip = st[-1]
            for a in (-.9, 0, .9):
                c.save(); c.translate(*tip); c.rotate(a - math.pi / 2); kk = back(clamp(g * 2 - .6 - j * .1)); c.scale(max(kk, 1e-3), max(kk, 1e-3))
                ink(c, '5DB04E', T, ellipse_pts(32, 0, 32, 20, 20), 440 + j * 3 + int(a * 10), 4, amp=.6); c.restore()
    c.restore()
