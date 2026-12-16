"""v2: more animation, topic title + shot labels, decorated backgrounds."""
import ink
from ink import *

def cl(x): return max(0.0, min(1.0, x))
def back(x):
    x = cl(x); return 1 + 2.7 * (x - 1) ** 3 + 1.7 * (x - 1) ** 2
def ease(x):
    x = cl(x); return x * x * (3 - 2 * x)
def F(): return ink.FR

class pop:
    """scale an element in from its anchor point"""
    def __init__(s, c, x, y, t, delay=0.0, dur=.33, sq=0.0):
        s.c, s.x, s.y, s.k = c, x, y, back((t - delay) / dur)
        s.sq = sq
    def __enter__(s):
        s.c.save(); s.c.translate(s.x, s.y); s.c.scale(s.k * (1 + s.sq), s.k * (1 - s.sq)); s.c.translate(-s.x, -s.y)
        return s.k > .02
    def __exit__(s, *a): s.c.restore()

def bob(a=10, sp=.9, ph=0): return a * math.sin(F() * sp + ph)

# ---------- busy backgrounds
def decor(c, bgc, seed, t):
    R = random.Random(seed)
    tone = dk(bgc, .86); light = PAPER if bgc != PAPER else dk(PAPER, .9)
    # big rotating backdrop shape behind the hero
    n = 9; r0 = 430
    P = [(540 + (r0 + 30 * math.sin(i * 2.3 + seed)) * math.cos(i * 2 * math.pi / n + F() * .015), 1040 + (r0 + 30 * math.sin(i * 1.7)) * math.sin(i * 2 * math.pi / n + F() * .015)) for i in range(n)]
    poly(c, jit(P, 3, seed)); c.set_source_rgb(*tone); c.fill()
    # floor strip
    poly(c, jit([(-20, 1430), (1100, 1415), (1100, 1950), (-20, 1950)], 3, seed + 1)); c.set_source_rgb(*dk(bgc, .8)); c.fill()
    line(c, [(-20, 1430), (1100, 1415)], 9, seed + 2)
    # drifting confetti marks
    for j in range(16):
        x = R.uniform(70, 1010); y0 = R.uniform(280, 1380)
        y = 280 + (y0 - 280 - (t * 26 + F() * .4) * (1 + j % 3 * .3)) % 1100
        kind = j % 4; col = light if j % 3 else YEL
        if kind == 0:
            line(c, [(x - 14, y), (x + 14, y)], 6, seed + 10 + j, col); line(c, [(x, y - 14), (x, y + 14)], 6, seed + 30 + j, col)
        elif kind == 1:
            dot(c, x, y, 8, col)
        elif kind == 2:
            line(c, [(x - 20, y), (x - 7, y - 10), (x + 7, y + 6), (x + 20, y - 4)], 5, seed + 50 + j, col)
        else:
            shp(c, [(x, y - 13), (x + 12, y + 9), (x - 12, y + 9)], col, seed + 70 + j, 3, amp=1)

def speed(c, x, y, h=120, n=3, seed=5):
    for j in range(n): line(c, [(x + (j - 1) * 34, y - h), (x + (j - 1) * 34, y - h * .4)], 6, seed + j, PAPER)

def splash(c, x, y, t, seed=7):
    if 0 <= t < .6:
        for j in range(7):
            a = -math.pi * (.15 + .7 * j / 6); r = 40 + 260 * t
            dot(c, x + r * math.cos(a), y + r * math.sin(a) * .9 + 300 * t * t, 14 * (1 - t), CREAM)

def burst(c, x, y, r, col, seed=9, n=14):
    for j in range(n):
        a = j * 2 * math.pi / n + F() * .03
        poly(c, [(x, y), (x + r * math.cos(a - .1), y + r * math.sin(a - .1)), (x + r * math.cos(a + .1), y + r * math.sin(a + .1))]); c.set_source_rgb(*col); c.fill()

def sparkle(c, x, y, s, seed=11):
    k = .6 + .4 * abs(math.sin(F() * .8 + seed))
    star(c, x, y, 30 * s * k, seed)

