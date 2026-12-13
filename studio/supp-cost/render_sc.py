"""OopsMyBusiness Short — What it really costs to start a supplement brand. V2 'chicken' format (cream halftone comic paper,
real cut-outs on a big colour circle, typewriter tags, Luckiest Guy two-line titles, swinging price tags) with GREEN accents,
plus a colour change per section, icons and an animated cash graph. Generic products only: no logos or trade dress."""
import sys, os, math, re, json
import skia
from toon import W, H, R, paint, stroke, lin, argb, poly, hsh, eo, eio, eback, pr, cl, lerp
from edkit import text, mono, PAPER, INK, GREY
import photokit as PK
from photokit import img, cover, place
from comickit import *
from engine import Episode, load_words, HERE
sys.path.insert(0, '/home/claude/studio')
from doc_kit import brand_badge

D = os.path.join(HERE, 'sc')
PK.IMG = os.path.join(D, 'img')
WT = load_words(D)
TOK = [(w.lower().strip("'"), a, b) for w, a, b in WT]
SUBS = sub_chunks(sub_tokens(os.path.join(D, 'script.txt'), WT))
CRED_J = json.load(open(os.path.join(PK.IMG, 'credits.json'))) if os.path.exists(os.path.join(PK.IMG, 'credits.json')) else {}
ACC = (64, 200, 110); ACC_D = (30, 140, 70); CHAR = (26, 26, 30); CREAM = (252, 241, 210)
YEL = (255, 206, 40); CORAL = (255, 112, 84); SKY = (80, 160, 240); PURP = (150, 100, 230); REDC = (230, 60, 55)
DK = {YEL: (220, 160, 0), CORAL: (210, 70, 50), SKY: (40, 110, 200), PURP: (100, 60, 180), ACC: ACC_D, REDC: (170, 30, 30)}
SEC = {'cream': (252, 241, 210), 'mint': (255, 222, 205), 'butter': (205, 228, 250), 'blush': (255, 214, 200), 'sky': (226, 214, 250), 'ink': (34, 30, 40), 'sun': (255, 236, 170)}


def ph(text_, after=0.0, end=False):
    q = [x.strip("'") for x in re.findall(r"[a-zA-Z0-9']+", text_.lower())]
    for i in range(len(TOK) - len(q) + 1):
        if TOK[i][1] + 1e-6 < after: continue
        if all(TOK[i + j][0] == q[j] for j in range(len(q))):
            return TOK[i + len(q) - 1][2] if end else TOK[i][1]
    raise KeyError(text_)


END = WT[-1][2] + 0.45
DURATION = END + 1.6
LX = 90
PLAT = os.environ.get('OMB_PLAT', 'ig')
if PLAT == 'yt':
    LAY = skia.Matrix(); LAY.setScaleTranslate(0.85, 0.85, 450 - 450 * 0.85, 250 - 250 * 0.85); SUB_Y = 1320
else:
    LAY = skia.Matrix(); SUB_Y = 1442
LAY_INV = skia.Matrix(); LAY.invert(LAY_INV)


def full(c, fn):
    c.save(); c.concat(LAY_INV); fn(); c.restore()


def has(key): return os.path.exists(os.path.join(PK.IMG, key + '_cut.png'))
def has_panel(key): return os.path.exists(os.path.join(PK.IMG, key + '_comic.png'))


def credit(c, key, a=1.0, y=1400):
    cr = CRED_J.get(key)
    if not cr: return
    s = ('PHOTO: %s . %s . WIKIMEDIA COMMONS' % (cr['author'], cr['license'])).upper()[:78]
    c.save(); c.translate(76, y); c.rotate(-90); mono(c, s, 0, 0, 17, (150, 150, 150), a=a * 0.9); c.restore()


def bg_anim(c, t, col):
    """subtle moving background: drifting icons, slow rotating rings, sliding diagonal hatch."""
    ink = tuple(max(0, int(v * 0.72)) for v in col)
    # sliding diagonal hatch band
    c.save(); c.clipRect(R.MakeXYWH(0, 0, W, H))
    off = (t * 40) % 80
    for i in range(-30, 40):
        x = i * 80 + off
        c.drawLine(x, 1560, x + 400, 1160, stroke(ink, 10, 0.14))
    c.restore()
    # slow rotating dashed rings
    for (cx, cy, r, sp) in ((-60, 520, 260, 0.25), (1140, 1250, 320, -0.2)):
        pnt = stroke(ink, 10, 0.16); pnt.setPathEffect(skia.DashPathEffect.Make([40, 30], t * 120 * sp))
        c.drawCircle(cx, cy, r, pnt); c.drawCircle(cx, cy, r * 0.7, stroke(ink, 6, 0.10))
    # drifting icons rising slowly
    glyphs = ['$', '+', '%', '$', '+', '$', '%', '+']
    for j, gch in enumerate(glyphs):
        x = (130 + j * 127 + 40 * math.sin(t * 0.7 + j)) % W
        y = 1700 - ((t * (28 + 6 * j) + j * 233) % 1500)
        title(c, gch, x, y, 80 + 14 * (j % 3), ink, 0.28, 'c', shadow=0, outline=0.0, rot=15 * math.sin(t + j))


