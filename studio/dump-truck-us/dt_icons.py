"""Generic drawn icons + animated graphs for the dump-truck reel (no logos)."""
import sys
sys.path.insert(0, '/home/claude/studio/projects/three-things')
from icons_tt import *
from icons_tt import _st, _card

YEL_T = (255, 196, 40); DARKG = (60, 60, 72); GREY = (200, 200, 210)


def I_car(col=(70, 130, 230)):
    def d(c):
        p = skia.Path(); p.moveTo(-130, 30); p.lineTo(-120, -10); p.lineTo(-70, -20); p.lineTo(-40, -65); p.lineTo(50, -65); p.lineTo(85, -20)
        p.lineTo(125, -10); p.lineTo(135, 30); p.close(); _st(c, p, col)
        w = skia.Path(); w.moveTo(-30, -55); w.lineTo(0, -55); w.lineTo(0, -22); w.lineTo(-55, -22); w.close(); c.drawPath(w, P((200, 230, 250))); c.drawPath(w, S(INKC, 4))
        w2 = skia.Path(); w2.moveTo(12, -55); w2.lineTo(45, -55); w2.lineTo(70, -22); w2.lineTo(12, -22); w2.close(); c.drawPath(w2, P((200, 230, 250))); c.drawPath(w2, S(INKC, 4))
        for x in (-75, 80): c.drawCircle(x, 32, 30, P(DARKG)); c.drawCircle(x, 32, 30, S(INKC, 5)); c.drawCircle(x, 32, 12, P(GREY))
    return d


def I_truck():
    def d(c):
        # bed
        p = skia.Path(); p.moveTo(-150, -70); p.lineTo(40, -70); p.lineTo(60, 10); p.lineTo(-140, 10); p.close(); _st(c, p, YEL_T)
        for x in (-110, -60, -10): c.drawLine(x, -62, x + 4, 2, S((200, 150, 20), 5))
        # cab
        q = skia.Path(); q.moveTo(60, -40); q.lineTo(120, -40); q.lineTo(145, -5); q.lineTo(145, 30); q.lineTo(55, 30); q.close(); _st(c, q, YEL_T)
        c.drawRect(skia.Rect.MakeXYWH(78, -30, 40, 26), P((200, 230, 250))); c.drawRect(skia.Rect.MakeXYWH(78, -30, 40, 26), S(INKC, 4))
        c.drawRect(skia.Rect.MakeXYWH(-145, 10, 290, 22), P(DARKG)); c.drawRect(skia.Rect.MakeXYWH(-145, 10, 290, 22), S(INKC, 5))
        for x in (-100, -40, 100): c.drawCircle(x, 45, 32, P(DARKG)); c.drawCircle(x, 45, 32, S(INKC, 5)); c.drawCircle(x, 45, 12, P(GREY))
        # dirt load
        r = skia.Path(); r.moveTo(-140, -70); r.cubicTo(-110, -120, -40, -130, 0, -95); r.cubicTo(20, -115, 40, -95, 40, -70); r.close(); c.drawPath(r, P((150, 100, 60))); c.drawPath(r, S(INKC, 4))
    return d


def I_pump():
    def d(c):
        c.drawRRect(rr(-60, -100, 110, 200, 14), P(REDC)); c.drawRRect(rr(-60, -100, 110, 200, 14), S(INKC, 6))
        c.drawRRect(rr(-40, -78, 70, 50, 8), P(WHITE_)); c.drawRRect(rr(-40, -78, 70, 50, 8), S(INKC, 4))
        p = skia.Path(); p.moveTo(50, -60); p.cubicTo(100, -60, 95, 20, 85, 50); c.drawPath(p, S(INKC, 8)); c.drawRRect(rr(72, 40, 26, 40, 6), P(DARKG))
    return d


def I_wrench():
    def d(c):
        c.save(); c.rotate(-40); c.drawRRect(rr(-20, -40, 40, 170, 18), P(GREY)); c.drawRRect(rr(-20, -40, 40, 170, 18), S(INKC, 6))
        p = skia.Path(); p.addCircle(0, -70, 52); p.addRect(skia.Rect.MakeXYWH(-18, -130, 36, 55)); p.setFillType(skia.PathFillType.kEvenOdd)
        c.drawPath(p, P(GREY)); c.drawPath(p, S(INKC, 6)); c.restore()
    return d


