"""OopsMyBusiness Hinglish reel: "Rs 999 wala dhokha" (Bata pricing / left-digit trick).
Look (from the fnh-viral-shorts skill, Step 6): topic-colour SUNBURST per beat, 3D extruded two-tier headlines
(white line + key word on a colour block, hard shadow), colour = meaning (yellow point, red danger, green tip),
Kalam handwritten yellow notes with arrows, danger tape, evidence card with a highlighter sweep + SOURCE tag,
step chip with tick, word-pill Hinglish subtitles. Poppins (has the Rupee sign) + Kalam. Drawn props, no logos."""
import sys, os, math, json, time, subprocess
import numpy as np
import skia
sys.path.insert(0, '/home/claude/studio')
from doc_kit import brand_badge

HERE = os.path.dirname(os.path.abspath(__file__))
W, H, FPS = 1080, 1920, 30
FD = '/home/claude/studio/fonts/hindi/'
FONTS = {'xb': FD + 'Poppins-ExtraBold.ttf', 'b': FD + 'Poppins-Bold.ttf', 'sb': FD + 'Poppins-SemiBold.ttf', 'hand': FD + 'Kalam-Bold.ttf', 'blk': FD + 'ArchivoBlack-Regular.ttf'}
_TF, _FC = {}, {}


def font(k, s):
    key = (k, int(s * 4))
    if key not in _FC:
        if k not in _TF: _TF[k] = skia.Typeface.MakeFromFile(FONTS[k])
        f = skia.Font(_TF[k], s); f.setEdging(skia.Font.Edging.kAntiAlias); f.setSubpixel(True); _FC[key] = f
    return _FC[key]


def hx(s): return tuple(int(s[i:i + 2], 16) for i in (1, 3, 5))
INK = hx('#16121F'); WHITE = (255, 255, 255); CREAM = hx('#FFF6E4')
YEL, RED, TEAL, PURP, BLUE, ORNG, GRN, PINK = map(hx, ['#FFC928', '#F2413A', '#14B8A6', '#7C4DFF', '#2F7BFF', '#FF8A1F', '#22C55E', '#FF5FA2'])


def P(c, a=1.0):
    p = skia.Paint(AntiAlias=True); p.setColor(skia.Color4f(c[0] / 255, c[1] / 255, c[2] / 255, max(0, min(1, a)))); return p


def S(c, w, a=1.0):
    p = P(c, a); p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(w); p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join); return p


def cl(x, a=0.0, b=1.0): return max(a, min(b, x))
def eo(x): x = cl(x); return 1 - (1 - x) ** 3
def eio(x): x = cl(x); return x * x * (3 - 2 * x)
def eback(x, s=1.8): x = cl(x); return 1 + (s + 1) * (x - 1) ** 3 + s * (x - 1) ** 2
def pr(t, a, d): return cl((t - a) / d)
def lerp(a, b, k): return a + (b - a) * k
def dk(c, k=0.7): return tuple(int(v * k) for v in c)


def poly(pts, close=True):
    p = skia.Path(); p.moveTo(*pts[0]); [p.lineTo(*q) for q in pts[1:]]
    if close: p.close()
    return p


def rrect(x, y, w, h, r): p = skia.Path(); p.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r)); return p
def circ(x, y, r): p = skia.Path(); p.addCircle(x, y, r); return p


def blob(c, path, fill, sh=14, line=6):
    """bold flat shape: hard offset shadow + fill + ink outline"""
    c.save(); c.translate(sh * 0.6, sh); c.drawPath(path, P(INK)); c.restore()
    c.drawPath(path, P(fill)); c.drawPath(path, S(INK, line))


# ---- text --------------------------------------------------------------------------------
SAFE_L, SAFE_R = 70, W - 130


def fitsz(s, k, sz, maxw):
    w = font(k, sz).measureText(s)
    return sz * min(1.0, maxw / w) if w > 0 else sz


def text(c, s, x, y, k='xb', sz=80, col=INK, a=1.0, align='c', maxw=880):
    sz = fitsz(s, k, sz, maxw); f = font(k, sz); w = f.measureText(s)
    xx = x - w / 2 if align == 'c' else (x if align == 'l' else x - w)
    c.drawString(s, xx, y, f, P(col, a)); return w


def text3d(c, s, x, y, sz, col, depth=10, k='xb', maxw=880, a=1.0, out=INK):
    """extruded 3D headline with ink outline"""
    sz = fitsz(s, k, sz, maxw); f = font(k, sz); w = f.measureText(s); xx = x - w / 2
    blobt = skia.TextBlob.MakeFromString(s, f)
    for i in range(depth, 0, -1): c.drawTextBlob(blobt, xx + i * 0.6, y + i, P(out, a))
    c.drawTextBlob(blobt, xx, y, S(out, max(6, sz * 0.09), a))
    c.drawTextBlob(blobt, xx, y, P(col, a))
    return w


def headline(c, top, key, y, k1, k2, kcol=YEL, tcol=WHITE, sz=96):
    """two-tier: white line on top, key word on a colour block (block wipes in)"""
    if k1 > 0:
        c.save(); c.translate(W / 2, y); c.scale(lerp(0.6, 1, eback(k1)), lerp(0.6, 1, eback(k1)))
        text3d(c, top, 0, 0, sz * 0.62, tcol, 7, maxw=820, a=cl(k1 * 2)); c.restore()
    if k2 > 0:
        f = font('xb', fitsz(key, 'xb', sz, 800)); w = f.measureText(key); szk = fitsz(key, 'xb', sz, 800)
        c.save(); c.translate(W / 2, y + szk * 1.15); c.rotate(-2)
        bw = (w + 60) * eo(k2)
        r = rrect(-w / 2 - 30, -szk * 0.92, bw, szk * 1.18, 18)
        c.save(); c.translate(8, 12); c.drawPath(r, P(INK)); c.restore(); c.drawPath(r, P(kcol)); c.drawPath(r, S(INK, 6))
        if k2 > 0.35: text(c, key, 0, 0, 'xb', szk, INK if kcol in (YEL, WHITE, CREAM) else WHITE, a=cl((k2 - 0.35) * 3), maxw=4000)
        c.restore()


def note(c, s, x, y, k, rot=-6, sz=58, col=YEL, arrow=None):
    """Kalam handwritten note, optional curved arrow (dx, dy) that draws on"""
    if k <= 0: return
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(lerp(0.7, 1, eback(k)), lerp(0.7, 1, eback(k)))
    f = font('hand', sz); w = f.measureText(s)
    blobt = skia.TextBlob.MakeFromString(s, f)
    c.drawTextBlob(blobt, -w / 2 + 3, 4, P(INK, 0.8)); c.drawTextBlob(blobt, -w / 2, 0, S(INK, 7)); c.drawTextBlob(blobt, -w / 2, 0, P(col))
    c.restore()
    if arrow:
        dx, dy = arrow; ka = pr(k, 0.3, 0.7)
        if ka > 0:
            pth = skia.Path(); pth.moveTo(x, y + 20); pth.quadTo(x + dx * 0.2, y + dy * 0.7, x + dx, y + dy)
            m = skia.PathMeasure(pth, False); seg = skia.Path(); L = m.getLength(); m.getSegment(0, L * ka, seg, True)
            c.drawPath(seg, S(INK, 12)); c.drawPath(seg, S(col, 6))
            if ka >= 1:
                pos, tan = m.getPosTan(L); ang = math.atan2(tan.y(), tan.x())
                for s_ in (-1, 1):
                    ex, ey = pos.x() - 34 * math.cos(ang + s_ * 0.5), pos.y() - 34 * math.sin(ang + s_ * 0.5)
                    c.drawLine(pos.x(), pos.y(), ex, ey, S(INK, 12)); c.drawLine(pos.x(), pos.y(), ex, ey, S(col, 6))


