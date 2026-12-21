"""Drawn hero objects for the Micromax doc: no photos needed. Glossy smartphones, a feature phone, batteries,
coin stacks, a factory conveyor with stamps, a truck on a village road, stacking 3G boxes, old notes,
donut charts, a shop front, a waving flag, bokeh light, and a perspective tilt for a subtle 3D feel."""
import math
import numpy as np
import skia
import doc_kit as K
from doc_kit import P, S, rrect, eo, eio, pr, cl, lerp, text, tw, chip, shadow, font, hx, WHITE, INK, GREY, DIM, GREEN, RED, YEL, BLUE, BLACK


def grad_paint(x0, y0, x1, y1, cols, pos=None):
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(x0, y0), skia.Point(x1, y1)], [skia.Color(*c) if len(c) == 4 else skia.Color(c[0], c[1], c[2], 255) for c in cols], pos))
    return p


def tilt(c, cx, cy, deg, d=1800.0):
    """perspective rotate-Y around (cx, cy): subtle 3D card feel"""
    a = math.radians(deg)
    m = skia.Matrix.MakeAll(math.cos(a), 0, 0, 0, 1, 0, math.sin(a) / d, 0, 1)
    c.translate(cx, cy); c.concat(m); c.translate(-cx, -cy)


# ---------------------------------------------------------------- light
_SPR = {}


def _sprite(r, col):
    key = (r, col)
    if key not in _SPR:
        s = skia.Surface(int(r * 4), int(r * 4)); cc = s.getCanvas()
        p = P(col, 1.0); p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, r * 0.6))
        cc.drawCircle(r * 2, r * 2, r, p); _SPR[key] = s.makeImageSnapshot()
    return _SPR[key]


_rng = np.random.default_rng(11)
BOKEH = [(_rng.uniform(0, 1), _rng.uniform(0, 1), _rng.uniform(10, 46), _rng.uniform(0.05, 0.22), _rng.uniform(4, 18), _rng.uniform(0, 6.28)) for _ in range(36)]


def bokeh(c, t, col=(255, 200, 120), a=1.0):
    for fx, fy, r, al, sp, ph in BOKEH:
        x = (fx * K.W + t * sp) % (K.W + 200) - 100; y = fy * K.H + 18 * math.sin(t * 0.4 + ph)
        im = _sprite(int(r), col); p = skia.Paint(); p.setAlphaf(al * a * (0.7 + 0.3 * math.sin(t * 0.9 + ph)))
        c.drawImage(im, x - r * 2, y - r * 2, skia.SamplingOptions(), p)


def light_sweep(c, x, y, w, h, t, period=4.0):
    """a soft glass reflection band sliding across a rect"""
    u = (t % period) / period
    xx = x - w * 0.6 + u * w * 2.2
    p = grad_paint(xx - 120, y, xx + 120, y + h, [(255, 255, 255, 0), (255, 255, 255, 46), (255, 255, 255, 0)])
    c.save(); c.clipRect(skia.Rect.MakeXYWH(x, y, w, h)); c.skew(-0.3, 0)
    c.drawRect(skia.Rect.MakeXYWH(xx - 120, y - 400, 240, h + 800), p); c.restore()


