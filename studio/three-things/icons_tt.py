"""Drawn icons + animated graphs for the 3-things reel (generic shapes, no logos)."""
from reel_props import *

INKC = (40, 24, 60); REDC = (232, 70, 60); GOLDC = (255, 206, 64); WHITE_ = (252, 250, 245); BLUE_ = (70, 130, 230); GREEN_ = (60, 170, 110)


def _st(c, p, fill, w=7):
    c.drawPath(p, P(fill)); c.drawPath(p, S(INKC, w))


def I_tooth():
    def d(c):
        p = skia.Path(); p.moveTo(-70, -60); p.cubicTo(-90, -120, -20, -120, 0, -95); p.cubicTo(20, -120, 90, -120, 70, -60)
        p.cubicTo(60, -10, 55, 30, 40, 90); p.cubicTo(30, 110, 15, 100, 12, 70); p.cubicTo(8, 30, -8, 30, -12, 70)
        p.cubicTo(-15, 100, -30, 110, -40, 90); p.cubicTo(-55, 30, -60, -10, -70, -60); p.close(); _st(c, p, WHITE_)
        for a, b in ((-95, -100), (95, -100)):
            c.drawLine(a * 0.9, b, a * 1.25, b - 30, S(REDC, 8)); c.drawLine(a * 0.9, b + 30, a * 1.3, b + 30, S(REDC, 8))
    return d


def I_back():
    def d(c):
        for i in range(5):
            y = -100 + i * 48; c.drawRRect(rr(-48, y, 96, 36, 14), P(WHITE_)); c.drawRRect(rr(-48, y, 96, 36, 14), S(INKC, 6))
        p = skia.Path(); p.moveTo(30, -60); p.lineTo(-10, 0); p.lineTo(25, 0); p.lineTo(-20, 70); p.lineTo(60, -10); p.lineTo(25, -10); p.lineTo(55, -60); p.close()
        c.drawPath(p, P(REDC)); c.drawPath(p, S(INKC, 4))
    return d


def I_doc(stamp='TAX', col=REDC):
    def d(c):
        c.drawRRect(rr(-80, -105, 160, 210, 12), P(WHITE_)); c.drawRRect(rr(-80, -105, 160, 210, 12), S(INKC, 6))
        for i in range(5): c.drawLine(-55, -70 + i * 26, 55 - (30 if i == 4 else 0), -70 + i * 26, S((190, 182, 200), 5))
        c.save(); c.rotate(-14); f = cond(66); w = f.measureText(stamp)
        c.drawRRect(rr(-w / 2 - 14, 20, w + 28, 74, 10), S(col, 7)); c.drawString(stamp, -w / 2, 82, f, P(col)); c.restore()
    return d


def I_grade():
    def d(c):
        c.drawRRect(rr(-80, -105, 160, 210, 12), P(WHITE_)); c.drawRRect(rr(-80, -105, 160, 210, 12), S(INKC, 6))
        for i in range(3): c.drawLine(-55, 40 + i * 24, 55, 40 + i * 24, S((190, 182, 200), 5))
        f = cond(150); c.drawString('F', -f.measureText('F') / 2, 20, f, P(REDC)); c.drawCircle(0, -30, 78, S(REDC, 6))
    return d


def I_clock(txt='10'):
    def d(c):
        c.drawCircle(0, 0, 100, P(WHITE_)); c.drawCircle(0, 0, 100, S(INKC, 8))
        for k in range(12):
            a = k * math.pi / 6; c.drawLine(82 * math.sin(a), -82 * math.cos(a), 92 * math.sin(a), -92 * math.cos(a), S(INKC, 5))
        p = skia.Path(); p.moveTo(0, 0); p.arcTo(skia.Rect.MakeXYWH(-80, -80, 160, 160), -90, 60, False); p.close(); c.drawPath(p, P(GOLDC))
        c.drawLine(0, 0, 0, -70, S(INKC, 8)); c.drawLine(0, 0, 45, 25, S(INKC, 8)); c.drawCircle(0, 0, 9, P(REDC))
        if txt: f = cond(44); c.drawString(txt + ' MIN', -f.measureText(txt + ' MIN') / 2, 150, f, P(INKC))
    return d


