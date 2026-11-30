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



# ---------- 82 masala-paani: jeera, dalchini, laung, masala glass, chai cup, pan, strainer
TOTAL = 62.3
BGC = dict(s1='7B4FC9', s2='2E9E6B', s2a='F0A23B', s2b='5B6BD6', s2c='E0617A', s3='17756B', s4='3A8FD1', s5='145C45')

def jeera(c, x, y, s, T, mood='happy', seed=1001, rot=-.35, hop_=0.0):
    y -= 40 * hop_ * s; shadow(c, x, y + 120 * s, 80 * s)
    c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3)); legs(c, T, seed, xs=(-26, 26), y0=80, y1=110)
    c.save(); c.rotate(rot)
    P = [(60 * math.sin(a) * (1 - .25 * abs(math.cos(a))), -130 * math.cos(a)) for a in [2 * math.pi * i / 40 for i in range(40)]]
    ink(c, 'A99158', T, P, seed, 8, amp=.9); _shade(c, wob_pts(P, T, .9, seed), 'D7C287', '6C5A2C')
    for j in (-30, -10, 10, 30): ink(c, None, T, [(j, -110 + abs(j)), (j, 110 - abs(j))], seed + 5 + j, 3, close=False, amp=.5)
    path(c, wob_pts(P, T, .9, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    ink(c, None, T, [(0, -130), (8, -165)], seed + 2, 6, close=False, amp=.4)
    c.restore()
    ink(c, 'FBF3DC', T, ellipse_pts(0, 10, 44, 34, 24), seed + 3, 4, amp=.5)
    face2(c, 0, 12, .8, mood, T, blink=((int(T * 8) + seed) % 41 == 0)); c.restore()
def dalchini(c, x, y, s, T, mood='happy', seed=1031, hop_=0.0):
    y -= 40 * hop_ * s; shadow(c, x, y + 175 * s, 70 * s)
    c.save(); c.translate(x, y); c.rotate(.12); c.scale(max(s, 1e-3), max(s, 1e-3)); legs(c, T, seed, xs=(-24, 24), y0=150, y1=175)
    P = [(-55, -170), (55, -170), (58, 160), (-58, 160)]
    ink(c, 'B4652F', T, P, seed, 8, amp=.8); _shade(c, wob_pts(P, T, .8, seed), 'DE9561', '6E3511')
    for j in (-30, 0, 30): ink(c, None, T, [(j, -150), (j + 4, 150)], seed + 4 + j, 3, close=False, amp=.6)
    path(c, wob_pts(P, T, .8, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    ink(c, '8E4A1E', T, ellipse_pts(0, -170, 55, 20, 26), seed + 1, 6, amp=.5)
    c.arc(0, -170, 14, 0, 6.28); c.arc_negative(0, -170, 30, 6.28, 0); c.set_source_rgb(*INK); c.set_line_width(3); c.stroke()
    ink(c, 'FBF3DC', T, ellipse_pts(0, 10, 46, 36, 24), seed + 3, 4, amp=.5)
    face2(c, 0, 12, .8, mood, T, blink=((int(T * 8) + seed) % 43 == 0)); c.restore()
def laung(c, x, y, s, T, mood='happy', seed=1061, hop_=0.0):
    y -= 40 * hop_ * s; shadow(c, x, y + 150 * s, 60 * s)
    c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3)); legs(c, T, seed, xs=(-20, 20), y0=125, y1=150)
    P = [(-60, -60), (60, -60), (34, 130), (-34, 130)]
    ink(c, '6B4128', T, P, seed, 8, amp=.7); _shade(c, wob_pts(P, T, .7, seed), '9A6A47', '3A2010')
    for j in range(4):
        a = -math.pi / 2 + (j - 1.5) * .7; ink(c, '5A3420', T, [(30 * math.cos(a) * .6, -60), (70 * math.cos(a), -60 + 70 * math.sin(a)), (40 * math.cos(a), -95)], seed + 10 + j, 6, amp=.5)
    ink(c, '7E5236', T, ellipse_pts(0, -115, 40, 40, 24), seed + 1, 7, amp=.6)
    ink(c, 'FBF3DC', T, ellipse_pts(0, 15, 40, 32, 24), seed + 3, 4, amp=.5)
    face2(c, 0, 17, .75, mood, T, blink=((int(T * 8) + seed) % 37 == 0)); c.restore()
def masala_glass(c, x, y, s, T, mood='happy', fill=1.0, col='D9A24A', steam_k=1.0, seed=1091):
    shadow(c, x, y + 160 * s, 100 * s); c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    G = [(-110, -150), (110, -150), (85, 150), (-85, 150)]
    if fill > 0:
        top = 150 - 280 * fill
        c.save(); path(c, wob_pts(G, T, .8, seed)); c.clip(); c.rectangle(-120, top, 240, 320); c.set_source_rgba(*h2(col, .95)); c.fill()
        c.arc(-40, top + 60, 8, 0, 6.28); c.arc(30, top + 120, 6, 0, 6.28); c.set_source_rgba(1, 1, 1, .5); c.fill(); c.restore()
    path(c, wob_pts(G, T, .8, seed)); c.set_source_rgba(1, 1, 1, .25); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    c.move_to(-80, -120); c.line_to(-66, 120); c.set_source_rgba(1, 1, 1, .7); c.set_line_width(10); c.stroke()
    face2(c, 0, 50, .95, mood, T, blink=((int(T * 8) + seed) % 39 == 0)); c.restore()
    if steam_k > 0: steam(c, x, y - 170 * s, T, 3)
def chai_cup(c, x, y, s, T, mood='happy', cubes=1.0, seed=1121):
    shadow(c, x, y + 120 * s, 120 * s); c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    C = [(-130, -90), (130, -90), (105, 100), (70, 120), (-70, 120), (-105, 100)]
    ink(c, 'FFFFFF', T, C, seed, 8, amp=.8); _shade(c, wob_pts(C, T, .8, seed), 'FFFFFF', 'B8C3CC')
    path(c, wob_pts(C, T, .8, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    ink(c, 'B9773F', T, ellipse_pts(0, -90, 128, 26), seed + 1, 6, amp=.6)
    c.arc(150, 0, 48, -1.3, 1.3); c.set_source_rgb(*INK); c.set_line_width(14); c.stroke()
    face2(c, 0, 20, .95, mood, T)
    for j in range(int(3 * cubes)): ink(c, 'FFFFFF', T, [(-40 + j * 40 - 22, -150 - j * 10), (-40 + j * 40 + 22, -150 - j * 10), (-40 + j * 40 + 22, -110 - j * 10), (-40 + j * 40 - 22, -110 - j * 10)], seed + 3 + j, 5, amp=.5)
    c.restore()
def sugar_cube(c, x, y, s, T, seed=1151):
    ink(c, 'FFFFFF', T, [(x - 45 * s, y - 45 * s), (x + 45 * s, y - 45 * s), (x + 45 * s, y + 45 * s), (x - 45 * s, y + 45 * s)], seed, 6, amp=.6)
    for j in range(5): c.arc(x - 25 * s + (j * 23 % 50) * s, y - 20 * s + (j * 17 % 40) * s, 4 * s, 0, 6.28)
    c.set_source_rgba(.8, .8, .85, 1); c.fill()
def samosa(c, x, y, s, T, seed=1161):
    ink(c, 'E7A64B', T, [(x, y - 90 * s), (x + 95 * s, y + 70 * s), (x - 95 * s, y + 70 * s)], seed, 7, amp=.8)
    for j in range(4): c.arc(x - 30 * s + j * 20 * s, y + 20 * s - (j % 2) * 25 * s, 5 * s, 0, 6.28)
    c.set_source_rgba(.6, .35, .1, 1); c.fill()
def pan(c, x, y, s, T, liquid='D9A24A', boil=1.0, seed=1171):
    c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    B = [(-170, -70), (170, -70), (150, 80), (-150, 80)]
    ink(c, 'B9C0C7', T, B, seed, 8, amp=.8); _shade(c, wob_pts(B, T, .8, seed), 'EEF1F4', '6F7880')
    path(c, wob_pts(B, T, .8, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    ink(c, liquid, T, ellipse_pts(0, -70, 165, 28), seed + 1, 6, amp=.6)
    ink(c, '2B2B2B', T, [(170, -60), (360, -80), (362, -50), (170, -34)], seed + 2, 6, amp=.6)
    for j in range(5):
        ph = (T * 2 + j / 5) % 1; c.arc(-110 + j * 55, -72 - 20 * ph, 8 + 6 * ph, 0, 6.28); c.set_source_rgba(1, 1, 1, boil * (1 - ph)); c.fill()
    face2(c, 0, 10, .9, 'happy', T); c.restore()
def strainer(c, x, y, s, T, rot=0.0, seed=1191):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(max(s, 1e-3), max(s, 1e-3))
    ink(c, 'DDE1E5', T, ellipse_pts(0, 0, 80, 80, 30), seed, 7, amp=.6)
    for j in range(-3, 4): c.move_to(j * 20, -75 + abs(j) * 8); c.line_to(j * 20, 75 - abs(j) * 8)
    for j in range(-3, 4): c.move_to(-75 + abs(j) * 8, j * 20); c.line_to(75 - abs(j) * 8, j * 20)
    c.set_source_rgba(.5, .55, .6, 1); c.set_line_width(2); c.stroke()
    ink(c, '2B2B2B', T, [(78, -8), (240, -16), (240, 12), (78, 8)], seed + 1, 5, amp=.5); c.restore()
def stick_pair(c, T, k1, k2):
    for j, (x, thin) in enumerate(((330, True), (760, False))):
        k = k1 if thin else k2
        if k <= 0: continue
        c.save(); c.translate(x, 1150); c.rotate(.15); c.scale(max(k, 1e-3), max(k, 1e-3))
        if thin:
            ink(c, 'D9A06A', T, [(-50, -220), (50, -220), (50, 220), (-50, 220)], 1201, 7, amp=.7)
            for r in range(6): c.arc(0, -220, 8 + r * 7, 0, 6.28)
            c.set_source_rgb(*INK); c.set_line_width(2.5); c.stroke()
            for r in range(5): ink(c, None, T, [(-40 + r * 20, -200), (-40 + r * 20, 200)], 1210 + r, 2, close=False, amp=.4)
        else:
            ink(c, '6E3511', T, [(-70, -200), (70, -200), (75, 200), (-75, 200)], 1221, 8, amp=1.2)
            ink(c, '4A220A', T, ellipse_pts(0, -200, 70, 26, 24), 1222, 6, amp=.6)
            c.arc(-10, -200, 30, 0, 6.28); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
        c.restore()

def three_spices(c, T, mood='happy', k=(1, 1, 1), y=1300, xs=(210, 540, 870), sc=.75):
    if k[0] > 0: jeera(c, xs[0], y - 20, sc * k[0], T, mood, hop_=.25 * hop(T, .6))
    if k[1] > 0: dalchini(c, xs[1], y - 60, sc * .9 * k[1], T, mood, hop_=.25 * hop(T + .2, .6))
    if k[2] > 0: laung(c, xs[2], y - 30, sc * k[2], T, mood, hop_=.25 * hop(T + .4, .6))

# ---------- scenes
def scene_s1(fr, t, T):   # hook + cover (0-8.65)
    fr[:] = bg(BGC['s1']); s, c = layer()
    if t < 1.71 or t >= 3.87:
        u = 0 if t < 1.71 else t - 3.87
        masala_glass(c, 540, 975, .92 * (1 if t < 1.71 else back(clamp(u / .35))), T, 'happy')
        if t < 1.71: three_spices(c, T, 'happy', y=1340, sc=.9)
        else: three_spices(c, T, 'happy', k=(back(clamp((t - 6.03) / .35)), back(clamp((t - 7.04) / .35)), back(clamp((t - 8.1) / .35))), y=1340, sc=.9)
        comp(fr, s)
        if t < 1.71: title(fr, 'वज़न के लिए', t + 2, 3, 112); title2(fr, '3 मसालों वाला पानी', t + 2, 0, 104)
        else:
            title(fr, 'ये पानी पियो', u + .2, 0, 116); title2(fr, '3 मसालों वाला', u, 3, 108)
    else:
        u = t - 1.71
        chai_cup(c, 540, 1120, 1.3 * back(clamp(u / .35)), T, 'happy' if u < .9 else 'sad', cubes=1.0)
        big_x(c, 540, 1120, 200, back(clamp((u - .9) / .3)))
        comp(fr, s); title(fr, 'सुबह की मीठी चाय', u + .2, 0, 110); title2(fr, 'छोड़ो', u - .5, 3, 120)

def scene_s2(fr, t, T):   # one job each (0-2.0)
    fr[:] = bg(BGC['s2']); s, c = layer()
    three_spices(c, T, 'happy', k=tuple(back(clamp((t - .15 * j) / .35)) for j in range(3)), y=1220, sc=.95)
    comp(fr, s); title(fr, 'हर मसाले का', t + .2, 0, 116); title2(fr, 'एक काम', t, 3, 116)

def scene_s2a(fr, t, T):  # jeera (0-4.33)
    fr[:] = bg(BGC['s2a']); s, c = layer()
    jeera(c, 280, 1150, 1.25 * back(clamp(t / .35)), T, 'happy')
    puff = 1.0 - .25 * ease(clamp((t - 2.9) / .8))
    c.save(); c.translate(770, 1150); c.scale(1.3 * puff, 1.0); c.translate(-770, -1150)
    blob(c, 770, 1150, .95, T, 'sad' if t < 2.9 else 'happy', scarf=False); c.restore()
    if t > 2.9: tick(c, 900, 960, 50, back(clamp((t - 3.3) / .3)))
    comp(fr, s); title(fr, '1  जीरा', t + .2, 0, 124)
    title2(fr, 'खाना पचाता है' if t < 2.83 else 'पेट फूलना कम', (t - .8) if t < 2.83 else (t - 2.83), 3, 108)

def scene_s2b(fr, t, T):  # dalchini (0-5.27)
    fr[:] = bg(BGC['s2b']); s, c = layer()
    dalchini(c, 230, 1160, 1.05 * back(clamp(t / .35)), T, 'happy')
    gx0, gx1, gy = 420, 990, 1330
    ink(c, 'FBF7EE', T, [(gx0 - 20, 880), (gx1 + 10, 880), (gx1 + 10, gy + 30), (gx0 - 20, gy + 30)], 1301, 6, amp=.6)
    c.move_to(gx0, 900); c.line_to(gx0, gy); c.line_to(gx1, gy); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    k1 = clamp((t - 1.2) / 1.2); k2 = clamp((t - 2.66) / 1.4)
    def curve(amp, k, col, w, dash=False):
        n = int(60 * k)
        if n < 2: return
        for i in range(n):
            xx = gx0 + (gx1 - gx0) * i / 60; yy = gy - 20 - amp * math.exp(-((i / 60 - .35) / .14) ** 2)
            (c.move_to if i == 0 else c.line_to)(xx, yy)
        c.set_source_rgba(*h2(col)); c.set_line_width(w); c.set_dash([18, 12] if dash else []); c.stroke(); c.set_dash([])
    curve(360, k1, '8E8E99', 8, True); curve(150, k2, '2FB36B', 11)
    comp(fr, s); title(fr, '2  दालचीनी', t + .2, 0, 120)
    if t > 1.24: title2(fr, 'शुगर एकदम ऊपर नहीं', t - 1.24, 3, 100)
    if t > 1.6: pcard(fr, 'मीठे के बाद', 700, 1420 - 30, t - 1.6, 44, 0, -2)

def scene_s2c(fr, t, T):  # laung (0-5.4)
    fr[:] = bg(BGC['s2c']); s, c = layer()
    laung(c, 260, 1160, 1.25 * back(clamp(t / .35)), T, 'happy')
    masala_glass(c, 760, 1130, .95, T, 'happy')
    for j in range(3):
        ph = (T * .7 + j / 3) % 1; ax = 420 + 260 * ph; ay = 1000 - 60 * math.sin(ph * 6)
        c.arc(ax, ay, 14 + 8 * ph, 0, 6.28); c.set_source_rgba(1, .9, .6, .8 * (1 - ph)); c.fill()
    if t > 2.4:
        sugar_cube(c, 540, 1380 - 40, .9, T); big_x(c, 540, 1340, 70, back(clamp((t - 2.6) / .3)))
    comp(fr, s); title(fr, '3  लौंग', t + .2, 0, 124)
    title2(fr, 'ख़ुशबू और स्वाद' if t < 2.4 else 'बिना चीनी भी अच्छा', (t - .75) if t < 2.4 else (t - 2.4), 3, 104)

def scene_s3(fr, t, T):   # recipe (0-15.54)
    fr[:] = bg(BGC['s3']); s, c = layer()
    if t < 5.92:
        if t < 3.79:
            grinder(c, 540, 1150, 1.15 * back(clamp((t - 1.4) / .35)), T, spin=1.0 if t > 2.2 else 0.0)
            three_spices(c, T, 'wow', k=(1, 1, 1), y=1450 - 60, sc=.45, xs=(220, 540, 860)) if t < 2.2 else None
        else:
            u = t - 3.79; jar(c, 540, 1150, 1.2 * back(clamp(u / .35)), T, fill=.75)
        comp(fr, s); title(fr, 'बनाने का तरीका', t + .2, 0, 116)
        if t > 1.63: title2(fr, 'तीनों बराबर पीस लो' if t < 3.79 else 'डिब्बे में बंद रखो', (t - 1.63) if t < 3.79 else (t - 3.79), 3, 100)
    elif t < 9.27:
        u = t - 5.92
        masala_glass(c, 420, 1150, 1.15, T, 'happy', fill=.8, col='BFE3F5', steam_k=0)
        spoon(c, 760, 1000, .9, T, rot=-.9)
        if u > 1.4: drops(c, 690, 1000, 470, 1020, u - 1.4, 'C9965E', 4)
        comp(fr, s); title(fr, 'एक गिलास पानी', u + .2, 0, 116)
        if u > 1.25: title2(fr, 'चौथाई चम्मच पाउडर', u - 1.25, 3, 100)
    elif t < 12.12:
        u = t - 9.27
        tawa(c, 470, 1250, .8, T, fire=1.0)
        pan(c, 470, 1140, .95, T, boil=1.0); steam(c, 470, 1020, T, 3)
        clock(c, 860, 900, 90, T, back(clamp(u / .3)))
        if u > 1.68: strainer(c, 840, 1250, .8 * back(clamp((u - 1.68) / .3)), T, rot=.2)
        comp(fr, s); title(fr, '5 से 7 मिनट उबालो', u + .2, 0, 104)
        if u > 1.68: title2(fr, 'फिर छान लो', u - 1.68, 3, 112)
    else:
        u = t - 12.12
        masala_glass(c, 400, 1150, 1.15, T, 'happy', fill=.8)
        honey_jar(c, 800, 1180, .8, T, 'happy')
        if u > 1.71: drops(c, 760, 1030, 470, 1000, u - 1.71, 'F2C14E', 3)
        comp(fr, s); title(fr, 'हल्का गुनगुना हो', u + .2, 0, 112)
        if u > 1.71: title2(fr, 'एक चम्मच शहद', u - 1.71, 3, 108)

def scene_s4(fr, t, T):   # when + rules (0-10.22)
    fr[:] = bg(BGC['s4']); s, c = layer()
    if t < 3.85:
        sun(c, 830, 900, 90 * back(clamp(t / .35)), T)
        masala_glass(c, 420, 1160, 1.15, T, 'happy')
        comp(fr, s); title(fr, 'कब पीना है?', t + .2, 0, 120)
        if t > .97: title2(fr, 'सुबह खाली पेट', t - .97, 3, 110)
        if t > 2.3: pcard(fr, 'रोज़ एक कप', 800, 1250, t - 2.3, 56, 2, 3)
    elif t < 6.13:
        u = t - 3.85
        honey_jar(c, 540, 1150, 1.15 * back(clamp(u / .35)), T, 'sad')
        big_x(c, 540, 1150, 190, back(clamp((u - .88) / .3)))
        comp(fr, s); title(fr, 'शुगर है?', u + .2, 3, 124)
        if u > .88: title2(fr, 'तो शहद मत डालो', u - .88, 0, 108)
    else:
        u = t - 6.13
        stick_pair(c, T, back(clamp(u / .35)), back(clamp((u - .25) / .35)))
        tick(c, 330, 870, 60, back(clamp((u - 1.88) / .3))); big_x(c, 760, 1150, 120, back(clamp((u - 2.2) / .3)))
        comp(fr, s); title(fr, 'दालचीनी सीलोन वाली', u + .2, 0, 100)
        if u > 1.88: title2(fr, 'पतली परतों वाली', u - 1.88, 3, 106)

def scene_s5(fr, t, T):   # recap (0-10.9)
    fr[:] = bg(BGC['s5']); s, c = layer()
    masala_glass(c, 540, 1140, .95, T, 'happy')
    if t > 3.3: sugar_cube(c, 200, 1000, 1.0 * back(clamp((t - 3.3) / .3)), T); big_x(c, 200, 1000, 70, back(clamp((t - 3.5) / .3)))
    if t > 4.15: samosa(c, 880, 1000, back(clamp((t - 4.15) / .3)), T); big_x(c, 880, 1000, 70, back(clamp((t - 4.35) / .3)))
    if t > 5.65:
        u = t - 5.65; bx = 160 + ((u * 160) % 800)
        blob(c, bx, 1380 - 30 * hop(u, .35), .5, T, 'happy', scarf=False)
    comp(fr, s)
    title(fr, 'याद रखो', t + .2, 3, 120)
    if 1.35 < t < 7.68: title2(fr, 'ये तभी काम करेगा', t - 1.35, 0, 104)
    if t > 7.68: title2(fr, 'अगला नुस्खा? कमेंट करो', t - 7.68, 0, 96)
    for j, (lab, ts, x, y) in enumerate((('मीठा कम', 3.3, 200, 1130), ('तला कम', 4.15, 880, 1130), ('रोज़ थोड़ा चलो', 5.65, 540, 845))):
        if t > ts + .15: pcard(fr, lab, x, y, t - ts - .15, 48, 2, (-3, 3, -2)[j])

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
SCN = {'s1': scene_s1, 's2': scene_s2, 's2a': scene_s2a, 's2b': scene_s2b, 's2c': scene_s2c, 's3': scene_s3, 's4': scene_s4, 's5': scene_s5}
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