# ---------------------------------------------------------------- phones
def smartphone(c, cx, cy, h, t, screen=None, body=(28, 28, 32), rim=(70, 70, 78), tilt_deg=0.0, a=1.0, glow=None):
    w = h * 0.49; x, y = cx - w / 2, cy - h / 2; r = w * 0.16
    c.save()
    if tilt_deg: tilt(c, cx, cy, tilt_deg)
    if a < 1: c.saveLayerAlpha(None, int(255 * a))
    body_p = rrect(x, y, w, h, r)
    if glow:
        g = P(glow, 0.55); g.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 40)); c.drawPath(body_p, g)
    shadow(c, body_p, 30, 26, 0.6)
    c.drawPath(body_p, grad_paint(x, y, x + w, y + h, [rim, body, rim]))
    c.drawPath(rrect(x + 5, y + 5, w - 10, h - 10, r - 4), P(body))
    sx, sy, sw, sh = x + w * 0.06, y + w * 0.06, w * 0.88, h - w * 0.12
    scr = rrect(sx, sy, sw, sh, r * 0.75)
    c.drawPath(scr, P((8, 10, 14)))
    if screen:
        c.save(); c.clipPath(scr, doAntiAlias=True); screen(c, sx, sy, sw, sh); c.restore()
    c.drawPath(rrect(cx - w * 0.14, sy + 10, w * 0.28, w * 0.07, w * 0.035), P(BLACK))       # camera pill
    c.save(); c.clipPath(scr, doAntiAlias=True)
    c.drawPath(skia.Path.Polygon([skia.Point(sx, sy), skia.Point(sx + sw * 0.55, sy), skia.Point(sx, sy + sh * 0.45)], True), P(WHITE, 0.06))
    c.restore()
    light_sweep(c, sx, sy, sw, sh, t)
    if a < 1: c.restore()
    c.restore()
    return (sx, sy, sw, sh)


def feature_phone(c, cx, cy, h, t, battery=1.0, label='X1i', body=(30, 32, 38), accent=GREEN, a=1.0, tilt_deg=0.0):
    w = h * 0.42; x, y = cx - w / 2, cy - h / 2
    c.save()
    if tilt_deg: tilt(c, cx, cy, tilt_deg)
    if a < 1: c.saveLayerAlpha(None, int(255 * a))
    bp = rrect(x, y, w, h, w * 0.18)
    shadow(c, bp, 26, 22, 0.6)
    c.drawPath(bp, grad_paint(x, y, x + w, y, [(70, 72, 80), body, (70, 72, 80)]))
    sx, sy, sw, sh = x + w * 0.12, y + h * 0.09, w * 0.76, h * 0.36
    c.drawPath(rrect(sx, sy, sw, sh, 8), P((18, 40, 30)))
    text(c, label, sx + sw / 2, sy + sh * 0.28, 'b', sw * 0.12, (200, 255, 220))
    bx, by, bw, bh = sx + sw * 0.15, sy + sh * 0.42, sw * 0.64, sh * 0.34
    c.drawPath(rrect(bx, by, bw, bh, 6), S((200, 255, 220), 3)); c.drawRect(skia.Rect.MakeXYWH(bx + bw + 2, by + bh * 0.3, 6, bh * 0.4), P((200, 255, 220)))
    n = 5
    for i in range(n):
        if battery * n > i + 0.01:
            c.drawRect(skia.Rect.MakeXYWH(bx + 6 + i * (bw - 12) / n, by + 6, (bw - 12) / n - 5, bh - 12), P(accent))
    for r_ in range(4):
        for cc_ in range(3):
            kx = x + w * (0.2 + cc_ * 0.3); ky = y + h * (0.6 + r_ * 0.095)
            c.drawPath(rrect(kx - w * 0.11, ky - h * 0.03, w * 0.22, h * 0.06, 10), P((58, 60, 68)))
    light_sweep(c, x, y, w, h, t, 5.0)
    if a < 1: c.restore()
    c.restore()


def screen_text(lines, bg=(12, 14, 20)):
    """returns a screen painter drawing centered big lines: [(text, size_frac, colour, font)]"""
    def f(c, sx, sy, sw, sh):
        c.drawRect(skia.Rect.MakeXYWH(sx, sy, sw, sh), P(bg))
        tot = sum(sf for _, sf, _, _ in lines) * sh * 1.25; yy = sy + sh / 2 - tot / 2
        for s, sf, col, k in lines:
            sz = sf * sh; yy += sz * 1.05
            text(c, s, sx + sw / 2, yy, k, sz, col, maxw=sw * 0.88)
            yy += sz * 0.2
    return f


def signal(c, x, y, s, bars, col=WHITE, label=None, lcol=WHITE):
    for i in range(4):
        hh = s * (0.3 + i * 0.23)
        c.drawPath(rrect(x + i * s * 0.32, y - hh, s * 0.22, hh, 3), P(col if i < bars else (80, 80, 86)))
    if label: text(c, label, x + s * 1.45, y - s * 0.1, 'xb', s * 0.55, lcol, align='l')


