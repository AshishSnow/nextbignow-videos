"""Long-form documentary kit (16:9, 1920x1080) in the reference style: dark blurred footage backgrounds,
floating rounded cards with soft shadows, glowing numbers, black chapter slides, date headings, timelines,
bar/line charts, paper quote cards with a highlighter sweep. Calm motion: easeOut entrances, slow push-ins."""
import os, math, json, subprocess
import numpy as np
import skia

W, H, FPS = 1920, 1080, 30
HERE = os.path.dirname(os.path.abspath(__file__))
FD = '/home/claude/studio/fonts/'
FF = {'xb': FD + 'docu2/Montserrat-ExtraBold.ttf', 'b': FD + 'docu2/Montserrat-Bold.ttf', 'sb': FD + 'docu2/Montserrat-SemiBold.ttf',
      'ser': FD + 'docu2/SourceSerif-Regular.ttf', 'sers': FD + 'docu2/SourceSerif-Semibold.ttf',
      'im': FD + 'docu2/Inter-Medium.ttf', 'ib': FD + 'docu2/Inter-Bold.ttf'}
_T, _F = {}, {}


def font(k, s):
    key = (k, int(s * 4))
    if key not in _F:
        if k not in _T: _T[k] = skia.Typeface.MakeFromFile(FF[k])
        f = skia.Font(_T[k], s); f.setEdging(skia.Font.Edging.kAntiAlias); f.setSubpixel(True); _F[key] = f
    return _F[key]


def hx(s): return tuple(int(s[i:i + 2], 16) for i in (1, 3, 5))
WHITE = (255, 255, 255); BLACK = (0, 0, 0); INK = hx('#111214'); GREY = hx('#9AA0A6'); DIM = hx('#5F6368')
GREEN = hx('#3DDC84'); RED = hx('#FF4D4D'); YEL = hx('#F5C542'); BLUE = hx('#3B82F6'); PAPER = hx('#FBFAF6'); HL = hx('#FFE066')
ORANGE = hx('#FF8A3D')


def P(col, a=1.0):
    p = skia.Paint(AntiAlias=True); p.setColor(skia.Color(col[0], col[1], col[2], int(255 * max(0, min(1, a))))); return p


def S(col, w, a=1.0):
    p = P(col, a); p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(w); p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join); return p


def cl(x, a=0.0, b=1.0): return max(a, min(b, x))
def lerp(a, b, t): return a + (b - a) * t
def eo(t): t = cl(t); return 1 - (1 - t) ** 3
def eio(t): t = cl(t); return 3 * t * t - 2 * t * t * t
def pr(t, a, d): return cl((t - a) / d) if d > 0 else float(t >= a)


def rrect(x, y, w, h, r):
    p = skia.Path(); p.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r)); return p


def shadow(c, path, sigma=24, dy=18, a=0.5):
    p = P((0, 0, 0), a); p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, sigma))
    c.save(); c.translate(0, dy); c.drawPath(path, p); c.restore()


def text(c, s, x, y, k, sz, col, a=1.0, align='c', track=0.0, maxw=1800, glow=None):
    f = font(k, sz); w = f.measureText(s) + track * max(0, len(s) - 1)
    if w > maxw: sz *= maxw / w; f = font(k, sz); w = f.measureText(s) + track * max(0, len(s) - 1)
    x0 = x - w / 2 if align == 'c' else (x if align == 'l' else x - w)
    def draw(paint):
        if track:
            xx = x0
            for ch in s: c.drawString(ch, xx, y, f, paint); xx += f.measureText(ch) + track
        else: c.drawString(s, x0, y, f, paint)
    if glow:
        g = P(glow, 0.55 * a); g.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, sz * 0.18)); draw(g)
    draw(P(col, a))
    return w


def tw(s, k, sz, track=0.0):
    f = font(k, sz); return f.measureText(s) + track * max(0, len(s) - 1)


