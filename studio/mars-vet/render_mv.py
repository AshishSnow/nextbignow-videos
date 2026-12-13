"""OopsMyBusiness Short - The candy company that owns your vet (Mars Inc.).
Editorial 'grey paper' kinetic-type style: textured paper, elegant serif + clean sans words revealed one by one,
red accents, drawn generic objects (no logos, company names set in our own type), counters, ring, loop diagram,
chapter timeline line, O. badge, title on frame 1."""
import sys, os, math, json, re, time, subprocess
import numpy as np
import skia
sys.path.insert(0, '/home/claude/studio')
from doc_kit import brand_badge

HERE = os.path.dirname(os.path.abspath(__file__))
W, H, FPS = 1080, 1920, 30
F = '/home/claude/studio/fonts/'
FONTS = {'sans': F + 'doc/Archivo-SemiBold.ttf', 'bold': F + 'doc/Archivo-Bold.ttf', 'it': F + 'doc/InstrumentSerif-Italic.ttf',
         'ser': F + 'doc/InstrumentSerif-Regular.ttf', 'cond': F + 'doc/ArchivoCond-Black.ttf', 'type': F + 'ttf/SpecialElite.ttf',
         'condb': F + 'doc/ArchivoCond-Bold.ttf'}
_TF, _FC = {}, {}


def font(k, s):
    key = (k, int(s * 4))
    if key not in _FC:
        if k not in _TF: _TF[k] = skia.Typeface.MakeFromFile(FONTS[k])
        f = skia.Font(_TF[k], s); f.setEdging(skia.Font.Edging.kAntiAlias); f.setSubpixel(True); _FC[key] = f
    return _FC[key]


INK = (38, 34, 32); RED = (206, 56, 40); GREY = (120, 118, 114); PAPER = (214, 213, 208); WHITE = (248, 246, 240)
GOLD = (222, 170, 60); GREEN = (96, 140, 98); BLUE = (70, 110, 190)
CANDY = [(214, 48, 40), (246, 196, 40), (52, 112, 200), (64, 160, 80), (238, 128, 40), (120, 72, 46)]


def P(rgb, a=1.0):
    p = skia.Paint(AntiAlias=True); p.setColor(skia.Color4f(rgb[0] / 255, rgb[1] / 255, rgb[2] / 255, max(0, min(1, a)))); return p


def S(rgb, w, a=1.0):
    p = P(rgb, a); p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(w)
    p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join); return p


def cl(x, a=0.0, b=1.0): return max(a, min(b, x))
def eo(x): x = cl(x); return 1 - (1 - x) ** 3
def eio(x): x = cl(x); return x * x * (3 - 2 * x)
def eback(x, s=1.8): x = cl(x); return 1 + (s + 1) * (x - 1) ** 3 + s * (x - 1) ** 2
def pr(t, a, d): return cl((t - a) / d)
def lerp(a, b, k): return a + (b - a) * k
def mixc(a, b, k): return tuple(int(lerp(a[i], b[i], k)) for i in range(3))
def dk(c, k=0.72): return tuple(int(v * k) for v in c)


# ---------------------------------------------------------------- words / timing
WT = json.load(open(os.path.join(HERE, 'work', 'align.json')))
TOK = []
for w, a, b in WT:
    for piece in re.findall(r"[a-z0-9]+", w.lower().replace("'", "")):
        TOK.append((piece, a, b))


def ph(text_, after=0.0, end=False):
    q = re.findall(r"[a-z0-9]+", text_.lower().replace("'", ""))
    for i in range(len(TOK) - len(q) + 1):
        if TOK[i][1] + 1e-6 < after: continue
        if all(TOK[i + j][0] == q[j] for j in range(len(q))):
            return TOK[i + len(q) - 1][2] if end else TOK[i][1]
    raise KeyError(text_)


END = WT[-1][2] + 0.5
DURATION = END + 1.8

# ---------------------------------------------------------------- paper
rng = np.random.default_rng(7)