def sweat(c, x, y, t, seed=13):
    for j in range(2):
        ph = (t * 1.2 + j * .5) % 1
        shp(c, [(x + j * 40, y + 120 * ph - 22), (x + j * 40 + 13, y + 120 * ph + 6), (x + j * 40 - 13, y + 120 * ph + 6)], CREAM, seed + j, 4, amp=.8)

def mk(c, x, y, s, mood='happy', seed=21, sh=None, arms=0.0, wave=0.0):
    """makhana with little ink arms"""
    if arms > 0:
        for sx in (-1, 1):
            a = -.4 + .5 * math.sin(F() * 1.2 + sx) * wave
            ex, ey = x + sx * 112 * s, y + 10 * s
            line(c, [(ex, ey), (ex + sx * 70 * s, ey - 50 * s + 40 * s * a * sx)], 10 * s, seed + sx)
    makhana(c, x, y, s, mood, seed, sh)

# ---------- labels / title (PIL layer)
LFONT = ImageFont.truetype('/home/claude/studio/fonts/doc/nsd-900.ttf', 78, layout_engine=ImageFont.Layout.RAQM)
TFONT = ImageFont.truetype('/home/claude/studio/fonts/doc/nsd-900.ttf', 96, layout_engine=ImageFont.Layout.RAQM)
_cache = {}
def card(txt, font, fill, ink_col=(27, 22, 18)):
    key = (txt, font.size, fill)
    if key in _cache: return _cache[key]
    d0 = ImageDraw.Draw(Image.new('RGBA', (10, 10)))
    bb = d0.textbbox((0, 0), txt, font=font)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    pw, ph = tw + 70, th + 54; sh = 16
    im = Image.new('RGBA', (pw + sh + 8, ph + sh + 8), (0, 0, 0, 0)); dr = ImageDraw.Draw(im)
    dr.rectangle([sh + 4, sh + 4, sh + 4 + pw, sh + 4 + ph], fill=(27, 22, 18, 255))
    dr.rectangle([4, 4, 4 + pw, 4 + ph], fill=fill, outline=ink_col, width=8)
    dr.text((4 + 35 - bb[0], 4 + 27 - bb[1]), txt, font=font, fill=ink_col)
    _cache[key] = im; return im

def paste_card(im, txt, font, fill, cx, cy, k, rot):
    if k <= .02: return
    cd = card(txt, font, fill)
    w, h = max(1, int(cd.width * k)), max(1, int(cd.height * k))
    cd = cd.resize((w, h), Image.LANCZOS).rotate(rot, expand=True, resample=Image.BICUBIC)
    im.alpha_composite(cd, (int(cx - cd.width / 2), int(cy - cd.height / 2)))

P_ = (0xF2, 0xE8, 0xD5, 255); Y_ = (0xF4, 0xC5, 0x43, 255); C_ = (0xFB, 0xF3, 0xE4, 255)

# ---------- shots
def S1(c, t, d):
    decor(c, ORANGE, 101, t); ink.push(c, t, d, 1.0, 1.1, W / 2, 1000)
    c.save(); c.translate(6 * math.sin(F() * 2.1), 0)
    leg(c, 540, 1760, 2.0, 'pain', sh=dk(ORANGE), ache=.6 + .4 * abs(math.sin(F() * .9)))
    c.restore(); sweat(c, 760, 900, t)
def S2(c, t, d):
    decor(c, TEAL, 102, t)
    hit = d * .55; th = t - hit
    sq = .12 * math.exp(-6 * max(th, 0)) * math.sin(max(th, 0) * 30) if th > 0 else 0
    with pop(c, 540, 1410, 1.0, 0, sq=sq): glass(c, 540, 1250, 1.45, 1.0, n=4 if th > 0 else 2, mood='wow' if th > 0 else 'happy', sh=dk(TEAL))
    if th < 0:
        yy = 600 + 450 * ease(t / hit); mk(c, 540, yy, .7, 'wow', arms=1, wave=1); speed(c, 540, yy - 60, 140)
    splash(c, 540, 1050, th, 3)
