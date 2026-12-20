"""Hindi case-study reel: Nirma's 'out of stock' trick (1969-1982).
New look: 1980s Doordarshan-era RETRO TV - warm living-room colours, CRT scanlines + curvature vignette,
chunky soft-shadow cut-paper shapes, VHS colour fringing on titles, static/vertical-roll transitions.
Everything drawn in code. No real logo, no mascot, no jingle lyrics; the founder (living) is never drawn
(hands / back view only)."""
import sys, os, math, json, time, subprocess
sys.path.insert(0, '/home/claude/studio/projects/chik-hindi')
from kit_hi import *
import kit_hi as K
import render_chik as RC          # reuse props: villager, figure_back, bubbles, price_tag, coin, stamp, ground

HERE = os.path.dirname(os.path.abspath(__file__))
WT = json.load(open(os.path.join(HERE, 'work', 'align.json')))
END = WT[-1][2] + 0.4
DURATION = END + 1.5

# ---- locked retro-TV palette (8): accents = ORANGE + POWDER yellow
WALL, WOOD, GLASS, ORANGE, TEAL2, CREAM, POWDER, RED2 = (234, 204, 156), (118, 74, 44), (34, 62, 72), (232, 118, 40), (28, 128, 136), (246, 236, 214), (246, 204, 52), (196, 58, 48)
INK = K.INK
for mod in (K, RC):   # re-skin shared props with this palette
    mod.TEAL, mod.MARI, mod.BRICK, mod.PAPER, mod.SKY, mod.ROSE, mod.LEAF = TEAL2, POWDER, RED2, CREAM, (150, 196, 210), (226, 130, 120), (120, 160, 80)


def shape(c, path, fill, w=6, shadow=True, salt=0, a=1.0, ink=True, sh_col=None):
    """cut-paper look: soft drop shadow, flat fill, clean ink line (less wobble than the riso reel)"""
    if a < 1: c.saveLayer(None, skia.Paint(Alphaf=a))
    if shadow:
        p = skia.Paint(AntiAlias=True); p.setColor(skia.Color4f(0.1, 0.06, 0.04, 0.35))
        p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 9))
        c.save(); c.translate(8, 14); c.drawPath(path, p); c.restore()
    if fill is not None: c.drawPath(path, P(fill))
    if ink: c.drawPath(path, inkp(w, salt, dev=1.0, seg=24))
    if a < 1: c.restore()


K.shape = shape; RC.shape = shape
T = lambda word, n=1: _T(word, n)


def _T(word, n=1):
    k = 0
    for w, a, b in WT:
        if w.strip('.,।?!"…').startswith(word):
            k += 1
            if k == n: return a
    raise KeyError(word)


# ---- CRT overlay: scanlines + rounded vignette (drawn once) --------------------------
_sl = np.zeros((H, W, 4), np.uint8); _sl[::4, :, 3] = 26
_yy, _xx = np.mgrid[0:H, 0:W]
_v = np.clip(((np.abs(_xx - W / 2) / (W / 2)) ** 10 + (np.abs(_yy - H / 2) / (H / 2)) ** 10) * 140, 0, 120).astype(np.uint8)
_sl[..., 3] = np.maximum(_sl[..., 3], _v)
CRT = skia.Image.fromarray(_sl, colorType=skia.kRGBA_8888_ColorType)
del _sl, _yy, _xx, _v


def vhs_text(c, s, x, y, sz, col, k='disp', a=1.0, maxw=880):
    """title with red/cyan colour fringing like a worn VHS"""
    off = 4 + 2 * math.sin(K.TNOW[0] * 7)
    htext(c, s, x - off, y, sz, (230, 40, 60), k, a=0.55 * a, maxw=maxw)
    htext(c, s, x + off, y, sz, (40, 200, 230), k, a=0.55 * a, maxw=maxw)
    htext(c, s, x, y, sz, col, k, 6, INK, a=a, maxw=maxw)


# ---- subtitles: cream on a dark tape-label strip ------------------------------------
def _chunks():
    out, cur = [], []
    for w, a, b in WT:
        cur.append((w, a, b))
        if len(cur) >= 4 or (w[-1] in '.,।?!"' and len(cur) >= 2) or w.endswith('...') or w[-1] in '।?':
            out.append(cur); cur = []
    if cur: out.append(cur)
    res = []
    for i, ch in enumerate(out):
        a = ch[0][1]; nb = out[i + 1][0][1] if i + 1 < len(out) else ch[-1][2] + 0.5
        res.append((' '.join(x[0] for x in ch).replace('...', '').replace('"', '').rstrip('।,'), a, min(nb, ch[-1][2] + 0.7)))
    return res


SUBS = _chunks()


def subtitles(c, t):
    for s, a, b in SUBS:
        if a - 0.05 <= t < b:
            k = eback(pr(t, a - 0.05, 0.12), 2.0)
            img, wv, hv, base = himg(s, 'xb', 58, CREAM)
            sc = min(1.0, 800 / wv) * (0.85 + 0.15 * k)
            c.save(); c.translate(W / 2, 1400); c.scale(sc, sc)
            c.drawRoundRect(skia.Rect.MakeXYWH(-wv / 2 - 26, -base - 14, wv + 52, hv + 22), 14, 14, P(INK, 0.86))
            c.drawRect(skia.Rect.MakeXYWH(-wv / 2 - 26, -base - 14, 12, hv + 22), P(ORANGE))
            htext(c, s, 0, 0, 58, CREAM, 'xb', maxw=4000)
            c.restore(); return


# ==================================================================== props
def room(c, col=WALL, floor=(150, 104, 70)):
    c.drawRect(skia.Rect.MakeXYWH(0, 0, W, H), P(col))
    for i in range(0, W, 90): c.drawRect(skia.Rect.MakeXYWH(i, 0, 45, 1250), P(dk(col, 0.95)))       # wallpaper stripes
    c.drawRect(skia.Rect.MakeXYWH(0, 1250, W, H - 1250), P(floor)); c.drawLine(0, 1250, W, 1250, inkp(6, 900))