def I_shield():
    def d(c):
        p = skia.Path(); p.moveTo(0, -110); p.lineTo(90, -75); p.cubicTo(90, 20, 50, 80, 0, 110); p.cubicTo(-50, 80, -90, 20, -90, -75); p.close(); _st(c, p, BLUE_)
        q = skia.Path(); q.moveTo(-40, 0); q.lineTo(-10, 35); q.lineTo(45, -35); c.drawPath(q, S(WHITE_, 16))
    return d


def I_tyre():
    def d(c):
        c.drawCircle(0, 0, 100, P(DARKG)); c.drawCircle(0, 0, 100, S(INKC, 7)); c.drawCircle(0, 0, 50, P(GREY)); c.drawCircle(0, 0, 50, S(INKC, 6))
        for k in range(12):
            a = k * math.pi / 6; c.drawLine(68 * math.cos(a), 68 * math.sin(a), 95 * math.cos(a), 95 * math.sin(a), S((90, 90, 100), 8))
    return d


def I_driver():
    def d(c):
        c.drawCircle(0, -45, 48, P((230, 180, 140))); c.drawCircle(0, -45, 48, S(INKC, 6))
        h = skia.Path(); h.moveTo(-52, -55); h.cubicTo(-50, -110, 50, -110, 52, -55); h.close(); c.drawPath(h, P(BLUE_)); c.drawPath(h, S(INKC, 5))
        c.drawRect(skia.Rect.MakeXYWH(-60, -62, 120, 12), P(BLUE_))
        b = skia.Path(); b.moveTo(-85, 110); b.cubicTo(-80, 20, 80, 20, 85, 110); b.close(); _st(c, b, (90, 150, 220))
    return d


def I_rain():
    def d(c):
        p = skia.Path(); p.addCircle(-45, -10, 50)
        for q in (skia.Path().addCircle(10, -40, 62), skia.Path().addCircle(65, -5, 45), skia.Path().addRRect(rr(-95, -10, 205, 50, 24))): p = skia.Op(p, q, skia.PathOp.kUnion_PathOp)
        c.drawPath(p, P(GREY)); c.drawPath(p, S(INKC, 6))
        for x in (-60, -10, 40, 90): c.drawLine(x, 60, x - 16, 105, S(BLUE_, 10))
    return d


def I_contract():
    def d(c):
        c.drawRRect(rr(-80, -105, 160, 210, 12), P(WHITE_)); c.drawRRect(rr(-80, -105, 160, 210, 12), S(INKC, 6))
        f = cond(34); c.drawString('CONTRACT', -f.measureText('CONTRACT') / 2, -65, f, P(INKC))
        for i in range(3): c.drawLine(-55, -30 + i * 24, 55, -30 + i * 24, S((190, 182, 200), 5))
        p = skia.Path(); p.moveTo(-50, 70); p.cubicTo(-30, 40, -10, 90, 10, 60); p.cubicTo(25, 40, 35, 80, 55, 60); c.drawPath(p, S(BLUE_, 6))
        c.drawCircle(60, 85, 22, P(GREEN_)); c.drawLine(50, 85, 58, 94, S(WHITE_, 6)); c.drawLine(58, 94, 72, 76, S(WHITE_, 6))
    return d


def I_mine():
    def d(c):
        p = skia.Path(); p.moveTo(-130, 80); p.lineTo(-40, -70); p.lineTo(0, -10); p.lineTo(50, -90); p.lineTo(130, 80); p.close(); _st(c, p, (170, 130, 90))
        c.drawLine(-60, 20, 40, -40, S(DARKG, 12)); q = skia.Path(); q.moveTo(20, -70); q.cubicTo(50, -60, 70, -30, 70, 0); c.drawPath(q, S(GREY, 14))
    return d


