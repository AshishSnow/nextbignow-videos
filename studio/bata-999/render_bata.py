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


# ==================================================================== beats
BEATS = []


def beat(start, col):
    def deco(fn): BEATS.append((start, col, fn)); return fn
    return deco


@beat(lambda: 0.0, YEL)
def b1(c, t, u):                                         # hook: check your shoe's price tag
    shoe(c, 520, 1060, 1.3, t)
    price_tag(c, 720, 720, '₹999', lerp(0.4, 1.0, eback(pr(t, 0.05, 0.3))), t)
    note(c, 'abhi dekho!', 330, 500, pr(t, 0.3, 0.3), -8, 76, WHITE)


@beat(lambda: T('लास्ट') - 0.1, YEL)
def b2(c, t, u):                                         # zoom: the last digit is 9
    price_tag(c, 560, 860, '₹999', 2.0, t, rot=-4)
    k = pr(t, T('नाइन') - 0.1, 0.4)
    if k > 0:
        c.drawArc(skia.Rect.MakeXYWH(700, 700, 260, 300), -90, 360 * eo(k), False, S(RED, 14))
    note(c, 'last mein 9?', 420, 480, pr(t, T('नाइन'), 0.3), -6, 80, WHITE, arrow=(330, 260))


@beat(lambda: T('ये') - 0.1, RED)
def b3(c, t, u):                                         # myth flip: not a discount
    k1 = pr(t, T('डिस्काउंट') - 0.1, 0.3)
    if k1 > 0:
        text3d(c, 'DISCOUNT?', 540, 700, 130, WHITE, 10, maxw=820, a=cl(k1 * 2))
        kx = pr(t, T('नहीं') - 0.05, 0.25)
        c.drawLine(180, 560, 180 + 720 * eo(kx), 740, S(INK, 26)); c.drawLine(180, 560, 180 + 720 * eo(kx), 740, S(YEL, 14))
    headline(c, 'ye toh hai', 'EK RUPAYE KA KHEL', 960, pr(t, T('ये', 2) - 0.1, 0.3), pr(t, T('खेल') - 0.2, 0.4), YEL, WHITE, 96)
    coin(c, 540, 1240, 80, '₹1', t) if t > T('एक') else None


@beat(lambda: T('ये', 3) - 0.1, TEAL)
def b4(c, t, u):                                         # proof: it even has a name in India
    k = eback(pr(t, T('ट्रिक') - 0.1, 0.4))
    c.save(); c.translate(540, 860); c.rotate(-3); c.scale(k, k)
    blob(c, rrect(-400, -330, 800, 620, 24), CREAM, 16, 7)
    text(c, 'INDIA MEIN ISKA NAAM', 0, -250, 'blk', 40, INK)
    c.drawLine(-350, -222, 350, -222, S(INK, 4))
    hk = pr(t, T('बाटा') - 0.1, 0.6)
    f = font('xb', 112); w = f.measureText('"BATA PRICING"')
    sc = min(1, 700 / w)
    c.drawPath(rrect(-350, -170, 700 * eo(hk), 150, 10), P(YEL))
    text(c, '"BATA PRICING"', 0, -60, 'xb', 112, INK, maxw=700)
    for i in range(5): c.drawRect(skia.Rect.MakeXYWH(-350, 10 + i * 40, 700 if i < 4 else 420, 14), P(INK, 0.25))
    text(c, 'Rs 1,999 . not Rs 2,000', 0, 260 - 20, 'sb', 40, INK)
    c.restore()
    ks = pr(t, T('बाटा') + 0.5, 0.3)
    if ks > 0:
        c.save(); c.translate(640, 1240); c.rotate(4); c.scale(eback(ks), eback(ks))
        blob(c, rrect(-250, -40, 500, 80, 40), INK, 8, 4); text(c, 'SOURCE: The Tribune', 0, 16, 'sb', 34, YEL)
        c.restore()
    note(c, 'itni purani trick!', 380, 480, pr(t, T('पुरानी'), 0.3), -6, 70, YEL)