# ---------------------------------------------------------------- battery
def battery(c, cx, cy, w, frac, col, label=None, t=0.0, a=1.0):
    h = w * 0.42; x, y = cx - w / 2, cy - h / 2
    c.drawPath(rrect(x, y, w, h, h * 0.22), S(WHITE, 9, a)); c.drawPath(rrect(x + w + 8, y + h * 0.3, w * 0.05, h * 0.4, 6), P(WHITE, a))
    fw = (w - 34) * cl(frac)
    if fw > 2:
        c.drawPath(rrect(x + 17, y + 17, fw, h - 34, h * 0.12), grad_paint(x, y, x, y + h, [col, tuple(int(v * 0.7) for v in col)]))
    if frac < 0.08 and int(t * 3) % 2 == 0:
        c.drawPath(rrect(x + 17, y + 17, max(fw, 14), h - 34, h * 0.12), P(RED, a))
    if label: text(c, label, cx, cy + h * 0.2, 'xb', h * 0.5, WHITE, a=a, glow=col)


# ---------------------------------------------------------------- coins
def coin(c, x, y, r, top=(255, 207, 77), side=(196, 142, 30)):
    c.drawOval(skia.Rect.MakeXYWH(x - r, y - r * 0.28 + 9, 2 * r, r * 0.56), P(side))
    c.drawRect(skia.Rect.MakeXYWH(x - r, y, 2 * r, 9), P(side))
    c.drawOval(skia.Rect.MakeXYWH(x - r, y - r * 0.28, 2 * r, r * 0.56), grad_paint(x - r, y, x + r, y, [(255, 230, 140), top, (230, 170, 40)]))
    c.drawOval(skia.Rect.MakeXYWH(x - r * 0.7, y - r * 0.2, 1.4 * r, r * 0.4), S((220, 160, 40), 3))


def coin_stack(c, x, base, n, r=70):
    for i in range(int(n)):
        coin(c, x + (2 if i % 2 else -2), base - i * 10, r)


# ---------------------------------------------------------------- conveyor + stamp
def conveyor(c, t, y, stamps, speed=160, cur=0, colour=YEL):
    """belt with phones moving right; each phone gets the current stamp label once it passes the press"""
    x0, x1 = 120, K.W - 120
    c.drawPath(rrect(x0, y + 70, x1 - x0, 34, 17), P((40, 40, 46)))
    for i in range(int((x1 - x0) / 60)):
        rx = x0 + 30 + ((i * 60 + t * speed) % (x1 - x0 - 60))
        c.drawCircle(rx, y + 87, 11, P((90, 90, 98)))
    press_x = K.W / 2
    ph = 26 * max(0.0, math.sin((t * speed / 260.0) * math.pi * 2)) ** 8
    c.drawRect(skia.Rect.MakeXYWH(press_x - 70, y - 300, 140, 120 + ph * 3), P((70, 70, 78)))
    c.drawRect(skia.Rect.MakeXYWH(press_x - 100, y - 180 + ph * 3, 200, 26), P(colour))
    for k in range(7):
        px = x0 + ((k * 260 + t * speed) % (x1 - x0 + 200)) - 100
        if px < x0 - 60 or px > x1 + 40: continue
        lab = stamps[min(cur, len(stamps) - 1)] if px > press_x else ''
        def scr(cc, sx, sy, sw, sh, lab=lab):
            cc.drawRect(skia.Rect.MakeXYWH(sx, sy, sw, sh), P((14, 16, 22)))
            if lab: text(cc, lab, sx + sw / 2, sy + sh * 0.55, 'xb', sw * 0.24, colour, maxw=sw * 0.92)
        smartphone(c, px, y - 10, 230, t, scr)