def _paper():
    h, w = H + 120, W + 120
    base = np.zeros((h, w), np.float32)
    # fibres: horizontal streak noise + fine grain
    n1 = rng.standard_normal((h // 3 + 1, w // 18 + 1)).astype(np.float32)
    n1 = np.kron(n1, np.ones((3, 18), np.float32))[:h, :w]
    n2 = rng.standard_normal((h, w)).astype(np.float32)
    yy, xx = np.mgrid[0:h, 0:w]
    vig = ((xx - w / 2) / (w * 0.75)) ** 2 + ((yy - h / 2) / (h * 0.7)) ** 2
    base = 0.0 + n1 * 3.2 + n2 * 4.5 - vig * 38
    rgb = np.stack([PAPER[0] + base, PAPER[1] + base, PAPER[2] + base * 1.02], -1)
    rgba = np.dstack([np.clip(rgb, 0, 255).astype(np.uint8), np.full((h, w), 255, np.uint8)])
    return skia.Image.fromarray(rgba, colorType=skia.kRGBA_8888_ColorType)


PAPER_IMG = _paper()
GRAIN = []
for i in range(4):
    g = rng.integers(0, 255, (H // 2, W // 2), dtype=np.uint8)
    a = np.where(rng.random((H // 2, W // 2)) < 0.06, 22, 0).astype(np.uint8)
    GRAIN.append(skia.Image.fromarray(np.dstack([g, g, g, a]), colorType=skia.kRGBA_8888_ColorType))
LINS = skia.SamplingOptions(skia.FilterMode.kLinear)


def paper(c, t):
    dx = 30 * math.sin(t * 0.21); dy = 30 * math.cos(t * 0.17)
    c.drawImage(PAPER_IMG, -60 + dx, -60 + dy, LINS)
    c.drawImageRect(GRAIN[int(t * 12) % 4], skia.Rect.MakeXYWH(0, 0, W, H), LINS, skia.Paint(Alphaf=0.6))


# ---------------------------------------------------------------- type
def word_w(wd, st, sz):
    return font(st, sz).measureText(wd)


def line(c, t, items, cy, sz=64, gap=None, ax=W / 2, rise=18, fade=0.22):
    """items: [(word, style, colour, t_appear)] -> words appear one by one, centred as a full line."""
    gap = gap if gap is not None else sz * 0.26
    ws = [word_w(w, st, sz * (1.18 if st in ('it', 'ser') else 1.0)) for w, st, col, ta in items]
    tot = sum(ws) + gap * (len(ws) - 1); x = ax - tot / 2
    for (w, st, col, ta), ww in zip(items, ws):
        k = pr(t, ta - 0.08, fade)
        if k > 0:
            s = sz * (1.18 if st in ('it', 'ser') else 1.0)
            c.drawString(w, x, cy + rise * (1 - eo(k)), font(st, s), P(col, eo(k)))
        x += ww + gap


def ctext(c, s, cx, cy, st, sz, col, a=1.0):
    f = font(st, sz); c.drawString(s, cx - f.measureText(s) / 2, cy, f, P(col, a))


def L(text_, st='sans', col=INK, after=0.0, key=None):
    """build line items: each word gets its spoken time."""
    out = []; t0 = after
    for wd in text_.split():
        k = re.sub(r"[^a-z0-9]", "", wd.lower().replace("'", ""))
        stl, cc = st, col
        if wd.startswith('*'): wd = wd[1:]; stl = 'it'
        if wd.startswith('!'): wd = wd[1:]; cc = RED
        if wd.startswith('^'): wd = wd[1:]; stl = 'it'; cc = RED
        try:
            ta = ph(k, t0) if k else t0
            t0 = ta
        except KeyError:
            ta = t0 + 0.12
        out.append((wd, stl, cc, ta))
    return out


# ---------------------------------------------------------------- drawn objects (generic)
def shadow_paint(a=0.25, blur=14, dy=10):
    p = skia.Paint(AntiAlias=True)
    p.setImageFilter(skia.ImageFilters.DropShadow(0, dy, blur, blur, skia.Color4f(0, 0, 0, a)))
    return p


def candy(c, x, y, r, col, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot)
    c.drawOval(skia.Rect.MakeXYWH(-r + 3, -r * 0.62 + 8, 2 * r, 1.24 * r), P((0, 0, 0), 0.18))
    c.drawOval(skia.Rect.MakeXYWH(-r, -r * 0.62, 2 * r, 1.24 * r), P(dk(col, 0.78)))
    c.drawOval(skia.Rect.MakeXYWH(-r * 0.9, -r * 0.6, 1.8 * r, 1.08 * r), P(col))
    c.drawOval(skia.Rect.MakeXYWH(-r * 0.55, -r * 0.48, r * 0.7, r * 0.3), P((255, 255, 255), 0.45))
    c.restore()


CANDY_PILE = []
_r = np.random.default_rng(3)
for i in range(70):
    ang = _r.uniform(0, math.pi); rad = _r.uniform(0, 1) ** 0.6
    CANDY_PILE.append((math.cos(ang) * 300 * rad, -math.sin(ang) * 170 * rad, CANDY[i % 6], _r.uniform(-40, 40), _r.uniform(0, 0.9)))
CANDY_PILE.sort(key=lambda p: p[1])


def candy_pile(c, cx, cy, k, t, sc=1.0):
    for i, (x, y, col, rot, d) in enumerate(sorted(CANDY_PILE, key=lambda p: -p[1])):
        kk = pr(k, d * 0.6, 0.4)
        if kk <= 0: continue
        fy = (1 - eo(kk)) * -700
        candy(c, cx + x * sc, cy + y * sc + fy, 34 * sc, col, rot + 120 * (1 - kk))


def bar_choc(c, x, y, s, a=1.0, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-200, -60, 400, 120), 14, 14), P((0, 0, 0), 0.2 * a))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-206, -72, 400, 120), 14, 14), P((96, 56, 36), a))
    for i in range(5):
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-196 + i * 78, -62, 70, 100), 8, 8), P((122, 74, 48), a))
        c.drawLine(-190 + i * 78, -56, -136 + i * 78, -56, S((160, 110, 80), 4, a))
    # wrapper (generic, no text)
    c.drawRect(skia.Rect.MakeXYWH(-26, -80, 220, 136), P((36, 92, 168), a))
    c.drawRect(skia.Rect.MakeXYWH(-26, -80, 220, 136), S(dk((36, 92, 168)), 4, a))
    c.drawRect(skia.Rect.MakeXYWH(-26, -24, 220, 26), P((246, 200, 60), a))
    c.restore()