@beat(lambda: T('क्योंकि') - 0.1, PURP)
def b5(c, t, u):                                         # the brain reads left to right
    brain(c, 540, 640, 1.0, t)
    k = pr(t, T('लेफ्ट') - 0.1, 0.5)
    f = font('xb', 200); s_ = '₹999'; w = f.measureText(s_)
    x0 = 540 - w / 2
    c.save(); c.translate(0, 1130)
    b = skia.TextBlob.MakeFromString(s_, f)
    for i in range(12, 0, -1): c.drawTextBlob(b, x0 + i * 0.6, i, P(INK))
    c.drawTextBlob(b, x0, 0, S(INK, 16)); c.drawTextBlob(b, x0, 0, P(WHITE))
    first = font('xb', 200).measureText('₹9')
    c.save(); c.clipRect(skia.Rect.MakeXYWH(x0, -220, first, 260)); c.drawTextBlob(b, x0, 0, P(YEL)); c.restore()
    if k > 0: c.drawLine(x0, 60, x0 + w * eo(k), 60, S(YEL, 12))
    c.restore()
    note(c, 'left se padhta hai', 540, 960, pr(t, T('लेफ्ट'), 0.3), -4, 64, YEL)
    kb = eback(pr(t, T('नौ', 2) - 0.1, 0.35))
    if kb > 0:
        c.save(); c.translate(800, 380); c.scale(kb, kb)
        blob(c, rrect(-170, -70, 340, 140, 60), WHITE, 10, 6)
        c.drawCircle(-150, 100, 22, P(WHITE)); c.drawCircle(-150, 100, 22, S(INK, 5))
        text(c, '"900 kuch"', 0, 22, 'hand', 64, INK)
        c.restore()


@beat(lambda: T('असल') - 0.1, BLUE)
def b6(c, t, u):                                         # reality: it's 1000
    k = pr(t, T('हज़ार') - 0.15, 0.35)
    val = '₹999' if k < 0.5 else '₹1000'
    sc = 1 + 0.25 * math.sin(cl(k) * math.pi)
    c.save(); c.translate(540, 900); c.scale(sc, sc)
    text3d(c, val, 0, 0, 230, YEL if k >= 0.5 else WHITE, 16, maxw=860)
    c.restore()
    note(c, 'asal mein?', 540, 560, pr(t, T('असल'), 0.3), -5, 84, WHITE)
    if k >= 0.5: note(c, 'poore hazaar!', 540, 1160, pr(t, T('हज़ार'), 0.3), 4, 84, YEL)


@beat(lambda: T('ये', 4) - 0.1, RED)
def b7(c, t, u):                                         # villain: the sly 9
    villain9(c, 540, 860, 1.0, t, pr(t, T('ये', 4), 0.35))
    note(c, 'bada chaalak!', 560, 480, pr(t, T('चालाक') - 0.2, 0.3), -7, 92, YEL)


@beat(lambda: T('एक', 2) - 0.1, ORNG)
def b8(c, t, u):                                         # Rs 1 less, feels Rs 100 cheaper
    tilt = 10 * eo(pr(t, T('फ़ील') - 0.1, 0.6))
    c.save(); c.translate(540, 900)
    blob(c, poly([(-30, 0), (30, 0), (60, 340), (-60, 340)]), WHITE, 10, 6)
    c.rotate(-tilt)
    blob(c, rrect(-420, -24, 840, 48, 20), WHITE, 10, 6)
    c.restore()
    lx, ly = 540 - 360 * math.cos(math.radians(tilt)), 900 + 360 * math.sin(math.radians(tilt))
    rx, ry = 540 + 360 * math.cos(math.radians(tilt)), 900 - 360 * math.sin(math.radians(tilt))
    coin(c, lx, ly - 110, 90, '₹1', t)
    if t > T('फ़ील') - 0.2: note_money(c, rx - 20, ry - 105, 0.7, '₹100', 0)
    headline(c, 'ek rupaya kam', 'FEEL: 100 SASTA', 450, pr(t, T('एक', 2), 0.3), pr(t, T('सौ', 3) - 0.2, 0.4) if True else 0, YEL, WHITE, 86)
    text(c, 'REAL', lx, ly + 90, 'xb', 50, WHITE)
    if t > T('फ़ील'): text(c, 'FEEL', rx, ry + 90, 'xb', 50, WHITE)


@beat(lambda: T('सेल') - 0.1, RED)
def b9(c, t, u):                                         # sale doubles it
    tape(c, 540, t, -6)
    price_tag(c, 540, 820, '₹1999', 1.35, t, rot=-6, strike=pr(t, T('का', 3) - 0.2, 0.3), salt=3)
    k = eback(pr(t, T('नौ', 3) - 0.15, 0.35))
    if k > 0:
        c.save(); c.translate(560, 1170); c.rotate(8); c.scale(k, k)
        blob(c, circ(0, 0, 150), YEL, 12, 7); text(c, '₹999!', 0, 30, 'xb', 90, INK, maxw=260)
        c.restore()
    note(c, 'double trick', 330, 610, pr(t, T('डबल'), 0.3), -8, 64, YEL)


