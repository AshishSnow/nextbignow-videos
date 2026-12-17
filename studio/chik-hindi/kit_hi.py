"""(kit from moon reel) Pan Am's First Moon Flights Club (1964-1991).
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
# locked riso palette (8): accents = MARI marigold + BRICK
PAPER, INK, MARI, BRICK, TEAL, SKY, LEAF, ROSE = map(hx, ['#F3E6CC', '#23202E', '#F6A928', '#CE4A34', '#168080', '#96CED6', '#5E9646', '#E8788C'])
NIGHT, BLUE, MOONC, RED, SUN = INK, TEAL, PAPER, BRICK, MARI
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


SH = [12, 12]
_d = np.zeros((12, 12, 4), np.uint8); _yy, _xx = np.mgrid[0:12, 0:12]; _d[((_xx - 6) ** 2 + (_yy - 6) ** 2) < 7] = (35, 32, 46, 40)
HALF_IMG = skia.Image.fromarray(_d, colorType=skia.kRGBA_8888_ColorType)
HALF_PAINT = skia.Paint(); HALF_PAINT.setShader(HALF_IMG.makeShader(skia.TileMode.kRepeat, skia.TileMode.kRepeat, skia.SamplingOptions()))  # long-shadow direction (light from top-left)


def shape(c, path, fill, w=6, shadow=True, salt=0, a=1.0, ink=True, sh_col=None):
    if a < 1: c.saveLayer(None, skia.Paint(Alphaf=a))
    if shadow:
        c.save(); c.translate(12, 12); c.drawPath(path, P(sh_col or TEAL, 0.9)); c.restore()
    if fill is not None:
        c.drawPath(path, P(fill))
        c.save(); c.clipPath(path, doAntiAlias=True)          # riso halftone inside fills
        b = path.getBounds(); c.drawRect(b, HALF_PAINT); c.restore()
    if ink:
        c.drawPath(path, inkp(w, salt, dev=1.6, seg=20))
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



# ---- Hindi text via PIL + raqm (proper Devanagari shaping) --------------------------
from PIL import Image as PImage, ImageDraw, ImageFont
HF = {'xb': '/home/claude/studio/fonts/hindi/Mukta-ExtraBold.ttf', 'b': '/home/claude/studio/fonts/hindi/Mukta-Bold.ttf', 'disp': '/home/claude/studio/fonts/hindi/Baloo2.ttf'}
_HC = {}


def himg(s, k='xb', sz=80, col=INK, stroke=0, scol=INK):
    key = (s, k, int(sz), col, stroke, scol)
    if key in _HC: return _HC[key]
    f = ImageFont.truetype(HF[k], int(sz), layout_engine=ImageFont.Layout.RAQM)
    if k == 'disp':
        try: f.set_variation_by_axes([800])
        except Exception: pass
    bb = f.getbbox(s, stroke_width=stroke, anchor='ls')
    wv, hv = bb[2] - bb[0] + 8, bb[3] - bb[1] + 8
    im = PImage.new('RGBA', (wv, hv), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((4 - bb[0], 4 - bb[1]), s, font=f, fill=col + (255,), stroke_width=stroke, stroke_fill=scol + (255,), anchor='ls')
    arr = np.array(im); img = skia.Image.fromarray(arr, colorType=skia.kRGBA_8888_ColorType)
    _HC[key] = (img, wv, hv, -bb[1] + 4)
    return _HC[key]


def htext(c, s, x, y, sz=80, col=INK, k='xb', stroke=0, scol=INK, a=1.0, maxw=880, align='c'):
    img, wv, hv, base = himg(s, k, sz, col, stroke, scol)
    sc = min(1.0, maxw / wv)
    m = c.getTotalMatrix(); gsx = abs(m.getScaleX()) or 1
    xx = x - wv * sc / 2 if align == 'c' else (x - wv * sc if align == 'r' else x)
    r = m.mapRect(skia.Rect.MakeXYWH(xx, y - base * sc, wv * sc, hv * sc))
    if r.left() < SAFE_L or r.right() > SAFE_R:
        g = m.mapXY(x, 0); half = min(g.x() - SAFE_L, SAFE_R - g.x()) / gsx
        sc = min(sc, max(0.2, (2 * half if align == 'c' else (SAFE_R - SAFE_L) / gsx) / wv))
        xx = x - wv * sc / 2 if align == 'c' else xx
    c.drawImageRect(img, skia.Rect.MakeXYWH(xx, y - base * sc, wv * sc, hv * sc), skia.SamplingOptions(skia.FilterMode.kLinear), skia.Paint(Alphaf=a))
    return wv * sc
