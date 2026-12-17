"""Hindi business case-study reel: the 50-paise shampoo sachet trick (Chik / CavinKare, 1983).
New look: 1980s Indian RISO print poster - cream paper, marigold/brick/teal inks, misregistered teal offset print,
halftone fills, light-wobble ink lines, Devanagari type shaped with raqm (Mukta / Baloo 2). Everything drawn in code;
no real logos or packaging trade dress; the founder (a living person) is never drawn - only named in the voice."""
import sys, os, math, json, time, subprocess
from kit_hi import *
import kit_hi as K

HERE = os.path.dirname(os.path.abspath(__file__))
WT = json.load(open(os.path.join(HERE, 'work', 'align.json')))
END = WT[-1][2] + 0.4
DURATION = END + 1.6


def T(word, n=1):
    """start time of the n-th script word that starts with `word`"""
    k = 0
    for w, a, b in WT:
        if w.strip('.,।?!"…').startswith(word):
            k += 1
            if k == n: return a
    raise KeyError(word)


# ---- subtitles: 2-4 words, marigold with ink outline, lower third ------------------------
def _chunks():
    out, cur = [], []
    for i, (w, a, b) in enumerate(WT):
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
            k = eback(pr(t, a - 0.05, 0.12), 2.2)
            c.save(); c.translate(W / 2, 1400); c.scale(0.85 + 0.15 * k, 0.85 + 0.15 * k)
            htext(c, s, 0, 0, 62, MARI, 'xb', 9, INK, maxw=820)
            c.restore(); return


# ==================================================================== props (generic, invented)
def bubbles(c, x, y, t, n=9, spread=120, salt=0):
    for i in range(n):
        ph_ = (t * 0.6 + i / n) % 1.0
        bx = x + math.sin(i * 2.3 + t) * spread * 0.6; by = y - ph_ * spread * 1.6
        r = 10 + 14 * ((i * 37) % 5) / 5
        c.drawCircle(bx, by, r * (1 - ph_ * 0.4), P((255, 255, 255), 0.75 * (1 - ph_)))
        c.drawCircle(bx, by, r * (1 - ph_ * 0.4), S(TEAL, 3, 0.8 * (1 - ph_)))


