# "Newsroom" look (ep118, from the owner's makingyoulearn references): near-black with red glow / solid red covers,
# sentence-case Inter Display headlines with one red-boxed word, mono letter-spaced labels, numbered flow cards, red stamps.
import math, numpy as np, cv2, cairo
from PIL import Image, ImageDraw, ImageFont
W, H, CX = 1080, 1920, 540
D = '/home/claude/crack'; FD = '/home/claude/fonts/'
RED = (226, 27, 45); DRED = (120, 8, 20); WHITE = (246, 244, 242); GREY = (150, 150, 155); INK = (11, 11, 13); CARD = (28, 28, 31)
def clamp(x, a=0., b=1.): return max(a, min(b, x))
def eout(u): u = clamp(u); return 1 - (1 - u) ** 3
def eback(u): u = clamp(u); c = 1.7; return 1 + (c + 1) * (u - 1) ** 3 + c * (u - 1) ** 2
_F = {}
def F(name, size, wght=None, opsz=32):
    k = (name, size, wght)
    if k not in _F:
        f = ImageFont.truetype(FD + name, size)
        if wght is not None:
            try: f.set_variation_by_axes([opsz, wght] if 'Inter' in name else [wght])
            except Exception: pass
        _F[k] = f
    return _F[k]
def HEAD(size, w=760): return F('Inter.ttf', size, w)
def MONO(size): return F('IBMPlexMono-Medium.ttf', size)
_Y = np.linspace(0, 1, H, dtype=np.float32)[:, None]; _X = np.linspace(-1, 1, W, dtype=np.float32)[None, :]
_GR = [np.random.RandomState(k).normal(0, 1, (H // 2, W // 2)).astype(np.float32) for k in range(4)]
def grain(im, T, a=5):
    g = cv2.resize(_GR[int(T * 24) % 4], (W, H), interpolation=cv2.INTER_NEAREST); im += g[..., None] * a
def dark_bg(T, glow=1.0, gy=.92):
    im = np.empty((H, W, 3), np.float32); im[:] = INK
    r = np.sqrt((_X * .8) ** 2 + ((_Y - gy) * 1.6) ** 2); g = np.exp(-r * r * 2.2) * glow * (1 + .06 * math.sin(T * 1.3))
    im += g[..., None] * np.array((150, 12, 26), np.float32)
    grain(im, T, 4); return im
def red_bg(T):
    im = np.empty((H, W, 3), np.float32); top = np.array((238, 42, 52), np.float32); bot = np.array((150, 6, 22), np.float32)
    im[:] = top + (bot - top) * (_Y ** 1.3)[..., None]
    r = np.sqrt(_X ** 2 * .7 + (_Y - .35) ** 2); im *= (1.08 - .3 * np.clip(r, 0, 1))[..., None]; grain(im, T, 4); return im
def finish(im): return np.clip(im, 0, 255).astype(np.uint8)
# ---------- text
def _paste_L(im, L, x0, y0, col, a=1.0):
    h, w = L.shape; sx0, sy0 = max(0, -x0), max(0, -y0); ex, ey = min(w, W - x0), min(h, H - y0)
    if ex <= sx0 or ey <= sy0: return
    reg = im[y0 + sy0:y0 + ey, x0 + sx0:x0 + ex]; Ls = L[sy0:ey, sx0:ex, None] * a
    reg[:] = reg * (1 - Ls) + np.array(col, np.float32) * Ls
def word_L(word, font, track=0):
    d0 = ImageDraw.Draw(Image.new('L', (1, 1))); bb = d0.textbbox((0, 0), word, font=font)
    w = int(sum(d0.textlength(c, font=font) + track for c in word) - track) + 8; asc, desc = font.getmetrics()
    im = Image.new('L', (w, asc + desc), 0); d = ImageDraw.Draw(im); x = 2
    for c in word: d.text((x, 0), c, font=font, fill=255); x += d0.textlength(c, font=font) + track
    return np.array(im).astype(np.float32) / 255
def mono(im, txt, cx, y, size=30, col=WHITE, a=1.0, track=None, left=None):
    f = MONO(size); L = word_L(txt.upper(), f, size * .32 if track is None else track); h, w = L.shape
    x0 = int(left) if left is not None else int(cx - w / 2); _paste_L(im, L, x0, int(y - h / 2), col, a)
def headline(im, lines, y, size, T, t0, hl=(), col=WHITE, hlcol=RED, center=True, left=70, lh=1.12, stagger=.07, wght=760, track=-.02):
    """lines: list of strings; consecutive words in hl share one red box. Words reveal one by one (fade + rise)."""
    f = HEAD(size, wght); d0 = ImageDraw.Draw(Image.new('L', (1, 1))); sp = d0.textlength(' ', font=f) * .9; k = 0
    for li, line in enumerate(lines):
        ws = line.split(' '); Ls = [word_L(w, f, size * track) for w in ws]; tw = sum(L.shape[1] for L in Ls) + sp * (len(ws) - 1)
        x = CX - tw / 2 if center else left; yy = y + li * size * lh; pos = []
        for w, L in zip(ws, Ls): pos.append((w, L, x, eout((T - t0 - k * stagger) / .32))); k += 1; x += L.shape[1] + sp
        runs = []; cur = None
        for w, L, xx, u in pos:
            if (w.strip('.,?!') in hl or w in hl) and u > 0:
                if cur is None: cur = [xx, xx + L.shape[1], u]
                else: cur[1] = xx + L.shape[1]; cur[2] = min(cur[2], u)
            elif cur is not None: runs.append(cur); cur = None
        if cur is not None: runs.append(cur)
        for x0, x1, u in runs:
            pad = int(size * .14); box = Image.new('L', (W, H), 0)
            ImageDraw.Draw(box).rounded_rectangle((int(x0 - pad), int(yy - size * .52), int(x0 + (x1 - x0 + pad * .7) * eout(u) ), int(yy + size * .5)), int(size * .1), fill=255)
            bm = np.array(box).astype(np.float32)[..., None] / 255; im[:] = im * (1 - bm) + np.array(hlcol, np.float32) * bm
        for w, L, xx, u in pos:
            if u <= 0: continue
            h = L.shape[0]; _paste_L(im, L, int(xx), int(yy - h * .55 + 22 * (1 - u)), col, u)
def big_caps(im, lines, y, size, T, t0, col=WHITE, lh=.92):
    """cover-style huge condensed caps (Inter Display Black, tight)."""
    f = HEAD(size, 900)
    for li, line in enumerate(lines):
        u = eout((T - t0 - li * .08) / .3)
        if u <= 0: continue
        L = word_L(line, f, -size * .045); h, w = L.shape
        if w > 980: s = 980 / w; L = cv2.resize(L, (980, int(h * s)), interpolation=cv2.INTER_AREA); h, w = L.shape
        sh = cv2.GaussianBlur(L, (0, 0), 14); y0 = int(y + li * size * lh - h / 2 + 30 * (1 - u))
        _paste_L(im, sh, int(CX - w / 2) + 6, y0 + 10, (60, 0, 8), .45 * u); _paste_L(im, L, int(CX - w / 2), y0, col, u)
# ---------- cards / stamps
def rrect_mask(w, h, r):
    m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), r, fill=255); return np.array(m).astype(np.float32) / 255
def card(im, cx, cy, w, h, num, tag, text, T, t0, hot=False, size=66):
    u = eout((T - t0) / .35)
    if u <= 0: return
    x0 = int(cx - w / 2 + 120 * (1 - u)); y0 = int(cy - h / 2)
    m = rrect_mask(w, h, 26)[..., None] * u; reg = im[y0:y0 + h, x0:x0 + w]
    sh = cv2.GaussianBlur(m[..., 0], (0, 0), 18)[..., None]; reg *= (1 - .5 * sh)
    reg[:] = reg * (1 - m) + np.array(RED if hot else CARD, np.float32) * m
    lab = f'{num:02d}' + (f'  ·  {tag}' if tag else '')
    mono(im, lab, 0, y0 + 42, 26, (255, 225, 225) if hot else RED, u, left=x0 + 38)
    L = word_L(text, HEAD(size, 760), -size * .02); _paste_L(im, L, x0 + 36, y0 + 64, WHITE, u)
def arrow_down(im, cx, y0, y1, p, col=RED):
    if p <= 0: return
    ye = int(y0 + (y1 - y0) * eout(p)); cv2.line(im, (cx, y0), (cx, ye), col, 6, cv2.LINE_AA)
    if p > .6: cv2.line(im, (cx, ye), (cx - 14, ye - 16), col, 6, cv2.LINE_AA); cv2.line(im, (cx, ye), (cx + 14, ye - 16), col, 6, cv2.LINE_AA)
def stamp(im, txt, cx, cy, T, t0, size=150, rot=-2.5):
    if T < t0: return 0
    k = T - t0; s = 1.35 - .35 * eout(k / .18); a = clamp(k / .1)
    L = word_L(txt, HEAD(size, 900), -size * .03); h, w = L.shape; pw, ph = w + 110, h + 50
    lay = np.zeros((ph + 40, pw + 40, 4), np.float32)
    m_out = rrect_mask(pw, ph, 30); m_in = np.pad(rrect_mask(pw - 22, ph - 22, 22), 11)
    lay[20:20 + ph, 20:20 + pw, :3] = np.where(m_in[..., None] > .5, np.array(RED, np.float32), np.array(WHITE, np.float32))
    lay[20:20 + ph, 20:20 + pw, 3] = m_out
    ly, lx = 20 + (ph - h) // 2, 20 + (pw - w) // 2; reg = lay[ly:ly + h, lx:lx + w]; reg[..., :3] = reg[..., :3] * (1 - L[..., None]) + np.array(WHITE, np.float32) * L[..., None]
    M = cv2.getRotationMatrix2D(((pw + 40) / 2, (ph + 40) / 2), rot, s); lay = cv2.warpAffine(lay, M, (pw + 40, ph + 40))
    put_rgba(im, lay, cx, cy, a); return k
def put_rgba(im, rgba, cx, cy, a=1.0):
    h, w = rgba.shape[:2]; x0, y0 = int(cx - w / 2), int(cy - h / 2)
    sx0, sy0 = max(0, -x0), max(0, -y0); ex, ey = min(w, W - x0), min(h, H - y0)
    if ex <= sx0 or ey <= sy0 or a <= 0: return
    reg = im[y0 + sy0:y0 + ey, x0 + sx0:x0 + ex]; r = rgba[sy0:ey, sx0:ex]; al = r[..., 3:] * a
    reg[:] = reg * (1 - al) + r[..., :3] * al
# ---------- footage
_CAP = {}
def clip(cid, t, speed=1.0):
    p = f'{D}/mix/c{cid}.mp4'
    if cid not in _CAP:
        cap = cv2.VideoCapture(p); _CAP[cid] = [cap, -1, int(cap.get(cv2.CAP_PROP_FRAME_COUNT)), None]
    st = _CAP[cid]; n = max(2, st[2] - 2); fi = int(max(0, t) * 30 * speed) % (2 * n); fi = fi if fi < n else 2 * n - fi - 1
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
def newsgrade(img, red=.25, sat=.55, con=1.15):
    g = img.mean(2, keepdims=True); img = g + (img - g) * sat; img = (img - 128) * con + 128
    img = img * (1 - red) + (g * np.array((1.25, .35, .4), np.float32)) * red
    return np.clip(img, 0, 255)
def panel(im, img, cx, cy, w, h, T, t0, r=28):
    u = eout((T - t0) / .4)
    if u <= 0: return
    s = .92 + .08 * u; ww, hh = int(w * s), int(h * s); src = cv2.resize(img, (ww, hh)); m = rrect_mask(ww, hh, r)[..., None] * u
    x0, y0 = int(cx - ww / 2), int(cy - hh / 2); reg = im[y0:y0 + hh, x0:x0 + ww]
    reg[:] = reg * (1 - m) + src * m
def fullbleed(img, T, fade_top=.42, fade_bot=.25):
    im = img.copy(); top = np.clip((_Y - .0) / fade_top, 0, 1); bot = np.clip((1 - _Y) / fade_bot, 0, 1)
    k = (np.minimum(top, bot) ** .8)[..., None]; im = im * (.25 + .75 * k) + np.array(INK, np.float32) * (1 - k) * .75; return im
def logo(im):
    lg = Image.open('/home/claude/nextbignow-videos/NextBigNow_logo_transparent.png').convert('RGBA'); lg.thumbnail((92, 92))
    a = np.array(lg).astype(np.float32); x0, y0 = W - 140 - a.shape[1], 268
    reg = im[y0:y0 + a.shape[0], x0:x0 + a.shape[1]]; al = a[..., 3:] / 255 * .92; reg[:] = reg * (1 - al) + a[..., :3] * al
def padlock(T, S=520, crack=0.0, open_=0.0):
    """3D-ish steel padlock; crack 0..1 draws a red fracture across the body; open_ lifts the shackle."""
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, S, int(S * 1.25)); c = cairo.Context(s); cx = S / 2
    by, bw, bh = S * .5, S * .78, S * .6
    c.set_line_width(S * .085); c.set_line_cap(cairo.LINE_CAP_ROUND)
    lift = S * .12 * open_
    g = cairo.LinearGradient(cx - S * .25, 0, cx + S * .25, 0); g.add_color_stop_rgb(0, .45, .46, .5); g.add_color_stop_rgb(.45, .95, .95, .97); g.add_color_stop_rgb(1, .4, .41, .45)
    c.set_source(g); c.move_to(cx - S * .22, by + 10 - lift * .2); c.line_to(cx - S * .22, by - S * .18 - lift); c.arc(cx, by - S * .18 - lift, S * .22, math.pi, 0); c.line_to(cx + S * .22, by + 10 - lift); c.stroke()
    x0, y0 = cx - bw / 2, by
    def rr(x, y, w, h, r): c.new_sub_path(); c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2); c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); c.close_path()
    rr(x0, y0, bw, bh, S * .07); g = cairo.LinearGradient(x0, y0, x0 + bw, y0 + bh); g.add_color_stop_rgb(0, .98, .98, .99); g.add_color_stop_rgb(.5, .7, .71, .75); g.add_color_stop_rgb(1, .32, .33, .37)
    c.set_source(g); c.fill()
    rr(x0 + 10, y0 + 10, bw - 20, bh * .16, S * .05); c.set_source_rgba(1, 1, 1, .35); c.fill()
    c.set_source_rgb(.12, .12, .14); c.arc(cx, y0 + bh * .45, S * .06, 0, 6.283); c.fill(); c.move_to(cx - S * .025, y0 + bh * .47); c.line_to(cx - S * .04, y0 + bh * .72); c.line_to(cx + S * .04, y0 + bh * .72); c.line_to(cx + S * .025, y0 + bh * .47); c.fill()
    if crack > 0:
        pts = [(x0 + bw * .05, y0 + bh * .3), (x0 + bw * .28, y0 + bh * .42), (x0 + bw * .38, y0 + bh * .3), (x0 + bw * .55, y0 + bh * .55), (x0 + bw * .7, y0 + bh * .4), (x0 + bw * .95, y0 + bh * .62)]
        n = 1 + crack * (len(pts) - 1); c.set_line_width(S * .022); c.set_source_rgb(.89, .1, .17); c.move_to(*pts[0])
        for i in range(1, int(n) + 1): c.line_to(*pts[min(i, len(pts) - 1)])
        fr = n - int(n)
        if int(n) < len(pts) - 1: a, b = pts[int(n)], pts[int(n) + 1]; c.line_to(a[0] + (b[0] - a[0]) * fr, a[1] + (b[1] - a[1]) * fr)
        c.stroke()
    h = int(S * 1.25); a = np.ndarray((h, S, 4), np.uint8, s.get_data()).astype(np.float32).copy(); al = a[..., 3:4] / 255
    rgb = np.where(al > 0, a[..., [2, 1, 0]] / np.maximum(al, 1e-3), 0); return np.concatenate([rgb, al], 2)