def S3(c, t, d):
    decor(c, ORANGE, 103, t)
    sun(c, 850, 700 + 160 * ease(t / d), 70)
    drop = t - .5
    leg(c, 420, 1560 + (12 if drop > 0 else 0), 1.15, 'pain' if drop > 0 else 'sad', sh=dk(ORANGE), ache=1 if drop > 0 else 0)
    y = 520 + 560 * ease(drop / .3) if drop < .3 else 1080
    for j in range(2):
        yy = y + j * 120 - (0 if drop > .3 else 0)
        shp(c, [(600, yy), (860, yy), (835, yy + 105), (625, yy + 105)], INK, 300 + j, 6, shadow=dk(ORANGE), sh=(26, 18))
    if 0 < drop < .5: line(c, [(560, 1040), (520, 1000)], 8, 1, PAPER); line(c, [(900, 1040), (940, 1000)], 8, 2, PAPER)
def S4(c, t, d):
    decor(c, PAPER, 104, t)
    stairs(c, 540, 1420, 1.1, sh=dk(PAPER))
    c.save(); c.translate(760, 930); c.rotate(.06 * math.sin(F() * 1.4)); c.translate(-760, -930)
    knee(c, 760, 900, .85, pain=.5 + .5 * abs(math.sin(F() * .9)), sh=dk(PAPER)); c.restore()
def S5(c, t, d):
    decor(c, TEAL, 105, t); ink.push(c, t, d, 1.0, 1.08)
    with pop(c, 540, 980, t, 0): bone(c, 540, 960 + bob(8, .8), 1.35, 'sad', sh=dk(TEAL), rot=.05 * math.sin(F() * .6))
    with pop(c, 540, 1320, t, .25): plate(c, 540, 1320, 1.4, sh=dk(TEAL))
    for j in range(3):
        a = .6 * j; line(c, [(330 + j * 30, 1180 - j * 18 + bob(6, 1.3, j)), (360 + j * 30, 1165 - j * 18), (390 + j * 30, 1180 - j * 18)], 6, 900 + j, PAPER)
def S6(c, t, d):
    decor(c, ORANGE, 106, t)
    c.save(); c.translate(5 * math.sin(F() * 2.7), 0)
    with pop(c, 540, 1050, t, 0): muscle(c, 540, 1050, 1.55, knot=1.0, mood='pain', sh=dk(ORANGE))
    c.restore(); sweat(c, 760, 860, t, 61)
def S7(c, t, d):
    decor(c, TEAL, 107, t); ink.push(c, t, d, .95, 1.12)
    with pop(c, 540, 1050, t, 0, .4): burst(c, 540, 1050, 560, dk(TEAL, .75))
    with pop(c, 540, 1250, t, .1, .4, sq=.04 * math.sin(F() * 1.5)): mk(c, 540, 1050 + bob(12, .8), 2.1, 'happy', sh=dk(TEAL), arms=1, wave=1)
    for j, (sx, sy) in enumerate(((200, 700), (880, 760), (180, 1330), (900, 1360), (300, 560))): sparkle(c, sx, sy, 1.1, 400 + j)
def S8(c, t, d):
    decor(c, PAPER, 108, t)
    mk(c, 280, 1150, 1.0, 'happy', sh=dk(PAPER), arms=1, wave=1)
    fed = 0
    for j in range(5):
        u = (t - .2 - j * .35) / .6
        if 0 <= u <= 1:
            x = 360 + (760 - 360) * u; y = 1050 - 260 * math.sin(math.pi * u)
            shp(c, ell(x, y, 22, 22, 8), YEL, 500 + j, 5, amp=1)
        if u > 1: fed += 1
    with pop(c, 780, 1000, t, 0, sq=.04 * fed * math.sin(F())): bone(c, 780, 1000, .95 + .03 * fed, 'happy' if fed > 1 else 'sad', sh=dk(PAPER), rot=-.3)
    for j in range(fed): line(c, [(700 + j * 40, 820 - j * 10), (700 + j * 40, 780 - j * 10)], 7, 600 + j, TEAL); line(c, [(680 + j * 40, 800 - j * 10), (720 + j * 40, 800 - j * 10)], 7, 620 + j, TEAL)
