"""OopsMyBusiness story reel - Pan Am's First Moon Flights Club (1964-1991).
Hand-drawn INK CARTOON look, drawn entirely in code: wobbly pressure-varied ink outlines (line boil on twos, 12 fps drawings),
flat fills, long hard shadows, paper grain, one locked 8-colour palette. Invented characters only; no logos/trade dress.
Bold yellow #F4C543 subtitles with black outline, 2-4 words, lower third. Title card on frame 1. O. badge."""
import sys, os, math, json, re, time, subprocess
import numpy as np
import skia
sys.path.insert(0, '/home/claude/studio')
from doc_kit import brand_badge

HERE = os.path.dirname(os.path.abspath(__file__))
W, H, FPS = 1080, 1920, 30
FD = '/home/claude/studio/fonts/'
FONTS = {'disp': FD + 'ttf/Anton.ttf', 'blk': FD + 'ttf/Montserrat-Black.ttf', 'type': FD + 'ttf/SpecialElite.ttf',
         'cond': FD + 'doc/ArchivoCond-Black.ttf', 'it': FD + 'doc/InstrumentSerif-Italic.ttf', 'lg': FD + 'ttf/LuckiestGuy.ttf'}
_TF, _FC = {}, {}


def font(k, s):
    key = (k, int(s * 4))
    if key not in _FC:
        if k not in _TF: _TF[k] = skia.Typeface.MakeFromFile(FONTS[k])
        f = skia.Font(_TF[k], s); f.setEdging(skia.Font.Edging.kAntiAlias); f.setSubpixel(True); _FC[key] = f
    return _FC[key]


# ---- locked palette (8): 2 bright accents = ROCKET red + SUN yellow
def hx(s): return tuple(int(s[i:i + 2], 16) for i in (1, 3, 5))
NIGHT, BLUE, SKY, MOONC, PAPER, INK, RED, SUN = map(hx, ['#1B2440', '#2E5AAC', '#74C7E6', '#F2E6C8', '#EADBBE', '#141414', '#E8483A', '#F4C543'])
SKIN, COAT = (232, 184, 140), (92, 74, 64)


def P(rgb, a=1.0):
    p = skia.Paint(AntiAlias=True); p.setColor(skia.Color4f(rgb[0] / 255, rgb[1] / 255, rgb[2] / 255, max(0., min(1., a)))); return p


def S(rgb, w, a=1.0):
    p = P(rgb, a); p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(w)
    p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join); return p


def cl(x, a=0.0, b=1.0): return max(a, min(b, x))
def eo(x): x = cl(x); return 1 - (1 - x) ** 3
def eio(x): x = cl(x); return x * x * (3 - 2 * x)
def eback(x, s=1.8): x = cl(x); return 1 + (s + 1) * (x - 1) ** 3 + s * (x - 1) ** 2
def pr(t, a, d): return cl((t - a) / d)
def lerp(a, b, k): return a + (b - a) * k
def dk(c, k=0.75): return tuple(int(v * k) for v in c)


# ---- ink drawing kit -------------------------------------------------------------
TNOW = [0.0]
SEED = [0]   # current drawing seed (changes 12x per second -> line boil)


def inkp(w, salt=0, dev=2.2, seg=16, col=INK):
    p = S(col, w); p.setPathEffect(skia.DiscretePathEffect.Make(seg, dev, (SEED[0] * 131 + salt) & 0xffffffff)); return p


def poly(pts, close=True):
    p = skia.Path(); p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    if close: p.close()
    return p


def rect(x, y, w, h): p = skia.Path(); p.addRect(skia.Rect.MakeXYWH(x, y, w, h)); return p
def oval(x, y, w, h): p = skia.Path(); p.addOval(skia.Rect.MakeXYWH(x, y, w, h)); return p
def circ(x, y, r): p = skia.Path(); p.addCircle(x, y, r); return p
def rrect(x, y, w, h, r): p = skia.Path(); p.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r)); return p


SH = [22, 26]  # long-shadow direction (light from top-left)


def shape(c, path, fill, w=7, shadow=True, salt=0, a=1.0, ink=True):
    if a < 1: c.saveLayer(None, skia.Paint(Alphaf=a))
    if shadow:
        c.saveLayer(None, skia.Paint(Alphaf=0.26))
        for k in range(1, 7):
            c.save(); c.translate(SH[0] * k / 6, SH[1] * k / 6); c.drawPath(path, P(INK)); c.restore()
        c.restore()
    if fill is not None: c.drawPath(path, P(fill))
    if ink:
        c.drawPath(path, inkp(w, salt))
        c.drawPath(path, inkp(w * 0.5, salt + 999, dev=3.4, seg=11))   # second pass -> uneven, pressure-like width
    if a < 1: c.restore()


def line(c, x0, y0, x1, y1, w=7, salt=0, col=INK):
    p = skia.Path(); p.moveTo(x0, y0); p.lineTo(x1, y1); c.drawPath(p, inkp(w, salt, col=col))


def hatch(c, path, col=INK, a=0.35, gap=18, ang=35):
    c.save(); c.clipPath(path, doAntiAlias=True)
    b = path.getBounds(); d = max(b.width(), b.height()) * 1.6; cx, cy = b.centerX(), b.centerY()
    c.translate(cx, cy); c.rotate(ang)
    for i in range(int(-d / gap), int(d / gap)):
        c.drawLine(i * gap, -d, i * gap, d, inkp(3, 300 + i, dev=1.5, col=col))
    c.restore()


SAFE_L, SAFE_R = 70, W - 130
OVER = []


def _fit(c, s, k, sz, x, align, maxw):
    """shrink font so the string stays inside maxw AND inside the safe zone after the current transform"""
    f = font(k, sz); w = f.measureText(s)
    if maxw and w > maxw: sz = sz * maxw / w; f = font(k, sz); w = f.measureText(s)
    m = c.getTotalMatrix(); sx = abs(m.getScaleX()) or 1.0
    xx = x - w / 2 if align == 'c' else (x - w if align == 'r' else x)
    r = m.mapRect(skia.Rect.MakeXYWH(xx, -sz, w, sz))
    if r.left() < SAFE_L or r.right() > SAFE_R:
        avail = (SAFE_R - SAFE_L) / sx
        if align == 'c':
            cx = m.mapXY(x, 0).x() if hasattr(m.mapXY(x, 0), 'x') else None
            gx = m.mapXY(x, 0); half = min(gx.x() - SAFE_L, SAFE_R - gx.x()) / sx
            avail = min(avail, 2 * half)
        if w > avail > 20: sz = sz * avail / w * 0.98; f = font(k, sz); w = f.measureText(s)
        r2 = m.mapRect(skia.Rect.MakeXYWH(x - w / 2 if align == 'c' else xx, -sz, w, sz))
        if r2.left() < SAFE_L - 2 or r2.right() > SAFE_R + 2: OVER.append(s)
    return f, w, sz