def bgp(c, t, col=CREAM):
    def f():
        paper(c, t, tint=col)
        bg_anim(c, t, col)
    full(c, f)


CHAPS = [('START', 0.0), ('OPTION 1', 'option one'), ('OPTION 2', 'option two'), ('THE QUOTE', "here's why"), ('THE TRAP', 'but the real trap'), ('ROADMAP', "that's why"), ('THE LESSON', "so don't just")]


def timeline(c, t):
    """thin chapter timeline under the caption row: progress line fills as the story moves."""
    ts = [x if isinstance(x, float) else ph(x) - 0.2 for _, x in CHAPS]
    x0, x1, y = 90, 990, 388
    c.drawLine(x0, y, x1, y, stroke(KINK, 6, 0.25))
    fr = cl(t / END)
    c.drawLine(x0, y, x0 + (x1 - x0) * fr, y, stroke(KINK, 6))
    cur = max(i for i, tt in enumerate(ts) if t >= tt)
    for i, tt in enumerate(ts):
        x = x0 + (x1 - x0) * cl(tt / END)
        on = t >= tt
        c.drawCircle(x, y, 13 if i == cur else 9, paint(YEL if i == cur else (KINK if on else CREAM)))
        c.drawCircle(x, y, 13 if i == cur else 9, stroke(KINK, 4))
    hx = x0 + (x1 - x0) * fr
    c.drawCircle(hx, y, 7 + 2 * math.sin(t * 8), paint(CORAL))


def floaty(t, sp=1.0, amp=10):
    return amp * math.sin(t * 1.6 * sp), 2.0 * math.sin(t * 1.1 * sp + 1)


def stick(c, key, cx, cy, w, k, t, rot=0.0, sp=1.0, amp=10, shadow=True):
    if k <= 0: return
    dy, dr = floaty(t, sp, amp); s = eback(cl(k), 2.2)
    if has(key):
        place(c, key + '_cut.png', cx, cy + dy + 60 * (1 - eo(cl(k))), w * s, rot + dr, a=cl(k * 1.6), shadow=shadow)
    else:
        c.save(); c.translate(cx, cy + dy + 60 * (1 - eo(cl(k)))); c.rotate(rot + dr); c.scale(w * s / 600, w * s / 600)
        DRAWN.get(key, d_bottle)(c); c.restore()


# ---- drawn fallbacks / props (generic)
def d_bottle(c, label='YOUR LABEL', col=None):
    col = col or ACC
    c.save(); c.translate(14, 14); body = skia.RRect.MakeRectXY(R.MakeXYWH(-150, -170, 300, 400), 50, 50); c.drawRRect(body, paint(KINK)); c.restore()
    c.drawRRect(skia.RRect.MakeRectXY(R.MakeXYWH(-90, -260, 180, 100), 16, 16), paint((250, 250, 250))); c.drawRRect(skia.RRect.MakeRectXY(R.MakeXYWH(-90, -260, 180, 100), 16, 16), stroke(KINK, 9))
    for i in range(6): c.drawLine(-80 + i * 32, -255, -80 + i * 32, -165, stroke((180, 180, 190), 4))
    body = skia.RRect.MakeRectXY(R.MakeXYWH(-150, -170, 300, 400), 50, 50); c.drawRRect(body, paint((245, 245, 248))); c.drawRRect(body, stroke(KINK, 9))
    c.drawRect(R.MakeXYWH(-150, -60, 300, 190), paint(col)); c.drawRect(R.MakeXYWH(-150, -60, 300, 190), stroke(KINK, 7))
    f = font('LuckiestGuy.ttf', 44); w = f.measureText(label); c.drawString(label, -w / 2, 30, f, paint(CREAM))
    g = font('SpecialElite.ttf', 26); s = '60 CAPSULES'; c.drawString(s, -g.measureText(s) / 2, 90, g, paint(KINK))