def tv(c, x, y, s, t, salt, screen=None, on=True):
    """1980s wooden TV with knobs; screen(c, t) draws inside a 520x400 clip at origin"""
    c.save(); c.translate(x, y); c.scale(s, s)
    for lx in (-230, 230): shape(c, poly([(lx - 12, 240), (lx + 12, 240), (lx + 30 * (1 if lx > 0 else -1), 400), (lx + 6 * (1 if lx > 0 else -1), 400)]), WOOD, 5, False, salt + 1)
    shape(c, rrect(-330, -270, 660, 520, 34), WOOD, 8, salt=salt)
    scr = rrect(-290, -230, 520, 400, 60)
    c.drawPath(scr, P(GLASS))
    if screen and on:
        c.save(); c.clipPath(scr, doAntiAlias=True); c.translate(-30, -30); screen(c, t); c.restore()
        c.save(); c.clipPath(scr, doAntiAlias=True)
        for j in range(-230, 170, 6): c.drawLine(-290, j, 230, j, S((0, 0, 0), 2, 0.18))
        c.restore()
    c.drawPath(scr, inkp(7, salt + 2))
    c.drawPath(rrect(-270, -215, 180, 70, 30), P((255, 255, 255), 0.12))
    for i in range(3): shape(c, circ(280, -150 + i * 90, 26), CREAM, 5, False, salt + 3 + i); line(c, 280, -150 + i * 90, 280 + 16 * math.cos(i + t), -150 + i * 90 + 16 * math.sin(i + t), 4, salt + 9)
    c.drawCircle(280, 170, 10, P(RED2 if on and int(t * 2) % 2 else dk(RED2, 0.5)))
    shape(c, poly([(-60, -270), (-160, -420), (-150, -424), (-46, -270)]), INK, 3, False, salt + 10)       # antenna
    shape(c, poly([(60, -270), (170, -430), (180, -424), (74, -270)]), INK, 3, False, salt + 11)
    c.restore()


