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

# ---------- 80 khansi: doodle cast — sick blob "Golu", tired syrup bottle, honey-jar hero, ginger, gargle glass, throat tube
TOTAL = 83.15
BGC = dict(s1='17756B', s1b='2B6CB0', s2='E9A23B', s3='C8743A', s4='3A8FD1', s5='9C5BB8', s6='2E9E6B', s7='E0617A', s8='145C45')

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

# ---------- scenes
def scene_s1(fr, t, T):
    if t < 3.55:
        fr[:] = bg(BGC['s1']); s, c = layer()
        for j, (bx, by, r_) in enumerate(((170, 1330, -.3), (290, 1360, .2), (860, 1340, .35), (950, 1310, -.2))):   # pile of used syrups
            syrup(c, bx, by, .55, T, 'squint', seed=200 + j, tilt=r_)
        ck = abs(math.sin(T * 7)) if (t % 1.2) < .6 else 0
        blob(c, 540, 1080, 1.65, T, 'sad', cough=ck)
        cough_burst(c, 700, 1060, ck, T); cough_burst(c, 380, 1060, ck * .7, T, left=True)
        syrup(c, 820, 1240, .9, T, 'squint', yawn=True, seed=230, tilt=.15)
        comp(fr, s)
        title(fr, 'खाँसी रुक नहीं रही?', 2, 3, 118); title2(fr, 'सिरप पीकर थक गए?', 2, 0, 100)
    else:
        u = t - 3.55; fr[:] = bg(BGC['s1b']); s, c = layer()
        for i, (fn, x, ts) in enumerate(((honey_jar, 220, 3.1), (ginger, 540, 3.75), (glass, 860, 4.5))):
            v = t - ts if ts > 3.55 else u
            v = t - ts
            if v <= 0: continue
            y = 1160 - 300 * (1 - eout(v / .35)) - 40 * hop(v, .5) * (v > .35)
            if fn is honey_jar: honey_jar(c, x, y, .9, T)
            elif fn is ginger: ginger(c, x, y + 20, .95, T)
            else: glass(c, x, y, .85, T, salt=True)
        comp(fr, s)
        title(fr, 'रसोई का नुस्खा', u + .2, 0, 118); title2(fr, 'सिर्फ़ 3 चीज़ें', u - .4, 3, 104)
        for i, (lab, x, ts) in enumerate((('शहद', 220, 3.1), ('अदरक', 540, 3.75), ('गुनगुना पानी', 860, 4.5))):
            if t > ts + .3: pcard(fr, lab, x, 1380, t - ts - .3, 52, 2, (-3, 2, -2)[i])

def scene_s2(fr, t, T):   # honey (local 0 = 9.45)
    fr[:] = bg(BGC['s2']); s, c = layer()
    if t < 7.3:
        honey_jar(c, 250, 1180, 1.0 * back(clamp(t / .35)), T, 'happy', arms=[(-100, 20, -140, 60), (100, 20, 170, -40)])
        coat = ease(clamp((t - 2.6) / 2.2)); itch = 1 - coat
        throat(c, 720, 1150, .75 * back(clamp((t - 2.2) / .35)), T, itch=itch, coat=coat)
        if 2.6 < t < 5.2: drops(c, 420, 1000, 690, 860, t)
        comp(fr, s)
        title(fr, '1  शहद', t + .3, 0, 124)
        if t > 2.3: title2(fr, 'गले पर परत', t - 2.3, 3, 104)
        if t > 4.8: pcard(fr, 'खुजली शांत', 720, 1400, t - 4.8, 60, 2, 3)
    else:
        u = t - 7.3
        bed(c, 560, 1250, 1.2, T)
        blob(c, 380, 1140, .8, T, 'squint', scarf=False, cap=True)
        zzz(c, 470, 1000, T)
        moon(c, 860, 820, 70, T)
        honey_jar(c, 860, 1180, .75, T, 'happy', crown=u > 4.0)
        if u < 4.0: syrup(c, 160, 1330, .6, T, 'sad', seed=240, tilt=-.2)
        comp(fr, s)
        title(fr, 'रिसर्च', u + .2, 0, 110)
        if u > 1.7: title2(fr, 'दवा से भी बेहतर', u - 1.7, 3, 104)
        if u > 7.0: pcard(fr, 'नींद भी अच्छी', CX, 800, u - 7.0, 66, 2, -2)