def I_bulb(cross=True):
    def d(c):
        c.drawCircle(0, -30, 78, P(GOLDC)); c.drawCircle(0, -30, 78, S(INKC, 7))
        c.drawRRect(rr(-38, 40, 76, 60, 10), P((190, 186, 200))); c.drawRRect(rr(-38, 40, 76, 60, 10), S(INKC, 6))
        c.drawLine(-30, 62, 30, 62, S(INKC, 5)); c.drawLine(-30, 80, 30, 80, S(INKC, 5))
        if cross: c.drawLine(-95, -115, 95, 85, S(REDC, 16)); c.drawLine(95, -115, -95, 85, S(REDC, 16))
    return d


def I_heart(col=REDC):
    def d(c):
        p = skia.Path(); p.moveTo(0, 90); p.cubicTo(-140, -10, -80, -130, 0, -55); p.cubicTo(80, -130, 140, -10, 0, 90); p.close(); _st(c, p, col)
    return d


def I_crown():
    def d(c):
        p = skia.Path(); p.moveTo(-100, 60); p.lineTo(-110, -60); p.lineTo(-50, -10); p.lineTo(0, -90); p.lineTo(50, -10); p.lineTo(110, -60); p.lineTo(100, 60); p.close(); _st(c, p, GOLDC)
        for x in (-110, 0, 110): c.drawCircle(x, -60 if x else -90, 14, P(REDC))
        c.drawRect(skia.Rect.MakeXYWH(-100, 60, 200, 30), P(GOLDC)); c.drawRect(skia.Rect.MakeXYWH(-100, 60, 200, 30), S(INKC, 6))
    return d


def I_camera():
    def d(c):
        c.drawRRect(rr(-110, -60, 220, 150, 22), P((60, 56, 80))); c.drawRRect(rr(-110, -60, 220, 150, 22), S(INKC, 6))
        c.drawRRect(rr(-40, -88, 80, 34, 8), P((60, 56, 80))); c.drawCircle(0, 15, 52, P(WHITE_)); c.drawCircle(0, 15, 52, S(INKC, 6)); c.drawCircle(0, 15, 28, P(BLUE_))
        c.drawCircle(78, -32, 10, P(GOLDC))
    return d


def I_palette():
    def d(c):
        p = skia.Path(); p.addOval(skia.Rect.MakeXYWH(-120, -90, 240, 180)); _st(c, p, (236, 214, 170))
        c.drawCircle(55, 35, 22, P((200, 180, 140))); c.drawCircle(55, 35, 22, S(INKC, 5))
        for (x, y, col) in ((-60, -35, REDC), (-10, -55, GOLDC), (45, -40, BLUE_), (-70, 25, GREEN_)): c.drawCircle(x, y, 22, P(col)); c.drawCircle(x, y, 22, S(INKC, 4))
    return d


def I_pill():
    def d(c):
        c.save(); c.rotate(-35); c.drawRRect(rr(-110, -42, 220, 84, 42), P(WHITE_)); c.drawRRect(rr(0, -42, 110, 84, 42), P(REDC))
        c.drawRect(skia.Rect.MakeXYWH(0, -42, 40, 84), P(REDC)); c.drawRRect(rr(-110, -42, 220, 84, 42), S(INKC, 7)); c.drawLine(0, -42, 0, 42, S(INKC, 6)); c.restore()
    return d


def I_ring():
    def d(c):
        c.drawCircle(0, 30, 80, S(GOLDC, 26)); c.drawCircle(0, 30, 93, S(INKC, 5)); c.drawCircle(0, 30, 67, S(INKC, 5))
        p = skia.Path(); p.moveTo(0, -55); p.lineTo(-40, -95); p.lineTo(-20, -125); p.lineTo(20, -125); p.lineTo(40, -95); p.close(); _st(c, p, (170, 220, 250), 5)
    return d