# ---- backgrounds ----------------------------------------------------------------------------
def sunburst(c, col, t, cx=540, cy=900):
    c.drawRect(skia.Rect.MakeXYWH(0, 0, W, H), P(col))
    lite = tuple(min(255, int(v * 1.12 + 18)) for v in col)
    for i in range(18):
        a0 = i * 20 + t * 9
        p = skia.Path(); p.moveTo(cx, cy); p.arcTo(skia.Rect.MakeXYWH(cx - 1600, cy - 1600, 3200, 3200), a0, 10, False); p.close()
        c.drawPath(p, P(lite))
    rg = skia.Paint(AntiAlias=True)
    rg.setShader(skia.GradientShader.MakeRadial(skia.Point(cx, cy), 1100, [skia.Color4f(0, 0, 0, 0), skia.Color4f(0, 0, 0, 0.28)], [0.45, 1.0]))
    c.drawRect(skia.Rect.MakeXYWH(0, 0, W, H), rg)


def tape(c, y, t, rot=-8, txt='SALE  SALE  SALE  SALE  SALE  SALE'):
    c.save(); c.translate(540, y); c.rotate(rot)
    c.drawRect(skia.Rect.MakeXYWH(-800, -46, 1600, 92), P(YEL))
    for i in range(-20, 20):
        x = i * 70 - (t * 140) % 70
        c.drawPath(poly([(x, -46), (x + 30, -46), (x - 10, 46), (x - 40, 46)]), P(INK))
    c.drawRect(skia.Rect.MakeXYWH(-520, -30, 1040, 60), P(YEL))
    text(c, txt, 0, 18, 'blk', 44, INK, maxw=1000)
    c.restore()


# ---- props ----------------------------------------------------------------------------------
def price_tag(c, x, y, s_, sc, t, rot=None, col=WHITE, strike=0.0, salt=0):
    c.save(); c.translate(x, y)
    c.rotate(rot if rot is not None else 7 * math.sin(t * 2.6 + salt))
    c.scale(sc, sc)
    c.drawLine(-200, -10, -270, -120, S(INK, 6))
    tagp = poly([(-190, -90), (230, -90), (230, 90), (-190, 90), (-250, 0)])
    blob(c, tagp, col, 14, 7)
    c.drawCircle(-200, 0, 16, P(INK)); c.drawCircle(-200, 0, 9, P(col))
    text(c, s_, 30, 36, 'xb', 110, INK, maxw=380)
    if strike > 0: c.drawLine(-150, 40, -150 + 360 * eo(strike), -40, S(RED, 16))
    c.restore()


def shoe(c, x, y, sc, t, salt=0):
    c.save(); c.translate(x, y + 6 * math.sin(t * 3)); c.scale(sc, sc); c.rotate(-6)
    sole = poly([(-300, 80), (290, 80), (320, 40), (330, 120), (-300, 130), (-320, 100)])
    upper = poly([(-290, 80), (-260, -60), (-120, -110), (-40, -40), (60, -20), (200, 0), (300, 40), (290, 80)])
    blob(c, upper, BLUE, 16, 7)
    blob(c, sole, WHITE, 10, 7)
    for i in range(4): c.drawLine(-190 + i * 40, -70 + i * 14, -150 + i * 40, -40 + i * 14, S(WHITE, 9))
    c.drawPath(poly([(-40, -40), (60, -20), (40, 40), (-60, 20)]), P(YEL)); c.drawPath(poly([(-40, -40), (60, -20), (40, 40), (-60, 20)]), S(INK, 5))
    c.restore()


def brain(c, x, y, sc, t):
    c.save(); c.translate(x, y); c.scale(sc, sc)
    lobes = skia.Path()
    for (bx, by, r) in ((-110, -30, 120), (0, -80, 130), (110, -30, 120), (-60, 60, 110), (70, 60, 110)): lobes.addCircle(bx, by, r)
    lobes.setFillType(skia.PathFillType.kWinding)
    c.save(); c.translate(10, 16); c.drawPath(lobes, P(INK)); c.restore()
    c.drawPath(lobes, P(PINK)); c.drawPath(lobes, S(INK, 8))
    for (ax, ay) in ((-120, -40), (20, -90), (110, -10), (-50, 70)):
        c.drawArc(skia.Rect.MakeXYWH(ax - 50, ay - 30, 100, 60), 200, 140, False, S(dk(PINK, 0.75), 8))
    for ex in (-60, 60):                     # eyes looking left->right
        c.drawCircle(ex, 20, 34, P(WHITE)); c.drawCircle(ex, 20, 34, S(INK, 6))
        c.drawCircle(ex + 16 * math.sin(t * 2), 24, 14, P(INK))
    c.restore()


def villain9(c, x, y, sc, t, k):
    """the sly '9': moustache, raised brow, twirling"""
    if k <= 0: return
    c.save(); c.translate(x, y); c.scale(sc * eback(k), sc * eback(k)); c.rotate(6 * math.sin(t * 3))
    f = font('xb', 620); w = f.measureText('9'); b = skia.TextBlob.MakeFromString('9', f)
    for i in range(16, 0, -1): c.drawTextBlob(b, -w / 2 + i * 0.6, 220 + i, P(INK))
    c.drawTextBlob(b, -w / 2, 220, S(INK, 26)); c.drawTextBlob(b, -w / 2, 220, P(RED))
    for ex in (-60, 50):
        c.drawCircle(ex, -150, 30, P(WHITE)); c.drawCircle(ex, -150, 30, S(INK, 6)); c.drawCircle(ex + 10, -146, 12, P(INK))
    c.drawLine(-100, -210, -30, -192, S(INK, 12)); c.drawLine(20, -196, 90, -222, S(INK, 12))
    m = skia.Path(); m.moveTo(-90, -80); m.quadTo(-40, -110, 0, -88); m.quadTo(40, -110, 90, -80); m.quadTo(40, -96, 0, -78); m.quadTo(-40, -96, -90, -80)
    c.drawPath(m, P(INK))
    c.restore()


def coin(c, x, y, r, txt, t):
    sq = 0.45 + 0.55 * abs(math.cos(t * 1.6))
    c.save(); c.translate(x, y); c.scale(max(0.1, sq), 1)
    blob(c, circ(0, 0, r), YEL, 10, 7); c.drawCircle(0, 0, r * 0.78, S(dk(YEL, 0.8), 5))
    if sq > 0.4: text(c, txt, 0, r * 0.3, 'xb', r * 0.8, INK)
    c.restore()