def d_caps(c):
    for i, (x, y, r) in enumerate([(-120, -40, 30), (60, -90, -20), (120, 60, 50), (-60, 100, 10), (0, 0, -40)]):
        c.save(); c.translate(x, y); c.rotate(r)
        c.save(); c.translate(8, 8); c.drawRRect(skia.RRect.MakeRectXY(R.MakeXYWH(-110, -42, 220, 84), 42, 42), paint(KINK)); c.restore()
        c.drawRRect(skia.RRect.MakeRectXY(R.MakeXYWH(-110, -42, 220, 84), 42, 42), paint((250, 250, 245)))
        c.drawRRect(skia.RRect.MakeRectXY(R.MakeXYWH(0, -42, 110, 84), 42, 42), paint(ACC)); c.drawRect(R.MakeXYWH(0, -42, 40, 84), paint(ACC))
        c.drawRRect(skia.RRect.MakeRectXY(R.MakeXYWH(-110, -42, 220, 84), 42, 42), stroke(KINK, 7)); c.restore()


def d_box(c):
    c.save(); c.translate(12, 12); c.drawRect(R.MakeXYWH(-200, -150, 400, 300), paint(KINK)); c.restore()
    c.drawRect(R.MakeXYWH(-200, -150, 400, 300), paint((205, 160, 105))); c.drawRect(R.MakeXYWH(-200, -150, 400, 300), stroke(KINK, 8))
    c.drawRect(R.MakeXYWH(-40, -150, 80, 300), paint((230, 200, 150))); c.drawLine(-200, -60, 200, -60, stroke(KINK, 4))
    f = font('SpecialElite.ttf', 34); c.drawString('THIS SIDE UP', -110, 100, f, paint(KINK))


def d_cash(c):
    for i in range(3):
        c.save(); c.translate(-30 + i * 30, -30 + i * 30); c.rotate(-8 + i * 7)
        c.save(); c.translate(10, 10); c.drawRect(R.MakeXYWH(-230, -110, 460, 220), paint(KINK)); c.restore()
        c.drawRect(R.MakeXYWH(-230, -110, 460, 220), paint((150, 205, 140))); c.drawRect(R.MakeXYWH(-230, -110, 460, 220), stroke(KINK, 7))
        c.drawCircle(0, 0, 70, paint((120, 180, 120))); c.drawCircle(0, 0, 70, stroke(KINK, 5))
        f = font('LuckiestGuy.ttf', 80); c.drawString('$', -22, 28, f, paint(KINK)); c.restore()


DRAWN = {'bottle': d_bottle, 'caps': d_caps, 'boxes': d_box, 'cash': d_cash}


def drawn(c, fn, cx, cy, s, k, t, rot=0, amp=8):
    if k <= 0: return
    dy, dr = floaty(t, 1.0, amp); sc = eback(cl(k), 2.2) * s
    c.save(); c.translate(cx, cy + dy + 60 * (1 - eo(cl(k)))); c.rotate(rot + dr); c.scale(sc, sc); fn(c); c.restore()


def tag(c, x, y, s, k, t, rot=-8, col=YEL, txt=KINK, size=110, sub=None, swing=True):
    if k <= 0: return
    f = font('LuckiestGuy.ttf', size); w = f.measureText(s) + 110; h = size * 1.5
    sc = eback(cl(k), 2.2)
    c.save(); c.translate(x, y); c.rotate(rot + (4 * math.sin(t * 2.2) if swing else 0)); c.scale(sc, sc)
    p = poly([(0, 0), (60, -h / 2), (w, -h / 2), (w, h / 2), (60, h / 2)])
    c.save(); c.translate(12, 12); c.drawPath(p, paint(KINK)); c.restore()
    c.drawPath(p, paint(col)); dots(c, (0, -h / 2, w, h), KINK, cell=14, rmax=3, a=0.15); c.drawPath(p, stroke(KINK, 8))
    c.drawCircle(42, 0, 13, paint(CREAM)); c.drawCircle(42, 0, 13, stroke(KINK, 6))
    c.drawString(s, 80, size * 0.36 - (10 if sub else 0), f, paint(txt))
    if sub: c.drawString(sub, 82, h / 2 - 14, font('SpecialElite.ttf', 26), paint(KINK))
    c.restore()


def two(c, a1, a2, y, k1, k2, s1=118, s2=128, rot=-2, c2=ACC):
    title(c, a1, 540, y, s1, CHAR, k1, 'c', outline=0.01, shadow=0, rot=rot)
    title(c, a2, 540, y + s2 * 1.1, s2, c2, k2, 'c', rot=rot)


def circ(c, x, y, r, t, k=1.0, col=ACC):
    if k <= 0: return
    c.drawCircle(x, y, (r + 8 * math.sin(t * 2)) * eo(cl(k)), paint(col))
    dots(c, (x - r, y - r, 2 * r, 2 * r), DK.get(col, ACC_D), cell=18, rmax=5, a=0.45 * cl(k))


