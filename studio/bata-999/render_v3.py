"""OopsMyBusiness Hinglish reel v3: "Rs 999 wala dhokha" (Bata pricing).
Owner feedback on v2: too cartoon, too much movement, cheap/flat, transitions wrong.
v3 look: real stock footage (Mixkit free licence) in a rounded photo card on cream paper with grain, one bold
orange circle behind it, editorial condensed caps headline (second line on an orange block), clean overlays with
soft shadows (paper price tag, number plates, clipping, chips). Motion: slow Ken Burns inside the card, lines slide
up through a mask (easeOut ~0.35 s), straight cuts on the first syllable, no bounce, no shake, no confetti."""
import sys, os, math, json, time, subprocess
import numpy as np
import skia
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import render_bata as RB
from render_bata import P, S, rrect, poly, eo, eio, pr, cl, lerp, T, SUBS, KEY, W, H, FPS, INK, WHITE, brand_badge

DURATION = RB.DURATION
FD = '/home/claude/studio/fonts/'
FF = {'xc': '/home/claude/nextbignow-videos/fonts-docu/ArchivoXCond-Black.ttf', 'cb': FD + 'doc/ArchivoCond-Black.ttf',
      'ab': FD + 'doc/Archivo-Bold.ttf', 'as': FD + 'doc/Archivo-SemiBold.ttf', 'ser': FD + 'doc/InstrumentSerif-Italic.ttf',
      'pb': FD + 'hindi/Poppins-Bold.ttf', 'pxb': FD + 'hindi/Poppins-ExtraBold.ttf', 'psb': FD + 'hindi/Poppins-SemiBold.ttf'}
_T, _F = {}, {}


def font(k, s):
    key = (k, int(s * 4))
    if key not in _F:
        if k not in _T: _T[k] = skia.Typeface.MakeFromFile(FF[k])
        f = skia.Font(_T[k], s); f.setEdging(skia.Font.Edging.kAntiAlias); f.setSubpixel(True); _F[key] = f
    return _F[key]


def hx(s): return tuple(int(s[i:i + 2], 16) for i in (1, 3, 5))
PAPER = hx('#F6EFE3'); ACC = hx('#FF5A1F'); INK2 = hx('#1A1714'); MUTE = hx('#8A8178'); GRNK = hx('#16A34A'); HL = hx('#FFD43B')
CARD = (70, 640, 880, 720)                           # x, y, w, h  (inside the safe zone: right edge 950)


def text(c, s, x, y, k, sz, col, a=1.0, align='c', maxw=880, spacing=0.0):
    f = font(k, sz); w = f.measureText(s) + spacing * max(0, len(s) - 1)
    if w > maxw: sz *= maxw / w; f = font(k, sz); w = f.measureText(s) + spacing * max(0, len(s) - 1)
    xx = x - w / 2 if align == 'c' else (x if align == 'l' else x - w)
    if spacing:
        for ch in s: c.drawString(ch, xx, y, f, P(col, a)); xx += f.measureText(ch) + spacing
    else: c.drawString(s, xx, y, f, P(col, a))
    return w


def shadow(c, path, sigma=22, dy=18, a=0.28):
    p = P((40, 25, 10), a); p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, sigma))
    c.save(); c.translate(0, dy); c.drawPath(path, p); c.restore()