def bill_stack(c, x, y, s, a=1.0):
    """isometric banded stack of $ bills"""
    c.save(); c.translate(x, y); c.scale(s, s)
    top = skia.Path(); top.moveTo(0, -60); top.lineTo(120, 0); top.lineTo(0, 60); top.lineTo(-120, 0); top.close()
    lf = skia.Path(); lf.moveTo(-120, 0); lf.lineTo(0, 60); lf.lineTo(0, 120); lf.lineTo(-120, 60); lf.close()
    rt = skia.Path(); rt.moveTo(120, 0); rt.lineTo(0, 60); rt.lineTo(0, 120); rt.lineTo(120, 60); rt.close()
    c.drawPath(lf, P((205, 210, 196), a)); c.drawPath(rt, P((178, 186, 170), a))
    for i in range(1, 8):
        c.drawLine(-120, i * 7.5, 0, 60 + i * 7.5, S((150, 158, 140), 1.2, a)); c.drawLine(120, i * 7.5, 0, 60 + i * 7.5, S((140, 148, 130), 1.2, a))
    c.drawPath(top, P((196, 208, 184), a)); c.drawPath(top, S((120, 134, 112), 2, a))
    inner = skia.Path(); inner.moveTo(0, -42); inner.lineTo(84, 0); inner.lineTo(0, 42); inner.lineTo(-84, 0); inner.close()
    c.drawPath(inner, S((110, 136, 104), 3, a))
    # band
    band = skia.Path(); band.moveTo(-30, -45); band.lineTo(90, 15); band.lineTo(90, 75); band.lineTo(60, 90); band.lineTo(60, 30); band.lineTo(-60, -30); band.close()
    c.drawPath(band, P((232, 190, 80), a))
    c.drawCircle(0, 0, 16, S((110, 136, 104), 3, a))
    c.restore()


def pallet(c, cx, cy, k, s=1.0):
    """bundles drop onto a pallet, layer by layer"""
    c.save(); c.translate(cx, cy); c.scale(s, s)
    # pallet
    pl = skia.Path(); pl.moveTo(-370, 60); pl.lineTo(0, 245); pl.lineTo(370, 60); pl.lineTo(0, -125); pl.close()
    c.drawPath(pl, P((176, 128, 80), cl(k * 3))); c.drawPath(pl, S((120, 84, 50), 4, cl(k * 3)))
    n = 0
    for z in range(3):
        for i in range(3):
            for j in range(3):
                kk = pr(k, 0.05 + n * 0.028, 0.16); n += 1
                if kk <= 0: continue
                x = (i - j) * 120; y = (i + j) * 60 - 120 - z * 60
                bill_stack(c, x, y - 300 * (1 - eo(kk)), 1.0, cl(kk * 2))
    c.restore()


def hospital(c, x, y, s, a=1.0, sign=None, col=RED):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-150, -110, 300, 220), 10, 10), P((0, 0, 0), 0.16 * a))
    c.drawRect(skia.Rect.MakeXYWH(-160, -130, 320, 230), P(WHITE, a)); c.drawRect(skia.Rect.MakeXYWH(-160, -130, 320, 230), S(INK, 5, a))
    c.drawRect(skia.Rect.MakeXYWH(-180, -160, 360, 34), P(col, a)); c.drawRect(skia.Rect.MakeXYWH(-180, -160, 360, 34), S(INK, 5, a))
    for i in range(4):
        for j in range(2):
            if i in (1, 2) and j == 1: continue
            c.drawRect(skia.Rect.MakeXYWH(-130 + i * 70, -100 + j * 80, 46, 50), P((168, 196, 220), a)); c.drawRect(skia.Rect.MakeXYWH(-130 + i * 70, -100 + j * 80, 46, 50), S(INK, 3, a))
    c.drawRect(skia.Rect.MakeXYWH(-34, 10, 68, 90), P((120, 150, 175), a)); c.drawRect(skia.Rect.MakeXYWH(-34, 10, 68, 90), S(INK, 4, a))
    # cross on roof
    c.drawCircle(0, -205, 46, P(WHITE, a)); c.drawCircle(0, -205, 46, S(INK, 5, a))
    c.drawRect(skia.Rect.MakeXYWH(-10, -230, 20, 50), P(col, a)); c.drawRect(skia.Rect.MakeXYWH(-25, -215, 50, 20), P(col, a))
    if sign:
        f = font('cond', 30); c.drawString(sign, -f.measureText(sign) / 2, -133, f, P(WHITE, a))
    c.restore()


def mini_hosp(c, x, y, s, col, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawRect(skia.Rect.MakeXYWH(-30, -22, 60, 44), P(WHITE, a)); c.drawRect(skia.Rect.MakeXYWH(-30, -22, 60, 44), S(INK, 3, a))
    c.drawRect(skia.Rect.MakeXYWH(-34, -30, 68, 10), P(col, a))
    c.drawRect(skia.Rect.MakeXYWH(-4, -14, 8, 22), P(col, a)); c.drawRect(skia.Rect.MakeXYWH(-11, -7, 22, 8), P(col, a))
    c.restore()


def bowl(c, x, y, s, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    for i in range(16):
        bx = -80 + (i % 8) * 22 + (i // 8) * 10; by = -40 - (i // 8) * 18 - 8 * math.sin(i)
        c.drawCircle(bx, by, 14, P((150, 98, 56), a)); c.drawCircle(bx - 3, by - 4, 4, P((200, 150, 100), a))
    pth = skia.Path(); pth.moveTo(-120, -30); pth.lineTo(120, -30); pth.lineTo(95, 40); pth.lineTo(-95, 40); pth.close()
    c.drawPath(pth, P(RED, a)); c.drawPath(pth, S(INK, 5, a))
    c.drawLine(-110, -12, 110, -12, S(WHITE, 4, 0.5 * a))
    c.restore()


def siren(c, x, y, s, t, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    for i in range(5):
        ang = math.radians(-160 + i * 35); fl = 0.5 + 0.5 * math.sin(t * 10 + i)
        c.drawLine(90 * math.cos(ang), -20 + 90 * math.sin(ang), 130 * math.cos(ang), -20 + 130 * math.sin(ang), S(RED, 8, a * fl))
    dome = skia.Path(); dome.addArc(skia.Rect.MakeXYWH(-60, -80, 120, 120), 180, 180); dome.lineTo(60, 10); dome.lineTo(-60, 10); dome.close()
    c.drawPath(dome, P(BLUE, a)); c.drawPath(dome, S(INK, 5, a))
    c.drawOval(skia.Rect.MakeXYWH(-36, -60, 26, 40), P((255, 255, 255), 0.5 * a))
    c.drawRect(skia.Rect.MakeXYWH(-80, 10, 160, 30), P(INK, a))
    c.restore()


def paw(c, x, y, s, col, a=1.0, rot=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.drawOval(skia.Rect.MakeXYWH(-32, -10, 64, 52), P(col, a))
    for (px, py, r) in ((-40, -32, 15), (-14, -52, 15), (14, -52, 15), (40, -32, 15)):
        c.drawOval(skia.Rect.MakeXYWH(px - r, py - r * 1.2, 2 * r, 2.4 * r), P(col, a))
    c.restore()


def card(c, x, y, w, h, title, sub, k, accent=RED, tilt=0.0, t=0.0):
    """company card: our own type, no logos. subtle 3D tilt + drop."""
    if k <= 0: return
    e = eback(k, 1.4)
    c.save(); c.translate(x, y + 80 * (1 - eo(k))); c.rotate(tilt + 1.5 * math.sin(t * 1.2)); c.scale(0.85 + 0.15 * e, 0.85 + 0.15 * e)
    c.saveLayer(None, skia.Paint(Alphaf=cl(k * 2)))
    r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), 22, 22)
    c.drawRRect(r, shadow_paint(0.3, 18, 14)); c.drawRRect(r, P(WHITE))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, 18), 9, 9), P(accent))
    c.drawRect(skia.Rect.MakeXYWH(-w / 2, -h / 2 + 9, w, 9), P(accent))
    ctext(c, title, 0, 12, 'cond', 92 if len(title) < 8 else 76, INK)
    ctext(c, sub.upper(), 0, h / 2 - 34, 'type', 26, GREY)
    c.restore(); c.restore()