def chip(c, s, x, y, k, rot, col=CREAM, size=44):
    if k <= 0: return
    f = font('LuckiestGuy.ttf', size); w = f.measureText(s) + 44; sc = eback(cl(k), 2.2)
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(sc, sc)
    c.drawRect(R.MakeXYWH(-w / 2 + 8, -34 + 8, w, 70), paint(KINK)); c.drawRect(R.MakeXYWH(-w / 2, -34, w, 70), paint(col))
    c.drawRect(R.MakeXYWH(-w / 2, -34, w, 70), stroke(KINK, 6)); c.drawString(s, -w / 2 + 22, 18, f, paint(CHAR)); c.restore()


def stamp(c, s, x, y, k, rot=-12, col=(220, 50, 50), size=80):
    if k <= 0: return
    c.save(); c.translate(x, y); c.rotate(rot); sc = 1.6 - 0.6 * eback(cl(k), 2.0); c.scale(sc, sc)
    f = font('LuckiestGuy.ttf', size); tw = f.measureText(s)
    c.drawRect(R.MakeXYWH(-tw / 2 - 22, -size * 0.95, tw + 44, size * 1.3), stroke(col, 10)); c.drawString(s, -tw / 2, size * 0.12, f, paint(col)); c.restore()


def checklist(c, x, y, w, head, rows, t, k, rot=-2):
    if k <= 0: return
    h = 90 + 70 * len(rows)
    def dr(cc):
        cc.drawRect(R.MakeWH(w, h), paint(CREAM)); dots(cc, (0, 0, w, h), KINK, cell=16, rmax=2.4, a=0.1)
        cc.drawString(head, 28, 56, font('SpecialElite.ttf', 30), paint(GREY))
        for i, (s_, ok, tt) in enumerate(rows):
            kk = pr(t, tt, 0.25)
            if kk <= 0: continue
            y_ = 120 + i * 70; f = font('LuckiestGuy.ttf', 46)
            cc.drawString(s_, 28, y_, f, paint(CHAR, kk))
            cx = w - 60
            if ok:
                q = skia.Path(); q.moveTo(cx - 22, y_ - 16); q.lineTo(cx - 6, y_); q.lineTo(cx + 24, y_ - 34); cc.drawPath(q, stroke(ACC_D, 12))
            else:
                cc.drawLine(cx - 20, y_ - 36, cx + 20, y_ + 4, stroke((220, 50, 50), 12)); cc.drawLine(cx + 20, y_ - 36, cx - 20, y_ + 4, stroke((220, 50, 50), 12))
    panel(c, x, y, w, h, rot=rot, k=k, draw=dr, border=7, shadow=10)


def cost_bars(c, x, y, w, h, t, items, k):
    if k <= 0: return
    def dr(cc):
        cc.drawRect(R.MakeWH(w, h), paint(CREAM)); dots(cc, (0, 0, w, h), KINK, cell=16, rmax=2.4, a=0.1)
        base = h - 70; mx = max(v for _, v, _, _ in items); bw = (w - 80) / len(items) - 30
        cc.drawLine(30, base, w - 30, base, stroke(KINK, 5))
        for i, (lb, v, tt, col) in enumerate(items):
            kk = eo(pr(t, tt, 0.6))
            if kk <= 0: continue
            bx = 50 + i * (bw + 30); bh = (base - 70) * v / mx * kk
            cc.drawRect(R.MakeXYWH(bx, base - bh, bw, bh), paint(col)); cc.drawRect(R.MakeXYWH(bx, base - bh, bw, bh), stroke(KINK, 5))
            f = font('LuckiestGuy.ttf', 34); cc.drawString(lb, bx + bw / 2 - f.measureText(lb) / 2, base - bh - 12, f, paint(CHAR, kk))
    panel(c, x, y, w, h, rot=1.5, k=k, draw=dr, border=7, shadow=10)


# ------------------------------------------------------------------ scenes
def sc_hook(c, t, S):
    ts = ph('really costs')
    bgp(c, t)
    caption(c, 'REAL NUMBERS . 2026', LX, 286, 1.0, col=YEL, size=36)
    two(c, 'WHAT IT REALLY COSTS', 'TO START A SUPPLEMENT BRAND', 470, 1.0, 1.0, 84, 70, c2=YEL)
    circ(c, 540, 1000, 320, t, col=YEL)
    for j in range(5):
        a_ = t * 0.8 + j * 1.26; rr_ = 380
        title(c, '$', 540 + rr_ * math.cos(a_), 1010 + rr_ * 0.55 * math.sin(a_), 70, (40, 150, 80) if j % 2 else CORAL, 0.9, 'c', rot=10 * math.sin(a_))
    stick(c, 'bottle', 540, 1010, 360, 1.0, t, rot=-6)
    stick(c, 'caps', 270, 1220, 280, 1.0, t, rot=-10, amp=6)
    tag(c, 600, 1230, '$ ???', 1.0, t, rot=-10, size=96)
    if t > ts: burst(c, 860, 760, 150, 'REAL MATH', pr(t, ts, 0.35), size=36, col=KINK, txt=YEL, rot=10)
    credit(c, 'bottle')