def I_stop():
    def d(c):
        p = skia.Path()
        for k in range(8):
            a = math.pi / 8 + k * math.pi / 4; (p.moveTo if k == 0 else p.lineTo)(100 * math.cos(a), 100 * math.sin(a))
        p.close(); _st(c, p, REDC); f = cond(62); c.drawString('STOP', -f.measureText('STOP') / 2, 22, f, P(WHITE_))
    return d


def I_hourglass():
    def d(c):
        p = skia.Path(); p.moveTo(-70, -100); p.lineTo(70, -100); p.lineTo(10, 0); p.lineTo(70, 100); p.lineTo(-70, 100); p.lineTo(-10, 0); p.close(); _st(c, p, (220, 236, 250))
        s = skia.Path(); s.moveTo(-40, 95); s.lineTo(40, 95); s.lineTo(0, 40); s.close(); c.drawPath(s, P(GOLDC))
        c.drawLine(-80, -100, 80, -100, S(INKC, 10)); c.drawLine(-80, 100, 80, 100, S(INKC, 10))
    return d


def _money(n):
    s = f'{n:,}'
    # Indian grouping
    x = str(n); last3 = x[-3:]; rest = x[:-3]
    parts = []
    while len(rest) > 2: parts.insert(0, rest[-2:]); rest = rest[:-2]
    if rest: parts.insert(0, rest)
    return '₹' + ','.join(parts + [last3]) if parts else '₹' + last3


# ---- animated graphs
def G_car_value(u):
    k = eo(cl(u / 0.3)); w, h = 760, 460
    def fn(c):
        _card(c, w, h, k)
        if k < 1: return
        x0, y0, x1, y1 = -300, 150, 320, -160
        c.drawLine(x0, y0, x1, y0, S(INKC, 6)); c.drawLine(x0, y0, x0, y1, S(INKC, 6))
        g = capf(28); c.drawString('YEARS →', x1 - g.measureText('YEARS →'), y0 + 46, g, P(INKC))
        c.save(); c.translate(x0 - 28, y1 + 170); c.rotate(-90); c.drawString('CAR VALUE', 0, 0, g, P(INKC)); c.restore()
        pts = [(x0 + (x1 - x0) * f, y1 + 20 + (y0 - y1 - 40) * (1 - (1 - f) ** 2.5)) for f in [i / 40 for i in range(41)]]
        n = int(cl((u - 0.3) / 1.6) * 40); p = skia.Path(); p.moveTo(*pts[0])
        for q in pts[1:n + 1]: p.lineTo(*q)
        c.drawPath(p, S(REDC, 12))
        if n >= 40:
            x, y = pts[-1]; c.drawCircle(x, y, 14, P(REDC)); gg = cond(44); c.drawString('-', x - 30, y - 30, gg, P(REDC))
    return fn


def G_revenue(u, times):
    """3,000 x 8 x 22 = 5,28,000 built up in sync: times = (t3, t8, t22, ttotal) relative to anim start"""
    k = eo(cl(u / 0.25)); w, h = 820, 560
    def fn(c):
        _card(c, w, h, k)
        if k < 1: return
        rows = [('₹3,000', 'PER TRIP', times[0]), ('× 8', 'TRIPS A DAY', times[1]), ('× 22', 'DAYS A MONTH', times[2])]
        f = cond(84); g = capf(30)
        for i, (big, small, tt) in enumerate(rows):
            if u < tt: continue
            a = eo(cl((u - tt) / 0.25)); y = -170 + i * 120
            c.save(); c.translate(0, (1 - a) * 30)
            c.drawString(big, -300, y + 30, f, P(INKC, a)); c.drawString(small, 40, y + 18, g, P((120, 110, 140), a)); c.restore()
        if u >= times[3]:
            a = eo(cl((u - times[3]) / 0.3)); c.drawLine(-320, 160, 320, 160, S(INKC, 6))
            ff = cond(110); s = '₹5,28,000'; c.drawString(s, -ff.measureText(s) / 2, 260, ff, P(GREEN_, a))
    return fn


