"""78 seeds reel — cute doodle style, 1080x1920, scene-by-scene colour backgrounds. python3 dreel.py f0 f1 out.mp4 | stills t,t"""
import sys, os, json, math, subprocess, functools
import numpy as np, cv2, cairo
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from doodle import *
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

# ---------- scenes (local t)
SEEDS = ['pumpkin', 'sesame', 'sunflower', 'flax', 'methi']
def scene_s1(fr, t, T):
    if t < 1.75:
        fr[:] = bg(BGC['s1a']); s, c = layer()
        post(c, 110, 1380, T); post(c, 970, 1380, T)
        for i, (k, x) in enumerate((('sunflower', 330), ('flax', 470), ('methi', 610))):     # suspects peeking over the tape
            seed_char(c, x, 1180 - 18 * hop(t + i * .2, .6), .7, k, T, 'wow', 0, seed=60 + i, wave=False)
        hair_pile(c, 540, 1320, T); falling_hair(c, 540, 760, T, 1.0, 5, 700, 520)
        tape(c, 90, 1170, 990, 1205, T, 'HAIR FALL  ·  DO NOT CROSS  ·', 1.0)
        seed_char(c, 190, 1230, 1.3, 'sesame', T, 'wow', -.1, hop=.25 * hop(t, .4))
        seed_char(c, 830, 1150, 1.65, 'pumpkin', T, 'angry', .06, arms=[(-58, 10, -100, 40), (55, 10, 120, -20)], hop=.12 * hop(t, .35), hat='detective')
        magnifier(c, 690, 1030, 1.25, T, .1 * math.sin(T * 4)); comp(fr, s)
        title(fr, 'बाल झड़ रहे हैं?', 2, 3, 124); title2(fr, 'रोज़ खाओ ये 5 बीज', 2, 0, 100)
    elif t < 4.6:
        u = t - 1.75; fr[:] = bg(BGC['s1b']); s, c = layer()
        xs = [160, 350, 540, 730, 920]
        for i, k in enumerate(SEEDS):
            v = u - i * .3
            if v <= 0: continue
            seed_char(c, xs[i], 1150 - 300 * (1 - eout(v / .35)), 1.05, k, T, 'happy', (-1) ** i * .1, hop=.25 * hop(v, .5) if v > .35 else 0, seed=i + 3)
        comp(fr, s)
        title(fr, 'रसोई के 5 बीज', u + .2, 0, 120); title2(fr, 'रोज़ खाओ', u - 1.0, 3, 110)
    else:
        u = t - 4.6; fr[:] = bg(BGC['s1b']); s, c = layer()
        for j in range(9):                                                  # thick healthy hair tuft grows
            g = eout((u - j * .05) / .8); bx = 340 + j * 50
            ink(c, None, T, [(bx, 1350), (bx + 20 * math.sin(j), 1350 - 220 * g), (bx - 10 + 30 * math.sin(j * 2), 1350 - 470 * g)], 150 + j, 14, close=False, amp=.8)
        ink(c, 'F2C9A8', T, [(240, 1340), (840, 1340), (840, 1420), (240, 1420)], 160, 7)
        for i, k in enumerate(SEEDS):
            x = [120, 960, 130, 950, 540][i]; y = [900, 900, 1220, 1220, 760][i]
            seed_char(c, x, y, .8, k, T, 'happy', 0, hop=.3 * hop(u + i * .1, .45), seed=i + 3)
        comp(fr, s)
        title(fr, 'रसोई के 5 बीज', 2, 0, 120); pcard(fr, 'बाल मज़बूत और घने', CX, 640, u + .1, 96, 3, 1.4)