def sc_opt1(c, t, S):
    t0 = S['t0']; t10 = ph('10'); tl = ph('label slapped'); tf = ph('fast and cheap'); tc = ph('control')
    bgp(c, t, SEC['mint'])
    caption(c, 'OPTION 1 . WHITE LABEL', LX, 286, pr(t, t0, 0.3), col=YEL, size=36)
    two(c, 'READY-MADE', 'FORMULA', 470, pr(t, t0 + 0.1, 0.35), pr(t, t0 + 0.3, 0.35), 100, 120, c2=CORAL)
    circ(c, 540, 1010, 290, t, pr(t, t0, 0.4), col=CORAL)
    stick(c, 'bottle', 470, 1000, 330, pr(t, t0 + 0.2, 0.4), t, rot=5)
    if t > tl - 0.3:
        k = pr(t, tl - 0.3, 0.3); c.save(); c.translate(470, 1060 - 700 * (1 - eo(cl(k)))); c.rotate(-4 - 20 * (1 - k)); sc = 1.0 + 0.4 * (1 - eo(cl(k))); c.scale(sc, sc)
        c.drawRect(R.MakeXYWH(-170 + 8, -60 + 8, 340, 120), paint(KINK)); c.drawRect(R.MakeXYWH(-170, -60, 340, 120), paint(CREAM)); c.drawRect(R.MakeXYWH(-170, -60, 340, 120), stroke(KINK, 7))
        f = font('LuckiestGuy.ttf', 58); s = 'YOUR LABEL'; c.drawString(s, -f.measureText(s) / 2, 20, f, paint(CHAR)); c.restore()
    tag(c, 560, 790, '$10-20K', pr(t, t10 - 0.3, 0.4), t, rot=8, size=80)
    if t > tf - 0.2: burst(c, 250, 1250, 140, 'FAST + CHEAP', pr(t, tf - 0.2, 0.35), size=34, col=KINK, txt=YEL, rot=-8)
    stamp(c, 'NO CONTROL', 470, 900, pr(t, tc - 0.3, 0.3), rot=-10, size=62)
    checklist(c, 560, 1120, 400, 'YOU CONTROL:', [('THE LABEL', True, tl), ('THE FORMULA', False, tc - 0.2), ('THE TESTING', False, tc + 0.2)], t, pr(t, tl - 0.2, 0.35), rot=2)


def sc_opt2(c, t, S):
    t0 = S['t0']; t35 = ph('35')
    bgp(c, t, SEC['butter'])
    caption(c, 'OPTION 2 . CUSTOM', LX, 286, pr(t, t0, 0.3), col=YEL, size=36)
    two(c, 'YOUR OWN', 'CUSTOM FORMULA', 470, pr(t, t0 + 0.1, 0.35), pr(t, t0 + 0.3, 0.35), 110, 104, c2=SKY)
    circ(c, 540, 860, 230, t, pr(t, t0, 0.4), col=SKY)
    if has('caps'): stick(c, 'caps', 540, 860, 520, pr(t, t0 + 0.2, 0.4), t, rot=-4)
    else: drawn(c, d_caps, 540, 860, 1.0, pr(t, t0 + 0.2, 0.4), t)
    checklist(c, 560, 1080, 400, 'NOW YOU CONTROL:', [('FORMULA', True, t0 + 0.6), ('DOSE', True, t0 + 0.9), ('PACKAGING', True, t0 + 1.2)], t, pr(t, t0 + 0.5, 0.35), rot=-2)
    tag(c, 90, 1170, '$35-75K', pr(t, t35 - 0.3, 0.4), t, rot=-8, size=86, sub='TO PLAN FOR')
    credit(c, 'caps')


