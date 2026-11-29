from doodle import *
from PIL import Image
def paper():
    rng = np.random.default_rng(4); n = cv2.GaussianBlur(rng.normal(0, 1, (H // 2, W // 2)).astype(np.float32), (0, 0), 1.2)
    base = np.ones((H, W, 3), np.float32) * np.array([244, 238, 223]); base += cv2.resize(n, (W, H))[..., None] * 3
    yy, xx = np.mgrid[0:H, 0:W]; blob = np.exp(-(((xx - W / 2) / 520) ** 2 + ((yy - 1080) / 560) ** 2))
    base = base * (1 - .5 * blob[..., None]) + np.array([206, 233, 216]) * .5 * blob[..., None]
    return np.clip(base, 0, 255).astype(np.uint8)
PAPER = paper()
def surface(): s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); return s, cairo.Context(s)
def compose(bg, s):
    a = np.ndarray((H, W, 4), np.uint8, s.get_data()).copy(); rgb = a[..., [2, 1, 0]].astype(np.float32); al = a[..., 3:4].astype(np.float32) / 255
    out = bg.astype(np.float32) * (1 - al) + rgb; return np.clip(out, 0, 255).astype(np.uint8)
def put(fr, im, cx, cy, rot=0):
    pi = Image.fromarray(im).rotate(rot, expand=True, resample=Image.BICUBIC); im = np.array(pi); h, w = im.shape[:2]
    x0, y0 = int(cx - w / 2), int(cy - h / 2); a = im[..., 3:4] / 255.
    fr[y0:y0 + h, x0:x0 + w] = (fr[y0:y0 + h, x0:x0 + w] * (1 - a) + im[..., :3] * a).astype(np.uint8)
def hair_pile(c, x, y, T):
    rng = np.random.default_rng(11)
    for i in range(26):
        sx = x + rng.normal(0, 120); sy = y + rng.normal(0, 22); L = rng.uniform(80, 170); d = rng.choice([-1, 1])
        pts = [(sx + k * L / 8, sy + d * 18 * math.sin(k * 1.3 + i)) for k in range(9)]
        ink(c, None, T, pts, 50 + i, 4, close=False, amp=.8)
def tape(c, x0, y0, x1, y1, T, txt):
    ang = math.atan2(y1 - y0, x1 - x0); L = math.hypot(x1 - x0, y1 - y0)
    c.save(); c.translate(x0, y0); c.rotate(ang)
    ink(c, 'FFD65C', T, [(0, -26), (L, -26), (L, 26), (0, 26)], 7, 5, amp=1.2)
    c.select_font_face('DejaVu Sans', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(30); c.set_source_rgb(*INK)
    x = 20
    while x < L - 200: c.move_to(x, 11); c.show_text(txt); x += c.text_extents(txt).x_advance + 30
    c.restore()
def post(c, x, y, T):
    ink(c, '145C45', T, [(x - 18, y - 220), (x + 18, y - 220), (x + 22, y), (x - 22, y)], 3, 6)
    ink(c, 'FFD65C', T, [(x - 20, y - 170), (x + 20, y - 170), (x + 20, y - 140), (x - 20, y - 140)], 4, 4)
    ink(c, '145C45', T, ellipse_pts(x, y, 50, 14), 5, 6)
def magnifier(c, x, y, s, T):
    c.save(); c.translate(x, y); c.scale(s, s)
    ink(c, '6B3A1E', T, [(30, 30), (110, 110), (95, 125), (15, 45)], 8, 6)
    ink(c, 'DFF3FF', T, ellipse_pts(0, 0, 55, 55), 9, 8); c.restore()
def skin_root(c, x, y, s, T, mood='sad', thick=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    ink(c, 'F2C9A8', T, [(-300, 0), (300, 0), (300, 260), (-300, 260)], 20, 7, amp=1.5)
    ink(c, None, T, [(-300, 40), (-100, 30), (100, 46), (300, 36)], 21, 4, close=False, amp=1.2)
    ink(c, 'E9967A', T, drop_pts(0, 150, 70, 110, math.pi), 22, 6)
    face(c, 0, 165, .9, mood, T)
    pts = [(math.sin(k * .8) * 8, 40 - k * 60) for k in range(10)]
    ink(c, None, T, pts, 23, 14 * thick, close=False, amp=1.0)
    c.restore()
def coin(c, x, y, r, sym, col, T):
    ink(c, col, T, ellipse_pts(x, y, r, r), 31, 6)
    c.select_font_face('DejaVu Sans', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(r * .8); e = c.text_extents(sym)
    c.move_to(x - e.width / 2 - e.x_bearing, y - e.height / 2 - e.y_bearing); c.set_source_rgb(1, 1, 1); c.show_text(sym)
def pill_bottle(c, x, y, s, T):
    shadow(c, x, y + 130 * s, 80 * s)
    c.save(); c.translate(x, y); c.scale(s, s)
    ink(c, 'FBF7EE', T, [(-70, -60), (70, -60), (75, 120), (-75, 120)], 41, 7)
    ink(c, 'E8B54A', T, [(-80, -110), (80, -110), (80, -60), (-80, -60)], 42, 7)
    ink(c, 'DCEFE4', T, [(-55, -10), (55, -10), (55, 50), (-55, 50)], 43, 4)
    face(c, 0, 80, .9, 'sad', T); c.restore()
def jar(c, x, y, s, T):
    shadow(c, x, y + 200 * s, 190 * s)
    c.save(); c.translate(x, y); c.scale(s, s)
    ink(c, 'E6F2F5', T, [(-150, -150), (150, -150), (170, -100), (170, 180), (140, 200), (-140, 200), (-170, 180), (-170, -100)], 51, 8)
    ink(c, 'C98A4B', T, [(-155, 40), (155, 40), (160, 175), (130, 190), (-130, 190), (-160, 175)], 52, 5)
    ink(c, '145C45', T, [(-165, -200), (165, -200), (165, -150), (-165, -150)], 53, 7)
    c.restore()

T = 1.0
# ---- A: hair-fall crime scene
fr = PAPER.copy(); s, c = surface()
post(c, 110, 1400, T); post(c, 970, 1400, T)
hair_pile(c, 540, 1330, T)
tape(c, 90, 1180, 990, 1220, T, 'HAIR FALL  ·  DO NOT CROSS  ·')
seed_char(c, 790, 1130, 1.9, 'pumpkin', T, 'angry', .08, arms=[(55, 10, 120, -20)])
magnifier(c, 620, 1010, 1.25, T)
seed_char(c, 250, 1180, 1.5, 'sesame', T, 'wow', -.1)
fr = compose(fr, s); put(fr, card_img('बाल झड़ रहे हैं', 118, 3), 540, 450, -1.6); put(fr, card_img('केस नंबर 1', 64, 0), 540, 640, 1.5)
Image.fromarray(fr).save('/tmp/dA.png')
# ---- B: pumpkin seed hands zinc to the hair root
fr = PAPER.copy(); s, c = surface()
skin_root(c, 640, 1130, 1.35, T, 'squint', 1.4)
seed_char(c, 220, 1250, 1.7, 'pumpkin', T, 'happy', -.1, arms=[(60, 0, 140, -70)])
coin(c, 420, 1000, 75, 'Zn', '6E7B8B', T)
for k in range(3): ink(c, None, T, [(470 + k * 34, 1050 - k * 44), (515 + k * 34, 1030 - k * 44)], 60 + k, 5, close=False)
fr = compose(fr, s); put(fr, card_img('1  कद्दू के बीज', 118, 0), 540, 450, -1.6); put(fr, card_img('झड़ना कम', 110, 3), 540, 640, 1.4)
put(fr, card_img('ज़िंक', 64, 2), 860, 1380, 3)
Image.fromarray(fr).save('/tmp/dB.png')
# ---- C: all five hop into the jar, pill bottle sulks
fr = PAPER.copy(); s, c = surface()
jar(c, 540, 1200, 1.3, T)
for i, (k, x, y, hop, r) in enumerate([('pumpkin', 250, 900, .5, -.3), ('sesame', 450, 820, .9, .1), ('sunflower', 640, 830, .7, .25), ('flax', 840, 920, .4, .35), ('methi', 170, 1390, 0, -.05)]):
    seed_char(c, x, y, 1.05, k, T, 'happy' if i != 4 else 'squint', r, hop * .3, seed=i + 3)
pill_bottle(c, 900, 1390, 1.05, T)
fr = compose(fr, s); put(fr, card_img('सबसे आसान तरीका', 110, 0), 540, 450, -1.6); put(fr, card_img('रोज़ सुबह 2 चम्मच', 100, 3), 540, 630, 1.4)
Image.fromarray(fr).save('/tmp/dC.png')
a = [cv2.resize(cv2.imread(f), (540, 960)) for f in ('/tmp/dA.png', '/tmp/dB.png', '/tmp/dC.png')]; cv2.imwrite('/tmp/doodle3.jpg', np.hstack(a))