def stamp(c, s, x, y, k, rot=-8, col=RED, sz=58):
    if k <= 0: return
    e = 1 + 0.6 * (1 - eo(k))
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(e, e)
    f = font('cond', sz); w = f.measureText(s)
    r = skia.Rect.MakeXYWH(-w / 2 - 22, -sz * 0.92, w + 44, sz * 1.22)
    c.drawRect(r, S(col, 6, cl(k * 2))); c.drawString(s, -w / 2, 0, f, P(col, cl(k * 2)))
    c.restore()


def tag(c, s, x, y, k, col=INK, bg=WHITE, sz=30):
    if k <= 0: return
    f = font('type', sz); w = f.measureText(s)
    c.save(); c.translate(x, y + 20 * (1 - eo(k)))
    c.drawRect(skia.Rect.MakeXYWH(-w / 2 - 16, -sz - 6, w + 32, sz + 22), P(bg, cl(k * 2)))
    c.drawString(s, -w / 2, 0, f, P(col, cl(k * 2))); c.restore()


def ring(c, cx, cy, r, k, col=RED, w=10, start=-90):
    if k <= 0: return
    pth = skia.Path(); pth.addArc(skia.Rect.MakeXYWH(cx - r, cy - r, 2 * r, 2 * r), start, 359.9 * k)
    c.drawPath(pth, S(col, w))


def money_fmt(v, dec=0):
    return '{:,.{}f}'.format(v, dec)


def globe(c, cx, cy, r, t, a=1.0):
    c.drawCircle(cx, cy, r, P(WHITE, 0.55 * a)); c.drawCircle(cx, cy, r, S(INK, 4, a))
    for i in range(-2, 3):
        c.drawOval(skia.Rect.MakeXYWH(cx - r, cy + i * r * 0.36 - r * 0.06, 2 * r, r * 0.12), S(INK, 1.5, 0.3 * a))
    for i in range(6):
        ph_ = (t * 0.3 + i / 6) % 1.0; wv = r * math.cos(ph_ * math.pi)
        c.drawOval(skia.Rect.MakeXYWH(cx - abs(wv), cy - r, 2 * abs(wv), 2 * r), S(INK, 1.5, 0.3 * a))


# dots = clinics scattered across the globe (deterministic)
_r2 = np.random.default_rng(11)
GLOBE_DOTS = []
while len(GLOBE_DOTS) < 120:
    x, y = _r2.uniform(-1, 1, 2)
    if x * x + y * y < 0.86: GLOBE_DOTS.append((x, y, _r2.uniform(0, 1)))


# ---------------------------------------------------------------- scenes
def T(s, after=0.0): return ph(s, after)


SC = []


def scene(t0, t1):
    def deco(fn): SC.append((t0, t1, fn)); return fn
    return deco


# chapters for the timeline line
CHAPS = [('HOOK', 0.0), ('MARS', T('mars')), ('$9.1B', T('in 2017')), ('BANFIELD', T('they already')), ('3,000', T('today')),
         ('THE LOOP', T('and heres the loop')), ('$50B', T('sales went')), ('CHECK', T('so next time'))]


@scene(0.0, T("its also"))
def s_hook(c, t, lt):
    line(c, t, L('You know the company that makes', 'sans'), 520, 58)
    line(c, t, L('*M&Ms and *Snickers?', 'sans', INK, T('m')), 610, 70)
    candy_pile(c, W / 2, 1180, pr(t, 0.05, 1.6), t)
    if t > T('snickers') - 0.1:
        k = eback(pr(t, T('snickers') - 0.1, 0.35)); bar_choc(c, W / 2 + 40, 830 + 60 * (1 - k), 0.9 * k, rot=-8 + 3 * math.sin(t * 2))