def sc_quote(c, t, S):
    t0 = S['t0']; t6 = ph('6 a bottle'); tm = ph('minimum order'); t30 = ph("that's 30"); tb = ph('before labels')
    tL = ph('labels'); tT = ph('testing'); tW = ph('website'); tA = ph('single ad')
    bgp(c, t)
    caption(c, 'THE FACTORY QUOTE', LX, 286, pr(t, t0, 0.3), col=YEL, size=36)
    if has_panel('factory'):
        def fdr(cc): cover(cc, img('factory_comic.png'), 0, 0, 860, 520, 1.05 + 0.01 * (t - t0), 0.5, 0.5)
        panel(c, 110, 420 if t < t6 - 0.3 else 1100, 860, 520 if t < t6 - 0.3 else 0, rot=1.5, k=pr(t, t0, 0.4) if t < t6 - 0.3 else 0, draw=fdr)
        if t < t6 - 0.3:
            stick(c, 'bottle', 820, 1110, 200, pr(t, t0 + 0.4, 0.4), t, rot=8)
            tag(c, 150, 1080, '$6 / BOTTLE', pr(t, t6 - 0.6, 0.3), t, rot=-6, size=70)
            return
    def dr(cc):
        w, h = 860, 560
        cc.drawRect(R.MakeWH(w, h), paint(CREAM)); dots(cc, (0, 0, w, h), KINK, cell=16, rmax=2.6, a=0.1)
        f = font('SpecialElite.ttf', 40); g = font('LuckiestGuy.ttf', 92)
        cc.drawString('QUOTE #0417 . SUPPLEMENT FACTORY', 50, 70, font('SpecialElite.ttf', 28), paint(GREY))
        cc.drawLine(50, 95, w - 50, 95, stroke(KINK, 3))
        rows = [(t6, '$6', 'PER BOTTLE'), (tm, 'x 5,000', 'MINIMUM ORDER')]
        for i, (tt, a1, a2) in enumerate(rows):
            k = pr(t, tt - 0.2, 0.3)
            if k <= 0: continue
            y = 210 + i * 120
            n_ = int(len(a2) * cl((t - tt + 0.1) / 0.5))
            cc.drawString(a1, 60 - 40 * (1 - eo(k)), y, g, paint(CHAR, k)); cc.drawString(a2[:n_], 470, y - 20, f, paint(GREY, k))
        k = pr(t, t30 - 0.2, 0.35)
        if k > 0:
            cc.drawLine(50, 380, w - 50, 380, stroke(KINK, 6))
            v = int(30000 * eo(cl((t - t30 + 0.2) / 0.8)) / 100) * 100
            cc.drawString('= $%s' % format(v, ','), 60, 490, font('LuckiestGuy.ttf', 110), paint((210, 60, 50), k))
    panel(c, 110, 430, 860, 560, rot=-1.2, k=pr(t, t0 + 0.2, 0.45), draw=dr)
    if t > tb - 0.3:
        items = [(tL, 'LABELS'), (tT, 'TESTING'), (tW, 'WEBSITE'), (tA, 'ADS')]
        for i, (tt, s) in enumerate(items):
            chip(c, s, 200 + i * 230, 1120 + (i % 2) * 70, pr(t, tt - 0.25, 0.3), (-6, 5, -3, 7)[i], col=(YEL, CREAM, (255, 200, 185), (205, 225, 250))[i], size=40)
        title(c, 'NOT INCLUDED.', 540, 1330, 76, (220, 50, 50), pr(t, tb - 0.3, 0.35), 'c', rot=-2)


def cash_graph(c, t, t0, tre, tstuck):
    """cash line over time: launch spend, sales climb, REORDER dip before money comes back."""
    x0, y0, w, h = 150, 640, 780, 520
    k = pr(t, t0, 0.4)
    def dr(cc):
        cc.drawRect(R.MakeWH(w, h), paint(CREAM)); dots(cc, (0, 0, w, h), KINK, cell=16, rmax=2.6, a=0.1)
        cc.drawLine(70, h - 70, w - 40, h - 70, stroke(KINK, 5)); cc.drawLine(70, 40, 70, h - 70, stroke(KINK, 5))
        f = font('SpecialElite.ttf', 26); cc.drawString('YOUR CASH', 84, 64, f, paint(GREY)); cc.drawString('TIME', w - 120, h - 30, f, paint(GREY))
        pts = []
        for i in range(61):
            u = i / 60
            v = 0.75 - 0.55 * min(u / 0.25, 1) + (0.35 * max(0, min((u - 0.25) / 0.3, 1))) - (0.45 * max(0, min((u - 0.55) / 0.12, 1))) + 0.1 * max(0, (u - 0.8) / 0.2)
            pts.append((70 + u * (w - 130), 60 + (1 - v) * (h - 150)))
        n = int(60 * cl((t - t0 - 0.3) / 2.6)) if t < tre else int(60 * (0.55 + 0.45 * cl((t - tre) / 1.6)))
        p = skia.Path(); p.moveTo(*pts[0])
        for q in pts[1:n + 1]: p.lineTo(*q)
        cc.drawPath(p, stroke(CHAR, 12))
        hx, hy = pts[max(0, min(n, 60))]; cc.drawCircle(hx, hy, 18, paint(YEL)); cc.drawCircle(hx, hy, 18, stroke(KINK, 5))
        if t >= tre:
            x, y = pts[40]; kk = pr(t, tre, 0.3)
            cc.drawCircle(x, y, 16, paint((220, 50, 50), kk)); g = font('LuckiestGuy.ttf', 40); s = 'REORDER!'
            cc.drawString(s, x - g.measureText(s) / 2, y + 70, g, paint((220, 50, 50), kk))
    panel(c, x0, y0, w, h, rot=1.0, k=k, draw=dr)


