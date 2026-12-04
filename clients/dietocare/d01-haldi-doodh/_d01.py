
# ---------- Dietocare theme: white page, thin yellow frame, black/red Devanagari type, small wordmark
TOTAL = 45.6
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
        f = _font('anek-latin-800.ttf', 44); tw = d.textlength('Dietocare', font=f)
        d.text(((W - tw) / 2, 268), 'Dietocare', font=f, fill=DBLK + (255,)); d.line(((W - 120) / 2, 330, (W + 120) / 2, 330), fill=DY + (255,), width=5)
        _WM = np.array(im)
    a = _WM[..., 3:4].astype(np.float32) / 255; fr[:] = (fr * (1 - a) + _WM[..., :3] * a).astype(np.uint8)

# ---------- props
def turmeric(c, x, y, s, T, mood='happy', seed=3001, hop_=0.0):
    y -= 40 * hop_ * s; shadow(c, x, y + 100 * s, 150 * s); c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    for (ox, oy, ln, a) in ((-90, -40, 110, -1.1), (30, -50, 120, -1.45), (120, -30, 90, -.7)):
        c.save(); c.translate(ox, oy); c.rotate(a); P = [(0, -24), (ln, -18), (ln + 18, 0), (ln, 18), (0, 24)]
        ink(c, 'C98236', T, P, seed + int(ox) + 50, 7, amp=.8)
        for k in range(2): c.move_to(ln * (.35 + .3 * k), -20); c.line_to(ln * (.35 + .3 * k), 20)
        c.set_source_rgba(.35, .2, .05, .6); c.set_line_width(3); c.stroke(); c.restore()
    P = [(-190, -30), (-120, -60), (0, -66), (120, -58), (200, -20), (190, 40), (100, 62), (-40, 66), (-170, 44)]
    ink(c, 'D08A35', T, P, seed, 8, amp=.9); _shade(c, wob_pts(P, T, .9, seed), 'E8AE5E', '8A4F12')
    path(c, wob_pts(P, T, .9, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    for xx in (-130, -60, 70, 140): c.move_to(xx, -56); c.curve_to(xx + 10, -20, xx - 10, 20, xx, 56)
    c.set_source_rgba(.35, .2, .05, .55); c.set_line_width(4); c.stroke()
    ink(c, 'F7A21B', T, ellipse_pts(-188, 6, 22, 48, 22), seed + 7, 6, amp=.5)
    face2(c, 20, 10, .85, mood, T, blink=((int(T * 8) + seed) % 43 == 0)); c.restore()
def pepper(c, x, y, r, T, mood='happy', seed=3031, hop_=0.0):
    y -= 30 * hop_; shadow(c, x, y + r * 1.05, r * .9); c.save(); c.translate(x, y)
    P = ellipse_pts(0, 0, r, r, 30); ink(c, '2A2420', T, P, seed, 6, amp=.8); _shade(c, wob_pts(P, T, .8, seed), '5A4E46', '0E0B09')
    for j in range(3): c.move_to(-r * .6 + j * r * .4, -r * .7); c.curve_to(-r * .5 + j * r * .4, -r * .2, -r * .7 + j * r * .4, r * .2, -r * .6 + j * r * .4, r * .7)
    c.set_source_rgba(1, 1, 1, .18); c.set_line_width(3); c.stroke()
    face2(c, 0, r * .1, r / 110, mood, T, dark=True); c.restore()
def haldi_glass(c, x, y, s, T, mood='happy', seed=3061, steam_k=1.0):
    shadow(c, x, y + 150 * s, 80 * s); c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    B = [(-85, -120), (85, -120), (70, 140), (-70, 140)]; ink(c, 'EAF6FB', T, B, seed, 8, amp=.8)
    ink(c, 'F2C14E', T, [(-80, -70), (80, -70), (70, 135), (-70, 135)], seed + 1, 0, amp=.6)
    path(c, wob_pts(B, T, .8, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    face2(c, 0, 40, .9, mood, T, blink=((int(T * 8) + seed) % 39 == 0)); c.restore()
    if steam_k > 0: steam(c, x, y - 140 * s, T, 3)
def boost(c, x0, y0, x1, y1, T, k=1.0, col=(.95, .6, .1)):
    for j in range(3):
        ph = (T * 1.2 + j / 3) % 1; xx = lerp(x0, x1, ph); yy = lerp(y0, y1, ph)
        c.move_to(xx - 18, yy + 10); c.line_to(xx, yy - 12); c.line_to(xx + 18, yy + 10)
        c.set_source_rgba(col[0], col[1], col[2], k * (1 - ph * .6)); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()

# ---------- scenes
def scene_s1(fr, t, T):   # hook / cover (0-5.6)
    fr[:] = bg('fff'); s, c = layer()
    blob(c, 300, 1130, 1.6, T, 'sad', cough=.5 + .5 * math.sin(T * 6), scarf=True)
    haldi_glass(c, 790, 1150, 1.6, T, 'happy')
    comp(fr, s)
    title(fr, 'सर्दी-ज़ुकाम? रात को', t + 2, 0, 100); title2(fr, 'बस ये एक कप पी लो', t + 2, 0, 100)
    pcard(fr, 'हल्दी + काली मिर्च वाला दूध', CX, 760, t + 2 if t < 3.0 else t - 3.4 + 2, 50, 2)

def scene_s2(fr, t, T):   # haldi (0-5.7)
    fr[:] = bg('fff'); s, c = layer()
    kk = clamp((t - 1.2) / 2.8)
    throat(c, 760, 1150, .85, T, itch=1 - kk, coat=kk)
    turmeric(c, 290, 1200, 1.0 * back(clamp(t / .35)), T, 'happy')
    comp(fr, s); title(fr, 'हल्दी', t + .2, 3, 130)
    if t > .89: title2(fr, 'गले की सूजन कम', t - .89, 0, 100)
    if t > 3.91: pcard(fr, 'खराश में आराम', 300, 960, t - 3.91, 50, 0, -3)

def scene_s3(fr, t, T):   # kali mirch (0-6.55)
    fr[:] = bg('fff'); s, c = layer()
    if t < 3.76:
        turmeric(c, 720, 1180, 1.15, T, 'happy')
        for j in range(3): pepper(c, 170 + j * 105, 1200 - (j % 2) * 80, 68 * back(clamp((t - .1 - .12 * j) / .3)), T, 'happy', seed=3031 + j, hop_=hop(T + j * .2))
        if t > 1.08:
            boost(c, 450, 1180, 560, 1180, T, clamp((t - 1.08) / .4))
            rg = cairo.RadialGradient(700, 1180, 40, 700, 1180, 330); a = .45 * clamp((t - 1.08) / .8)
            rg.add_color_stop_rgba(0, 1, .75, .2, a); rg.add_color_stop_rgba(1, 1, .75, .2, 0); c.arc(700, 1180, 330, 0, 6.29); c.set_source(rg); c.fill()
            turmeric(c, 720, 1180, 1.15 + .08 * math.sin(T * 5), T, 'happy')
        comp(fr, s); title(fr, 'काली मिर्च', t + .2, 3, 124)
        if t > 1.08: title2(fr, 'हल्दी का असर कई गुना', t - 1.08, 0, 96)
    else:
        u = t - 3.76
        turmeric(c, 540, 1180, 1.5, T, 'sad'); big_x(c, 540, 1180, 240, back(clamp((u - .4) / .3)))
        comp(fr, s); title(fr, 'अकेली हल्दी', u + .2, 0, 116); title2(fr, 'ठीक से लगती नहीं', u - .3, 3, 100)

def scene_s4(fr, t, T):   # warm milk (0-4.33)
    fr[:] = bg('fff'); s, c = layer()
    if t < 2.75:
        throat(c, 540, 1180, 1.0, T, itch=0, coat=0, warm=clamp(t / 1.2))
        comp(fr, s); title(fr, 'गर्म दूध', t + .2, 3, 124)
        if t > 1.1: title2(fr, 'गले को सेंक', t - 1.1, 0, 108)
    else:
        u = t - 2.75
        blob(c, 540, 1150, 1.6, T, 'squint', scarf=False); moon(c, 860, 880, 75, T); zzz(c, 720, 930, T)
        comp(fr, s); title(fr, 'और नींद अच्छी', u + .2, 0, 112)

def scene_s5(fr, t, T):   # recipe (0-9.24)
    fr[:] = bg('fff'); s, c = layer()
    if t < 5.14:
        haldi_glass(c, 220, 1110, 1.0 * back(clamp((t - .86) / .3)), T, 'happy', steam_k=0) if t > .86 else None
        if t > 1.98: turmeric(c, 560, 1140, .7 * back(clamp((t - 1.98) / .3)), T, 'happy')
        if t > 3.41:
            for j in range(3): pepper(c, 850 + (j - 1) * 75, 1140 - (j % 2) * 50, 48 * back(clamp((t - 3.41 - .1 * j) / .3)), T, 'happy', seed=3040 + j)
        comp(fr, s); title(fr, 'तरीका', t + .2, 3, 124)
        for txt, x, ts in (('1 कप दूध', 230, .86), ('आधा चम्मच हल्दी', 540, 1.98), ('1 चुटकी काली मिर्च', 820, 3.41)):
            if t > ts: pcard(fr, txt, x, 1380 - (90 if x == 540 else 0), t - ts, 40, 0, 0)
    else:
        u = t - 5.14
        pan(c, 340, 1180, 1.3, T, liquid='F2C14E', boil=1.0)
        if u > 1.24: clock(c, 820, 1060, 130, T, back(clamp((u - 1.24) / .3))); moon(c, 900, 940, 45, T)
        comp(fr, s); title(fr, '5 मिनट उबालो', u + .2, 0, 112)
        if u > 1.24: title2(fr, 'सोने से आधा घंटा पहले', u - 1.24, 3, 96)
        if u > 2.0: pcard(fr, 'गुनगुना पियो', 780, 1300, u - 2.0, 48, 2, 2)

def scene_s6(fr, t, T):   # safety (0-5.53)
    fr[:] = bg('fff'); s, c = layer()
    turmeric(c, 300, 1180, 1.05, T, 'happy')
    if t > 3.1: stomach(c, 790, 1160, 1.15, T, 'sad'); ache(c, 760, 1000, T) if 'ache' in globals() else None
    comp(fr, s); title(fr, 'बस एक बात', t + .2, 0, 120)
    if t > 1.25: title2(fr, 'हल्दी आधा चम्मच ही', t - 1.25, 3, 100)
    if t > 3.1: pcard(fr, 'ज़्यादा = पेट गड़बड़', 540, 900, t - 3.1, 46, 2, -2)

def scene_s7(fr, t, T):   # recap
    fr[:] = bg('fff'); s, c = layer()
    haldi_glass(c, 540, 1270, 1.15, T, 'happy', steam_k=0)
    comp(fr, s); title(fr, 'याद रखो', t + .2, 3, 124)
    for txt, x, y, ts, r_ in (('दूध', 300, 760, 1.25, -3), ('हल्दी', 540, 760, 2.03, 2), ('काली मिर्च', 790, 760, 2.74, -2), ('सोने से पहले', 540, 880, 3.63, 2)):
        if t > ts: pcard(fr, txt, x, y, t - ts, 48, 0, r_)
    if t > 4.76: pcard(fr, 'ये वीडियो उन्हें भेजो', 540, 990, t - 4.76, 50, 2, 0)