@scene(T("its also"), T('mars'))
def s_vet(c, t, lt):
    t0 = T("its also")
    line(c, t, L("It's also the", 'sans', INK, t0), 500, 58)
    line(c, t, L("!biggest ^vet business", 'cond', INK, T('biggest')), 610, 92)
    line(c, t, L('in America.', 'ser', INK, T('in america')), 700, 64)
    # candy pile slides left, hospital rises
    kk = eio(pr(t, t0, 0.6))
    c.save(); c.translate(-190 * kk, 60 * kk); c.scale(1 - 0.35 * kk, 1 - 0.35 * kk)
    candy_pile(c, W / 2, 1180, 1.0, t); c.restore()
    kh = eback(pr(t, T('vet') - 0.1, 0.5))
    if kh > 0:
        hospital(c, W / 2 + 160, 1170 + 40 * (1 - kh), 1.15 * kh, a=cl(kh * 2))
        ring(c, W / 2 + 160, 1060, 300, pr(t, T('vet'), 1.2), RED, 7)
    # arrow candy -> vet
    ka = pr(t, T('business'), 0.5)
    if ka > 0:
        pth = skia.Path(); pth.moveTo(300, 1300); pth.quadTo(420, 1420, 560 * 1.0, 1330)
        m = skia.PathMeasure(pth, False); seg = skia.Path(); m.getSegment(0, m.getLength() * ka, seg, True)
        p = S(INK, 6); p.setPathEffect(skia.DashPathEffect.Make([16, 12], -t * 40)); c.drawPath(seg, p)


@scene(T('mars'), T('in 2017'))
def s_mars(c, t, lt):
    t0 = T('mars')
    k = eback(pr(t, t0 - 0.05, 0.45))
    c.save(); c.translate(W / 2, 720); c.scale(0.6 + 0.4 * k, 0.6 + 0.4 * k)
    ctext(c, 'Mars,', -10, 0, 'it', 230, INK, cl(k * 2))
    c.restore()
    ctext(c, 'INCORPORATED', W / 2, 800, 'condb', 50, GREY, pr(t, T('incorporated'), 0.3))
    c.drawLine(W / 2 - 230 * pr(t, t0 + 0.2, 0.5), 840, W / 2 + 230 * pr(t, t0 + 0.2, 0.5), 840, S(RED, 5))
    # two facts
    kf = pr(t, T('family'), 0.35)
    if kf > 0:
        c.save(); c.translate(W / 2 - 200, 1080 + 30 * (1 - eo(kf)))
        # house/family icon
        hp_ = skia.Path(); hp_.moveTo(-80, -10); hp_.lineTo(0, -80); hp_.lineTo(80, -10); hp_.lineTo(60, -10); hp_.lineTo(60, 70); hp_.lineTo(-60, 70); hp_.lineTo(-60, -10); hp_.close()
        c.drawPath(hp_, P(WHITE, kf)); c.drawPath(hp_, S(INK, 6, kf))
        c.drawCircle(-18, 20, 14, P(RED, kf)); c.drawCircle(20, 26, 11, P(INK, kf))
        c.restore()
        tag(c, 'FAMILY-OWNED', W / 2 - 200, 1240, kf)
    ks = pr(t, T('no stock'), 0.35)
    if ks > 0:
        c.save(); c.translate(W / 2 + 200, 1080 + 30 * (1 - eo(ks)))
        pth = skia.Path(); pts = [(-90, 40), (-50, 0), (-20, 20), (20, -40), (50, -10), (90, -60)]
        pth.moveTo(*pts[0]); [pth.lineTo(*p) for p in pts[1:]]
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-110, -90, 220, 160), 14, 14), P(WHITE, ks))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-110, -90, 220, 160), 14, 14), S(INK, 5, ks))
        c.drawPath(pth, S(GREEN, 7, ks))
        kx = pr(t, T('buy'), 0.25)
        if kx > 0:
            c.drawLine(-120, -100, -120 + 240 * kx, -100 + 180 * kx, S(RED, 12)); c.drawLine(120, -100, 120 - 240 * kx, -100 + 180 * kx, S(RED, 12))
        c.restore()
        tag(c, 'NO STOCK TO BUY', W / 2 + 200, 1240, ks)


@scene(T('in 2017'), T('they already'))
def s_vca(c, t, lt):
    t0 = T('in 2017')
    line(c, t, L('In 2017, they paid', 'sans', INK, t0), 500, 56)
    kn = pr(t, T('9'), 1.4)
    if kn > 0:
        v = 9.1 * eo(kn)
        ctext(c, '$' + money_fmt(v, 1) + ' BILLION', W / 2, 640, 'cond', 112, RED, cl(kn * 3))
    pallet(c, W / 2, 1110, pr(t, T('9') - 0.1, 2.0), 0.95)
    kc = pr(t, T('vca') - 0.15, 0.45)
    line(c, t, L('for *one vet chain.', 'sans', INK, T('for one')), 740, 52)
    if kc > 0:
        card(c, W / 2, 1050, 520, 300, 'VCA', 'animal hospitals . 2017', kc, RED, -4, t)


