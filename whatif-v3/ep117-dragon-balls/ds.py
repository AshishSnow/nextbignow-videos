# "Deep Dive" look (ep117): abyss gradient + marine snow, real footage inside glowing microscope lenses,
# each scene = one zoom deeper (ocean > mud > worm > gut > cell > dragonball). Unbounded + Space Grotesk.
import math, numpy as np, cv2, cairo
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H, CX = 1080, 1920, 540
D = '/home/claude/dragon'; FD = '/home/claude/fonts/'
TEAL = (60, 242, 194); MAG = (255, 64, 160); VIO = (150, 90, 255); WHITE = (245, 248, 250); AMBER = (255, 190, 60)
def clamp(x, a=0., b=1.): return max(a, min(b, x))
def eout(u): u = clamp(u); return 1 - (1 - u) ** 3
def eback(u): u = clamp(u); c = 1.7; return 1 + (c + 1) * (u - 1) ** 3 + c * (u - 1) ** 2
_F = {}
def F(name, size, var=None):
    k = (name, size, var)
    if k not in _F:
        f = ImageFont.truetype(FD + name, size)
        if var:
            try: f.set_variation_by_name(var)
            except Exception: pass
        _F[k] = f
    return _F[k]
# ---------- background
_Y = np.linspace(0, 1, H, dtype=np.float32)[:, None]
_X = np.linspace(-1, 1, W, dtype=np.float32)[None, :]
def abyss(T, depth=0.5, tint=(8, 70, 80)):
    """depth 0 = near surface (lighter teal), 1 = abyss (near black)."""
    top = np.array(tint, np.float32) * (1.2 - .8 * depth); bot = np.array((2, 6, 10), np.float32)
    g = (1 - _Y) ** (1.4 + depth) ; im = bot + (top - bot) * g[..., None]
    im = np.broadcast_to(im, (H, W, 3)).copy()
    # god rays from top, fading with depth
    ray = (np.sin(_X * 9 + T * .35) * .5 + .5) * (np.sin(_X * 23 - T * .2) * .5 + .5)
    im += (ray * np.clip(1 - _Y * 1.6, 0, 1) * 38 * (1 - depth))[..., None] * np.array((.6, 1, .95), np.float32)
    vig = 1 - .55 * np.clip(_X ** 2 * .6 + (_Y - .5) ** 2 * 1.2, 0, 1); im *= vig[..., None]
    return im
_SN = np.random.RandomState(7).rand(260, 4).astype(np.float32)
def snow(im, T, speed=1.0, n=260, a=1.0):
    """marine snow: drifting specks, a few bokeh."""
    lay = np.zeros((H, W), np.float32)
    for k in range(n):
        x0, y0, s, ph = _SN[k]; big = s > .93
        x = (x0 * W + 18 * math.sin(T * .6 + ph * 9)) % W; y = (y0 * H + T * (25 + 60 * s) * speed) % H
        r = 9 + 10 * s if big else 1.2 + 2.2 * s
        cv2.circle(lay, (int(x), int(y)), int(r), float((.35 if big else .9) * (.4 + .6 * s)), -1, cv2.LINE_AA)
    lay = cv2.GaussianBlur(lay, (0, 0), 1.6)
    im += lay[..., None] * 200 * a * np.array((.8, 1, 1), np.float32)
    return im
def glow_add(im, x, y, r, col, a):
    """additive soft glow."""
    x0, x1, y0, y1 = int(max(0, x - r * 2)), int(min(W, x + r * 2)), int(max(0, y - r * 2)), int(min(H, y + r * 2))
    if x1 <= x0 or y1 <= y0: return
    yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32); d = ((xx - x) ** 2 + (yy - y) ** 2) / (r * r)
    im[y0:y1, x0:x1] += (np.exp(-d * 1.6) * a / 255)[..., None] * np.array(col, np.float32)