# ---------------------------------------------------------------- footage
class Reader:
    """sequential ffmpeg reader for one clip at 1280x720 (cover-cropped)"""
    def __init__(self, src, w=1280, h=720):
        self.src, self.w, self.h = src, w, h; self.p = None; self.pos = -1; self.last = None; self.ss = 0.0

    def get(self, sec, ss=0.0):
        n = int(round(sec * FPS))
        if self.p is None or ss != self.ss or n < self.pos or n > self.pos + 45:
            if self.p: self.p.kill()
            self.ss = ss
            dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', self.src], capture_output=True, text=True).stdout or 10)
            start = (ss + n / FPS) % max(1.0, dur - 0.5)
            self.p = subprocess.Popen(['ffmpeg', '-nostdin', '-v', 'quiet', '-stream_loop', '-1', '-ss', '%.3f' % start, '-i', self.src, '-vf',
                                       f'scale={self.w}:{self.h}:force_original_aspect_ratio=increase,crop={self.w}:{self.h},fps={FPS},eq=contrast=1.05:saturation=1.08',
                                       '-f', 'rawvideo', '-pix_fmt', 'rgba', '-'], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
            self.pos = n - 1
        while self.pos < n:
            buf = self.p.stdout.read(self.w * self.h * 4)
            if len(buf) < self.w * self.h * 4: break
            self.last = buf; self.pos += 1
        if self.last is None: self.last = bytes(self.w * self.h * 4)
        return skia.Image.fromarray(np.frombuffer(self.last, np.uint8).reshape(self.h, self.w, 4).copy(), colorType=skia.kRGBA_8888_ColorType)


_R = {}


def clip(name, sec, ss=0.0):
    key = name
    if key not in _R: _R[key] = Reader(os.path.join(HERE, 'clips', 'v%s.mp4' % name))
    return _R[key].get(sec, ss)


_STILL = {}


def still(path):
    if path not in _STILL:
        _STILL[path] = skia.Image.open(path)
    return _STILL[path]


def cover_src(im, w, h, z=1.0, px=0.0, py=0.0):
    iw, ih = im.width(), im.height(); ar = w / h
    if iw / ih > ar: sh = ih / z; sw = sh * ar
    else: sw = iw / z; sh = sw / ar
    x = (iw - sw) / 2 + px * (iw - sw) / 2; y = (ih - sh) / 2 + py * (ih - sh) / 2
    return skia.Rect.MakeXYWH(x, y, sw, sh)


def backdrop(c, im, t=0.0, dark=0.62, sat=0.35, z=1.12):
    """the reference look: the same image huge, blurred, desaturated, dark + vignette"""
    small = skia.Surface(240, 135); sc = small.getCanvas()
    sc.drawImageRect(im, cover_src(im, 240, 135, z + 0.03 * math.sin(t * 0.2)), skia.Rect.MakeXYWH(0, 0, 240, 135), skia.SamplingOptions(skia.FilterMode.kLinear))
    blur = skia.Surface(240, 135); bc = blur.getCanvas()
    bp = skia.Paint()
    m = [0.2126 + 0.7874 * sat, 0.7152 - 0.7152 * sat, 0.0722 - 0.0722 * sat, 0, 0,
         0.2126 - 0.2126 * sat, 0.7152 + 0.2848 * sat, 0.0722 - 0.0722 * sat, 0, 0,
         0.2126 - 0.2126 * sat, 0.7152 - 0.7152 * sat, 0.0722 + 0.9278 * sat, 0, 0, 0, 0, 0, 1, 0]
    bp.setImageFilter(skia.ImageFilters.Blur(7, 7, skia.TileMode.kClamp, skia.ImageFilters.ColorFilter(skia.ColorFilters.Matrix(m))))
    bc.drawImage(small.makeImageSnapshot(), 0, 0, skia.SamplingOptions(), bp)
    c.drawImageRect(blur.makeImageSnapshot(), skia.Rect.MakeXYWH(0, 0, W, H), skia.SamplingOptions(skia.FilterMode.kLinear))
    c.drawRect(skia.Rect.MakeXYWH(0, 0, W, H), P((8, 8, 10), dark))
    vg = skia.Paint(AntiAlias=True)
    vg.setShader(skia.GradientShader.MakeRadial(skia.Point(W / 2, H / 2), W * 0.7, [skia.Color4f(0, 0, 0, 0), skia.Color4f(0, 0, 0, 0.55)], [0.45, 1.0]))
    c.drawRect(skia.Rect.MakeXYWH(0, 0, W, H), vg)


def dark_bg(c, t, glow=(40, 60, 110)):
    c.drawRect(skia.Rect.MakeXYWH(0, 0, W, H), P((12, 12, 15)))
    g = skia.Paint(AntiAlias=True)
    g.setShader(skia.GradientShader.MakeRadial(skia.Point(W / 2 + 120 * math.sin(t * 0.15), H * 0.45), W * 0.55,
                [skia.Color4f(glow[0] / 255, glow[1] / 255, glow[2] / 255, 0.35), skia.Color4f(0, 0, 0, 0)], [0.0, 1.0]))
    c.drawRect(skia.Rect.MakeXYWH(0, 0, W, H), g)


_rng = np.random.default_rng(5)
_ga = np.zeros((H // 2, W // 2, 4), np.uint8); _ga[..., :3] = 255; _ga[..., 3] = (_rng.random((H // 2, W // 2)) > 0.985) * 10
GRAIN = skia.Image.fromarray(_ga, colorType=skia.kRGBA_8888_ColorType)


def grain(c):
    c.drawImageRect(GRAIN, skia.Rect.MakeXYWH(0, 0, W, H), skia.SamplingOptions())


def card_image(c, im, x, y, w, h, k=1.0, t=0.0, z0=1.0, z1=1.08, r=18, label=None, sub=None, dy=40):
    """floating rounded media card: fades + rises in, slow push-in inside"""
    if k <= 0: return
    e = eo(k)
    c.save(); c.translate(0, (1 - e) * dy)
    path = rrect(x, y, w, h, r)
    shadow(c, path, 30, 24, 0.6 * e)
    c.save(); c.clipPath(path, doAntiAlias=True)
    z = lerp(z0, z1, cl(t / 8.0))
    p = skia.Paint(); p.setAlphaf(e)
    c.drawImageRect(im, cover_src(im, w, h, z), skia.Rect.MakeXYWH(x, y, w, h), skia.SamplingOptions(skia.FilterMode.kLinear), p)
    c.restore()
    if label:
        text(c, label, x + w / 2, y + h + 46, 'b', 22, WHITE, a=e, track=3.0)
    if sub:
        text(c, sub, x + w / 2, y + h + 76, 'sb', 16, GREY, a=e, track=2.0)
    c.restore()


def chip(c, s, x, y, k, bg=WHITE, fg=INK, sz=26, kf='xb', align='c', pad=22, track=1.0):
    if k <= 0: return 0
    e = eo(k); w = tw(s, kf, sz, track) + pad * 2; h = sz * 1.7
    x0 = x - w / 2 if align == 'c' else (x if align == 'l' else x - w)
    c.save(); c.translate(0, (1 - e) * 16)
    pth = rrect(x0, y - h / 2, w, h, 8)
    shadow(c, pth, 10, 8, 0.35 * e); c.drawPath(pth, P(bg, e))
    text(c, s, x0 + w / 2, y + sz * 0.36, kf, sz, fg, a=e, track=track)
    c.restore()
    return w


def date_heading(c, s, k, x=70, y=110, sz=54):
    if k <= 0: return
    e = eo(k)
    c.save(); c.translate(0, (1 - e) * 20)
    text(c, s, x, y, 'xb', sz, WHITE, a=e, align='l')
    c.restore()


def black_slide(c, s, t, t0, sz=46, sub=None):
    c.drawRect(skia.Rect.MakeXYWH(0, 0, W, H), P(BLACK))
    k = pr(t, t0 + 0.1, 0.9)
    col = tuple(int(lerp(40, 255, eo(k))) for _ in range(3))
    text(c, s, W / 2, H / 2 + sz * 0.35, 'xb', sz, col, track=2.0)
    if sub: text(c, sub, W / 2, H / 2 + sz * 0.35 + 70, 'sb', 26, GREY, a=pr(t, t0 + 0.8, 0.6), track=2.0)


def big_number(c, s, x, y, k, col=GREEN, sz=150, label=None, lab_col=WHITE):
    if k <= 0: return
    e = eo(k)
    c.save(); c.translate(0, (1 - e) * 26)
    text(c, s, x, y, 'xb', sz, col, a=e, glow=col)
    if label: text(c, label, x, y + sz * 0.42 + 10, 'b', 24, lab_col, a=e, track=4.0)
    c.restore()


def count_str(v, fmt):
    return fmt.format(v)


def arrow_line(c, x0, x1, y, k, col=WHITE, w=4):
    if k <= 0: return
    xe = lerp(x0, x1, eo(k))
    c.drawLine(x0, y, xe, y, S(col, w))
    if k > 0.85:
        c.drawPath(_tri(xe, y), P(col))


def _tri(x, y, s=14):
    p = skia.Path(); p.moveTo(x + 4, y); p.lineTo(x - s, y - s * 0.7); p.lineTo(x - s, y + s * 0.7); p.close(); return p


def quote_card(c, lines, x, y, w, k, t, hl=None, hl_t0=None, source=None, sz=40, kf='ser'):
    """white paper card with serif text; hl = (line_idx, start_char, end_char) swept yellow from hl_t0"""
    if k <= 0: return
    e = eo(k); lh = sz * 1.42; h = len(lines) * lh + 90
    c.save(); c.translate(0, (1 - e) * 30)
    pth = rrect(x, y, w, h, 10)
    shadow(c, pth, 30, 22, 0.55 * e); c.drawPath(pth, P(PAPER, e))
    f = font(kf, sz)
    for i, ln in enumerate(lines):
        yy = y + 60 + i * lh + sz * 0.3
        if hl and hl[0] == i and hl_t0 is not None:
            hk = pr(t, hl_t0, 0.6)
            if hk > 0:
                x0 = x + 50 + f.measureText(ln[:hl[1]]); x1 = x + 50 + f.measureText(ln[:hl[2]])
                c.drawRect(skia.Rect.MakeLTRB(x0 - 4, yy - sz * 0.78, lerp(x0, x1, eio(hk)) + 4, yy + sz * 0.22), P(HL, 0.9 * e))
        c.drawString(ln, x + 50, yy, f, P(INK, e))
    if source:
        chip(c, source, x + w - 30, y + h + 10, k, INK, WHITE, 20, 'b', align='r', pad=16, track=2.0)
    c.restore()
    return h


def bar_chart(c, items, x, y, w, h, k, t, title=None, vmax=None, fmt='{}'):
    """items: list of (label, value, colour, value_text, t_appear)"""
    vmax = vmax or max(v for _, v, _, _, _ in items) * 1.12
    n = len(items); bw = min(170, w / n * 0.55); gap = w / n
    if title: text(c, title, x + w / 2, y - 40, 'b', 22, GREY, a=eo(k), track=4.0)
    c.drawLine(x, y + h, x + w * eo(k), y + h, S(DIM, 2, eo(k)))
    for i, (lab, v, col, vt, ta) in enumerate(items):
        kb = pr(t, ta, 0.9)
        if kb <= 0: continue
        bh = h * (v / vmax) * eio(kb); bx = x + gap * i + (gap - bw) / 2
        c.drawRect(skia.Rect.MakeXYWH(bx, y + h - bh, bw, bh), P(col))
        text(c, lab, bx + bw / 2, y + h + 40, 'b', 20, GREY, track=2.0)
        if kb > 0.6:
            chip(c, vt, bx + bw / 2, y + h - bh - 34, pr(kb, 0.6, 0.4), col if col != DIM else WHITE, INK if col in (YEL, GREEN, WHITE, HL) else WHITE, 26)


def delta_tag(c, s, x, y, k, col=RED):
    chip(c, s, x, y, k, col, WHITE, 30)


def brand(c, a=0.85):
    """small OopsMyBusiness watermark bottom-right"""
    text(c, 'OOPS', W - 60, H - 52, 'xb', 18, WHITE, a=a * 0.85, align='r', track=3.0)
    text(c, 'MY BUSINESS', W - 60, H - 30, 'b', 13, WHITE, a=a * 0.6, align='r', track=3.0)


# ---------------------------------------------------------------- India dot map
def india_dots(step=0.55):
    g = json.load(open(os.path.join(HERE, 'assets', 'india.json')))
    path = skia.Path()
    for poly in g['coordinates']:
        ring = poly[0]
        if len(ring) < 30: continue
        path.moveTo(ring[0][0], -ring[0][1])
        for lon, lat in ring[1:]: path.lineTo(lon, -lat)
        path.close()
    pts = []
    lon = 68.0
    while lon < 98:
        lat = 6.0
        while lat < 37.5:
            if path.contains(lon, -lat): pts.append((lon, lat))
            lat += step
        lon += step
    return pts


_DOTS = None


def india_map(c, cx, cy, scale, k, t, pin=None, pin_k=0.0, pin_label=None, col=BLUE):
    global _DOTS
    if _DOTS is None: _DOTS = india_dots()
    if k <= 0: return
    for i, (lon, lat) in enumerate(_DOTS):
        kd = pr(k, (i % 37) / 37 * 0.5, 0.5)
        if kd <= 0: continue
        x = cx + (lon - 82.5) * scale; y = cy - (lat - 22.0) * scale
        c.drawCircle(x, y, scale * 0.2, P(col, 0.8 * kd))
    if pin and pin_k > 0:
        lon, lat = pin; x = cx + (lon - 82.5) * scale; y = cy - (lat - 22.0) * scale
        rr = 10 + 26 * ((t * 0.8) % 1)
        c.drawCircle(x, y, rr, S(YEL, 3, (1 - (t * 0.8) % 1) * pin_k))
        c.drawCircle(x, y, 10 * eo(pin_k), P(YEL))
        if pin_label: chip(c, pin_label, x + 30, y - 40, pin_k, WHITE, INK, 22, align='l')