def scene_s3(fr, t, T):   # ginger (local 0 = 25.7)
    fr[:] = bg(BGC['s3']); s, c = layer()
    ginger(c, 260, 1200, 1.15 * back(clamp(t / .35)), T, 'happy')
    w = ease(clamp((t - 2.2) / 1.2))
    throat(c, 730, 1150, .72 * back(clamp((t - 1.8) / .35)), T, itch=1 - .8 * ease(clamp((t - 4.4) / 1.2)), warm=w)
    comp(fr, s)
    title(fr, '2  अदरक', t + .3, 0, 124)
    if t > 2.3: title2(fr, 'गले को गर्माहट', t - 2.3, 3, 104)
    if t > 4.4: pcard(fr, 'खराश में आराम', 730, 1400, t - 4.4, 60, 2, 3)

def scene_s4(fr, t, T):   # salt-water gargle (local 0 = 32.2)
    fr[:] = bg(BGC['s4']); s, c = layer()
    glass(c, 230, 1180, .95 * back(clamp(t / .35)), T, 'happy', salt=True)
    if t > 3.4:
        u = t - 3.4
        blob(c, 690, 1100, 1.05, T, 'squint', scarf=False)
        for j in range(6):                                            # gargle bubbles
            ph = (u * 1.4 + j / 6) % 1; bx = 690 + 40 * math.sin(j * 2 + u * 3); by = 1040 - 260 * ph
            ink(c, 'DDF0FA', T, ellipse_pts(bx, by, 16 + 10 * ph, 16 + 10 * ph, 18), 700 + j, 4, amp=.5)
    else:
        throat(c, 720, 1150, .72 * back(clamp((t - .8) / .35)), T, itch=.7, swell=1 - ease(clamp((t - 1.6) / 1.6)))
    comp(fr, s)
    title(fr, '3  नमक वाला पानी', t + .3, 0, 112)
    if t > 1.6: title2(fr, 'सूजन और खराश कम', t - 1.6, 3, 100)
    if t > 3.6: pcard(fr, 'गरारे', 690, 1400, t - 3.6, 64, 2, 3)

def scene_s5(fr, t, T):   # recipe (local 0 = 39.2)
    fr[:] = bg(BGC['s5']); s, c = layer()
    bowl(c, 640, 1250, .9 * back(clamp((t - .4) / .35)), T, 'F2C14E' if t > 7.0 else 'FBF7EE')
    if t < 7.0:
        grater(c, 280, 1080, .9 * back(clamp((t - 1.8) / .35)), T)
        if t > 2.2: ginger(c, 280, 860 + 30 * math.sin(T * 14), .45, T, 'wow', seed=95)
        if 3.4 < t < 6.6: drops(c, 330, 1180, 600, 1240, t, 'E8C67A')
    if 6.6 < t < 9.4:
        honey_jar(c, 360, 960, .7, T, 'happy', seed=85); drops(c, 450, 1000, 620, 1230, t)
    if t > 8.6:
        k = ease(clamp((t - 8.6) / .6))
        for j in range(16):
            a = T * 6 + j * .4; r = 20 + j * 5; c.arc(640 + r * math.cos(a), 1250 + .25 * r * math.sin(a), 5, 0, 2 * math.pi)
        c.set_source_rgba(.6, .35, .1, k); c.fill()
    comp(fr, s)
    title(fr, 'बनाने का तरीका', t - .1, 0, 118)
    if 2.1 < t < 6.8: title2(fr, 'अदरक का रस', t - 2.1, 3, 104)
    if 5.6 < t < 6.8: pcard(fr, 'आधा चम्मच', 300, 1400, t - 5.6, 60, 2, -3)
    if 6.8 < t < 9.1: title2(fr, '+ 1 चम्मच शहद', t - 6.8, 3, 104)
    if t > 9.1: title2(fr, 'नुस्खा तैयार', t - 9.1, 3, 110)