@beat(lambda: T('टिप') - 0.1, GRN)
def b10(c, t, u):                                        # tip: round up
    k = eback(pr(t, T('टिप') - 0.05, 0.3))
    c.save(); c.translate(540, 430); c.scale(k, k)
    blob(c, rrect(-150, -60, 300, 110, 55), WHITE, 10, 6); text(c, 'TIP', 0, 26, 'xb', 66, GRN)
    c.restore()
    c.save(); c.translate(540, 930); c.rotate(-3)                        # calculator
    blob(c, rrect(-280, -330, 560, 660, 40), INK, 16, 6)
    c.drawPath(rrect(-240, -290, 480, 160, 20), P((210, 236, 200)))
    rk = pr(t, T('राउंड') - 0.1, 0.5)
    disp = '999' if rk < 0.5 else '1000'
    text(c, disp, 200, -180, 'xb', 110, INK, align='r', maxw=440)
    for i in range(3):
        for j in range(3):
            c.drawPath(rrect(-230 + j * 160, -90 + i * 130, 140, 110, 20), P(YEL if (i, j) == (0, 2) and rk > 0 else (60, 56, 70)))
    text(c, 'UP', 150, -12, 'xb', 50, INK if rk > 0 else WHITE)
    c.restore()
    kt = pr(t, T('हज़ार', 2) - 0.1, 0.3)
    if kt > 0:                                                            # step chip + tick
        c.save(); c.translate(540, 1270); c.scale(eback(kt), eback(kt))
        blob(c, rrect(-330, -56, 660, 112, 56), WHITE, 10, 6)
        c.drawCircle(-270, 0, 38, P(GRN)); c.drawLine(-290, 0, -276, 16, S(WHITE, 10)); c.drawLine(-276, 16, -248, -16, S(WHITE, 10))
        text(c, '₹999 = ₹1000', 30, 20, 'xb', 58, INK)
        c.restore()
    note(c, 'upar round karo', 300, 610, pr(t, T('ऊपर'), 0.3), -8, 58, YEL)


@beat(lambda: T('उस') - 0.1, BLUE)
def b11(c, t, u):                                        # share + comment
    phone(c, 400, 900, 0.95, t, pr(t, T('भेजो') - 0.1, 0.35))
    kc = eback(pr(t, T('तुमने') - 0.1, 0.35))
    if kc > 0:
        c.save(); c.translate(760, 560); c.rotate(5); c.scale(kc, kc)
        blob(c, rrect(-230, -90, 460, 180, 40), WHITE, 10, 6)
        text(c, 'Kitni 999 wali', 0, -12, 'xb', 46, INK); text(c, 'cheezein li?', 0, 50, 'xb', 46, RED)
        c.restore()
    note(c, 'comment karo', 760, 1280, pr(t, T('कमेंट') - 0.1, 0.3), -5, 66, YEL)


CUTS = []
_st = [f() for f, _, _ in BEATS]
for i, (f, col, fn) in enumerate(BEATS):
    CUTS.append((_st[i], _st[i + 1] if i + 1 < len(BEATS) else DURATION + 5, col, fn))
IMPACTS = [(T('नाइन'), 14), (T('नहीं'), 18), (T('बाटा'), 12), (T('हज़ार'), 22), (T('चालाक'), 16), (T('का', 3), 14), (T('हज़ार', 2), 12)]


def draw_beat(c, i, t):
    a, b, col, fn = CUTS[i]
    u = cl((t - a) / max(0.4, b - a))
    sunburst(c, col, t)
    c.save()
    sc = 1.0 + 0.04 * eio(u)                       # gentle push-in
    c.translate(540, 900); c.scale(sc, sc); c.translate(-540, -900)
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


def frame(t):
    surf = skia.Surface(W, H); c = surf.getCanvas()
    if t < 0.1:
        cover(c); return surf.makeImageSnapshot()
    i = max(j for j, cut in enumerate(CUTS) if cut[0] <= t)
    a = CUTS[i][0]
    c.save()
    for ti, amp in IMPACTS:
        if 0 <= t - ti < 0.3:
            d = amp * (1 - (t - ti) / 0.3); c.translate(d * math.sin(t * 97), d * math.cos(t * 71))
    k = pr(t, a, 0.22)
    if i > 0 and k < 1:
        draw_beat(c, i - 1, a)
        r = 40 + eo(k) * 1300                     # colour circle wipe from centre
        pth = circ(540, 900, r)
        c.save(); c.clipPath(pth, doAntiAlias=True); draw_beat(c, i, t); c.restore()
        c.drawPath(pth, S(WHITE, 16)); c.drawPath(pth, S(INK, 6))
    else:
        draw_beat(c, i, t)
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