# ---------------------------------------------------------------- truck on a village road
def truck(c, x, y, s, t, battery_on=True):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawPath(rrect(-150, -80, 190, 80, 8), P((230, 120, 40)))                       # cargo bed
    c.drawPath(rrect(40, -110, 90, 110, 14), P((210, 70, 40)))                        # cab
    c.drawPath(rrect(62, -96, 52, 40, 8), P((160, 210, 255)))
    if battery_on:
        c.drawPath(rrect(-120, -140, 110, 60, 8), P((30, 30, 36))); c.drawRect(skia.Rect.MakeXYWH(-108, -152, 18, 12), P(RED)); c.drawRect(skia.Rect.MakeXYWH(-40, -152, 18, 12), P((60, 60, 70)))
        text(c, '12V', -65, -100, 'xb', 26, YEL)
    for wx in (-100, 85):
        c.drawCircle(wx, 4, 30, P((20, 20, 22))); c.drawCircle(wx, 4, 13, P((140, 140, 150)))
        a = t * 8
        c.drawLine(wx, 4, wx + 12 * math.cos(a), 4 + 12 * math.sin(a), S((60, 60, 66), 4))
    c.restore()


def hut(c, x, y, s, lit=False):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawRect(skia.Rect.MakeXYWH(-60, -60, 120, 60), P((190, 140, 90)))
    c.drawPath(skia.Path.Polygon([skia.Point(-80, -60), skia.Point(0, -120), skia.Point(80, -60)], True), P((140, 80, 40)))
    c.drawRect(skia.Rect.MakeXYWH(-15, -40, 30, 40), P((90, 60, 30)))
    if lit:
        g = P(YEL, 0.8); g.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 14)); c.drawRect(skia.Rect.MakeXYWH(25, -45, 24, 20), g)
        c.drawRect(skia.Rect.MakeXYWH(25, -45, 24, 20), P(YEL))
    else:
        c.drawRect(skia.Rect.MakeXYWH(25, -45, 24, 20), P((60, 50, 40)))
    c.restore()


# ---------------------------------------------------------------- boxes, notes, shop, flag
def box(c, x, y, w, label='3G', col=(196, 150, 96)):
    h = w * 0.72
    c.drawPath(rrect(x, y - h, w, h, 6), P(col)); c.drawRect(skia.Rect.MakeXYWH(x + w * 0.44, y - h, w * 0.12, h), P(tuple(int(v * 0.85) for v in col)))
    c.drawPath(rrect(x + w * 0.12, y - h * 0.62, w * 0.3, h * 0.3, 4), P(WHITE))
    text(c, label, x + w * 0.27, y - h * 0.4, 'xb', w * 0.14, RED)


def stack_boxes(c, t, t0, cx, base, cols=6, rows=4, w=150, label='3G'):
    n = cols * rows
    for i in range(n):
        k = pr(t, t0 + i * 0.12, 0.45)
        if k <= 0: continue
        r_, c_ = i // cols, i % cols
        x = cx - cols * w / 2 + c_ * w + (r_ % 2) * 8
        y = base - r_ * w * 0.72 - (1 - eo(k)) * 300
        box(c, x, y, w - 8, label)


def note(c, x, y, w, val, rot=0.0, col=(140, 160, 120), a=1.0):
    h = w * 0.45
    c.save(); c.translate(x, y); c.rotate(rot)
    if a < 1: c.saveLayerAlpha(None, int(255 * a))
    c.drawPath(rrect(-w / 2, -h / 2, w, h, 10), P(col)); c.drawPath(rrect(-w / 2 + 12, -h / 2 + 12, w - 24, h - 24, 6), S(tuple(int(v * 0.75) for v in col), 3))
    c.drawCircle(-w * 0.2, 0, h * 0.28, S(tuple(int(v * 0.7) for v in col), 4))
    text(c, val, w * 0.22, h * 0.15, 'xb', h * 0.42, (40, 50, 35))
    if a < 1: c.restore()
    c.restore()


