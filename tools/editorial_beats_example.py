# Full editorial build (owner approved 29 Nov): paper + stacked red words + TV / torn cut-outs / smoke reveals, live footage inside.
exec(open(D + '/editorial.py').read())
EDITORIAL = True
def U8(x): return np.clip(x * 255, 0, 255).astype(np.uint8)
def CF(cid, t, gain=1.0): return U8(np.clip(clipframe(cid, max(0, t)) * gain, 0, 1))
def PH(name, k, t, dur, kb=(1.0, 1.15, 0, 0, 0, 0)): return U8(photoband(P(name, k), kb, dur, t))
_TORN = {}
def torn_fast(img, seed=1, border=16):
    h, w = img.shape[:2]; key = (h, w, seed)
    if key not in _TORN:
        base = torn(np.zeros((h, w, 3), np.uint8), seed, border); _TORN[key] = base
    out = _TORN[key].copy(); P_ = border * 3; out[P_:P_ + h, P_:P_ + w, :3] = img; out[P_:P_ + h, P_:P_ + w, 3] = 255
    return out
_TVB = {}
def tv_fast(img):
    if 'b' not in _TVB: _TVB['b'] = tv(np.zeros((480, 600, 3), np.uint8))
    out = _TVB['b'].copy(); sx, sy = 30 + 54 + 0, 20 + 60 + 0
    rr = Image.new('L', (600, 480), 0); ImageDraw.Draw(rr).rounded_rectangle((0, 0, 599, 479), 70, fill=255); al = (np.array(rr) / 255.)[..., None]
    scr = cv2.resize(img, (600, 480)).astype(np.float32); v = np.linspace(-1, 1, 600)[None, :] ** 2 + np.linspace(-1, 1, 480)[:, None] ** 2
    scr *= (1 - .3 * np.clip(v / 2, 0, 1))[..., None]; reg = out[sy:sy + 480, sx:sx + 600]
    reg[..., :3] = (scr * al + reg[..., :3] * (1 - al)).astype(np.uint8)
    return out
def head(fr, text, y, t, size=100, col=INK):
    if t <= 0: return
    a = eout(clamp(t / .4)); f = F(ARCH, size); d0 = ImageDraw.Draw(Image.new('RGB', (1, 1))); tw = int(d0.textlength(text, font=f))
    im = Image.new('RGBA', (tw + 40, int(size * 1.5)), (0, 0, 0, 0)); ImageDraw.Draw(im).text((20, 0), text, font=f, fill=col + (255,))
    a_ = np.array(im); a_[..., 3] = (a_[..., 3] * a).astype(np.uint8); s = min(1.0, 960 / a_.shape[1])
    put_rgba(fr, a_, CX, y + 30 * (1 - a), s, 1.0, 0)
def write(fr, text, x, y, t, size=74, col=RED, rot=0, dur=.7):
    """handwritten text revealed left to right."""
    if t <= 0: return
    p = clamp(t / dur); f = F(CAVEAT, size, 'Bold'); d0 = ImageDraw.Draw(Image.new('RGB', (1, 1))); tw = int(d0.textlength(text, font=f)) + 40
    im = Image.new('RGBA', (tw, int(size * 1.6)), (0, 0, 0, 0)); ImageDraw.Draw(im).text((20, 0), text, font=f, fill=col + (255,))
    a = np.array(im); a[:, int(tw * p):, 3] = 0
    im = Image.fromarray(a).rotate(rot, expand=True, resample=Image.BICUBIC); put_rgba(fr, np.array(im), x, y, 1.0, 1.0, 0)
def arrow_p(fr, x0, y0, x1, y1, t, col=MARK, w=8, dur=.45):
    if t <= 0: return
    p = clamp(t / dur); us = np.linspace(0, p, max(2, int(30 * p)))
    pts = [(x0 + (x1 - x0) * u + 26 * math.sin(u * 9), y0 + (y1 - y0) * u + 14 * math.sin(u * 13)) for u in us]
    cv2.polylines(fr, [np.array(pts, np.int32)], False, col, w, cv2.LINE_AA)
    if p >= 1:
        a = math.atan2(y1 - pts[-4][1], x1 - pts[-4][0])
        for s in (2.6, -2.6): cv2.line(fr, (int(x1), int(y1)), (int(x1 + 45 * math.cos(a + s)), int(y1 + 45 * math.sin(a + s))), col, w, cv2.LINE_AA)
def stack_anim(fr, word, y0, n, size, T, t0, alpha=.95, always=False):
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); f = F(ANTON, size)
    for k in range(n):
        u = 1.0 if always else eout(clamp((T - t0 - k * .07) / .35)); tw = d.textlength(word, font=f)
        x = CX - tw / 2 + (1 - u) * (700 if k % 2 else -700) + (12 * math.sin(T * .8 + k) if always else 0)
        d.text((x, y0 + k * size * .88), word, font=f, fill=RED + (int(255 * alpha * u),))
    im = Image.fromarray(fr).convert('RGBA'); im.alpha_composite(lay); fr[:] = np.array(im.convert('RGB'))