def I_coin(txt='50¢'):
    def d(c):
        c.drawCircle(0, 0, 90, P((200, 200, 205))); c.drawCircle(0, 0, 90, S(INKC, 7)); c.drawCircle(0, 0, 70, S((150, 150, 160), 4))
        f = cond(70); c.drawString(txt, -f.measureText(txt) / 2, 25, f, P(INKC))
    return d


# ---- animated graphs: fn(c, u) drawn at scene position, u = seconds since 'at'
def _card(c, w, h, k, bg=WHITE_):
    s = 0.85 + 0.15 * k; c.scale(s, s)
    c.drawRRect(rr(-w / 2 + 10, -h / 2 + 14, w, h, 28), P((0, 0, 0), 0.25 * k)); c.drawRRect(rr(-w / 2, -h / 2, w, h, 28), P(bg, k))


def G_pain_price(u):
    """line graph: price climbs as pain grows"""
    k = eo(cl(u / 0.3)); w, h = 760, 520
    def draw(c):
        _card(c, w, h, k)
        if k < 1: return
        x0, y0, x1, y1 = -300, 170, 320, -190
        c.drawLine(x0, y0, x1, y0, S(INKC, 6)); c.drawLine(x0, y0, x0, y1, S(INKC, 6))
        g = capf(30); c.drawString('PAIN →', x1 - g.measureText('PAIN →'), y0 + 50, g, P(INKC))
        c.save(); c.translate(x0 - 30, y1 + 150); c.rotate(-90); c.drawString('PRICE →', 0, 0, g, P(INKC)); c.restore()
        pts = [(x0 + (x1 - x0) * f, y0 - (y0 - y1) * (f ** 2.2)) for f in [i / 40 for i in range(41)]]
        n = int(cl((u - 0.3) / 1.4) * 40)
        p = skia.Path(); p.moveTo(*pts[0])
        for q in pts[1:n + 1]: p.lineTo(*q)
        c.drawPath(p, S(REDC, 12))
        for (f, lb) in ((0.15, 'HEADACHE'), (0.55, 'TOOTHACHE'), (0.95, 'SURGERY')):
            j = int(f * 40)
            if n >= j:
                x, y = pts[j]; c.drawCircle(x, y, 14, P(GOLDC)); c.drawCircle(x, y, 14, S(INKC, 4))
                gg = capf(26); c.drawString(lb, x - gg.measureText(lb) / 2 - (60 if f > 0.9 else 0), y - 26, gg, P(INKC))
    def fn(c): draw(c)
    return fn


def G_cents_vs_wedding(u):
    k = eo(cl(u / 0.3)); w, h = 760, 620
    def fn(c):
        _card(c, w, h, k)
        if k < 1: return
        base = 220
        c.drawLine(-320, base, 320, base, S(INKC, 6))
        # tiny bar
        c.drawRect(skia.Rect.MakeXYWH(-230, base - 6, 150, 6), P((150, 150, 160))); g = cond(56)
        c.drawString('50¢', -155 - g.measureText('50¢') / 2, base - 24, g, P(INKC))
        gg = capf(26); c.drawString('STREET VENDOR', -155 - gg.measureText('STREET VENDOR') / 2, base + 44, gg, P(INKC))
        # huge bar grows
        hh = 430 * eo(cl((u - 3.3) / 0.8))
        if hh > 0:
            c.drawRect(skia.Rect.MakeXYWH(80, base - hh, 150, hh), P(REDC)); c.drawRect(skia.Rect.MakeXYWH(80, base - hh, 150, hh), S(INKC, 5))
            if hh > 400: c.drawString('$50,000', 155 - g.measureText('$50,000') / 2, base - hh - 18, g, P(REDC))
            c.drawString('WEDDING', 155 - gg.measureText('WEDDING') / 2, base + 44, gg, P(INKC))
    return fn
