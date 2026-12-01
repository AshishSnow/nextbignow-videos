# ep118 "AI is cracking the internet's locks" - NextBigNow newsroom look (our red/cream, sets with a colour circle,
# real cut-outs, words tucked behind objects, subtle 3D cards, live graphs, stamps with shake). Inspired by, not copied from, the refs.
exec(open('/home/claude/crack/news.py').read())
import json, functools, glob
CREAM = (246, 236, 220)
word_L = functools.lru_cache(maxsize=512)(word_L)
L = json.load(open(D + '/lines.json')); WD = json.load(open(D + '/words.json'))
S = [l['start'] for l in L] + [L[-1]['start'] + L[-1]['dur']]; END = S[-1] + .3; TOTAL = END + 2.4
def wfind(i, w):
    w0 = w.lower().split()[0]
    for (x, a, b) in WD:
        if S[i] - .3 <= a < S[i + 1] + .2 and w0 in x.lower().strip('.,?!'): return a
    tx = L[i]['text'].lower(); return S[i] + L[i]['dur'] * max(0, tx.find(w.lower())) / len(tx)
def pop(T, t, d=.35): return eback(clamp((T - t) / d)) if T > t else 0.0
def shake(im, T, t, amp=16, dur=.35):
    if not (0 <= T - t < dur): return im
    k = 1 - (T - t) / dur; return np.roll(np.roll(im, int(amp * k * math.sin(T * 90)), 1), int(amp * k * math.cos(T * 77)), 0)
# ---------- sets
def set_bg(T, col=(205, 22, 38), ring=CREAM, cy=1040, r=420):
    """red studio set with a big glowing colour circle behind the hero object."""
    im = np.empty((H, W, 3), np.float32); c = np.array(col, np.float32)
    rr = np.sqrt((_X * W / 2) ** 2 + ((_Y * H - cy)) ** 2)
    im[:] = c * (.55 + .45 * np.exp(-(rr / 900) ** 2))[..., None]
    disc = np.clip((r - rr) / 3, 0, 1); im = im * (1 - disc[..., None] * .35) + (np.array((255, 70, 70), np.float32) * disc[..., None] * .35)
    ringm = np.exp(-((rr - r) / 5) ** 2) + .35 * np.exp(-((rr - r) / 30) ** 2); im += ringm[..., None] * np.array(ring, np.float32) * .55
    grain(im, T, 4); return im
def in_circle(im, src, cx, cy, r, a=1.0):
    d = 2 * r; src = cv2.resize(src, (d, d)) if src.shape[0] != d else src; yy, xx = np.mgrid[0:d, 0:d].astype(np.float32); m = np.clip((r - np.sqrt((xx - r) ** 2 + (yy - r) ** 2)) / 2, 0, 1)[..., None] * a
    x0, y0 = int(cx - r), int(cy - r); reg = im[y0:y0 + d, x0:x0 + d]; reg[:] = reg * (1 - m) + src * m
def big_word_behind(im, txt, cy, size, T, t0, col=CREAM, a=1.0, tr=-.05):
    u = eout((T - t0) / .4); L_ = word_L(txt, HEAD(size, 900), size * tr); h, w = L_.shape
    if w > 1000: s = 1000 / w; L_ = cv2.resize(L_, (1000, int(h * s)), interpolation=cv2.INTER_AREA); h, w = L_.shape
    _paste_L(im, L_, int(CX - w / 2), int(cy - h / 2 + 40 * (1 - u)), col, u * a)
