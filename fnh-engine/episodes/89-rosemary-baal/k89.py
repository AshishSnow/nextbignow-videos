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



# ---------- 79 baalon-me-tel: girl "Pari" with long hair, hands, coconut, oil bowl, shampoo
TOTAL = 72.9
BGC = dict(s1='F4845F', s1b='9C5BB8', s2='5B6BD6', s3='2E9E6B', s4='F0A23B', s5='17756B', s6='145C45')
HAIR = '3B2216'

def girl(c, x, y, s, T, mood='happy', oil=0.0, tight=0.0, flakes=0.0, shine=0.0, seed=801, L=.8):
    c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    ink(c, 'F28C6A', T, [(-190, 300), (-150, 200), (-60, 165), (60, 165), (150, 200), (190, 300)], seed + 1, 7, amp=.9)   # top / kurta
    hb = None
    if tight < .5:
        yb = 120 + 230 * L
        hb = [(-128, -60), (-150, 40), (-162, 150), (-168, yb - 20)] + [(-168 + j * 28, yb + (16 if j % 2 else 0)) for j in range(13)] + [(168, yb - 20), (162, 150), (150, 40), (128, -60), (0, -150)]
        ink(c, HAIR, T, hb, seed, 8, amp=1.1)
        for j in range(5): ink(c, None, T, [(-110 + j * 55, 40), (-118 + j * 58, yb - 30)], seed + 20 + j, 3, close=False, amp=.8)
        if oil > 0:
            c.save(); path(c, wob_pts(hb, T, 1.1, seed)); c.clip()
            gy = yb - 260 * oil
            lg = cairo.LinearGradient(0, gy, 0, yb + 20); lg.add_color_stop_rgba(0, 1, .8, .3, 0); lg.add_color_stop_rgba(.4, 1, .8, .3, .55); lg.add_color_stop_rgba(1, 1, .85, .35, .75)
            c.rectangle(-200, gy, 400, yb + 40 - gy); c.set_source(lg); c.fill()
            for j in range(4):
                c.move_to(-120 + j * 75, yb - 160 * oil); c.line_to(-110 + j * 75, yb - 40); c.set_source_rgba(1, 1, .85, .8 * oil); c.set_line_width(5); c.stroke()
            c.restore()
    else:   # tight high ponytail
        ink(c, HAIR, T, [(-30, -150), (30, -150), (60, -230), (120, -180), (170, -60), (190, 60), (150, 120), (120, 0), (80, -120), (20, -200)], seed + 2, 8, amp=1.0)
        ink(c, 'F0A23B', T, ellipse_pts(0, -160, 34, 20, 20), seed + 3, 5, amp=.5)
    ink(c, 'FFD9B8', T, [(-34, 120), (34, 120), (34, 175), (-34, 175)], seed + 4, 6, amp=.6)
    P = ellipse_pts(0, 0, 112, 122, 50)
    ink(c, 'FFD9B8', T, P, seed + 5, 8, amp=1.0); _shade(c, wob_pts(P, T, 1.0, seed + 5), 'FFF1E4', 'C9906A')
    path(c, wob_pts(P, T, 1.0, seed + 5)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    if tight >= .5:
        ink(c, HAIR, T, [(-116, -20), (-108, -92), (-56, -128), (0, -136), (56, -128), (108, -92), (116, -20), (90, -86), (0, -110), (-90, -86)], seed + 6, 6, amp=.7)
        for j in range(7):
            a = math.pi + .35 + j * .4; r0, r1 = 135, 165 + 10 * math.sin(T * 20 + j)
            c.move_to(r0 * math.cos(a), -20 + r0 * math.sin(a)); c.line_to(r1 * math.cos(a), -20 + r1 * math.sin(a))
        c.set_source_rgb(*h2('FFE14D')[:3]); c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    else:
        ink(c, HAIR, T, [(-120, -10), (-112, -92), (-58, -130), (0, -138), (58, -130), (112, -92), (120, -10), (82, -66), (30, -84), (-24, -68), (-74, -80)], seed + 6, 6, amp=.8)
    if flakes > 0:
        rng = np.random.default_rng(5)
        for j in range(int(18 * flakes)): c.arc(rng.uniform(-100, 100), rng.uniform(-125, -70), 6, 0, 2 * math.pi)
        c.set_source_rgb(1, 1, 1); c.fill()
    face2(c, 0, 25, 1.05, mood, T, blink=((int(T * 8) + seed) % 37 == 0))
    if shine > 0:
        for j, (px, py) in enumerate(((-130, 120), (140, 220), (-90, 300), (60, -150))):
            r = 24 * shine * (.8 + .3 * math.sin(T * 7 + j))
            c.move_to(px - r, py); c.line_to(px + r, py); c.move_to(px, py - r); c.line_to(px, py + r); c.set_source_rgba(1, 1, 1, shine); c.set_line_width(6); c.stroke()
    c.restore()
def hand(c, x, y, s, T, rot=0.0, seed=851):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(max(s, 1e-3), max(s, 1e-3))
    ink(c, 'F2C9A8', T, [(-34, 0), (34, 0), (30, 90), (-30, 90)], seed, 6, amp=.6)
    ink(c, 'FFD9B8', T, ellipse_pts(0, -20, 52, 44, 26), seed + 1, 6, amp=.6)
    for j in range(4): ink(c, 'FFD9B8', T, ellipse_pts(-36 + j * 24, -66 - 6 * (j in (1, 2)), 12, 22, 16), seed + 2 + j, 5, amp=.4)
    c.restore()
def coconut(c, x, y, s, T, mood='happy', seed=871):
    shadow(c, x, y + 125 * s, 110 * s); c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    legs(c, T, seed, y0=100, y1=128)
    P = ellipse_pts(0, 0, 125, 115, 50)
    ink(c, '7A4A26', T, P, seed, 8, amp=1.2); _shade(c, wob_pts(P, T, 1.2, seed), 'A87346', '4A2A12')
    for j in range(10): a = j * .63; ink(c, None, T, [(110 * math.cos(a), 100 * math.sin(a)), (128 * math.cos(a + .1), 118 * math.sin(a + .1))], seed + 5 + j, 3, close=False, amp=.4)
    path(c, wob_pts(P, T, 1.2, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    ink(c, 'FFFBF0', T, ellipse_pts(0, 8, 84, 74, 36), seed + 1, 6, amp=.7)
    face2(c, 0, 14, 1.0, mood, T, blink=((int(T * 8) + seed) % 41 == 0))
    c.restore()
def shampoo(c, x, y, s, T, mood='happy', seed=891):
    shadow(c, x, y + 160 * s, 80 * s); c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    ink(c, 'F7B2C4', T, [(-75, -80), (75, -80), (85, 150), (-85, 150)], seed, 7, amp=.9)
    ink(c, 'FFFFFF', T, [(-20, -130), (20, -130), (20, -80), (-20, -80)], seed + 1, 6, amp=.5)
    ink(c, 'FFFFFF', T, [(-20, -150), (60, -150), (60, -130), (-20, -130)], seed + 2, 5, amp=.5)
    face2(c, 0, 40, .9, mood, T); c.restore()
def thermo(c, x, y, s, k, T):
    c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    ink(c, 'FBF7EE', T, [(-22, -150), (22, -150), (22, 90), (-22, 90)], 901, 6, amp=.5); ink(c, 'F26B3A', T, ellipse_pts(0, 110, 40, 40, 24), 902, 6, amp=.5)
    h = 230 * k; c.rectangle(-10, 90 - h, 20, h); c.set_source_rgb(*h2('F26B3A')[:3]); c.fill(); c.restore()
def comment_bubble(fr, txt, x, y, t, rot):
    pcard(fr, txt, x, y, t, 46, 0, rot)
def heat_lines(c, x, y, T, k=1.0):
    for j in range(3):
        ph = (T * 1.5 + j / 3) % 1; sx = x - 50 + j * 50; sy = y - ph * 80
        c.move_to(sx, sy); c.curve_to(sx + 14, sy - 20, sx - 14, sy - 40, sx, sy - 60); c.set_source_rgba(1, .55, .2, k * (1 - ph)); c.set_line_width(7); c.stroke()



# ---------- 83 thyroid-goli: thyroid butterfly, pill, capsules, milk, isabgol, vein
TOTAL = 71.4
BGC = dict(s1='27A06B', s2='5B6BD6', s3='E0617A', s4='F0A23B', s5='9C5BB8', s6='145C45')

def thyroid(c, x, y, s, T, mood='sad', seed=1401, glow=0.0):
    c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    if glow > 0:
        rg = cairo.RadialGradient(0, 0, 40, 0, 0, 260); rg.add_color_stop_rgba(0, 1, .95, .6, .55 * glow); rg.add_color_stop_rgba(1, 1, .95, .6, 0)
        c.arc(0, 0, 260, 0, 6.28); c.set_source(rg); c.fill()
    flap = .06 * math.sin(T * 5)
    for side in (-1, 1):
        c.save(); c.rotate(side * flap)
        W = [(side * 30, -40), (side * 120, -130), (side * 200, -110), (side * 215, 10), (side * 170, 120), (side * 80, 130), (side * 30, 50)]
        ink(c, 'F28CA0', T, W, seed + (side > 0), 8, amp=1.0); _shade(c, wob_pts(W, T, 1.0, seed + (side > 0)), 'FFC4CF', 'B8526A')
        path(c, wob_pts(W, T, 1.0, seed + (side > 0))); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
        face2(c, side * 120, 10, .75, mood, T, blink=((int(T * 8) + seed + side) % 41 == 0))
        c.restore()
    ink(c, 'E46F8A', T, ellipse_pts(0, 30, 44, 50, 24), seed + 5, 7, amp=.6)
    c.restore()
def pill(c, x, y, s, T, mood='happy', seed=1431, rot=0.0, hop_=0.0):
    y -= 40 * hop_ * s; shadow(c, x, y + 80 * s, 75 * s)
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(max(s, 1e-3), max(s, 1e-3))
    P = ellipse_pts(0, 0, 95, 72, 40)
    ink(c, 'FFFFFF', T, P, seed, 8, amp=.7); _shade(c, wob_pts(P, T, .7, seed), 'FFFFFF', 'B8C3CC')
    path(c, wob_pts(P, T, .7, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    c.move_to(-80, -6); c.line_to(80, -6); c.set_source_rgba(.6, .65, .7, .7); c.set_line_width(3); c.stroke()
    face2(c, 0, 22, .7, mood, T, blink=((int(T * 8) + seed) % 37 == 0)); c.restore()
def capsule(c, x, y, s, T, col='FFFFFF', col2='E25C6A', mood='happy', rot=0.0, seed=1451):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(max(s, 1e-3), max(s, 1e-3))
    L_ = [(-120, -48), (0, -48), (0, 48), (-120, 48)]
    for j, (pts, cc) in enumerate(((L_, col), ([(0, -48), (120, -48), (120, 48), (0, 48)], col2))):
        ink(c, cc, T, pts, seed + j, 8, amp=.6)
    ink(c, None, T, ellipse_pts(-120, 0, 48, 48, 24), seed + 3, 0, amp=0)
    face2(c, 0, 4, .6, mood, T); c.restore()
def milk_set(c, x, y, s, T, k=(1, 1, 1)):
    if k[0] > 0: masala_glass(c, x - 210 * s, y, .7 * s * k[0], T, 'happy', fill=.85, col='FFFFFF', steam_k=0, seed=1471)
    if k[1] > 0: bowl(c, x + 20 * s, y + 50 * s, .8 * s * k[1], T, 'FFFDF6')
    if k[2] > 0:
        for j in range(3):
            cx_, cy_ = x + 230 * s + (j % 2) * 50 * s, y + 70 * s - j * 50 * s
            ink(c, 'FFF6D8', T, [(cx_ - 34 * s * k[2], cy_ - 30 * s * k[2]), (cx_ + 34 * s * k[2], cy_ - 30 * s * k[2]), (cx_ + 34 * s * k[2], cy_ + 30 * s * k[2]), (cx_ - 34 * s * k[2], cy_ + 30 * s * k[2])], 1480 + j, 5, amp=.5)
def isabgol(c, x, y, s, T, mood='happy', seed=1491):
    masala_glass(c, x, y, s, T, mood, fill=.8, col='E8DCC0', steam_k=0, seed=seed)
    rng = np.random.default_rng(3)
    for j in range(14):
        c.save(); c.translate(x + rng.uniform(-70, 70) * s, y + rng.uniform(-60, 120) * s); c.rotate(rng.uniform(0, 3)); c.scale(1, .4)
        c.arc(0, 0, 9 * s, 0, 6.28); c.restore(); c.set_source_rgba(.75, .62, .4, .9); c.fill()
def vein(c, y, T, k=1.0):
    ink(c, 'F7B8C2', T, [(60, y - 70), (1020, y - 70), (1020, y + 70), (60, y + 70)], 1501, 7, amp=1.0)
    for j in range(9):
        cx_ = 60 + ((T * 160 + j * 120) % 960); ink(c, 'E25C6A', T, ellipse_pts(cx_, y + 18 * math.sin(j), 34, 22, 20), 1510 + j, 4, amp=.4)
def glue(c, x0, y0, x1, y1, T):
    for j in range(3):
        c.move_to(x0, y0 - 20 + j * 20); c.curve_to((x0 + x1) / 2, y0 - 40 + j * 20 + 10 * math.sin(T * 6 + j), (x0 + x1) / 2, y1 + 20 * j, x1, y1 - 20 + j * 20)
    c.set_source_rgba(1, 1, 1, .85); c.set_line_width(8); c.stroke()



# ---------- 84 daant-keeda: tooth, bacteria, acid drops, worm, toothbrush, carrot/radish/apple, sweets, cotton
TOTAL = 75.8
BGC = dict(s1='F2B632', s2='5B6BD6', s3='E0617A', s4='2B3A7A', s5='2E9E6B', s6='9C5BB8', s7='F0A23B', s8='E9893A', s9='145C45')
TOOTH = [(-115, -110), (-85, -150), (-45, -140), (-10, -118), (25, -140), (70, -150), (110, -115), (120, -30), (100, 40), (85, 140), (60, 195), (35, 170), (20, 90), (0, 70),
         (-20, 90), (-35, 170), (-60, 195), (-85, 140), (-100, 40), (-120, -30)]

def tooth(c, x, y, s, T, mood='happy', hole=0.0, spot=0.0, filled=0.0, shiver=0.0, seed=1601, hop_=0.0, cotton=0.0):
    y -= 40 * hop_ * s; x += 8 * shiver * math.sin(T * 45)
    shadow(c, x, y + 215 * s, 110 * s); c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    ink(c, 'FFFFFF', T, TOOTH, seed, 8, amp=1.0); _shade(c, wob_pts(TOOTH, T, 1.0, seed), 'FFFFFF', 'BFCAD6')
    path(c, wob_pts(TOOTH, T, 1.0, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    c.move_to(-80, -110); c.curve_to(-70, -128, -50, -128, -40, -118); c.set_source_rgba(1, 1, 1, .9); c.set_line_width(9); c.stroke()
    if spot > 0: ink(c, '3A2A20', T, ellipse_pts(-62, -70, 22 * spot + .01, 16 * spot + .01, 18), seed + 3, 4, amp=.5)
    if hole > 0:
        ink(c, '2A1A14', T, ellipse_pts(50, -95, 40 * hole + .01, 30 * hole + .01, 22), seed + 1, 5, amp=.7)
        if filled > 0: ink(c, 'C9CDD2', T, ellipse_pts(50, -95, 42 * filled + .01, 32 * filled + .01, 22), seed + 2, 5, amp=.5)
    face2(c, 0, 0, 1.0, mood, T, blink=((int(T * 8) + seed) % 37 == 0))
    if cotton > 0:
        c.save(); c.translate(50, -140); c.scale(max(cotton, 1e-3), max(cotton, 1e-3))
        for j in range(5): ink(c, 'FFFFFF', T, ellipse_pts(-36 + j * 18, -6 * (j % 2), 24, 20, 18), seed + 10 + j, 4, amp=.6)
        c.arc(10, -10, 10, 0, 6.28); c.set_source_rgba(.85, .6, .2, .7); c.fill(); c.restore()
    c.restore()
def bacteria(c, x, y, s, T, seed=1631, mood='angry', col='9BD34A'):
    c.save(); c.translate(x, y + 6 * math.sin(T * 6 + seed)); c.rotate(.2 * math.sin(T * 3 + seed)); c.scale(max(s, 1e-3), max(s, 1e-3))
    P = [((52 + (10 if i % 2 else 0)) * math.cos(2 * math.pi * i / 16), (46 + (10 if i % 2 else 0)) * math.sin(2 * math.pi * i / 16)) for i in range(16)]
    ink(c, col, T, P, seed, 6, amp=1.2); face2(c, 0, 4, .55, mood, T); c.restore()
def acid_drop(c, x, y, s, T, seed=1651):
    ink(c, 'D7F25A', T, [(x, y - 30 * s), (x + 18 * s, y), (x + 14 * s, y + 16 * s), (x, y + 22 * s), (x - 14 * s, y + 16 * s), (x - 18 * s, y)], seed, 4, amp=.4)
def worm(c, x, y, s, T, seed=1661):
    c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    for j in range(6):
        ink(c, 'F7A1B5', T, ellipse_pts(j * 30, -j * 22 + 8 * math.sin(T * 6 + j), 24, 22, 18), seed + j, 5, amp=.5)
    face2(c, 150, -110, .45, 'happy', T); c.restore()
def toothbrush(c, x, y, s, T, rot=0.0, seed=1671):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(max(s, 1e-3), max(s, 1e-3))
    ink(c, '3A8FD1', T, [(-20, -40), (300, -26), (300, 4), (-20, 18)], seed, 6, amp=.6)
    ink(c, 'FFFFFF', T, [(-130, -70), (-20, -70), (-20, -40), (-130, -40)], seed + 1, 5, amp=.5)
    for j in range(6): c.move_to(-125 + j * 20, -70); c.line_to(-125 + j * 20, -40)
    c.set_source_rgba(.7, .75, .8, 1); c.set_line_width(3); c.stroke()
    ink(c, 'BFE3F5', T, [(-135, -100), (-15, -100), (-15, -72), (-135, -72)], seed + 2, 4, amp=.8)
    c.restore()
def foam(c, x, y, T, n=8, spread=200):
    for j in range(n):
        ph = (T * 1.5 + j / n) % 1; bx = x - spread / 2 + (j * 61) % spread; by = y - 60 * ph
        ink(c, 'FFFFFF', T, ellipse_pts(bx, by, 14 + 10 * ph, 14 + 10 * ph, 16), 1680 + j, 3, amp=.4)
def carrot(c, x, y, s, T, mood='happy', seed=1701):
    shadow(c, x, y + 170 * s, 50 * s); c.save(); c.translate(x, y); c.rotate(.15); c.scale(max(s, 1e-3), max(s, 1e-3))
    P = [(-55, -120), (55, -120), (10, 170), (-10, 170)]
    ink(c, 'F28C28', T, P, seed, 8, amp=.8); _shade(c, wob_pts(P, T, .8, seed), 'FFB466', 'B85A10')
    for j in range(3): ink(c, None, T, [(-40 + j * 10, -60 + j * 60), (-10 + j * 10, -55 + j * 60)], seed + 3 + j, 3, close=False, amp=.4)
    for j in range(3): ink(c, '3FAE5A', T, [(-20 + j * 20, -120), (-40 + j * 40, -200), (-10 + j * 20, -125)], seed + 6 + j, 5, amp=.5)
    face2(c, 0, -40, .75, mood, T); c.restore()
def mooli(c, x, y, s, T, mood='happy', seed=1721):
    shadow(c, x, y + 170 * s, 50 * s); c.save(); c.translate(x, y); c.rotate(-.12); c.scale(max(s, 1e-3), max(s, 1e-3))
    P = [(-50, -110), (50, -110), (40, 120), (0, 175), (-40, 120)]
    ink(c, 'FBF7EE', T, P, seed, 8, amp=.8); _shade(c, wob_pts(P, T, .8, seed), 'FFFFFF', 'C9C2B0')
    for j in range(3): ink(c, '3FAE5A', T, [(-20 + j * 20, -110), (-50 + j * 50, -210), (-5 + j * 20, -115)], seed + 6 + j, 5, amp=.5)
    face2(c, 0, -30, .75, mood, T); c.restore()
def apple(c, x, y, s, T, mood='happy', seed=1741):
    shadow(c, x, y + 120 * s, 90 * s); c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    P = [(0, -80), (50, -115), (110, -70), (115, 20), (70, 110), (0, 95), (-70, 110), (-115, 20), (-110, -70), (-50, -115)]
    ink(c, 'E6464F', T, P, seed, 8, amp=.9); _shade(c, wob_pts(P, T, .9, seed), 'FF8A8F', '9E1E28')
    path(c, wob_pts(P, T, .9, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    ink(c, None, T, [(0, -85), (8, -140)], seed + 1, 7, close=False, amp=.3); ink(c, '3FAE5A', T, [(8, -125), (60, -150), (20, -115)], seed + 2, 5, amp=.4)
    face2(c, 0, 10, .85, mood, T); c.restore()
def candy(c, x, y, s, T, col='F25C9A', seed=1761, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(max(s, 1e-3), max(s, 1e-3))
    for sd in (-1, 1): ink(c, col, T, [(sd * 50, 0), (sd * 95, -35), (sd * 95, 35)], seed + (sd > 0), 5, amp=.5)
    ink(c, col, T, ellipse_pts(0, 0, 55, 45, 24), seed + 2, 6, amp=.6)
    c.move_to(-40, -20); c.line_to(40, 20); c.move_to(-40, 10); c.line_to(20, 35); c.set_source_rgba(1, 1, 1, .8); c.set_line_width(6); c.stroke(); c.restore()
def ice(c, x, y, s, T, seed=1781):
    ink(c, 'CFEFFF', T, [(x - 60 * s, y - 60 * s), (x + 60 * s, y - 50 * s), (x + 55 * s, y + 60 * s), (x - 55 * s, y + 55 * s)], seed, 6, amp=.7)
    c.move_to(x - 30 * s, y - 30 * s); c.line_to(x - 5 * s, y - 35 * s); c.set_source_rgba(1, 1, 1, .9); c.set_line_width(7); c.stroke()



# ---------- 87 kidney-ishare: kidney char, bed/toilet trips, puffy face, ankle press, foam jar, bone/blood, itch, test tube
TOTAL = 67.7
BGC = dict(s1='8E44AD', s2='5B6BD6', s3='2B3A7A', s4='E0617A', s5='F0A23B', s6='17756B', s7='9C5BB8', s8='2E9E6B', s9='145C45')

def kidney(c, x, y, s, T, mood='happy', seed=2201, dmg=0.0, rot=0.0, hop_=0.0):
    y -= 40 * hop_ * s; shadow(c, x, y + 150 * s, 90 * s)
    c.save(); c.translate(x, y); c.rotate(rot + math.pi / 2); c.scale(max(s, 1e-3), max(s, 1e-3))
    P = kidney_pts(140, 92)
    ink(c, 'D0607A', T, P, seed, 8, amp=1.0); _shade(c, wob_pts(P, T, 1.0, seed), 'F29AAD', '8A2A40')
    if dmg > 0:
        c.save(); path(c, wob_pts(P, T, 1.0, seed)); c.clip(); c.rectangle(-160, 100 - 220 * dmg, 320, 300); c.set_source_rgba(.45, .42, .45, .75); c.fill(); c.restore()
    path(c, wob_pts(P, T, 1.0, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    c.restore()
    c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3)); face2(c, 0, -10, .9, mood, T, blink=((int(T * 8) + seed) % 37 == 0)); c.restore()
def puffy_face(c, x, y, s, T, puff=1.0, mood='sad', seed=2231):
    c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    P = ellipse_pts(0, 0, 175 + 15 * puff, 190, 50)
    ink(c, 'F4C9A0', T, P, seed, 8, amp=1.0); _shade(c, wob_pts(P, T, 1.0, seed), 'FFE3C4', 'C9906A')
    path(c, wob_pts(P, T, 1.0, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    ink(c, '3B2216', T, [(-170, -60), (-150, -150), (-60, -195), (60, -195), (150, -150), (170, -60), (110, -120), (0, -140), (-110, -120)], seed + 1, 6, amp=.8)
    face2(c, 0, 0, 1.6, mood, T)
    if puff > 0:
        for sx in (-1, 1):
            path(c, ellipse_pts(sx * 50, 78, 46 * puff + .01, 18 * puff + .01, 20)); c.set_source_rgba(.85, .55, .45, .55); c.fill()
    c.restore()
def bed(c, x, y, s, T, sleeper=True):
    ink(c, '8E6BBF', T, [(x - 300 * s, y - 40 * s), (x + 300 * s, y - 40 * s), (x + 300 * s, y + 60 * s), (x - 300 * s, y + 60 * s)], 2241, 7, amp=.8)
    ink(c, 'FFFFFF', T, ellipse_pts(x - 220 * s, y - 70 * s, 70 * s, 34 * s, 20), 2242, 5, amp=.6)
    ink(c, '5B8DEF', T, [(x - 140 * s, y - 80 * s), (x + 290 * s, y - 80 * s), (x + 290 * s, y - 30 * s), (x - 140 * s, y - 30 * s)], 2243, 6, amp=.8)
def toilet(c, x, y, s, T, seed=2251):
    c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    ink(c, 'FFFFFF', T, [(-60, -260), (60, -260), (60, -90), (-60, -90)], seed, 7, amp=.6)
    ink(c, 'FFFFFF', T, ellipse_pts(0, -60, 130, 40, 30), seed + 1, 7, amp=.6)
    ink(c, 'FFFFFF', T, [(-110, -60), (110, -60), (60, 120), (-60, 120)], seed + 2, 7, amp=.6); c.restore()
def leg(c, x, y, s, T, dent=0.0, thumb=0.0, seed=2261, puff=1.0):
    c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    P = [(-80 - 10 * puff, -320), (80 + 10 * puff, -320), (75 + 18 * puff, -60), (70, 40), (260, 70), (270, 140), (-70, 140), (-80, 40), (-85 - 18 * puff, -60)]
    ink(c, 'F4C9A0', T, P, seed, 8, amp=.9); _shade(c, wob_pts(P, T, .9, seed), 'FFE3C4', 'C9906A')
    path(c, wob_pts(P, T, .9, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    if dent > 0: ink(c, 'D9A57A', T, ellipse_pts(20, -70, 34 * dent + .01, 22 * dent + .01, 20), seed + 1, 4, amp=.4)
    c.restore()
    if thumb > 0: hand(c, x + 130 * s, y - 110 * s - 30 * (1 - thumb) * s, .8 * s, T, -1.4, seed + 5)
def foam_jar(c, x, y, s, T, foam=1.0, seed=2281):
    masala_glass(c, x, y, s, T, 'wow', fill=.7, col='F2D45A', steam_k=0, seed=seed)
    for j in range(int(14 * foam)):
        bx = x + (-85 + (j * 37) % 170) * s; by = y + (-80 - 22 * ((j * 7) % 4)) * s
        ink(c, 'FFFFFF', T, ellipse_pts(bx, by, (18 + (j % 3) * 6) * s, (18 + (j % 3) * 6) * s, 16), seed + 10 + j, 3, amp=.4)
def bone(c, x, y, s, T, seed=2301):
    c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    ink(c, 'FBF3DC', T, [(-150, -26), (150, -26), (150, 26), (-150, 26)], seed, 7, amp=.6)
    for sx in (-1, 1):
        for sy in (-1, 1): ink(c, 'FBF3DC', T, ellipse_pts(sx * 160, sy * 30, 40, 40, 20), seed + 3 + sx + sy, 7, amp=.5)
    face2(c, 0, 4, .55, 'happy', T); c.restore()
def rbc(c, x, y, r, T, seed=2321):
    ink(c, 'E25C6A', T, ellipse_pts(x, y, r, r * .8, 18), seed, 4, amp=.4); ink(c, 'B83246', T, ellipse_pts(x, y, r * .45, r * .35, 14), seed + 1, 0, amp=.2)
def test_tube(c, x, y, s, T, col='B83246', seed=2341):
    c.save(); c.translate(x, y); c.rotate(.15); c.scale(max(s, 1e-3), max(s, 1e-3))
    ink(c, col, T, [(-38, -40), (38, -40), (38, 160), (0, 200), (-38, 160)], seed, 0, amp=.4)
    ink(c, None, T, [(-42, -200), (-42, 160), (0, 205), (42, 160), (42, -200)], seed + 1, 8, close=False, amp=.5)
    ink(c, '5B8DEF', T, [(-55, -230), (55, -230), (55, -195), (-55, -195)], seed + 2, 6, amp=.5); c.restore()
def scratch(c, x, y, T, k=1.0):
    for j in range(3):
        ph = (T * 3 + j / 3) % 1
        c.move_to(x - 40 + j * 30, y - 30 + 30 * ph); c.line_to(x - 10 + j * 30, y + 10 + 30 * ph)
    c.set_source_rgba(1, 1, 1, .9 * k); c.set_line_width(6); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()



# ---------- 89 rosemary-baal: rosemary sprig, essential-oil dropper, scalp root, girl
TOTAL = 70.9
BGC = dict(s1='2E9E6B', s2='9C5BB8', s3='5B6BD6', s4='F0A23B', s5='17756B', s6='E0617A', s7='145C45')

def sprig(c, x, y, s, T, rot=0.0, seed=2401):
    c.save(); c.translate(x, y); c.rotate(rot + .04 * math.sin(T * 2 + seed)); c.scale(max(s, 1e-3), max(s, 1e-3))
    ink(c, None, T, [(0, 180), (4, 60), (0, -60), (-6, -190)], seed, 7, close=False, amp=.6)
    for j in range(11):
        yy = 150 - j * 32; ln = 70 - j * 4
        for sd in (-1, 1):
            a = sd * (.9 - j * .03)
            P = [(0, yy), (sd * ln * .5, yy - 22), (sd * ln, yy - 38 - 6 * sd), (sd * ln * .55, yy - 10)]
            ink(c, '4E9F5A' if (j + (sd > 0)) % 2 else '6DBB6E', T, P, seed + 3 + j * 2 + (sd > 0), 4, amp=.4)
    for j in range(3): ink(c, 'B8A2E8', T, ellipse_pts(-10 + j * 12, -200 - j * 14, 12, 10, 12), seed + 40 + j, 3, amp=.3)
    c.restore()
def ess_bottle(c, x, y, s, T, mood='happy', seed=2451, drop=0.0):
    shadow(c, x, y + 150 * s, 80 * s); c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    B = [(-75, -60), (75, -60), (80, 140), (-80, 140)]
    ink(c, 'B8651E', T, B, seed, 8, amp=.7); _shade(c, wob_pts(B, T, .7, seed), 'E89A4E', '6E3A0E')
    path(c, wob_pts(B, T, .7, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    ink(c, '2B2B2B', T, [(-40, -110), (40, -110), (40, -60), (-40, -60)], seed + 1, 6, amp=.5)
    ink(c, 'FFFFFF', T, ellipse_pts(0, -150, 34, 44, 20), seed + 2, 6, amp=.5)
    ink(c, 'FBF3DC', T, [(-55, -20), (55, -20), (55, 90), (-55, 90)], seed + 3, 5, amp=.5)
    c.save(); c.translate(0, 35); c.scale(.28, .28); sprig(c, 0, 0, 1, T, 0, seed + 5); c.restore()
    c.restore()
    if drop > 0:
        ph = drop % 1; dy = y - 150 * s + 260 * s * ph
        ink(c, 'F2C14E', T, [(x, dy - 20 * s), (x + 12 * s, dy), (x, dy + 14 * s), (x - 12 * s, dy)], seed + 9, 3, amp=.3)
def blood_dots(c, x, y, T, k=1.0, n=6, w=220):
    for j in range(n):
        ph = (T * .9 + j / n) % 1
        rbc(c, x - w / 2 + (j * 47) % w, y + 220 - 200 * ph, 16 * k, T, 2501 + 2 * j)

# ---------- scenes
def scene_s1(fr, t, T):   # cover (0-4.92)
    fr[:] = bg(BGC['s1']); s, c = layer()
    girl(c, 360, 1110, 1.0, T, 'happy', L=.6, shine=.8)
    ess_bottle(c, 800, 1150, 1.1, T)
    sprig(c, 900, 1330, .6, T, .4)
    comp(fr, s)
    title(fr, 'नए बाल उगाने का', t + 2, 0, 108); title2(fr, 'सबसे असरदार तरीका', t + 2, 3, 104)
    pcard(fr, '1 महीने में फ़र्क दिखेगा', 540, 810, t + 2, 64, 2, -2)

def scene_s2(fr, t, T):   # hair fall + rosemary intro (0-11.35)
    fr[:] = bg(BGC['s2']); s, c = layer()
    if t < 4.46:
        girl(c, 540, 1100, 1.15, T, 'sad', L=.7)
        falling_hair(c, 540, 1150, T, 1.0, 5, 340, 260)
        if t > 2.51: hair_pile(c, 540, 1420, T, 16)
        comp(fr, s); title(fr, 'तकिए पर बाल', t + .2, 0, 116)
        title2(fr, 'कंघी में बाल' if t < 2.51 else 'माँग चौड़ी', (t - 1.2) if t < 2.51 else (t - 2.51), 3, 112)
    else:
        u = t - 4.46
        skin_root(c, 300, 1150, .75, T, 'happy' if u > 1.5 else 'sad', thick=.5 + .5 * ease(clamp((u - 1.5) / 2)))
        ess_bottle(c, 790, 1130, 1.1 * back(clamp(u / .35)), T)
        sprig(c, 900, 1360, .5, T, .4)
        comp(fr, s); title(fr, 'जड़ों को दोबारा जगाए', u + .2, 0, 104)
        if u > 4.24: title2(fr, 'रोज़मेरी = गुल मेहंदी', u - 4.24, 3, 104)

def scene_s3(fr, t, T):   # 3 actions (0-14.16)
    fr[:] = bg(BGC['s3']); s, c = layer()
    if t < 1.6:
        ess_bottle(c, 540, 1130, 1.3, T)
        comp(fr, s); title(fr, 'ये 3 काम करता है', t + .2, 3, 112); return
    if t < 6.4:
        u = t - 1.6
        skin_root(c, 540, 1000, 1.0, T, 'happy' if u > 1.2 else 'sad')
        blood_dots(c, 540, 1000, T, ease(clamp(u / .6)))
        comp(fr, s); title(fr, '1  खून का बहाव', u + .2, 0, 116)
        if u > 2.2: title2(fr, 'जड़ों को खाना', u - 2.2, 3, 112)
    elif t < 10.95:
        u = t - 6.4; th = .45 + .55 * ease(clamp((u - 1.6) / 1.5))
        skin_root(c, 540, 1000, 1.0, T, 'sad' if u < 1.6 else 'happy', thick=th)
        if u < 1.6:
            for j in range(3):
                a = T * 2 + j * 2.1; bacteria(c, 540 + 230 * math.cos(a), 1120 + 90 * math.sin(a), .5, T, 2551 + j, 'angry', col='C48BE8')
        comp(fr, s); title(fr, '2  हार्मोन का असर कम', u + .2, 0, 100)
        if u > 1.66: title2(fr, 'जड़ें नहीं सिकुड़तीं', u - 1.66, 3, 104)
    else:
        u = t - 10.95; calm = ease(clamp((u - .5) / 1.2))
        if calm < 1:
            rg = cairo.RadialGradient(540, 1100, 30, 540, 1100, 320); rg.add_color_stop_rgba(0, 1, .35, .35, .5 * (1 - calm)); rg.add_color_stop_rgba(1, 1, .35, .35, 0)
            c.arc(540, 1100, 320, 0, 6.28); c.set_source(rg); c.fill()
        skin_root(c, 540, 1000, 1.0, T, 'happy' if calm > .5 else 'sad', shine=calm)
        comp(fr, s); title(fr, '3  सूजन कम', u + .2, 0, 120); title2(fr, 'सिर की त्वचा शांत', u - .3, 3, 108)

def scene_s4(fr, t, T):   # right oil (0-6.26)
    fr[:] = bg(BGC['s4']); s, c = layer()
    ess_bottle(c, 300, 1150, 1.15 * back(clamp(t / .35)), T)
    tick(c, 300, 900, 50, back(clamp((t - 1.6) / .3)))
    if t > 3.4:
        oil_bottle(c, 790, 1150, 1.0 * back(clamp((t - 3.4) / .35)), T)
        big_x(c, 790, 1150, 140, back(clamp((t - 3.9) / .3)))
    comp(fr, s); title(fr, 'सही तेल लो', t + .2, 0, 120)
    if t > 1.5: title2(fr, 'एसेंशियल ऑयल', t - 1.5, 3, 112)
    if t > 1.7: pcard(fr, 'असली', 300, 1380 - 30, t - 1.7, 50, 2, -3)
    if t > 3.9: pcard(fr, 'सिर्फ़ नाम वाला', 790, 1380 - 30, t - 3.9, 44, 0, 3)

def scene_s5(fr, t, T):   # method (0-12.98)
    fr[:] = bg(BGC['s5']); s, c = layer()
    if t < 5.5:
        ess_bottle(c, 330, 1000, .9, T, drop=(t * 1.2) if t > .9 else 0)
        bowl(c, 330, 1300, .9, T, 'F7EFD8')
        if t > 2.51: oil_bottle(c, 790, 1150, .95 * back(clamp((t - 2.51) / .35)), T, tilt=-.4 * ease(clamp((t - 3.0) / .4)))
        comp(fr, s); title(fr, '3 से 5 बूँद', t + .2, 0, 120)
        if t > 2.51: title2(fr, '1 चम्मच नारियल तेल', t - 2.51, 3, 104)
    elif t < 8.2:
        u = t - 5.5
        skin_root(c, 540, 1050, .9, T, 'wow')
        ess_bottle(c, 540, 820, .6, T, drop=u * 1.2)
        big_x(c, 540, 1050, 160, back(clamp((u - .5) / .3)))
        comp(fr, s); title(fr, 'सीधा कभी नहीं', u + .2, 0, 120); title2(fr, 'जलन होगी', u - .2, 3, 116)
    else:
        u = t - 8.2
        girl(c, 540, 1130, 1.1, T, 'squint', L=.6, oil=.5)
        for side in (-1, 1):
            a = T * 7 * side; hand(c, 540 + side * 110 + 14 * math.cos(a), 935 + 10 * math.sin(a), .85, T, side * .35, 2560 + side)
        if u > 2.6: moon(c, 880, 860, 60, T)
        comp(fr, s); title(fr, 'जड़ों में हल्की मालिश', u + .2, 0, 104)
        if u > 2.6: title2(fr, 'रात भर, सुबह धो लो', u - 2.6, 3, 104)

def scene_s6(fr, t, T):   # frequency, timeline, not kids (0-9.06)
    fr[:] = bg(BGC['s6']); s, c = layer()
    if t < 1.45:
        for j in range(7):
            lit = j in (0, 2, 4); k = back(clamp((t - .1 - .06 * j) / .3))
            ink(c, '2E9E6B' if lit else 'FBF7EE', T, ellipse_pts(180 + j * 120, 1130, 46 * k + .01, 46 * k + .01, 24), 2570 + j, 6, amp=.6)
        comp(fr, s); title(fr, 'हफ़्ते में', t + .2, 0, 120); title2(fr, '3 बार', t, 3, 124)
    elif t < 6.88:
        u = t - 1.45; g = ease(clamp(u / 4.5))
        skin_root(c, 540, 1000, 1.0, T, 'happy', thick=.5 + .5 * g, shine=g)
        calendar(c, 880, 880, .6, T, 1 if u < 2.2 else 6)
        comp(fr, s); title(fr, 'फ़र्क 1 महीने में', u + .2, 0, 112)
        if u > 2.2: title2(fr, 'पूरा असर 3-6 महीने', u - 2.2, 3, 104)
    else:
        u = t - 6.88
        blob(c, 330, 1180, .8 * back(clamp(u / .35)), T, 'happy', scarf=False, baby=True)
        ess_bottle(c, 780, 1150, .9, T); big_x(c, 780, 1150, 130, back(clamp((u - .3) / .3)))
        comp(fr, s); title(fr, 'बच्चों पर नहीं', u + .2, 0, 116); title2(fr, 'प्रेग्नेंसी में नहीं', u - .3, 3, 108)

def scene_s7(fr, t, T):   # recap
    fr[:] = bg(BGC['s7']); s, c = layer()
    girl(c, 540, 1240, .9, T, 'happy', L=.6, shine=1.0)
    sprig(c, 160, 1360, .5, T, -.3); sprig(c, 920, 1360, .5, T, .3)
    comp(fr, s); title(fr, 'याद रखो', t + .2, 3, 120)
    for j, (txt, x, y, ts, r_) in enumerate((('एसेंशियल ऑयल', 300, 760, 1.32, -3), ('नारियल तेल में मिलाकर', 760, 780, 2.25, 3), ('जड़ों में', 290, 890, 4.15, 2), ('हफ़्ते में 3 बार', 780, 900, 5.05, -2), ('6 महीने सब्र', 540, 1010, 6.45, 2))):
        if t > ts: pcard(fr, txt, x, y, t - ts, 50, 2, r_)
    if t > 8.18: title2(fr, 'माँग चौड़ी? ये भेजो', t - 8.18, 0, 104)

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
SCN = {'s1': scene_s1, 's2': scene_s2, 's3': scene_s3, 's4': scene_s4, 's5': scene_s5, 's6': scene_s6, 's7': scene_s7}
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