def text(c, s, x, y, k='disp', sz=80, col=INK, align='c', a=1.0, maxw=900):
    f, w, sz = _fit(c, s, k, sz, x, align, maxw)
    xx = x - w / 2 if align == 'c' else (x - w if align == 'r' else x)
    c.drawString(s, xx, y, f, P(col, a))
    return w


def otext(c, s, x, y, k='blk', sz=64, col=SUN, ow=12, a=1.0, maxw=880):
    """outlined text (subtitle/title style)"""
    f, w, sz = _fit(c, s, k, sz, x, 'c', maxw); xx = x - w / 2
    blob = skia.TextBlob.MakeFromString(s, f)
    o = S(INK, ow, a); c.drawTextBlob(blob, xx, y, o)
    c.drawTextBlob(blob, xx + 4, y + 6, P(INK, a))
    c.drawTextBlob(blob, xx, y, P(col, a))
    return w


# ---- paper -------------------------------------------------------------------------
rng = np.random.default_rng(5)


def _grain_img(n):
    out = []
    for i in range(n):
        g = rng.integers(0, 255, (H // 2, W // 2), dtype=np.uint8)
        a = np.where(rng.random((H // 2, W // 2)) < 0.10, 30, 0).astype(np.uint8)
        out.append(skia.Image.fromarray(np.dstack([g, g, g, a]), colorType=skia.kRGBA_8888_ColorType))
    return out


GRAIN = _grain_img(3)
yy, xx = np.mgrid[0:H // 4, 0:W // 4]
_v = (((xx - W / 8) / (W / 4 * 0.75)) ** 2 + ((yy - H / 8) / (H / 4 * 0.7)) ** 2)
VIG = skia.Image.fromarray(np.dstack([np.zeros_like(_v, np.uint8)] * 3 + [np.clip(_v * 70, 0, 120).astype(np.uint8)]), colorType=skia.kRGBA_8888_ColorType)
LINS = skia.SamplingOptions(skia.FilterMode.kLinear)


def finish(c, t):
    c.drawImageRect(GRAIN[int(t * 12) % 3], skia.Rect.MakeXYWH(0, 0, W, H), LINS, skia.Paint(Alphaf=0.8))
    c.drawImageRect(VIG, skia.Rect.MakeXYWH(0, 0, W, H), LINS, skia.Paint())


# ---- words / timing ----------------------------------------------------------------
WT = json.load(open(os.path.join(HERE, 'work', 'align.json')))
TOK = []
for w, a, b in WT:
    for piece in re.findall(r"[a-z0-9]+", w.lower().replace("'", "").replace(',', '')):
        TOK.append((piece, a, b))


def ph(text_, after=0.0, end=False):
    q = re.findall(r"[a-z0-9]+", text_.lower().replace("'", "").replace(',', ''))
    for i in range(len(TOK) - len(q) + 1):
        if TOK[i][1] + 1e-6 < after: continue
        if all(TOK[i + j][0] == q[j] for j in range(len(q))):
            return TOK[i + len(q) - 1][2] if end else TOK[i][1]
    raise KeyError(text_)


END = WT[-1][2] + 0.4
DURATION = END + 1.6


def chunks():
    """subtitle chunks: 2-4 words, break on punctuation"""
    out, cur = [], []
    for w, a, b in WT:
        cur.append((w, a, b))
        if len(cur) >= 4 or w[-1] in '.?!,' and len(cur) >= 2 or (w[-1] in '.?!' and len(cur) >= 1):
            out.append(cur); cur = []
    if cur: out.append(cur)
    res = []
    for i, ch in enumerate(out):
        a = ch[0][1]; b = out[i + 1][0][1] if i + 1 < len(out) else ch[-1][2] + 0.4
        res.append((' '.join(x[0] for x in ch).upper().replace('...', '').replace('"', ''), a, min(b, ch[-1][2] + 0.6)))
    return res


SUBS = chunks()


def subtitles(c, t):
    for s, a, b in SUBS:
        if a - 0.05 <= t < b:
            k = eback(pr(t, a - 0.05, 0.12), 2.5)
            c.save(); c.translate(W / 2, 1395); c.scale(0.8 + 0.2 * k, 0.8 + 0.2 * k)
            sz = 66 if len(s) < 20 else 56
            otext(c, s, 0, 0, 'blk', sz, SUN, 13)
            c.restore(); return


# ==================================================================== props / characters
def man(c, x, y, s=1.0, arm=0.0, look=0, mouth=0.0, salt=0, walk=0.0):
    """the journalist: invented, angular, 1960s hat + long coat"""
    c.save(); c.translate(x, y); c.scale(s, s * (1 + 0.012 * math.sin(TNOW[0] * 3)))
    shape(c, poly([(-70, 0), (70, 0), (95, 330), (-95, 330)]), COAT, 8, salt=salt + 1)            # coat
    shape(c, poly([(-20, 0), (20, 0), (0, 70)]), MOONC, 5, False, salt + 2)                          # shirt v
    line(c, 0, 70, 0, 320, 5, salt + 3)
    sw = 22 * math.sin(TNOW[0] * 9) * walk
    for side, sg in ((-1, 1), (1, -1)):
        c.save(); c.translate(side * 40, 330); c.rotate(sg * sw)
        shape(c, poly([(-20, 0), (20, 0), (22, 100), (-22, 100)]), NIGHT, 7, salt=salt + 4 + side)
        shape(c, poly([(-30, 98), (30, 98), (40, 122), (-34, 122)]), INK, 5, False, salt + 6 + side)
        c.restore()
    # arm (raised by 'arm' 0..1)
    ang = lerp(80, -60, arm)
    c.save(); c.translate(62, 20); c.rotate(ang - 90)
    shape(c, poly([(-18, 0), (18, 0), (14, 170), (-14, 170)]), COAT, 7, False, salt + 8)
    shape(c, circ(0, 182, 20), SKIN, 5, False, salt + 9)
    if arm > 0.6: line(c, 0, 195, 0, 235, 9, salt + 10)   # pointing finger
    c.restore()
    shape(c, poly([(-62, 20), (-82, 180), (-58, 190), (-40, 30)]), COAT, 7, False, salt + 11)     # back arm
    # head: angular, sharp jaw
    hp = poly([(-48, -150), (44, -158), (56, -80), (30, -20), (-10, -6), (-46, -40)])
    shape(c, hp, SKIN, 7, salt=salt + 12)
    shape(c, poly([(-30, -14), (20, -14), (16, 6), (-26, 6)]), SKIN, 5, False, salt + 13)          # neck
    ex = 14 * look
    if (TNOW[0] % 2.7) < 0.12:
        line(c, -22 + ex, -98, -6 + ex, -98, 5, salt + 30); line(c, 18 + ex, -102, 34 + ex, -102, 5, salt + 31)
    else:
        c.drawCircle(-14 + ex, -98, 7, P(INK)); c.drawCircle(26 + ex, -102, 7, P(INK))
    line(c, -30, -120, -2, -124, 6, salt + 14); line(c, 14, -126, 42, -124, 6, salt + 15)
    shape(c, poly([(8, -96), (22, -66), (6, -62)]), dk(SKIN, 0.85), 4, False, salt + 16)       # nose
    mh = 4 + 16 * mouth
    shape(c, oval(-8, -48, 30, mh), RED if mouth > 0.2 else None, 4, False, salt + 17)
    # hat
    shape(c, poly([(-60, -140), (60, -150), (50, -215), (-44, -210)]), NIGHT, 7, salt=salt + 18)
    shape(c, poly([(-92, -138), (96, -152), (100, -134), (-90, -122)]), NIGHT, 7, False, salt + 19)
    c.drawRect(skia.Rect.MakeXYWH(-50, -160, 104, 14), P(RED))
    c.restore()


def agent(c, x, y, s=1.0, nod=0.0, stamp_k=0.0, salt=50):
    """travel agent behind desk: invented, beehive hair, cat-eye glasses"""
    c.save(); c.translate(x, y); c.scale(s, s)
    shape(c, poly([(-80, -10), (80, -10), (100, 200), (-100, 200)]), BLUE, 8, salt=salt)
    shape(c, poly([(-24, -10), (24, -10), (0, 40)]), MOONC, 5, False, salt + 1)
    c.save(); c.translate(0, 12 * nod)
    hp = poly([(-50, -170), (48, -172), (54, -70), (20, -26), (-22, -26), (-54, -76)])
    shape(c, hp, SKIN, 7, salt=salt + 2)
    shape(c, poly([(-64, -150), (-40, -260), (40, -268), (66, -150), (40, -176), (-40, -176)]), (120, 66, 40), 7, salt=salt + 3)
    shape(c, poly([(-42, -124), (-6, -128), (-8, -104), (-38, -102)]), None, 5, False, salt + 4)
    shape(c, poly([(8, -128), (44, -126), (42, -102), (10, -104)]), None, 5, False, salt + 5)
    line(c, -6, -118, 8, -118, 4, salt + 6)
    c.drawCircle(-22, -114, 6, P(INK)); c.drawCircle(26, -114, 6, P(INK))
    shape(c, poly([(-16, -62), (18, -62), (10, -50), (-10, -50)]), RED, 4, False, salt + 7)
    c.restore()
    # stamp arm
    if stamp_k > 0:
        sy = lerp(60, 150, eio(stamp_k))
        shape(c, rect(150, sy - 70, 36, 70), (130, 80, 50), 6, False, salt + 8)
        shape(c, rect(136, sy, 64, 22), INK, 5, False, salt + 9)
    c.restore()


def desk(c, x, y, w=620, salt=80):
    shape(c, poly([(x - w / 2, y), (x + w / 2, y), (x + w / 2 - 20, y + 260), (x - w / 2 + 20, y + 260)]), (150, 96, 58), 8, salt=salt)
    shape(c, rect(x - w / 2 - 20, y - 26, w + 40, 34), (176, 116, 70), 8, False, salt + 1)
    hatch(c, poly([(x - w / 2, y + 10), (x + w / 2, y + 10), (x + w / 2 - 20, y + 260), (x - w / 2 + 20, y + 260)]), INK, 0.3, 26, 80)


def moon(c, x, y, r, salt=120, glow=True):
    if glow:
        for i in range(4): c.drawCircle(x, y, r * (1.25 + i * 0.18), P(MOONC, 0.06))
    shape(c, circ(x, y, r), MOONC, 8, salt=salt)
    for (dx, dy, rr) in ((-0.35, -0.2, 0.18), (0.25, 0.25, 0.22), (0.3, -0.4, 0.1), (-0.2, 0.45, 0.12)):
        shape(c, circ(x + dx * r, y + dy * r, rr * r), dk(MOONC, 0.86), 5, False, salt + int(dx * 100))


def stars(c, t, n=40, seed=3, h=1100):
    r = np.random.default_rng(seed)
    for i in range(n):
        x, y = r.uniform(30, W - 30), r.uniform(80, h); tw = 0.5 + 0.5 * math.sin(t * 3 + i)
        s = 4 + 4 * r.random()
        c.drawPath(poly([(x, y - s * 2), (x + s * 0.5, y - s * 0.5), (x + s * 2, y), (x + s * 0.5, y + s * 0.5), (x, y + s * 2), (x - s * 0.5, y + s * 0.5), (x - s * 2, y), (x - s * 0.5, y - s * 0.5)]), P(SUN, 0.5 + 0.5 * tw))


def plane(c, x, y, s=1.0, rot=0.0, salt=140):
    """generic 1960s 4-engine jet, no livery"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    shape(c, poly([(-40, 0), (60, -230), (110, -230), (70, 0)]), MOONC, 7, salt=salt)           # wing
    shape(c, poly([(-330, -30), (300, -40), (360, -10), (300, 26), (-320, 30), (-360, 0)]), MOONC, 8, salt=salt + 1)
    shape(c, poly([(-300, -30), (-360, -150), (-320, -150), (-250, -30)]), MOONC, 7, False, salt + 2)  # tail
    c.drawRect(skia.Rect.MakeXYWH(-300, -6, 560, 12), P(BLUE))
    for i in range(9): c.drawCircle(-220 + i * 50, -14, 9, P(SKY)); c.drawCircle(-220 + i * 50, -14, 9, inkp(3, salt + 10 + i))
    for ex in (10, 70):
        shape(c, rrect(ex, 30, 90, 30, 14), BLUE, 5, False, salt + ex)
    shape(c, poly([(-40, 0), (60, 230), (110, 230), (70, 0)]), dk(MOONC, 0.9), 7, False, salt + 3)
    c.restore()


def rocket(c, x, y, s=1.0, flame=0.0, t=0.0, salt=170, ghost=False):
    c.save(); c.translate(x, y); c.scale(s, s)
    fill = None if ghost else MOONC
    if flame > 0 and not ghost:
        f = flame * (0.85 + 0.15 * math.sin(t * 40))
        shape(c, poly([(-40, 200), (40, 200), (0, 200 + 220 * f)]), SUN, 6, False, salt + 9)
        shape(c, poly([(-20, 200), (20, 200), (0, 200 + 120 * f)]), RED, 4, False, salt + 10)
    body = poly([(0, -330), (60, -200), (70, 200), (-70, 200), (-60, -200)])
    if ghost:
        p = S(INK, 6); p.setPathEffect(skia.DashPathEffect.Make([26, 18], 0)); c.drawPath(body, p)
    else:
        shape(c, body, fill, 8, salt=salt)
        shape(c, poly([(0, -330), (60, -200), (-60, -200)]), RED, 7, False, salt + 1)
        shape(c, circ(0, -90, 34), SKY, 6, False, salt + 2)
        shape(c, poly([(-70, 80), (-150, 230), (-70, 200)]), RED, 7, False, salt + 3)
        shape(c, poly([(70, 80), (150, 230), (70, 200)]), RED, 7, False, salt + 4)
    c.restore()


def member_card(c, x, y, s=1.0, num='No. 1042', name=None, rot=0.0, salt=200, a=1.0):
    """generic card: club name only (historical text), no airline logo"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    if a < 1: c.saveLayer(None, skia.Paint(Alphaf=a))
    shape(c, rrect(-300, -180, 600, 360, 26), MOONC, 8, salt=salt)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-300, -180, 600, 90), 26, 26), P(BLUE))
    c.drawRect(skia.Rect.MakeXYWH(-300, -120, 600, 30), P(BLUE))
    text(c, 'FIRST MOON FLIGHTS CLUB', 0, -118, 'cond', 46, MOONC)
    moon(c, 190, 40, 62, salt + 20, glow=False)
    text(c, 'MEMBER', -270, -20, 'type', 30, INK, 'l')
    text(c, num, -270, 50, 'disp', 70, RED, 'l')
    text(c, name or 'RESERVED', -270, 130, 'type', 34, INK, 'l')
    if a < 1: c.restore()
    c.restore()


def person(c, x, y, s, col, salt, hat=False):
    c.save(); c.translate(x, y); c.scale(s, s)
    shape(c, poly([(-40, 0), (40, 0), (52, 170), (-52, 170)]), col, 6, salt=salt)
    shape(c, poly([(-28, -90), (28, -94), (32, -30), (10, -6), (-16, -6), (-32, -34)]), SKIN, 6, False, salt + 1)
    c.drawCircle(-8, -56, 5, P(INK)); c.drawCircle(14, -58, 5, P(INK))
    if hat: shape(c, poly([(-40, -84), (40, -90), (34, -124), (-30, -122)]), NIGHT, 5, False, salt + 2)
    c.restore()


def calendar(c, x, y, s, year, salt=230, flip=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    shape(c, rect(-150, -170, 300, 340), MOONC, 8, salt=salt)
    c.drawRect(skia.Rect.MakeXYWH(-150, -170, 300, 80), P(RED))
    for i in range(5): shape(c, rrect(-120 + i * 58, -190, 16, 44, 8), INK, 3, False, salt + i)
    text(c, str(year), 0, 90, 'disp', 140, INK)
    if flip > 0:
        c.save(); c.scale(1, 1 - flip); shape(c, rect(-150, -90, 300, 260), MOONC, 6, False, salt + 9); c.restore()
    c.restore()


def newspaper(c, x, y, s, rot, head, salt):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    shape(c, rect(-230, -300, 460, 600), (238, 232, 216), 7, salt=salt)
    text(c, 'THE DAILY NEWS', 0, -240, 'cond', 46, INK)
    c.drawRect(skia.Rect.MakeXYWH(-210, -226, 420, 6), P(INK))
    for i, ln in enumerate(head.split('|')): text(c, ln, 0, -150 + i * 86, 'disp', 82, INK)
    moon(c, -90, 140, 70, salt + 30, glow=False)
    for i in range(6): c.drawRect(skia.Rect.MakeXYWH(20, 80 + i * 26, 180, 8), P(INK, 0.5))
    c.restore()


def bg_fill(c, col, salt=0):
    c.drawRect(skia.Rect.MakeXYWH(0, 0, W, H), P(col))


def floor_line(c, y, col):
    shape(c, rect(-50, y, W + 100, H - y + 50), col, 8, False, 900)


def stamp(c, s, x, y, k, rot=-10, col=RED, sz=110):
    if k <= 0: return
    e = 1 + 0.8 * (1 - eo(k))
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(e, e)
    f = font('disp', sz); w = f.measureText(s)
    pth = rect(-w / 2 - 26, -sz * 0.95, w + 52, sz * 1.25)
    c.drawPath(pth, inkp(10, 77, col=col)); c.drawString(s, -w / 2, 0, f, P(col, cl(k * 2)))
    c.restore()


# ==================================================================== shots
SHOTS = []


def shot(key):
    def deco(fn): SHOTS.append((key, fn)); return fn
    return deco


def T(s, after=0.0): return ph(s, after)


@shot('1964')                      # 1 ECU: the man's face under the hat brim, moon in his eye line
def sh_open(c, t, u):
    bg_fill(c, NIGHT); stars(c, t, 50, 1, 1500)
    moon(c, 820, 470, 150)
    c.save(); c.translate(0, 0); s = 2.6 + 0.15 * u
    man(c, 380, 1150, s, look=1.0, salt=10)
    c.restore()
    k = pr(t, 0.15, 0.4)
    stamp(c, '1964', 800, 1050, k, -8, SUN, 130)
    text(c, 'VIENNA', 800, 1130, 'type', 46, MOONC, a=k)


@shot('walks')                     # 2 MS: walking into the travel agency
def sh_walk(c, t, u):
    bg_fill(c, SKY)
    shape(c, rect(80, 380, 920, 1100), (214, 120, 90), 9, salt=20)                 # shopfront
    shape(c, rect(140, 440, 800, 120), MOONC, 8, False, 21)
    text(c, 'TRAVEL AGENCY', 540, 528, 'disp', 86, INK)
    shape(c, rect(560, 640, 360, 420), SKY, 8, False, 22); hatch(c, rect(560, 640, 360, 420), INK, 0.3, 30, 40)
    shape(c, rect(170, 640, 300, 840), NIGHT, 8, False, 23)                         # door open
    floor_line(c, 1480, (170, 150, 130))
    man(c, lerp(-80, 300, eo(u * 1.4)), 1050 - 10 * abs(math.sin(t * 9)) * (1 - eo(u * 1.4)), 1.0, salt=30, walk=1 - eo(u * 1.4))


@shot('asks')                      # 3 CU: one ticket... to the moon
def sh_ask(c, t, u):
    bg_fill(c, (224, 160, 120))
    shape(c, rect(0, 1300, W, 700), (150, 96, 58), 8, False, 40)
    man(c, 330, 980, 1.6, arm=eo(pr(t, T('to the moon') - 0.3, 0.3)), look=0.6, mouth=abs(math.sin(t * 9)) * (1 if u < 0.85 else 0), salt=41)
    k = eback(pr(t, T('ticket') - 0.1, 0.35))
    if k > 0:
        c.save(); c.translate(640, 520); c.scale(0.88 * k, 0.88 * k)
        shape(c, poly([(-260, -150), (260, -150), (260, 110), (40, 110), (-40, 210), (-10, 110), (-260, 110)]), MOONC, 9, salt=42)
        text(c, 'ONE TICKET...', 0, -40, 'disp', 74, INK)
        kk = pr(t, T('to the moon'), 0.25)
        text(c, 'TO THE MOON!', 0, 60, 'disp', 82, RED, a=kk)
        c.restore()


@shot('and the airline')           # 4 MS: agent says yes - stamp
def sh_yes(c, t, u):
    bg_fill(c, (236, 200, 150))
    shape(c, rect(560, 380, 380, 300), SKY, 8, salt=50); text(c, 'FLY!', 750, 560, 'disp', 120, BLUE)
    moon(c, 860, 450, 50, 51, glow=False)
    agent(c, 540, 1020, 1.5, nod=abs(math.sin(t * 6)) * pr(t, T('yes') - 0.3, 0.2), stamp_k=pr(t, T('yes') - 0.15, 0.2), salt=52)
    desk(c, 540, 1180)
    k = pr(t, T('yes'), 0.25)
    shape(c, rect(260, 1080, 320, 200), MOONC, 6, False, 53, a=cl(u * 4))
    text(c, 'DESTINATION:', 420, 1140, 'type', 30, INK, a=cl(u * 4)); text(c, 'THE MOON', 420, 1190, 'disp', 50, BLUE, a=cl(u * 4))
    stamp(c, 'YES', 420, 1220, k, -12, RED, 120)


@shot('that airline')              # 5 WS: big jet over the clouds - "PAN AM" in our own type
def sh_panam(c, t, u):
    bg_fill(c, SKY)
    for i, (x, y, r) in enumerate(((150, 1300, 160), (420, 1360, 200), (760, 1320, 190), (1000, 1380, 170))):
        shape(c, circ(x - 40 * u, y, r), MOONC, 7, False, 60 + i)
    plane(c, lerp(1300, 520, eo(u * 1.3)), 830 + 14 * math.sin(t * 3), 1.0, -6 + 2 * math.sin(t * 2), 61)
    k = eback(pr(t, T('pan am') - 0.1, 0.35))
    c.save(); c.translate(W / 2 - 20, 560); c.scale(k, k)
    otext(c, 'PAN AM', 0, 0, 'lg', 150, MOONC, 16)
    c.restore()
    kk = pr(t, T('americas'), 0.3)
    shape(c, rect(150, 1035, 740, 130), RED, 7, False, 64, a=kk)
    text(c, "AMERICA'S BIGGEST", 520, 1092, 'disp', 52, MOONC, a=kk, maxw=680); text(c, 'INTERNATIONAL AIRLINE', 520, 1150, 'disp', 52, SUN, a=kk, maxw=680)


@shot('four years')                # 6 CU: calendar flips 1964 -> 1968, banner unfurls
def sh_years(c, t, u):
    bg_fill(c, BLUE); stars(c, t, 30, 4, 1400)
    t0 = T('four years')
    yrs = [1964, 1965, 1966, 1967, 1968]
    i = min(4, int(pr(t, t0, 1.0) * 4.999))
    calendar(c, W / 2, 700, 1.5, yrs[i], flip=(pr(t, t0, 1.0) * 5) % 1 if i < 4 else 0)
    k = eback(pr(t, T('first moon') - 0.15, 0.4))
    if k > 0:
        c.save(); c.translate(W / 2, 1150); c.scale(k, 1)
        shape(c, poly([(-400, -90), (400, -90), (365, 0), (400, 90), (-400, 90), (-365, 0)]), RED, 9, salt=70)
        text(c, 'FIRST MOON FLIGHTS CLUB', 0, 24, 'disp', 74, MOONC, maxw=640)
        c.restore()


@shot('sign up')                   # 7 CU: the membership card slides in, number ticks
def sh_card(c, t, u):
    bg_fill(c, (240, 190, 90))
    for i in range(14):   # sunburst
        a0 = i * 360 / 14 + t * 6
        p = skia.Path(); p.moveTo(W / 2, 760); p.arcTo(skia.Rect.MakeXYWH(W / 2 - 1400, 760 - 1400, 2800, 2800), a0, 360 / 28, False); p.close()
        c.drawPath(p, P(SUN, 0.7))
    n = int(1 + 1041 * eo(pr(t, T('your number') - 0.2, 0.8)))
    member_card(c, 520, lerp(1700, 760, eback(u * 2.2, 1.2)), 1.28, 'No. %s' % format(n, ','), None, -4 + 2 * math.sin(t * 2), 80)


@shot('price')                     # 8 ECU: price tag -> FREE
def sh_free(c, t, u):
    bg_fill(c, MOONC)
    c.save(); c.translate(W / 2, 560); c.rotate(8 * math.sin(t * 3))
    line(c, 0, -300, 0, -120, 6, 90)
    shape(c, poly([(-230, -120), (230, -120), (230, 300), (-230, 300)]), SUN, 9, salt=91)
    shape(c, circ(0, -60, 22), MOONC, 6, False, 92)
    text(c, 'PRICE', 0, 60, 'disp', 90, INK)
    text(c, '$0', 0, 240, 'disp', 190, INK)
    c.restore()
    stamp(c, 'FREE!', W / 2, 1180, pr(t, T('free') - 0.05, 0.2), -10, RED, 170)


@shot('first flight')              # 9 WS: rocket on the pad, calendar 2000
def sh_2000(c, t, u):
    bg_fill(c, NIGHT); stars(c, t, 45, 9, 1300)
    moon(c, 820, 420, 110, 100)
    shape(c, rect(-50, 1360, W + 100, 700), (70, 80, 100), 8, False, 101)
    shape(c, poly([(330, 1360), (360, 700), (390, 1360)]), (110, 110, 120), 7, False, 102)   # tower
    for i in range(8): line(c, 340, 760 + i * 75, 380, 790 + i * 75, 5, 110 + i)
    rocket(c, 560, 1160, 1.1, flame=0.25 + 0.15 * math.sin(t * 7), t=t, salt=103)
    k = eback(pr(t, T('2000') - 0.1, 0.4))
    c.save(); c.translate(770, 900); c.scale(0.62 * k, 0.62 * k); calendar(c, 0, 0, 1, 2000, 120); c.restore()


@shot('93000')                     # 10 WS: endless queue + counter
def sh_crowd(c, t, u):
    bg_fill(c, SKY)
    shape(c, rect(-50, 1240, W + 100, 900), (200, 180, 150), 8, False, 130)
    cols = [RED, BLUE, (120, 160, 90), SUN, COAT, (160, 90, 140)]
    for i in range(16):
        d = i / 15; s = lerp(1.15, 0.38, d)
        x = lerp(980, 140, d) + 6 * math.sin(t * 5 + i); y = lerp(1100, 830, d)
        if u * 2.2 > d * 0.9: person(c, x - 40 * u, y, s, cols[i % 6], 140 + i * 5, hat=i % 3 == 0)
    n = int(93000 * eo(pr(t, T('93000') - 0.1, 1.2)))
    otext(c, format(n, ','), W / 2, 470, 'disp', 190, SUN, 16)
    kk = pr(t, T('from 90'), 0.3)
    text(c, 'PEOPLE . FROM 90 COUNTRIES', W / 2, 560, 'cond', 52, INK, a=cl(n / 90000 + kk))


@shot('even ronald')              # 11 CU: two named cards (names only, never drawn)
def sh_names(c, t, u):
    bg_fill(c, (214, 230, 238))
    k1 = eback(pr(t, T('ronald') - 0.15, 0.4)); k2 = eback(pr(t, T('walter') - 0.15, 0.4))
    if k1 > 0: member_card(c, 510, lerp(1600, 600, k1), 1.12, 'No. 1043', 'RONALD REAGAN', -7, 160)
    if k2 > 0: member_card(c, 530, lerp(1700, 1060, k2), 1.12, 'No. 1044', 'WALTER CRONKITE', 6, 170)


@shot('heres the crazy')           # 12 MS: hangar - planes yes, rockets: zero
def sh_norocket(c, t, u):
    bg_fill(c, (60, 66, 84))
    shape(c, poly([(-40, 1400), (-40, 560), (540, 300), (1120, 560), (1120, 1400)]), (96, 104, 124), 9, False, 180)
    shape(c, rect(-50, 1400, W + 100, 700), (150, 140, 128), 8, False, 181)
    plane(c, 380, 1250, 0.7, 0, 182)
    k = pr(t, T('single rocket') - 0.2, 0.35)
    rocket(c, 820, 1150, 0.85, ghost=True, salt=183)
    if k > 0:
        line(c, 640, 720, 640 + 360 * eo(k), 720 + 560 * eo(k), 16, 184, RED); line(c, 1000, 720, 1000 - 360 * eo(k), 720 + 560 * eo(k), 16, 185, RED)
    otext(c, 'ROCKETS OWNED: 0', W / 2, 520, 'disp', 96, MOONC, 12, a=k)


@shot('but every card')            # 13 CU: wallet opens, card = tiny ad (megaphone lines)
def sh_wallet(c, t, u):
    bg_fill(c, (232, 170, 120))
    shape(c, rrect(170, 760, 740, 480, 40), COAT, 10, salt=190)
    shape(c, rrect(210, 800, 660, 400, 30), dk(COAT, 0.8), 6, False, 191)
    k = eo(pr(t, T('every card') - 0.1, 0.6))
    member_card(c, 540, lerp(1000, 640, k), 1.0, 'No. 1042', None, -3, 192)
    if t > T('tiny ad') - 0.2:
        for i in range(5):
            r = 360 + ((t - T('tiny ad')) * 300 + i * 70) % 300
            c.drawArc(skia.Rect.MakeXYWH(540 - r, 640 - r, 2 * r, 2 * r), 200, 140, False, inkp(7, 194 + i, col=RED))
        stamp(c, 'TINY AD', 540, 380, pr(t, T('tiny ad'), 0.2), 8, RED, 110)


@shot('every news')                # 14 newspapers spin in
def sh_news(c, t, u):
    bg_fill(c, (120, 130, 150))
    heads = ['MOON|FLIGHTS|BOOKED!', 'PAN AM|TAKES|RESERVATIONS', '93,000|IN LINE|FOR MOON']
    for i, hd in enumerate(heads):
        k = eo(pr(t, T('every news') + i * 0.45 - 0.2, 0.4))
        if k <= 0: continue
        c.save(); c.translate(540 + (i - 1) * 90, 860 + (i - 1) * 60); c.rotate((1 - k) * 540 + (i - 1) * 8); c.scale(0.4 + 0.6 * k, 0.4 + 0.6 * k)
        newspaper(c, 0, 0, 1.0, 0, hd, 200 + i * 20); c.restore()
    otext(c, 'FREE MARKETING', W / 2, 390, 'disp', 110, SUN, 14, a=pr(t, T('free marketing'), 0.25))


@shot('pan am wasnt')              # 15 split: seat crossed vs the future
def sh_future(c, t, u):
    bg_fill(c, NIGHT); stars(c, t, 40, 15, 1500)
    k1 = pr(t, T('selling seats') - 0.2, 0.3)
    c.save(); c.translate(270, 760)
    shape(c, poly([(-110, -200), (90, -200), (110, 60), (-130, 60)]), RED, 8, salt=210, a=k1)
    shape(c, rect(-140, 60, 260, 90), dk(RED), 8, False, 211, a=k1)
    if pr(t, T('it was selling') - 0.1, 0.2) > 0:
        kx = pr(t, T('it was selling') - 0.1, 0.25)
        line(c, -170, -230, -170 + 330 * kx, -230 + 420 * kx, 16, 212, SUN); line(c, 160, -230, 160 - 330 * kx, -230 + 420 * kx, 16, 213, SUN)
    c.restore()
    text(c, 'SEATS', 270, 1000, 'disp', 80, MOONC, a=k1)
    k2 = eback(pr(t, T('the future') - 0.2, 0.45))
    if k2 > 0:
        moon(c, 800, 560, 120 * k2, 214)
        rocket(c, 780, 900, 0.55 * k2, flame=0.6, t=t, salt=215)
        otext(c, 'THE FUTURE', 790, 1110, 'disp', 96, SUN, 12)


@shot('then in')                   # 16 storm: grounded jet, CLOSED 1991
def sh_bankrupt(c, t, u):
    bg_fill(c, (54, 58, 70))
    for i in range(60):
        x = (i * 97 + t * 900) % (W + 200) - 100; y = (i * 173 + t * 1600) % H
        c.drawLine(x, y, x - 30, y + 80, S(SKY, 3, 0.35))
    flash = 1 if (int(t * 12) % 17 == 0) else 0
    if flash: c.drawRect(skia.Rect.MakeXYWH(0, 0, W, H), P(MOONC, 0.35))
    shape(c, rect(-50, 1330, W + 100, 700), (90, 92, 100), 8, False, 230)
    plane(c, 520, 1240, 0.85, 4, 231)
    shape(c, poly([(300, 1060), (700, 1040), (620, 1320), (360, 1320)]), None, 1, False, 232, ink=False)
    k = eback(pr(t, T('1991') - 0.1, 0.35))
    stamp(c, '1991', W / 2, 560, k, -6, SUN, 160)
    stamp(c, 'BANKRUPT', W / 2, 820, pr(t, T('bankrupt') - 0.05, 0.25), 8, RED, 150)


@shot('nobody')                    # 17 moon alone, an empty seat on it
def sh_nobody(c, t, u):
    bg_fill(c, NIGHT); stars(c, t, 60, 17, 1700)
    moon(c, W / 2, 1300 + 40 * (1 - eo(u)), 520, 240)
    c.save(); c.translate(W / 2, 850 + 30 * (1 - eo(u)))
    shape(c, poly([(-70, -150), (60, -150), (76, 30), (-86, 30)]), RED, 7, salt=241)
    shape(c, rect(-96, 30, 180, 60), dk(RED), 7, False, 242)
    line(c, -70, 90, -70, 160, 7, 243); line(c, 60, 90, 60, 160, 7, 244)
    c.restore()
    text(c, 'SEAT 1A . STILL EMPTY', W / 2, 560, 'type', 48, MOONC, a=pr(t, T('nobody') + 0.4, 0.4))


@shot('but one')                   # 18 museum glass case + spotlight
def sh_museum(c, t, u):
    bg_fill(c, (40, 36, 44))
    p = poly([(540, 200), (130, 1300), (950, 1300)]); c.drawPath(p, P(MOONC, 0.12))
    shape(c, rect(200, 1150, 680, 360), (120, 90, 70), 9, salt=250)
    shape(c, rect(250, 700, 580, 460), (200, 230, 240), 8, False, 251, a=0.5)
    member_card(c, 540, 930, 0.82, 'No. 1042', None, 0, 252)
    for i in range(3): line(c, 290 + i * 60, 740, 250 + i * 60, 820, 5, 253 + i, (255, 255, 255))
    k = pr(t, T('smithsonian') - 0.1, 0.3)
    shape(c, rect(330, 1250, 420, 90), MOONC, 6, False, 257, a=k)
    text(c, 'MUSEUM PIECE', 540, 1310, 'type', 44, INK, a=k)


@shot('the best')                  # 19 end card
def sh_end(c, t, u):
    bg_fill(c, BLUE); stars(c, t, 40, 19, 1500)
    moon(c, 820, 420, 120, 260)
    member_card(c, 510, 1050, 1.0, 'No. 1042', 'YOU?', -5 + 2 * math.sin(t * 2), 261)
    k1 = eback(pr(t, T('the best') - 0.1, 0.35)); k2 = eback(pr(t, T('had no') - 0.1, 0.35))
    c.save(); c.translate(W / 2, 520); c.scale(k1, k1); otext(c, 'BEST WAITLIST EVER', 0, 0, 'disp', 104, MOONC, 13); c.restore()
    c.save(); c.translate(W / 2, 650); c.scale(k2, k2); otext(c, 'NO PRODUCT.', 0, 0, 'disp', 124, SUN, 14); c.restore()


CUTS = []


def build_cuts():
    keys = {'1964': 0.0, 'walks': T('a man walks') if False else T('walks') - 0.35, 'asks': T('and asks') - 0.1, 'and the airline': T('and the airline') - 0.1,
            'that airline': T('that airline') - 0.1, 'four years': T('four years') - 0.1, 'sign up': T('sign up') - 0.1, 'price': T('price') - 0.1,
            'first flight': T('first flight') - 0.1, '93000': T('93000') - 0.15, 'even ronald': T('even ronald') - 0.1,
            'heres the crazy': T('heres the crazy') - 0.1, 'but every card': T('but every card') - 0.1, 'every news': T('every news') - 0.1,
            'pan am wasnt': T('pan am wasnt') - 0.1, 'then in': T('then in') - 0.1, 'nobody': T('nobody') - 0.1,
            'but one': T('but one') - 0.1, 'the best': T('the best') - 0.1}
    ts = [keys[k] for k, _ in SHOTS]
    for i, (k, fn) in enumerate(SHOTS):
        CUTS.append((ts[i], ts[i + 1] if i + 1 < len(ts) else DURATION, fn, k))


try:
    build_cuts()
except KeyError as e:
    print('cut key missing', e)


def cover(c):
    SEED[0] = 3
    bg_fill(c, NIGHT); stars(c, 0, 55, 2, 1600)
    moon(c, 780, 1060, 230, 300)
    rocket(c, 330, 1180, 0.75, flame=0.5, t=0, salt=301)
    member_card(c, 600, 1420 - 120, 0.62, 'No. 1042', None, -8, 302)
    otext(c, 'THE AIRLINE THAT', W / 2, 470, 'disp', 104, MOONC, 13)
    otext(c, 'SOLD MOON TICKETS', W / 2, 610, 'disp', 112, SUN, 14)
    text(c, '93,000 PEOPLE SAID YES', W / 2, 700, 'type', 44, MOONC)
    brand_badge(c, 880, 330, 56)


IMPACTS = []


def build_impacts():
    for key, amp in (('yes', 22), ('free', 26), ('first moon', 14), ('single rocket', 18), ('1991', 26), ('bankrupt', 30),
                     ('tiny ad', 12), ('had no', 20), ('ronald', 10), ('walter', 10), ('2000', 12)):
        try: IMPACTS.append((ph(key), amp))
        except KeyError: pass


build_impacts()
_dr = np.random.default_rng(21)
DUST = [(_dr.uniform(80, W - 140), _dr.uniform(300, 1500), _dr.uniform(2, 5), _dr.uniform(0, 6.28)) for _ in range(22)]


def camera(c, i, u):
    """a different camera move per shot (cycled): push, pan, pull, tilt, dutch"""
    m = i % 5; e = eio(u)
    c.translate(W / 2, 900)
    if m == 0: sc = 1.0 + 0.07 * e; c.scale(sc, sc)
    elif m == 1: c.scale(1.07, 1.07); c.translate(lerp(32, -32, e), 0)
    elif m == 2: sc = 1.09 - 0.08 * e; c.scale(sc, sc)
    elif m == 3: c.scale(1.07, 1.07); c.translate(0, lerp(40, -30, e))
    else: c.scale(1.05 + 0.03 * e, 1.05 + 0.03 * e); c.rotate(lerp(-1.6, 1.6, e))
    c.translate(-W / 2, -900)


def draw_shot(c, i, td):
    a, b, fn, k = CUTS[i]
    u = cl((td - a) / max(0.4, b - a))
    c.save(); camera(c, i, u)
    pop = eback(pr(td, a, 0.25), 2.2)                 # squash-stretch 'pop' on every cut
    c.translate(W / 2, 900); c.scale(lerp(1.04, 1.0, pop), lerp(0.96, 1.0, pop)); c.translate(-W / 2, -900)
    fn(c, td, u); c.restore()


def frame(t):
    surf = skia.Surface(W, H); c = surf.getCanvas()
    if t < 0.1:
        TNOW[0] = 0
        cover(c); finish(c, 0); return surf.makeImageSnapshot()
    td = math.floor(t * 12) / 12.0          # animate on twos (12 drawings / s)
    SEED[0] = int(t * 12); TNOW[0] = td
    i = max(j for j, cut in enumerate(CUTS) if cut[0] <= t) if t >= CUTS[0][0] else 0
    a = CUTS[i][0]
    # screen shake on impacts
    c.save()
    for ti, amp in IMPACTS:
        if 0 <= td - ti < 0.35:
            d = amp * (1 - (td - ti) / 0.35)
            c.translate(d * math.sin(td * 97), d * math.cos(td * 71))
    k = pr(td, a, 0.25)
    if i > 0 and k < 1:
        draw_shot(c, i - 1, a - 1 / 12)              # outgoing shot under the transition
        if i % 2:                                     # ink iris reveal
            r = 60 + eo(k) * 1250
            pth = circ(W / 2, 900, r)
            c.save(); c.clipPath(pth, doAntiAlias=True); draw_shot(c, i, td); c.restore()
            c.drawPath(pth, inkp(18, 555))
        else:                                         # slide-in from the right with an ink edge
            x0 = W * (1 - eo(k))
            c.save(); c.clipRect(skia.Rect.MakeXYWH(x0, 0, W, H)); c.translate(x0 * 0.35, 0); draw_shot(c, i, td); c.restore()
            line(c, x0, -20, x0, H + 20, 16, 556)
            for j in range(5): line(c, x0 + 30 + j * 26, 300 + j * 260, x0 + 160 + j * 26, 300 + j * 260, 5, 560 + j)
    else:
        draw_shot(c, i, td)
    for (x, y, r, p) in DUST:                         # drifting ink specks
        yy_ = (y - td * 18 + 40 * math.sin(td * 0.7 + p)) % 1300 + 260
        c.drawCircle(x + 14 * math.sin(td * 0.9 + p), yy_, r, P(INK, 0.22))
    c.restore()
    finish(c, t)
    subtitles(c, t)
    brand_badge(c, 880, 330, 56)
    return surf.makeImageSnapshot()


def design_sheet():
    surf = skia.Surface(W, H); c = surf.getCanvas(); SEED[0] = 1
    bg_fill(c, PAPER)
    text(c, 'DESIGN SHEET . FIRST MOON FLIGHTS', W / 2, 110, 'disp', 64, INK)
    man(c, 260, 520, 0.85, salt=1); man(c, 560, 520, 0.85, arm=1, look=1, salt=2)
    agent(c, 860, 600, 0.9, salt=3)
    rocket(c, 180, 1220, 0.6, flame=0.5, salt=4); moon(c, 480, 1100, 120, 5, False); plane(c, 820, 1080, 0.55, 0, 6)
    member_card(c, 540, 1450, 0.8, 'No. 1042', None, 0, 7)
    for i, col in enumerate([NIGHT, BLUE, SKY, MOONC, PAPER, INK, RED, SUN]):
        shape(c, rect(70 + i * 120, 1700, 100, 100), col, 5, False, 20 + i)
    finish(c, 0)
    return surf.makeImageSnapshot()


def main(argv):
    mode = argv[1]
    od = os.path.join(HERE, 'stills'); os.makedirs(od, exist_ok=True)
    if mode == 'sheet':
        design_sheet().save(os.path.join(od, 'design_sheet.png'), skia.kPNG); return
    if mode == 'board':   # one still per shot, numbered contact sheet
        from PIL import Image
        ims = []
        for (a, b, fn, k) in CUTS:
            tt = a + min(b - a, 3.0) * 0.75
            frame(tt).save('/tmp/claude-0/b.png', skia.kPNG); ims.append(Image.open('/tmp/claude-0/b.png').convert('RGB').resize((270, 480)))
        sheet = Image.new('RGB', (270 * 7, 480 * 3), (20, 20, 20))
        for i, im in enumerate(ims): sheet.paste(im, ((i % 7) * 270, (i // 7) * 480))
        sheet.save(os.path.join(od, 'board.png')); return
    if mode == 'still':
        for v in argv[2:]: frame(float(v)).save(os.path.join(od, 'f_%06.2f.png' % float(v)), skia.kPNG)
        return
    if mode == 'check':
        n = 0
        for f in range(0, int(DURATION * FPS), 5): frame(f / FPS)
        print('overflow strings:', sorted(set(OVER))); return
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