# ---------- footage
_CAP = {}
def clip(cid, t, speed=1.0):
    p = f'{D}/mix/c{cid}.mp4'
    if cid not in _CAP:
        cap = cv2.VideoCapture(p); _CAP[cid] = [cap, -1, int(cap.get(cv2.CAP_PROP_FRAME_COUNT)), None]
    st = _CAP[cid]; n = max(2, st[2] - 2); fi = int(max(0, t) * 30 * speed) % (2 * n)
    fi = fi if fi < n else 2 * n - fi - 1  # ping-pong so short clips never jump
    if fi < st[1]: st[0].release(); st[0] = cv2.VideoCapture(p); st[1] = -1
    while st[1] < fi:
        ok, f = st[0].read(); st[1] += 1
        if not ok: break
        st[3] = f
    return st[3][:, :, ::-1].astype(np.float32)
def cover(img, w, h, z=1.0, ox=0., oy=0.):
    ih, iw = img.shape[:2]; s = max(w / iw, h / ih) * z; cw, ch = w / s, h / s
    cx = iw / 2 + ox * (iw - cw) / 2; cy = ih / 2 + oy * (ih - ch) / 2
    M = np.float32([[s, 0, -(cx - cw / 2) * s], [0, s, -(cy - ch / 2) * s]])
    return cv2.warpAffine(img, M, (w, h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
def grade(img, col=(1, 1, 1), sat=1.25, con=1.12):
    g = img.mean(2, keepdims=True); img = g + (img - g) * sat; img = (img - 128) * con + 128
    return np.clip(img * np.array(col, np.float32), 0, 255)
_LM = {}
def lens(im, src, cx, cy, r, a=1.0, ring=TEAL, ticks=True, T=0):
    """src: float RGB already sized 2r x 2r. Circular microscope lens with glowing ring and reticle."""
    d = 2 * r
    if d not in _LM:
        yy, xx = np.mgrid[0:d, 0:d].astype(np.float32); rr = np.sqrt((xx - r) ** 2 + (yy - r) ** 2) / r
        m = np.clip((1 - rr) * r / 2.0, 0, 1); v = 1 - .55 * np.clip(rr, 0, 1) ** 3
        _LM[d] = (m, v)
    m, v = _LM[d]; x0, y0 = int(cx - r), int(cy - r)
    sx0, sy0 = max(0, -x0), max(0, -y0); ex, ey = min(d, W - x0), min(d, H - y0)
    if ex <= sx0 or ey <= sy0: return
    reg = im[y0 + sy0:y0 + ey, x0 + sx0:x0 + ex]; mm = (m * a)[sy0:ey, sx0:ex, None]
    reg[:] = reg * (1 - mm) + (src * v[..., None])[sy0:ey, sx0:ex] * mm
    glow_ring(im, cx, cy, r, ring, a, ticks, T)
def glow_ring(im, cx, cy, r, col, a, ticks=True, T=0):
    lay = np.zeros((H, W), np.float32)
    cv2.circle(lay, (int(cx), int(cy)), int(r), 1.0, 6, cv2.LINE_AA)
    if ticks:
        for k in range(72):
            ang = k / 72 * 6.283 + T * .05; L = 22 if k % 6 == 0 else 10
            p0 = (int(cx + (r + 14) * math.cos(ang)), int(cy + (r + 14) * math.sin(ang))); p1 = (int(cx + (r + 14 + L) * math.cos(ang)), int(cy + (r + 14 + L) * math.sin(ang)))
            cv2.line(lay, p0, p1, .55, 2, cv2.LINE_AA)
    g = cv2.GaussianBlur(lay, (0, 0), 14)
    im += (lay * 230 + g * 520)[..., None] * (np.array(col, np.float32) / 255) * a
# ---------- type
def text_layer(txt, font, fill, track=0):
    d0 = ImageDraw.Draw(Image.new('L', (1, 1))); w = int(sum(d0.textlength(c, font=font) + track for c in txt) - track) + 120
    asc, desc = font.getmetrics(); im = Image.new('L', (w, asc + desc + 100), 0); d = ImageDraw.Draw(im); x = 60
    for c in txt: d.text((x, 46), c, font=font, fill=255); x += d0.textlength(c, font=font) + track
    return np.array(im).astype(np.float32) / 255
def put_text(im, txt, cx, cy, size, col=WHITE, font='Unbounded.ttf', var='Black', a=1.0, glow=0.0, track=0, maxw=940, shadow=True):
    L = text_layer(txt, F(font, size, var), 255, track)
    if L.shape[1] > maxw: s = maxw / L.shape[1]; L = cv2.resize(L, (maxw, int(L.shape[0] * s)), interpolation=cv2.INTER_AREA)
    h, w = L.shape; x0, y0 = int(cx - w / 2), int(cy - h / 2)
    sx0, sy0 = max(0, -x0), max(0, -y0); ex, ey = min(w, W - x0), min(h, H - y0)
    reg = im[y0 + sy0:y0 + ey, x0 + sx0:x0 + ex]; Ls = L[sy0:ey, sx0:ex]
    if shadow:
        sh = cv2.GaussianBlur(L, (0, 0), 10)[sy0:ey, sx0:ex]; reg *= (1 - .65 * sh * a)[..., None]
    if glow:
        g = cv2.GaussianBlur(L, (0, 0), 18)[sy0:ey, sx0:ex]; reg += (g * glow * a)[..., None] * np.array(col, np.float32) * .9
    reg[:] = reg * (1 - Ls[..., None] * a) + np.array(col, np.float32) * Ls[..., None] * a
    return w, h
def chip(im, txt, cx, cy, size=34, col=TEAL, a=1.0):
    """small outlined label (key moments only)."""
    L = text_layer(txt.upper(), F('SpaceGrotesk.ttf', size, 'Bold'), 255, 3); ys, xs = np.nonzero(L > .02); L = L[ys.min() - 4:ys.max() + 5, xs.min() - 2:xs.max() + 3]; h, w = L.shape
    pad = 40; bw, bh = w + pad, h + 30; x0, y0 = int(cx - bw / 2), int(cy - bh / 2)
    box = np.zeros((bh, bw), np.float32); cv2.rectangle(box, (1, 1), (bw - 2, bh - 2), 1.0, 2, cv2.LINE_AA)
    reg = im[y0:y0 + bh, x0:x0 + bw]; reg *= (1 - .55 * a); reg += (box * a)[..., None] * np.array(col, np.float32)
    ly = y0 + 15; lx = x0 + pad // 2; r2 = im[ly:ly + h, lx:lx + w]; r2[:] = r2 * (1 - L[..., None] * a) + np.array(col, np.float32) * L[..., None] * a
def logo(im):
    lg = Image.open('/home/claude/nextbignow-videos/NextBigNow_logo_transparent.png').convert('RGBA'); lg.thumbnail((96, 96))
    a = np.array(lg).astype(np.float32); x0, y0 = W - 120 - a.shape[1] - 20, 270
    reg = im[y0:y0 + a.shape[0], x0:x0 + a.shape[1]]; al = a[..., 3:] / 255 * .9; reg[:] = reg * (1 - al) + a[..., :3] * al
def finish(im):
    return np.clip(im, 0, 255).astype(np.uint8)
# ---------- drawn objects (cairo, premultiplied BGRA -> float RGBA)
def cairo_rgba(draw, w, h):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); c = cairo.Context(s); draw(c)
    a = np.ndarray((h, w, 4), np.uint8, s.get_data()).astype(np.float32).copy(); al = a[..., 3:4] / 255
    rgb = np.where(al > 0, a[..., [2, 1, 0]] / np.maximum(al, 1e-3), 0); return np.concatenate([rgb, al], 2)
def put(im, rgba, cx, cy, a=1.0, scale=1.0):
    if scale <= .02 or a <= 0: return
    if scale != 1.0: rgba = cv2.resize(rgba, None, fx=scale, fy=scale, interpolation=cv2.INTER_LINEAR)
    h, w = rgba.shape[:2]; x0, y0 = int(cx - w / 2), int(cy - h / 2)
    sx0, sy0 = max(0, -x0), max(0, -y0); ex, ey = min(w, W - x0), min(h, H - y0)
    if ex <= sx0 or ey <= sy0: return
    reg = im[y0 + sy0:y0 + ey, x0 + sx0:x0 + ex]; r = rgba[sy0:ey, sx0:ex]; al = r[..., 3:] * a
    reg[:] = reg * (1 - al) + r[..., :3] * al
def worm(T, w=900, h=420, wig=1.0):
    """glistening shell-less mollusc: long pink-cream body with spicule sheen and specular highlight."""
    def draw(c):
        pts = []
        for k in range(60):
            u = k / 59; x = 70 + u * (w - 140); y = h / 2 + 55 * math.sin(u * 5.2 + T * 1.3 * wig) * (0.4 + .6 * u)
            pts.append((x, y))
        for k in range(len(pts) - 1, 0, -1):
            (x0, y0), (x1, y1) = pts[k - 1], pts[k]; u = k / 59; rad = 30 + 22 * math.sin(math.pi * min(1, u * 1.15))
            g = cairo.RadialGradient(x1 - rad * .3, y1 - rad * .45, rad * .1, x1, y1, rad)
            g.add_color_stop_rgb(0, 1.0, .93, .88); g.add_color_stop_rgb(.55, .93, .62, .6); g.add_color_stop_rgb(1, .45, .2, .26)
            c.set_source(g); c.arc(x1, y1, rad, 0, 6.283); c.fill()
        # spicule shimmer
        rs = np.random.RandomState(4)
        for k in range(260):
            i = rs.randint(4, 58); x, y = pts[i]; u = i / 59; rad = 30 + 22 * math.sin(math.pi * min(1, u * 1.15))
            ang = rs.uniform(0, 6.28); rr = rs.uniform(.2, .95) * rad; tw = .5 + .5 * math.sin(T * 6 + k)
            c.set_source_rgba(1, 1, 1, .25 + .5 * tw * rs.rand()); c.arc(x + rr * math.cos(ang), y + rr * math.sin(ang) * .8, 1.6, 0, 6.283); c.fill()
        x, y = pts[-1]; c.set_source_rgba(.3, .08, .12, .9); c.arc(x + 20, y, 9, 0, 6.283); c.fill()
    return cairo_rgba(draw, w, h)
def dragonball(T, R=300, cut=1.0, layers=20, nb=70, glow=1.0):
    """onion sphere: 20+ thin translucent membranes, cut-away wedge shows rod bacteria glowing inside."""
    S = int(R * 2.4)
    def draw(c):
        cx = cy = S / 2
        g = cairo.RadialGradient(cx - R * .3, cy - R * .35, R * .05, cx, cy, R)
        g.add_color_stop_rgba(0, .55, .32, 1, .95); g.add_color_stop_rgba(.7, .38, .12, .62, .95); g.add_color_stop_rgba(1, .18, .04, .3, .98)
        c.set_source(g); c.arc(cx, cy, R, 0, 6.283); c.fill()
        wedge = cut * 1.6
        # wedge interior (dark core)
        if wedge > .01:
            c.move_to(cx, cy); c.arc(cx, cy, R, -.4 - wedge, -.4); c.close_path(); c.set_source_rgb(.06, .02, .1); c.fill()
            for k in range(layers):
                rr = R * (1 - k / (layers + 4)); c.set_source_rgba(.95, .45 + .02 * k, .9, .75 - .02 * k); c.set_line_width(2.2)
                c.arc(cx, cy, rr, -.4 - wedge, -.4); c.stroke()
            rs = np.random.RandomState(9)
            for k in range(nb):
                a = -.4 - rs.uniform(.08, .92) * wedge; rr = R * .62 * math.sqrt(rs.rand()); x = cx + rr * math.cos(a); y = cy + rr * math.sin(a)
                ang = rs.uniform(0, 3.14) + .3 * math.sin(T * 2 + k); L = 16
                c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(9); c.set_source_rgba(.24, .95, .76, .95)
                c.move_to(x - L * math.cos(ang) / 2, y - L * math.sin(ang) / 2); c.line_to(x + L * math.cos(ang) / 2, y + L * math.sin(ang) / 2); c.stroke()
        # membrane rings on the shell surface
        for k in range(5):
            c.set_source_rgba(1, .7, 1, .12); c.set_line_width(2); c.arc(cx, cy, R * (1 - k * .015), .2 - wedge * 0, 5.4 - wedge); c.stroke()
        c.set_source_rgba(1, 1, 1, .35); c.arc(cx - R * .38, cy - R * .42, R * .16, 0, 6.283); c.fill()
    return cairo_rgba(draw, S, S)