def sc_trap(c, t, S):
    t0 = S['t0']; ts = ph('second one'); tp = ph('your product'); tre = ph('reorder'); tst = ph('stuck in boxes')
    bgp(c, t, SEC['blush'] if t < tp - 0.2 else SEC['sun'])
    caption(c, 'THE REAL TRAP', LX, 286, pr(t, t0, 0.3), col=YEL, size=36)
    if t < tp - 0.2:
        two(c, 'NOT THE 1ST ORDER.', 'THE 2ND ONE.', 560, pr(t, t0 + 0.1, 0.35), pr(t, ts - 0.2, 0.35), 96, 140, c2=(220, 50, 50))
        if has('boxes'): stick(c, 'boxes', 540, 1100, 520, pr(t, ts - 0.1, 0.4), t)
        else: drawn(c, d_box, 540, 1100, 1.1, pr(t, ts - 0.1, 0.4), t)
        return
    two(c, 'SALES UP.', 'CASH DOWN.', 450, pr(t, tp - 0.1, 0.35), pr(t, tre - 0.3, 0.35), 100, 110, c2=(220, 50, 50))
    cash_graph(c, t, tp, tre, tst)
    if t > tst - 0.6:
        for j in range(4):
            kk = pr(t, tst - 0.6 + j * 0.15, 0.4)
            if has('boxes'): stick(c, 'boxes', 200 + j * 230, 1320 - (j % 2) * 30, 200, kk, t, rot=(j * 23) % 20 - 10, amp=3)
            else: drawn(c, d_box, 220 + j * 130, 1330 - (j % 2) * 40, 0.42, kk, t, rot=(j * 23) % 20 - 10, amp=3)
        title(c, 'CASH STUCK IN BOXES', 540, 1230, 62, CHAR, pr(t, tst - 0.2, 0.3), 'c', outline=0.01, shadow=0, rot=-2)
        for j in range(6):
            u = cl((t - tst + 0.8 - j * 0.15) / 0.9)
            if 0 < u < 1:
                x_ = 760 - 520 * u + 60 * math.sin(j * 2.1); y_ = 900 + 380 * u * u
                c.save(); c.translate(x_, y_); c.rotate(40 * u + j * 30); c.drawRect(R.MakeXYWH(-50, -24, 100, 48), paint((150, 205, 140))); c.drawRect(R.MakeXYWH(-50, -24, 100, 48), stroke(KINK, 4))
                c.drawString('$', -10, 14, font('LuckiestGuy.ttf', 36), paint(KINK)); c.restore()


def road_pt(s_):
    return (540 + 290 * math.sin(s_ * math.pi * 2.0), 1330 - 820 * s_)