def G_waterfall(u, times):
    """revenue bar, then each cost bites out of it, ending at what's left. times: driver, diesel, insurance, emi, left"""
    k = eo(cl(u / 0.25)); w, h = 860, 760
    REV = 528000; costs = [('DRIVER', 25000, times[0]), ('DIESEL +\nREPAIRS', 250000, times[1]), ('INSURANCE\nPERMITS', 50000, times[2]), ('EMI', 32000, times[3])]
    def fn(c):
        _card(c, w, h, k)
        if k < 1: return
        base, top = 280, -250; sc = (base - top) / REV; bw = 120; xs = [-330, -190, -50, 90, 230]
        c.drawLine(-380, base, 380, base, S(INKC, 6))
        g = capf(22); f = cond(36)
        # revenue bar
        c.drawRect(skia.Rect.MakeLTRB(xs[0], base - REV * sc, xs[0] + bw, base), P(GREEN_)); c.drawRect(skia.Rect.MakeLTRB(xs[0], base - REV * sc, xs[0] + bw, base), S(INKC, 4))
        c.drawString('EARNED', xs[0] + bw / 2 - g.measureText('EARNED') / 2, base + 34, g, P(INKC))
        lvl = REV
        for i, (nm, v, tt) in enumerate(costs):
            if u < tt: break
            a = eo(cl((u - tt) / 0.35)); x = xs[i + 1]; ytop = base - lvl * sc; hh = v * sc * a
            c.drawRect(skia.Rect.MakeLTRB(x, ytop, x + bw, ytop + hh), P(REDC)); c.drawRect(skia.Rect.MakeLTRB(x, ytop, x + bw, ytop + hh), S(INKC, 4))
            for j, ln in enumerate(nm.split('\n')): c.drawString(ln, x + bw / 2 - g.measureText(ln) / 2, base + 34 + j * 24, g, P(INKC))
            s = '-' + _money(v)[0] + _money(v)[1:]; c.drawString(s, x + bw / 2 - f.measureText(s) / 2, ytop - 12, f, P(REDC, a))
            lvl -= v * a
        if u >= times[4]:
            a = eo(cl((u - times[4]) / 0.4)); left = 171000
            yl = base - left * sc; c.drawLine(-380, yl, 380, yl, S(GOLDC, 6))
            ff = cond(56); s = 'LEFT: ₹1,71,000'; tw = ff.measureText(s); cx = 175
            c.drawRRect(rr(cx - tw / 2 - 18, 140, tw + 36, 78, 16), P(INKC, a)); c.drawString(s, cx - tw / 2, 198, ff, P(GOLDC, a))
    return fn


def G_inout(u, t_out):
    k = eo(cl(u / 0.25)); w, h = 820, 440
    def fn(c):
        _card(c, w, h, k)
        if k < 1: return
        f = cond(64); g = capf(30)
        # asset: arrow in
        c.drawString('ASSET', -330, -110, f, P(GREEN_)); c.drawString('MONEY IN, EVERY MONTH', -330, -60, g, P(INKC))
        p = skia.Path(); p.moveTo(320, -100); p.lineTo(150, -100); c.drawPath(p, S(GREEN_, 16)); a = skia.Path(); a.moveTo(130, -100); a.lineTo(170, -130); a.lineTo(170, -70); a.close(); c.drawPath(a, P(GREEN_))
        if u >= t_out:
            b = eo(cl((u - t_out) / 0.3))
            c.drawString('EXPENSE', -330, 90, f, P(REDC, b)); c.drawString('MONEY OUT, EVERY MONTH', -330, 140, g, P(INKC, b))
            q = skia.Path(); q.moveTo(150, 100); q.lineTo(300, 100); c.drawPath(q, S(REDC, 16)); r = skia.Path(); r.moveTo(320, 100); r.lineTo(280, 70); r.lineTo(280, 130); r.close(); c.drawPath(r, P(REDC))
    return fn