def S9(c, t, d):
    decor(c, TEAL, 109, t)
    k = ease(t / (d * .8))
    c.save(); c.translate(4 * math.sin(F() * 2.5) * (1 - k), 0)
    muscle(c, 620, 1030, 1.3, knot=1 - k, mood='happy' if k > .7 else 'pain', sh=dk(TEAL)); c.restore()
    mk(c, 230, 1330, .7, 'happy', arms=1, wave=1)
    for j in range(5):
        ph = (t * .9 + j / 5) % 1; star(c, 330 + 260 * ph, 1220 - 200 * ph, 16 * (1 - ph) + 4, 700 + j)
def S10(c, t, d):
    decor(c, ORANGE, 110, t); ink.push(c, t, d, 1.08, 1.0, W / 2, 1000)
    leg(c, 540, 1760, 2.0, 'happy', sh=dk(ORANGE), ache=0)
    for j, (sx, sy) in enumerate(((240, 760), (840, 820), (870, 1240))): sparkle(c, sx, sy, 1.2, 720 + j)
def S11(c, t, d):
    decor(c, PAPER, 111, t)
    muscle(c, 640, 1030, 1.2, knot=.15, mood='happy' if t > 1.2 else 'sad', sh=dk(PAPER))
    mk(c, 250, 1300, .8, 'happy', arms=1, wave=1)
    for j in range(2):
        u = ease((t - .2 - j * .5) / .45); bx, by = 300 + (560 + j * 60 - 300) * u, 1200 + (980 + j * 50 - 1200) * u - 160 * math.sin(math.pi * u)
        c.save(); c.translate(bx, by); c.rotate(-.5 + .5 * u + j * .9)
        shp(c, [(-80, -26), (80, -26), (80, 26), (-80, 26)], YEL, 610 + j, 7); dot(c, -20, 0, 5); dot(c, 20, 0, 5); c.restore()
def S12(c, t, d):
    decor(c, TEAL, 112, t)
    moon(c, 820, 700 + bob(8, .4), 80, bg=dk(TEAL, .86) if False else TEAL)
    for j in range(5): sparkle(c, 170 + j * 150, 600 + (j % 2) * 110, .8, 730 + j)
    with pop(c, 540, 1410, t, 0): glass(c, 540, 1250, 1.45, 1.0, n=0, sh=dk(TEAL), warm=1.0)
    for j in range(3):
        ph = (t * .7 + j / 3) % 1; wx = 480 + j * 60
        line(c, [(wx, 960 - 200 * ph), (wx + 16, 920 - 200 * ph), (wx - 10, 880 - 200 * ph)], 7, 740 + j, PAPER)
def S13(c, t, d):
    decor(c, TEAL, 113, t)
    moon(c, 860, 660, 60, bg=TEAL)
    per = (d * .85) / 6; n = min(int(t / per), 6)
    u = (t % per) / per
    hit_t = t - n * per
    sq = .08 * math.exp(-8 * (t % per)) if n > 0 else 0
    with pop(c, 540, 1410, 1.0, 0, sq=sq): glass(c, 540, 1250, 1.45, 1.0, n=n * 2, mood='wow', sh=dk(TEAL))
    if n < 6:
        yy = 560 + 420 * ease(u); mk(c, 540 + 80 * math.sin(n * 2.1), yy, .38, 'happy'); speed(c, 540 + 80 * math.sin(n * 2.1), yy - 40, 90)
    if n > 0: splash(c, 540, 1050, (t % per), 30 + n)
