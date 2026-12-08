
# ---------- Dietocare theme: white page, thin yellow frame, black/red Devanagari type, small wordmark
TOTAL = 70.0
DY = (232, 176, 0); DRED = (200, 30, 30); DBLK = (22, 22, 22)
_FT = {}
def _font(name, sz):
    k = (name, sz)
    if k not in _FT: _FT[k] = ImageFont.truetype('/home/claude/studio/fonts/doc/' + name, sz, layout_engine=ImageFont.Layout.RAQM)
    return _FT[k]
@functools.lru_cache(maxsize=16)
def bg(hexc):
    return np.full((H, W, 3), 255, np.uint8)
@functools.lru_cache(maxsize=300)
def _txt_img(txt, size, col):
    f = _font('nsd-900.ttf', size); d0 = ImageDraw.Draw(Image.new('RGBA', (8, 8)))
    b = d0.textbbox((0, 0), txt, font=f); w, h = b[2] - b[0] + 40, b[3] - b[1] + 50
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((20 - b[0], 22 - b[1]), txt, font=f, fill=col + (255,), stroke_width=4, stroke_fill=(255, 255, 255, 255))
    return np.array(im)
@functools.lru_cache(maxsize=300)
def _chip_img(txt, size, kind):
    f = _font('nsd-800.ttf', size); d0 = ImageDraw.Draw(Image.new('RGBA', (8, 8)))
    b = d0.textbbox((0, 0), txt, font=f); tw, th = b[2] - b[0], b[3] - b[1]
    pw, ph = tw + size * 1.1, th + size * .9; im = Image.new('RGBA', (int(pw) + 12, int(ph) + 14), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    fill, tc = ((200, 30, 30, 255), (255, 255, 255, 255)) if kind == 2 else ((242, 180, 0, 255), (22, 22, 22, 255))
    d.rounded_rectangle((6, 10, pw + 6, ph + 10), radius=int(ph / 2), fill=(0, 0, 0, 40))
    d.rounded_rectangle((4, 4, pw + 4, ph + 4), radius=int(ph / 2), fill=fill)
    d.text((4 + (pw - tw) / 2 - b[0], 4 + (ph - th) / 2 - b[1]), txt, font=f, fill=tc)
    return np.array(im)
def _pop(fr, im, x, y, t, rot=0.0):
    if t <= 0: return
    k = clamp(t / .28); pop = 1 + .25 * (1 - back(k)) if k < 1 else 1.0
    s0 = min(1.0, (W - 130) / im.shape[1]); put(fr, im, x, y, s0 * pop, min(1, k * 3), rot)
def title(fr, txt, t, kind=0, size=112): _pop(fr, _txt_img(txt, size, DRED if kind == 3 else DBLK), CX, 440, t)
def title2(fr, txt, t, kind=3, size=104): _pop(fr, _txt_img(txt, size, DRED if kind == 3 else DBLK), CX, 590, t)
def pcard(fr, txt, x, y, t, size=100, kind=0, rot=0.0): _pop(fr, _chip_img(txt, size, kind), x, y, t, rot)
_WM = None
def overlay(fr):
    global _WM
    if _WM is None:
        im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.rounded_rectangle((16, 16, W - 16, H - 16), radius=40, outline=DY + (255,), width=14)
        lg = Image.open('/home/claude/studio/clients/dietocare/logo.png').resize((128, 128), Image.LANCZOS); im.alpha_composite(lg, (72, 200))
        _WM = np.array(im)
    a = _WM[..., 3:4].astype(np.float32) / 255; fr[:] = (fr * (1 - a) + _WM[..., :3] * a).astype(np.uint8)