# ---- paper + grain ------------------------------------------------------------------------------
_rng = np.random.default_rng(3)
_g = (_rng.random((H // 2, W // 2)) * 255).astype(np.uint8)
_ga = np.zeros((H // 2, W // 2, 4), np.uint8); _ga[..., 0:3] = 60; _ga[..., 3] = (_g > 200) * 18
GRAIN = skia.Image.fromarray(np.ascontiguousarray(_ga), colorType=skia.kRGBA_8888_ColorType)


def paper(c, t):
    c.drawRect(skia.Rect.MakeXYWH(0, 0, W, H), P(PAPER))
    r = 560 + 8 * math.sin(t * 0.6)                                   # the one bold colour circle, breathing slowly
    c.drawCircle(540 + 10 * math.sin(t * 0.3), 1000, r, P(ACC))
    c.drawImageRect(GRAIN, skia.Rect.MakeXYWH(0, 0, W, H), skia.SamplingOptions())


# ---- clips ---------------------------------------------------------------------------------------
SEGS = json.load(open(os.path.join(HERE, 'work', 'segs.json')))
CW, CH = 968, 792


class Reader:
    def __init__(self, i): self.i = i; self.p = None; self.pos = -1; self.last = None

    def get(self, n):
        if self.p is None or n < self.pos or n > self.pos + 45:
            if self.p: self.p.kill()
            self.p = subprocess.Popen(['ffmpeg', '-nostdin', '-v', 'quiet', '-ss', '%.3f' % (n / FPS), '-i', os.path.join(HERE, 'segs', 's%02d.mp4' % self.i),
                                       '-f', 'rawvideo', '-pix_fmt', 'rgba', '-'], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
            self.pos = n - 1
        while self.pos < n:
            buf = self.p.stdout.read(CW * CH * 4)
            if len(buf) < CW * CH * 4: break
            self.last = buf; self.pos += 1
        a = np.frombuffer(self.last, np.uint8).reshape(CH, CW, 4)
        return skia.Image.fromarray(np.ascontiguousarray(a), colorType=skia.kRGBA_8888_ColorType)


_R = {}


def seg_at(t):
    return max(i for i, s in enumerate(SEGS) if s[0] <= t + 1e-6)


_FC = {}


def clip_frame(t):
    i = seg_at(t); t0 = SEGS[i][0]; n = int(round((t - t0) * FPS))
    if (i, n) not in _FC:
        if i not in _R: _R[i] = Reader(i)
        _FC.clear(); _FC[(i, n)] = _R[i].get(n)
    return _FC[(i, n)]


WORDS = ['₹999', 'LAST DIGIT 9', 'DISCOUNT?', 'BATA PRICING', 'LEFT → RIGHT', '₹1000', '999 999', '₹1 = ₹100?', 'SALE SALE', 'ROUND UP', 'SHARE']


def backdrop(c, t, bi):
    """behind the card: the same shot, huge + blurred + warm-dark (moves with the footage), an orange glow
    rising from the bottom, and one giant beat word drifting slowly through the lower third"""
    im = clip_frame(t)
    small = skia.Surface(216, 384); sc_ = small.getCanvas()
    z = 1.15 + 0.05 * math.sin(t * 0.25)
    sw = CH * 216 / 384 / z; src = skia.Rect.MakeXYWH((CW - sw) / 2, (CH - CH / z) / 2, sw, CH / z)
    sc_.drawImageRect(im, src, skia.Rect.MakeXYWH(0, 0, 216, 384), skia.SamplingOptions(skia.FilterMode.kLinear))
    snap = small.makeImageSnapshot()
    blur = skia.Surface(216, 384); bc = blur.getCanvas()
    bp = skia.Paint(); bp.setImageFilter(skia.ImageFilters.Blur(9, 9, skia.TileMode.kClamp))
    bc.drawImage(snap, 0, 0, skia.SamplingOptions(), bp)
    c.drawImageRect(blur.makeImageSnapshot(), skia.Rect.MakeXYWH(0, 0, W, H), skia.SamplingOptions(skia.FilterMode.kLinear))
    c.drawRect(skia.Rect.MakeXYWH(0, 0, W, H), P((18, 12, 8), 0.55))
    g = skia.Paint(AntiAlias=True)
    g.setShader(skia.GradientShader.MakeLinear([skia.Point(0, 1050), skia.Point(0, H)], [skia.Color4f(1, 0.35, 0.12, 0.0), skia.Color4f(1, 0.35, 0.12, 0.92)]))
    c.drawRect(skia.Rect.MakeXYWH(0, 0, W, H), g)
    c.drawImageRect(GRAIN, skia.Rect.MakeXYWH(0, 0, W, H), skia.SamplingOptions())


def card(c, t, box=None):
    X, Y, Wc, Hc = box or CARD
    i = seg_at(t); t0 = SEGS[i][0]; t1 = SEGS[i + 1][0] if i + 1 < len(SEGS) else DURATION
    im = clip_frame(t)
    u = cl((t - t0) / max(0.5, t1 - t0))
    z = 1.0 + 0.07 * eio(u)                                          # slow Ken Burns push
    dxp = (i % 2 * 2 - 1) * 20 * eio(u)
    sw, sh = Wc / z, Hc / z
    src = skia.Rect.MakeXYWH((CW - sw) / 2 + dxp, (CH - sh) / 2, sw, sh)
    path = rrect(X, Y, Wc, Hc, 34)
    shadow(c, path, 26, 22, 0.35)
    c.save(); c.clipPath(path, doAntiAlias=True)
    c.drawImageRect(im, src, skia.Rect.MakeXYWH(X, Y, Wc, Hc), skia.SamplingOptions(skia.FilterMode.kLinear))
    vg = skia.Paint(AntiAlias=True)                                   # soft vignette = film look
    vg.setShader(skia.GradientShader.MakeRadial(skia.Point(X + Wc / 2, Y + Hc / 2), Wc * 0.75, [skia.Color4f(0, 0, 0, 0), skia.Color4f(0, 0, 0, 0.32)], [0.55, 1.0]))
    c.drawRect(skia.Rect.MakeXYWH(X, Y, Wc, Hc), vg)
    if t - t0 < 0.12 and i > 0:                                       # 4-frame dip from white on an in-card cut
        c.drawRect(skia.Rect.MakeXYWH(X, Y, Wc, Hc), P(WHITE, 0.35 * (1 - (t - t0) / 0.12)))
    c.restore()
    c.drawPath(path, S(WHITE, 6))


# ---- type ---------------------------------------------------------------------------------------
def reveal_line(c, s, y, k, sz, col, block=None):
    """one condensed-caps line sliding up through a mask; optional colour block behind it"""
    if k <= 0: return
    f = font('xc', sz); w = f.measureText(s)
    if w > 900: sz *= 900 / w; f = font('xc', sz); w = f.measureText(s)
    e = eo(k)
    if block:
        bw = (w + 48) * eo(cl(k * 1.4))
        c.drawPath(rrect(540 - (w + 48) / 2, y - sz * 0.86, bw, sz * 1.04, 10), P(block))
    c.save(); c.clipRect(skia.Rect.MakeXYWH(0, y - sz * 0.95, W, sz * 1.18))
    if not block:
        sp = P((0, 0, 0), 0.55); sp.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 10))
        c.drawString(s, 540 - w / 2, y + (1 - e) * sz * 0.9 + 6, f, sp)
    c.drawString(s, 540 - w / 2, y + (1 - e) * sz * 0.9, f, P(col))
    c.restore()


def headline(c, t, l1, l2, t1, t2):
    reveal_line(c, l1, 478, pr(t, t1, 0.35), 104, WHITE)
    reveal_line(c, l2, 600, pr(t, t2 - 0.08, 0.4), 104, WHITE, block=ACC)


def kicker(c):
    text(c, 'PRICING TRICK  ·  EP 01', 70, 300, 'as', 26, (235, 225, 210), a=0.8, align='l', spacing=3)


def subtitles(c, t):
    for words, starts, a, b in SUBS:
        if a - 0.05 <= t < b:
            f = font('psb', 44); gap = 13
            ws = [f.measureText(w) for w in words]; tot = sum(ws) + gap * (len(ws) - 1)
            sc = min(1.0, 820 / tot)
            c.save(); c.translate(W / 2, 1462); c.scale(sc, sc)
            c.drawPath(rrect(-tot / 2 - 28, -50, tot + 56, 72, 36), P(INK2, 0.92))
            x = -tot / 2
            for w, st, ww in zip(words, starts, ws):
                key = any(q in w for q in KEY); on = t >= st - 0.05
                ka = pr(t, st - 0.08, 0.12)
                c.drawString(w, x, 6 * (1 - ka) if on else 0, f, P(HL if (key and on) else WHITE, 0.35 + 0.65 * ka))
                x += ww + gap
            c.restore(); return


# ---- overlays -------------------------------------------------------------------------------------
def tag(c, x, y, s_, sc=1.0, rot=0.0, strike=0.0, a=1.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(sc, sc)
    body = poly([(-150, -70), (190, -70), (190, 70), (-150, 70), (-200, 0)])
    shadow(c, body, 14, 14, 0.3 * a)
    c.drawLine(-182, 0, -225, -55, S((120, 100, 80), 4, a))
    c.drawPath(body, P((255, 253, 247), a))
    c.drawCircle(-160, 0, 12, P(hx('#D9CFC0'), a))
    text(c, s_, 25, 32, 'pxb', 92, INK2, a=a, maxw=300)
    if strike > 0: c.drawLine(-110, 34, -110 + 290 * eo(strike), -30, S(ACC, 12, a))
    c.restore()


def plate(c, x, y, w, h, a=1.0):
    pth = rrect(x - w / 2, y - h / 2, w, h, 26)
    shadow(c, pth, 18, 16, 0.3 * a); c.drawPath(pth, P(WHITE, a))


def chip(c, x, y, s_, k, col=INK2, tcol=WHITE, sz=36, font_k='ab'):
    if k <= 0: return
    e = eo(k); f = font(font_k, sz); w = f.measureText(s_) + 56
    c.save(); c.translate(x, y + (1 - e) * 30)
    pth = rrect(-w / 2, -sz * 0.95, w, sz * 1.6, sz * 0.8)
    shadow(c, pth, 10, 8, 0.25 * e); c.drawPath(pth, P(col, e)); text(c, s_, 0, sz * 0.32, font_k, sz, tcol, a=e)
    c.restore()


def marker_circle(c, cx, cy, rx, ry, k):
    if k <= 0: return
    pth = skia.Path()
    for j in range(73):
        a = math.radians(-100 + j * 5.2); wob = 1 + 0.04 * math.sin(j * 0.9)
        x, y = cx + rx * wob * math.cos(a), cy + ry * wob * math.sin(a)
        pth.moveTo(x, y) if j == 0 else pth.lineTo(x, y)
    m = skia.PathMeasure(pth, False); seg = skia.Path(); m.getSegment(0, m.getLength() * eio(k), seg, True)
    c.drawPath(seg, S(ACC, 11))


def big_price(c, x, y, sz, s_, col=INK2, split=None, fade=0.0):
    f = font('pxb', sz); w = f.measureText(s_); x0 = x - w / 2
    if split is None:
        c.drawString(s_, x0, y, f, P(col)); return x0, w
    a_, b_ = s_[:split], s_[split:]
    wa = f.measureText(a_)
    c.drawString(a_, x0, y, f, P(col)); c.drawString(b_, x0 + wa, y, f, P(lerp(0, 1, 1) and col, 1 - 0.75 * fade))
    return x0, w


def odometer(c, x, y, sz, A, B, k, col):
    f = font('pxb', sz); n = max(len(A), len(B))
    def pad(s_): return ('₹' + s_[1:].rjust(n - 1)) if s_[0] == '₹' else s_.rjust(n)
    A, B = pad(A), pad(B)
    wa = [f.measureText(ch) if ch != ' ' else 0 for ch in A]; wb = [f.measureText(ch) for ch in B]
    xa, xb = x - sum(wa) / 2, x - sum(wb) / 2
    for i in range(n):
        ki = eio(pr(k, (n - 1 - i) * 0.1, 0.6))
        cx = lerp(xa + sum(wa[:i]) + wa[i] / 2, xb + sum(wb[:i]) + wb[i] / 2, eio(k))
        if A[i] == B[i]:
            c.drawString(A[i], cx - f.measureText(A[i]) / 2, y, f, P(col)); continue
        c.save(); c.clipRect(skia.Rect.MakeXYWH(cx - sz, y - sz * 0.9, 2 * sz, sz * 1.1))
        if A[i] != ' ': c.drawString(A[i], cx - f.measureText(A[i]) / 2, y - ki * sz, f, P(col))
        c.drawString(B[i], cx - f.measureText(B[i]) / 2, y + (1 - ki) * sz, f, P(ACC if k >= 1 else col))
        c.restore()


# ==================================================================== beats
BEATS = []


def beat(start):
    def deco(fn): BEATS.append((start, fn)); return fn
    return deco


@beat(0.0)
def b1(c, t):
    headline(c, t, 'APNE JOOTE KA', 'PRICE TAG DEKHO', 0.0, T('प्राइस'))
    card(c, t)
    k = pr(t, 0.15, 0.45)
    tag(c, 790, lerp(560, 690, eo(k)), '₹999', 0.95, 6 + 2 * math.sin(t * 1.4), a=eo(k))


@beat(T('लास्ट') - 0.1)
def b2(c, t):
    headline(c, t, 'LAST DIGIT DEKHO', '9 HAI NA?', T('लास्ट') - 0.1, T('नाइन'))
    card(c, t)
    k = pr(t, T('लास्ट'), 0.4)
    c.save(); c.translate(0, (1 - eo(k)) * 40)
    plate(c, 540, 1235, 620, 210, eo(k))
    x0, w = big_price(c, 540, 1300, 170, '₹999')
    f = font('pxb', 170); lx = x0 + f.measureText('₹99') + f.measureText('9') / 2
    marker_circle(c, lx, 1240, 78, 98, pr(t, T('नाइन') - 0.05, 0.45))
    c.restore()


@beat(T('ये') - 0.1)
def b3(c, t):
    headline(c, t, 'YE DISCOUNT NAHI', '₹1 KA KHEL', T('ये') - 0.1, T('एक'))
    card(c, t)
    ks = pr(t, T('नहीं') - 0.05, 0.3)                             # strike through DISCOUNT
    if ks > 0:
        f = font('xc', 104); s_ = 'YE DISCOUNT NAHI'; w = min(900, f.measureText(s_)); x0 = 540 - w / 2
        a0 = x0 + f.measureText('YE ') * (w / f.measureText(s_)); a1 = a0 + f.measureText('DISCOUNT') * (w / f.measureText(s_))
        c.drawLine(a0 - 6, 440, a0 - 6 + (a1 - a0 + 12) * eo(ks), 440, S(ACC, 12))


@beat(T('ये', 3) - 0.1)
def b4(c, t):
    headline(c, t, 'ITNI PURANI TRICK KI', 'NAAM: BATA PRICING', T('ये', 3) - 0.1, T('बाटा'))
    card(c, t)
    k = pr(t, T('बाटा') - 0.15, 0.4)
    if k > 0:
        c.save(); c.translate(540, 1240 + (1 - eo(k)) * 40); c.rotate(-2)
        body = rrect(-360, -105, 720, 210, 6)
        shadow(c, body, 16, 14, 0.3 * eo(k)); c.drawPath(body, P(hx('#FBF6EA'), eo(k)))
        hk = pr(t, T('बाटा') + 0.1, 0.5)
        c.drawRect(skia.Rect.MakeXYWH(-300, -66, 600 * eio(hk), 70), P(HL, 0.85))
        text(c, '“Bata pricing”', 0, -12, 'ser', 74, INK2, a=eo(k))
        text(c, 'Rs 1,999 . not Rs 2,000', 0, 62, 'as', 34, MUTE, a=eo(k))
        c.restore()
    chip(c, 700, 1395, 'SOURCE: THE TRIBUNE', pr(t, T('बाटा') + 0.5, 0.35), INK2, WHITE, 26)


@beat(T('क्योंकि') - 0.1)
def b5(c, t):
    headline(c, t, 'DIMAAG PRICE', 'LEFT SE PADHTA HAI', T('क्योंकि') - 0.1, T('लेफ्ट'))
    card(c, t)
    k = pr(t, T('लेफ्ट') - 0.3, 0.4)
    if k > 0:
        c.save(); c.translate(0, (1 - eo(k)) * 40)
        plate(c, 540, 1235, 620, 210, eo(k))
        fade = pr(t, T('नौ', 2) - 0.2, 0.4)
        x0, w = big_price(c, 540, 1300, 170, '₹999', split=2, fade=fade)
        f = font('pxb', 170); wf = f.measureText('₹9')
        ks = pr(t, T('लेफ्ट'), 0.8)
        c.drawLine(x0, 1325, x0 + wf * eio(ks), 1325, S(ACC, 10))
        c.restore()
    kq = pr(t, T('नौ', 2) - 0.1, 0.4)
    if kq > 0:
        c.save(); c.translate(540, 730 + (1 - eo(kq)) * 20)
        bd = rrect(-250, -52, 500, 100, 50); shadow(c, bd, 12, 10, 0.3 * eo(kq)); c.drawPath(bd, P(WHITE, eo(kq)))
        text(c, '“nau sau kuch…”', 0, 18, 'ser', 60, INK2, a=eo(kq)); c.restore()


@beat(T('असल') - 0.1)
def b6(c, t):
    headline(c, t, 'ASAL MEIN?', 'POORE ₹1000', T('असल') - 0.1, T('पूरे'))
    card(c, t)
    k = pr(t, T('असल'), 0.4)
    c.save(); c.translate(0, (1 - eo(k)) * 40)
    plate(c, 540, 1235, 620, 210, eo(k))
    odometer(c, 540, 1300, 170, '₹999', '₹1000', pr(t, T('हज़ार') - 0.45, 0.7), INK2)
    c.restore()


@beat(T('ये', 4) - 0.1)
def b7(c, t):
    k = pr(t, T('ये', 4) - 0.1, 0.6)                              # giant 9 tucked behind the card
    f = font('xc', 980); w = f.measureText('9')
    c.save(); c.translate(0, (1 - eo(k)) * 120)
    c.drawString('9', 850 - w / 2, 1310 - 20 * eio(pr(t, T('ये', 4), 2.0)), f, P(ACC, eo(k)))
    c.restore()
    headline(c, t, 'YE 9 HAI', 'BADA CHAALAK', T('ये', 4) - 0.1, T('बड़ा'))
    card(c, t, box=(70, 640, 640, 720))


@beat(T('एक', 2) - 0.1)
def b8(c, t):
    headline(c, t, '₹1 KAM, LEKIN', 'FEEL: ₹100 SASTA', T('एक', 2) - 0.1, T('फ़ील'))
    card(c, t)
    k = pr(t, T('एक', 2), 0.4)
    c.save(); c.translate(0, (1 - eo(k)) * 40)
    plate(c, 540, 1250, 760, 220, eo(k))
    text(c, 'REAL', 210, 1218, 'ab', 32, MUTE, align='l', a=eo(k)); text(c, 'FEEL', 210, 1300, 'ab', 32, MUTE, align='l', a=eo(k))
    c.drawPath(rrect(310, 1192, 18, 34, 8), P(INK2, eo(k)))
    text(c, '₹1', 345, 1222, 'pxb', 38, INK2, align='l', a=eo(k))
    kf = pr(t, T('फ़ील'), 0.9)
    if kf > 0:
        c.drawPath(rrect(310, 1272, 18 + 430 * eio(kf), 34, 8), P(ACC))
        text(c, '₹100', 345 + 430 * eio(kf), 1302, 'pxb', 38, ACC, align='l')
    c.restore()


@beat(T('सेल') - 0.1)
def b9(c, t):
    headline(c, t, 'SALE MEIN', 'DOUBLE TRICK', T('सेल') - 0.1, T('डबल'))
    card(c, t)
    k = pr(t, T('उन्नीस') - 0.2, 0.4)
    if k > 0:
        tag(c, 470, 1240 + (1 - eo(k)) * 40, '₹1999', 1.0, -4, strike=pr(t, T('का', 3) - 0.1, 0.3), a=eo(k))
    ks = pr(t, T('नौ', 3) - 0.1, 0.35)
    if ks > 0:
        e = eo(ks)
        c.save(); c.translate(790, 1270); c.rotate(8); c.scale(0.85 + 0.15 * e, 0.85 + 0.15 * e)
        shadow(c, rrect(-130, -130, 260, 260, 130), 14, 12, 0.3 * e)
        c.drawCircle(0, 0, 130, P(ACC, e)); text(c, '₹999', 0, 22, 'pxb', 74, WHITE, a=e)
        c.restore()


@beat(T('टिप') - 0.1)
def b10(c, t):
    headline(c, t, 'TIP: 9 DIKHE TOH', 'UPAR ROUND KARO', T('टिप') - 0.1, T('ऊपर'))
    card(c, t)
    k = pr(t, T('हज़ार', 2) - 1.6, 0.4)
    if k > 0:
        c.save(); c.translate(0, (1 - eo(k)) * 40)
        plate(c, 540, 1235, 700, 190, eo(k))
        odometer(c, 500, 1290, 130, '₹999', '₹1000', pr(t, T('हज़ार', 2) - 0.45, 0.7), INK2)
        kt = pr(t, T('हज़ार', 2), 0.45)
        if kt > 0:
            c.drawCircle(820, 1240, 44 * eo(kt), P(GRNK))
            pth = skia.Path(); pth.moveTo(798, 1240); pth.lineTo(814, 1257); pth.lineTo(844, 1222)
            m = skia.PathMeasure(pth, False); sg = skia.Path(); m.getSegment(0, m.getLength() * eio(pr(kt, 0.4, 0.6)), sg, True)
            c.drawPath(sg, S(WHITE, 10))
        c.restore()


@beat(T('उस') - 0.1)
def b11(c, t):
    headline(c, t, 'US DOST KO BHEJO', 'COMMENT KARO', T('उस') - 0.1, T('तुमने'))
    card(c, t)
    chip(c, 540, 1290, 'SHARE  →', pr(t, T('भेजो') - 0.05, 0.35), INK2, WHITE, 40)
    k = pr(t, T('तुमने'), 0.4)
    if k > 0:
        e = eo(k)
        c.save(); c.translate(540, 1255 + (1 - e) * 40)
        body = rrect(-380, -95, 760, 190, 36); shadow(c, body, 16, 14, 0.3 * e); c.drawPath(body, P(WHITE, e))
        c.drawPath(poly([(-300, 90), (-250, 90), (-300, 140)]), P(WHITE, e))
        text(c, 'Kitni 999 wali', 0, -14, 'pxb', 52, INK2, a=e); text(c, 'cheezein li?', 0, 56, 'pxb', 52, ACC, a=e)
        c.restore()



# ==================================================================== explanation ON the image
def pill(c, x, y, s_, k, bg=WHITE, fg=INK2, sz=34, num=None, align='c'):
    sz = sz * 1.1
    if k <= 0: return
    e = eo(k); f = font('pb', sz); tw = f.measureText(s_); nw = sz * 1.25 if num else 0
    w = tw + 48 + nw; x0 = x - w / 2 if align == 'c' else x
    c.save(); c.translate(0, (1 - e) * 18)
    pth = rrect(x0, y - sz * 0.95, w, sz * 1.6, sz * 0.8)
    shadow(c, pth, 10, 8, 0.3 * e); c.drawPath(pth, P(bg, e))
    if num:
        c.drawCircle(x0 + 14 + nw / 2, y - sz * 0.15, sz * 0.58, P(ACC, e))
        text(c, num, x0 + 14 + nw / 2, y + sz * 0.16, 'pb', sz * 0.8, WHITE, a=e)
    text(c, s_, x0 + 24 + nw + tw / 2, y + sz * 0.3, 'pb', sz, fg, a=e, maxw=4000)
    c.restore()


def callout(c, t, px, py, lx, ly, s_, k, bg=WHITE, fg=INK2, sz=34):
    """dot on the thing in the footage -> line -> label"""
    if k <= 0: return
    e = eo(k); pu = 1 + 0.18 * math.sin(t * 5)
    c.drawCircle(px, py, 28 * pu * e, S(WHITE, 4, 0.55 * e))
    c.drawCircle(px, py, 12 * e, P(WHITE, e)); c.drawCircle(px, py, 6 * e, P(ACC, e))
    kl = eo(pr(k, 0.15, 0.45))
    if kl > 0: c.drawLine(px, py, lerp(px, lx, kl), lerp(py, ly, kl), S(WHITE, 4, e))
    pill(c, lx, ly + sz * 0.3, s_, pr(k, 0.45, 0.55), bg, fg, sz)


def arrow_down(c, x, y, k, col=WHITE):
    if k <= 0: return
    e = eo(k); c.drawLine(x, y, x, y + 46 * e, S(col, 6, e))
    c.drawPath(poly([(x - 14, y + 34 * e), (x + 14, y + 34 * e), (x, y + 56 * e)]), P(col, e))


def ann(c, t, i):
    if i == 0:
        callout(c, t, 300, 1130, 300, 1270, 'price tag kahan hai?', pr(t, 0.5, 0.6))
    elif i == 1:
        f = font('pxb', 170); w = f.measureText('₹999'); x9 = 540 - w / 2 + f.measureText('₹99') + f.measureText('9') / 2
        k = pr(t, T('नाइन') + 0.15, 0.35)
        pill(c, x9 - 40, 1010, 'LAST DIGIT', k, ACC, WHITE, 32); arrow_down(c, x9, 1040, k)
    elif i == 2:
        pill(c, 330, 735, 'DISCOUNT? NAHI', pr(t, T('नहीं') - 0.05, 0.3), WHITE, ACC, 36)
        k = pr(t, T('एक') - 0.05, 0.4)
        if k > 0:
            e = eo(k); c.save(); c.translate(0, (1 - e) * 30)
            plate(c, 540, 1250, 700, 160, e)
            f = font('pxb', 72); parts = [('₹1000 ', INK2), ('− ₹1', ACC), (' = ₹999', INK2)]
            tw = sum(f.measureText(p) for p, _ in parts); x = 540 - tw / 2
            for p, col in parts: c.drawString(p, x, 1276, f, P(col, e)); x += f.measureText(p)
            c.restore()
    elif i == 3:
        if t < SEGS[4][0]:
            for j, (px, py, lab) in enumerate(((240, 880, '₹1,999'), (560, 800, '₹999'), (800, 960, '₹2,999'))):
                callout(c, t, px, py, px, py - 95, lab, pr(t, T('ट्रिक') + j * 0.3, 0.6), WHITE, INK2, 36)
            pill(c, 510, 1290, 'har price ke end mein 99', pr(t, T('पुरानी'), 0.4), INK2, WHITE, 36)
    elif i == 4:
        f = font('pxb', 170); w = f.measureText('₹999'); x0 = 540 - w / 2; wf = f.measureText('₹9')
        k1 = pr(t, T('लेफ्ट') + 0.3, 0.35); k2 = pr(t, T('नौ', 2) - 0.2, 0.35)
        pill(c, x0 + wf / 2, 1080, 'PADHA', k1, ACC, WHITE, 30); arrow_down(c, x0 + wf / 2, 1100, k1)
        pill(c, x0 + wf + (w - wf) / 2, 1080, 'SKIP', k2, (90, 86, 80), WHITE, 30); arrow_down(c, x0 + wf + (w - wf) / 2, 1100, k2, (200, 195, 188))
    elif i == 5:
        pill(c, 760, 1100, '+ sirf ₹1', pr(t, T('हज़ार') + 0.35, 0.35), ACC, WHITE, 36)
    elif i == 6:
        pill(c, 390, 1300, '9 = "sasta hai" signal', pr(t, T('चालाक'), 0.4), WHITE, INK2, 34)
    elif i == 7:
        callout(c, t, 470, 1060, 300, 740, 'asli bachat: sirf ₹1', pr(t, T('एक', 2) + 0.4, 0.7))
    elif i == 8:
        pill(c, 120, 720, 'TRICK 1: SALE', pr(t, T('सेल'), 0.35), WHITE, INK2, 34, align='l')
        pill(c, 120, 800, 'TRICK 2: ₹999', pr(t, T('नौ', 3) - 0.1, 0.35), ACC, WHITE, 34, align='l')
    elif i == 9:
        pill(c, 110, 720, '9 dikha?', pr(t, T('अगला') - 0.05, 0.35), WHITE, INK2, 34, num='1', align='l')
        pill(c, 110, 800, '+₹1 jodo', pr(t, T('ऊपर') - 0.05, 0.35), WHITE, INK2, 34, num='2', align='l')
        pill(c, 110, 880, 'asli price: ₹1000', pr(t, T('राउंड') + 0.2, 0.35), WHITE, INK2, 34, num='3', align='l')


CUTS = [(s, BEATS[i + 1][0] if i + 1 < len(BEATS) else DURATION + 5, fn) for i, (s, fn) in enumerate(BEATS)]


def cover(c):
    backdrop(c, 0.6, 0)
    reveal_line(c, '₹999 = ₹1000?', 478, 1, 118, WHITE)
    reveal_line(c, 'BATA PRICING TRICK', 600, 1, 104, WHITE, block=ACC)
    card(c, 0.6)
    tag(c, 790, 690, '₹999', 0.95, 6)
    kicker(c); brand_badge(c, 880, 300, 56)


def frame(t):
    surf = skia.Surface(W, H); c = surf.getCanvas()
    if t < 0.1:
        cover(c); return surf.makeImageSnapshot()
    i = max(j for j, cut in enumerate(CUTS) if cut[0] <= t)
    backdrop(c, t, i)
    CUTS[i][2](c, t)
    ann(c, t, i)
    subtitles(c, t)
    kicker(c); brand_badge(c, 880, 300, 56)
    return surf.makeImageSnapshot()


def main(argv):
    mode = argv[1]; od = os.path.join(HERE, 'stills3'); os.makedirs(od, exist_ok=True)
    if mode == 'still':
        from PIL import Image
        ims = []
        for v in argv[2:]:
            frame(float(v)).save(os.path.join(od, '_s.png'), skia.kPNG); ims.append(Image.open(os.path.join(od, '_s.png')).convert('RGB').resize((360, 640)))
        sheet = Image.new('RGB', (360 * min(6, len(ims)), 640 * ((len(ims) + 5) // 6)))
        for j, im in enumerate(ims): sheet.paste(im, ((j % 6) * 360, (j // 6) * 640))
        sheet.save(os.path.join(od, 'sheet.png')); return
    if mode == 'nframes': print(int(round(DURATION * FPS))); return
    f0, f1, out = int(argv[2]), int(argv[3]), argv[4]
    cmd = ['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', '%dx%d' % (W, H), '-r', str(FPS),
           '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-preset', 'slow', '-b:v', '12M', '-maxrate', '16M', '-bufsize', '24M',
           '-profile:v', 'high', '-level', '4.2', '-threads', '2', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', out + '.tmp.mp4']
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE); st = time.time()
    for f in range(f0, f1):
        p.stdin.write(frame(f / FPS).toarray().tobytes())
        if (f - f0) % 150 == 0: print('frame %d/%d %.1fs' % (f - f0, f1 - f0, time.time() - st), flush=True)
    p.stdin.close(); p.wait()
    if p.returncode == 0: os.replace(out + '.tmp.mp4', out)
    print('done', out, time.time() - st)


if __name__ == '__main__':
    main(sys.argv)