def note_money(c, x, y, sc, txt, rot=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(sc, sc)
    blob(c, rrect(-200, -100, 400, 200, 14), (150, 220, 150), 12, 6)
    c.drawCircle(0, 0, 60, S(dk((150, 220, 150), 0.7), 6))
    text(c, txt, 0, 26, 'xb', 80, INK, maxw=330)
    c.restore()


def phone(c, x, y, sc, t, k_share):
    c.save(); c.translate(x, y); c.scale(sc, sc); c.rotate(-5)
    blob(c, rrect(-200, -380, 400, 760, 50), INK, 16, 6)
    c.drawPath(rrect(-176, -340, 352, 660, 30), P(CREAM))
    for i in range(3):
        c.drawPath(rrect(-150 if i % 2 == 0 else -100, -300 + i * 120, 290, 80, 30), P(BLUE if i % 2 else (230, 230, 236)))
    text(c, '999 dekh ke', -5, -248, 'sb', 30, INK)
    text(c, 'pagal? haha', 45, -128, 'sb', 30, WHITE)
    if k_share > 0:
        c.save(); c.translate(0, 180); c.scale(eback(k_share), eback(k_share))
        blob(c, rrect(-140, -60, 280, 110, 55), GRN, 8, 5); text(c, 'SHARE', 0, 18, 'xb', 50, WHITE)
        c.restore()
    c.restore()


# ---- timing -----------------------------------------------------------------------------------
WT = json.load(open(os.path.join(HERE, 'work', 'align.json')))
ROM = [l.split('|')[1] for l in open(os.path.join(HERE, 'work', 'pairs.txt'), encoding='utf-8').read().strip().split('\n')]
assert len(ROM) == len(WT)
END = WT[-1][2] + 0.4
DURATION = END + 1.2


def T(dev, n=1):
    k = 0
    for w, a, b in WT:
        if w.strip('.,।?!"…:').startswith(dev):
            k += 1
            if k == n: return a
    raise KeyError(dev)


KEY = ('9', '₹', 'BATA', 'PRICING', 'discount', 'chaalak', 'double', 'round', '900', 'khel', 'sasta', 'Comment', 'bhejo', '99')


def _chunks():
    out, cur = [], []
    for i, (w, a, b) in enumerate(WT):
        r = ROM[i]
        if r: cur.append((r, a, b))
        if cur and (len(cur) >= 4 or (r and r[-1] in '.,?!:"')):
            out.append(cur); cur = []
    if cur: out.append(cur)
    res = []
    for i, ch in enumerate(out):
        a = ch[0][1]; nb = out[i + 1][0][1] if i + 1 < len(out) else ch[-1][2] + 0.5
        res.append(([x[0] for x in ch], [x[1] for x in ch], a, min(nb, ch[-1][2] + 0.6)))
    return res


SUBS = _chunks()


def subtitles(c, t):
    for words, starts, a, b in SUBS:
        if a - 0.05 <= t < b:
            f = font('xb', 54); gap = 18
            ws = [f.measureText(w) for w in words]; tot = sum(ws) + gap * (len(ws) - 1)
            sc = min(1.0, 840 / tot)
            c.save(); c.translate(W / 2, 1440); c.scale(sc, sc)
            k = eback(pr(t, a - 0.05, 0.14), 2)
            c.scale(0.9 + 0.1 * k, 0.9 + 0.1 * k)
            r = rrect(-tot / 2 - 30, -60, tot + 60, 84, 42)
            c.drawPath(r, P(INK, 0.92))
            x = -tot / 2
            for w, st, ww in zip(words, starts, ws):
                key = any(q in w for q in KEY)
                on = t >= st - 0.05
                if key and on:
                    c.drawPath(rrect(x - 8, -52, ww + 16, 68, 14), P(YEL))
                c.drawString(w, x, 0, f, P(INK if (key and on) else WHITE, 1.0 if on else 0.55))
                x += ww + gap
            c.restore(); return



# ==================================================================== v2 MOTION LAYER
# fnh-viral-shorts Step 6 motion rules: easeOut entrances 200-500 ms, faster exits, stagger 40-80 ms, small
# overshoot, 3D only at peaks, picture changes every 1-3 s, black slides between ideas, everything keeps moving.
def spring(x, f=2.2, d=5.0):
    x = cl(x)
    return 1.0 if x >= 1 else 1 - math.exp(-d * x) * math.cos(f * math.pi * x)


def bounce(x):
    x = cl(x); n, d = 7.5625, 2.75
    if x < 1 / d: return n * x * x
    if x < 2 / d: x -= 1.5 / d; return n * x * x + 0.75
    if x < 2.5 / d: x -= 2.25 / d; return n * x * x + 0.9375
    x -= 2.625 / d; return n * x * x + 0.984375


def swing(t, t0, amp, f=9.0, d=3.2):
    if t < t0: return 0.0
    return amp * math.exp(-d * (t - t0)) * math.sin(f * (t - t0))


def kin3d(c, s, x, y, sz, col, t, t0, depth=10, k='xb', maxw=880, stag=0.05, dur=0.3, out=INK, a=1.0):
    """3D extruded text, letters drop in one by one with a springy overshoot"""
    sz = fitsz(s, k, sz, maxw); f = font(k, sz); w = f.measureText(s); xx = x - w / 2
    items = []
    for i, ch in enumerate(s):
        ki = pr(t, t0 + i * stag, dur)
        if ki <= 0 or ch == ' ': continue
        cw = f.measureText(ch); cx = xx + f.measureText(s[:i]) + cw / 2
        items.append((ch, cx, cw, ki))
    for pass_ in (0, 1):
        for ch, cx, cw, ki in items:
            e = spring(ki); b = skia.TextBlob.MakeFromString(ch, f)
            c.save(); c.translate(cx, y - (1 - eo(ki)) * sz * 0.7); c.rotate((1 - eo(ki)) * -18); c.scale(e, e)
            if pass_ == 0:
                for d in range(depth, 0, -1): c.drawTextBlob(b, -cw / 2 + d * 0.6, d, P(out, a))
                c.drawTextBlob(b, -cw / 2, 0, S(out, max(6, sz * 0.09), a))
            else:
                c.drawTextBlob(b, -cw / 2, 0, P(col, a))
            c.restore()
    return w


def kin_flat(c, s, x, y, sz, col, t, t0, k='xb', maxw=800, stag=0.04, dur=0.22):
    sz = fitsz(s, k, sz, maxw); f = font(k, sz); w = f.measureText(s); xx = x - w / 2
    for i, ch in enumerate(s):
        ki = pr(t, t0 + i * stag, dur)
        if ki <= 0 or ch == ' ': continue
        cw = f.measureText(ch); e = spring(ki)
        c.save(); c.translate(xx + f.measureText(s[:i]) + cw / 2, y + (1 - eo(ki)) * 40); c.scale(e, e)
        c.drawString(ch, -cw / 2, 0, f, P(col, cl(ki * 3))); c.restore()


def headline(c, t, top, key, y, t1, t2, kcol=YEL, tcol=WHITE, sz=96):
    """two-tier: kinetic 3D top line, key word block springs open, then its letters pop"""
    if t >= t1: kin3d(c, top, W / 2, y, sz * 0.62, tcol, t, t1, 7, maxw=820, stag=0.035, dur=0.25)
    k2 = pr(t, t2, 0.32)
    if k2 > 0:
        szk = fitsz(key, 'xb', sz, 800); f = font('xb', szk); w = f.measureText(key)
        c.save(); c.translate(W / 2, y + szk * 1.15); c.rotate(-2 + swing(t, t2 + 0.2, 3, 12, 5))
        e = spring(k2)
        c.scale(e, 1)
        r = rrect(-w / 2 - 30, -szk * 0.92, w + 60, szk * 1.18, 18)
        c.save(); c.translate(8, 12); c.drawPath(r, P(INK)); c.restore(); c.drawPath(r, P(kcol)); c.drawPath(r, S(INK, 6))
        c.restore()
        c.save(); c.translate(W / 2, y + szk * 1.15); c.rotate(-2 + swing(t, t2 + 0.2, 3, 12, 5))
        kin_flat(c, key, 0, 0, szk, INK if kcol in (YEL, WHITE, CREAM) else WHITE, t, t2 + 0.12, maxw=4000, stag=0.03)
        c.restore()


def note(c, s, x, y, k, rot=-6, sz=58, col=YEL, arrow=None):
    """Kalam handwritten note that WRITES ON left to right, then sways; optional arrow draws on"""
    if k <= 0: return
    kw = cl(k * 1.6)
    c.save(); c.translate(x, y); c.rotate(rot + 1.5 * math.sin(time_now[0] * 2.4 + x * 0.01))
    f = font('hand', sz); w = f.measureText(s)
    c.save(); c.clipRect(skia.Rect.MakeXYWH(-w / 2 - 30, -sz * 1.2, (w + 60) * eio(kw), sz * 1.8))
    blobt = skia.TextBlob.MakeFromString(s, f)
    c.drawTextBlob(blobt, -w / 2 + 3, 4, P(INK, 0.8)); c.drawTextBlob(blobt, -w / 2, 0, S(INK, 7)); c.drawTextBlob(blobt, -w / 2, 0, P(col))
    c.restore()
    if kw < 1:                                           # pen nib following the writing
        px = -w / 2 + w * eio(kw); c.drawCircle(px, -sz * 0.2 + 6 * math.sin(kw * 40), 9, P(INK))
    c.restore()
    if arrow:
        dx, dy = arrow; ka = pr(k, 0.45, 0.55)
        if ka > 0:
            pth = skia.Path(); pth.moveTo(x, y + 20); pth.quadTo(x + dx * 0.2, y + dy * 0.7, x + dx, y + dy)
            m = skia.PathMeasure(pth, False); seg = skia.Path(); L = m.getLength(); m.getSegment(0, L * eo(ka), seg, True)
            c.drawPath(seg, S(INK, 12)); c.drawPath(seg, S(col, 6))
            if ka >= 1:
                pos, tan = m.getPosTan(L); ang = math.atan2(tan.y(), tan.x())
                for s_ in (-1, 1):
                    ex, ey = pos.x() - 34 * math.cos(ang + s_ * 0.5), pos.y() - 34 * math.sin(ang + s_ * 0.5)
                    c.drawLine(pos.x(), pos.y(), ex, ey, S(INK, 12)); c.drawLine(pos.x(), pos.y(), ex, ey, S(col, 6))


time_now = [0.0]


def subtitles(c, t):
    for words, starts, a, b in SUBS:
        if a - 0.05 <= t < b:
            f = font('xb', 54); gap = 18
            ws = [f.measureText(w) for w in words]; tot = sum(ws) + gap * (len(ws) - 1)
            sc = min(1.0, 840 / tot)
            c.save(); c.translate(W / 2, 1440); c.scale(sc, sc)
            k = spring(pr(t, a - 0.05, 0.22))
            c.scale(0.85 + 0.15 * k, 0.85 + 0.15 * k)
            r = rrect(-tot / 2 - 30, -60, tot + 60, 84, 42)
            c.drawPath(r, P(INK, 0.92))
            x = -tot / 2
            for w, st, ww in zip(words, starts, ws):
                key = any(q in w for q in KEY)
                on = t >= st - 0.05
                bump = 1 + 0.22 * math.sin(math.pi * pr(t, st - 0.05, 0.16))      # each word pops as it is spoken
                c.save(); c.translate(x + ww / 2, -18); c.scale(bump, bump); c.translate(-(x + ww / 2), 18)
                if key and on:
                    c.drawPath(rrect(x - 8, -52, ww + 16, 68, 14), P(YEL))
                c.drawString(w, x, 0, f, P(INK if (key and on) else WHITE, 1.0 if on else 0.5))
                c.restore()
                x += ww + gap
            c.restore(); return


# ---- background life: drifting confetti on a parallax layer --------------------------------------
_rng = np.random.default_rng(7)
CONF = [(_rng.uniform(0, W), _rng.uniform(0, H), _rng.uniform(10, 26), _rng.integers(0, 4), _rng.uniform(20, 70), _rng.uniform(0, 360), _rng.uniform(-90, 90))
        for _ in range(30)]


def confetti(c, t, alpha=0.5):
    for x0, y0, s, kind, sp, r0, rs in CONF:
        y = (y0 - t * sp) % (H + 80) - 40; x = x0 + 24 * math.sin(t * 0.8 + y0)
        c.save(); c.translate(x, y); c.rotate(r0 + rs * t)
        if kind == 0: c.drawCircle(0, 0, s * 0.5, P(WHITE, alpha))
        elif kind == 1: c.drawPath(poly([(0, -s * 0.6), (s * 0.55, s * 0.4), (-s * 0.55, s * 0.4)]), P(WHITE, alpha))
        elif kind == 2:
            c.drawLine(-s * 0.5, 0, s * 0.5, 0, S(WHITE, 5, alpha)); c.drawLine(0, -s * 0.5, 0, s * 0.5, S(WHITE, 5, alpha))
        else:
            p = skia.Path(); p.moveTo(-s, 0); p.cubicTo(-s * 0.5, -s * 0.6, 0, s * 0.6, s * 0.5, 0); c.drawPath(p, S(WHITE, 5, alpha))
        c.restore()


def speedlines(c, x, y, k, n=7, length=260, col=WHITE):
    """motion streaks trailing an entering object (k = 0..1 of the entrance)"""
    if k <= 0 or k >= 1: return
    a = math.sin(math.pi * k)
    for i in range(n):
        yy = y - 120 + i * 40; L = length * (0.5 + 0.5 * ((i * 37) % 10) / 10)
        c.drawLine(x - L, yy, x - 40, yy, S(col, 8, 0.8 * a))


def sparkle(c, x, y, s, t, ph=0, col=WHITE):
    k = 0.6 + 0.4 * math.sin(t * 7 + ph)
    c.save(); c.translate(x, y); c.rotate(t * 60 + ph * 20); c.scale(s * k, s * k)
    st = poly([(0, -40), (10, -10), (40, 0), (10, 10), (0, 40), (-10, 10), (-40, 0), (-10, -10)])
    c.drawPath(st, P(col)); c.drawPath(st, S(INK, 4))
    c.restore()


def starburst(c, x, y, r, col, rot=0, n=14):
    pts = []
    for i in range(n * 2):
        a = math.radians(rot + i * 180 / n); rr = r if i % 2 == 0 else r * 0.78
        pts.append((x + rr * math.cos(a), y + rr * math.sin(a)))
    blob(c, poly(pts), col, 12, 7)


def char3d(c, ch, x, y, f, col, depth=14):
    cw = f.measureText(ch); b = skia.TextBlob.MakeFromString(ch, f)
    for d in range(depth, 0, -1): c.drawTextBlob(b, x - cw / 2 + d * 0.6, y + d, P(INK))
    c.drawTextBlob(b, x - cw / 2, y, S(INK, max(8, f.getSize() * 0.08))); c.drawTextBlob(b, x - cw / 2, y, P(col))


def odometer(c, x, y, sz, a_str, b_str, k, col_a, col_b, depth=14, flat=False):
    """rolls a_str into b_str column by column (rightmost first, like a carry)"""
    f = font('xb', sz); n = max(len(a_str), len(b_str))
    def pad(s_): return ('₹' + s_[1:].rjust(n - 1)) if s_[0] == '₹' else s_.rjust(n)   # rupee sign stays first
    A = pad(a_str); B = pad(b_str)
    wa = [f.measureText(ch) if ch != ' ' else 0 for ch in A]; wb = [f.measureText(ch) for ch in B]
    xa = x - sum(wa) / 2; xb = x - sum(wb) / 2
    xs_a = [xa + sum(wa[:i]) + wa[i] / 2 for i in range(n)]; xs_b = [xb + sum(wb[:i]) + wb[i] / 2 for i in range(n)]
    for i in range(n):
        ki = eio(pr(k, (n - 1 - i) * 0.12, 0.5))
        cx = lerp(xs_a[i], xs_b[i], eio(k))
        ca, cb = A[i], B[i]
        col = col_a if k < 0.85 else col_b
        if ca == cb:
            if ca != ' ': (text(c, ca, cx, y, 'xb', sz, col) if flat else char3d(c, ca, cx, y, f, col, depth))
            continue
        c.save(); c.clipRect(skia.Rect.MakeXYWH(cx - sz, y - sz * 0.95, sz * 2, sz * 1.25))
        if ca != ' ' and ki < 1:
            (text(c, ca, cx, y - ki * sz * 1.1, 'xb', sz, col) if flat else char3d(c, ca, cx, y - ki * sz * 1.1, f, col, depth))
        if ki > 0:
            (text(c, cb, cx, y + (1 - ki) * sz * 1.1, 'xb', sz, col) if flat else char3d(c, cb, cx, y + (1 - ki) * sz * 1.1, f, col, depth))
        c.restore()


def villain9(c, x, y, sc, t, k, t_brow=1e9):
    """the sly '9': bounces in, squash/stretch idle, shifty eyes, wiggling brows and moustache"""
    if k <= 0: return
    sq = 0.05 * math.sin(t * 6)
    c.save(); c.translate(x, y); c.scale(sc * (1 + sq), sc * (1 - sq)); c.rotate(5 * math.sin(t * 3))
    f = font('xb', 620); w = f.measureText('9'); b = skia.TextBlob.MakeFromString('9', f)
    for i in range(16, 0, -1): c.drawTextBlob(b, -w / 2 + i * 0.6, 220 + i, P(INK))
    c.drawTextBlob(b, -w / 2, 220, S(INK, 26)); c.drawTextBlob(b, -w / 2, 220, P(RED))
    look = 14 * math.sin(t * 2.6)
    blink = 1.0 if (t * 1.3) % 2.2 > 0.12 else 0.15
    for ex in (-60, 50):
        c.save(); c.translate(ex, -150); c.scale(1, blink)
        c.drawCircle(0, 0, 30, P(WHITE)); c.drawCircle(0, 0, 30, S(INK, 6)); c.drawCircle(look, 4, 12, P(INK)); c.restore()
    bw = 10 * math.sin((t - t_brow) * 16) if t > t_brow else 0
    c.drawLine(-100, -210 - bw, -30, -192, S(INK, 12)); c.drawLine(20, -196, 90, -222 - bw, S(INK, 12))
    tw = 0.12 * math.sin(t * 18) if t > t_brow else 0.03 * math.sin(t * 5)
    c.save(); c.translate(0, -88); c.rotate(math.degrees(tw))
    m = skia.Path(); m.moveTo(-90, 8); m.quadTo(-40, -22, 0, 0); m.quadTo(40, -22, 90, 8); m.quadTo(40, -8, 0, 10); m.quadTo(-40, -8, -90, 8)
    c.drawPath(m, P(INK)); c.restore()
    c.restore()


def brain(c, x, y, sc, t, look=None):
    c.save(); c.translate(x, y); c.scale(sc, sc)
    lobes = skia.Path()
    for (bx, by, r) in ((-110, -30, 120), (0, -80, 130), (110, -30, 120), (-60, 60, 110), (70, 60, 110)): lobes.addCircle(bx, by, r)
    lobes.setFillType(skia.PathFillType.kWinding)
    c.save(); c.translate(10, 16); c.drawPath(lobes, P(INK)); c.restore()
    c.drawPath(lobes, P(PINK)); c.drawPath(lobes, S(INK, 8))
    for (ax, ay) in ((-120, -40), (20, -90), (110, -10), (-50, 70)):
        c.drawArc(skia.Rect.MakeXYWH(ax - 50, ay - 30, 100, 60), 200, 140, False, S(dk(PINK, 0.75), 8))
    lx = 16 * math.sin(t * 2) if look is None else 18 * (2 * look - 1)
    for ex in (-60, 60):
        c.drawCircle(ex, 20, 34, P(WHITE)); c.drawCircle(ex, 20, 34, S(INK, 6))
        c.drawCircle(ex + lx, 28, 14, P(INK))
    c.restore()


def phone(c, x, y, sc, t, t_in, k_share):
    c.save(); c.translate(x, y); c.scale(sc, sc); c.rotate(-5 + 2 * math.sin(t * 1.7))
    blob(c, rrect(-200, -380, 400, 760, 50), INK, 16, 6)
    c.drawPath(rrect(-176, -340, 352, 660, 30), P(CREAM))
    msgs = [('999 dekh ke', -5, INK), ('pagal? haha', 45, WHITE), ('', 0, INK)]
    for i in range(3):
        kb = spring(pr(t, t_in + 0.25 + i * 0.22, 0.3))
        if kb <= 0: continue
        bx = -150 if i % 2 == 0 else -100
        c.save(); c.translate(bx + 145, -260 + i * 120); c.scale(kb, kb); c.translate(-(bx + 145), 260 - i * 120)
        c.drawPath(rrect(bx, -300 + i * 120, 290, 80, 30), P(BLUE if i % 2 else (230, 230, 236)))
        if msgs[i][0]: text(c, msgs[i][0], msgs[i][1], -248 + i * 120, 'sb', 30, msgs[i][2])
        else:
            for d in range(3): c.drawCircle(-60 + d * 30, -260 + i * 120, 9, P(INK, 0.3 + 0.7 * (0.5 + 0.5 * math.sin(t * 9 - d))))
        c.restore()
    if k_share > 0:
        pu = 1 + 0.07 * math.sin(t * 8)
        c.save(); c.translate(0, 180); s_ = spring(k_share) * pu; c.scale(s_, s_)
        blob(c, rrect(-140, -60, 280, 110, 55), GRN, 8, 5); text(c, 'SHARE', 0, 18, 'xb', 50, WHITE)
        c.restore()
    c.restore()


def heart(c, x, y, s, a):
    c.save(); c.translate(x, y); c.scale(s, s)
    p = skia.Path(); p.moveTo(0, 30); p.cubicTo(-60, -10, -30, -60, 0, -25); p.cubicTo(30, -60, 60, -10, 0, 30)
    c.drawPath(p, P(RED, a)); c.drawPath(p, S(INK, 5, a)); c.restore()


def tick_mark(c, x, y, k, col=GRN, r=38):
    c.drawCircle(x, y, r * spring(k), P(col))
    kt = pr(k, 0.3, 0.6)
    if kt > 0:
        p = skia.Path(); p.moveTo(x - 20, y); p.lineTo(x - 6, y + 16); p.lineTo(x + 22, y - 16)
        m = skia.PathMeasure(p, False); seg = skia.Path(); m.getSegment(0, m.getLength() * eo(kt), seg, True)
        c.drawPath(seg, S(WHITE, 10))


# ==================================================================== beats
BEATS = []


def beat(start, col):
    def deco(fn): BEATS.append((start, col, fn)); return fn
    return deco


@beat(lambda: 0.0, YEL)
def b1(c, t, u):                                         # hook: check your shoe's price tag
    ks = pr(t, 0.06, 0.42)
    sx = lerp(-380, 520, spring(ks, 1.6, 4.5))
    speedlines(c, sx - 260, 1060, ks, length=380)
    c.save(); c.translate(sx, 1060); c.rotate(lerp(-18, 0, eo(ks))); c.translate(-sx, -1060)
    shoe(c, sx, 1060, 1.3, t); c.restore()
    kt = pr(t, 0.08, 0.26)
    ty = lerp(-220, 720, eo(kt))
    price_tag(c, 720, ty, '₹999', 1.0, t, rot=7 * math.sin(t * 2.6) + swing(t, 0.34, 28, 10, 3.0))
    for i, (sx2, sy2) in enumerate(((880, 560), (560, 600), (900, 900))):
        if t > 0.4: sparkle(c, sx2, sy2, 0.6, t, i * 2.1)
    note(c, 'abhi dekho!', 330, 500, pr(t, 0.35, 0.45), -8, 76, WHITE)


A2 = None


@beat(lambda: T('लास्ट') - 0.1, YEL)
def b2(c, t, u):                                         # camera dives into the last digit
    a = T('लास्ट') - 0.1
    z = lerp(1.25, 2.0, spring(pr(t, a, 0.55), 1.4, 4.5))
    rot = -4 + swing(t, a, 6, 8, 3)
    price_tag(c, 560, 860, '₹999', z, t, rot=rot)
    k = pr(t, T('नाइन') - 0.1, 0.35)
    if k > 0:
        c.save(); c.translate(560, 860); c.rotate(rot); c.scale(z, z)
        c.drawArc(skia.Rect.MakeXYWH(135 - 66, -12 - 78, 132, 150), -90, 360 * eo(k), False, S(RED, 7))
        if k >= 1:
            rr = 1 + 0.25 * ((t * 1.6) % 1)
            c.drawOval(skia.Rect.MakeXYWH(135 - 66 * rr, -12 - 78 * rr, 132 * rr, 150 * rr), S(RED, 4, 1 - (t * 1.6) % 1))
        c.restore()
    note(c, 'last mein 9?', 420, 480, pr(t, T('नाइन'), 0.45), -6, 80, WHITE, arrow=(330, 260))


@beat(lambda: T('ये') - 0.1, RED)
def b3(c, t, u):                                         # myth flip: not a discount
    t1 = T('डिस्काउंट') - 0.15
    if t >= t1:
        kx = pr(t, T('नहीं') - 0.05, 0.22)
        sag = eo(pr(t, T('नहीं') + 0.25, 0.5))
        c.save(); c.translate(540, 700); c.rotate(6 * sag); c.translate(-540, -700 + 30 * sag)
        kin3d(c, 'DISCOUNT?', 540, 700, 130, WHITE, t, t1, 10, maxw=820, stag=0.04, dur=0.26, a=1 - 0.35 * sag)
        c.drawLine(180, 560, 180 + 720 * eo(kx), 740, S(INK, 26)); c.drawLine(180, 560, 180 + 720 * eo(kx), 740, S(YEL, 14))
        c.restore()
    headline(c, t, 'ye toh hai', 'EK RUPAYE KA KHEL', 960, T('ये', 2) - 0.1, T('एक') - 0.2, YEL, WHITE, 96)
    kc = pr(t, T('एक') - 0.1, 0.6)
    if kc > 0: coin(c, 540, lerp(400, 1240, bounce(kc)), 80, '₹1', t)


@beat(lambda: T('ये', 3) - 0.1, TEAL)
def b4(c, t, u):                                         # proof: newspaper spins in, highlighter, source chip
    k = pr(t, T('ये', 3) - 0.05, 0.6)
    c.save(); c.translate(540, 860); c.rotate(lerp(-540, -3, eo(k)) + swing(t, T('ये', 3) + 0.55, 3, 10, 4)); s_ = lerp(0.05, 1, eo(k)); c.scale(s_, s_)
    blob(c, rrect(-400, -330, 800, 620, 24), CREAM, 16, 7)
    text(c, 'INDIA MEIN ISKA NAAM', 0, -250, 'blk', 40, INK)
    c.drawLine(-350, -222, 350, -222, S(INK, 4))
    hk = pr(t, T('बाटा') - 0.1, 0.5)
    c.drawPath(rrect(-350, -170, 700 * eo(hk), 150, 10), P(YEL))
    text(c, '"BATA PRICING"', 0, -60, 'xb', 112, INK, maxw=700)
    for i in range(5):
        kl = eo(pr(t, T('ये', 3) + 0.5 + i * 0.06, 0.3))
        c.drawRect(skia.Rect.MakeXYWH(-350, 10 + i * 40, (700 if i < 4 else 420) * kl, 14), P(INK, 0.25))
    text(c, 'Rs 1,999 . not Rs 2,000', 0, 240, 'sb', 40, INK, a=cl(pr(t, T('बाटा') + 0.2, 0.3) * 2))
    c.restore()
    ks = pr(t, T('बाटा') + 0.5, 0.35)
    if ks > 0:
        c.save(); c.translate(lerp(1300, 640, spring(ks)), 1240); c.rotate(4)
        blob(c, rrect(-250, -40, 500, 80, 40), INK, 8, 4); text(c, 'SOURCE: The Tribune', 0, 16, 'sb', 34, YEL)
        c.restore()
    note(c, 'itni purani trick!', 380, 480, pr(t, T('पुरानी'), 0.45), -6, 70, YEL)


@beat(lambda: T('क्योंकि') - 0.1, PURP)
def b5(c, t, u):                                         # the brain scans left to right and stops early
    a = T('क्योंकि') - 0.1
    kb = spring(pr(t, a, 0.4)); pulse = 1 + 0.03 * math.sin(t * 5)
    k = pr(t, T('लेफ्ट') - 0.1, 0.7)
    brain(c, 540, 640, 1.0 * kb * pulse, t, look=eio(k) if k > 0 else 0.0)
    f = font('xb', 200); s_ = '₹999'; w = f.measureText(s_); x0 = 540 - w / 2
    first = f.measureText('₹9')
    kn = spring(pr(t, a + 0.15, 0.4))
    ign = pr(t, T('नौ', 2) - 0.15, 0.3)
    if k > 0 and k < 1:                                    # scanning beam from the eyes
        bx = x0 + w * eio(k)
        beam = poly([(500, 690), (580, 690), (bx + 40, 1150), (bx - 40, 1150)])
        c.drawPath(beam, P(YEL, 0.35))
    c.save(); c.translate(540, 1130); c.scale(kn, kn); c.translate(-540, 0)
    b = skia.TextBlob.MakeFromString(s_, f)
    for i in range(12, 0, -1): c.drawTextBlob(b, x0 + i * 0.6, i, P(INK))
    c.drawTextBlob(b, x0, 0, S(INK, 16)); c.drawTextBlob(b, x0, 0, P(WHITE))
    c.save(); c.clipRect(skia.Rect.MakeXYWH(x0, -220, first, 260)); c.drawTextBlob(b, x0, 0, P(YEL)); c.restore()
    if ign > 0:                                            # the brain ignores the last two digits
        c.save(); c.clipRect(skia.Rect.MakeXYWH(x0 + first + 4, -220, w, 260)); c.drawTextBlob(b, x0, 0, P(dk(PURP, 0.55), 0.8 * ign)); c.restore()
    if k > 0: c.drawLine(x0, 60, x0 + first * eo(cl(k * 1.6)), 60, S(YEL, 12))
    c.restore()
    note(c, 'left se padhta hai', 540, 960, pr(t, T('लेफ्ट'), 0.45), -4, 64, YEL)
    kbub = pr(t, T('नौ', 2) - 0.1, 0.35)
    if kbub > 0:
        c.save(); c.translate(790, 470); s2 = spring(kbub) * 0.9; c.scale(s2, s2); c.rotate(3 * math.sin(t * 3))
        blob(c, rrect(-170, -70, 340, 140, 60), WHITE, 10, 6)
        c.drawCircle(-150, 100, 22, P(WHITE)); c.drawCircle(-150, 100, 22, S(INK, 5))
        text(c, '"900 kuch"', 0, 22, 'hand', 64, INK)
        c.restore()


@beat(lambda: T('असल') - 0.1, BLUE)
def b6(c, t, u):                                         # reality: odometer rolls 999 -> 1000
    a = T('असल') - 0.1
    k = pr(t, T('हज़ार') - 0.35, 0.6)
    punch = 1 + 0.22 * math.sin(math.pi * pr(t, T('हज़ार'), 0.3))
    ke = spring(pr(t, a, 0.4))
    c.save(); c.translate(540, 900); c.scale(ke * punch, ke * punch); c.rotate(swing(t, T('हज़ार'), 5, 14, 5))
    odometer(c, 0, 0, 230, '₹999', '₹1000', k, WHITE, YEL, depth=16)
    c.restore()
    if k >= 1:
        for i in range(6): sparkle(c, 540 + 380 * math.cos(i * 1.05 + t), 820 + 260 * math.sin(i * 1.05 + t), 0.55, t, i)
    note(c, 'asal mein?', 540, 560, pr(t, T('असल'), 0.45), -5, 84, WHITE)
    note(c, 'poore hazaar!', 540, 1160, pr(t, T('हज़ार') + 0.1, 0.45), 4, 84, YEL)


@beat(lambda: T('ये', 4) - 0.1, RED)
def b7(c, t, u):                                         # villain: the sly 9 bounces in
    a = T('ये', 4) - 0.1
    kd = pr(t, a, 0.6)
    y = lerp(-500, 880, bounce(kd))
    villain9(c, 540, y, 1.0, t, 1 if kd > 0 else 0, t_brow=T('चालाक') - 0.2)
    if t > T('चालाक'):
        sparkle(c, 760, 560, 0.9, t, 0.3, YEL)
    note(c, 'bada chaalak!', 560, 470, pr(t, T('चालाक') - 0.25, 0.45), -7, 92, YEL)


@beat(lambda: T('एक', 2) - 0.1, ORNG)
def b8(c, t, u):                                         # Rs 1 less, feels Rs 100 cheaper: see-saw on a spring
    a = T('एक', 2) - 0.1
    tilt = 10 * spring(pr(t, T('फ़ील') - 0.1, 0.9), 2.4, 3.5)
    ke = spring(pr(t, a, 0.35))
    c.save(); c.translate(540, 900 + 400 * (1 - ke))
    blob(c, poly([(-30, 0), (30, 0), (60, 340), (-60, 340)]), WHITE, 10, 6)
    c.rotate(-tilt)
    blob(c, rrect(-420, -24, 840, 48, 20), WHITE, 10, 6)
    c.restore()
    oy = 400 * (1 - ke)
    lx, ly = 540 - 360 * math.cos(math.radians(tilt)), 900 + oy + 360 * math.sin(math.radians(tilt))
    rx, ry = 540 + 360 * math.cos(math.radians(tilt)), 900 + oy - 360 * math.sin(math.radians(tilt))
    kc = pr(t, a + 0.15, 0.6)
    if kc > 0: coin(c, lx, lerp(ly - 900, ly - 110, bounce(kc)), 90, '₹1', t)
    kn = pr(t, T('फ़ील') - 0.3, 0.5)
    if kn > 0: note_money(c, rx - 20 + 30 * math.sin(t * 4) * (1 - kn), lerp(ry - 700, ry - 105, eo(kn)), 0.7, '₹100', 12 * (1 - eo(kn)) + 3 * math.sin(t * 3))
    headline(c, t, 'ek rupaya kam', 'FEEL: 100 SASTA', 450, T('एक', 2), T('सौ', 3) - 0.25, YEL, WHITE, 86)
    text(c, 'REAL', lx, ly + 90, 'xb', 50, WHITE, a=ke)
    if t > T('फ़ील'): text(c, 'FEEL', rx, ry + 90, 'xb', 50, WHITE, a=cl(pr(t, T('फ़ील'), 0.2)))


@beat(lambda: T('सेल') - 0.1, RED)
def b9(c, t, u):                                         # sale doubles it
    a = T('सेल') - 0.1
    c.save(); c.translate(lerp(-1500, 0, eo(pr(t, a, 0.35))), 0); tape(c, 540, t, -6); c.restore()
    kt = pr(t, a + 0.1, 0.35)
    ts = pr(t, T('का', 3) - 0.2, 0.25)
    shake = 10 * math.sin(t * 60) * (1 - pr(t, T('का', 3), 0.3)) if ts > 0 else 0
    price_tag(c, 540 + shake, lerp(-300, 820, eo(kt)), '₹1999', 1.35, t, rot=-6 + swing(t, a + 0.45, 18, 9, 3), strike=ts, salt=3)
    k = pr(t, T('नौ', 3) - 0.2, 0.28)
    if k > 0:
        s_ = lerp(2.6, 1.0, eo(k)) * (1 + 0.05 * math.sin(t * 7) * (k >= 1))
        c.save(); c.translate(560, 1170); c.rotate(lerp(40, 8, eo(k)) + t * 8 * (k >= 1)); c.scale(s_, s_)
        starburst(c, 0, 0, 170, YEL)
        c.restore()
        c.save(); c.translate(560, 1170); c.rotate(8); c.scale(s_, s_); text(c, '₹999!', 0, 30, 'xb', 90, INK, maxw=240); c.restore()
    note(c, 'double trick', 330, 640, pr(t, T('डबल'), 0.45), -8, 64, YEL)


@beat(lambda: T('टिप') - 0.1, GRN)
def b10(c, t, u):                                        # tip: press UP, the display rolls to 1000
    a = T('टिप') - 0.1
    k = spring(pr(t, T('टिप') - 0.05, 0.3))
    c.save(); c.translate(540, 430); c.scale(k, k); c.rotate(3 * math.sin(t * 4))
    blob(c, rrect(-150, -60, 300, 110, 55), WHITE, 10, 6); text(c, 'TIP', 0, 26, 'xb', 66, GRN)
    c.restore()
    kc = spring(pr(t, a + 0.1, 0.45), 1.6, 4.5)
    c.save(); c.translate(540, lerp(1900, 930, kc)); c.rotate(-3)
    blob(c, rrect(-280, -330, 560, 660, 40), INK, 16, 6)
    c.drawPath(rrect(-240, -290, 480, 160, 20), P((210, 236, 200)))
    rk = pr(t, T('राउंड') - 0.1, 0.6)
    c.save(); c.clipRect(skia.Rect.MakeXYWH(-240, -290, 480, 160))
    odometer(c, 60, -180, 110, '999', '1000', rk, INK, INK, flat=True)
    c.restore()
    press = 1 - 0.12 * math.sin(math.pi * pr(t, T('राउंड') - 0.15, 0.2))
    for i in range(3):
        for j in range(3):
            up = (i, j) == (0, 2)
            c.save(); cx, cy = -160 + j * 160, -35 + i * 130; c.translate(cx, cy)
            if up: c.scale(press, press)
            c.drawPath(rrect(-70, -55, 140, 110, 20), P(YEL if up and rk > 0 else (60, 56, 70)))
            if up: text(c, 'UP', 0, 23, 'xb', 50, INK if rk > 0 else WHITE)
            c.restore()
    c.restore()
    kt = pr(t, T('हज़ार', 2) - 0.1, 0.5)
    if kt > 0:
        c.save(); c.translate(540, 1270); s_ = spring(kt); c.scale(s_, s_)
        blob(c, rrect(-330, -56, 660, 112, 56), WHITE, 10, 6)
        tick_mark(c, -270, 0, kt)
        text(c, '₹999 = ₹1000', 30, 20, 'xb', 58, INK)
        c.restore()
        if kt >= 1:
            for i in range(5): sparkle(c, 200 + i * 170, 1180 + 40 * math.sin(i * 2 + t * 3), 0.45, t, i)
    note(c, 'upar round karo', 300, 610, pr(t, T('ऊपर'), 0.45), -8, 58, YEL)


@beat(lambda: T('उस') - 0.1, BLUE)
def b11(c, t, u):                                        # share + comment
    a = T('उस') - 0.1
    kp = spring(pr(t, a, 0.45), 1.6, 4.5)
    phone(c, 400, lerp(1900, 900, kp), 0.95, t, a, pr(t, T('भेजो') - 0.1, 0.35))
    ts = T('भेजो')
    for i in range(6):                                     # hearts float up from SHARE
        th = ts + 0.1 + i * 0.25
        if t > th:
            kk = (t - th) / 1.6
            if kk < 1: heart(c, 400 + 60 * math.sin(i * 1.7 + kk * 6) + (i - 3) * 20, 1070 - 520 * kk, 0.7 + 0.3 * (i % 2), 1 - kk)
    kc = pr(t, T('तुमने') - 0.1, 0.35)
    if kc > 0:
        c.save(); c.translate(690, 560); c.rotate(5 + 2 * math.sin(t * 2.5)); s_ = spring(kc); c.scale(s_, s_)
        blob(c, rrect(-230, -90, 460, 180, 40), WHITE, 10, 6)
        kt = pr(t, T('तुमने') + 0.2, 0.01)
        if kt < 1:
            for d in range(3): c.drawCircle(-40 + d * 40, 0, 14, P(INK, 0.3 + 0.7 * (0.5 + 0.5 * math.sin(t * 10 - d))))
        else:
            kin_flat(c, 'Kitni 999 wali', 0, -12, 46, INK, t, T('तुमने') + 0.2, stag=0.025, dur=0.18)
            kin_flat(c, 'cheezein li?', 0, 50, 46, RED, t, T('तुमने') + 0.5, stag=0.025, dur=0.18)
        c.restore()
    note(c, 'comment karo', 760, 1280, pr(t, T('कमेंट') - 0.1, 0.45), -5, 66, YEL)


CUTS = []
_st = [f() for f, _, _ in BEATS]
for i, (f, col, fn) in enumerate(BEATS):
    CUTS.append((_st[i], _st[i + 1] if i + 1 < len(BEATS) else DURATION + 5, col, fn))
IMPACTS = [(T('नाइन'), 14, (700, 860)), (T('नहीं'), 18, (540, 650)), (T('बाटा'), 12, (540, 800)), (T('हज़ार'), 22, (540, 820)),
           (T('चालाक'), 16, (540, 760)), (T('का', 3), 14, (540, 820)), (T('हज़ार', 2), 12, (540, 1270))]
TRANS = ['circle', 'whip', 'ink', 'zoom']                  # a different cut every beat; 'ink' = a black slide between ideas
TDUR = {'circle': 0.22, 'whip': 0.2, 'ink': 0.28, 'zoom': 0.24}


def draw_beat(c, i, t):
    a, b, col, fn = CUTS[i]
    u = cl((t - a) / max(0.4, b - a))
    dx, dy = 14 * math.sin(t * 0.7 + i), 10 * math.cos(t * 0.55 + i)       # slow handheld drift
    c.save(); c.translate(-dx * 0.4, -dy * 0.4)
    sunburst(c, col, t * (1.6 if i % 2 else -1.6) / 1.0, 540 + dx * 2, 900 + dy * 2)
    confetti(c, t + i * 3)
    c.restore()
    c.save()
    sc = 1.0 + 0.05 * eio(u)
    c.translate(540 + dx, 900 + dy); c.scale(sc, sc); c.rotate(0.6 * math.sin(t * 0.45 + i)); c.translate(-540, -900)
    fn(c, t, u); c.restore()


def cover(c):
    sunburst(c, YEL, 0.3)
    shoe(c, 520, 1200, 1.15, 0.2)
    price_tag(c, 720, 900, '₹999', 1.15, 0.3, rot=8)
    text3d(c, '₹999 = ₹1000?', 540, 560, 140, WHITE, 14, maxw=860)
    c.save(); c.translate(540, 700); c.rotate(-2)
    blob(c, rrect(-330, -70, 660, 110, 18), RED, 10, 6); text(c, 'BATA PRICING TRICK', 0, 10, 'xb', 54, WHITE, maxw=600)
    c.restore()
    brand_badge(c, 880, 300, 56)


def burst(c, t):
    for ti, amp, (bx, by) in IMPACTS:
        k = (t - ti) / 0.35
        if 0 <= k < 1:
            r1 = 330 + 420 * eo(k)
            for j in range(14):
                ang = math.radians(j * 360 / 14 + ti * 50)
                L = 120 * (1 - k)
                c.drawLine(bx + r1 * math.cos(ang), by + r1 * math.sin(ang), bx + (r1 + L) * math.cos(ang), by + (r1 + L) * math.sin(ang), S(WHITE, 12 * (1 - k) + 1))
            c.drawCircle(bx, by, 150 + 600 * eo(k), S(WHITE, 10 * (1 - k), 0.8 * (1 - k)))


def frame(t):
    time_now[0] = t
    surf = skia.Surface(W, H); c = surf.getCanvas()
    if t < 0.1:
        cover(c); return surf.makeImageSnapshot()
    i = max(j for j, cut in enumerate(CUTS) if cut[0] <= t)
    a = CUTS[i][0]
    c.save()
    for ti, amp, _ in IMPACTS:
        if 0 <= t - ti < 0.3:
            d = amp * (1 - (t - ti) / 0.3); c.translate(d * math.sin(t * 97), d * math.cos(t * 71))
    kind = TRANS[i % 4]; k = pr(t, a, TDUR[kind])
    if i > 0 and k < 1:
        if kind == 'circle':
            draw_beat(c, i - 1, a)
            r = 40 + eo(k) * 1300; pth = circ(540, 900, r)
            c.save(); c.clipPath(pth, doAntiAlias=True); draw_beat(c, i, t); c.restore()
            c.drawPath(pth, S(WHITE, 16)); c.drawPath(pth, S(INK, 6))
        elif kind == 'whip':
            e = eio(k)
            c.save(); c.translate(-W * e, 0); draw_beat(c, i - 1, a); c.restore()
            c.save(); c.translate(W * (1 - e), 0); draw_beat(c, i, t); c.restore()
            al = math.sin(math.pi * k)
            for j in range(26):
                yy = (j * 79) % H; L = 300 + (j * 53) % 400; xx = (j * 211) % W
                c.drawLine(xx - L / 2, yy, xx + L / 2, yy, S(WHITE, 6 + j % 3 * 4, 0.55 * al))
        elif kind == 'ink':
            if k < 0.5:
                draw_beat(c, i - 1, a); e = eio(k * 2)
                c.drawPath(poly([(-400, 0), (-400 + (W + 900) * e, 0), (-400 + (W + 900) * e - 400, H), (-800, H)]), P(INK))
            else:
                draw_beat(c, i, t); e = eio((k - 0.5) * 2)
                c.drawPath(poly([(-400 + (W + 900) * e, 0), (W + 1200, 0), (W + 1200, H), (-800 + (W + 900) * e, H)]), P(INK))
        else:
            e = eio(k)
            c.save(); c.translate(540, 900); s1 = 1 + 0.9 * e; c.scale(s1, s1); c.translate(-540, -900)
            draw_beat(c, i - 1, a); c.restore()
            c.saveLayerAlpha(None, int(255 * eo(k)))
            c.save(); c.translate(540, 900); s2 = lerp(0.7, 1.0, spring(k)); c.scale(s2, s2); c.translate(-540, -900)
            draw_beat(c, i, t); c.restore(); c.restore()
    else:
        draw_beat(c, i, t)
    burst(c, t)
    c.restore()
    subtitles(c, t)
    brand_badge(c, 880, 300, 56)
    return surf.makeImageSnapshot()

def main(argv):
    mode = argv[1]
    od = os.path.join(HERE, 'stills'); os.makedirs(od, exist_ok=True)
    if mode == 'board':
        from PIL import Image
        frame(0).save(os.path.join(od, '_b.png'), skia.kPNG)
        ims = [Image.open(os.path.join(od, '_b.png')).convert('RGB').resize((270, 480))]
        for (a, b, col, fn) in CUTS:
            tt = a + min(b - a, 4.0) * 0.85
            frame(tt).save(os.path.join(od, '_b.png'), skia.kPNG); ims.append(Image.open(os.path.join(od, '_b.png')).convert('RGB').resize((270, 480)))
        sheet = Image.new('RGB', (270 * 6, 480 * 2), (20, 20, 20))
        for i, im in enumerate(ims): sheet.paste(im, ((i % 6) * 270, (i // 6) * 480))
        sheet.save(os.path.join(od, 'board.png')); return
    if mode == 'still':
        for v in argv[2:]: frame(float(v)).save(os.path.join(od, 'f_%06.2f.png' % float(v)), skia.kPNG)
        return
    if mode == 'nframes': print(int(round(DURATION * FPS))); return
    f0, f1, out = int(argv[2]), int(argv[3]), argv[4]
    cmd = ['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', '%dx%d' % (W, H), '-r', str(FPS),
           '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-preset', 'slow', '-b:v', '12M', '-maxrate', '16M', '-bufsize', '24M',
           '-profile:v', 'high', '-level', '4.2', '-threads', '2', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE); st = time.time()
    for f in range(f0, f1):
        p.stdin.write(frame(f / FPS).toarray().tobytes())
        if (f - f0) % 150 == 0: print('frame %d/%d %.1fs' % (f - f0, f1 - f0, time.time() - st), flush=True)
    p.stdin.close(); p.wait(); print('done', out, time.time() - st)


if __name__ == '__main__':
    main(sys.argv)