def powder_pack(c, x, y, s=1.0, rot=0, salt=0, label='वाशिंग पाउडर', price=None, big=False, a=1.0):
    """transparent poly pack of yellow powder - generic, our own label"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    if a < 1: c.saveLayer(None, skia.Paint(Alphaf=a))
    wv, hv = (220, 300) if not big else (300, 380)
    body = rrect(-wv / 2, -hv / 2, wv, hv, 30)
    shape(c, body, (250, 246, 236), 6, salt=salt)
    c.save(); c.clipPath(body, doAntiAlias=True)
    c.drawRect(skia.Rect.MakeXYWH(-wv / 2, -hv / 2 + hv * 0.28, wv, hv), P(POWDER if not big else (90, 140, 200)))
    for i in range(40):
        c.drawCircle(-wv / 2 + (i * 53) % wv, -hv / 2 + hv * 0.3 + (i * 31) % int(hv * 0.7), 3, P((255, 255, 255), 0.5))
    c.restore()
    c.drawPath(poly([(-wv / 2, -hv / 2 + 20), (wv / 2, -hv / 2 + 20)], False), inkp(4, salt + 1))
    shape(c, rrect(-wv / 2 + 24, -24, wv - 48, 80, 12), CREAM, 4, False, salt + 2)
    htext(c, label, 0, 30, 34, INK, 'xb', maxw=wv - 60)
    c.drawLine(-wv / 2 + 30, -hv / 2 + 40, -wv / 2 + 40, hv / 2 - 30, S((255, 255, 255), 8, 0.45))
    if a < 1: c.restore()
    c.restore()
    if price: RC.price_tag(c, x + 120 * s, y - 150 * s, price, 0.95 * s, salt + 7, ORANGE)


def shelf(c, x, y, w, k_full, salt, t):
    """shop shelf; k_full 0..1 = how stocked it is"""
    for r in range(3):
        yy = y + r * 170
        shape(c, rect(x - w / 2, yy, w, 22), WOOD, 5, False, salt + r)
        n = int(5 * k_full + 0.001)
        for i in range(5):
            if i < n: powder_pack(c, x - w / 2 + 70 + i * (w - 140) / 4, yy - 72, 0.42, 0, salt + 10 + r * 5 + i)


def counter(c, y=1080):
    shape(c, rect(-40, y, W + 80, 330), (150, 96, 58), 8, salt=880)
    shape(c, rect(-40, y - 26, W + 80, 40), (176, 116, 70), 7, False, 881)


def shopkeeper(c, x, y, s, t, salt, shrug=0.0):
    RC.villager(c, x, y, s, arms=0.35 + 0.5 * shrug, salt=salt, shirt=(236, 236, 228))
    c.save(); c.translate(x, y - 190 * s); c.scale(s, s)       # topi
    shape(c, poly([(-54, -150), (52, -158), (44, -196), (-44, -190)]), CREAM, 5, False, salt + 50)
    c.restore()


def bubble(c, s_, x, y, k, sz=60, col=CREAM, tail=-1, salt=500):
    if k <= 0: return
    img, wv, hv, base = himg(s_, 'xb', sz, INK)
    wv = min(wv, 760)
    c.save(); c.translate(x, y); c.scale(eback(k), eback(k))
    pth = poly([(-wv / 2 - 40, -base - 30), (wv / 2 + 40, -base - 30), (wv / 2 + 40, hv - base + 10), (60 * tail + 30, hv - base + 10), (90 * tail, hv - base + 80), (60 * tail - 30, hv - base + 10), (-wv / 2 - 40, hv - base + 10)])
    shape(c, pth, col, 7, salt=salt)
    htext(c, s_, 0, 0, sz, INK, 'xb', maxw=760)
    c.restore()


def calendar_pg(c, x, y, s, day, salt, flip=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    shape(c, rect(-170, -200, 340, 400), CREAM, 8, salt=salt)
    c.drawRect(skia.Rect.MakeXYWH(-170, -200, 340, 90), P(RED2))
    htext(c, 'दिन', 0, -135, 54, CREAM, 'xb')
    htext(c, str(day), 0, 120, 190, INK, 'disp')
    if flip > 0:
        c.save(); c.scale(1, 1 - flip); shape(c, rect(-170, -110, 340, 310), CREAM, 6, False, salt + 5); c.restore()
    c.restore()


def ledger(c, x, y, s, amt, salt):
    c.save(); c.translate(x, y); c.scale(s, s); c.rotate(-4)
    shape(c, rect(-300, -360, 600, 720), (204, 58, 52), 8, salt=salt)
    shape(c, rect(-270, -330, 540, 660), CREAM, 5, False, salt + 1)
    htext(c, 'उधार खाता', 0, -250, 66, RED2, 'disp')
    for i in range(7):
        c.drawLine(-240, -180 + i * 70, 240, -180 + i * 70, S((120, 140, 190), 3))
        if i < 6: htext(c, ['रमेश स्टोर', 'शर्मा किराना', 'लक्ष्मी स्टोर', 'गुप्ता ट्रेडर्स', 'पटेल मार्ट', 'जय अम्बे'][i], -230, -194 + i * 70, 36, INK, 'b', align='l', maxw=260)
    htext(c, '₹ ' + format(int(amt), ','), 0, 300, 74, RED2, 'disp')
    c.restore()


def static(c, k, t):
    if k <= 0: return
    r = np.random.default_rng(int(t * 30))
    for i in range(160):
        y = r.uniform(0, H); h = r.uniform(2, 16)
        c.drawRect(skia.Rect.MakeXYWH(0, y, W, h), P((255, 255, 255), 0.25 * k * r.random()))
    for i in range(500):
        c.drawRect(skia.Rect.MakeXYWH(r.uniform(0, W), r.uniform(0, H), 6, 4), P((235, 235, 235) if r.random() > 0.5 else (20, 20, 20), 0.6 * k))


def house_row(c, y, t, salt, glow=1.0):
    cols = [(226, 130, 120), (150, 196, 210), (240, 190, 90), (160, 200, 130)]
    for i in range(3):
        x = 200 + i * 340
        shape(c, rect(x - 140, y, 280, 300), cols[(i + salt) % 4], 7, salt=salt + i)
        shape(c, poly([(x - 160, y), (x, y - 120), (x + 160, y)]), RED2, 7, False, salt + 10 + i)
        win = rect(x - 90, y + 70, 180, 130)
        c.drawPath(win, P((20, 30, 40)))
        fl = 0.7 + 0.3 * math.sin(t * 9 + i * 2)
        c.drawPath(win, P((120, 220, 240), 0.55 * glow * fl))
        c.drawPath(rect(x - 30, y + 110, 60, 46), P(POWDER, glow * fl))
        c.drawPath(win, inkp(5, salt + 20 + i))


# ==================================================================== shots
SHOTS = []


def shot(start):
    def deco(fn): SHOTS.append((start, fn)); return fn
    return deco


@shot(lambda: 0.0)                               # 1 customer asks for it
def s1(c, t, u):
    room(c, (238, 214, 170))
    shelf(c, 540, 470, 720, 0.0, 10, t)
    shopkeeper(c, 760, 760, 0.95, t, 20)
    counter(c)
    RC.figure_back(c, 300, 900, 0.95, 30)
    bubble(c, 'भैया, निरमा देना', 380, 470, pr(t, T('भैया') - 0.1, 0.3), 56, tail=-1, salt=40)


@shot(lambda: T('दुकानदार') - 0.1)              # 2 "khatam hai" - empty shelves
def s2(c, t, u):
    room(c, (238, 214, 170))
    shelf(c, 540, 470, 720, 0.0, 50, t)
    for r in range(3): htext(c, 'खाली', 540, 530 + r * 170, 40, (150, 120, 90), 'xb', a=0.7)
    shopkeeper(c, 540, 780, 1.15, t, 60, shrug=eo(pr(t, T('खत्म') - 0.2, 0.3)))
    counter(c)
    bubble(c, 'खत्म है', 560, 470, pr(t, T('खत्म') - 0.1, 0.3), 76, tail=-1, salt=70)


@shot(lambda: T('और') - 0.1)                     # 3 ...on purpose (TV title card)
def s3(c, t, u):
    room(c, (60, 50, 60), (40, 32, 40))
    def scr(cc, tt):
        cc.drawRect(skia.Rect.MakeXYWH(-300, -240, 600, 460), P((20, 30, 50)))
        vhs_text(cc, 'जानबूझकर!', 0, 40, 110, POWDER, maxw=480)
    tv(c, 540, 860, 1.35, t, 80, scr)


@shot(lambda: T('1969') - 0.1)                    # 4 1969 Gujarat: hands mixing powder (founder never shown)
def s4(c, t, u):
    room(c, (250, 226, 180), (196, 150, 100))
    shape(c, poly([(300, 1020), (780, 1020), (730, 1300), (350, 1300)]), (110, 120, 130), 8, salt=90)    # tub
    c.drawOval(skia.Rect.MakeXYWH(310, 990, 460, 70), P(POWDER))
    for i in range(10):
        a_ = t * 3 + i * 0.63; c.drawCircle(540 + 170 * math.cos(a_), 1025 + 20 * math.sin(a_), 9, P((255, 240, 160)))
    for side in (-1, 1):            # forearms + hands stirring
        ax = 540 + side * 120 + 40 * math.sin(t * 4 + side); ay = 990
        shape(c, poly([(ax - 30, ay), (ax + 30, ay), (ax + 50 * side + 40, ay - 280), (ax + 50 * side - 40, ay - 280)]), (200, 150, 110), 6, salt=91 + side)
        shape(c, poly([(ax + 50 * side - 46, ay - 280), (ax + 50 * side + 46, ay - 280), (ax + 50 * side + 50, ay - 340), (ax + 50 * side - 50, ay - 340)]), CREAM, 5, False, 95 + side)
    RC.stamp(c, '1969', 540, 440, pr(t, T('1969'), 0.35), -6, RED2, 130)
    htext(c, 'गुजरात . एक केमिस्ट', 540, 540, 54, INK, 'xb', a=pr(t, T('गुजरात'), 0.3))
    htext(c, 'करसनभाई पटेल', 540, 620, 62, RED2, 'disp', a=pr(t, T('करसनभाई'), 0.3))


@shot(lambda: T('और', 2) - 0.1)                  # 5 bicycle door to door
def s5(c, t, u):
    c.drawRect(skia.Rect.MakeXYWH(0, 0, W, H), P((150, 206, 226)))
    for i in range(4):
        x = (i * 330 - t * 140) % (W + 330) - 160
        shape(c, rect(x - 140, 560, 280, 600), [(226, 130, 120), (240, 190, 90), (160, 200, 130), (210, 180, 230)][i], 7, False, 100 + i)
        shape(c, rect(x - 50, 900, 100, 260), WOOD, 5, False, 104 + i)
    c.drawRect(skia.Rect.MakeXYWH(0, 1160, W, H), P((255, 196, 120))); c.drawLine(0, 1160, W, 1160, inkp(6, 110))
    bx = 540; by = 1080 + 6 * math.sin(t * 12)
    for wx in (-150, 150):
        c.drawCircle(bx + wx, by + 60, 90, inkp(9, 111 + wx)); c.save(); c.translate(bx + wx, by + 60); c.rotate(t * 300)
        for k_ in range(6): c.drawLine(0, 0, 90 * math.cos(k_), 90 * math.sin(k_), S(INK, 3))
        c.restore()
    for seg in ((-150, 60, 0, -60), (0, -60, 150, 60), (-150, 60, 20, 60), (0, -60, 20, 60), (150, 60, 120, -90)): line(c, bx + seg[0], by + seg[1], bx + seg[2], by + seg[3], 8, 115)
    for i in range(3): powder_pack(c, bx - 150 + (i - 1) * 46, by - 60 - i * 18, 0.3, -8 + i * 8, 120 + i)
    RC.figure_back(c, bx + 10, by - 420, 0.62, 125)
    htext(c, 'घर-घर, साइकिल पर', 540, 480, 72, INK, 'disp', 5, CREAM, a=pr(t, T('घर-घर') - 0.3, 0.3))


@shot(lambda: T('दाम') - 0.1)                    # 6 price: 3.50 vs 13
def s6(c, t, u):
    room(c, (246, 222, 170))
    k1 = eback(pr(t, T('दाम') - 0.05, 0.4)); k2 = eback(pr(t, T('तेरह') - 0.2, 0.4))
    if k1 > 0: powder_pack(c, 320, 860, 1.05 * k1, -4, 130, 'देसी पाउडर', '₹3.50')
    if k2 > 0: powder_pack(c, 760, 860, 1.05 * k2, 4, 135, 'बड़ी कंपनी', '₹13', big=True)
    htext(c, 'प्रति किलो', 540, 1260, 56, INK, 'xb', a=pr(t, T('किलो'), 0.3))
    if k2 > 0: RC.stamp(c, '1/4 दाम', 330, 500, pr(t, T('रुपये', 2) + 0.2, 0.25), -10, RED2, 90)


@shot(lambda: T('लोगों') - 0.1)                  # 7 people loved it - washing line of white clothes
def s7(c, t, u):
    c.drawRect(skia.Rect.MakeXYWH(0, 0, W, H), P((150, 206, 226)))
    c.drawCircle(860, 420, 90, P(POWDER))
    c.drawLine(60, 640, 1020, 640, inkp(5, 140))
    for i in range(5):
        x = 150 + i * 190; sw = 6 * math.sin(t * 3 + i)
        c.save(); c.translate(x, 640); c.rotate(sw)
        shape(c, poly([(-70, 0), (70, 0), (90, 60), (60, 60), (60, 230), (-60, 230), (-60, 60), (-90, 60)]), (252, 252, 252), 6, salt=141 + i)
        c.restore()
        for j in range(3): c.drawCircle(x - 50 + j * 50, 560 - 20 * ((t * 2 + i + j) % 1), 6, P((255, 255, 255), 0.9))
    house_row(c, 1000, t, 150, 0.0)
    htext(c, 'लोगों को पसंद आया', 540, 480, 70, INK, 'disp', 5, CREAM, a=pr(t, T('लोगों'), 0.3))


@shot(lambda: T('पर', 3) - 0.1)                  # 8 the problem: credit keeps growing
def s8(c, t, u):
    room(c, (230, 210, 180))
    amt = 1500 + 98500 * eo(pr(t, T('दुकानदार', 2), 5.0))
    ledger(c, 540, 930, 1.0, amt, 160)
    htext(c, 'एक दिक्कत', 540, 460, 76, RED2, 'disp', 5, CREAM, a=pr(t, T('दिक्कत') - 0.1, 0.3))


@shot(lambda: T('तो', 2) - 0.1)                   # 9 a strange move - hand turns the TV knob
def s9(c, t, u):
    room(c, (60, 50, 60), (40, 32, 40))
    k = pr(t, T('चाल') - 0.2, 0.4)
    def scr(cc, tt):
        if k < 1: static(cc, 1 - k, tt); cc.drawRect(skia.Rect.MakeXYWH(-300, -240, 600, 460), P((40, 40, 50), 1 - k))
        vhs_text(cc, 'एक चाल', 0, 40, 110, POWDER, a=k, maxw=480)
    tv(c, 540, 860, 1.35, t, 170, scr)
    shape(c, poly([(980, 1060), (1100, 1000), (1100, 1180), (980, 1120)]), (200, 150, 110), 6, salt=175)


@shot(lambda: T('उन्होंने') - 0.1)               # 10 TV ad in the living room (no mascot, no lyrics)
def s10(c, t, u):
    room(c, (236, 200, 150))
    def scr(cc, tt):
        cc.drawRect(skia.Rect.MakeXYWH(-300, -240, 600, 460), P((150, 206, 226)))
        cc.save(); cc.translate(0, -10); cc.rotate(5 * math.sin(tt * 3))
        shape(cc, poly([(-110, -120), (110, -120), (140, -60), (100, -60), (100, 140), (-100, 140), (-100, -60), (-140, -60)]), (255, 255, 255), 5, salt=181)
        cc.restore()
        for i in range(6):
            a_ = tt * 2 + i; cc.drawCircle(160 * math.cos(a_), -10 + 120 * math.sin(a_), 10, P(POWDER))
        powder_pack(cc, 170, 100, 0.35, 8, 182, 'पाउडर')
    tv(c, 540, 880, 1.35, t, 180, scr)
    c.drawRoundRect(skia.Rect.MakeXYWH(380, 360, 320, 90), 20, 20, P(RED2, 0.9 if int(t * 2) % 2 else 0.5))
    htext(c, 'ON AIR', 540, 425, 56, CREAM, 'xb')


@shot(lambda: T('और', 3) - 0.1)                  # 11 90% stock pulled back from the market
def s11(c, t, u):
    room(c, (238, 214, 170))
    t0 = T('बाज़ार') - 0.2
    full = 1 - 0.9 * eo(pr(t, t0, 2.2))
    shelf(c, 330, 560, 460, full, 190, t)
    # handcart leaving with sacks
    cx = lerp(760, 1180, eio(pr(t, t0 + 0.5, 2.6)))
    shape(c, rect(cx - 170, 1000, 340, 120), WOOD, 7, salt=200)
    for i in range(5): powder_pack(c, cx - 120 + i * 60, 930 - (i % 2) * 40, 0.42, -6 + i * 3, 205 + i)
    for wx in (-110, 110): c.drawCircle(cx + wx, 1140, 50, inkp(9, 210 + wx))
    n = int(90 * eo(pr(t, T('नब्बे') - 0.1, 0.8)))
    if n > 0: vhs_text(c, '%d%% माल वापस' % n, 540, 480, 88, POWDER, maxw=720)
    else: vhs_text(c, 'उसी वक़्त...', 540, 480, 88, POWDER, maxw=720)


@shot(lambda: T('अब') - 0.1)                     # 12 the ad in every home
def s12(c, t, u):
    c.drawRect(skia.Rect.MakeXYWH(0, 0, W, H), P((30, 36, 60)))
    for i in range(40): c.drawCircle((i * 151) % W, (i * 97) % 500 + 260, 2.5, P(CREAM, 0.6))
    house_row(c, 640, t, 220, 1.0)
    house_row(c, 1020, t, 230, 1.0)
    vhs_text(c, 'हर घर में ऐड', 540, 470, 90, POWDER, maxw=800)


@shot(lambda: T('लोग', 2) - 0.1)                 # 13 people ask... go home empty-handed
def s13(c, t, u):
    room(c, (238, 214, 170))
    shelf(c, 540, 460, 720, 0.0, 240, t)
    shape(c, rrect(330, 840, 420, 110, 16), CREAM, 6, salt=250)
    htext(c, 'स्टॉक खत्म', 540, 915, 64, RED2, 'disp')
    for i in range(4):
        k = pr(t, T('खाली', 1) - 0.6 + i * 0.25, 2.0)
        x = lerp(540 + (i - 1.5) * 120, -200 + i * 40 if i % 2 else W + 200 - i * 40, eio(k))
        RC.villager(c, x, 1080, 0.62, arms=0.1, salt=260 + i * 20, shirt=[(226, 130, 120), (150, 196, 210), (160, 200, 130), ORANGE][i])


@shot(lambda: T('करीब') - 0.1)                   # 14 a whole month
def s14(c, t, u):
    room(c, (246, 222, 170))
    f = pr(t, T('करीब'), 1.6); d = 1 + int(29 * f)
    calendar_pg(c, 540, 860, 1.4, d, 300, flip=(f * 29) % 1 if d < 30 else 0)
    vhs_text(c, 'एक महीना', 540, 470, 96, ORANGE, maxw=800)


@shot(lambda: T('फिर') - 0.1)                    # 15 shopkeepers queue at the factory gate
def s15(c, t, u):
    room(c)
    shape(c, poly([(120, 1050), (120, 640), (300, 560), (300, 640), (480, 560), (480, 640), (960, 640), (960, 1050)]), (190, 190, 200), 8, salt=320)
    shape(c, rect(420, 820, 240, 230), WOOD, 7, False, 321)
    htext(c, 'फ़ैक्टरी', 540, 760, 54, INK, 'xb')
    c.drawRect(skia.Rect.MakeXYWH(0, 1150, W, H), P((247, 240, 226)))
    for i in range(5):
        k = pr(t, T('फिर') + i * 0.18, 0.8)
        x = lerp(W + 160, 360 + i * 130, eo(k))
        shopkeeper(c, x, 1120, 0.58, t, 330 + i * 20)
    bubble(c, 'माल दो... शर्तें आपकी', 500, 470, pr(t, T('माल', 3) - 0.1, 0.35), 60, tail=1, salt=360)


@shot(lambda: T('सबक') - 0.1)                    # 16 the lesson on a retro TV
def s16(c, t, u):
    room(c, (60, 50, 60), (40, 32, 40))
    def scr(cc, tt):
        cc.drawRect(skia.Rect.MakeXYWH(-300, -240, 600, 460), P((20, 30, 50)))
        htext(cc, 'जब ग्राहक माँगता है', 0, -40, 56, CREAM, 'xb', a=pr(tt, T('जब') - 0.1, 0.3), maxw=470)
        htext(cc, 'दुकानदार शर्तें', 0, 50, 64, POWDER, 'disp', a=pr(tt, T('दुकानदार', 4) - 0.1, 0.3), maxw=470)
        htext(cc, 'नहीं रखता', 0, 130, 64, POWDER, 'disp', a=pr(tt, T('नहीं') - 0.1, 0.3), maxw=470)
    tv(c, 540, 860, 1.35, t, 380, scr)
    vhs_text(c, 'सबक', 540, 460, 100, ORANGE, maxw=600)


CUTS = []
_st = [f() for f, _ in SHOTS]
for i, (f, fn) in enumerate(SHOTS):
    CUTS.append((_st[i], _st[i + 1] if i + 1 < len(SHOTS) else DURATION + 5, fn))

IMPACTS = [(T('खत्म'), 14), (T('जानबूझकर'), 16), (T('1969'), 10), (T('तेरह'), 12), (T('चाल'), 12), (T('नब्बे'), 18), (T('माल', 3), 12), (T('नहीं'), 14)]


def camera(c, i, u):
    m = i % 5; e = eio(u)
    c.translate(W / 2, 900)
    if m == 0: c.scale(1.0 + 0.07 * e, 1.0 + 0.07 * e)
    elif m == 1: c.scale(1.07, 1.07); c.translate(lerp(30, -30, e), 0)
    elif m == 2: sc = 1.09 - 0.08 * e; c.scale(sc, sc)
    elif m == 3: c.scale(1.07, 1.07); c.translate(0, lerp(36, -30, e))
    else: c.scale(1.05 + 0.03 * e, 1.05 + 0.03 * e); c.rotate(lerp(-1.3, 1.3, e))
    c.translate(-W / 2, -900)


def draw_shot(c, i, td):
    a, b, fn = CUTS[i]
    u = cl((td - a) / max(0.4, b - a))
    c.save(); camera(c, i, u)
    pop = eback(pr(td, a, 0.25), 2.2)
    c.translate(W / 2, 900); c.scale(lerp(1.04, 1.0, pop), lerp(0.96, 1.0, pop)); c.translate(-W / 2, -900)
    fn(c, td, u); c.restore()


def cover(c):
    K.SEED[0] = 3; K.TNOW[0] = 0.4
    room(c, (238, 214, 170))
    def scr(cc, tt):
        cc.drawRect(skia.Rect.MakeXYWH(-300, -240, 600, 460), P((20, 30, 50)))
        htext(cc, 'स्टॉक खत्म', 0, 40, 100, POWDER, 'disp', 5, INK, maxw=470)
    tv(c, 540, 1200, 1.0, 0.4, 900, scr)
    powder_pack(c, 840, 1330, 0.6, 10, 905, price='₹3.50')
    shape(c, rrect(80, 380, 920, 150, 26), INK, 7, salt=903)
    htext(c, 'माल छुपाया...', 540, 485, 92, CREAM, 'disp', maxw=820)
    shape(c, rrect(140, 560, 800, 150, 26), ORANGE, 7, salt=904)
    htext(c, 'और बाज़ार जीत लिया', 540, 665, 84, INK, 'disp', maxw=740)
    brand_badge(c, 880, 300, 56)


def frame(t):
    surf = skia.Surface(W, H); c = surf.getCanvas()
    if t < 0.1:
        cover(c); finish(c, 0); c.drawImage(CRT, 0, 0); return surf.makeImageSnapshot()
    td = math.floor(t * 12) / 12.0
    K.SEED[0] = int(t * 12); K.TNOW[0] = td
    i = max(j for j, cut in enumerate(CUTS) if cut[0] <= t)
    a = CUTS[i][0]
    c.save()
    for ti, amp in IMPACTS:
        if 0 <= td - ti < 0.35:
            d = amp * (1 - (td - ti) / 0.35); c.translate(d * math.sin(td * 97), d * math.cos(td * 71))
    k = pr(t, a, 0.28)
    if i > 0 and k < 1:
        if i % 2:            # vertical-hold roll: new shot rolls up from below
            off = H * (1 - eo(k))
            c.save(); c.translate(0, -(H - off)); draw_shot(c, i - 1, a - 1 / 12); c.restore()
            c.save(); c.translate(0, off); draw_shot(c, i, td); c.restore()
            c.drawRect(skia.Rect.MakeXYWH(0, off - 30, W, 30), P(INK))
        else:                # channel-change static burst
            draw_shot(c, i, td); static(c, 1 - k, t)
    else:
        draw_shot(c, i, td)
    c.restore()
    finish(c, t)
    c.drawImage(CRT, 0, 0)
    subtitles(c, t)
    brand_badge(c, 880, 300, 56)
    return surf.makeImageSnapshot()


# ==================================================================== v2 restyle: bright "$5 chicken" sticker look
# cream halftone paper, one big colour circle per shot, die-cut white sticker borders, bold sticker titles,
# yellow tag subtitles; no CRT/vignette, no muddy browns.
WALL, WOOD, GLASS, ORANGE, TEAL2, CREAM, POWDER, RED2 = (247, 240, 226), (214, 120, 60), (28, 44, 70), (255, 122, 40), (0, 170, 190), (255, 251, 240), (255, 208, 40), (236, 64, 70)
SKY2, MINT, PURP = (64, 156, 255), (60, 200, 140), (150, 90, 230)
CIRCLES = [POWDER, SKY2, RED2, MINT, ORANGE, PURP, TEAL2]
for mod in (K, RC):
    mod.TEAL, mod.MARI, mod.BRICK, mod.PAPER, mod.SKY, mod.ROSE, mod.LEAF = TEAL2, POWDER, RED2, CREAM, (120, 200, 250), (255, 140, 140), MINT
CUR = [0]
_hd = np.zeros((14, 14, 4), np.uint8); _y, _x = np.mgrid[0:14, 0:14]; _hd[((_x - 7) ** 2 + (_y - 7) ** 2) < 6] = (120, 90, 60, 34)
DOTS = skia.Paint(); DOTS.setShader(skia.Image.fromarray(_hd, colorType=skia.kRGBA_8888_ColorType).makeShader(skia.TileMode.kRepeat, skia.TileMode.kRepeat, skia.SamplingOptions()))


def shape(c, path, fill, w=6, shadow=True, salt=0, a=1.0, ink=True, sh_col=None):
    """die-cut sticker: thick white border + soft shadow, flat bright fill, thin ink line"""
    if a < 1: c.saveLayer(None, skia.Paint(Alphaf=a))
    if shadow:
        p = skia.Paint(AntiAlias=True); p.setColor(skia.Color4f(0.15, 0.1, 0.05, 0.28)); p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 10))
        p.setStyle(skia.Paint.kStrokeAndFill_Style); p.setStrokeWidth(18)
        c.save(); c.translate(6, 14); c.drawPath(path, p); c.restore()
        c.drawPath(path, S((255, 255, 255), 18))
    if fill is not None: c.drawPath(path, P(fill))
    if ink: c.drawPath(path, inkp(max(3, w * 0.6), salt, dev=0.8, seg=26))
    if a < 1: c.restore()


K.shape = shape; RC.shape = shape


def room(c, col=None, floor=None):
    c.drawRect(skia.Rect.MakeXYWH(0, 0, W, H), P(WALL))
    c.drawRect(skia.Rect.MakeXYWH(0, 0, W, H), DOTS)
    cc = CIRCLES[CUR[0] % len(CIRCLES)]
    r = 470 + 12 * math.sin(K.TNOW[0] * 1.5)
    c.drawCircle(540, 900, r + 26, P((255, 255, 255)))
    c.drawCircle(540, 900, r, P(cc))
    c.save(); c.clipPath(circ(540, 900, r), doAntiAlias=True)
    for i in range(12):
        a0 = i * 30 + K.TNOW[0] * 8
        p = skia.Path(); p.moveTo(540, 900); p.arcTo(skia.Rect.MakeXYWH(540 - 700, 900 - 700, 1400, 1400), a0, 12, False); p.close()
        c.drawPath(p, P((255, 255, 255), 0.13))
    c.restore()
    c.drawLine(80, 1300, 1000, 1300, S((120, 90, 60), 4, 0.35))


def vhs_text(c, s, x, y, sz, col, k='disp', a=1.0, maxw=880):
    """bold sticker title: white outline + offset ink shadow"""
    htext(c, s, x + 6, y + 8, sz, INK, k, 16, INK, a=0.9 * a, maxw=maxw)
    htext(c, s, x, y, sz, col if col != POWDER else POWDER, k, 16, (255, 255, 255), a=a, maxw=maxw)
    htext(c, s, x, y, sz, col, k, 0, INK, a=a, maxw=maxw)


def subtitles(c, t):
    for s_, a, b in SUBS:
        if a - 0.05 <= t < b:
            k = eback(pr(t, a - 0.05, 0.12), 2.0)
            img, wv, hv, base = himg(s_, 'xb', 56, INK)
            sc = min(1.0, 800 / wv) * (0.85 + 0.15 * k)
            c.save(); c.translate(W / 2, 1400); c.scale(sc, sc); c.rotate(-1.5)
            r = skia.Rect.MakeXYWH(-wv / 2 - 28, -base - 16, wv + 56, hv + 24)
            c.drawRect(r.makeOffset(6, 8), P(INK)); c.drawRect(r, P(POWDER)); c.drawRect(r, S(INK, 4))
            htext(c, s_, 0, 0, 56, INK, 'xb', maxw=4000)
            c.restore(); return


_draw_shot0 = draw_shot


def draw_shot(c, i, td):
    CUR[0] = i
    _draw_shot0(c, i, td)


def finish(c, t):
    c.drawImageRect(K.GRAIN[int(t * 12) % 3], skia.Rect.MakeXYWH(0, 0, W, H), K.LINS, skia.Paint(Alphaf=0.35))


CRT = skia.Image.fromarray(np.zeros((4, 4, 4), np.uint8), colorType=skia.kRGBA_8888_ColorType)   # disabled


def cover(c):
    K.SEED[0] = 3; K.TNOW[0] = 0.4; CUR[0] = 0
    room(c)
    def scr(cc, tt):
        cc.drawRect(skia.Rect.MakeXYWH(-300, -240, 600, 460), P((28, 44, 70)))
        htext(cc, 'स्टॉक खत्म', 0, 40, 100, POWDER, 'disp', 5, INK, maxw=470)
    tv(c, 520, 1120, 0.95, 0.4, 900, scr)
    powder_pack(c, 840, 1290, 0.62, 10, 905, price='₹3.50')
    vhs_text(c, 'माल छुपाया...', 540, 500, 110, INK, maxw=860)
    vhs_text(c, 'बाज़ार जीत लिया!', 540, 650, 110, RED2, maxw=860)
    brand_badge(c, 880, 300, 56)


# ==================================================================== v3 type: Rozha One titles + Poppins text, highlighter swipe, keyword colour
K.HF['disp'] = '/home/claude/studio/fonts/hindi/RozhaOne-Regular.ttf'
K.HF['xb'] = '/home/claude/studio/fonts/hindi/Poppins-ExtraBold.ttf'
K.HF['b'] = '/home/claude/studio/fonts/hindi/Poppins-SemiBold.ttf'
K._HC.clear()
INK2 = (34, 18, 52)          # deep plum ink for type
KEYS = {'निरमा', 'खत्म', 'जानबूझकर', 'नब्बे', 'परसेंट', 'उधार', 'चाल', 'ऐड', 'महीने', 'शर्तें', 'सबक', 'खाली', 'तेरह', 'साढ़े', 'तीन', '1969', 'सिर्फ़', 'टीवी', 'वापस', 'आपकी'}


LIGHT_TITLES = {'जानबूझकर!', 'एक चाल', 'हर घर में ऐड'}


def vhs_text(c, s_, x, y, sz, col, k='disp', a=1.0, maxw=860):
    """editorial title: Rozha One. On light paper: deep ink over a marker swipe. On TV screens / night: bright yellow."""
    sz = sz * 1.15
    light = s_ in LIGHT_TITLES
    img, wv, hv, base = himg(s_, 'disp', sz, INK2)
    sc = min(1.0, maxw / wv)
    m = c.getTotalMatrix(); g = m.mapXY(x, 0); gsx = abs(m.getScaleX()) or 1
    sc = min(sc, max(0.2, 2 * min(g.x() - K.SAFE_L, K.SAFE_R - g.x()) / gsx / wv))
    if light:
        htext(c, s_, x + 4, y + 6, sz * sc, INK, 'disp', a=0.8 * a, maxw=4000)
        htext(c, s_, x, y, sz * sc, POWDER, 'disp', a=a, maxw=4000); return
    w2 = wv * sc; kk = cl(a)
    sw = POWDER if CIRCLES[CUR[0] % len(CIRCLES)] != POWDER else (255, 255, 255)
    c.save(); c.translate(x, y); c.rotate(-1.5)
    pth = skia.Path(); pth.addRoundRect(skia.Rect.MakeXYWH(-w2 / 2 - 24, -sz * sc * 0.48, (w2 + 48) * eo(kk), sz * sc * 0.58), 20, 20)
    c.save(); c.translate(5, 7); c.drawPath(pth, P(INK2, 0.9 * kk)); c.restore(); c.drawPath(pth, P(sw, kk))
    c.restore()
    htext(c, s_, x, y, sz * sc, INK2, 'disp', a=a, maxw=4000)


def subtitles(c, t):
    for s_, a, b in SUBS:
        if a - 0.05 <= t < b:
            k = eback(pr(t, a - 0.05, 0.12), 2.0)
            words = s_.split(); imgs = []
            for w in words:
                key = any(w.strip('.,।?!"').startswith(q) or q in w for q in KEYS)
                imgs.append(himg(w, 'b', 54, POWDER if key else CREAM))
            gap = 16; tot = sum(i[1] for i in imgs) + gap * (len(imgs) - 1)
            hv = max(i[2] for i in imgs); base = max(i[3] for i in imgs)
            sc = min(1.0, 820 / tot) * (0.88 + 0.12 * k)
            c.save(); c.translate(W / 2, 1400); c.scale(sc, sc)
            c.drawRoundRect(skia.Rect.MakeXYWH(-tot / 2 - 30, -base - 14, tot + 60, hv + 22), 40, 40, P(INK2, 0.9))
            xx = -tot / 2
            for (img, wv, hh, bb) in imgs:
                c.drawImage(img, xx, -bb); xx += wv + gap
            c.restore(); return


def cover(c):
    K.SEED[0] = 3; K.TNOW[0] = 0.4; CUR[0] = 0
    room(c)
    def scr(cc, tt):
        cc.drawRect(skia.Rect.MakeXYWH(-300, -240, 600, 460), P((28, 44, 70)))
        htext(cc, 'स्टॉक खत्म', 0, 40, 96, POWDER, 'xb', maxw=470)
    tv(c, 520, 1140, 0.95, 0.4, 900, scr)
    powder_pack(c, 840, 1300, 0.62, 10, 905, price='₹3.50')
    CUR[0] = 1
    vhs_text(c, 'माल छुपाया...', 540, 500, 120, INK2, maxw=820)
    vhs_text(c, 'बाज़ार जीत लिया!', 540, 660, 120, INK2, maxw=860)
    brand_badge(c, 880, 300, 56)


def main(argv):
    mode = argv[1]
    od = os.path.join(HERE, 'stills'); os.makedirs(od, exist_ok=True)
    if mode == 'board':
        from PIL import Image
        frame(0).save(os.path.join(od, 'cover.png'), skia.kPNG)
        ims = [Image.open(os.path.join(od, 'cover.png')).convert('RGB').resize((270, 480))]
        for (a, b, fn) in CUTS:
            tt = a + min(b - a, 4.0) * 0.8
            frame(tt).save(os.path.join(od, '_b.png'), skia.kPNG); ims.append(Image.open(os.path.join(od, '_b.png')).convert('RGB').resize((270, 480)))
        sheet = Image.new('RGB', (270 * 6, 480 * 3), (20, 20, 20))
        for i, im in enumerate(ims): sheet.paste(im, ((i % 6) * 270, (i // 6) * 480))
        sheet.save(os.path.join(od, 'board.png')); return
    if mode == 'still':
        for v in argv[2:]: frame(float(v)).save(os.path.join(od, 'f_%06.2f.png' % float(v)), skia.kPNG)
        return
    if mode == 'nframes': print(int(round(DURATION * FPS))); return
    f0, f1, out = int(argv[2]), int(argv[3]), argv[4]
    cmd = ['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', '%dx%d' % (W, H), '-r', str(FPS),
           '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-preset', 'slow', '-b:v', '11M', '-maxrate', '14M', '-bufsize', '22M',
           '-profile:v', 'high', '-level', '4.2', '-threads', '2', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE); st = time.time()
    for f in range(f0, f1):
        p.stdin.write(frame(f / FPS).toarray().tobytes())
        if (f - f0) % 150 == 0: print('frame %d/%d %.1fs' % (f - f0, f1 - f0, time.time() - st), flush=True)
    p.stdin.close(); p.wait(); print('done', out, time.time() - st)


if __name__ == '__main__':
    main(sys.argv)