# ---------- 3D card
def card3d(im, rgba, cx, cy, ang=8, a=1.0, lift=1.0):
    """subtle perspective tilt (rotate about Y) + soft drop shadow."""
    h, w = rgba.shape[:2]; k = math.sin(math.radians(ang)) * .5
    src = np.float32([[0, 0], [w, 0], [w, h], [0, h]]); dy = h * k * .5
    dst = np.float32([[0, dy if ang > 0 else 0], [w, 0 if ang > 0 else -dy], [w, h if ang > 0 else h + dy], [0, h - dy if ang > 0 else h]]); dst[:, 1] += abs(dy)
    M = cv2.getPerspectiveTransform(src, dst); out = cv2.warpPerspective(rgba, M, (w, int(h + 2 * abs(dy))), flags=cv2.INTER_LINEAR)
    sh = np.zeros((out.shape[0] + 80, out.shape[1] + 80, 4), np.float32); sh[40:-40, 40:-40, 3] = cv2.GaussianBlur(out[..., 3], (0, 0), 16) * .55 * lift
    put_rgba(im, sh, cx + 14, cy + 26, a); put_rgba(im, out, cx, cy, a)
def panel_rgba(img, w, h, r=26, border=None):
    src = cv2.resize(img, (w, h)); m = rrect_mask(w, h, r); out = np.concatenate([src, m[..., None]], 2)
    if border is not None:
        e = np.clip(m - np.pad(rrect_mask(w - 12, h - 12, r - 6), 6), 0, 1); out[..., :3] = out[..., :3] * (1 - e[..., None]) + np.array(border, np.float32) * e[..., None]
    return out
def label_rgba(txt, size=40, bg=RED, fg=WHITE):
    L_ = word_L(txt.upper(), MONO(size), size * .25); h, w = L_.shape; pw, ph = w + 44, h + 26
    out = np.zeros((ph, pw, 4), np.float32); out[..., :3] = bg; out[..., 3] = rrect_mask(pw, ph, 10)
    reg = out[13:13 + h, 22:22 + w, :3]; reg[:] = reg * (1 - L_[..., None]) + np.array(fg, np.float32) * L_[..., None]; return out
_CUT = {}
def cut(cid, t):
    if cid not in _CUT: _CUT[cid] = sorted(glob.glob(f'{D}/cut/{cid}_*.png'))
    fs = _CUT[cid]; n = len(fs); k = int(t * 15) % (2 * n); k = k if k < n else 2 * n - k - 1
    a = np.array(Image.open(fs[k]).convert('RGBA')).astype(np.float32); a[..., 3] /= 255; return a