def stamp_red(fr, text, cx, cy, t, rot=-8, size=120):
    if t <= 0: return
    a = clamp(t / .18); s = 1.6 - .6 * eout(a); f = F(ANTON, size); d0 = ImageDraw.Draw(Image.new('RGB', (1, 1))); tw = int(d0.textlength(text, font=f))
    im = Image.new('RGBA', (tw + 80, int(size * 1.5)), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle((8, 8, tw + 72, int(size * 1.5) - 8), outline=RED + (255,), width=10); d.text((40, 4), text, font=f, fill=RED + (255,))
    im = im.rotate(rot, expand=True, resample=Image.BICUBIC); put_rgba(fr, np.array(im), cx, cy, s, a, 0)
def pop_obj(fr, rgba, cx, cy, t, sc=1.0, rot=0):
    if t <= 0: return
    u = clamp(t / .35); s = sc * (back(u) if u < 1 else 1.0)
    im = rgba
    if rot: im = np.array(Image.fromarray(rgba).rotate(rot, expand=True, resample=Image.BICUBIC))
    put_rgba(fr, im, cx, cy + 40 * (1 - eout(u)), max(.01, s), min(1, u * 3), 0)
def cairo_obj(draw, w, h):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); c = cairo.Context(s); draw(c)
    a = np.ndarray((h, w, 4), np.uint8, s.get_data())[..., [2, 1, 0, 3]].copy()
    al = a[..., 3:4].astype(np.float32) / 255; a[..., :3] = np.where(al > 0, a[..., :3] / np.maximum(al, 1e-3), 0).clip(0, 255).astype(np.uint8)
    sh = np.zeros_like(a); sh[..., 3] = cv2.GaussianBlur(a[..., 3], (0, 0), 10) // 2; sh = np.roll(sh, (12, 6), (0, 1))
    o = Image.fromarray(sh); o.alpha_composite(Image.fromarray(a)); return np.array(o)
def smoke_reveal(fr, img, y0, T, t0, dur=1.2):
    """footage band revealed through drifting smoke on the paper."""
    u = eout(clamp((T - t0) / dur)); n = clouds(T); base = fr.astype(np.float32) / 255
    band_ = cv2.resize(img, (1080, 608)).astype(np.float32) / 255
    yy = np.linspace(0, 1, 608, dtype=np.float32)[:, None]; edge = np.clip(np.minimum(yy, 1 - yy) * 7, 0, 1)
    nn = n[y0:y0 + 608]; m = np.clip((nn - (1 - u) * 1.1 + .15) * 3, 0, 1) * edge
    reg = base[y0:y0 + 608]; reg[:] = band_ * m[..., None] + reg * (1 - m[..., None])
    wisp = np.clip((n - .55) * 2.5, 0, 1)[..., None] * (1 - u * .6) * .8; base = base * (1 - wisp) + .96 * wisp
    fr[:] = U8(base)