INFO = {
    's2': dict(n=1, kind='pumpkin', name='कद्दू के बीज', effect='झड़ना कम', sym='Zn', nut='ज़िंक', col='6E7B8B', why=2.15, nutt=4.65, tip=6.65),
    's3': dict(n=2, kind='sesame', name='काले तिल', effect='बालों को ताकत', sym='Fe', nut='आयरन', col='9A4B32', why=2.5, nutt=4.8, tip=6.9),
    's4': dict(n=3, kind='sunflower', name='सूरजमुखी के बीज', effect='जड़ों की हिफ़ाज़त', sym='E', nut='विटामिन ई', col='C99A2E', why=2.85, nutt=5.0, tip=7.3),
    's5': dict(n=4, kind='flax', name='अलसी', effect='रूखे बालों में चमक', sym='Ω3', nut='ओमेगा 3', col='2E6FA8', why=2.4, nutt=4.6, tip=7.0),
    's6': dict(n=5, kind='methi', name='मेथी दाना', effect='बालों का प्रोटीन', sym='P', nut='प्रोटीन और आयरन', col='8A5A2B', why=3.05, nutt=5.8, tip=7.45),
}
def scene_seed(fr, sid, t, T):
    S = INFO[sid]; fr[:] = bg(BGC[sid]); s, c = layer()
    tn = t - S['nutt']; nk = ease(clamp(tn / .9)); tip = t - S['tip']
    A = ease(clamp((t - S['why']) / .45))                                   # hero moves aside
    hx_, hy_, hs = lerp(CX, 220, A), lerp(1080, 1180, A), lerp(2.2, 1.35, A)
    arms = [(60, 0, 140, -70)] if 0 < tn < 1.0 else None
    mood = 'happy' if t < S['why'] or tn > 0 else 'wow'
    if tip > 0 and sid in ('s5', 's6'): hs *= .0                            # hero hides during the tip gags
    pa = 1 - ease(clamp((t - S['why']) / .5))
    if pa > 0:                                                           # the seed's mother plant grows behind it
        c.push_group(); plant(c, S['kind'], 330, 1390, 1.15, eout(t / 1.3), T); c.pop_group_to_source(); c.paint_with_alpha(pa)
        hx_ = lerp(760, 220, A); hy_ = lerp(1170, 1180, A); hs = lerp(1.7, 1.35, A)
    if hs > 0: seed_char(c, hx_, hy_ - 280 * (1 - eout(clamp((t - .4) / .4))), hs * clamp((t - .4) / .15), S['kind'], T, mood, -.1 * A, hop=.25 * hop(t, .5) if .8 < t < S['why'] else 0, arms=arms, seed=S['n'] + 3)
    if t > S['why']:
        u = t - S['why']; rk = back(clamp(u / .35))
        kw = dict(mood='sad' if tn < .7 else 'squint')
        if sid == 's2': kw.update(thick=1.3)
        if sid == 's3': kw.update(thick=lerp(.4, 1.6, nk))
        if sid == 's4': kw.update(shield=back(clamp(tn / .4)) if tn > 0 else 0)
        if sid == 's5': kw.update(frizz=1 - nk, shine=nk, thick=1.2)
        if sid == 's6': kw.update(bricks=clamp(u / 2.6), hair=clamp((u - 2.6) / .6), thick=1.4)
        rx, ry, rs = 650, 1120, 1.05 * rk
        if tip > 0: rx, ry, rs = lerp(650, 770, ease(tip / .4)), lerp(1120, 1150, ease(tip / .4)), lerp(1.05, .62, ease(tip / .4))
        skin_root(c, rx, ry, rs, T, **kw)
        if sid == 's2' and tn < .7: falling_hair(c, rx, ry - 560 * rs, T, 1.0, 3, 240 * rs, 420 * rs)
        if sid == 's4' and tn > .4 and tip < 0:
            for j in range(3):
                ph = (T * 1.1 + j / 3) % 1; zx = lerp(1060, rx + 190, ph); zy = ry + 60 + 50 * j
                ink(c, None, T, [(zx, zy), (zx + 20, zy - 20), (zx + 40, zy), (zx + 60, zy - 20)], 170 + j, 6, close=False)
        fly_coin(c, tn, hx_ + 60, hy_ - 120, rx, ry + 150 * rs, S['sym'], S['col'], T)
    # tips
    if tip > 0:
        if sid == 's2':
            tawa(c, 330, 1250, .7 * back(clamp(tip / .3)), T); steam(c, 330, 1180, T)
        elif sid == 's3':
            bowl(c, 330, 1250, .75 * back(clamp(tip / .3)), T, '6B4A2A'); spoon(c, 200, 1330, .7, T)
        elif sid == 's4':
            c.save(); c.translate(330, 1230); k = back(clamp(tip / .3)); c.scale(max(k, 1e-3), max(k, 1e-3))
            ink(c, 'FBF7EE', T, [(-60, -110), (60, -110), (70, 120), (-70, 120)], 175, 7); ink(c, 'C9CDD2', T, ellipse_pts(0, -110, 62, 22), 176, 6)
            c.select_font_face('DejaVu Sans', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(54); c.move_to(-38, 40); c.set_source_rgb(*INK); c.show_text('NaCl'); c.restore()
            if tip > .4:
                k2 = back(clamp((tip - .4) / .25)); c.set_source_rgba(.85, .2, .25, 1); c.set_line_width(22 * k2); c.move_to(220, 1110); c.line_to(440, 1360); c.move_to(440, 1110); c.line_to(220, 1360); c.stroke()
        elif sid == 's5':
            if t < 9.3:
                grinder(c, 300, 1150, .8 * back(clamp(tip / .3)), T)
                for j in range(3): seed_char(c, 220 + j * 80, lerp(700, 900, eout((tip - j * .25) / .4)), .45, 'flax', T, 'wow', seed=20 + j) if tip > j * .25 and tip < 1.2 + j * .25 else None
            else:
                v = t - 9.3; tube(c, 300, 1100, .9, T)
                for j in range(3):
                    ph = (v * .55 + j / 3) % 1; seed_char(c, 300, lerp(800, 1450, ph), .45, 'flax', T, 'squint', .3 * math.sin(v * 4 + j), seed=30 + j)
        elif sid == 's6':
            bowl(c, 330, 1260, .8 * back(clamp(tip / .3)), T)
            for j in range(3): seed_char(c, 260 + j * 70, 1230 - (220 * eout((tip - 1.9 - j * .15) / .35) if tip > 1.9 else 0), .38, 'methi', T, 'squint' if tip < 1.9 else 'happy', seed=40 + j)
            if tip < 1.9: moon(c, 330, 950, 70 * back(clamp(tip / .3)), T)
            else: sun(c, 330, 950, 60 * back(clamp((tip - 1.9) / .3)), T)
    comp(fr, s)
    title(fr, f'{S["n"]}  {S["name"]}', t + .3, 0, 116 if len(S['name']) < 12 else 100)
    if t > S['why']: title2(fr, S['effect'], t - S['why'], 3, 100)
    if tn > 0 and tip < 0: pcard(fr, S['nut'], 860 if len(S['nut']) < 10 else 760, 1370, tn - .3, 64, 2, 3)
    if tip > 0:
        txt = {'s2': 'रोज़ 1 चम्मच भूनकर', 's3': 'भूनकर या चटनी में', 's4': 'बिना नमक वाले', 's5': 'हमेशा पीसकर', 's6': 'रात को भिगोओ'}[sid]; ts = S['tip']
        if sid == 's5' and t > 9.3: txt, ts = 'साबुत अलसी बेकार', 9.3
        if sid == 's5' and t > 12.2: txt, ts = 'रोज़ 1 चम्मच', 12.2
        if sid == 's6' and tip > 1.9: txt, ts = 'सुबह खा लो', S['tip'] + 1.9
        pcard(fr, txt, CX, 790, t - ts, 70, 2, -2)

def scene_s7(fr, t, T):
    fr[:] = bg(BGC['s7']); s, c = layer()
    jin = ease(clamp((t - 8.2) / .9))
    if t < 9.2:
        tawa(c, 360, 1230, .85 * back(clamp((t - 1.9) / .35)) * (1 - jin), T)
        if 2.6 < t < 8.3: steam(c, 360, 1160, T)
        if 6.0 < t < 9.2: grinder(c, 830, 1100, .62 * back(clamp((t - 6.0) / .3)) * (1 - jin), T)
    if t > 7.9: jar(c, CX, 1150, 1.15 * back(clamp((t - 7.9) / .35)), T, fill=.25 + .45 * jin)
    for i, (ts, k) in enumerate(zip((2.5, 3.5, 4.5, 6.15), SEEDS[:4])):
        v = t - ts
        if v <= 0 or jin >= 1: continue
        x0 = 230 + i * 110 if i < 3 else 830; y0 = 1150 if i < 3 else 960
        x = lerp(x0, CX, jin); y = lerp(lerp(600, y0, eout(v / .45)), 1000, jin) - 250 * math.sin(math.pi * jin)
        seed_char(c, x, y, .62 * (1 - .5 * jin), k, T, 'squint' if i < 3 and v > .5 else 'happy', 0, hop=.2 * hop(v, .4) if i < 3 else 0, seed=50 + i, hat='chef')
    if t > 8.2: pill_bottle(c, 900, 1330, .8 * back(clamp((t - 8.4) / .3)), T)
    if t > 10.95:
        k = back(clamp((t - 10.95) / .3)); spoon(c, 210, 1310, .75 * k, T); bowl(c, 260, 1350, .5 * k, T, 'FBF7EE')
    if t > 14.55:
        k = back(clamp((t - 14.55) / .3)); bowl(c, 860, 1080, .55 * k, T)
        for j in range(3): seed_char(c, 810 + j * 50, 1060, .26 * k, 'methi', T, 'squint', seed=60 + j)
    comp(fr, s)
    title(fr, 'सबसे आसान तरीका', t - .6, 0, 116)
    if 6.3 < t < 8.2: pcard(fr, 'भूनकर पीसो', 830, 1380, t - 6.3, 60, 2, 3)
    if 8.4 < t < 10.95: title2(fr, 'चारों एक जार में', t - 8.4, 3, 96)
    if t > 10.95: title2(fr, 'रोज़ सुबह 2 चम्मच', t - 10.95, 3, 100)
    if t > 14.8: pcard(fr, 'मेथी भिगोकर अलग', 760, 1380, t - 14.8, 56, 2, 2)

def scene_s8(fr, t, T):
    fr[:] = bg(BGC['s8']); s, c = layer()
    m = min(3, 1 + int(max(0, t - 1.6) / .9))
    flip = (t - 1.6) % .9 if 1.6 < t < 3.4 else 1
    calendar(c, 300, 1080, back(clamp(t / .35)) * (1 - .15 * math.sin(math.pi * clamp(flip / .25))), T, m)
    g = clamp((t - .4) / 6.5)
    c.save(); c.translate(780, 1380)
    ink(c, 'E8B54A', T, [(-40, -560), (40, -560), (40, 40), (-40, 40)], 181, 6)
    for j in range(15): c.move_to(-40, 20 - j * 40); c.line_to(-8 if j % 2 else 8, 20 - j * 40)
    c.set_source_rgb(*INK); c.set_line_width(4); c.stroke(); c.restore()
    skin_root(c, 610, 1300, .45, T, 'happy', 1.4, hair=.25 + .9 * g)
    comp(fr, s)
    title(fr, 'रोज़ खाओ', t + .2, 0, 120)
    if t > 1.5: title2(fr, 'कम से कम 3 महीने', t - 1.5, 3, 104)
    if t > 4.25: pcard(fr, 'बाल धीरे बढ़ते हैं', CX, 790, t - 4.25, 70, 2, -2)

def scene_s9(fr, t, T):
    fr[:] = bg(BGC['s9']); s, c = layer()
    if t < 6.4:
        oil_bottle(c, 330, 1050, 1.0 * back(clamp(t / .35)), T, -.5 * ease(clamp((t - .8) / .5)))
        skin_root(c, 700, 1180, .62, T, 'happy', 1.2, shine=clamp((t - 2.0) / .8))
        if t > 1.2:
            ph = ((t - 1.2) * .9) % 1; c.arc(lerp(420, 690, ph), lerp(930, 1000, ph) + 200 * ph * ph, 16, 0, 2 * math.pi); c.set_source_rgba(1, .8, .2, 1); c.fill()
        comp(fr, s)
        title(fr, 'अगला वीडियो', t + .2, 0, 116); title2(fr, 'बालों में तेल', t - .3, 3, 120)
        if t > 4.25: pcard(fr, 'आप कौन सा बीज खाते हो', CX, 800, t - 4.25, 64, 0, -2)
    else:
        u = t - 6.4
        for i, k in enumerate(SEEDS): seed_char(c, 160 + i * 190, 1150, .8, k, T, 'happy', 0, hop=.3 * hop(u + i * .1, .45), seed=i + 3)
        comp(fr, s)
        title(fr, 'फ़ॉलो करो', u + .2, 3, 120); title2(fr, 'FreshNestHub', u, 2, 110)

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
SCN = {'s1': scene_s1, 's7': scene_s7, 's8': scene_s8, 's9': scene_s9}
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