def scene_s6(fr, t, T):   # when + gargle routine (local 0 = 50.1)
    fr[:] = bg(BGC['s6']); s, c = layer()
    if t < 5.1:
        if t > 1.3: sun2(c, 300, 960, 80 * back(clamp((t - 1.3) / .3)), T)
        if t > 2.6: moon(c, 780, 960, 90 * back(clamp((t - 2.6) / .3)), T)
        if t > 2.6: blob(c, 780, 1240, .55, T, 'squint', scarf=False, cap=True)
        honey_jar(c, 300, 1240, .6, T, 'happy', seed=86)
        comp(fr, s); title(fr, 'कब लेना है', t + .2, 0, 118)
        if t > 1.3: pcard(fr, 'सुबह 1 बार', 300, 1420, t - 1.3, 56, 2, -3)
        if t > 2.6: pcard(fr, 'रात को सोने से पहले', 760, 1420, t - 2.6, 50, 2, 3)
    elif t < 10.5:
        u = t - 5.1
        glass(c, 300, 1160, .8, T, 'sad', steam_k=0); big_x(c, 300, 1170, 120, back(clamp(u / .3)))
        clock(c, 760, 960, 110, T, back(clamp((u - .3) / .3)))
        throat(c, 760, 1260, .45, T, itch=0, coat=ease(clamp((u - 3.0) / 1.0)))
        comp(fr, s); title(fr, 'आधा घंटा', u + .2, 0, 118); title2(fr, 'पानी नहीं', u - .2, 3, 108)
        if u > 3.1: pcard(fr, 'शहद की परत रहने दो', CX, 800, u - 3.1, 56, 2, -2)
    else:
        u = t - 10.5
        glass(c, 330, 1170, .9, T, 'happy', salt=True)
        c.save(); c.translate(760, 1150); k = back(clamp((u - .9) / .3)); c.scale(max(k, 1e-3), max(k, 1e-3))
        ink(c, 'FBF7EE', T, [(-60, -110), (60, -110), (70, 120), (-70, 120)], 175, 7); ink(c, 'C9CDD2', T, ellipse_pts(0, -110, 62, 22), 176, 6); c.restore()
        comp(fr, s); title(fr, 'और गरारे', u + .2, 0, 118)
        if u > 1.0: title2(fr, 'आधा चम्मच नमक', u - 1.0, 3, 104)
        if u > 4.3: pcard(fr, 'दिन में 2-3 बार', CX, 800, u - 4.3, 62, 2, -2)

def scene_s7(fr, t, T):   # kids (local 0 = 66.35)
    fr[:] = bg(BGC['s7']); s, c = layer()
    if t < 5.5:
        blob(c, 300, 1150, .9 * back(clamp(t / .35)), T, 'happy', scarf=False)
        honey_jar(c, 760, 1160, .65 * back(clamp((t - 2.9) / .3)), T, 'happy', seed=87)
        if t > 4.5: ginger(c, 760, 860, .5, T, 'sad', seed=97); big_x(c, 760, 860, 80, back(clamp((t - 4.6) / .3)))
        comp(fr, s); title(fr, 'बच्चों के लिए', t + .2, 0, 118)
        if t > 1.5: title2(fr, '1 से 5 साल', t - 1.5, 3, 110)
        if t > 2.9: pcard(fr, 'आधा चम्मच शहद', 760, 1400, t - 2.9, 56, 2, 3)
        if t > 4.5: pcard(fr, 'अदरक नहीं', 760, 700, t - 4.5, 52, 0, -3)
    else:
        u = t - 5.5
        blob(c, 330, 1170, .75, T, 'wow', scarf=False, baby=True)
        honey_jar(c, 770, 1170, .6, T, 'sad', seed=88); big_x(c, 770, 1170, 130, back(clamp((u - .6) / .3)))
        comp(fr, s); title(fr, '1 साल से छोटे', u + .2, 3, 118); title2(fr, 'शहद कभी नहीं', u - .3, 0, 110)

def scene_s8(fr, t, T):   # outro (local 0 = 75.2)
    fr[:] = bg(BGC['s8']); s, c = layer()
    syrup(c, 260, 1220, .75, T, 'sad', seed=250, tilt=-.15)
    honey_jar(c, 700, 1150, 1.05, T, 'happy', crown=True, arms=[(-100, 20, -150, -40), (100, 20, 150, -40)])
    ginger(c, 930, 1330, .45, T, 'happy', seed=98)
    comp(fr, s)
    title(fr, 'पहले सिरप नहीं', t + .2, 0, 116)
    if t > 2.5: title2(fr, 'रसोई का शहद', t - 2.5, 3, 116)
    if t > 4.2: pcard(fr, 'आपका नुस्खा क्या है', CX, 800, t - 4.2, 60, 2, -2)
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
SCN = {'s1': scene_s1, 's2': scene_s2, 's3': scene_s3, 's4': scene_s4, 's5': scene_s5, 's6': scene_s6, 's7': scene_s7, 's8': scene_s8}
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