# ---------------- US (dollar) graphs ----------------
def G_revenue_us(u, times):
    k = eo(cl(u / 0.25)); w, h = 820, 560
    def fn(c):
        _card(c, w, h, k)
        if k < 1: return
        rows = [('$85', 'AN HOUR', times[0]), ('× 8', 'HOURS A DAY', times[1]), ('× 20', 'DAYS A MONTH', times[2])]
        f = cond(84); g = capf(30)
        for i, (big, small, tt) in enumerate(rows):
            if u < tt: continue
            a = eo(cl((u - tt) / 0.25)); y = -170 + i * 120
            c.save(); c.translate(0, (1 - a) * 30)
            c.drawString(big, -300, y + 30, f, P(INKC, a)); c.drawString(small, 40, y + 18, g, P((120, 110, 140), a)); c.restore()
        if u >= times[3]:
            a = eo(cl((u - times[3]) / 0.3)); c.drawLine(-320, 160, 320, 160, S(INKC, 6))
            ff = cond(110); s = '$13,600'; c.drawString(s, -ff.measureText(s) / 2, 260, ff, P(GREEN_, a))
            gg = capf(28); s2 = 'A MONTH'; c.drawString(s2, -gg.measureText(s2) / 2, 300, gg, P(INKC, a))
    return fn


def G_waterfall_us(u, times, t_twist, t_keep):
    k = eo(cl(u / 0.25)); w, h = 880, 780
    REV = 13600; costs = [('DIESEL', 2700, times[0]), ('DRIVER', 5000, times[1]), ('REPAIRS\n+ TIRES', 1400, times[2]), ('INSUR-\nANCE', 1000, times[3]), ('TRUCK\nPAYMENT', 1500, times[4])]
    def fn(c):
        _card(c, w, h, k)
        if k < 1: return
        base, top = 290, -250; sc = (base - top) / REV; bw = 108; xs = [-380, -255, -130, -5, 120, 245]
        c.drawLine(-410, base, 410, base, S(INKC, 6)); g = capf(20); f = cond(34)
        c.drawRect(skia.Rect.MakeLTRB(xs[0], base - REV * sc, xs[0] + bw, base), P(GREEN_)); c.drawRect(skia.Rect.MakeLTRB(xs[0], base - REV * sc, xs[0] + bw, base), S(INKC, 4))
        c.drawString('EARNED', xs[0] + bw / 2 - g.measureText('EARNED') / 2, base + 32, g, P(INKC))
        tw_ = eo(cl((u - t_twist) / 0.4)) if u >= t_twist else 0
        lvl = REV
        for i, (nm, v, tt) in enumerate(costs):
            if u < tt: break
            a = eo(cl((u - tt) / 0.35)); x = xs[i + 1]; ytop = base - lvl * sc; hh = v * sc * a
            col = REDC
            if nm == 'DRIVER' and tw_ > 0: col = tuple(int(REDC[j] + (GOLDC[j] - REDC[j]) * tw_) for j in range(3))
            c.drawRect(skia.Rect.MakeLTRB(x, ytop, x + bw, ytop + hh), P(col)); c.drawRect(skia.Rect.MakeLTRB(x, ytop, x + bw, ytop + hh), S(INKC, 4))
            nm2 = 'YOU\nDRIVE' if (nm == 'DRIVER' and tw_ > 0.5) else nm
            for j, ln in enumerate(nm2.split('\n')): c.drawString(ln, x + bw / 2 - g.measureText(ln) / 2, base + 32 + j * 22, g, P(INKC))
            s = ('+$' if (nm == 'DRIVER' and tw_ > 0.5) else '-$') + f'{v:,}'
            c.drawString(s, x + bw / 2 - f.measureText(s) / 2, ytop - 10, f, P(GREEN_ if (nm == 'DRIVER' and tw_ > 0.5) else REDC, a))
            lvl -= v * a
        if u >= times[5]:
            a = eo(cl((u - times[5]) / 0.4)); kp = eo(cl((u - t_keep) / 0.5)) if u >= t_keep else 0
            left = 2000 + 5000 * kp; yl = base - left * sc
            c.drawLine(-410, yl, 410, yl, S(GOLDC, 6))
            ff = cond(54); s = 'LEFT: $' + f'{int(round(left, -2)):,}' + '/MO'; tw = ff.measureText(s); cx = 215; yb = -330
            c.drawRRect(rr(cx - tw / 2 - 18, yb, tw + 36, 76, 16), P(INKC, a)); c.drawString(s, cx - tw / 2, yb + 56, ff, P(GOLDC, a))
    return fn