def chap(fr, T):
    for (cs, ce, lab) in ((S[2], S[4], 'THE PROBLEM'), (S[4], S[6], 'THE FIX'), (S[6], END, 'THE RESULT')):
        if cs <= T < ce:
            a = eout(clamp((T - cs) / .3)); f = _font(BARLOW, 34); d0 = ImageDraw.Draw(Image.new('RGB', (1, 1))); tw = int(d0.textlength(lab, font=f)) + 30
            im = Image.new('RGBA', (tw + 20, 60), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rectangle((0, 6, tw + 6, 54), fill=RED + (255,)); d.text((15, 10), lab, font=f, fill=(255, 255, 255, 255))
            put_rgba(fr, np.array(im), 200, 395, 1.0, a, 0)
def subs(fr, T):
    for i, l in enumerate(L):
        if S[i] - .05 <= T < E[i] + .12:
            words = l['text'].split(); n = len(words); tx = l['text']; pos = []; p = 0
            for w_ in words: k = tx.find(w_, p); pos.append(k / len(tx)); p = k + len(w_)
            cur = max([j for j in range(n) if wt(i, pos[j]) <= T] or [0]); g0 = (cur // 4) * 4; grp = words[g0:g0 + 4]
            f = _font(BARLOW, 42); x = 0; parts = []
            for j, w_ in enumerate(grp): parts.append((x, w_.upper(), RED if g0 + j == cur else INK)); x += f.getlength(w_.upper() + ' ') + 4
            im = Image.new('RGBA', (int(x) + 60, 80), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
            d.rounded_rectangle((10, 8, int(x) + 40, 70), 30, fill=(250, 249, 246, 235))
            for (px, w_, col) in parts: d.text((26 + px, 14), w_, font=f, fill=col + (255,))
            put_rgba(fr, np.array(im), CX, 1440, 1.0, 1.0, 0); return
def s_cta(fr, T, plat):
    fr[:] = paper_bg(T); lt = T - END
    stack_anim(fr, 'FOLLOW', 560, 4, 250, T, END, .18)
    big = Image.open('/home/claude/nextbignow-videos/NextBigNow_logo_transparent.png').convert('RGBA'); big.thumbnail((420, 420))
    pop_obj(fr, np.array(big), CX, 900, lt - .1)
    if plat == 'ig': head(fr, 'send this to someone', 1180, lt - .3, 70); write(fr, 'who loves tech news', CX, 1290, lt - .5, 84, RED, -2)
    else: head(fr, 'subscribe', 1180, lt - .3, 90); write(fr, 'for what happens next', CX, 1290, lt - .5, 84, RED, -2)

def b_hook(T, t0):
    fr = paper_bg(T); stack_anim(fr, 'PLASTIC', 500, 5, 250, T, 0, .95, always=True)
    img = PH('pipes', 0, T, 1.4, (1.0, 1.2, .2, .3, -.2, -.1)) if T < 1.4 else CF('41937', T - 1.4, 1.3)
    put_rgba(fr, tv_fast(img), CX, 1010, .74, 1.0, 0)
    pill(fr, 'plastic into engine oil', 460)
    return fr
def b_items(T, t0):
    tp, tw, tc = wfind(1, 'pipes'), wfind(1, 'window'), wfind(1, 'credit')
    fr = paper_bg(T); stack_anim(fr, 'PVC', 560, 3, 300, T, t0, .9)
    head(fr, "it's called PVC", 470, T - t0, 92)
    ph = PH('pipes', 0, T - t0, 6, (1.1, 1.3, -.2, .2, 0, 0)); pop_obj(fr, torn_fast(cv2.resize(ph, (640, 360)), 3), CX, 820, T - tp + .3, 1.0, 2)
    if T > tw: pop_obj(fr, cairo_obj(lambda c: window_frame(c, 170, 210, .9), 340, 420), 280, 1150, T - tw, .85, -6)
    if T > tc: pop_obj(fr, cairo_obj(lambda c: card(c, 190, 130, 1.0, .08, '6B4FD8'), 380, 260), 800, 1150, T - tc, .9, 5)
    write(fr, 'pipes', 830, 640, T - tp, 70, RED, -4); write(fr, 'window frames', 280, 1330, T - tw, 58, INK, 3); write(fr, 'credit cards', 800, 1300, T - tc, 58, INK, -3)
    return fr
def b_numbers(T, t0):
    tl = wfind(2, 'less than')
    fr = paper_bg(T); write(fr, 'every year', 760, 470, T - t0 - .2, 60, RED, -4); head(fr, '60 million tons', 560, T - t0, 100)
    lf = CF('49209', T - t0 + 2)[40:580, 120:960]; lf = (lf * .82 + halftone(lf, 6) * .18).astype(np.uint8)
    pop_obj(fr, torn_fast(lf, 2), CX, 1000, T - t0 + .2, 1.0, -1.5)
    if T > tl:
        marker_circle(fr, 560, 990, 150, 130, clamp((T - tl) / .5)); arrow_p(fr, 920, 1400, 760, 1130, T - tl - .3)
        write(fr, 'less than 1% recycled', CX, 1360, T - tl - .5, 74, RED, -2)
    return fr
def b_why(T, t0):
    tlf = wfind(3, 'landfills')
    fr = paper_bg(T); stack_anim(fr, 'CHLORINE', 640, 3, 210, T, t0, .22)
    head(fr, 'the problem: chlorine', 470, T - t0, 86)
    if T < tlf - .1:
        cl = CF('45279', T - t0); g = cv2.cvtColor(cl, cv2.COLOR_RGB2GRAY); cl = np.stack([g * .8, g * .95, g * .8], -1).astype(np.uint8)
        pop_obj(fr, torn_fast(cv2.resize(cl, (760, 428)), 5), CX, 960, T - t0, 1.0, 1.5)
        pop_obj(fr, cairo_obj(lambda c: chain(c, 430, 170, .9, T, t0 + .4), 860, 340), CX, 960, T - t0 - .3, 1.0, 0)
        write(fr, '+ additives = recyclers say no', CX, 1250, T - t0 - .8, 56, INK, -2)
    else:
        lf = CF('49007', T - tlf); pop_obj(fr, torn_fast(cv2.resize(lf, (760, 428)), 6), CX, 960, T - tlf + .2, 1.0, -1.5)
        stamp_red(fr, 'LANDFILL', CX, 1250, T - tlf - .15)
    return fr
def b_fix(T, t0):
    ta, th = wfind(4, 'adds two'), wfind(4, 'heats')
    fr = paper_bg(T, grid=False); head(fr, "here's the fix", 470, T - t0, 104)
    smoke_reveal(fr, CF('4719' if T < th else '33268', T - t0), 640, T, t0, 1.4)
    im = Image.fromarray(fr); d = ImageDraw.Draw(im); f2 = _font(IDISP, 36); tag = 'VIRGINIA TECH'; tw = d.textlength(tag, font=f2)
    d.rectangle((CX - tw / 2 - 18, 580, CX + tw / 2 + 18, 632), fill=RED); d.text((CX - tw / 2, 585), tag, font=f2, fill=(255, 255, 255)); fr[:] = np.array(im)
    steps = (('1  dissolve the PVC', t0 + 1.6, ta), ('2  add two chemicals', ta, th), ('3  heat it for 3 hours', th, 1e9))
    for lab, a0, a1 in steps:
        if a0 <= T < a1: write(fr, lab, CX, 1300, T - a0, 70, RED if lab[0] == '3' else INK, -1)
    return fr
def b_temp(T, t0):
    tc = wfind(5, 'about as')
    fr = paper_bg(T); stack_anim(fr, '158°F', 700, 3, 270, T, t0, .95)
    put_rgba(fr, tv_fast(CF('236', T - t0 + 3, 1.1)), CX, 980, .74, 1.0, 0)
    pill(fr, 'only 158°F', 460, arrow=False)
    if T > tc: write(fr, 'about as hot as coffee', CX, 620, T - tc, 66, RED, -2); arrow_p(fr, 860, 640, 760, 760, T - tc - .4)
    return fr
def b_oil(T, t0):
    tb = wfind(6, "that's the base")
    fr = paper_bg(T); stack_anim(fr, 'OIL', 700, 3, 300, T, t0, .9)
    head(fr, 'PAO oil', 470, T - t0, 110)
    pop_obj(fr, torn_fast(cv2.resize(CF('13935', T - t0), (760, 428)), 7), CX, 960, T - t0, 1.0, -2)
    if T > tb:
        p = clamp((T - tb) / .5); cv2.line(fr, (150, 662), (int(150 + 780 * p), 662), MARK, 20, cv2.LINE_AA)
        write(fr, 'the base of synthetic engine oil', CX, 630, T - tb, 56, INK, 0)
    return fr
def b_test(T, t0):
    fr = paper_bg(T); head(fr, 'lab tested', 470, T - t0, 110)
    pop_obj(fr, torn_fast(cv2.resize(CF('17675', T - t0), (760, 428)), 8), CX, 900, T - t0, 1.0, 1.5)
    for k, lab in enumerate(('friction', 'wear')):
        at = t0 + .8 + k * .5; write(fr, lab, 420, 1230 + k * 95, T - at, 70, INK, 0)
        if T > at + .4:
            p = clamp((T - at - .4) / .25); x, y = 640, 1250 + k * 95
            pts = [(x, y), (x + 25, y + 28), (x + 75, y - 30)]; n = max(2, int(3 * p) + 1)
            cv2.polylines(fr, [np.array(pts[:n], np.int32)], False, RED, 10, cv2.LINE_AA)
    write(fr, 'as good as store-bought', 760, 590, T - t0 - .3, 56, RED, -3)
    return fr
def b_next(T, t0):
    tn = wfind(8, 'next')
    fr = paper_bg(T, grid=T < tn)
    if T < tn:
        head(fr, 'published in nature', 470, T - t0, 90)
        pop_obj(fr, cairo_obj(lambda c: paper(c, 300, 380, 1.0, 1.0), 600, 760), CX, 980, T - t0, .95, -3)
        marker_circle(fr, CX - 10, 760, 200, 70, clamp((T - t0 - .6) / .5))
    else:
        head(fr, 'next: factory scale', 470, T - tn, 96); smoke_reveal(fr, CF('4359', T - tn), 640, T, tn, 1.2)
    return fr
def b_end(T, t0):
    tr = wfind(9, 'run your car')
    fr = paper_bg(T); stack_anim(fr, 'OIL' if T > tr else 'PIPE', 500, 5, 250, T, t0 if T < tr else tr, .95)
    img = PH('pipes', 0, T - t0, 3, (1.2, 1.35, 0, .1, 0, 0)) if T < tr - .1 else CF('41937', T - tr + 2, 1.3)
    put_rgba(fr, tv_fast(img), CX, 1010, .74, 1.0, 0)
    pill(fr, 'old pipe  →  engine oil' if T > tr else 'the old pipe in your wall', 460, arrow=False)
    return fr