@scene(T('they already'), T('then blue'))
def s_banfield(c, t, lt):
    t0 = T('they already')
    line(c, t, L('They already owned', 'sans', INK, t0), 500, 56)
    card(c, W / 2, 680, 560, 200, 'BANFIELD', 'pet hospitals', pr(t, T('banfield') - 0.1, 0.45), BLUE, 3, t)
    kn = pr(t, T('over'), 1.5)
    ctext(c, 'OVER ' + money_fmt(1000 * eo(kn)), W / 2, 905, 'cond', 84, RED, cl(kn * 3))
    # grid of 40 mini hospitals = 25 each
    for i in range(40):
        kk = pr(t, T('over') + i * 0.035, 0.25)
        if kk <= 0: continue
        x = 190 + (i % 8) * 100; y = 1010 + (i // 8) * 86
        mini_hosp(c, x, y + 20 * (1 - eo(kk)), 0.95 * eback(kk), BLUE, cl(kk * 2))
    tag(c, '1 ICON = 25 HOSPITALS', W / 2, 1470, pr(t, T('hospitals', T('over')), 0.3), GREY, PAPER, 24)


@scene(T('then blue'), T('today'))
def s_bluepearl(c, t, lt):
    t0 = T('then blue')
    line(c, t, L('Then', 'sans', INK, t0), 500, 56)
    card(c, W / 2, 680, 580, 200, 'BLUEPEARL', 'emergency . specialty', pr(t, T('blue') - 0.05, 0.45), (40, 120, 200), -3, t)
    ks = eback(pr(t, T('about'), 0.45))
    if ks > 0: siren(c, W / 2, 1090, 1.5 * ks, t, cl(ks * 2))
    kn = pr(t, T('100'), 0.9)
    ctext(c, 'ABOUT ' + money_fmt(100 * eo(kn)), W / 2, 1300, 'cond', 92, RED, cl(kn * 3))
    line(c, t, L('*emergency hospitals.', 'sans', INK, T('emergency')), 1390, 54)


@scene(T('today'), T('and heres'))
def s_3000(c, t, lt):
    t0 = T('today')
    line(c, t, L('Today?', 'it', INK, t0), 520, 70)
    cx, cy, r = W / 2, 1010, 330
    kg = pr(t, t0, 0.5)
    globe(c, cx, cy, r * 0.82, t, kg)
    kd = pr(t, T('nearly'), 2.4)
    for i, (x, y, d) in enumerate(GLOBE_DOTS):
        if kd > d * 0.9:
            kk = cl((kd - d * 0.9) * 8); c.drawCircle(cx + x * r * 0.78, cy + y * r * 0.78, 9 * eback(kk), P(RED, 0.9))
    ring(c, cx, cy, r + 30, pr(t, T('nearly'), 2.6), RED, 12)
    kn = pr(t, T('3'), 1.6)
    c.save(); c.translate(0, 0)
    f = font('cond', 150); s = money_fmt(3000 * eo(kn))
    w = f.measureText(s); rr = skia.Rect.MakeXYWH(cx - w / 2 - 24, cy - 130, w + 48, 170)
    c.drawRRect(skia.RRect.MakeRectXY(rr, 18, 18), P(WHITE, 0.92 * cl(kn * 3))); c.drawString(s, cx - w / 2, cy + 10, f, P(INK, cl(kn * 3)))
    c.restore()
    line(c, t, L('vet hospitals *worldwide', 'condb', INK, T('vet hospitals')), 1450, 52)


LOOP = [('DOG FOOD', 'pedigree', 'bowl'), ('VET VISIT', 'banfield', 'hosp'), ('MIDNIGHT ER', 'blue pearl', 'siren')]


@scene(T('and heres'), T('sales went'))
def s_loop(c, t, lt):
    t0 = T('and heres')
    line(c, t, L("And here's the !loop.", 'sans', INK, t0), 500, 64)
    cx, cy, R0 = W / 2, 1090, 320
    # rotating loop arrows
    ka = pr(t, T('loop'), 0.8)
    if ka > 0:
        for i in range(3):
            st = -90 + i * 120 + 22 + t * 20
            pth = skia.Path(); pth.addArc(skia.Rect.MakeXYWH(cx - R0, cy - R0, 2 * R0, 2 * R0), st, 76 * ka)
            p = S(GREY, 6); c.drawPath(pth, p)
            ang = math.radians(st + 76 * ka); hx, hy = cx + R0 * math.cos(ang), cy + R0 * math.sin(ang)
            c.save(); c.translate(hx, hy); c.rotate(math.degrees(ang) + 90)
            hd = skia.Path(); hd.moveTo(0, 0); hd.lineTo(-20, -14); hd.lineTo(-20, 14); hd.close()
            c.rotate(-90); c.drawPath(hd, P(GREY, ka)); c.restore()
    # centre MARS
    kc = eback(pr(t, T('loop'), 0.5))
    if kc > 0:
        c.drawCircle(cx, cy, 130 * kc, shadow_paint(0.3, 16, 10)); c.drawCircle(cx, cy, 130 * kc, P(RED))
        f = font('cond', 72 * kc); c.drawString('MARS', cx - f.measureText('MARS') / 2, cy + 26 * kc, f, P(WHITE))
    for i, (lab, key, ic) in enumerate(LOOP):
        ang = math.radians(-90 + i * 120)
        x, y = cx + R0 * math.cos(ang), cy + R0 * math.sin(ang)
        tk = T(key, t0); k = eback(pr(t, tk - 0.35, 0.45))
        if k <= 0: continue
        c.drawCircle(x, y, 118 * k, shadow_paint(0.25, 14, 8)); c.drawCircle(x, y, 118 * k, P(WHITE)); c.drawCircle(x, y, 118 * k, S(INK, 5))
        if ic == 'bowl': bowl(c, x, y + 20, 0.62 * k)
        elif ic == 'hosp': hospital(c, x, y + 30, 0.36 * k, sign=None, col=BLUE)
        else: siren(c, x, y + 20, 0.62 * k, t)
        lx, ly = ((x + 250, y + 12) if i == 0 else (x, y + 160)); ctext(c, lab, lx, ly, 'condb', 36, INK, cl(k * 2))
        # "MARS." beat: line from node to centre flashes
        tm = T('mars', tk); km = pr(t, tm - 0.05, 0.3)
        if km > 0:
            p = S(RED, 7, 0.9); p.setPathEffect(skia.DashPathEffect.Make([18, 12], -t * 60))
            c.drawLine(lerp(x, cx, 0.36 * km) if False else x + (cx - x) * 0.38, y + (cy - y) * 0.38, x + (cx - x) * (0.38 + 0.3 * km), y + (cy - y) * (0.38 + 0.3 * km), p)
            sx, sy = [(x - 235, y + 14), (x + 60, y - 150), (x - 60, y - 150)][i]; stamp(c, 'MARS', sx, sy, km, -10 + i * 9, RED, 40)
    # spoken words as small caption under heading
    if t > T('your dog') - 0.1:
        cur = None
        for (a, s_) in ((T('your dog'), 'Your dog eats *Pedigree.'), (T('get sick'), 'Gets sick? *Banfield.'), (T('emergency', T('get sick')), 'Midnight emergency? *BluePearl.')):
            if t >= a - 0.1: cur = (a, s_)
        line(c, t, L(cur[1], 'sans', GREY, cur[0] - 0.1), 590, 44)


@scene(T('sales went'), T('they didnt'))
def s_sales(c, t, lt):
    t0 = T('sales went')
    line(c, t, L('Sales went from', 'sans', INK, t0), 500, 56)
    base = 1380; x1, x2, bw = 330, 750, 230
    k1 = eo(pr(t, T('13'), 0.7)); h1 = 13 / 50 * 640 * k1
    k2 = eo(pr(t, T('50'), 1.0)); h2 = 640 * k2
    c.drawLine(140, base, 940, base, S(INK, 5))
    for i in range(1, 5):
        c.drawLine(140, base - i * 160, 940, base - i * 160, S(GREY, 2, 0.25))
    if k1 > 0:
        c.drawRect(skia.Rect.MakeXYWH(x1 - bw / 2, base - h1, bw, h1), P(GREY)); c.drawRect(skia.Rect.MakeXYWH(x1 - bw / 2, base - h1, bw, h1), S(INK, 4))
        ctext(c, '$' + money_fmt(13 * k1) + 'B', x1, base - h1 - 24, 'cond', 72, INK)
        ctext(c, '1994', x1, base + 56, 'type', 38, INK, pr(t, T('1994'), 0.3))
    if k2 > 0:
        c.drawRect(skia.Rect.MakeXYWH(x2 - bw / 2, base - h2, bw, h2), P(RED)); c.drawRect(skia.Rect.MakeXYWH(x2 - bw / 2, base - h2, bw, h2), S(INK, 4))
        ctext(c, '$' + money_fmt(50 * k2) + 'B', x2, base - h2 - 24, 'cond', 92, RED)
        ctext(c, 'NOW (ABOUT)', x2, base + 56, 'type', 38, INK)
        # paw prints marching up the red bar
        for j in range(4):
            if k2 > 0.3 + j * 0.15: paw(c, x2 - 40 + (j % 2) * 80, base - 90 - j * 140, 0.6, WHITE, 0.85, 10)
    kk = pr(t, T('to around'), 0.6)
    if kk > 0:
        pth = skia.Path(); pth.moveTo(x1 + 60, base - h1 - 110); pth.quadTo(520, 640, x2 - 120, 700)
        m = skia.PathMeasure(pth, False); seg = skia.Path(); m.getSegment(0, m.getLength() * kk, seg, True)
        c.drawPath(seg, S(RED, 6));
        if kk >= 1:
            ctext(c, '~4x', 520, 650, 'it', 80, RED)


@scene(T('they didnt'), T('so next'))
def s_follow(c, t, lt):
    t0 = T('they didnt')
    line(c, t, L("They didn't just sell *candy.", 'sans', INK, t0), 500, 56)
    line(c, t, L('They followed the !money...', 'sans', INK, T('they followed')), 590, 56)
    line(c, t, L("right into your pet's ^checkup.", 'sans', INK, T('right into')), 680, 56)
    # candy pile bottom-left, hospital top-right, bills travel along path
    c.save(); c.translate(250, 1400); c.scale(0.55, 0.55); candy_pile(c, 0, 0, 1.0, t); c.restore()
    hospital(c, 800, 1060, 0.85, a=pr(t, t0, 0.4))
    pth = skia.Path(); pth.moveTo(300, 1260); pth.cubicTo(380, 900, 560, 1300, 680, 1110)
    m = skia.PathMeasure(pth, False); Lm = m.getLength()
    kp = pr(t, T('followed'), 0.7)
    seg = skia.Path(); m.getSegment(0, Lm * kp, seg, True)
    p = S(INK, 5, 0.7); p.setPathEffect(skia.DashPathEffect.Make([14, 12], -t * 50)); c.drawPath(seg, p)
    if t > T('money') - 0.2:
        for i in range(7):
            u = ((t - T('money')) * 0.35 + i / 7) % 1.0
            pos, tan = m.getPosTan(Lm * u)
            c.save(); c.translate(pos.x(), pos.y()); c.rotate(math.degrees(math.atan2(tan.y(), tan.x())))
            c.drawRect(skia.Rect.MakeXYWH(-34, -18, 68, 36), P((196, 208, 184))); c.drawRect(skia.Rect.MakeXYWH(-34, -18, 68, 36), S((110, 136, 104), 3))
            f = font('cond', 26); c.drawString('$', -7, 10, f, P((90, 120, 90))); c.restore()
    kc = pr(t, T('checkup'), 0.4)
    if kc > 0:
        # clipboard with checkmarks
        c.save(); c.translate(820, 1370 + 30 * (1 - eo(kc))); c.rotate(6)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-90, -110, 180, 220), 12, 12), shadow_paint(0.25))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-90, -110, 180, 220), 12, 12), P(WHITE))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-90, -110, 180, 220), 12, 12), S(INK, 5))
        c.drawRect(skia.Rect.MakeXYWH(-40, -126, 80, 32), P(INK))
        for j in range(3):
            kk = pr(t, T('checkup') + 0.15 + j * 0.15, 0.2)
            c.drawLine(-60, -50 + j * 60, -44 + 12 * kk, -34 + j * 60, S(RED, 7, kk)); c.drawLine(-44, -34 + j * 60, -44 + 26 * kk, -66 + j * 60, S(RED, 7, kk))
            c.drawLine(0, -50 + j * 60, 60, -50 + j * 60, S(GREY, 5))
        c.restore()


