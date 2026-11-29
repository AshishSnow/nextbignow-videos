"""77 seeds — 8 x 10 s documentary style tests, 1920x1080 30fps.
usage: python3 r77.py <style 1-8>   -> segs/s<N>.mp4 (video only)"""
import sys, os, math, subprocess, functools
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H, FPS, D = 1920, 1080, 30, 10.0
A = '/home/claude/studio/assets/77/'
F = '/home/claude/studio/fonts/doc/'
FONT = dict(anek=F + 'anek-c-800.ttf', anekl=F + 'anek-latin-800.ttf', serif=F + 'nserif-700.ttf', serif4=F + 'nserif-400.ttf',
            rozha=F + 'd_rozha-one.ttf', nsd=F + 'nsd-800.ttf', osw=F + 'pkg_oswald/package/files/oswald-latin-700-normal.woff',
            inter=F + 'pkg_fontsource-inter-5.3.0/package/files/inter-latin-800-normal.woff',
            inter4=F + 'pkg_fontsource-inter-5.3.0/package/files/inter-latin-400-normal.woff',
            pfi=F + 'pkg_fontsource-playfair-display-5.3.0/files/playfair-display-latin-400-italic.woff')
rng = np.random.default_rng(3)
def clamp(x, a=0., b=1.): return max(a, min(b, x))
def ease(x): x = clamp(x); return x * x * (3 - 2 * x)
def eout(x): x = clamp(x); return 1 - (1 - x) ** 3
def back(x, s=1.7): x = clamp(x); x -= 1; return x * x * ((s + 1) * x + s) + 1
def lerp(a, b, k): return a + (b - a) * k

# ---------- images
@functools.lru_cache(None)
def img(name, maxw=3000):
    im = cv2.imread(A + name, cv2.IMREAD_UNCHANGED)
    if im is None: raise SystemExit('missing ' + name)
    if im.ndim == 2: im = cv2.cvtColor(im, cv2.COLOR_GRAY2BGR)
    if im.shape[2] == 4: im = im[:, :, :3]
    im = cv2.cvtColor(im, cv2.COLOR_BGR2RGB)
    if im.shape[1] > maxw: im = cv2.resize(im, (maxw, int(im.shape[0] * maxw / im.shape[1])), interpolation=cv2.INTER_AREA)
    return im
def kb(im, z=1.0, cx=.5, cy=.5, rot=0.0, out=(W, H)):
    """cover-fit image into out, zoom z around normalised centre (cx,cy)."""
    ow, oh = out; h, w = im.shape[:2]
    s = max(ow / w, oh / h) * z
    tx = ow / 2 - cx * w * s; ty = oh / 2 - cy * h * s
    # keep inside
    tx = min(0, max(ow - w * s, tx)); ty = min(0, max(oh - h * s, ty))
    M = np.float32([[s, 0, tx], [0, s, ty]])
    if rot:
        R = cv2.getRotationMatrix2D((ow / 2, oh / 2), rot, 1.0); M = (np.vstack([R, [0, 0, 1]]) @ np.vstack([M, [0, 0, 1]]))[:2]
    return cv2.warpAffine(im, M, out, flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)

# ---------- video reader
class Vid:
    def __init__(s, name, start=0.0, speed=1.0, crop=None):
        vf = f"setpts=PTS/{speed},fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}"
        s.p = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', str(start), '-i', A + name, '-vf', vf, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'],
                               stdout=subprocess.PIPE); s.last = None
    def next(s):
        b = s.p.stdout.read(W * H * 3)
        if len(b) == W * H * 3: s.last = np.frombuffer(b, np.uint8).reshape(H, W, 3).copy()
        return s.last.copy()

