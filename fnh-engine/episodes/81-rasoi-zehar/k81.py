"""78 seeds reel — cute doodle style, 1080x1920, scene-by-scene colour backgrounds. python3 dreel.py f0 f1 out.mp4 | stills t,t"""
import sys, os, json, math, subprocess, functools
import numpy as np, cv2, cairo
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from doodle import *
from doodle import _shade
D = os.path.dirname(os.path.abspath(__file__)); FPS = 30; TOTAL = 92.03; CX = W // 2
TL = json.load(open(D + '/timing.json')); SUBS = json.load(open(D + '/subs.json'))
def clamp(x, a=0., b=1.): return max(a, min(b, x))
def ease(x): x = clamp(x); return x * x * (3 - 2 * x)
def eout(x): x = clamp(x); return 1 - (1 - x) ** 3
def back(x, s=1.7): x = clamp(x); x -= 1; return x * x * ((s + 1) * x + s) + 1
def lerp(a, b, k): return a + (b - a) * k
def hop(t, period=.55): return abs(math.sin(math.pi * t / period))

# ---------- backgrounds: one colour per scene
BGC = dict(s1a='17756B', s1b='E9893A', s2='F0A23B', s3='9C5BB8', s4='3A8FD1', s5='2E9E6B', s6='D9783A', s7='E0617A', s8='4C8F86', s9='145C45')
@functools.lru_cache(maxsize=16)
def bg(hexc):
    base = np.array([int(hexc[i:i + 2], 16) for i in (0, 2, 4)], np.float32)
    yy, xx = np.mgrid[0:H, 0:W]; blob = np.exp(-(((xx - W / 2) / 560) ** 2 + ((yy - 1050) / 620) ** 2))[..., None]
    light = base + (255 - base) * .38; dark = base * .78
    out = dark * (1 - blob) + light * blob
    rng = np.random.default_rng(2); n = cv2.GaussianBlur(rng.normal(0, 1, (H // 2, W // 2)).astype(np.float32), (0, 0), 1.2)
    out += cv2.resize(n, (W, H))[..., None] * 3.5
    for x in range(0, W, 120): out[:, x:x + 2] *= .96            # faint grid paper
    for y in range(0, H, 120): out[y:y + 2, :] *= .96
    return np.clip(out, 0, 255).astype(np.uint8)

# ---------- raster helpers
def put(fr, im, cx, cy, scale=1.0, alpha=1.0, rot=0.0):
    if alpha <= 0 or scale <= .01: return
    h, w = im.shape[:2]
    if scale != 1.0 or rot:
        M = cv2.getRotationMatrix2D((w / 2, h / 2), rot, scale); cs, sn = abs(M[0, 0]), abs(M[0, 1])
        nw, nh = int(h * sn + w * cs) + 2, int(h * cs + w * sn) + 2; M[0, 2] += nw / 2 - w / 2; M[1, 2] += nh / 2 - h / 2
        im = cv2.warpAffine(im, M, (nw, nh), flags=cv2.INTER_LINEAR); h, w = nh, nw
    x0, y0 = int(cx - w / 2), int(cy - h / 2); X0, Y0 = max(0, x0), max(0, y0); X1, Y1 = min(W, x0 + w), min(H, y0 + h)
    if X0 >= X1 or Y0 >= Y1: return
    s = im[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0]; a = s[..., 3:4].astype(np.float32) / 255 * alpha
    fr[Y0:Y1, X0:X1] = (fr[Y0:Y1, X0:X1] * (1 - a) + s[..., :3] * a).astype(np.uint8)
@functools.lru_cache(maxsize=200)
def card(txt, size, kind=0): return card_img(txt, size, kind)
def pcard(fr, txt, x, y, t, size=100, kind=0, rot=0.0):
    if t <= 0: return
    k = clamp(t / .28); pop = 1 + .3 * (1 - back(k)) if k < 1 else 1.0
    jig = rot + .6 * math.sin(int(t * 8) * 2.7 + y * .01)
    im = card(txt, size, kind); s0 = min(1.0, (W - 110) / im.shape[1])
    put(fr, im, x, y, s0 * pop, min(1, k * 3), jig)
def title(fr, txt, t, kind=0, size=112): pcard(fr, txt, CX, 440, t, size, kind, -1.6)
def title2(fr, txt, t, kind=3, size=104): pcard(fr, txt, CX, 625, t, size, kind, 1.4)
def layer():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); return s, cairo.Context(s)
def comp(fr, s):
    a = np.ndarray((H, W, 4), np.uint8, s.get_data()); al = a[..., 3:4].astype(np.float32) / 255
    fr[:] = np.clip(fr * (1 - al) + a[..., [2, 1, 0]], 0, 255).astype(np.uint8)

# ---------- doodle props
def hair_pile(c, x, y, T, n=26, k=1.0):
    rng = np.random.default_rng(11)
    for i in range(int(n * k)):
        sx = x + rng.normal(0, 120); sy = y + rng.normal(0, 22); L = rng.uniform(80, 170); d = rng.choice([-1, 1])
        ink(c, None, T, [(sx + j * L / 8, sy + d * 18 * math.sin(j * 1.3 + i)) for j in range(9)], 50 + i, 4, close=False, amp=.8)
def falling_hair(c, x, y, T, k=1.0, n=4, spread=320, depth=520):
    for i in range(n):
        ph = (T * .7 + i / n) % 1; fx = x - spread / 2 + i * spread / max(1, n - 1); fy = y + ph * depth
        c.save(); c.move_to(fx, fy); c.curve_to(fx + 30, fy + 50, fx - 30, fy + 100, fx + 10, fy + 150)
        c.set_source_rgba(*INK, .9 * k * (1 - ph)); c.set_line_width(6); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); c.restore()
def tape(c, x0, y0, x1, y1, T, txt, k=1.0):
    ang = math.atan2(y1 - y0, x1 - x0); L = math.hypot(x1 - x0, y1 - y0) * k
    if L < 10: return
    c.save(); c.translate(x0, y0); c.rotate(ang)
    ink(c, 'FFD65C', T, [(0, -26), (L, -26), (L, 26), (0, 26)], 7, 5, amp=1.2)
    c.select_font_face('DejaVu Sans', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(30); c.set_source_rgb(*INK)
    c.rectangle(0, -26, L, 52); c.clip(); x = 20
    while x < L: c.move_to(x, 11); c.show_text(txt); x += c.text_extents(txt).x_advance + 30
    c.restore()
def post(c, x, y, T):
    ink(c, '145C45', T, [(x - 18, y - 220), (x + 18, y - 220), (x + 22, y), (x - 22, y)], 3, 6)
    ink(c, 'FFD65C', T, [(x - 20, y - 170), (x + 20, y - 170), (x + 20, y - 140), (x - 20, y - 140)], 4, 4)
    ink(c, '145C45', T, ellipse_pts(x, y, 50, 14), 5, 6)
def magnifier(c, x, y, s, T, rot=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(max(s, 1e-3), max(s, 1e-3))
    ink(c, '6B3A1E', T, [(30, 30), (110, 110), (95, 125), (15, 45)], 8, 6); ink(c, 'DFF3FF', T, ellipse_pts(0, 0, 55, 55), 9, 8); c.restore()
def skin_root(c, x, y, s, T, mood='sad', thick=1.0, frizz=0.0, shine=0.0, shield=0.0, bricks=None, hair=1.0):
    c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    ink(c, 'F2C9A8', T, [(-300, 0), (300, 0), (300, 260), (-300, 260)], 20, 7, amp=1.5)
    ink(c, None, T, [(-300, 40), (-100, 30), (100, 46), (300, 36)], 21, 4, close=False, amp=1.2)
    if shield > 0:
        c.save(); c.translate(0, 120); c.scale(shield, shield)
        ink(c, None, T, [(0, -190), (150, -150), (160, 0), (90, 120), (0, 170), (-90, 120), (-160, 0), (-150, -150)], 24, 7, amp=1.0)
        c.restore()
        c.save(); c.translate(0, 120); c.scale(shield, shield)
        path(c, [(0, -190), (150, -150), (160, 0), (90, 120), (0, 170), (-90, 120), (-160, 0), (-150, -150)]); c.set_source_rgba(.55, .85, 1, .35); c.fill(); c.restore()
    ink(c, 'E9967A', T, drop_pts(0, 150, 70, 110, math.pi), 22, 6)
    face(c, 0, 165, .9, mood, T, blink=(int(T * 8) % 29 == 0))
    if bricks is not None:
        nb = int(bricks * 9)
        for i in range(nb): ink(c, 'E8B54A', T, [(-34, 34 - i * 50), (34, 34 - i * 50), (34, -10 - i * 50), (-34, -10 - i * 50)], 70 + i, 5, amp=.8)
    if hair > 0:
        n = 12; Lh = 420 * hair
        pts = [(math.sin(j * 1.9 + T * 3) * 34 * frizz * (j / n) + math.sin(j * .8) * 6, 40 - Lh * j / n) for j in range(n + 1)]
        ink(c, None, T, pts, 23, 15 * thick, close=False, amp=.9)
    if shine > 0:
        for j, (px, py) in enumerate([(-40, -120), (50, -300), (-35, -430)]):
            r = 22 * shine * (1 + .3 * math.sin(T * 8 + j))
            c.move_to(px - r, py); c.line_to(px + r, py); c.move_to(px, py - r); c.line_to(px, py + r); c.set_source_rgba(1, 1, 1, shine); c.set_line_width(5); c.stroke()
    c.restore()
def coin(c, x, y, r, sym, col, T):
    ink(c, col, T, ellipse_pts(x, y, r, r), 31, 6)
    c.select_font_face('DejaVu Sans', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(r * .78); e = c.text_extents(sym)
    c.move_to(x - e.width / 2 - e.x_bearing, y - e.height / 2 - e.y_bearing); c.set_source_rgb(1, 1, 1); c.show_text(sym)
def fly_coin(c, t, x0, y0, x1, y1, sym, col, T, r=70):
    if t <= 0: return
    u = ease(clamp(t / .7)); x = lerp(x0, x1, u); y = lerp(y0, y1, u) - 260 * math.sin(math.pi * u)
    if u < 1: coin(c, x, y, r * back(clamp(t / .2)), sym, col, T)
    else:   # sparkle burst on arrival
        v = t - .7
        if v < .5:
            for j in range(8):
                a = j * math.pi / 4; r0, r1 = 40 + 120 * v, 70 + 160 * v
                c.move_to(x1 + r0 * math.cos(a), y1 + r0 * math.sin(a)); c.line_to(x1 + r1 * math.cos(a), y1 + r1 * math.sin(a))
            c.set_source_rgba(1, .95, .5, 1 - v / .5); c.set_line_width(7); c.stroke()
def pill_bottle(c, x, y, s, T, mood='sad'):
    shadow(c, x, y + 130 * s, 80 * s); c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    ink(c, 'FBF7EE', T, [(-70, -60), (70, -60), (75, 120), (-75, 120)], 41, 7); ink(c, 'E8B54A', T, [(-80, -110), (80, -110), (80, -60), (-80, -60)], 42, 7)
    ink(c, 'DCEFE4', T, [(-55, -10), (55, -10), (55, 50), (-55, 50)], 43, 4); face(c, 0, 80, .9, mood, T); c.restore()
def jar(c, x, y, s, T, fill=.6):
    shadow(c, x, y + 200 * s, 190 * s); c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    ink(c, 'E6F2F5', T, [(-150, -150), (150, -150), (170, -100), (170, 180), (140, 200), (-140, 200), (-170, 180), (-170, -100)], 51, 8)
    if fill > 0: ink(c, 'C98A4B', T, [(-155, 190 - 150 * fill), (155, 190 - 150 * fill), (160, 175), (130, 190), (-130, 190), (-160, 175)], 52, 5)
    ink(c, '145C45', T, [(-165, -200), (165, -200), (165, -150), (-165, -150)], 53, 7); c.restore()
def tawa(c, x, y, s, T, fire=1.0):
    c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    if fire > 0:
        for j in range(3):
            fx = -80 + j * 80; fh = 70 + 20 * math.sin(T * 12 + j)
            ink(c, 'F7A531', T, [(fx - 30, 150), (fx, 150 - fh), (fx + 30, 150)], 80 + j, 5, amp=2.5)
    ink(c, '3A3A3A', T, ellipse_pts(0, 0, 260, 70), 81, 7); ink(c, '555555', T, ellipse_pts(0, -8, 220, 52), 82, 4)
    ink(c, '6B3A1E', T, [(250, -16), (440, -24), (440, 12), (250, 14)], 83, 6); c.restore()
def steam(c, x, y, T, n=3):
    for j in range(n):
        ph = (T * .8 + j / n) % 1; sx = x - 60 + j * 60; sy = y - ph * 200
        c.move_to(sx, sy); c.curve_to(sx + 20, sy - 30, sx - 20, sy - 60, sx, sy - 90); c.set_source_rgba(1, 1, 1, .8 * (1 - ph)); c.set_line_width(7); c.stroke()
def grinder(c, x, y, s, T, spin=1.0):
    c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3)); jig = 4 * math.sin(T * 40) * spin; c.translate(jig, 0)
    ink(c, 'FBF7EE', T, [(-150, 120), (150, 120), (150, 270), (-150, 270)], 91, 7)
    ink(c, 'DDEFFA', T, [(-120, -200), (120, -200), (100, 120), (-100, 120)], 92, 7)
    ink(c, '145C45', T, [(-130, -250), (130, -250), (130, -200), (-130, -200)], 93, 7)
    for j in range(24):
        a = T * 9 + j; rr = 70 * ((j * 37) % 10) / 10; c.arc(rr * math.cos(a), 40 + 50 * math.sin(a * .7), 8, 0, 2 * math.pi); c.set_source_rgba(.55, .3, .15, 1); c.fill()
    c.restore()
def tube(c, x, y, s, T):
    c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    ink(c, 'F7B2A8', T, [(-60, -300), (60, -300), (60, 300), (-60, 300)], 95, 7); c.restore()
def bowl(c, x, y, s, T, liquid='7FC4E8'):
    c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    ink(c, 'DDE1E5', T, [(-160, 0), (-140, 90), (-80, 130), (80, 130), (140, 90), (160, 0)], 101, 7)
    ink(c, liquid, T, ellipse_pts(0, 0, 160, 34), 102, 6); c.restore()
def spoon(c, x, y, s, T, rot=-.5):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(max(s, 1e-3), max(s, 1e-3))
    ink(c, 'C9CDD2', T, [(-12, 0), (12, 0), (12, 260), (-12, 260)], 111, 6); ink(c, 'DDE1E5', T, ellipse_pts(0, -50, 62, 44), 112, 7); c.restore()
def moon(c, x, y, r, T):
    ink(c, 'FFE9A0', T, ellipse_pts(x, y, r, r), 121, 6)
    c.arc(x + r * .5, y - r * .25, r * .85, 0, 2 * math.pi); c.set_source_rgba(.08, .2, .3, 1); c.fill()
def sun(c, x, y, r, T):
    for j in range(10):
        a = j * .628 + T * .6; c.move_to(x + r * 1.25 * math.cos(a), y + r * 1.25 * math.sin(a)); c.line_to(x + r * 1.6 * math.cos(a), y + r * 1.6 * math.sin(a))
    c.set_source_rgb(*INK); c.set_line_width(8); c.stroke(); ink(c, 'FFC93C', T, ellipse_pts(x, y, r, r), 122, 7)
def calendar(c, x, y, s, T, m):
    c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    ink(c, 'FBF7EE', T, [(-170, -170), (170, -170), (170, 170), (-170, 170)], 131, 7); ink(c, '145C45', T, [(-170, -170), (170, -170), (170, -90), (-170, -90)], 132, 7)
    c.select_font_face('DejaVu Sans', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(180); e = c.text_extents(str(m))
    c.move_to(-e.width / 2 - e.x_bearing, 40 - e.height / 2 - e.y_bearing); c.set_source_rgb(*INK); c.show_text(str(m)); c.restore()
def oil_bottle(c, x, y, s, T, tilt=0.0):
    shadow(c, x, y + 150 * s, 80 * s); c.save(); c.translate(x, y); c.rotate(tilt); c.scale(max(s, 1e-3), max(s, 1e-3))
    ink(c, 'F7C948', T, [(-80, -40), (80, -40), (85, 140), (-85, 140)], 141, 7); ink(c, 'F7C948', T, [(-30, -120), (30, -120), (30, -40), (-30, -40)], 142, 7)
    ink(c, '145C45', T, [(-36, -150), (36, -150), (36, -120), (-36, -120)], 143, 6); face(c, 0, 60, .9, 'happy', T); c.restore()
def blob(c, x, y, s, T, mood='sad', cough=0.0, scarf=True, cap=False, baby=False, seed=7):
    """round sick kid 'Golu': scarf, red nose when coughing"""
    sh_ = 1 + .08 * cough
    shadow(c, x, y + 150 * s, 110 * s)
    c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s * sh_, 1e-3))
    for lx in (-40, 40): ink(c, None, T, [(lx, 110), (lx, 140)], seed + lx, 7, close=False, amp=.8); ink(c, '1E102C', T, ellipse_pts(lx + (10 if lx > 0 else -10), 146, 20, 9), seed + lx + 2, 3, amp=.6)
    ink(c, 'FFD9B8', T, ellipse_pts(0, 0, 120, 125, 60), seed, 8, amp=1.0)
    _shade(c, wob_pts(ellipse_pts(0, 0, 120, 125, 60), T, 1.0, seed), 'FFF1E4', 'B07A55')
    path(c, wob_pts(ellipse_pts(0, 0, 120, 125, 60), T, 1.0, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    ink(c, '2E1B12', T, [(-100, -70), (-60, -112), (0, -126), (60, -112), (100, -70), (60, -86), (20, -100), (-20, -88), (-60, -96)], seed + 5, 6, amp=.8)   # hair
    if scarf and not baby:
        ink(c, 'E05A47', T, [(-112, 50), (112, 50), (104, 86), (-104, 86)], seed + 6, 6, amp=.8); ink(c, 'E05A47', T, [(50, 80), (80, 80), (90, 150), (56, 150)], seed + 7, 6, amp=.8)
    if baby:
        ink(c, '7FC4E8', T, ellipse_pts(0, 60, 26, 20), seed + 8, 5, amp=.6)    # pacifier
    face2(c, 0, -10, 1.15, mood, T, blink=((int(T * 8) + seed) % 37 == 0))
    if cough > 0: c.arc(0, 18, 9, 0, 2 * math.pi); c.set_source_rgba(.95, .35, .35, 1); c.fill()
    if cap:
        ink(c, '7FA7E8', T, [(-90, -90), (0, -190), (90, -90)], seed + 9, 6, amp=.8); ink(c, 'FFFFFF', T, ellipse_pts(0, -196, 20, 20), seed + 10, 5, amp=.6)
    c.restore()
def cough_burst(c, x, y, k, T, left=False):
    if k <= 0: return
    d = -1 if left else 1
    for j in range(3):
        a = (-.4 + j * .4); L = 60 + 90 * k
        c.move_to(x + d * 30 * math.cos(a), y + 30 * math.sin(a)); c.line_to(x + d * L * math.cos(a), y + L * math.sin(a))
    c.set_source_rgb(*INK); c.set_line_width(8); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    for j in range(4):
        px = x + d * (90 + 40 * j) * k; py = y - 20 + 25 * math.sin(j * 2 + T * 6); ink(c, 'FFFFFF', T, ellipse_pts(px, py, 16 + 4 * j, 12 + 3 * j), 600 + j, 4, amp=.8)
def syrup(c, x, y, s, T, mood='squint', yawn=False, seed=71, tilt=0.0):
    shadow(c, x, y + 150 * s, 70 * s); c.save(); c.translate(x, y); c.rotate(tilt); c.scale(max(s, 1e-3), max(s, 1e-3))
    ink(c, 'B5462F', T, [(-70, -70), (70, -70), (75, 140), (-75, 140)], seed, 7, amp=.9)
    ink(c, 'E9E9E9', T, [(-28, -120), (28, -120), (28, -70), (-28, -70)], seed + 1, 6, amp=.6)
    ink(c, 'FBF7EE', T, [(-55, 20), (55, 20), (55, 90), (-55, 90)], seed + 2, 4, amp=.6)
    face2(c, 0, -20, .8, mood, T)
    if yawn: c.save(); c.translate(0, -2); c.scale(1, 1.3); c.arc(0, 0, 10, 0, 2 * math.pi); c.restore(); c.set_source_rgb(*INK); c.fill()
    c.restore()
def honey_jar(c, x, y, s, T, mood='happy', seed=81, crown=False, arms=None):
    shadow(c, x, y + 150 * s, 100 * s); c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    sw = math.sin(T * 5 + seed) * 14
    for (ax0, ay0, ax1, ay1) in (arms or [(-100, 20, -140, 50 + sw), (100, 20, 140, 50 - sw)]):
        ink(c, None, T, [(ax0, ay0), ((ax0 + ax1) / 2, (ay0 + ay1) / 2 - 6), (ax1, ay1)], seed + int(ax1), 6, close=False, amp=.8); c.arc(ax1, ay1, 7, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill()
    body = [(-100, -80), (100, -80), (115, -40), (115, 120), (90, 145), (-90, 145), (-115, 120), (-115, -40)]
    ink(c, 'F2A93B', T, body, seed, 8, amp=.9); _shade(c, wob_pts(body, T, .9, seed), 'FFD978', 'A0600F'); path(c, wob_pts(body, T, .9, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    ink(c, 'E8D7B8', T, [(-110, -130), (110, -130), (110, -80), (-110, -80)], seed + 1, 7, amp=.7)
    ink(c, 'C0392B', T, [(-60, -130), (-40, -100), (-20, -130), (0, -100), (20, -130), (40, -100), (60, -130)], seed + 2, 4, close=False, amp=.5)
    face2(c, 0, 30, 1.0, mood, T, blink=((int(T * 8) + seed) % 41 == 0))
    if crown: ink(c, 'FFD65C', T, [(-50, -130), (-50, -190), (-25, -160), (0, -200), (25, -160), (50, -190), (50, -130)], seed + 3, 6, amp=.6)
    c.restore()
def ginger(c, x, y, s, T, mood='happy', seed=91):
    shadow(c, x, y + 120 * s, 100 * s); c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    body = [(-120, 40), (-130, -10), (-90, -40), (-70, -110), (-30, -120), (-20, -60), (20, -70), (40, -130), (80, -120), (90, -50), (130, -30), (125, 40), (60, 90), (-60, 90)]
    ink(c, 'D9A35C', T, body, seed, 8, amp=1.2); _shade(c, wob_pts(body, T, 1.2, seed), 'F2CC8C', '7A4A1A'); path(c, wob_pts(body, T, 1.2, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    for j in range(3): ink(c, None, T, [(-80 + j * 70, 60), (-60 + j * 70, 50)], seed + 5 + j, 3, close=False, amp=.5)
    face2(c, 0, 10, 1.0, mood, T); c.restore()
def glass(c, x, y, s, T, mood='happy', seed=101, steam_k=1.0, salt=False):
    shadow(c, x, y + 150 * s, 80 * s); c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    body = [(-85, -120), (85, -120), (70, 140), (-70, 140)]
    ink(c, 'DDF0FA', T, body, seed, 8, amp=.9); ink(c, 'A9D8F2', T, [(-80, -60), (80, -60), (70, 135), (-70, 135)], seed + 1, 4, amp=.7)
    face2(c, 0, 30, .9, mood, T)
    if salt:
        for j in range(8): c.arc(-50 + (j * 37) % 100, -40 + (j * 23) % 30, 5, 0, 2 * math.pi)
        c.set_source_rgb(1, 1, 1); c.fill()
    c.restore()
    if steam_k > 0: steam(c, x, y - 130 * s, T, 3)
def throat(c, x, y, s, T, itch=1.0, coat=0.0, warm=0.0, swell=0.0, seed=111):
    """side view of the throat: a pink tube with an angry itchy lining that calms down"""
    c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    if warm > 0:
        rg = cairo.RadialGradient(0, 0, 20, 0, 0, 330); rg.add_color_stop_rgba(0, 1, .6, .2, .55 * warm); rg.add_color_stop_rgba(1, 1, .6, .2, 0)
        c.arc(0, 0, 330, 0, 2 * math.pi); c.set_source(rg); c.fill()
    w = 120 + 40 * swell
    head = ellipse_pts(-30, -330, 190, 170, 50)                         # side-profile head so it reads as a throat
    ink(c, 'FFD9B8', T, head, seed + 40, 8, amp=1.0)
    c.arc(-10, -370, 12, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill()
    ink(c, None, T, [(110, -300), (150, -290), (120, -270)], seed + 41, 6, close=False, amp=.6)
    ink(c, 'F4A7A0', T, [(-w, -200), (w, -200), (w, 300), (-w, 300)], seed, 8, amp=1.0)
    ink(c, 'C8605A', T, [(-w + 40, -200), (w - 40, -200), (w - 40, 300), (-w + 40, 300)], seed + 1, 5, amp=1.0)
    if itch > 0:
        for j in range(7):
            yy = -170 + j * 66; jx = 8 * math.sin(T * 30 + j) * itch
            for side in (-1, 1):
                x0 = side * (w - 40)
                ink(c, 'E0453A', T, [(x0, yy), (x0 - side * 34 * itch + jx, yy + 18), (x0, yy + 36)], seed + 10 + j * 2 + side, 4, amp=.6)
    if coat > 0:
        h = 500 * coat
        c.rectangle(-w + 40, -200, 2 * (w - 40), h); c.set_source_rgba(.97, .7, .2, .75); c.fill()
        for j in range(3): c.arc(-30 + j * 30, -200 + h, 14, 0, math.pi); c.set_source_rgba(.97, .7, .2, .85); c.fill()
    c.restore()
def zzz(c, x, y, T):
    c.select_font_face('DejaVu Sans', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    for j in range(3):
        ph = (T * .6 + j / 3) % 1; c.set_font_size(30 + 30 * ph); c.move_to(x + 40 * j + 30 * ph, y - 90 * ph - 40 * j); c.set_source_rgba(1, 1, 1, 1 - ph); c.show_text('z')
def bed(c, x, y, s, T):
    c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    ink(c, '8C5A3C', T, [(-260, 0), (260, 0), (260, 120), (-260, 120)], 121, 7); ink(c, 'FBF7EE', T, [(-250, -40), (-120, -40), (-120, 10), (-250, 10)], 122, 5)
    ink(c, '7FA7E8', T, [(-130, -60), (250, -60), (250, 20), (-130, 20)], 123, 6); c.restore()
def grater(c, x, y, s, T):
    c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    ink(c, 'C9CDD2', T, [(-70, -160), (70, -160), (90, 160), (-90, 160)], 131, 7)
    for j in range(5):
        for i in range(3): ink(c, None, T, [(-40 + i * 40, -110 + j * 55), (-30 + i * 40, -98 + j * 55)], 132 + i + j * 3, 4, close=False, amp=.4)
    ink(c, '6B3A1E', T, [(-30, -200), (30, -200), (30, -160), (-30, -160)], 150, 5); c.restore()
def drops(c, x0, y0, x1, y1, t, col='F2C14E', n=3):
    for j in range(n):
        ph = (t * 1.6 + j / n) % 1; c.arc(lerp(x0, x1, ph), lerp(y0, y1, ph * ph), 12, 0, 2 * math.pi); c.set_source_rgba(*h2(col, 1 - .3 * ph)); c.fill()
def clock(c, x, y, r, T, k=1.0):
    c.save(); c.translate(x, y); c.scale(max(k, 1e-3), max(k, 1e-3)); ink(c, 'FBF7EE', T, ellipse_pts(0, 0, r, r, 40), 141, 7)
    a = T * 2; c.move_to(0, 0); c.line_to(r * .7 * math.cos(a), r * .7 * math.sin(a)); c.move_to(0, 0); c.line_to(0, -r * .5); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke(); c.restore()
def big_x(c, x, y, r, k):
    if k <= 0: return
    c.set_source_rgba(.85, .2, .25, 1); c.set_line_width(22 * k); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(x - r, y - r); c.line_to(x + r, y + r); c.move_to(x + r, y - r); c.line_to(x - r, y + r); c.stroke()
def sun2(c, x, y, r, T): sun(c, x, y, r, T)

# ---------- 81 rasoi-zehar: doodle cast — rajma bean, nutmeg, sweet/bitter almond, rice bowl, cooker, pot
TOTAL = 82.3
BGC = dict(s1='E9893A', s1b='3A8FD1', s2='9C5BB8', s3='2E9E6B', s4='E0617A', s5='5B6BD6', s6='F0A23B', s7='17756B', s8='145C45')

def kidney_pts(rx=110, ry=72, n=44):
    out = []
    for i in range(n):
        a = 2 * math.pi * i / n; x = rx * math.cos(a); y = ry * math.sin(a)
        if y < 0: y += 34 * math.exp(-(x / 48) ** 2)
        out.append((x, y))
    return out
def legs(c, T, seed, xs=(-36, 36), y0=60, y1=100):
    for lx in xs:
        ink(c, None, T, [(lx, y0), (lx, y1)], seed + lx, 7, close=False, amp=.8)
        ink(c, '1E102C', T, ellipse_pts(lx + (9 if lx > 0 else -9), y1 + 6, 18, 8), seed + lx + 2, 3, amp=.6)
def bean(c, x, y, s, T, mood='angry', raw=True, seed=301, rot=0.0, hop_=0.0):
    y -= 40 * hop_ * s; shadow(c, x, y + 112 * s, 90 * s)
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(max(s, 1e-3), max(s, 1e-3))
    legs(c, T, seed)
    P = kidney_pts(); col, hi, lo = ('7E2233', 'B9566A', '4A0F1C') if raw else ('C0606C', 'EFA3AC', '7E2E3A')
    ink(c, col, T, P, seed, 8, amp=1.0); _shade(c, wob_pts(P, T, 1.0, seed), hi, lo)
    path(c, wob_pts(P, T, 1.0, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    face2(c, 0, 4, .95, mood, T, blink=((int(T * 8) + seed) % 37 == 0), dark=True)
    if not raw:
        for j in range(3):
            ph = (T * .8 + j / 3) % 1; sx = -40 + j * 40; sy = -70 - ph * 90
            c.move_to(sx, sy); c.curve_to(sx + 14, sy - 20, sx - 14, sy - 40, sx, sy - 60); c.set_source_rgba(1, 1, 1, .8 * (1 - ph)); c.set_line_width(6); c.stroke()
    c.restore()
def nutmeg(c, x, y, s, T, mood='happy', seed=331, hop_=0.0):
    y -= 40 * hop_ * s; shadow(c, x, y + 135 * s, 90 * s)
    c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    legs(c, T, seed, y0=95, y1=125)
    P = ellipse_pts(0, 0, 100, 118, 50)
    ink(c, 'A8693A', T, P, seed, 8, amp=1.0); _shade(c, wob_pts(P, T, 1.0, seed), 'D9A06A', '5E3415')
    for j in range(5):                                   # wrinkly nutmeg grooves
        yy = -90 + j * 42
        ink(c, None, T, [(-80 + 10 * (j % 2), yy), (-40, yy + 12), (0, yy - 4), (40, yy + 10), (78 - 8 * (j % 2), yy)], seed + 10 + j, 3, close=False, amp=.9)
    path(c, wob_pts(P, T, 1.0, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    ink(c, 'F7E3C4', T, ellipse_pts(0, 6, 62, 46, 30), seed + 20, 4, amp=.6)          # face patch so the face reads
    face2(c, 0, 6, .95, mood, T, blink=((int(T * 8) + seed) % 41 == 0))
    c.restore()
def almond_pts(w=72, h=112, n=44):
    out = []
    for i in range(n):
        a = 2 * math.pi * i / n; f = .32 + .68 * ((1 - math.cos(a)) / 2)
        out.append((w * math.sin(a) * f, -h * math.cos(a)))
    return out
def almond(c, x, y, s, T, mood='happy', bitter=False, seed=361, rot=0.0, hop_=0.0):
    y -= 40 * hop_ * s; shadow(c, x, y + 125 * s, 70 * s)
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(max(s, 1e-3), max(s, 1e-3))
    legs(c, T, seed, xs=(-26, 26), y0=100, y1=128)
    P = almond_pts(); col, hi, lo = ('6E4423', 'A0703F', '3A200C') if bitter else ('D49A5B', 'F5CB92', '8A5524')
    ink(c, col, T, P, seed, 8, amp=.9); _shade(c, wob_pts(P, T, .9, seed), hi, lo)
    for j in range(4): ink(c, None, T, [(-30 + j * 20, -40 + (j % 2) * 30), (-24 + j * 20, -10 + (j % 2) * 30)], seed + 5 + j, 3, close=False, amp=.5)
    path(c, wob_pts(P, T, .9, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    face2(c, 0, 40, .85, mood, T, blink=((int(T * 8) + seed) % 43 == 0), dark=bitter)
    c.restore()
def rice_bowl(c, x, y, s, T, mood='happy', brown=False, dots=0, seed=391, hop_=0.0):
    y -= 40 * hop_ * s; shadow(c, x, y + 120 * s, 150 * s)
    c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    grain = 'C9965E' if brown else 'FFFDF6'
    ink(c, grain, T, [(-150, -10), (-120, -80), (-60, -118), (0, -128), (60, -118), (120, -80), (150, -10)], seed, 7, amp=1.0)
    rng = np.random.default_rng(seed)
    for j in range(22):
        gx, gy = rng.uniform(-115, 115), rng.uniform(-100, -20)
        if abs(gx) > 120 + gy * .6: continue
        c.save(); c.translate(gx, gy); c.rotate(rng.uniform(0, 3)); c.scale(1, .45); c.arc(0, 0, 12, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(*h2('8C5A2E' if brown else 'D9D2C0', .8)); c.set_line_width(2.5); c.stroke()
    for j in range(int(dots)):
        gx, gy = rng.uniform(-110, 110), rng.uniform(-95, -20); c.arc(gx, gy, 9, 0, 2 * math.pi); c.set_source_rgba(.33, .36, .4, .95); c.fill()
    body = [(-165, -10), (165, -10), (140, 80), (80, 120), (-80, 120), (-140, 80)]
    ink(c, 'EAF3FA', T, body, seed + 1, 8, amp=.9); _shade(c, wob_pts(body, T, .9, seed + 1), 'FFFFFF', '9DB4C8')
    path(c, wob_pts(body, T, .9, seed + 1)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    ink(c, '3A8FD1', T, [(-158, 14), (158, 14), (152, 34), (-152, 34)], seed + 2, 4, amp=.6)
    face2(c, 0, 68, .85, mood, T, blink=((int(T * 8) + seed) % 39 == 0))
    c.restore()
def cooker(c, x, y, s, T, whistle=1.0, seed=421):
    c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    jig = 3 * math.sin(T * 40) * whistle; c.translate(jig, 0)
    shadow(c, 0, 190, 200)
    body = [(-170, -60), (170, -60), (175, 150), (140, 185), (-140, 185), (-175, 150)]
    ink(c, 'C9CDD2', T, body, seed, 8, amp=.9); _shade(c, wob_pts(body, T, .9, seed), 'F2F4F6', '7F868D')
    path(c, wob_pts(body, T, .9, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    ink(c, 'AEB4BA', T, [(-185, -95), (185, -95), (185, -60), (-185, -60)], seed + 1, 7, amp=.7)
    ink(c, '2B2B2B', T, [(180, -92), (400, -110), (405, -78), (180, -64)], seed + 2, 6, amp=.7)
    wy = -150 - 12 * abs(math.sin(T * 14)) * whistle
    ink(c, '2B2B2B', T, [(-24, wy), (24, wy), (24, -95), (-24, -95)], seed + 3, 6, amp=.5)
    face2(c, 0, 60, 1.0, 'happy', T)
    c.restore()
    if whistle > 0: steam(c, x, y + (-170 - 12) * s, T, 3)
def pot(c, x, y, s, T, tilt=0.0, water=1.0, starch=0.0, seed=451):
    c.save(); c.translate(x, y); c.rotate(tilt); c.scale(max(s, 1e-3), max(s, 1e-3))
    body = [(-190, -110), (190, -110), (180, 120), (140, 160), (-140, 160), (-180, 120)]
    ink(c, 'B9C0C7', T, body, seed, 8, amp=.9); _shade(c, wob_pts(body, T, .9, seed), 'EEF1F4', '6F7880')
    path(c, wob_pts(body, T, .9, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    if water > 0: ink(c, 'F4F1E6' if starch > .3 else 'BFE3F5', T, ellipse_pts(0, -110, 180, 34), seed + 1, 6, amp=.8)
    for sx in (-1, 1): ink(c, '2B2B2B', T, [(sx * 190, -90), (sx * 250, -96), (sx * 250, -66), (sx * 190, -60)], seed + 2 + sx, 6, amp=.6)
    face2(c, 0, 30, 1.0, 'happy', T)
    c.restore()
def ache(c, x, y, T, k=1.0):
    if k <= 0: return
    for j in range(3):
        ph = (T * 2 + j / 3) % 1; a = -1.2 + j * 1.2; r0 = 40 + 40 * ph
        cx_, cy_ = x + r0 * math.cos(a), y + r0 * math.sin(a)
        c.move_to(cx_, cy_); c.line_to(cx_ + 18, cy_ + 10); c.line_to(cx_ + 4, cy_ + 18); c.line_to(cx_ + 24, cy_ + 32)
        c.set_source_rgba(*h2('FFE14D', k * (1 - ph * .6))); c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
def star(c, x, y, r, col='FFE14D'):
    pts = [(x + (r if i % 2 == 0 else r * .45) * math.cos(-math.pi / 2 + i * math.pi / 5), y + (r if i % 2 == 0 else r * .45) * math.sin(-math.pi / 2 + i * math.pi / 5)) for i in range(10)]
    path(c, pts); c.set_source_rgba(*h2(col)); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
def dizzy(c, x, y, T, k=1.0, R=120):
    if k <= 0: return
    for j in range(4):
        a = T * 4 + j * math.pi / 2; star(c, x + R * math.cos(a), y + .35 * R * math.sin(a), 22 * k)
def tick(c, x, y, r, k):
    if k <= 0: return
    c.save(); c.translate(x, y); c.scale(max(k, 1e-3), max(k, 1e-3))
    ink(c, '2FB36B', 0, ellipse_pts(0, 0, r, r, 30), 501, 6, amp=.5)
    c.move_to(-r * .45, 0); c.line_to(-r * .1, r * .35); c.line_to(r * .5, -r * .35); c.set_source_rgb(1, 1, 1); c.set_line_width(r * .2); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); c.restore()
def bubbles(c, x, y, T, n=6, spread=140, seed=700):
    for j in range(n):
        ph = (T * 1.2 + j / n) % 1; bx = x - spread / 2 + (j * 53) % spread + 10 * math.sin(T * 3 + j); by = y - 120 * ph
        ink(c, 'FFFFFF', T, ellipse_pts(bx, by, 10 + 8 * ph, 10 + 8 * ph, 16), seed + j, 3, amp=.4)
def soil_water(c, y, T):
    ink(c, '8C5A3C', T, [(60, y), (1020, y), (1020, y + 90), (60, y + 90)], 811, 6, amp=1.2)
    for j in range(9): c.arc(110 + j * 105, y + 45, 9, 0, 2 * math.pi)
    c.set_source_rgba(.45, .28, .16, 1); c.fill()
    pts = [(60 + i * 40, y - 18 + 8 * math.sin(i * 1.1 + T * 3)) for i in range(25)] + [(1020, y), (60, y)]
    ink(c, '6FC1EA', T, pts, 812, 5, amp=.8)

# ---------- scenes
NAMES = (('राजमा', 'bean'), ('जायफल', 'nut'), ('कड़वा बादाम', 'alm'), ('चावल', 'rice'))
def cast(c, kind, x, y, s, T, mood, hop_=0.0, seed=0):
    if kind == 'bean': bean(c, x, y, s, T, mood, seed=600 + seed, hop_=hop_)
    elif kind == 'nut': nutmeg(c, x, y, s, T, mood, seed=630 + seed, hop_=hop_)
    elif kind == 'alm': almond(c, x, y, s, T, mood, bitter=True, seed=660 + seed, hop_=hop_)
    else: rice_bowl(c, x, y, s, T, mood, brown=True, seed=690 + seed, hop_=hop_)

def scene_s1(fr, t, T):   # hook — cover frame (0-5.08)
    fr[:] = bg(BGC['s1']); s, c = layer()
    for i, (x, y, sc) in enumerate(((265, 1000, 1.25), (805, 1000, 1.2), (270, 1300, 1.2), (790, 1310, .98))):
        k = NAMES[i][1]; cast(c, k, x, y, sc, T, 'angry', hop_=.25 * hop(T + i * .2, .7), seed=i)
    comp(fr, s)
    title(fr, 'रसोई की 4 चीज़ें', t + 2, 3, 116); title2(fr, 'जो ज़हर बन जाती हैं', t + 2, 0, 100)

def scene_s1b(fr, t, T):   # four items line-up (0-3.93)
    fr[:] = bg(BGC['s1b']); s, c = layer()
    xs = (145, 400, 670, 935)
    for i, x in enumerate(xs):
        v = t - (.15 + i * .38)
        if v <= 0: continue
        y = 1150 - 300 * (1 - eout(v / .35)) - 30 * hop(v, .5) * (v > .35)
        cast(c, NAMES[i][1], x, y, .82 if i < 3 else .66, T, 'squint' if v > 2 else 'wow', seed=10 + i)
    comp(fr, s)
    title(fr, 'हर एक का', t + .1, 0, 116); title2(fr, 'सही तरीका', t - .1, 3, 116)
    for i, x in enumerate(xs):
        v = t - (.45 + i * .38)
        if v > 0: pcard(fr, NAMES[i][0], x, 1340, v, 40, 2, (-3, 2, -2, 3)[i])

def scene_s2(fr, t, T):   # raw rajma (0-10.02)
    fr[:] = bg(BGC['s2']); s, c = layer()
    if t < 5.79:
        bean(c, 290, 1140, 1.6 * back(clamp(t / .35)), T, 'angry', seed=611)
        for j, (bx, by, r_) in enumerate(((120, 1340, -.4), (430, 1350, .3))): bean(c, bx, by, .45, T, 'angry', seed=620 + j, rot=r_)
        if t > 1.6:
            blob(c, 770, 1130, 1.15 * back(clamp((t - 1.6) / .35)), T, 'sad' if t > 3.0 else 'wow', scarf=False)
            ache(c, 900, 1230, T, ease(clamp((t - 3.0) / .4)))
        comp(fr, s)
        title(fr, '1  राजमा', t + .3, 0, 124)
        if t > 1.83: title2(fr, 'कच्चा या अधपका', t - 1.83, 3, 104)
        if t > 3.1: pcard(fr, 'पेट में ज़हर जैसा', 770, 1360, t - 3.1, 50, 2, 3)
    else:
        u = t - 5.79
        for j in range(5):
            v = u - .15 * j
            if v > 0: bean(c, 160 + j * 190, 1010, .58 * back(clamp(v / .3)), T, 'angry', seed=640 + j, rot=(-.2, .15, -.1, .2, -.15)[j])
        blob(c, 540, 1250, 1.0, T, 'sad', scarf=False); ache(c, 680, 1300, T)
        comp(fr, s)
        title(fr, 'सिर्फ़ 4-5 दाने', u + .2, 3, 118)
        if u > .6: title2(fr, 'कच्चे भी काफ़ी', u - .6, 0, 104)
        if u > 1.8: pcard(fr, 'उल्टी', 250, 1250, u - 1.8, 56, 0, -4)
        if u > 2.3: pcard(fr, 'पेट दर्द', 830, 1250, u - 2.3, 56, 0, 4)

def scene_s3(fr, t, T):   # rajma right way (0-8.09)
    fr[:] = bg(BGC['s3']); s, c = layer()
    if t < 2.66:
        moon(c, 820, 840, 70 * back(clamp((t - 1.2) / .3)), T)
        bowl(c, 540, 1170, 1.25 * back(clamp((t - .2) / .35)), T, '7FC4E8')
        for j in range(4): bean(c, 440 + j * 65, 1150 + 8 * math.sin(T * 3 + j), .28, T, 'squint', seed=650 + j, rot=.3 * j)
        bubbles(c, 540, 1140, T, 5, 220)
        comp(fr, s); title(fr, 'सही तरीका', t + .3, 0, 120)
        if t > 1.26: title2(fr, 'रात भर भिगोओ', t - 1.26, 3, 108)
    elif t < 4.07:
        u = t - 2.66; tl = -.55 * ease(clamp(u / .4))
        c.save(); c.translate(540, 1170); c.rotate(tl); c.translate(-540, -1170); bowl(c, 540, 1170, 1.25, T, '7FC4E8'); c.restore()
        drops(c, 330, 1130, 260, 1420, u, '7FC4E8', 5)
        for j in range(3): bean(c, 520 + j * 70, 1180, .28, T, 'happy', seed=660 + j)
        comp(fr, s); title(fr, 'सही तरीका', 2, 0, 120); title2(fr, 'वो पानी फेंक दो', u + .1, 3, 108)
    elif t < 5.97:
        u = t - 4.07
        cooker(c, 450, 1150, 1.15 * back(clamp(u / .35)), T, whistle=clamp((u - .6) / .3))
        comp(fr, s); title(fr, 'सही तरीका', 2, 0, 120); title2(fr, 'कुकर में पकाओ', u + .1, 3, 108)
    else:
        u = t - 5.97
        bean(c, 540, 1140, 1.35 * back(clamp(u / .35)), T, 'happy', raw=False, seed=670)
        tick(c, 800, 960, 60, back(clamp((u - .5) / .3)))
        comp(fr, s); title(fr, 'सही तरीका', 2, 0, 120); title2(fr, 'दाना पूरा गल जाए', u + .1, 3, 104)

def scene_s4(fr, t, T):   # nutmeg (0-12.29)
    fr[:] = bg(BGC['s4']); s, c = layer()
    if t < 4.12:
        nutmeg(c, 290, 1140, 1.4 * back(clamp(t / .35)), T, 'happy')
        if t > 1.9:
            u = t - 1.9; bowl(c, 770, 1200, .85 * back(clamp(u / .35)), T, 'E8A54A')
            for j in range(10): c.arc(700 + (j * 37) % 140, 1195 + (j * 13) % 14, 6, 0, 2 * math.pi)
            c.set_source_rgba(.45, .25, .1, 1); c.fill(); tick(c, 900, 1030, 50, back(clamp((u - .4) / .3)))
        comp(fr, s); title(fr, '2  जायफल', t + .3, 0, 124)
        if t > 1.95: title2(fr, 'चुटकी भर = ठीक', t - 1.95, 3, 106)
    elif t < 8.37:
        u = t - 4.12
        spoon(c, 250, 1120, 1.2 * back(clamp(u / .3)), T, rot=-.35)
        c.save(); c.translate(250, 1120); c.rotate(-.35); c.translate(0, -50)
        for j in range(14): c.arc(-40 + (j * 29) % 80, -10 - (j * 17) % 40, 11, 0, 2 * math.pi)
        c.set_source_rgba(.6, .36, .16, 1); c.fill(); c.restore()
        nutmeg(c, 300, 820, .5, T, 'angry', seed=335)
        blob(c, 760, 1150, 1.15, T, 'squint' if int(T * 3) % 2 else 'wow', scarf=False)
        dizzy(c, 760, 980, T, ease(clamp((u - 1.7) / .3)))
        comp(fr, s); title(fr, 'चम्मच भर', u + .2, 0, 120); title2(fr, 'तो ख़तरा', u - .1, 3, 108)
        for j, (lab, ts, x, y) in enumerate((('चक्कर', 1.87, 560, 900), ('घबराहट', 2.67, 900, 1330), ('उल्टी', 3.3, 560, 1340))):
            if u > ts: pcard(fr, lab, x, y, u - ts, 52, 0, (-4, 3, -2)[j])
    else:
        u = t - 8.37
        nutmeg(c, 320, 1140, 1.3, T, 'happy', seed=336)
        c.save(); c.translate(760, 1170); k = back(clamp((u - .9) / .3)); c.scale(max(k, 1e-3), max(k, 1e-3))
        for j in range(8): c.arc(-30 + (j * 23) % 60, -(j * 11) % 30, 9, 0, 2 * math.pi)
        c.set_source_rgba(.6, .36, .16, 1); c.fill(); c.restore()
        tick(c, 760, 1000, 55, back(clamp((u - 1.3) / .3)))
        comp(fr, s); title(fr, 'सही तरीका', u + .2, 0, 120)
        if u > 1.1: title2(fr, 'चुटकी से ज़्यादा नहीं', u - 1.1, 3, 100)

def scene_s5(fr, t, T):   # bitter almond (0-14.23)
    fr[:] = bg(BGC['s5']); s, c = layer()
    if t < 5.8:
        xs = (130, 330, 540, 750, 950)
        for j, x in enumerate(xs):
            if j == 2 and t > 2.25: continue
            almond(c, x, 1130, .95 * back(clamp((t - .1 * j) / .3)), T, 'happy' if t < 2.6 else 'wow', seed=700 + j, hop_=.3 * hop(T + j * .17, .6))
        if t > 2.25:
            u = t - 2.25; x = lerp(1200, 540, eout(u / .6))
            almond(c, x, 1130, 1.08, T, 'angry', bitter=True, seed=710)
        comp(fr, s); title(fr, '3  कड़वा बादाम', t + .3, 0, 116)
        if t > 2.25: title2(fr, 'मीठों में छुपा', t - 2.25, 3, 106)
        if t > 3.0: pcard(fr, 'कड़वा', 540, 1360, t - 3.0, 50, 0, -3)
    elif t < 8.38:
        u = t - 5.8
        almond(c, 540, 1100, 1.8 * back(clamp(u / .35)), T, 'angry', bitter=True, seed=711)
        for j, (x, d) in enumerate(((180, -1), (900, 1))): almond(c, x + d * 60 * eout(u / .8), 1250, .75, T, 'wow', seed=720 + j)
        comp(fr, s); title(fr, 'कड़वे में', u + .2, 0, 120); title2(fr, 'ज़हर होता है', u, 3, 110)
    else:
        u = t - 8.38
        if u < 3.97:
            blob(c, 330, 1150, 1.2, T, 'angry' if u > 1.1 else 'squint', scarf=False)
            if u > 1.1:
                v = u - 1.1; ax = lerp(450, 900, eout(v / .7)); ay = 1100 - 180 * math.sin(math.pi * clamp(v / .7))
                almond(c, ax, ay, .5, T, 'wow', bitter=True, seed=712, rot=v * 6)
                for j in range(3): c.move_to(440, 1110 + (j - 1) * 30); c.line_to(500 + 40 * clamp(v / .3), 1100 + (j - 1) * 40)
                c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
            comp(fr, s); title(fr, 'सही तरीका', u + .2, 0, 120)
            if u > 1.08: title2(fr, 'कड़वा लगे? थूक दो', u - 1.08, 3, 102)
        else:
            v = u - 3.97
            blob(c, 330, 1170, 1.0 * back(clamp(v / .35)), T, 'wow', scarf=False, baby=True)
            almond(c, 760, 1160, .95, T, 'happy', seed=713)
            comp(fr, s); title(fr, 'बच्चों को', v + .2, 0, 120); title2(fr, 'ख़ास ध्यान से', v, 3, 110)

def scene_s6(fr, t, T):   # rice + arsenic (0-8.99)
    fr[:] = bg(BGC['s6']); s, c = layer()
    if t < 6.54:
        up = ease(clamp((t - 3.5) / .5))
        if t > 3.5: soil_water(c, 1290, T)
        rice_bowl(c, 290, 1110 - 40 * up, 1.0 * back(clamp(t / .35)), T, 'happy', brown=False, seed=741)
        rice_bowl(c, 770, 1110 - 40 * up, 1.22 * back(clamp((t - 2.2) / .35)), T, 'wow' if t > 3.6 else 'happy', brown=True, dots=clamp((t - 3.8) / 2.2) * 10, seed=742)
        if t > 3.6:
            for j in range(6):
                ph = ((t - 3.6) * .9 + j / 6) % 1; c.arc(700 + j * 28, 1290 - 210 * ph, 9, 0, 2 * math.pi); c.set_source_rgba(.33, .36, .4, 1 - ph * .5); c.fill()
        comp(fr, s); title(fr, '4  चावल', t + .3, 0, 124)
        if t > 2.3: title2(fr, 'ख़ासकर ब्राउन राइस', t - 2.3, 3, 100)
        if t > 3.8: pcard(fr, 'आर्सेनिक', 770, 830, t - 3.8, 54, 0, 3)
        if t > 3.6: pcard(fr, 'मिट्टी और पानी से', 400, 1235, t - 3.6, 40, 2, -2)
    else:
        u = t - 6.54
        rice_bowl(c, 250, 1180, .8, T, 'wow', brown=True, dots=8, seed=743)
        blob(c, 770, 1130, 1.2, T, 'sad', scarf=False)
        n = int(clamp(u / 2.2) * 14)
        for j in range(n): c.arc(690 + (j * 41) % 160, 1215 + (j * 29) % 50, 9, 0, 2 * math.pi)
        c.set_source_rgba(.33, .36, .4, .95); c.fill()
        c.move_to(420, 1150); c.line_to(560, 1150); c.move_to(530, 1125); c.line_to(560, 1150); c.line_to(530, 1175)
        c.set_source_rgb(*INK); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
        comp(fr, s); title(fr, 'धीरे-धीरे', u + .2, 0, 120); title2(fr, 'शरीर में जमा', u, 3, 110)

def scene_s7(fr, t, T):   # rice right way (0-7.79)
    fr[:] = bg(BGC['s7']); s, c = layer()
    if t < 3.38:
        bowl(c, 540, 1180, 1.25 * back(clamp(t / .35)), T, 'F4F1E6')
        for j in range(16):
            a = T * 4 + j * .6; r = 30 + j * 7; c.arc(540 + r * math.cos(a), 1180 + .22 * r * math.sin(a), 6, 0, 2 * math.pi)
        c.set_source_rgba(.85, .66, .42, 1); c.fill(); bubbles(c, 540, 1160, T, 6, 260)
        comp(fr, s); title(fr, 'सही तरीका', t + .3, 0, 120)
        if t > 1.28: title2(fr, '3-4 बार धोओ', t - 1.28, 3, 110)
    elif t < 4.98:
        u = t - 3.38
        bowl(c, 400, 1200, 1.1, T, 'BFE3F5'); clock(c, 800, 1060, 110, T, back(clamp(u / .3)))
        comp(fr, s); title(fr, 'सही तरीका', 2, 0, 120); title2(fr, 'आधा घंटा भिगोओ', u + .1, 3, 104)
    else:
        u = t - 4.98; tl = -.5 * ease(clamp((u - 1.65) / .4))
        pot(c, 560, 1150, 1.0 * back(clamp(u / .35)), T, tilt=tl, starch=clamp((u - .8) / .6))
        if u < 1.65: steam(c, 560, 980, T, 3)
        if u > 1.9: drops(c, 360, 1060, 260, 1400, u, 'F7F4EA', 6)
        comp(fr, s); title(fr, 'सही तरीका', 2, 0, 120)
        title2(fr, 'ज़्यादा पानी में पकाओ' if u < 1.65 else 'माँड़ निकाल दो', (u + .1) if u < 1.65 else (u - 1.65), 3, 100)

def scene_s8(fr, t, T):   # recap (0-11.9)
    fr[:] = bg(BGC['s8']); s, c = layer()
    P = ((290, 900), (790, 900), (290, 1200), (790, 1200)); ts = (1.36, 3.16, 4.89, 6.79)
    for i, ((x, y), t0) in enumerate(zip(P, ts)):
        v = t - t0
        if v <= -0.0: continue
        sc = .78 * back(clamp(v / .35))
        if i == 0: bean(c, x, y, sc, T, 'happy', raw=False, seed=760)
        elif i == 1: nutmeg(c, x, y, sc * .9, T, 'happy', seed=761)
        elif i == 2: almond(c, x, y, sc, T, 'happy', seed=762)
        else: rice_bowl(c, x, y, sc * .9, T, 'happy', brown=True, seed=763)
        tick(c, x + 150, y - 80, 36, back(clamp((v - .3) / .3)))
    comp(fr, s)
    title(fr, 'याद रखो', t + .3, 3, 120)
    if t > 8.25: title2(fr, 'रसोई वाले को भेजो', t - 8.25, 0, 104)
    for i, ((x, y), t0, lab) in enumerate(zip(P, ts, ('पूरा पका राजमा', 'जायफल चुटकी भर', 'कड़वा? थूक दो', 'चावल धोकर'))):
        if t > t0 + .2: pcard(fr, lab, x, y + 150, t - t0 - .2, 40, 2, (-3, 3, -2, 2)[i])

# ---------- subtitles, logo, transitions
FS = ImageFont.truetype('/home/claude/studio/fonts/doc/nsd-600.ttf', 46, layout_engine=ImageFont.Layout.RAQM)
@functools.lru_cache(maxsize=400)
def sub_img(txt, hi):
    words = txt.split(' '); ws = [FS.getlength(w + ' ') for w in words]; tw = int(sum(ws)) + 40
    im = Image.new('RGBA', (tw + 40, 110), (0, 0, 0, 0)); d = ImageDraw.Draw(im); x = 30
    for i, (w_, wd) in enumerate(zip(words, ws)):
        col = (255, 214, 92, 255) if i == hi else (255, 255, 255, 255)
        d.text((x, 18), w_, font=FS, fill=col, stroke_width=6, stroke_fill=(30, 16, 44, 255)); x += wd
    return np.array(im)
def subtitle(fr, T):
    for g in SUBS:
        if g['s'] <= T < g['e']:
            hi = max([i for i, ts in enumerate(g['t']) if ts <= T] or [0]); put(fr, sub_img(' '.join(g['w']), hi), CX, 1470); return
_L = cv2.cvtColor(cv2.imread('/home/claude/studio/fnh_logoB_2048.png', cv2.IMREAD_UNCHANGED), cv2.COLOR_BGRA2RGBA); LOGO = cv2.resize(_L, (96, int(_L.shape[0] * 96 / _L.shape[1])), interpolation=cv2.INTER_AREA)
SCN = {'s1': scene_s1, 's1b': scene_s1b, 's2': scene_s2, 's3': scene_s3, 's4': scene_s4, 's5': scene_s5, 's6': scene_s6, 's7': scene_s7, 's8': scene_s8}
def render(T):
    l = TL[0]
    for x in TL:
        if x['start'] <= T: l = x
    t = T - l['start']; fr = np.zeros((H, W, 3), np.uint8)
    if l['id'] in SCN: SCN[l['id']](fr, t, T)
    else: scene_seed(fr, l['id'], t, T)
    return fr, l, t
def frame(T):
    fr, l, t = render(T)
    i = TL.index(l)
    if i > 0 and t < .32:        # iris wipe: new colour scene opens from a circle
        prev, _, _ = render(l['start'] - .001); k = ease(t / .32)
        m = np.zeros((H, W), np.uint8); cv2.circle(m, (CX, 1000), int(1250 * k), 255, -1, cv2.LINE_AA); m = (m[..., None] / 255.)
        fr = (prev * (1 - m) + fr * m).astype(np.uint8)
        s, c = layer(); r = 1250 * k
        if r > 5: c.arc(CX, 1000, r, 0, 2 * math.pi); c.set_source_rgb(*INK); c.set_line_width(14); c.stroke()
        comp(fr, s)
    subtitle(fr, T); put(fr, LOGO, 960, 300)
    return fr

if __name__ == '__main__':
    if sys.argv[1] == 'stills':
        for x in sys.argv[2].split(','): Image.fromarray(frame(float(x))).save(f'/tmp/dr_{float(x):.1f}.png')
        sys.exit()
    f0, f1, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]; tmp = out.replace('.mp4', '.tmp.mp4')
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
    for k in range(f0, f1): p.stdin.write(frame(k / FPS).tobytes())
    p.stdin.close(); p.wait()
    if p.returncode == 0: os.replace(tmp, out)