def shop(c, cx, base, w, t, label='MOBILE SHOP', awning=(220, 60, 60)):
    h = w * 0.7; x = cx - w / 2; y = base - h
    c.drawRect(skia.Rect.MakeXYWH(x, y + h * 0.25, w, h * 0.75), P((60, 50, 70)))
    for i in range(8):
        c.drawRect(skia.Rect.MakeXYWH(x + i * w / 8, y + h * 0.18, w / 8, h * 0.12), P(awning if i % 2 == 0 else WHITE))
    c.drawPath(rrect(x + w * 0.1, y, w * 0.8, h * 0.17, 8), P(YEL)); text(c, label, cx, y + h * 0.12, 'xb', h * 0.08, INK, maxw=w * 0.75)
    c.drawRect(skia.Rect.MakeXYWH(x + w * 0.08, y + h * 0.4, w * 0.84, h * 0.55), P((25, 30, 40)))
    for i in range(5):
        def scr(cc, sx, sy, sw, sh, i=i):
            cc.drawRect(skia.Rect.MakeXYWH(sx, sy, sw, sh), P([(40, 120, 255), (255, 80, 80), (60, 200, 120), (250, 180, 40), (160, 90, 255)][i]))
        smartphone(c, x + w * (0.18 + i * 0.16), y + h * 0.68, h * 0.38, t, scr)


def flag_wave(c, x, y, w, h, t, a=1.0):
    cols = [(255, 153, 51), (255, 255, 255), (19, 136, 8)]
    n = 40
    for band in range(3):
        p = skia.Path()
        for i in range(n + 1):
            u = i / n; xx = x + u * w; yy = y + band * h / 3 + math.sin(u * 6 + t * 3) * 14 * u
            p.moveTo(xx, yy) if i == 0 else p.lineTo(xx, yy)
        for i in range(n, -1, -1):
            u = i / n; xx = x + u * w; yy = y + (band + 1) * h / 3 + math.sin(u * 6 + t * 3) * 14 * u
            p.lineTo(xx, yy)
        p.close(); c.drawPath(p, P(cols[band], a))
    u = 0.5; cy = y + h / 2 + math.sin(u * 6 + t * 3) * 14 * u
    c.drawCircle(x + w / 2, cy, h / 7, S((0, 0, 128), 4, a))


def donut(c, cx, cy, r, frac, col, back=(60, 60, 66), width=46, label=None, sub=None):
    rect = skia.Rect.MakeXYWH(cx - r, cy - r, 2 * r, 2 * r)
    c.drawArc(rect, 0, 360, False, S(back, width))
    if frac > 0: c.drawArc(rect, -90, 360 * frac, False, S(col, width))
    if label: text(c, label, cx, cy + r * 0.18, 'xb', r * 0.5, WHITE, glow=col)
    if sub: text(c, sub, cx, cy + r * 0.48, 'b', r * 0.13, GREY, track=3)


def crack(c, cx, cy, s, k):
    """screen crack lines growing from a point"""
    rng = np.random.default_rng(3)
    for i in range(9):
        ang = i * 0.7 + rng.uniform(-0.2, 0.2); L = s * rng.uniform(0.5, 1.0) * eo(k)
        x, y = cx, cy; p = skia.Path(); p.moveTo(x, y)
        for j in range(4):
            ang += rng.uniform(-0.4, 0.4); x += L / 4 * math.cos(ang); y += L / 4 * math.sin(ang); p.lineTo(x, y)
        c.drawPath(p, S(WHITE, 3, 0.85))


def trophy(c, x, y, s, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    g = P(YEL, 0.5 * a); g.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 20)); c.drawCircle(0, -40, 70, g)
    c.drawPath(skia.Path.Polygon([skia.Point(-50, -90), skia.Point(50, -90), skia.Point(35, -20), skia.Point(-35, -20)], True), P(YEL, a))
    c.drawRect(skia.Rect.MakeXYWH(-10, -20, 20, 30), P(YEL, a)); c.drawPath(rrect(-35, 10, 70, 16, 6), P(YEL, a))
    c.drawArc(skia.Rect.MakeXYWH(-75, -85, 40, 45), 90, 180, False, S(YEL, 8, a)); c.drawArc(skia.Rect.MakeXYWH(35, -85, 40, 45), -90, 180, False, S(YEL, 8, a))
    c.restore()