# ---------- grade
GR = [(rng.standard_normal((H // 2, W // 2)) * 1.0).astype(np.float32) for _ in range(6)]
VIG = None
@functools.lru_cache(None)
def _vig(h, w):
    y, x = np.mgrid[0:h, 0:w]; r = np.sqrt(((x - w / 2) / (w / 2)) ** 2 + ((y - h / 2) / (h / 2)) ** 2)
    return np.clip(1 - .5 * r ** 2.2, 0, 1).astype(np.float32)
def vignette(f, k=.55):
    v = 1 - k * (1 - _vig(f.shape[0], f.shape[1]))
    return f * v[:, :, None]
def grade(f, mode, fi=0, grain=6.0, vig=.55):
    x = f.astype(np.float32) / 255
    if mode == 'gold':   # warm doc: lifted mids, teal shadows, gold highs
        x = x ** .95; lum = x.mean(2, keepdims=True)
        x = x + (np.array([.05, .02, -.04]) * lum) + (np.array([-.03, .0, .03]) * (1 - lum))
        x = np.clip(lum + (x - lum) * 1.18, 0, 1)
    elif mode == 'cold':
        lum = x.mean(2, keepdims=True); x = lum + (x - lum) * .35
        x = x * np.array([.86, .95, 1.0]); x = np.clip((x - .04) * 1.15, 0, 1) ** 1.15
    elif mode == 'sepia':
        lum = (x * [.3, .59, .11]).sum(2, keepdims=True); x = lum * np.array([1.08, .9, .66]) + .03
        x = np.clip((x - .05) * 1.2, 0, 1)
    elif mode == 'clean':
        lum = x.mean(2, keepdims=True); x = lum + (x - lum) * 1.12; x = np.clip((x - .02) * 1.06, 0, 1)
    elif mode == 'warm':
        lum = x.mean(2, keepdims=True); x = x * np.array([1.06, 1.0, .9]); x = lum + (x - lum) * 1.1; x = np.clip(x, 0, 1) ** .92
    elif mode == 'night':
        lum = x.mean(2, keepdims=True); x = lum + (x - lum) * .8; x = x * np.array([.92, .97, 1.02]); x = np.clip(x * .9, 0, 1)
    x = np.clip(x, 0, 1) * 255
    if vig: x = vignette(x, vig)
    if grain:
        g = cv2.resize(GR[fi % 6], (f.shape[1], f.shape[0]), interpolation=cv2.INTER_LINEAR); x = x + g[:, :, None] * grain
    return np.clip(x, 0, 255).astype(np.uint8)
def letterbox(f, ratio=2.35, k=1.0):
    bh = int((H - W / ratio) / 2 * k)
    if bh > 0: f[:bh] = 0; f[H - bh:] = 0
    return f

# ---------- text
@functools.lru_cache(None)
def font(key, size): return ImageFont.truetype(FONT[key], size, layout_engine=ImageFont.Layout.RAQM)
@functools.lru_cache(None)
def text_rgba(txt, key, size, col=(255, 255, 255), track=0, shadow=0, stroke=0, scol=(0, 0, 0)):
    f = font(key, size)
    if track:
        ws = [f.getlength(c) for c in txt]; tw = int(sum(ws) + track * (len(txt) - 1))
    else: tw = int(f.getlength(txt))
    pad = 30 + stroke; asc, desc = f.getmetrics()
    im = Image.new('RGBA', (tw + 2 * pad, asc + desc + 2 * pad), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    def draw(dx, dy, c, sw=0):
        if track:
            x = pad + dx
            for ch, w_ in zip(txt, ws): d.text((x, pad + dy), ch, font=f, fill=c, stroke_width=sw, stroke_fill=c); x += w_ + track
        else: d.text((pad + dx, pad + dy), txt, font=f, fill=c, stroke_width=sw, stroke_fill=c)
    if shadow:
        sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); d2 = d; d = ImageDraw.Draw(sh); draw(0, shadow // 2, (0, 0, 0, 170), stroke)
        sh = sh.filter(ImageFilter.GaussianBlur(shadow)); im = Image.alpha_composite(im, sh); d = ImageDraw.Draw(im)
    if stroke: draw(0, 0, scol + (255,), stroke)
    draw(0, 0, col + (255,))
    return np.array(im)
def put(f, rgba, x, y, alpha=1.0, anchor='lt', scale=1.0):
    if alpha <= 0: return
    if scale != 1.0:
        rgba = cv2.resize(rgba, (max(1, int(rgba.shape[1] * scale)), max(1, int(rgba.shape[0] * scale))), interpolation=cv2.INTER_AREA)
    h, w = rgba.shape[:2]
    if anchor == 'c': x, y = x - w / 2, y - h / 2
    elif anchor == 'lc': y = y - h / 2
    x, y = int(round(x)), int(round(y))
    x0, y0, x1, y1 = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
    if x0 >= x1 or y0 >= y1: return
    s = rgba[y0 - y:y1 - y, x0 - x:x1 - x]; a = s[:, :, 3:4].astype(np.float32) / 255 * alpha
    f[y0:y1, x0:x1] = (f[y0:y1, x0:x1] * (1 - a) + s[:, :, :3] * a).astype(np.uint8)
def rect(f, x0, y0, x1, y1, col, alpha=1.0):
    x0, y0, x1, y1 = [int(round(v)) for v in (x0, y0, x1, y1)]; x0, y0 = max(0, x0), max(0, y0); x1, y1 = min(W, x1), min(H, y1)
    if x1 <= x0 or y1 <= y0: return
    f[y0:y1, x0:x1] = (f[y0:y1, x0:x1] * (1 - alpha) + np.array(col) * alpha).astype(np.uint8)
def blur(f, k): return cv2.GaussianBlur(f, (0, 0), k) if k > .3 else f

# ---------- framed photo card (white thin border, shadow)
@functools.lru_cache(None)
def card(name, w, h, border=6, cx=.5, cy=.5, z=1.0, mode='cold'):
    ph = kb(img(name), z, cx, cy, out=(w, h)); ph = grade(ph, mode, 0, grain=0, vig=.25)
    pad = 40; im = np.zeros((h + 2 * border + 2 * pad, w + 2 * border + 2 * pad, 4), np.uint8)
    sh = np.zeros(im.shape[:2], np.float32); sh[pad + 12:pad + 12 + h + 2 * border, pad + 6:pad + 6 + w + 2 * border] = 1
    sh = cv2.GaussianBlur(sh, (0, 0), 14); im[:, :, 3] = (sh * 160).astype(np.uint8)
    im[pad:pad + h + 2 * border, pad:pad + w + 2 * border] = [235, 235, 235, 255]
    im[pad + border:pad + border + h, pad + border:pad + border + w, :3] = ph
    return im

# ---------- circle chip (for style 8)
@functools.lru_cache(None)
def chip(name, d, ring=10, cx=.5, cy=.5, z=1.4):
    ph = kb(img(name), z, cx, cy, out=(d, d)); ph = grade(ph, 'clean', 0, grain=0, vig=0)
    D_ = d + 2 * ring + 60; im = np.zeros((D_, D_, 4), np.uint8); c = D_ // 2
    sh = np.zeros((D_, D_), np.float32); cv2.circle(sh, (c + 4, c + 14), d // 2 + ring, 1, -1); sh = cv2.GaussianBlur(sh, (0, 0), 12)
    im[:, :, 3] = (sh * 150).astype(np.uint8)
    m = np.zeros((D_, D_), np.uint8); cv2.circle(m, (c, c), d // 2 + ring, 255, -1, cv2.LINE_AA)
    im[m > 0] = [250, 248, 240, 255]
    m2 = np.zeros((D_, D_), np.uint8); cv2.circle(m2, (c, c), d // 2, 255, -1, cv2.LINE_AA)
    sub = im[c - d // 2:c - d // 2 + d, c - d // 2:c - d // 2 + d]; mm = m2[c - d // 2:c - d // 2 + d, c - d // 2:c - d // 2 + d] > 0
    sub[mm, :3] = ph[mm]; sub[mm, 3] = 255
    return im

def lower_third(f, t, x, y, title, sub, red=(214, 34, 40), title_key='osw', tsize=64, ssize=24, sub_key='inter'):
    k = eout(t / .5)
    if k <= 0: return
    rect(f, x, y, x + 8, y + int(110 * k), red)
    ti = text_rgba(title, title_key, tsize, (245, 245, 245), shadow=6)
    put(f, ti, x + 22 - 30 + (1 - k) * -40, y - 34, k)
    if sub: put(f, text_rgba(sub, sub_key, ssize, (200, 200, 200), track=3), x + 24 - 30, y + 56, clamp((t - .25) / .4))

def tag(f, n, name):
    put(f, text_rgba(f'STYLE {n}  ·  {name}', 'inter', 20, (255, 255, 255), track=2), 40, 34, .55)

# ======================= STYLES
def s1(fi, t):    # FIELD TO JAR — Nat Geo
    if t < 4.0:
        fr = kb(img('flax.jpg'), 1.35, lerp(.38, .62, t / 4), .5, rot=-2); fr = grade(fr, 'gold', fi)
    else:
        u = t - 4.0; fr = kb(img('sunseed.jpg'), lerp(1.25, 1.1, ease(u / 6)), .5, .55, rot=lerp(1.5, 0, ease(u / 6))); fr = grade(fr, 'gold', fi)
        if u < .12: fr = np.clip(fr.astype(np.int16) + int(140 * (1 - u / .12)), 0, 255).astype(np.uint8)
    fr = letterbox(fr, 2.35)
    lower_third(fr, t - 6.2, 150, 760, 'बालों का खाना', 'FIVE SEEDS  ·  EPISODE 01', title_key='nsd', tsize=70)
    return fr

def s2(fi, t):    # INVESTIGATION FILE — satellite map + pinned cards
    z = lerp(1.0, 1.22, ease(t / 10)); fr = kb(img('india.png'), z, .45, .5); fr = grade(fr, 'cold', fi, grain=8, vig=.7)
    fr = (fr * .72).astype(np.uint8)
    # red pulse over the subcontinent
    c = (int(W * .44), int(H * .5)); R = 380 * ease(t / 1.6)
    ov = np.zeros((H, W), np.float32); cv2.circle(ov, c, int(max(1, R)), 1, -1); ov = cv2.GaussianBlur(ov, (0, 0), 60)
    red = np.array([200, 20, 30], np.float32); fr = (fr * (1 - .45 * ov[:, :, None]) + red * .45 * ov[:, :, None]).astype(np.uint8)
    for k in range(3):   # scan rings
        rr = ((t * 160 + k * 220) % 660)
        if t > .6: cv2.circle(fr, c, int(rr), (230, 60, 60), 2, cv2.LINE_AA)
    # dashed route lines + cards
    cards = [(1.6, 'comb.jpg', 330, 470, 330, 230, -3, .5, .5, 'कंघी में बाल'), (2.6, 'pills.jpg', 1460, 300, 330, 230, 2, .5, .45, 'गोलियाँ'), (3.6, 'pumpkin.jpg', 1420, 760, 360, 240, -2, .5, .5, 'या बीज')]
    for t0, nm, x, y, w, h, r_, cx, cy, lab in cards:
        u = t - t0
        if u < 0: continue
        k = back(u / .35); cim = card(nm, w, h, 5, cx, cy, 1.2, 'cold')
        cim = cv2.warpAffine(cim, cv2.getRotationMatrix2D((cim.shape[1] / 2, cim.shape[0] / 2), r_, 1), (cim.shape[1], cim.shape[0]))
        # dashed line from pulse to card
        n = 18; L = clamp(u / .5)
        for i in range(int(n * L)):
            if i % 2: continue
            a0, a1 = i / n, (i + 1) / n
            p0 = (int(lerp(c[0], x, a0)), int(lerp(c[1], y, a0))); p1 = (int(lerp(c[0], x, a1)), int(lerp(c[1], y, a1)))
            cv2.line(fr, p0, p1, (235, 235, 235), 2, cv2.LINE_AA)
        put(fr, cim, x, y, min(1, u / .12), 'c', lerp(1.4, 1.0, k))
        if u > .3:
            lb = text_rgba(lab, 'nsd', 34, (255, 255, 255)); hh = lb.shape[0]
            rect(fr, x - lb.shape[1] / 2 + 20, y + h / 2 + 22, x + lb.shape[1] / 2 - 20, y + h / 2 + 70, (200, 20, 30), .9 * clamp((u - .3) / .2))
            put(fr, lb, x, y + h / 2 + 44, clamp((u - .3) / .2), 'c')
        if u < .05: fr = np.clip(fr.astype(np.int16) + 60, 0, 255).astype(np.uint8)
    # stat box
    u = t - 5.2
    if u > 0:
        k = eout(u / .4); bx, by = 160, 760
        rect(fr, bx, by, bx + 470 * k, by + 170, (12, 12, 14), .85)
        cv2.rectangle(fr, (bx, by), (int(bx + 470 * k), by + 170), (180, 180, 180), 1, cv2.LINE_AA)
        if k > .6:
            put(fr, text_rgba('रोज़ 50–100', 'nsd', 70, (232, 40, 48)), bx + 245, by + 62, clamp((u - .2) / .3), 'c')
            rect(fr, bx + 60, by + 112, bx + 410, by + 115, (232, 40, 48))
            put(fr, text_rgba('NORMAL HAIR FALL  ·  PER DAY', 'inter4', 22, (220, 220, 220), track=2), bx + 245, by + 140, clamp((u - .3) / .3), 'c')
    lower_third(fr, t - .2, 70, 120, "THE HAIR FILE", 'FRESHNESTHUB  ·  HEALTH INVESTIGATION', tsize=58)
    # scanlines
    fr[::3] = (fr[::3] * .9).astype(np.uint8)
    return fr

def s3(fi, t):    # 100 YEARS AGO
    flick = 1 + .05 * math.sin(fi * 2.7) + .03 * rng.standard_normal()
    if t < 4.3:
        fr = kb(img('oldbook.jpg'), lerp(1.05, 1.25, ease(t / 4.3)), .5, .35); fr = grade(fr, 'sepia', fi, grain=14, vig=.8)
    elif t < 7.0:
        fr = kb(img('old1915.jpg'), lerp(1.1, 1.3, ease((t - 4.3) / 2.7)), .5, .4); fr = grade(fr, 'sepia', fi, grain=14, vig=.8)
    else:
        fr = kb(img('flaxjar.jpg'), lerp(1.2, 1.08, ease((t - 7) / 3)), .5, .5); fr = grade(fr, 'warm', fi, grain=5)
    if t < 7.0:
        fr = np.clip(fr * flick, 0, 255).astype(np.uint8)
        for _ in range(2):   # scratches
            x = int(rng.uniform(0, W)); cv2.line(fr, (x, 0), (x + int(rng.uniform(-20, 20)), H), (230, 220, 200), 1)
        if rng.random() < .3: cv2.circle(fr, (int(rng.uniform(0, W)), int(rng.uniform(0, H))), int(rng.uniform(2, 6)), (20, 15, 10), -1)
    # film burn into colour
    u = t - 6.6
    if 0 < u < .8:
        k = math.sin(math.pi * u / .8); burn = np.zeros((H, W, 3), np.float32)
        cv2.circle(burn, (int(W * .7), int(H * .4)), int(900 * k + 50), (255, 150, 40), -1); burn = cv2.GaussianBlur(burn, (0, 0), 120)
        fr = np.clip(fr + burn * 1.4 * k, 0, 255).astype(np.uint8)
    # chrome title
    if 1.6 < t < 6.9:
        a = clamp((t - 1.6) / .6) * clamp((6.9 - t) / .3)
        band = np.linspace(0, 1, H)[:, None, None] ** 2.5; fr = (fr * (1 - .75 * a * band)).astype(np.uint8)
        ti = chrome('100 साल पहले', 150); put(fr, ti, W / 2, H * .74, a, 'c', lerp(1.1, 1.0, ease((t - 1.6) / 3.5)))
        put(fr, text_rgba('भी लोग बाल झड़ने से परेशान थे', 'serif', 46, (245, 235, 215), shadow=8), W / 2, H * .74 + 120, clamp((t - 2.4) / .6) * clamp((6.9 - t) / .3), 'c')
    if t > 7.5:
        a = clamp((t - 7.5) / .6)
        fr = (blur(fr, 6 * a) * (1 - .55 * a)).astype(np.uint8)
        put(fr, chrome('दादी का नुस्खा', 150), W / 2, H * .44, a, 'c', lerp(1.1, 1, ease((t - 7.5) / 2)))
        put(fr, text_rgba('Part - 1', 'pfi', 64, (245, 240, 230), shadow=8), W / 2, H * .44 + 140, clamp((t - 8.2) / .5), 'c')
    return letterbox(fr, 2.0)

@functools.lru_cache(None)
def chrome(txt, size):
    base = text_rgba(txt, 'rozha', size, (255, 255, 255))
    h, w = base.shape[:2]; a = base[:, :, 3:4].astype(np.float32) / 255
    y = np.linspace(0, 1, h)[:, None, None]
    grad = np.clip(np.concatenate([235 - 120 * np.abs(y - .55) * 2.2 + 20 * np.sin(y * 9)] * 3, 2), 60, 255) * np.array([1.0, .97, .9])
    col = np.broadcast_to(grad, (h, w, 3))
    out = np.zeros((h + 20, w + 20, 4), np.float32)
    sh = cv2.GaussianBlur(np.pad(a[:, :, 0], 10), (0, 0), 10); out[:, :, 3] = sh * 200    # soft shadow
    for d in range(10, 0, -1):    # extrusion
        out[10 + d // 2:10 + d // 2 + h, 10:10 + w, :3] = np.where(a > .5, 70 - d * 3, out[10 + d // 2:10 + d // 2 + h, 10:10 + w, :3])
        out[10 + d // 2:10 + d // 2 + h, 10:10 + w, 3] = np.maximum(out[10 + d // 2:10 + d // 2 + h, 10:10 + w, 3], a[:, :, 0] * 255)
    m = a[:, :, 0] > .02
    out[10:10 + h, 10:10 + w, :3][m] = (col * a + out[10:10 + h, 10:10 + w, :3] * (1 - a))[m]
    out[10:10 + h, 10:10 + w, 3] = np.maximum(out[10:10 + h, 10:10 + w, 3], a[:, :, 0] * 255)
    return np.clip(out, 0, 255).astype(np.uint8)

def s4(fi, t):    # SEED AWAKENS — time-lapse -> follicle
    global V4
    if fi == 0: V4 = Vid('germ.webm', 0.0, VSPEED.get('germ', 3.0))
    if t < 5.5:
        fr = V4.next(); fr = kb(fr, lerp(1.32, 1.45, t / 5.5), .5, .55); fr = grade(fr, 'clean', fi, grain=4)
        put(fr, text_rgba('बालों के लिए 5 बीज', 'serif', 92, (255, 255, 255), shadow=12), W / 2, H * .82, clamp((t - 1.2) / .8) * clamp((5.3 - t) / .3), 'c')
    else:
        u = t - 5.5; d = img('follicle.png')
        fr = np.full((H, W, 3), 14, np.uint8)
        diag = kb(d, lerp(1.0, 1.35, ease(u / 4.5)), .28, .5, out=(W, H))
        fr = diag; fr = grade(fr, 'clean', fi, grain=3, vig=.5)
        if u < .15: fr = np.clip(fr.astype(np.int16) + int(200 * (1 - u / .15)), 0, 255).astype(np.uint8)
        if u > 1.2:
            k = eout((u - 1.2) / .6); px, py = int(W * .36), int(H * .7)
            cv2.circle(fr, (px, py), int(16 + 6 * math.sin(u * 6)), (214, 34, 40), 3, cv2.LINE_AA)
            cv2.line(fr, (px + 18, py - 10), (int(px + 18 + 330 * k), int(py - 160 * k)), (214, 34, 40), 3, cv2.LINE_AA)
            if k > .9:
                rect(fr, px + 340, py - 230, px + 900, py - 100, (255, 255, 255), .92)
                put(fr, text_rgba('जड़ — यहीं बनता है बाल', 'nsd', 52, (20, 20, 20)), px + 370, py - 228, clamp((u - 1.8) / .3))
    return fr
VSPEED = {}

def s5(fi, t):    # SPECIMEN MUSEUM
    fr = np.zeros((H, W, 3), np.float32)
    # spotlight cone
    y, x = np.mgrid[0:H, 0:W]
    spot = np.exp(-(((x - W * .4) / 520) ** 2 + ((y - H * .58) / 300) ** 2)) * .32 + np.clip(1 - np.abs(x - W * .4) / (220 + y * .45), 0, 1) * (y < H * .6) * .07
    fr += (spot[:, :, None] * np.array([255, 240, 215]))
    fr = np.clip(fr, 0, 255).astype(np.uint8)
    spec = [(0, 'pumpkin_cut.png', 'SPECIMEN  01', 'कद्दू के बीज', 'ज़िंक  ·  रोज़ 1 चम्मच'), (5, 'sesame_cut.png', 'SPECIMEN  02', 'काले तिल', 'आयरन  ·  रोज़ 1 चम्मच')]
    for t0, nm, code, name, info in spec:
        u = t - t0
        if not (0 <= u < 5): continue
        a = clamp(u / .5) * clamp((5 - u) / .4)
        cut = cutout(nm); sc = 1.0 + .03 * math.sin(u * 1.3)
        ang = 6 * math.sin(u * .9)
        M = cv2.getRotationMatrix2D((cut.shape[1] / 2, cut.shape[0] / 2), ang, sc)
        rc = cv2.warpAffine(cut, M, (cut.shape[1], cut.shape[0]))
        # floor shadow
        sh = np.zeros((H, W), np.float32); cv2.ellipse(sh, (int(W * .4), int(H * .8)), (300, 40), 0, 0, 360, 1, -1); sh = cv2.GaussianBlur(sh, (0, 0), 25)
        fr = (fr * (1 - .7 * sh[:, :, None] * a)).astype(np.uint8)
        put(fr, rc, W * .4, H * .55 + 8 * math.sin(u * 1.1), a, 'c')
        # tag line
        k = eout((u - .6) / .7); x0, y0 = int(W * .4 + 260), int(H * .45)
        if k > 0:
            cv2.line(fr, (x0, y0), (int(x0 + 220 * k), y0), (230, 225, 210), 2, cv2.LINE_AA); cv2.circle(fr, (x0, y0), 6, (230, 225, 210), -1, cv2.LINE_AA)
        tx = x0 + 250
        put(fr, text_rgba(code, 'osw', 34, (214, 170, 90), track=6), tx, y0 - 135, a * clamp((u - 1.0) / .4))
        put(fr, text_rgba(name, 'serif', 84, (245, 240, 230)), tx - 6, y0 - 60, a * clamp((u - 1.2) / .4))
        put(fr, text_rgba(info, 'nsd', 40, (200, 195, 185)), tx, y0 + 64, a * clamp((u - 1.5) / .4))
    # ruler
    for i in range(0, 61):
        xx = int(W * .4 - 300 + i * 10); hh = 24 if i % 10 == 0 else 12
        cv2.line(fr, (xx, H - 120), (xx, H - 120 + hh), (150, 145, 135), 1)
    put(fr, text_rgba('0', 'inter4', 18, (150, 145, 135)), W * .4 - 306, H - 90); put(fr, text_rgba('6 mm', 'inter4', 18, (150, 145, 135)), W * .4 + 290, H - 90)
    return grade(fr, 'clean', fi, grain=5, vig=.4)

@functools.lru_cache(None)
def cutout(name):
    im = cv2.imread(A + name, cv2.IMREAD_UNCHANGED); im = cv2.cvtColor(im, cv2.COLOR_BGRA2RGBA)
    s = 640 / max(im.shape[:2]); return cv2.resize(im, (int(im.shape[1] * s), int(im.shape[0] * s)), interpolation=cv2.INTER_AREA)

DUST = rng.uniform(0, 1, (70, 4))
def s6(fi, t):    # MACRO PLANET
    im = img('sesame.jpg'); z = lerp(5.5, 1.05, ease((t - .3) / 8.5))
    fr = kb(im, z, .52, .48, rot=lerp(8, 0, ease(t / 9)))
    fr = blur(fr, lerp(9, 0, ease(t / 2.6)))
    fr = grade(fr, 'warm', fi, grain=4, vig=.75)
    # rim light from top-left
    y, x = np.mgrid[0:H:4, 0:W:4]; lt = np.clip(1 - np.sqrt((x / W) ** 2 + (y / H) ** 2) * 1.1, 0, 1)
    lt = cv2.resize(lt.astype(np.float32), (W, H)); fr = np.clip(fr + lt[:, :, None] * np.array([60, 45, 20]), 0, 255).astype(np.uint8)
    for px, py, sp, sz in DUST:   # floating dust in the light
        xx = int((px * W + t * 25 * sp) % W); yy = int((py * H - t * 12 * sp) % H)
        cv2.circle(fr, (xx, yy), int(1 + sz * 2.5), (255, 240, 210), -1, cv2.LINE_AA)
    if t > 6.3:
        a = clamp((t - 6.3) / .8)
        sh = np.zeros((H, W), np.float32); cv2.ellipse(sh, (W // 2, int(H * .47)), (520, 190), 0, 0, 360, 1, -1); sh = cv2.GaussianBlur(sh, (0, 0), 60)
        fr = (fr * (1 - .55 * a * sh[:, :, None])).astype(np.uint8)
        put(fr, text_rgba('काले तिल', 'serif', 110, (255, 248, 235), shadow=14), W / 2, H * .42, a, 'c')
        rect(fr, W / 2 - 60 * a, H * .42 + 80, W / 2 + 60 * a, H * .42 + 83, (230, 190, 110))
        put(fr, text_rgba('IRON  ·  ZINC  ·  CALCIUM', 'inter4', 26, (235, 225, 205), track=6), W / 2, H * .42 + 118, clamp((t - 7.0) / .6), 'c')
    return fr

def pill(txt, size=40):
    f = font('nsd', size); x0, y0, x1, y1 = f.getbbox(txt); tw, th = x1 - x0, y1 - y0
    pw, ph = tw + 90, th + 44
    im = Image.new('RGBA', (pw + 20, ph + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((10, 10, 10 + pw, 10 + ph), ph // 2, fill=(245, 243, 238, 238))
    d.ellipse((34, 10 + ph // 2 - 9, 52, 10 + ph // 2 + 9), fill=(214, 34, 40, 255))
    d.text((66 - x0, 10 + 22 - y0), txt, font=f, fill=(25, 25, 25, 255)); return np.array(im)
def s7(fi, t):    # KITCHEN DOC
    shots = [(0, 3.8, 'flaxjar.jpg', (1.25, 1.1), (.5, .45), 'अलसी — पीसकर'), (3.4, 7.0, 'methi2.jpg', (1.1, 1.25), (.45, .5), 'मेथी दाना'), (6.6, 10.5, 'pumpkin2.jpg', (1.3, 1.12), (.55, .5), 'कद्दू के बीज')]
    fr = None
    for t0, t1, nm, (z0, z1), (cx, cy), lab in shots:
        if not (t0 <= t < t1): continue
        u = (t - t0) / (t1 - t0); f_ = kb(img(nm), lerp(z0, z1, ease(u)), cx + .03 * u, cy, out=(W, H)); f_ = grade(f_, 'warm', fi, grain=4, vig=.5)
        # window light leak
        y, x = np.mgrid[0:H:4, 0:W:4]; lk = np.clip(1 - ((x - W * (.85 - .1 * u)) ** 2 / (W * .5) ** 2 + (y / (H * .9)) ** 2), 0, 1)
        f_ = np.clip(f_ + cv2.resize(lk.astype(np.float32), (W, H))[:, :, None] * np.array([40, 30, 12]), 0, 255).astype(np.uint8)
        put(f_, pill(lab, 46), 170, H - 260, clamp((t - t0 - .7) / .4) * clamp((t1 - t - .2) / .3))
        if fr is None: fr = f_
        else:
            a = clamp((t - t0) / .4); fr = (fr * (1 - a) + f_ * a).astype(np.uint8)
    # soft bloom
    b = cv2.GaussianBlur(fr, (0, 0), 18); fr = np.clip(fr * .92 + b * .1, 0, 255).astype(np.uint8)
    return fr

def anek_card(txt, size, bg=(20, 20, 24), fg=(255, 255, 255), hi=None):
    f = font('anek', size); x0, y0, x1, y1 = f.getbbox(txt); tw, th = x1 - x0, y1 - y0
    px, py = int(size * .35), int(size * .22); w_, h_ = tw + 2 * px, th + 2 * py
    im = Image.new('RGBA', (w_ + 24, h_ + 24), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle((16, 18, 16 + w_, 18 + h_), fill=(0, 0, 0, 90))
    d.rectangle((8, 8, 8 + w_, 8 + h_), fill=bg + (245,))
    d.text((8 + px - x0, 8 + py - y0), txt, font=f, fill=fg + (255,)); return np.array(im)
def s8(fi, t):    # OUR STYLE UPGRADED — real photo + news cards + chips into jar
    if t < 3.2:
        fr = kb(img('comb.jpg'), lerp(1.3, 1.15, ease(t / 3.2)), .5, .5); fr = grade(fr, 'night', fi, grain=5, vig=.7)
        k = back((t - .3) / .35); put(fr, anek_card('बाल झड़ रहे हैं', 120, (214, 34, 40)), W / 2, H * .5, min(1, (t - .3) * 6), 'c', lerp(1.5, 1, k))
    else:
        u = t - 3.2
        bg = blur(kb(img('flaxjar.jpg'), 1.2, .5, .5), 14); fr = grade(bg, 'night', fi, grain=4, vig=.8); fr = (fr * .55).astype(np.uint8)
        put(fr, anek_card('रोज़ खाइए ये पाँच बीज', 92, (245, 196, 40), (20, 20, 20)), W / 2, 150, clamp(u / .3), 'c', lerp(1.2, 1, back(u / .35)))
        jar = cutout('jar_cut.png'); put(fr, jar, W / 2, H * .55, clamp(u / .4), 'c', .8)
        seeds = [('pumpkin.jpg', 'कद्दू'), ('sesame.jpg', 'काले तिल'), ('sunseed.jpg', 'सूरजमुखी'), ('flax.jpg', 'अलसी'), ('methi.jpg', 'मेथी')]
        pos = [(360, 400), (560, 760), (W - 360, 400), (W - 560, 760), (W / 2, 900)]
        for i, ((nm, lab), (px, py)) in enumerate(zip(seeds, pos)):
            s0 = .5 + i * 1.15; v = u - s0
            if v < 0: continue
            k = back(v / .4); ch = chip(nm, 210)
            put(fr, ch, px, py - (1 - eout(v / .4)) * 260, min(1, v * 6), 'c', lerp(.4, 1, k))
            if v > .25:
                lb = anek_card(lab, 44, (250, 248, 240), (20, 20, 20))
                if i == 4: put(fr, lb, px + 150, py, clamp((v - .25) / .2), 'lc')
                else: put(fr, lb, px, py + 165, clamp((v - .25) / .2), 'c')
    return fr

STY = {1: (s1, 'CINEMA MACRO'), 2: (s2, 'INVESTIGATION FILE'), 3: (s3, '100 YEARS AGO'), 4: (s4, 'SEED AWAKENS'),
       5: (s5, 'SPECIMEN MUSEUM'), 6: (s6, 'MACRO PLANET'), 7: (s7, 'KITCHEN DOC'), 8: (s8, 'OUR STYLE UPGRADED')}
if __name__ == '__main__':
    n = int(sys.argv[1]); fn, name = STY[n]
    if n == 4:   # fit the whole germination clip into 5.5 s
        dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', A + 'germ.webm'], capture_output=True, text=True).stdout)
        VSPEED['germ'] = max(1.0, dur / 5.6)
    only = sys.argv[2] if len(sys.argv) > 2 else None
    if only:   # stills: r77.py N t1,t2
        ts = [float(x) for x in only.split(',')]; fi = 0
        for k in range(int(max(ts) * FPS) + 1):
            tt = k / FPS; fr = fn(k, tt)
            if any(abs(tt - x) < .5 / FPS for x in ts):
                tag(fr, n, name); cv2.imwrite(f'/tmp/s{n}_{tt:.1f}.jpg', cv2.cvtColor(fr, cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 90])
        sys.exit()
    os.makedirs('segs', exist_ok=True); out = f'segs/s{n}.tmp.mp4'
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    for k in range(int(D * FPS)):
        fr = fn(k, k / FPS); tag(fr, n, name); p.stdin.write(fr.tobytes())
    p.stdin.close(); p.wait()
    if p.returncode == 0: os.replace(out, f'segs/s{n}.mp4')