def sc_runway(c, t, S):
    t0 = S['t0']; t100 = ph('100')
    items = [(ph('ads'), 'ADS'), (ph('influencers'), 'INFLUENCERS'), (ph('amazon'), 'AMAZON'), (ph('reorders'), 'REORDERS')]
    bgp(c, t, SEC['sky'])
    caption(c, 'THE LAUNCH ROADMAP', LX, 286, pr(t, t0, 0.3), col=YEL, size=36)
    bars_on = t > t100 + 0.4
    if not bars_on:
        ms = [0.0, 0.22, 0.45, 0.68, 0.92]
        tl = [t0] + [tt for tt, _ in items]
        # progress along the road follows the voice
        sp = 0.0
        for i in range(4):
            if t >= tl[i + 1] - 0.3: sp = ms[i + 1]
            else:
                sp = ms[i] + (ms[i + 1] - ms[i]) * eio(cl((t - (tl[i + 1] - 1.2)) / 0.9)); break
        sp = max(sp, 0.02 * cl((t - t0) / 0.3))
        p = skia.Path(); p.moveTo(*road_pt(0))
        for j in range(1, 101): p.lineTo(*road_pt(j / 100))
        c.drawPath(p, stroke(KINK, 104)); c.drawPath(p, stroke((90, 90, 100), 90))
        dash = skia.Paint(skia.Color(255, 220, 90)); dash.setStyle(skia.Paint.kStroke_Style); dash.setStrokeWidth(8); dash.setAntiAlias(True)
        dash.setPathEffect(skia.DashPathEffect.Make([30, 26], -t * 60)); c.drawPath(p, dash)
        # start + finish flags
        chip(c, 'LAUNCH', road_pt(0)[0] - 190, road_pt(0)[1] + 20, 1.0, -4, col=CREAM, size=40)
        for i, (tt, s_) in enumerate(items):
            x_, y_ = road_pt(ms[i + 1]); k = pr(t, tt - 0.3, 0.3)
            if k <= 0: continue
            c.drawLine(x_, y_, x_, y_ - 120 * eo(k), stroke(KINK, 8))
            fl = poly([(x_, y_ - 120), (x_ + 70, y_ - 100), (x_, y_ - 80)]); c.drawPath(fl, paint((YEL, CORAL, SKY, PURP)[i], k)); c.drawPath(fl, stroke(KINK, 5))
            chip(c, s_, x_ + (-210 if x_ > 540 else 210), y_ - 60, k, (-6, 5, -4, 6)[i], col=(YEL, (255, 200, 185), (205, 225, 250), (226, 214, 250))[i], size=44)
        bx, by = road_pt(sp)
        stick(c, 'bottle', bx, by - 70, 150, pr(t, t0 + 0.1, 0.3), t, rot=8 * math.sin(t * 6), amp=3)
    tag(c, 300, 1330, '$100-200K', pr(t, t100 - 0.3, 0.4), t, rot=-6, size=104, col=PURP, txt=CREAM)
    if bars_on:
        cost_bars(c, 140, 460, 800, 680, t, [('$10-20K', 15, t100 + 0.5, (200, 200, 205)), ('$35-75K', 55, t100 + 0.7, YEL), ('$100-200K', 150, t100 + 0.9, PURP)], pr(t, t100 + 0.4, 0.3))


def sc_end(c, t, S):
    t0 = S['t0']; ta = ph('ask how much'); tk = ph('keep going')
    bgp(c, t, SEC['sun'])
    caption(c, 'BEFORE YOU START', LX, 286, pr(t, t0, 0.3), col=YEL, size=36)
    two(c, 'NOT "HOW MUCH TO START?"', 'HOW MUCH TO KEEP GOING?', 480, pr(t, t0 + 0.1, 0.35), pr(t, ta - 0.1, 0.35), 64, 74, c2=CORAL)
    circ(c, 540, 1010, 290, t, pr(t, t0, 0.4), col=YEL)
    stick(c, 'bottle', 580, 1010, 330, pr(t, t0 + 0.2, 0.4), t, rot=6)
    stick(c, 'caps', 300, 1180, 300, pr(t, t0 + 0.5, 0.4), t, rot=-8, amp=6)
    if t > tk: burst(c, 820, 1250, 130, 'RUNWAY', pr(t, tk, 0.35), size=40, col=KINK, txt=YEL, rot=-8)
    if t > END:
        full(c, lambda: c.drawCircle(540, 900, 1400 * eio(pr(t, END, 0.8)), paint(CHAR)))


def with_subs(fn):
    def f(c, t, S):
        c.save(); c.concat(LAY); c.translate(0, 14); fn(c, t, S); c.restore()
        if t < END + 0.2:
            c.save(); c.concat(LAY); timeline(c, t); c.restore()
        if 0.35 < t < END + 0.2: subtitle(c, t, SUBS, y=SUB_Y, hi=YEL)
        brand_badge(c)
    return f


SCENES = [
    dict(k='hook', t0=0.0, fn=with_subs(sc_hook), col=CREAM),
    dict(k='opt1', t0=ph('option one') - 0.2, fn=with_subs(sc_opt1), tin='whip', col=SEC['mint']),
    dict(k='opt2', t0=ph('option two') - 0.2, fn=with_subs(sc_opt2), tin='wipe', col=SEC['butter']),
    dict(k='quote', t0=ph("here's why") - 0.2, fn=with_subs(sc_quote), tin='whip', col=CREAM),
    dict(k='trap', t0=ph('but the real trap') - 0.2, fn=with_subs(sc_trap), tin='zoom', col=SEC['blush']),
    dict(k='runway', t0=ph("that's why") - 0.2, fn=with_subs(sc_runway), tin='whip', col=SEC['sky']),
    dict(k='end', t0=ph("so don't just") - 0.2, fn=with_subs(sc_end), tin='flash', col=CREAM),
]
EP = Episode(D, SCENES, DURATION, END)
EP.shk(ph("that's 30"), 10, 0.3)
EP.shk(ph('stuck in boxes'), 10, 0.3)
EP.shk(ph('100'), 12, 0.35)

if __name__ == '__main__':
    EP.main(sys.argv)