def check(im, cx, cy, s, p, col):
    if p <= 0: return
    pts = [(cx - s, cy), (cx - s // 3, cy + int(s * .65)), (cx + s, cy - int(s * .7))]; u = clamp(p * 2)
    cv2.line(im, pts[0], (int(pts[0][0] + (pts[1][0] - pts[0][0]) * min(1, u)), int(pts[0][1] + (pts[1][1] - pts[0][1]) * min(1, u))), col, 14, cv2.LINE_AA)
    if u >= 1: v = clamp(p * 2 - 1); cv2.line(im, pts[1], (int(pts[1][0] + (pts[2][0] - pts[1][0]) * v), int(pts[1][1] + (pts[2][1] - pts[1][1]) * v)), col, 14, cv2.LINE_AA)
def subs(im, T):
    for i in range(len(L)):
        if not (S[i] - .05 <= T < S[i + 1] + .15): continue
        ws = [w for w in WD if S[i] - .3 <= w[1] < S[i + 1] - .02]
        if not ws: return
        chunks, cur = [], []
        for w in ws:
            cur.append(w)
            if len(cur) == 4 or w[0].endswith(('.', ',', '?')): chunks.append(cur); cur = []
        if cur: chunks.append(cur)
        ch = next((c for c in chunks if c[0][1] - .05 <= T <= c[-1][2] + .3), None)
        if ch is None: return
        f = HEAD(40, 700); d0 = ImageDraw.Draw(Image.new('L', (1, 1))); words = [w[0].strip() for w in ch]
        tw = sum(d0.textlength(x + ' ', font=f) for x in words); x = CX - tw / 2; y = 1470
        m = np.zeros((H, W), np.float32); cv2.rectangle(m, (int(x - 24), y - 10), (int(x + tw + 14), y + 58), 1, -1); m = cv2.GaussianBlur(m, (0, 0), 5)
        im *= (1 - .6 * m)[..., None]
        for w, word in zip(ch, words):
            col = RED if (w[1] - .03 <= T <= w[2] + .05) else (CREAM if w[1] <= T else (120, 115, 110))
            L_ = word_L(word, f, 0); _paste_L(im, L_, int(x), y, col); x += d0.textlength(word + ' ', font=f)
        return
# ---------- scenes (phrase index -> scene)
_PL = {}
def plock(T, crack=0.0, S_=520):
    k = (round(crack, 2), S_)
    if k not in _PL: _PL[k] = padlock(T, S_, crack)
    return _PL[k]
def s_hook(T, t0):
    im = set_bg(T)
    dig = newsgrade(cover(clip('34838', T, .8), 840, 840, 1.1), .6, .2, 1.3) * np.array((1.1, .45, .45), np.float32) * .5
    in_circle(im, dig + im[1040 - 420:1040 + 420, CX - 420:CX + 420] * .55, CX, 1040, 418)
    mono(im, 'NextBigNow  ·  Dec 1, 2026', CX, 380, 26, CREAM)
    headline(im, ['AI is cracking'], 500, 100, T, -1, col=CREAM)
    big_word_behind(im, "THE INTERNET'S", 700, 110, T, -1, CREAM, tr=.0)
    big_word_behind(im, 'LOCKS', 960, 330, T, -1, (255, 235, 225), .95)
    cr = clamp((T - .25) / 1.4); bob = 10 * math.sin(T * 2.2)
    put_rgba(im, plock(T, round(cr * 20) / 20), CX, 1180 + bob)
    if .25 < T < 1.8:
        rs = np.random.RandomState(int(T * 30)); lay = np.zeros((H, W), np.float32)
        for k in range(14):
            x = CX - 200 + 400 * cr + rs.uniform(-60, 60); y = 1250 + rs.uniform(-80, 60); cv2.circle(lay, (int(x), int(y)), int(rs.uniform(2, 5)), 1.0, -1)
        im += (lay + cv2.GaussianBlur(lay, (0, 0), 6) * 3)[..., None] * np.array((255, 210, 160), np.float32)
    return shake(im, T, 1.55, 14, .35)
def s_everyday(T, t0):
    # 'Think about it.' + 'Every time you pay, bank, or text someone... it's locked with math.'
    im = dark_bg(T, 1.1)
    tp, tb, tx, tl = wfind(2, 'pay'), wfind(2, 'bank'), wfind(2, 'text'), wfind(2, 'locked')
    if T < tp - .1:
        im = set_bg(T, (190, 18, 34)); c = cut('35902', T - t0); put_rgba(im, cv2.resize(c, (1080, 608)), CX, 1060, eout((T - t0) / .3))
        headline(im, ['Think about it.'], 520, 96, T, t0, col=CREAM); return im
    headline(im, ['Every time you...'], 450, 84, T, tp - .3, col=CREAM)
    items = ((tp, '35902', 'Pay', 300, 760, -9), (tb, '25411', 'Bank', 780, 980, 9), (tx, '1711', 'Text', 300, 1200, -9))
    for t1, cid, lab, x, y, ang in items:
        if T < t1: continue
        u = eout((T - t1) / .35); img = newsgrade(cover(clip(cid, T - t1 + 1), 440, 300, 1.15), .1, .9, 1.1)
        card3d(im, panel_rgba(img, 440, 300, 24, CREAM), x + 60 * (1 - u) * np.sign(ang), y, ang * (2 - u), u)
        put_rgba(im, label_rgba(lab, 36), x - 130 if ang < 0 else x + 130, y + 175, u)
    if T > tl:
        k = stamp(im, 'LOCKED WITH MATH', CX, 1330, T, tl, 92, -3); im = shake(im, T, tl, 16, .3)
    return im
def s_primes(T, t0):
    # 'Two giant prime numbers, multiplied together.' / 'Easy to multiply. Almost impossible to undo.'
    im = dark_bg(T, .9)
    te, ti = wfind(4, 'easy'), wfind(4, 'impossible')
    if T > ti + .1:  # digit wall: the real thing is hundreds of digits long
        rs = np.random.RandomState(4); lay = np.zeros((H, W), np.float32); f = MONO(34); k = T - ti
        for r in range(26):
            row = ''.join(str(d) for d in rs.randint(0, 10, 40)); L_ = word_L(row, f, 2); y = int(330 + r * 46 - (k * 40) % 46)
            _paste_L(im, L_, int(40 - (r % 3) * 15), y, (200, 60, 70), .35 + .25 * (r % 2))
        im *= (.55 + .45 * np.exp(-((_Y - .5) * 2.4) ** 2))[..., None]
        put_rgba(im, label_rgba('Real locks: 270+ digits', 44, CREAM, INK), CX, 900, eout((T - ti - .1) / .3))
        stamp(im, 'IMPOSSIBLE', CX, 1080, T, ti + .2, 120, 3); return shake(im, T, ti + .2, 14, .3)
    headline(im, ['Two giant', 'prime numbers'], 450, 92, T, t0, hl=('prime', 'numbers'), col=CREAM)
    for k, (txt, y, t1) in enumerate((('61  ×  53', 860, t0 + .4), ('= 3,233', 1030, t0 + 1.1))):
        if T < t1: continue
        u = eout((T - t1) / .3); Lw = word_L(txt, HEAD(130, 800), -4); h, w = Lw.shape
        card = np.zeros((h + 60, w + 120, 4), np.float32); card[..., :3] = CARD; card[..., 3] = rrect_mask(w + 120, h + 60, 28)
        reg = card[30:30 + h, 60:60 + w, :3]; reg[:] = reg * (1 - Lw[..., None]) + np.array(CREAM if k == 0 else RED, np.float32) * Lw[..., None]
        card3d(im, card, CX, y, 6 if k else -6, u)
    if T > te: check(im, 860, 1030, 40, (T - te) / .4, (90, 220, 120)); mono(im, 'easy', 860, 1110, 28, (90, 220, 120))
    return im
def s_2020(T, t0):
    k = T - t0; img = newsgrade(cover(clip('23219', k + 1, .7), W, H, 1.15 + .03 * k), .35, .5, 1.1) * .55
    im = fullbleed(img, T, .5, .3); tb = wfind(5, 'two')
    mono(im, '2020  ·  the world record', CX, 400, 28, CREAM)
    cr = clamp((T - t0 - .5) / max(1., S[7] - t0 - 1.2)); put_rgba(im, plock(T, round(cr * 20) / 20, 300), CX, 780 + 6 * math.sin(T * 2), eout(k / .4))
    headline(im, ['Six top researchers'], 500, 84, T, t0, col=CREAM)
    if T > tb:
        u = eout((T - tb) / 1.6); m = rrect_mask(880, 90, 45); reg = im[1000:1090, 100:980]; reg[:] = reg * (1 - m[..., None] * .7) + np.array((45, 42, 44), np.float32) * m[..., None] * .7
        bw = max(90, int(880 * u)); m2 = rrect_mask(bw, 90, 45); reg = im[1000:1090, 100:100 + bw]; reg[:] = reg * (1 - m2[..., None]) + np.array(CREAM, np.float32) * m2[..., None]
        n = int(2700 * u); L_ = word_L(f'{n:,} years', HEAD(54, 800), -1); _paste_L(im, L_, 130, 1012, INK, 1.0 if bw > 420 else 0)
        mono(im, 'of computer time', 0, 1140, 28, CREAM, left=100)
    if T > S[6] - .05: put_rgba(im, label_rgba('to crack an 829-bit lock', 38), CX, 1280, eout((T - S[6]) / .3))
    return im
def s_record(T, t0):
    # 'But this September? One engineer at Anthropic beat that record.' 'With Claude writing the code.' 'Two thousand GPUs. Ten days.'
    im = dark_bg(T, 1.0)
    if T < S[9] - .05:
        mono(im, 'September 2026', CX, 400, 28, CREAM)
        headline(im, ['One engineer. One AI.'], 500, 84, T, t0, hl=('AI.',), col=CREAM)
        ta = wfind(7, 'anthropic'); tc = S[8]
        card(im, 525, 760, 880, 150, 1, 'the engineer', 'Anthropic', T, ta - .1)
        arrow_down(im, CX, 838, 880, (T - tc + .2) / .3)
        card(im, 525, 960, 880, 150, 2, 'the coder', 'Claude', T, tc, hot=True)
        if T > tc + .9:
            arrow_down(im, CX, 1038, 1080, (T - tc - .9) / .3)
            card(im, 525, 1160, 880, 150, 3, 'the muscle', '2,048 GPUs', T, tc + 1.0)
        return im
    tt = wfind(9, 'ten'); k = T - S[9]
    chipv = newsgrade(cover(clip('1140', k + 1), W, 640, 1.2 + .04 * k), .3, .6, 1.2) * .7
    panel(im, chipv, CX, 640, 1000, 560, T, S[9])
    for j, (lab, val, frac, hot, t1) in enumerate((('2020 record', '2,700 years', 1.0, False, S[9]), ('2026  ·  Claude', '10 days', .03, True, tt))):
        if T < t1: continue
        y = 1040 + j * 190; u = eout((T - t1) / .5); mono(im, lab, 0, y - 46, 26, CREAM, left=100)
        m = rrect_mask(880, 80, 40); reg = im[y:y + 80, 100:980]; reg[:] = reg * (1 - m[..., None] * .8) + np.array((38, 38, 42), np.float32) * m[..., None] * .8
        bw = max(80, int(880 * frac * u)); m2 = rrect_mask(bw, 80, 40); reg = im[y:y + 80, 100:100 + bw]; reg[:] = reg * (1 - m2[..., None]) + np.array(RED if hot else CREAM, np.float32) * m2[..., None]
        L_ = word_L(val, HEAD(46, 800)); _paste_L(im, L_, 125 if not hot else 200, y + 12, INK if not hot else CREAM, u)
    if T > tt + .5: stamp(im, 'NEW RECORD', CX, 1400, T, tt + .5, 96, -3); im = shake(im, T, tt + .5, 14, .3)
    return im
def s_devin(T, t0):
    im = dark_bg(T, .8)
    headline(im, ['The record keeps falling'], 450, 72, T, t0, hl=('falling',), col=CREAM)
    pts = (('2020', 829, 'Researchers', t0 + .2), ('Sep 3', 862, 'Devin AI', wfind(10, 'devin')), ('Sep 19', 896, 'Claude', wfind(10, 'broke')))
    x0, x1, yb = 160, 920, 1250; ys = lambda b: yb - (b - 800) / 110 * 560
    cv2.line(im, (x0 - 30, yb + 40), (x1 + 40, yb + 40), (90, 90, 95), 3, cv2.LINE_AA)
    prev = None
    for k, (lab, bits, who, t1) in enumerate(pts):
        if T < t1: break
        x = x0 + k * (x1 - x0) / 2; y = ys(bits); u = eout((T - t1) / .4)
        if prev: cv2.line(im, prev, (int(prev[0] + (x - prev[0]) * u), int(prev[1] + (y - prev[1]) * u)), RED, 8, cv2.LINE_AA)
        if u > .9:
            cv2.circle(im, (int(x), int(y)), 20, RED if k else CREAM, -1, cv2.LINE_AA); cv2.circle(im, (int(x), int(y)), 30, CREAM, 3, cv2.LINE_AA)
            L_ = word_L(f'{bits}-bit', HEAD(44, 800)); _paste_L(im, L_, int(x - L_.shape[1] / 2), int(y - 100), CREAM)
            mono(im, who, x, y + 70, 24, RED if k else GREY); mono(im, lab, x, yb + 80, 24, CREAM)
        prev = (int(x), int(y))
    return im
def s_money(T, t0):
    k = T - t0; img = newsgrade(cover(clip('47050', k + 1, .7), W, H, 1.2), .4, .6, 1.1) * .5; im = fullbleed(img, T, .5, .3)
    headline(im, ['Older locks?'], 470, 92, T, t0, col=CREAM)
    tm = wfind(11, 'thirty'); put_rgba(im, plock(T, 1.0, 360), CX, 960 + 8 * math.sin(T * 2))
    if T > tm:
        u = eout((T - tm) / .6); n = int(30 * u); L_ = word_L(f'${n}M', HEAD(200, 900), -6); h, w = L_.shape
        _paste_L(im, cv2.GaussianBlur(L_, (0, 0), 12), int(CX - w / 2) + 6, 1180, (0, 0, 0), .6); _paste_L(im, L_, int(CX - w / 2), 1170, CREAM)
        put_rgba(im, label_rgba('of GPUs to crack 1024-bit', 34), CX, 1440 - 40, eout((T - tm - .3) / .3))
    return im
def s_group(T, t0):
    im = dark_bg(T, .7); tj = S[13]
    headline(im, ['Top cryptographers', 'formed a review group'], 450, 72, T, t0, hl=('review', 'group'), col=CREAM)
    for k in range(21):
        r, c = divmod(k, 7); x = 210 + c * 110; y = 850 + r * 150; u = eout((T - t0 - .3 - k * .04) / .3)
        if u <= 0: continue
        col = np.array(CREAM, np.float32) * u + np.array(INK, np.float32) * (1 - u)
        cv2.circle(im, (int(x), int(y - 26)), 22, tuple(float(v) for v in col), -1, cv2.LINE_AA); cv2.ellipse(im, (int(x), int(y + 30)), (40, 30), 0, 180, 360, tuple(float(v) for v in col), -1, cv2.LINE_AA)
    mono(im, '21 members  ·  Nov 2026', CX, 1330, 26, CREAM, eout((T - t0 - 1.2) / .3))
    if T > tj:
        a = eout((T - tj) / .4); im[:] = im * (1 - .45 * a)
        L_ = word_L('Just in case.', F('PlayfairDisplay-Italic.ttf', 110), 0); h, w = L_.shape; _paste_L(im, L_, int(CX - w / 2), 1060 - h // 2, CREAM, a)
    return im
def s_bank(T, t0):
    im = set_bg(T, (170, 14, 30)); k = T - t0; tf = S[15]
    safe = newsgrade(cover(clip('25411', k + 1, .8), 840, 840, 1.15), .15, .8, 1.1) * .8; in_circle(im, safe, CX, 1040, 416)
    headline(im, ['Your bank uses', 'much bigger locks'], 430, 78, T, t0, hl=('bigger', 'locks'), col=CREAM)
    put_rgba(im, plock(T, 0.0, 380), CX, 1110 + 6 * math.sin(T * 2))
    ts = wfind(14, 'safe')
    if T > ts and T < tf - .05: stamp(im, 'STILL SAFE', CX, 1330, T, ts, 96, 2)
    if T > tf - .05: stamp(im, 'FOR NOW', CX, 1330, T, tf - .05, 120, -4); im = shake(im, T, tf - .05, 18, .35)
    if T > END: put_rgba(im, label_rgba('Follow for what happens next', 30, CREAM, INK), CX, 1440 - 20, eout((T - END) / .3))
    return im
# phrase -> scene
MAP = [(0, s_hook), (1, s_everyday), (3, s_primes), (5, s_2020), (7, s_record), (10, s_devin), (11, s_money), (12, s_group), (14, s_bank)]
def frame(T, plat='ig'):
    OFF = {3: .4}
    st = lambda k: (S[MAP[k][0]] - .08 + OFF.get(MAP[k][0], 0)) if k else 0
    j = max(k for k in range(len(MAP)) if T >= st(k)); i0, fn = MAP[j]; t0 = st(j)
    im = fn(T, t0); k = T - t0
    if j and k < .2:  # quick push-in cut
        u = k / .2; z = 1.1 - .1 * eout(u); M = cv2.getRotationMatrix2D((CX, 960), 0, z); im = cv2.warpAffine(im, M, (W, H), borderMode=cv2.BORDER_REFLECT)
        im = im + 90 * (1 - u) ** 2 * np.array((1, .55, .5), np.float32)
    subs(im, T); logo(im)
    return finish(im)
