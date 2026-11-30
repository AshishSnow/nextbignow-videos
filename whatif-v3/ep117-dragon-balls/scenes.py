# ep117 "This worm carries real Dragon Balls" - Deep Dive look. Every scene = one zoom deeper.
exec(open('/home/claude/dragon/ds.py').read())
import json, functools
text_layer = functools.lru_cache(maxsize=256)(text_layer)
L = json.load(open(D + '/lines.json')); WD = json.load(open(D + '/words.json'))
S = [l['start'] for l in L] + [L[-1]['start'] + L[-1]['dur']]; END = S[-1] + .3; TOTAL = END + 2.6
def wfind(i, w):
    w0 = w.lower().split()[0]
    for (x, a, b) in WD:
        if a >= S[i] - .25 and a < S[i + 1] + .2 and w0 in x.lower(): return a
    tx = L[i]['text'].lower(); return S[i] + L[i]['dur'] * max(0, tx.find(w.lower())) / len(tx)
def pop(T, t, d=.35): return eback(clamp((T - t) / d)) if T > t else 0.0
def shake(im, T, t, amp=16, dur=.35):
    if not (0 <= T - t < dur): return im
    k = 1 - (T - t) / dur; dx = int(amp * k * math.sin(T * 90)); dy = int(amp * k * math.cos(T * 77))
    return np.roll(np.roll(im, dx, 1), dy, 0)
# ---------- pieces
_MN = None
def mud(im, y0, T, tone=(52, 40, 30)):
    global _MN
    if _MN is None:
        rs = np.random.RandomState(3); n = cv2.resize(rs.rand(120, 70).astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC)
        _MN = cv2.GaussianBlur(n, (0, 0), 3) * .6 + .4 * cv2.resize(rs.rand(480, 270).astype(np.float32), (W, H))
    y0 = int(y0)
    if y0 >= H: return
    top = (np.sin(np.linspace(0, 9, W) + T * .3) * 10).astype(int)
    m = np.zeros((H, W), np.float32); yy = np.arange(H)[:, None]; m[:] = np.clip((yy - (y0 + top[None, :])) / 6, 0, 1)
    col = np.array(tone, np.float32) * (.55 + .7 * _MN[..., None]) * (1 - .6 * np.clip((yy - y0) / 900, 0, 1))[..., None]
    im[:] = im * (1 - m[..., None]) + col * m[..., None]
    rim = np.exp(-((yy - (y0 + top[None, :])) / 5.0) ** 2); im += (rim * 60)[..., None] * np.array((.6, 1, .9), np.float32)
_BB = np.random.RandomState(11).rand(60, 3).astype(np.float32)
def gas(im, T, x0, x1, ybot, ytop, n=30, a=1.0, col=(230, 235, 70)):
    lay = np.zeros((H, W), np.float32)
    for k in range(n):
        fx, ph, s = _BB[k]; y = ybot - ((T * (90 + 80 * s) + ph * 900) % (ybot - ytop)); x = x0 + fx * (x1 - x0) + 14 * math.sin(T * 3 + k)
        r = 6 + 14 * s; cv2.circle(lay, (int(x), int(y)), int(r), 1.0, 3, cv2.LINE_AA); cv2.circle(lay, (int(x - r * .35), int(y - r * .35)), max(1, int(r * .25)), 1.0, -1, cv2.LINE_AA)
    im += (lay + cv2.GaussianBlur(lay, (0, 0), 6) * 1.5)[..., None] * np.array(col, np.float32) * .8 * a
def xmark(im, cx, cy, s, a, col=MAG):
    lay = np.zeros((H, W), np.float32); d = int(s * a)
    cv2.line(lay, (cx - d, cy - d), (cx + d, cy + d), 1, 16, cv2.LINE_AA); cv2.line(lay, (cx + d, cy - d), (cx - d, cy + d), 1, 16, cv2.LINE_AA)
    im[:] = im * (1 - lay[..., None] * .9) + lay[..., None] * np.array(col, np.float32)