@scene(T('so next'), 999)
def s_end(c, t, lt):
    t0 = T('so next')
    line(c, t, L("So next time you're at the vet...", 'sans', INK, t0), 500, 52)
    line(c, t, L('^check who owns it.', 'it', INK, T('check')), 620, 96)
    hospital(c, W / 2, 1130, 1.25, a=pr(t, t0, 0.4), sign='YOUR LOCAL VET', col=GREY)
    # magnifier sweeps to the sign
    km = eio(pr(t, T('check'), 0.7))
    if km > 0:
        mx = lerp(200, W / 2 + 20, km); my = lerp(1500, 930, km)
        c.drawLine(mx + 70, my + 70, mx + 160, my + 160, S(INK, 22))
        c.drawCircle(mx, my, 100, P(WHITE, 0.35)); c.drawCircle(mx, my, 100, S(INK, 12))
    kt = pr(t, T('owns'), 0.4)
    tag(c, 'OWNED BY:  ?', W / 2, 1400, kt, INK, WHITE, 34)
    ks = pr(t, END + 0.1, 0.35)
    stamp(c, 'MARS?', W / 2 + 230, 1390, ks, -12, RED, 56)
    ctext(c, 'SOURCES: FORTUNE (2024), STUDENT DOCTOR NETWORK (2025)', W / 2, 1490, 'type', 20, GREY, pr(t, END, 0.4))