def soap(c, x, y, s=1.0, rot=0, salt=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    shape(c, rrect(-120, -60, 240, 120, 46), ROSE, 7, salt=salt)
    shape(c, rrect(-90, -36, 180, 72, 30), dk(ROSE, 0.9), 4, False, salt + 1)
    c.restore()


def bottle(c, x, y, s=1.0, rot=0, salt=0, col=TEAL, label='', tag=None):
    """generic tall shampoo bottle, no brand"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    shape(c, poly([(-70, -120), (-50, -170), (50, -170), (70, -120), (80, 160), (-80, 160)]), col, 7, salt=salt)
    shape(c, rect(-30, -230, 60, 62), MARI, 6, False, salt + 1)
    shape(c, rrect(-58, -40, 116, 120, 14), PAPER, 5, False, salt + 2)
    if label: htext(c, label, 0, 40, 40, INK, 'xb', maxw=100)
    c.drawLine(-40, -100, -46, 120, S((255, 255, 255), 8, 0.35))
    c.restore()
    if tag: price_tag(c, x + 110 * s, y - 120 * s, tag, 0.9 * s, salt + 5)


def sachet(c, x, y, s=1.0, rot=0, salt=0, empty=False, label='चिक', a=1.0):
    """small pillow pack, our own design (zigzag ends)"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    if a < 1: c.saveLayer(None, skia.Paint(Alphaf=a))
    zz = [(-70 + i * 14, -110 + (8 if i % 2 else 0)) for i in range(11)]
    body = poly(zz + [(70, -100), (70, 100)] + [(70 - i * 14, 110 - (8 if i % 2 else 0)) for i in range(11)] + [(-70, 100)])
    if empty:
        shape(c, body, (226, 214, 190), 5, True, salt, sh_col=(200, 190, 170))
        for i in range(3): line(c, -50 + i * 30, -60 + i * 40, 40 - i * 10, -40 + i * 50, 3, salt + 10 + i, (150, 140, 120))
    else:
        shape(c, body, MARI, 6, salt=salt)
        c.drawRect(skia.Rect.MakeXYWH(-70, -40, 140, 70), P(BRICK))
        if label: htext(c, label, 0, 26, 54, PAPER, 'disp', maxw=120)
        c.drawCircle(0, 64, 14, P(LEAF))
    if a < 1: c.restore()
    c.restore()


def price_tag(c, x, y, s_, sc=1.0, salt=0, col=MARI):
    c.save(); c.translate(x, y); c.rotate(8 * math.sin(K.TNOW[0] * 2.5 + salt)); c.scale(sc, sc)
    w_ = max(170, himg(s_, 'xb', 56)[1] + 70)
    shape(c, poly([(-w_ / 2 + 30, -50), (w_ / 2, -50), (w_ / 2, 50), (-w_ / 2 + 30, 50), (-w_ / 2, 0)]), col, 6, salt=salt)
    c.drawCircle(-w_ / 2 + 34, 0, 9, P(PAPER))
    htext(c, s_, 18, 22, 56, INK, 'xb', maxw=w_ - 60)
    c.restore()


def coin(c, x, y, r, t, salt=0, txt='50'):
    sq = abs(math.cos(t * 3))
    c.save(); c.translate(x, y); c.scale(max(0.08, sq), 1)
    shape(c, circ(0, 0, r), MARI, 8, salt=salt)
    shape(c, circ(0, 0, r * 0.78), dk(MARI, 0.92), 4, False, salt + 1)
    if sq > 0.35: htext(c, txt, 0, r * 0.28, r * 0.9, INK, 'disp')
    c.restore()


def villager(c, x, y, s=1.0, arms=0.0, salt=0, shirt=SKY, soapy=False, t=0.0, cross=False):
    """invented villager: angular, moustache, gamchha on shoulder"""
    c.save(); c.translate(x, y); c.scale(s, s * (1 + 0.012 * math.sin(K.TNOW[0] * 3)))
    shape(c, poly([(-80, 0), (80, 0), (96, 300), (-96, 300)]), shirt, 7, salt=salt)
    shape(c, poly([(30, 0), (70, 0), (40, 160), (10, 160)]), BRICK, 5, False, salt + 1)     # gamchha
    shape(c, poly([(-90, 300), (90, 300), (80, 420), (-80, 420)]), PAPER, 6, salt=salt + 2)    # dhoti
    if cross:
        shape(c, rrect(-110, 80, 220, 56, 24), shirt, 6, False, salt + 3)
    else:
        for side in (-1, 1):
            c.save(); c.translate(side * 82, 20); c.rotate(side * lerp(10, 150, arms))
            shape(c, poly([(-16, 0), (16, 0), (12, 170), (-12, 170)]), shirt, 6, False, salt + 4 + side)
            shape(c, circ(0, 180, 20), (196, 140, 96), 5, False, salt + 6 + side)
            c.restore()
    head = poly([(-50, -150), (46, -156), (58, -70), (28, -14), (-14, -4), (-50, -40)])
    shape(c, head, (196, 140, 96), 7, salt=salt + 8)
    shape(c, poly([(-56, -150), (52, -158), (40, -190), (-40, -186)]), INK, 5, False, salt + 9)   # hair
    if (K.TNOW[0] % 2.9) < 0.12:
        line(c, -24, -98, -8, -98, 5, salt + 10); line(c, 14, -100, 30, -100, 5, salt + 11)
    else:
        c.drawCircle(-16, -98, 7, P(INK)); c.drawCircle(22, -100, 7, P(INK))
    shape(c, poly([(-26, -56), (2, -66), (30, -56), (2, -50)]), INK, 3, False, salt + 12)            # moustache
    if soapy:
        for i in range(7):
            c.drawCircle(-50 + i * 17, -172 - 14 * math.sin(i * 1.7 + t * 4), 22, P((255, 255, 255)))
            c.drawCircle(-50 + i * 17, -172 - 14 * math.sin(i * 1.7 + t * 4), 22, S(TEAL, 3))
        bubbles(c, 0, -200, t, 6, 90, salt)
    c.restore()


def figure_back(c, x, y, s, salt):
    """the founder: back view silhouette only (never his face)"""
    c.save(); c.translate(x, y); c.scale(s, s)
    shape(c, poly([(-80, 0), (80, 0), (90, 330), (-90, 330)]), (240, 240, 236), 7, salt=salt)
    shape(c, poly([(-70, 330), (-10, 330), (-12, 470), (-60, 470)]), INK, 6, salt=salt + 1)
    shape(c, poly([(10, 330), (70, 330), (60, 470), (12, 470)]), INK, 6, salt=salt + 2)
    shape(c, oval(-56, -130, 112, 130), INK, 7, salt=salt + 3)
    shape(c, rect(70, 150, 90, 70), (130, 80, 50), 5, False, salt + 4)        # bag
    c.restore()


def shop(c, x, y, s, t, salt, strips=True):
    """kirana shop front with hanging sachet strips (generic)"""
    c.save(); c.translate(x, y); c.scale(s, s)
    shape(c, rect(-420, -420, 840, 760), (226, 160, 96), 8, salt=salt)
    shape(c, rect(-450, -500, 900, 110), BRICK, 8, False, salt + 1)
    htext(c, 'किराना स्टोर', 0, -420, 76, PAPER, 'disp')
    shape(c, rect(-380, -360, 760, 520), (90, 60, 50), 6, False, salt + 2)
    for i in range(5):
        shape(c, rect(-360 + i * 150, -40, 130, 26), (176, 120, 70), 4, False, salt + 3 + i)
        for j in range(3):
            shape(c, rrect(-350 + i * 150 + j * 40, -100, 34, 60, 6), [MARI, TEAL, ROSE, LEAF][(i + j) % 4], 3, False, salt + 20 + i * 3 + j)
    if strips:
        for i in range(6):
            sx = -330 + i * 130 + 6 * math.sin(t * 2 + i)
            for j in range(4): sachet(c, sx, -300 + j * 70, 0.36, 4 * math.sin(t * 2 + i), salt + 60 + i * 4 + j)
    shape(c, rect(-440, 160, 880, 180), (150, 96, 58), 8, False, salt + 90)
    c.restore()


def chess_knight(c, x, y, s, salt):
    c.save(); c.translate(x, y); c.scale(s, s)
    p = poly([(-60, 120), (60, 120), (50, 40), (70, -40), (40, -110), (-10, -130), (-70, -60), (-40, -40), (-20, -60), (-10, -20), (-50, 40)])
    shape(c, p, INK, 7, salt=salt, sh_col=BRICK)
    shape(c, rect(-90, 120, 180, 40), INK, 6, False, salt + 1, sh_col=BRICK)
    c.drawCircle(10, -80, 8, P(PAPER))
    c.restore()


def factory(c, x, y, s, salt, sweat=0.0, t=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    shape(c, poly([(-300, 200), (-300, -40), (-180, -120), (-180, -40), (-60, -120), (-60, -40), (60, -120), (60, -40), (300, -40), (300, 200)]), (180, 186, 196), 8, salt=salt)
    shape(c, rect(180, -260, 60, 220), (160, 166, 176), 7, False, salt + 1)
    for i in range(3):
        r = 30 + i * 18; c.drawCircle(210 + 20 * i, -290 - i * 50 - (t * 20 % 30), r, P((200, 200, 205), 0.8))
    htext(c, 'बड़ी कंपनी', 0, 120, 64, INK, 'xb')
    if sweat > 0:
        for i in range(3): shape(c, poly([(-200 + i * 60, -150), (-190 + i * 60, -120), (-210 + i * 60, -120)]), SKY, 3, False, salt + 5 + i, a=sweat)
    c.restore()


def stamp(c, s_, x, y, k, rot=-10, col=BRICK, sz=110):
    if k <= 0: return
    e = 1 + 0.8 * (1 - eo(k))
    img, wv, hv, base = himg(s_, 'disp', sz, col)
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(e, e)
    pth = rect(-wv / 2 - 22, -base - 6, wv + 44, hv + 8)
    c.drawPath(pth, inkp(9, 77, col=col)); htext(c, s_, 0, 0, sz, col, 'disp', a=cl(k * 2))
    c.restore()


def bg(c, col, t, rays=False, dots=True):
    c.drawRect(skia.Rect.MakeXYWH(0, 0, W, H), P(col))
    if rays:
        for i in range(16):
            a0 = i * 360 / 16 + t * 5
            p = skia.Path(); p.moveTo(W / 2, 900); p.arcTo(skia.Rect.MakeXYWH(W / 2 - 1500, 900 - 1500, 3000, 3000), a0, 360 / 32, False); p.close()
            c.drawPath(p, P((255, 255, 255), 0.16))
    if dots:
        c.drawRect(skia.Rect.MakeXYWH(0, 0, W, H), HALF_PAINT)


def ground(c, y, col):
    c.drawRect(skia.Rect.MakeXYWH(-60, y, W + 120, H - y + 60), P(col))
    c.drawLine(-60, y, W + 60, y, inkp(7, 901))


# ==================================================================== shots
SHOTS = []


def shot(start):
    def deco(fn): SHOTS.append((start, fn)); return fn
    return deco


@shot(lambda: 0.0)                       # 1 CU: soap bar lathering, 1983 stamp
def s1(c, t, u):
    bg(c, SKY, t)
    soap(c, 540, 860 + 10 * math.sin(t * 5), 1.6, -8 + 6 * math.sin(t * 4), 10)
    bubbles(c, 540, 760, t, 12, 220, 11)
    stamp(c, '1983', 540, 470, pr(t, 0.1, 0.35), -6, BRICK, 140)
    htext(c, 'तमिलनाडु का एक गाँव', 540, 600, 58, INK, 'xb', a=pr(t, T('तमिलनाडु'), 0.3))


@shot(lambda: T('लोग') - 0.1)            # 2 MS: villager washing hair with soap
def s2(c, t, u):
    bg(c, (250, 214, 150), t)
    ground(c, 1300, (196, 150, 100))
    shape(c, poly([(640, 1180), (860, 1180), (840, 1330), (660, 1330)]), TEAL, 7, salt=30)     # bucket
    villager(c, 420, 880, 1.25, arms=0.85, salt=20, soapy=True, t=t)
    soap(c, 760, 760 + 30 * math.sin(t * 6), 0.6, 20 * math.sin(t * 6), 31)


@shot(lambda: T('शैम्पू') - 0.1)        # 3 shampoo = rich people's thing
def s3(c, t, u):
    bg(c, INK, t, dots=False)
    for i in range(14):
        a_ = i * 0.45 + t; c.drawCircle(540 + 330 * math.cos(a_), 820 + 330 * math.sin(a_), 8, P(MARI, 0.7))
    shape(c, rect(330, 1080, 420, 110), BRICK, 7, salt=40)
    bottle(c, 540, 900 + 8 * math.sin(t * 2), 1.05, 0, 41, TEAL)
    htext(c, 'अमीरों की चीज़', 540, 1450 - 1450 + 500, 74, MARI, 'disp', a=pr(t, T('अमीरों'), 0.3))


@shot(lambda: T('तभी') - 0.1)            # 4 a man with Rs 15,000 (back view only)
def s4(c, t, u):
    bg(c, (236, 200, 120), t)
    ground(c, 1340, (200, 160, 110))
    figure_back(c, lerp(380, 520, eio(u)), 860, 1.05, 50)
    k = eback(pr(t, T('पंद्रह') - 0.1, 0.4))
    if k > 0:
        c.save(); c.translate(780, 640); c.scale(k, k)
        for i in range(4): shape(c, rect(-110 + i * 8, -60 - i * 12, 220, 110), (170, 200, 160), 5, False, 51 + i)
        htext(c, '₹15,000', 20, 30, 62, INK, 'xb', maxw=210)
        c.restore()
    htext(c, 'सी.के. रंगनाथन', 540, 470, 64, INK, 'disp', a=pr(t, T('सी.के'), 0.3))


@shot(lambda: T('बड़ी') - 0.1)            # 5 big companies sell bottles: Rs 40+
def s5(c, t, u):
    bg(c, (210, 214, 224), t)
    shape(c, rect(-40, 1040, W + 80, 60), INK, 6, False, 60)                                   # conveyor
    for i in range(6):
        x = (i * 240 + t * 120) % (W + 240) - 120
        bottle(c, x, 880, 0.75, 0, 61 + i * 7, [TEAL, ROSE, LEAF][i % 3])
    for i in range(10):
        c.drawCircle((i * 120 - t * 120) % (W + 60), 1070, 16, S(PAPER, 4))
    k = eback(pr(t, T('चालीस') - 0.1, 0.4))
    if k > 0: c.save(); c.translate(540, 520); c.scale(k, k); price_tag(c, 0, 0, '₹40+', 1.6, 66, BRICK); c.restore()


@shot(lambda: T('रंगनाथन', 2) - 0.1)     # 6 the thought: why a bottle?
def s6(c, t, u):
    bg(c, MARI, t, rays=True)
    bottle(c, 540, 980, 1.1, 6 * math.sin(t * 3), 70, TEAL)
    k = eback(pr(t, T('क्यों') - 0.15, 0.4))
    if k > 0:
        c.save(); c.translate(780, 560); c.scale(k, k)
        shape(c, circ(0, 0, 110), PAPER, 8, salt=71)
        htext(c, '?', 0, 55, 170, BRICK, 'disp')
        c.restore()
    htext(c, 'बोतल क्यों?', 400, 520, 80, INK, 'disp', a=pr(t, T('बोतल', 3), 0.3), maxw=440)


@shot(lambda: T('शैम्पू', 2) - 0.1)      # 7 pour into a small packet
def s7(c, t, u):
    bg(c, SKY, t)
    tilt = lerp(0, -110, eio(pr(t, T('शैम्पू', 2), 0.8)))
    bottle(c, 640, 620, 0.9, tilt, 80, TEAL)
    kf = pr(t, T('शैम्पू', 2) + 0.6, 0.8)
    if kf > 0:
        c.drawPath(poly([(530, 650), (556, 650), (548, 650 + 380 * kf), (538, 650 + 380 * kf)]), P(TEAL))
    sachet(c, 540, 1140, 1.3 + 0.12 * eo(kf), 0, 81, label='')
    htext(c, 'छोटा पैकेट', 540, 1450 - 1450 + 1340, 60, INK, 'xb', a=pr(t, T('छोटे'), 0.3))


@shot(lambda: T('बेचो') - 0.1)           # 8 only 50 paise
def s8(c, t, u):
    bg(c, BRICK, t, rays=True)
    coin(c, 540, 820, 230, t, 90)
    htext(c, 'सिर्फ़ 50 पैसे', 540, 520, 96, PAPER, 'disp', 6, INK, a=pr(t, T('पचास') - 0.1, 0.25))


@shot(lambda: T('नाम', 2) - 0.1)         # 9 named Chik (our lettering)
def s9(c, t, u):
    bg(c, (250, 226, 170), t, rays=True)
    k = eback(pr(t, T('चिक') - 0.2, 0.45))
    sachet(c, 540, 880, 2.4 * max(k, 0.01), 4 * math.sin(t * 2), 95)
    price_tag(c, 800, 600, '50 पैसे', 1.0, 96)


@shot(lambda: T('पर') - 0.1)             # 10 villagers: soap is fine
def s10(c, t, u):
    bg(c, (250, 214, 150), t)
    ground(c, 1300, (196, 150, 100))
    villager(c, 360, 900, 1.15, salt=100, cross=True, shirt=LEAF)
    villager(c, 760, 930, 1.0, salt=110, cross=True, shirt=ROSE)
    soap(c, 560, 1240, 0.7, 0, 120)
    k = eback(pr(t, T('हमें') - 0.15, 0.35))
    if k > 0:
        c.save(); c.translate(540, 470); c.scale(k, k)
        shape(c, poly([(-330, -100), (330, -100), (330, 80), (60, 80), (0, 160), (10, 80), (-330, 80)]), PAPER, 8, salt=121)
        htext(c, 'हमें तो साबुन ही ठीक है', 0, 15, 58, INK, 'xb', maxw=600)
        c.restore()


@shot(lambda: T('तो', 3) - 0.1)          # 11 "chaal chali" - a chess move
def s11(c, t, u):
    bg(c, PAPER, t)
    for i in range(6):
        for j in range(6):
            if (i + j) % 2: c.drawRect(skia.Rect.MakeXYWH(240 + i * 100, 640 + j * 100, 100, 100), P(TEAL, 0.85))
    c.drawRect(skia.Rect.MakeXYWH(240, 640, 600, 600), inkp(8, 130))
    k = eio(pr(t, T('चाल'), 0.5))
    chess_knight(c, lerp(390, 590, k), lerp(1090, 790, k) - 120 * math.sin(k * math.pi), 1.1, 131)
    htext(c, 'एक चाल', 540, 520, 100, BRICK, 'disp', a=pr(t, T('चाल'), 0.3))


@shot(lambda: T('पाँच') - 0.1)           # 12 5 empty = 1 free
def s12(c, t, u):
    bg(c, SKY, t)
    for i in range(5):
        k = eback(pr(t, T('पाँच') + i * 0.18, 0.3))
        if k > 0: sachet(c, 170 + i * 160, 700, 0.85 * k, -10 + i * 5, 140 + i * 3, empty=True)
    ka = pr(t, T('और', 2) - 0.1, 0.4)
    if ka > 0:
        line(c, 540, 880, 540, 880 + 180 * eo(ka), 12, 160, INK)
        shape(c, poly([(500, 1040), (580, 1040), (540, 1100)]), INK, 5, False, 161, a=ka)
    kb = eback(pr(t, T('चिक', 2) - 0.1, 0.4))
    if kb > 0: sachet(c, 540, 1240, 1.1 * kb, 0, 165)
    stamp(c, 'फ्री!', 790, 1200, pr(t, T('फ्री'), 0.2), -12, BRICK, 120)


@shot(lambda: T('अब') - 0.1)             # 13 people collect empty packets in the lanes
def s13(c, t, u):
    bg(c, (246, 222, 170), t)
    shape(c, poly([(0, 1350), (400, 700), (680, 700), (W, 1350)]), (210, 180, 140), 6, False, 170)
    for i in range(4):
        shape(c, rect(-40 if i < 2 else 820, 300 + i % 2 * 300, 300, 400), [ROSE, SKY, LEAF, MARI][i], 7, False, 171 + i)
    shape(c, poly([(420, 1120), (660, 1120), (630, 1300), (450, 1300)]), (176, 120, 70), 7, salt=180)   # basket
    for i in range(8):
        ph_ = ((t - T('अब')) * 0.8 + i / 8) % 1.0
        x0 = [120, 960][i % 2]; y0 = 900 + (i * 53) % 300
        x = lerp(x0, 540, ph_); y = lerp(y0, 1120, ph_) - 200 * math.sin(ph_ * math.pi)
        sachet(c, x, y, 0.4, ph_ * 360, 181 + i, empty=True)
    villager(c, 220, 1000, 0.55, arms=0.6, salt=200, shirt=SKY)
    villager(c, 860, 1010, 0.5, arms=0.6, salt=210, shirt=ROSE)


@shot(lambda: T('दुकानदार') - 0.1)       # 14 shopkeepers start asking for it
def s14(c, t, u):
    bg(c, SKY, t)
    shop(c, 540, 900, 0.95, t, 220)
    k = eback(pr(t, T('माँगने') - 0.2, 0.35))
    if k > 0:
        c.save(); c.translate(480, 350); c.scale(k, k)
        shape(c, rrect(-220, -70, 440, 120, 30), PAPER, 7, salt=230)
        htext(c, 'चिक दे दो!', 0, 20, 72, BRICK, 'disp')
        c.restore()


@shot(lambda: T('एक', 7) - 0.1)          # 15 ~10 lakh packets in a year
def s15(c, t, u):
    bg(c, MARI, t, rays=True)
    t0 = T('करीब'); n = int(1000000 * eo(pr(t, t0, 1.1)))
    s_ = '{:,}'.format(n)
    # indian grouping
    s_ = str(n); s_ = (s_[:-3][::-1].replace('', ',')[1:-1][::-1].replace(',,', ',') if False else s_)
    lakh = n / 100000
    if n > 0: htext(c, ('%.1f लाख पैकेट' % lakh).replace('.0 ', ' ') if n < 1000000 else '10 लाख पैकेट', 540, 520, 104, INK, 'disp', 7, PAPER)
    else: htext(c, 'एक साल में...', 540, 520, 96, INK, 'disp', 7, PAPER)
    htext(c, '1 साल . सिर्फ़ तमिलनाडु', 540, 620, 50, INK, 'xb')
    cnt = int(28 * eo(pr(t, T('एक', 7), 2.4)))
    for i in range(cnt):
        row = [0, 1, 1, 2, 2, 2, 3, 3, 3, 3, 4, 4, 4, 4, 4, 5, 5, 5, 5, 5, 5, 6, 6, 6, 6, 6, 6, 6][i]
        idx = i - [0, 1, 3, 6, 10, 15, 21][row]
        nr = row + 1
        x = 540 + (idx - (nr - 1) / 2) * 120; y = 740 + row * 88
        sachet(c, x, y, 0.55, (i * 37) % 20 - 10, 240 + i)


@shot(lambda: T('बाद') - 0.1)            # 16 big companies had to launch small packs
def s16(c, t, u):
    bg(c, (210, 214, 224), t)
    factory(c, 540, 760, 1.2, 260, sweat=pr(t, T('छोटे', 2), 0.3), t=t)
    k = eback(pr(t, T('छोटे', 2) - 0.1, 0.4))
    for i in range(3):
        if k > 0: sachet(c, 300 + i * 240, 1160, 0.7 * k, -6 + i * 6, 270 + i, label='')


@shot(lambda: T('सबक') - 0.1)            # 17 lesson: change the size, not the product
def s17(c, t, u):
    bg(c, INK, t, dots=False)
    k = eio(pr(t, T('साइज़') - 0.3, 0.8))
    bottle(c, 540, 860, lerp(1.1, 0.35, k), 0, 280, TEAL) if k < 0.98 else None
    if k > 0.3: sachet(c, 540, 900, lerp(0.4, 1.5, cl((k - 0.3) / 0.7)), 0, 281)
    htext(c, 'प्रोडक्ट मत बदलो', 540, 470, 76, PAPER, 'disp', a=pr(t, T('प्रोडक्ट'), 0.3))
    htext(c, 'साइज़ बदलो', 540, 1260, 110, MARI, 'disp', 6, INK, a=pr(t, T('साइज़'), 0.3))


@shot(lambda: T('ग्राहक') - 0.1)         # 18 customers come on their own - end card
def s18(c, t, u):
    bg(c, MARI, t, rays=True)
    shop(c, 540, 880, 0.62, t, 300, strips=True)
    for i in range(5):
        k = pr(t, T('ग्राहक') + i * 0.12, 0.6)
        x = lerp(-100 if i % 2 else W + 100, 240 + i * 150, eo(k))
        villager(c, x, 1150, 0.42, arms=0.3, salt=310 + i * 20, shirt=[SKY, ROSE, LEAF, TEAL, BRICK][i])
    htext(c, 'ग्राहक अपने आप आएगा', 540, 440, 70, INK, 'disp', 5, PAPER, a=pr(t, T('ग्राहक'), 0.3))


CUTS = []
_starts = [f() for f, _ in SHOTS]
for i, (f, fn) in enumerate(SHOTS):
    CUTS.append((_starts[i], _starts[i + 1] if i + 1 < len(SHOTS) else DURATION + 5, fn))

IMPACTS = [(T('1983'), 10), (T('चालीस'), 14), (T('क्यों'), 12), (T('पचास'), 18), (T('चिक'), 16), (T('चाल'), 12),
           (T('फ्री'), 22), (T('दस'), 18), (T('छोटे', 2), 14), (T('साइज़'), 16)]
_dr = np.random.default_rng(31)
DUST = [(_dr.uniform(80, W - 140), _dr.uniform(300, 1500), _dr.uniform(2, 5), _dr.uniform(0, 6.28)) for _ in range(18)]


def camera(c, i, u):
    m = i % 5; e = eio(u)
    c.translate(W / 2, 900)
    if m == 0: c.scale(1.0 + 0.07 * e, 1.0 + 0.07 * e)
    elif m == 1: c.scale(1.07, 1.07); c.translate(lerp(-30, 30, e), 0)
    elif m == 2: sc = 1.09 - 0.08 * e; c.scale(sc, sc)
    elif m == 3: c.scale(1.07, 1.07); c.translate(0, lerp(-30, 36, e))
    else: c.scale(1.05 + 0.03 * e, 1.05 + 0.03 * e); c.rotate(lerp(1.4, -1.4, e))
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
    bg(c, MARI, 0, rays=True)
    bottle(c, 290, 1060, 0.95, -8, 900, TEAL, tag='₹40+')
    sachet(c, 720, 1080, 1.55, 6, 901)
    coin(c, 500, 1250, 95, 0.0, 902)
    shape(c, rrect(90, 380, 900, 150, 26), INK, 7, salt=903, sh_col=BRICK)
    htext(c, '50 पैसे के पैकेट ने', 540, 485, 86, PAPER, 'disp', maxw=820)
    shape(c, rrect(150, 560, 780, 150, 26), BRICK, 7, salt=904, sh_col=INK)
    htext(c, 'बाज़ार हिला दिया', 540, 665, 92, PAPER, 'disp', maxw=720)
    htext(c, 'मार्केटिंग ट्रिक . केस स्टडी', 540, 790, 46, INK, 'xb')
    brand_badge(c, 880, 300, 56)


def frame(t):
    surf = skia.Surface(W, H); c = surf.getCanvas()
    if t < 0.1:
        cover(c); finish(c, 0); return surf.makeImageSnapshot()
    td = math.floor(t * 12) / 12.0
    K.SEED[0] = int(t * 12); K.TNOW[0] = td
    i = max(j for j, cut in enumerate(CUTS) if cut[0] <= t)
    a = CUTS[i][0]
    c.save()
    for ti, amp in IMPACTS:
        if 0 <= td - ti < 0.35:
            d = amp * (1 - (td - ti) / 0.35); c.translate(d * math.sin(td * 97), d * math.cos(td * 71))
    k = pr(td, a, 0.25)
    if i > 0 and k < 1:
        draw_shot(c, i - 1, a - 1 / 12)
        if i % 2:          # shop-shutter wipe from the top
            y0 = H * eo(k)
            c.save(); c.clipRect(skia.Rect.MakeXYWH(0, 0, W, y0)); draw_shot(c, i, td); c.restore()
            c.drawRect(skia.Rect.MakeXYWH(0, y0 - 40, W, 40), P(INK))
            for j in range(4): c.drawLine(0, y0 - 40 + j * 10, W, y0 - 40 + j * 10, S(TEAL, 2))
        else:              # torn-paper slide from the right
            x0 = W * (1 - eo(k))
            edge = poly([(x0 + (18 if j % 2 else -18), j * 80) for j in range(26)] + [(W + 50, H + 50), (W + 50, -50)])
            c.save(); c.clipPath(edge, doAntiAlias=True); c.translate(x0 * 0.3, 0); draw_shot(c, i, td); c.restore()
            c.drawPath(poly([(x0 + (18 if j % 2 else -18), j * 80) for j in range(26)], False), inkp(10, 556))
    else:
        draw_shot(c, i, td)
    for (x, y, r, p) in DUST:
        yy_ = (y - td * 18 + 40 * math.sin(td * 0.7 + p)) % 1300 + 260
        c.drawCircle(x + 14 * math.sin(td * 0.9 + p), yy_, r, P(INK, 0.18))
    c.restore()
    finish(c, t)
    subtitles(c, t)
    brand_badge(c, 880, 300, 56)
    return surf.makeImageSnapshot()


def main(argv):
    mode = argv[1]
    od = os.path.join(HERE, 'stills'); os.makedirs(od, exist_ok=True)
    if mode == 'board':
        from PIL import Image
        ims = [Image.open(os.path.join(od, 'cover.png'))] if False else []
        frame(0).save(os.path.join(od, 'cover.png'), skia.kPNG)
        ims.append(Image.open(os.path.join(od, 'cover.png')).convert('RGB').resize((270, 480)))
        for (a, b, fn) in CUTS:
            tt = a + min(b - a, 4.0) * 0.8
            frame(tt).save(os.path.join(od, '_b.png'), skia.kPNG); ims.append(Image.open(os.path.join(od, '_b.png')).convert('RGB').resize((270, 480)))
        sheet = Image.new('RGB', (270 * 7, 480 * 3), (20, 20, 20))
        for i, im in enumerate(ims): sheet.paste(im, ((i % 7) * 270, (i // 7) * 480))
        sheet.save(os.path.join(od, 'board.png')); return
    if mode == 'still':
        for v in argv[2:]: frame(float(v)).save(os.path.join(od, 'f_%06.2f.png' % float(v)), skia.kPNG)
        return
    if mode == 'check':
        for f in range(0, int(DURATION * FPS), 6): frame(f / FPS)
        print('overflow:', sorted(set(K.OVER))); return
    if mode == 'nframes': print(int(round(DURATION * FPS))); return
    f0, f1, out = int(argv[2]), int(argv[3]), argv[4]
    cmd = ['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', '%dx%d' % (W, H), '-r', str(FPS),
           '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-preset', 'slow', '-crf', '18',
           '-profile:v', 'high', '-level', '4.2', '-threads', '2', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE); st = time.time()
    for f in range(f0, f1):
        p.stdin.write(frame(f / FPS).toarray().tobytes())
        if (f - f0) % 150 == 0: print('frame %d/%d %.1fs' % (f - f0, f1 - f0, time.time() - st), flush=True)
    p.stdin.close(); p.wait(); print('done', out, time.time() - st)


if __name__ == '__main__':
    main(sys.argv)