def S14(c, t, d):
    decor(c, ORANGE, 114, t)
    sun(c, 840, 900 - 180 * ease(t / d), 80)
    chew = (F() // 2) % 2
    with pop(c, 540, 1300, 1.0, 0, sq=.06 if chew else -.03): mk(c, 540, 1130, 1.5, 'shut' if chew else 'happy', sh=dk(ORANGE), arms=1, wave=1)
    for j in range(4):
        ph = (t * 1.3 + j / 4) % 1; dot(c, 540 + (j - 1.5) * 50 + 60 * ph * (1 if j % 2 else -1), 1210 + 120 * ph, 8 * (1 - ph) + 2, CREAM)
def S15(c, t, d):
    decor(c, ORANGE, 115, t)
    sun(c, 840, 720, 60)
    lv = 1 - ease(t / d)
    c.save(); c.translate(540, 1410); c.rotate(-.12 * math.sin(F() * .6)); c.translate(-540, -1410)
    glass(c, 540, 1230, 1.45, level=lv, n=0, mood='happy', sh=dk(ORANGE)); c.restore()
    for j in range(3):
        ph = (t * 1.4 + j / 3) % 1; dot(c, 540 + (j - 1) * 40, 960 - 140 * ph, 10 * (1 - ph) + 2, CREAM)
def S16(c, t, d):
    decor(c, TEAL, 116, t); ink.push(c, t, d, 1.0, 1.08)
    up = abs(math.sin(F() * .55))
    with pop(c, 540, 1300, 1.0, 0, sq=.07 * (1 - up)): mk(c, 540, 1150, 1.35, 'angry', sh=dk(TEAL))
    yy = 900 - 130 * up
    line(c, [(430, 1100), (430, yy + 13)], 12, 801); line(c, [(650, 1100), (650, yy + 13)], 12, 802)
    shp(c, [(380, yy), (700, yy), (700, yy + 26), (380, yy + 26)], INK, 800, 5)
    for bx in (360, 720): shp(c, [(bx - 32, yy - 52), (bx + 32, yy - 52), (bx + 32, yy + 78), (bx - 32, yy + 78)], RED, 810 + bx, 7)
    sweat(c, 700, 1000, t, 820)
def S17(c, t, d):
    decor(c, PAPER, 117, t)
    for j in range(3):
        with pop(c, 250 + j * 290, 1060, t, j * .22): almond(c, 250 + j * 290, 950 + (j % 2) * 70 + bob(10, 1.1, j), 1.4, rot=-.3 + .3 * j + .1 * math.sin(F() * .9 + j), seed=900 + j)
    for j in range(2):
        with pop(c, 360 + j * 360, 1380, t, .9 + j * .3): walnut(c, 360 + j * 360, 1280 + bob(8, 1.0, j + 3), 1.35, seed=950 + j)
def S18(c, t, d):
    decor(c, ORANGE, 118, t); ink.push(c, t, d, 1.0, 1.1)
    c.save(); c.translate(540, 1000); c.rotate(-.25 + .15 * ease(t / d)); c.translate(-540, -1000)
    spoon(c, 540, 1000, 1.9); c.restore()
    for j in range(10):
        ph = (t * 1.1 + j / 10) % 1
        shp(c, ell(450 + (j % 5) * 30, 900 + 480 * ph, 13, 7, 8, rot=j), ORANGE, 950 + j, 3, amp=.8)
def S19(c, t, d):
    decor(c, ORANGE, 119, t)
    with pop(c, 540, 1270, t, 0): calendar(c, 540, 1050, 1.45, flip=ease(t / d), sh=dk(ORANGE))
    c.save(); c.translate(860, 760); dot(c, 0, 0, 95, CREAM); shp(c, ell(0, 0, 95, 95, 16), None, 960, 9)
    a = F() * .5; line(c, [(0, 0), (60 * math.cos(a), 60 * math.sin(a))], 9, 961); line(c, [(0, 0), (40 * math.cos(a / 12), 40 * math.sin(a / 12))], 11, 962); c.restore()
def S20(c, t, d):
    decor(c, PAPER, 120, t)
    with pop(c, 300, 760, t, 0): sun(c, 300, 760, 110)
    glow = .5 + .5 * math.sin(F() * .7)
    with pop(c, 680, 1250, t, .3, sq=.03 * glow): bone(c, 680, 1250, 1.0 + .03 * glow, 'happy', sh=dk(PAPER), rot=-.2)
    for j in range(5):
        ph = ((t * 1.1) + j / 5) % 1
        x0, y0 = 380 + (640 - 380) * ph, 840 + (1190 - 840) * ph
        line(c, [(x0, y0), (x0 + 36, y0 + 48)], 11, 1000 + j, YEL)
    leg(c, 900, 1700, .55, 'happy', ache=0)
def S21(c, t, d):
    decor(c, TEAL, 121, t); ink.pan(c, t, d, -60)
    leg(c, 380, 1560 - abs(bob(16, .9)), 1.1, 'happy', sh=dk(TEAL), ache=0)
    hop = abs(math.sin(F() * .9)) * 60
    with pop(c, 790, 1300, 1.0, 0, sq=.08 * (1 - hop / 60)): mk(c, 790, 1150 - hop, 1.0, 'happy', sh=dk(TEAL), arms=1, wave=1)
    for j, (sx, sy) in enumerate(((180, 620), (900, 600), (560, 700))): sparkle(c, sx, sy, 1.0, 1100 + j)

SHOTS = [(0.0, S1, ORANGE), (1.7, S2, TEAL), (3.3, S3, ORANGE), (5.4, S4, PAPER), (7.9, S5, TEAL), (9.8, S6, ORANGE),
         (11.6, S7, TEAL), (14.3, S8, PAPER), (16.8, S9, TEAL), (19.65, S10, ORANGE), (20.55, S11, PAPER),
         (23.9, S12, TEAL), (26.0, S13, TEAL), (29.0, S14, ORANGE), (31.1, S15, ORANGE), (32.5, S16, TEAL),
         (33.95, S17, PAPER), (36.4, S18, ORANGE), (38.85, S19, ORANGE), (41.7, S20, PAPER), (47.05, S21, TEAL)]
LABELS = ['', '', 'शाम तक भारी', 'सीढ़ी पर घुटने', 'हड्डी भूखी', 'मसल्स भूखी', 'छुपा हीरो: मखाना', 'कैल्शियम + फॉस्फोरस', 'मैग्नीशियम', 'ऐंठन कम',
          'प्रोटीन = मरम्मत', 'रात: गुनगुना दूध', '10-15 मखाने', 'सुबह खाली पेट', 'दूध भी पी लो', 'ताक़त बढ़ानी है?', '3 बादाम + 2 अखरोट',
          '+ 1 चम्मच अलसी', 'जादू नहीं, हफ़्तों तक', '15 मिनट धूप', 'रोज़ थोड़ा खाना दो']

def frame(i):
    ink.FR = i; T = i / FPS
    k = max(j for j, s in enumerate(SHOTS) if s[0] <= T)
    t0, fn, bgc = SHOTS[k]; d = (SHOTS[k + 1][0] if k + 1 < len(SHOTS) else TOTAL) - t0
    t = T - t0
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
    c.set_source_rgb(*bgc); c.paint()
    c.save()
    if k > 0 and t < .25:                      # whip-in from alternating sides
        c.translate((1 - ease(t / .25)) * (260 if k % 2 else -260), 0)
    fn(c, t, d); c.restore()
    a = np.ndarray((H, W, 4), np.uint8, surf.get_data())[..., [2, 1, 0]].astype(np.float32)
    a = np.clip(a + GRAIN, 0, 255).astype(np.uint8)
    im = Image.fromarray(a).convert('RGBA')
    if k <= 1:                                 # topic title (full on the very first frame)
        k1 = 1.0 if k == 0 else 1.0
        paste_card(im, 'टांगों में दर्द?', TFONT, P_, W / 2, 360 + 4 * math.sin(i * .5), k1, 2)
        paste_card(im, 'दूध में 10 मखाने!', TFONT, Y_, W / 2, 520 + 4 * math.sin(i * .5 + 1), k1, -2)
    elif LABELS[k]:
        paste_card(im, LABELS[k], LFONT, C_ if bgc != PAPER else Y_, W / 2, 390, back(t / .3), (-2, 2)[k % 2])
    s = sub_at(T)
    if s:
        dr = ImageDraw.Draw(im); bb = dr.textbbox((0, 0), s, font=FNT, stroke_width=9)
        dr.text(((W - (bb[2] - bb[0])) / 2 - bb[0], 1470), s, font=FNT, fill=SUBCOL, stroke_width=9, stroke_fill=(27, 22, 18))
    return im.convert('RGB')

if __name__ == '__main__':
    if sys.argv[1] == 'stills':
        for ts in sys.argv[2].split(','):
            frame(int(float(ts) * FPS)).save(f'/tmp/ink2_{float(ts):.1f}.png')
    elif sys.argv[1] == 'thumb':
        frame(6).save(sys.argv[2], quality=93)
    else:
        out = sys.argv[2]; a0, a1 = int(sys.argv[3]), int(sys.argv[4])
        p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                              '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-r', str(FPS), out], stdin=subprocess.PIPE)
        for i in range(a0, a1): p.stdin.write(frame(i).tobytes())
        p.stdin.close(); p.wait()