def tick(im, cx, cy, s, a, col=TEAL):
    lay = np.zeros((H, W), np.float32); p = [(cx - s, cy), (cx - s // 3, cy + int(s * .6)), (cx + s, cy - int(s * .7))]
    n = clamp(a * 2); q = p[1] if n < .5 else p[2]; u = n * 2 if n < .5 else (n - .5) * 2
    cv2.line(lay, p[0], (int(p[0][0] + (p[1][0] - p[0][0]) * min(1, u if n < .5 else 1)), int(p[0][1] + (p[1][1] - p[0][1]) * min(1, u if n < .5 else 1))), 1, 18, cv2.LINE_AA)
    if n >= .5: cv2.line(lay, p[1], (int(p[1][0] + (p[2][0] - p[1][0]) * u), int(p[1][1] + (p[2][1] - p[1][1]) * u)), 1, 18, cv2.LINE_AA)
    im += (lay + cv2.GaussianBlur(lay, (0, 0), 10) * 2)[..., None] * np.array(col, np.float32) * .9
def callout(im, x0, y0, x1, y1, txt, col, size, side, p):
    if p <= 0: return
    lay = np.zeros((H, W), np.float32); u = clamp(p * 1.6); xm, ym = int(x0 + (x1 - x0) * u), int(y0 + (y1 - y0) * u)
    cv2.circle(lay, (x0, y0), 9, 1, -1, cv2.LINE_AA); cv2.line(lay, (x0, y0), (xm, ym), 1, 3, cv2.LINE_AA)
    if u >= 1: cv2.line(lay, (x1, y1), (int(x1 + 80 * side * clamp(p * 1.6 - 1, 0, .6) / .6), y1), 1, 3, cv2.LINE_AA)
    im += (lay + cv2.GaussianBlur(lay, (0, 0), 8) * 2)[..., None] * np.array(col, np.float32) * .9
    if p > .7:
        a = clamp((p - .7) / .3); Lw = text_layer(txt, F('SpaceGrotesk.ttf', size, 'Bold'), 255, 2).shape[1] - 120
        put_text(im, txt, x1 + side * (80 + Lw / 2 + 14), y1, size, col, 'SpaceGrotesk.ttf', 'Bold', a=a, glow=.4, track=2)
def hair(im, p):
    """a human hair crossing the frame (comparison)."""
    if p <= 0: return
    def draw(c):
        g = cairo.LinearGradient(0, 0, 0, 260); g.add_color_stop_rgb(0, .25, .15, .08); g.add_color_stop_rgb(.45, .62, .42, .24); g.add_color_stop_rgb(1, .2, .12, .07)
        c.set_source(g); c.rectangle(0, 0, 1500, 260); c.fill()
        for k in range(40): c.set_source_rgba(1, .9, .7, .08); c.move_to(k * 40, 0); c.line_to(k * 40 + 60, 260); c.set_line_width(5); c.stroke()
    lay = cairo_rgba(draw, 1500, 260); M = cv2.getRotationMatrix2D((750, 130), 28, 1.0)
    rot = cv2.warpAffine(lay, M, (1500, 1500 // 1), flags=cv2.INTER_LINEAR)
    x = int(-200 + 900 * (1 - eout(p)) * 0); put(im, rot, CX - 120 - 500 * (1 - eout(p)), 900, eout(p))
def subs(im, T):
    """small word-chunk subtitles; the spoken word lights up."""
    for i in range(len(L)):
        if not (S[i] - .05 <= T < S[i + 1]): continue
        ws = [w for w in WD if S[i] - .25 <= w[1] < S[i + 1] - .05]
        if not ws: return
        chunks, cur = [], []
        for w in ws:
            cur.append(w)
            if len(cur) == 4 or w[0].endswith(('.', ',', '?')): chunks.append(cur); cur = []
        if cur: chunks.append(cur)
        ch = next((c for c in chunks if c[0][1] - .05 <= T <= c[-1][2] + .25), None)
        if ch is None: return
        f = F('SpaceGrotesk.ttf', 42, 'Bold'); d0 = ImageDraw.Draw(Image.new('L', (1, 1))); words = [w[0].strip().upper() for w in ch]
        tw = sum(d0.textlength(x + ' ', font=f) for x in words); x = CX - tw / 2; y = 1455
        bg = np.zeros((H, W), np.float32); cv2.rectangle(bg, (int(x - 22), y - 12), (int(x + tw + 10), y + 62), 1, -1); bg = cv2.GaussianBlur(bg, (0, 0), 6)
        im *= (1 - .55 * bg)[..., None]
        for w, word in zip(ch, words):
            on = w[1] - .03 <= T; col = TEAL if (w[1] - .03 <= T <= w[2] + .05) else (WHITE if on else (150, 160, 170))
            Lw = text_layer(word, f, 255, 0); h, ww = Lw.shape; x0, y0 = int(x - 60), y - 46
            reg = im[y0:y0 + h, x0:x0 + ww]; reg[:] = reg * (1 - Lw[..., None]) + np.array(col, np.float32) * Lw[..., None]
            x += d0.textlength(word + ' ', font=f)
        return
# ---------- scenes
def s_hook(T, t0):
    im = abyss(T, .75); im = snow(im, T)
    zi = 1 + .25 * eout(clamp((T - wfind(0, 'inside')) / .8))
    src = grade(cover(clip('3786', T), 760, 760, 1.3 * zi), (.22, .55, .62), .7, 1.35)
    r = int(380 * (.88 + .12 * eout(T / .5))); lens(im, cover(src, 2 * r, 2 * r), CX, 1060, r, T=T)
    put(im, worm(T, 820, 380), CX, 1080, 1.0, .92 * zi)
    td = wfind(0, 'dragon'); tt = wfind(0, 'tiny')
    for k, (dx, dy, rr) in enumerate(((-160, -40, 56), (40, 20, 74), (220, -70, 48))):
        p = pop(T, td + k * .12)
        if p <= 0: continue
        sh = 1 - .35 * eout(clamp((T - tt) / .4)); g = .9 + .3 * math.sin(T * 5 + k)
        x, y = CX + dx * zi, 1080 + dy * zi
        glow_add(im, x, y, rr * 1.6 * p * sh, MAG, .9 * g); put(im, dragonball(T, rr * 3, cut=0, layers=0, nb=0), x, y, 1.0, p * sh / 3)
    u = .55 + .45 * eout(T / .3)
    put_text(im, 'THIS WORM CARRIES', CX, 450 + 30 * (1 - u), 70, WHITE, a=u, track=1)
    put_text(im, 'REAL DRAGON BALLS', CX, 560 + 30 * (1 - u), 92, TEAL, a=u, glow=1.0, track=1)
    return shake(im, T, td, 10, .25)
def s_depth(T, t0):
    ta = wfind(1, 'about'); ts = wfind(1, 'south')
    if T < ta - .1:  # buried in mud: cross-section
        im = abyss(T, .9, (10, 40, 50)); im = snow(im, T, .4, a=.6); mud(im, 900, T)
        put(im, worm(T, 700, 330, .6), CX, 1180, 1.0, 1.0)
        put_text(im, 'BURIED IN MUD', CX, 520, 96, AMBER, a=eout((T - t0) / .3), glow=.6, track=1)
        return im
    k = T - ta
    im = grade(cover(clip('35659', k, .45), W, H, 1.15 + .05 * k, 0, -.3 + .12 * k), (.5, .9, 1.0), 1.2, 1.15) * .85
    im = im * (1 - .55 * np.clip(_Y - .3, 0, 1) * 1.6)[..., None]; im = snow(im, T, -1.2)
    n = int(4500 * eout(clamp(k / 1.2)) / 10) * 10
    put_text(im, f'{n:,} FT', CX, 520, 180, WHITE, glow=.5, track=2)
    put_text(im, 'STRAIGHT DOWN', CX, 650, 44, TEAL, 'SpaceGrotesk.ttf', 'Bold', a=eout(k / .4), track=6)
    if T > ts: chip(im, 'South China Sea', CX, 1240, 40, WHITE, eout((T - ts) / .25))
    return im
def s_hazard(T, t0):
    im = grade(cover(clip('178', T - t0, .6), W, H, 1.2), (.4, .7, .75), 1.0, 1.2) * .6
    im = snow(im, T, .3, a=.5); mud(im, 1000, T, (46, 42, 26))
    put(im, worm(T, 600, 300, .5), CX, 1230, 1.0, 1.0)
    tt = wfind(2, 'toxic'); tox = clamp((T - tt) / .5) if T > tt else 0
    gas(im, T, 120, 960, 1000, 300 if tox else 900, 40 if tox else 12, .35 + .65 * tox)
    if tox: im *= (1 + .12 * tox * np.array((1, -.4, .5), np.float32));
    for k, (w, lab) in enumerate((('sunlight', 'NO SUNLIGHT'), ('oxygen', 'NO OXYGEN'), ('toxic', 'TOXIC SULFUR GAS'))):
        t1 = wfind(2, w)
        if T > t1: chip(im, lab, CX, 470 + k * 110, 46, (MAG if k == 2 else WHITE), eout((T - t1) / .2))
    return shake(im, T, tt, 22, .45)
def s_farm(T, t0):
    tf = wfind(3, 'farms')
    im = abyss(T, .95, (30, 12, 50)); im = snow(im, T, .3, a=.5)
    src = grade(cover(clip('3953', T - t0), 720, 720, 1.2 + .1 * (T - t0)), (.9, .55, 1.0), 1.1, 1.2)
    lens(im, src, CX, 1080, 360, ring=MAG, T=T)
    if T < tf - .05: put_text(im, 'HOW DOES IT EAT?', CX, 520, 84, WHITE, a=eout((T - t0) / .3), track=1)
    else:
        p = pop(T, tf - .05, .3); put_text(im, 'IT FARMS.', CX, 520, int(80 + 50 * p), TEAL, glow=1.2, track=2)
    return shake(im, T, tf, 18, .35)
def s_balls(T, t0):
    th = wfind(4, 'hair'); tl = wfind(4, 'wrapped'); to = wfind(4, 'onion')
    if T < tl - .1:
        im = abyss(T, .95, (12, 40, 50)); im = snow(im, T, .3, a=.5)
        src = grade(cover(clip('3775', T - t0), 760, 760, 1.4), (.35, .75, .7), .8, 1.3)
        lens(im, src, CX, 1060, 380, T=T)
        p = pop(T, t0 + .2, .5); s = 1 - .55 * eout(clamp((T - th) / .5)) if T > th else 1
        glow_add(im, CX + 80, 1060, 150 * p * s, MAG, .8); put(im, dragonball(T, 300, cut=0, layers=0, nb=0), CX + 80, 1060, 1.0, .42 * p * s)
        if T > th: hair(im, clamp((T - th) / .5)); put_text(im, 'THINNER THAN A HAIR', CX, 520, 74, WHITE, a=eout((T - th) / .3), track=1)
        else: put_text(im, 'TINY BALLS', CX, 520, 96, MAG, a=eout((T - t0) / .3), glow=.8, track=1)
        return im
    im = abyss(T, 1.0, (40, 10, 70)); im = snow(im, T, .3, a=.6)
    glow_add(im, CX, 1020, 520, VIO, .55); glow_add(im, CX, 1020, 360, MAG, .35)
    k = T - tl; nl = int(clamp(k / 1.4) * 22); cut = eout(clamp(k / .6))
    put(im, dragonball(T, 330, cut=cut, layers=nl, nb=0), CX, 1020, 1.0, .9 + .1 * eout(k / .5))
    put_text(im, (f'{min(nl, 20)} LAYERS' if nl < 21 else '20+ LAYERS'), CX, 470, 100, WHITE, track=1)
    if T > to: put_text(im, 'LIKE AN ONION', CX, 580, 46, MAG, 'SpaceGrotesk.ttf', 'Bold', a=eout((T - to) / .3), glow=.6, track=4)
    return im
def s_bact(T, t0):
    tt = wfind(5, 'thousand'); tg = wfind(5, 'toxic'); tfd = wfind(5, 'food')
    im = abyss(T, 1.0, (40, 10, 70)); im = snow(im, T, .3, a=.6)
    glow_add(im, CX, 1020, 520, VIO, .55); glow_add(im, CX, 1020, 360, TEAL, .25 + .2 * math.sin(T * 4))
    nb = int(70 * eout(clamp((T - t0) / 1.2)))
    put(im, dragonball(T, 330, cut=1.0, layers=20, nb=nb), CX, 1020)
    if T > tg: gas(im, T, 200, 880, 1400, 1000, 18, eout((T - tg) / .3))
    put_text(im, 'UP TO', CX, 410, 48, WHITE, 'SpaceGrotesk.ttf', 'Bold', track=6)
    n = int(1000 * eout(clamp((T - t0) / max(.3, tt - t0 + .2))))
    put_text(im, f'{n:,} BACTERIA', CX, 500, 84, TEAL, glow=.8, track=1)
    if T > tg:
        put_text(im, 'TOXIC GAS', 360, 620, 40, AMBER, 'SpaceGrotesk.ttf', 'Bold', a=eout((T - tg) / .3), track=3)
    if T > tfd:
        a = eout((T - tfd) / .3); lay = np.zeros((H, W), np.float32); cv2.arrowedLine(lay, (520, 622), (640, 622), 1, 6, cv2.LINE_AA, tipLength=.3)
        im += lay[..., None] * np.array(WHITE, np.float32) * a; put_text(im, 'FOOD', 750, 620, 52, TEAL, a=a, glow=.8, track=3)
    return im
def s_eat(T, t0):
    ts = wfind(6, 'scientists'); te = wfind(6, 'eats'); to = wfind(6, 'opens')
    im = abyss(T, 1.0, (40, 10, 70)); im = snow(im, T, .3, a=.6)
    glow_add(im, CX, 1020, 520, VIO, .5)
    op = eout(clamp((T - to) / .9)) if T > to else 0
    if op < 1:
        rgba = dragonball(T, 330, cut=1.0 + 3 * op, layers=20, nb=70); put(im, rgba, CX, 1020, 1 - .8 * op, 1 + .25 * op)
    if op > 0:  # bacteria spill and get eaten (sparkle out)
        rs = np.random.RandomState(5); lay = np.zeros((H, W), np.float32); k = T - to
        for j in range(90):
            a = rs.uniform(0, 6.283); v = rs.uniform(120, 520); x = CX + math.cos(a) * v * min(k, 1.2); y = 1020 + math.sin(a) * v * min(k, 1.2)
            fade = clamp(1 - (T - te) / .8) if T > te else 1
            cv2.circle(lay, (int(x), int(y)), 7, float(fade), -1, cv2.LINE_AA)
        im += (lay + cv2.GaussianBlur(lay, (0, 0), 8) * 2)[..., None] * np.array(TEAL, np.float32) * .8
    if T < te - .05: put_text(im, 'HUNGRY?', CX, 500, 100, WHITE, a=eout((T - t0) / .3), track=2)
    else: p = pop(T, te - .05, .3); put_text(im, 'IT EATS THE FARM', CX, 500, int(70 + 18 * p), TEAL, glow=1.0, track=1)
    if T > ts: chip(im, 'scientists think', CX, 640, 34, WHITE, eout((T - ts) / .25))
    return shake(im, T, te, 14, .3)
def s_only(T, t0):
    tn = wfind(7, 'other'); te = wfind(7, 'anything')
    im = abyss(T, .9, (10, 40, 60)); im = snow(im, T, .4, a=.6)
    put_text(im, 'NO OTHER ANIMAL', CX, 450, 88, WHITE, a=eout((T - t0) / .3), track=1)
    put_text(im, 'HAS THIS', CX, 560, 60, MAG, a=eout((T - t0 - .2) / .3), glow=.7, track=4)
    pos = ((300, 840, '45404'), (780, 840, '17950'), (300, 1240, '4465'))
    for k, (x, y, cid) in enumerate(pos):
        p = pop(T, t0 + k * .12, .4)
        if p <= 0: continue
        r = int(170 * p); src = grade(cover(clip(cid, T - t0), 2 * r, 2 * r, 1.3), (1, 1, 1), 1.2, 1.1) if r > 4 else None
        if src is not None: lens(im, src, x, y, r, a=1.0, ring=WHITE, ticks=False, T=T)
        tx = tn + .25 + k * .22
        if T > tx: xmark(im, x, y, 90, eout((T - tx) / .2))
    tw = te - .1; p = pop(T, tw, .45)
    if p > 0:
        r = int(170 * p); src = grade(cover(clip('3786', T), 2 * r, 2 * r, 1.4), (.22, .55, .62), .7, 1.35); lens(im, src, 780, 1240, r, ring=TEAL, ticks=False, T=T)
        put(im, worm(T, 420, 200), 780, 1240, 1.0, p)
        if T > te + .3: tick(im, 900, 1360, 60, clamp((T - te - .3) / .4))
    return im
def s_end(T, t0):
    tn = wfind(8, 'nothing'); k = T - t0
    im = grade(cover(clip('35659', k + 2, .45), W, H, 1.3 - .05 * k, 0, .2), (.45, .85, 1.0), 1.2, 1.15) * .8
    im = im * (1 - .55 * np.clip(_Y - .3, 0, 1) * 1.6)[..., None]; im = snow(im, T, .5); mud(im, 1180, T)
    r = int(260 * (1.25 - .25 * eout(k / 1.2))); src = grade(cover(clip('3786', T), 2 * r, 2 * r, 1.3), (.22, .55, .62), .7, 1.35)
    lens(im, src, CX, 1090, r, T=T); put(im, worm(T, 560, 260), CX, 1100, 1.0, r / 260)
    for j, (dx, dy) in enumerate(((-70, -20), (30, 15), (110, -30))):
        glow_add(im, CX + dx * r / 260, 1100 + dy * r / 260, 28, MAG, .9); put(im, dragonball(T, 60, cut=0, layers=0, nb=0), CX + dx * r / 260, 1100 + dy * r / 260, 1.0, r / 260 / 2.4)
    put_text(im, 'ITS OWN', CX, 400, 62, WHITE, a=eout(k / .3), track=4)
    put_text(im, 'FOOD FACTORY', CX, 500, 100, TEAL, a=eout((k - .15) / .3), glow=1.0, track=1)
    if T > tn: put_text(im, 'WHERE NOTHING SHOULD SURVIVE', CX, 620, 40, AMBER, 'SpaceGrotesk.ttf', 'Bold', a=eout((T - tn) / .3), track=3)
    if T > END: chip(im, 'Follow for more deep-sea weird', CX, 1540, 32, WHITE, eout((T - END) / .3))
    return im
SCENES = [s_hook, s_depth, s_hazard, s_farm, s_balls, s_bact, s_eat, s_only, s_end]
def frame(T, plat='ig'):
    i = max(j for j in range(len(SCENES)) if T >= (S[j] - .08 if j else 0)); t0 = S[i] - .08 if i else 0
    im = SCENES[i](T, t0)
    k = T - t0
    if i and k < .22:  # zoom-punch: dive one level deeper
        u = k / .22; z = 1.18 - .18 * eout(u); M = cv2.getRotationMatrix2D((CX, 1000), 0, z); im = cv2.warpAffine(im, M, (W, H), borderMode=cv2.BORDER_REFLECT)
        bl = cv2.GaussianBlur(im, (0, 0), 12 * (1 - u)) if u < .99 else im; im = bl + 120 * (1 - u) ** 2 * np.array((.5, 1, .95), np.float32)
    subs(im, T); logo(im)
    return finish(im)