def timeline(c, t):
    x0, x1, y = 90, 790, 318
    c.drawLine(x0, y, x1, y, S(INK, 4, 0.2))
    fr = cl(t / END); c.drawLine(x0, y, x0 + (x1 - x0) * fr, y, S(INK, 4, 0.85))
    cur = max(i for i, (_, tt) in enumerate(CHAPS) if t >= tt - 0.2)
    for i, (lab, tt) in enumerate(CHAPS):
        x = x0 + (x1 - x0) * cl(tt / END); on = t >= tt - 0.2
        c.drawCircle(x, y, 10 if i == cur else 7, P(RED if i == cur else (INK if on else PAPER)))
        c.drawCircle(x, y, 10 if i == cur else 7, S(INK, 3))
    lab = CHAPS[cur][0]; ctext(c, lab, x0 + 60, y - 22, 'type', 24, RED)
    c.drawCircle(x0 + (x1 - x0) * fr, y, 6 + 2 * math.sin(t * 8), P(RED))


def cover(c):
    paper(c, 0.0)
    ctext(c, 'The', W / 2, 520, 'it', 110, INK)
    ctext(c, 'CANDY COMPANY', W / 2, 650, 'cond', 128, RED)
    ctext(c, 'that owns your', W / 2, 760, 'it', 110, INK)
    ctext(c, 'VET', W / 2, 920, 'cond', 190, INK)
    candy_pile(c, W / 2 - 170, 1340, 1.0, 0.0, 0.62)
    hospital(c, W / 2 + 200, 1250, 0.9)
    ring(c, W / 2 + 200, 1170, 230, 0.8, RED, 7, -60)
    brand_badge(c, 880, 330, 56)


def frame(t):
    surf = skia.Surface(W, H); c = surf.getCanvas()
    if t < 0.1:
        cover(c); return surf.makeImageSnapshot()
    paper(c, t)
    for (t0, t1, fn) in SC:
        a_in = pr(t, t0 - 0.05, 0.25); a_out = 1 - pr(t, t1 - 0.12, 0.22)
        a = min(a_in, a_out) if t0 > 0 else a_out
        if a <= 0: continue
        lt = t - t0
        c.save()
        sc_ = 1.0 + 0.025 * cl(lt / max(0.5, t1 - t0))  # slow push-in
        c.translate(W / 2, 1000); c.scale(sc_, sc_); c.translate(-W / 2, -1000)
        c.translate(0, 26 * (1 - eo(a_in)) if t0 > 0 else 0)
        if a < 1: c.saveLayer(None, skia.Paint(Alphaf=a))
        fn(c, t, lt)
        if a < 1: c.restore()
        c.restore()
    timeline(c, t)
    brand_badge(c, 880, 330, 56)
    return surf.makeImageSnapshot()


def main(argv):
    mode = argv[1]
    if mode == 'still':
        od = os.path.join(HERE, 'stills'); os.makedirs(od, exist_ok=True)
        for v in argv[2:]:
            frame(float(v)).save(os.path.join(od, 'f_%06.2f.png' % float(v)), skia.kPNG)
        return
    if mode == 'nframes': print(int(round(DURATION * FPS))); return
    f0, f1, out = int(argv[2]), int(argv[3]), argv[4]
    cmd = ['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', '%dx%d' % (W, H), '-r', str(FPS),
           '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-preset', 'slow', '-crf', '14',
           '-profile:v', 'high', '-level', '4.2', '-threads', '2', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE); st = time.time()
    for f in range(f0, f1):
        p.stdin.write(frame(f / FPS).toarray().tobytes())
        if (f - f0) % 150 == 0: print('frame %d/%d %.1fs' % (f - f0, f1 - f0, time.time() - st), flush=True)
    p.stdin.close(); p.wait(); print('done', out, time.time() - st)


if __name__ == '__main__':
    main(sys.argv)
