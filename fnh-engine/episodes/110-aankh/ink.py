"""109 makhana, restyled: thick uneven ink, flat fill, angular faces, long shadows, paper grain, 12 fps."""
import cairo, math, json, random, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 12
TOTAL = 52.0
D = '/home/claude/studio/projects/109-makhana'

def hx(h): h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
# locked palette (8): paper, ink, orange, teal, cream, skin, yellow (accent), red (accent)
PAPER, INK, ORANGE, TEAL, CREAM, SKIN, YEL, RED = map(hx, ('F2E8D5', '1B1612', 'E8743B', '1F5F5B', 'FBF3E4', 'E9B48A', 'F4C543', 'D63C2F'))
def dk(c, k=.72): return tuple(v * k for v in c)

FR = 0   # current 12fps frame index (drives the line boil)

def jit(pts, amp=3.0, seed=0):
    R = random.Random(seed * 1000 + FR)
    return [(x + R.uniform(-amp, amp), y + R.uniform(-amp, amp)) for x, y in pts]

def poly(c, pts):
    c.move_to(*pts[0])
    for p in pts[1:]: c.line_to(*p)
    c.close_path()

def ell(cx, cy, rx, ry, n=28, rot=0):
    out = []
    for i in range(n):
        a = i * 2 * math.pi / n
        x, y = rx * math.cos(a), ry * math.sin(a)
        out.append((cx + x * math.cos(rot) - y * math.sin(rot), cy + x * math.sin(rot) + y * math.cos(rot)))
    return out

def shp(c, pts, fill, seed=1, lw=11, shadow=None, sh=(46, 34), amp=2.6, close=True):
    """flat fill + uneven-width ink outline (+ optional long shadow drawn first)"""
    P = jit(pts, amp, seed)
    if shadow is not None:
        n = 14
        for i in range(n, 0, -1):
            c.save(); c.translate(sh[0] * i / n, sh[1] * i / n); poly(c, P); c.set_source_rgb(*shadow); c.fill(); c.restore()
    if fill is not None and close:
        poly(c, P); c.set_source_rgb(*fill); c.fill()
    # uneven outline: thick pass + offset thinner pass
    for w, (ox, oy) in ((lw, (0, 0)), (lw * .55, (2.5, 2.0))):
        c.save(); c.translate(ox, oy)
        if close: poly(c, P)
        else:
            c.move_to(*P[0]); [c.line_to(*p) for p in P[1:]]
        c.set_source_rgb(*INK); c.set_line_width(w); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); c.restore()

def line(c, pts, lw=9, seed=3, col=INK, amp=2.0):
    P = jit(pts, amp, seed); c.move_to(*P[0]); [c.line_to(*p) for p in P[1:]]
    c.set_source_rgb(*col); c.set_line_width(lw); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()

def dot(c, x, y, r, col=INK):
    c.arc(x, y, r, 0, 6.29); c.set_source_rgb(*col); c.fill()

# ---------- angular face
def face(c, x, y, s, mood='happy', seed=5):
    """sharp angular eyes, slanted brows, polyline mouth"""
    ex = 34 * s
    for sx in (-1, 1):
        cx = x + sx * ex
        if mood == 'shut':
            line(c, [(cx - 14 * s, y), (cx + 14 * s, y + 3 * s)], 7 * s, seed + sx)
        else:
            shp(c, [(cx - 12 * s, y - 14 * s), (cx + 12 * s, y - 10 * s), (cx + 9 * s, y + 13 * s), (cx - 10 * s, y + 10 * s)], INK, seed + sx, 3 * s, amp=1)
            dot(c, cx + 3 * s, y - 4 * s, 4 * s, CREAM)
        if mood in ('sad', 'pain'):
            line(c, [(cx - 18 * s * sx, y - 34 * s), (cx + 16 * s * sx, y - 24 * s)][::sx], 7 * s, seed + 7 + sx)
        elif mood == 'angry':
            line(c, [(cx - 18 * s * sx, y - 24 * s), (cx + 16 * s * sx, y - 34 * s)][::sx], 7 * s, seed + 7 + sx)
        else:
            line(c, [(cx - 16 * s, y - 30 * s), (cx + 14 * s, y - 34 * s)], 6 * s, seed + 9 + sx)
    my = y + 36 * s
    if mood in ('sad', 'pain'):
        line(c, [(x - 22 * s, my + 8 * s), (x - 6 * s, my - 6 * s), (x + 10 * s, my - 4 * s), (x + 24 * s, my + 10 * s)], 7 * s, seed + 11)
    elif mood == 'wow':
        shp(c, [(x - 12 * s, my - 10 * s), (x + 12 * s, my - 8 * s), (x + 9 * s, my + 16 * s), (x - 10 * s, my + 14 * s)], RED, seed + 12, 5 * s, amp=1)
    else:
        shp(c, [(x - 26 * s, my - 6 * s), (x + 26 * s, my - 8 * s), (x + 4 * s, my + 18 * s)], RED, seed + 13, 5 * s, amp=1)

# ---------- props / characters
def makhana(c, x, y, s, mood='happy', seed=21, sh=None, bob=0.0):
    y += bob
    P = [(x + s * (110 + 14 * math.sin(a * 7 + seed)) * math.cos(a), y + s * (98 + 12 * math.sin(a * 5 + 1)) * math.sin(a)) for a in [i * 2 * math.pi / 13 for i in range(13)]]
    shp(c, P, CREAM, seed, 11 * max(s, .5), shadow=sh)
    for (bx, by, r) in ((-58, -48, 15), (52, -58, 12), (62, 44, 14), (-46, 52, 11)):
        shp(c, ell(x + bx * s, y + by * s, r * s, r * .8 * s, 7), SKIN, seed + int(bx), 3, amp=1)
    face(c, x, y - 6 * s, s, mood, seed + 3)

def leg(c, x, y, s, mood='pain', seed=31, sh=None, ache=1.0):
    P = [(-85, -430), (85, -430), (92, -120), (70, 40), (260, 70), (275, 150), (-75, 150), (-88, 40), (-100, -120)]
    shp(c, [(x + px * s, y + py * s) for px, py in P], SKIN, seed, 12 * s + 2, shadow=sh)
    shp(c, [(x + px * s, y + py * s) for px, py in [(-85, -430), (85, -430), (88, -360), (-88, -360)]], TEAL, seed + 1, 9 * s + 2)   # shorts hem
    face(c, x, y - 240 * s, s * 1.05, mood, seed + 2)
    if ache > 0:
        for j, (ax, ay) in enumerate(((-160, -250), (150, -170), (-140, -60))):
            k = ache
            line(c, [(x + (ax - 26 * k) * s, y + (ay - 30) * s), (x + (ax - 4) * s, y + (ay - 8) * s), (x + (ax - 22) * s, y + ay * s), (x + (ax + 6) * s, y + (ay + 26) * s)], 9 * s + 1, seed + 5 + j, RED)

def glass(c, x, y, s, level=1.0, n=0, mood='happy', seed=41, sh=None, warm=0.0):
    P = [(x - 95 * s, y - 170 * s), (x + 95 * s, y - 170 * s), (x + 75 * s, y + 160 * s), (x - 75 * s, y + 160 * s)]
    shp(c, P, CREAM if level > .05 else PAPER, seed, 11 * s + 1, shadow=sh)
    if level < .98:
        top = y + 160 * s - 320 * s * level
        poly(c, [(x - 92 * s, y - 170 * s), (x + 92 * s, y - 170 * s), (x + 90 * s, top), (x - 90 * s, top)]); c.set_source_rgb(*PAPER); c.fill()
        line(c, [(x - 90 * s, top), (x + 90 * s, top)], 6 * s, seed + 2)
        shp(c, P, None, seed, 11 * s + 1)
    for j in range(n):
        a = j * 2.3; mx = x + 48 * math.cos(a) * s * (1 - .25 * (j % 2)); my = y - 120 * s + (j % 4) * 26 * s
        shp(c, ell(mx, my, 22 * s, 19 * s, 8), CREAM, seed + 10 + j, 4 * s + 1, amp=1.2)
    face(c, x, y + 50 * s, s * .9, mood, seed + 4)
    if warm > 0:
        for j in range(3):
            wx = x + (j - 1) * 46 * s
            line(c, [(wx, y - 200 * s), (wx + 16 * s, y - 240 * s), (wx - 10 * s, y - 280 * s), (wx + 8 * s, y - 320 * s)], 7 * s, seed + 20 + j)

def bone(c, x, y, s, mood='sad', seed=51, sh=None, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot)
    P = [(-150, -30), (150, -30), (150, 30), (-150, 30)]
    for ex in (-150, 150):
        for ey in (-36, 36): shp(c, [(px * s, py * s) for px, py in ell(ex, ey, 42, 42, 9)], CREAM, seed + ex + ey, 10 * s, shadow=sh)
    shp(c, [(px * s, py * s) for px, py in P], CREAM, seed, 10 * s, shadow=sh)
    for ex in (-150, 150):
        for ey in (-36, 36): poly(c, jit([(px * s, py * s) for px, py in ell(ex, ey, 36, 36, 9)], 1, seed)); c.set_source_rgb(*CREAM); c.fill()
    poly(c, [(-150 * s, -26 * s), (150 * s, -26 * s), (150 * s, 26 * s), (-150 * s, 26 * s)]); c.set_source_rgb(*CREAM); c.fill()
    face(c, 0, -4 * s, s * .6, mood, seed + 3)
    c.restore()

def muscle(c, x, y, s, knot=1.0, mood='pain', seed=61, sh=None):
    P = [(x - 200 * s, y), (x - 90 * s, y - (95 - 25 * knot) * s), (x, y - (110 + 30 * knot) * s), (x + 90 * s, y - (95 - 25 * knot) * s), (x + 200 * s, y),
         (x + 90 * s, y + 95 * s), (x, y + (110 + 30 * knot) * s), (x - 90 * s, y + 95 * s)]
    shp(c, P, RED, seed, 11 * s, shadow=sh)
    for j in range(-2, 3):
        yy = y + j * 30 * s
        if knot > .3:
            line(c, [(x - 150 * s, yy), (x - 40 * s, yy + 30 * knot * s * (-1) ** j), (x + 40 * s, yy - 30 * knot * s * (-1) ** j), (x + 150 * s, yy)], 5 * s, seed + j, dk(RED, .6))
        else:
            line(c, [(x - 150 * s, yy), (x + 150 * s, yy)], 5 * s, seed + j, dk(RED, .6))
    face(c, x, y - 10 * s, s * .8, mood, seed + 9)

def plate(c, x, y, s, seed=71, sh=None):
    shp(c, ell(x, y, 170 * s, 50 * s, 18), CREAM, seed, 10 * s, shadow=sh)
    shp(c, ell(x, y, 110 * s, 30 * s, 14), PAPER, seed + 1, 6 * s)

def stairs(c, x, y, s, seed=81, sh=None):
    for j in range(5):
        shp(c, [(x - 300 * s + j * 120 * s, y - j * 100 * s), (x + 300 * s, y - j * 100 * s), (x + 300 * s, y - j * 100 * s + 100 * s), (x - 300 * s + j * 120 * s, y - j * 100 * s + 100 * s)], CREAM, seed + j, 9 * s, shadow=sh if j == 0 else None)

def knee(c, x, y, s, pain=1.0, seed=91, sh=None):
    shp(c, [(x - 55 * s, y - 360 * s), (x + 55 * s, y - 360 * s), (x + 60 * s, y - 40 * s), (x + 95 * s, y - 10 * s), (x - 95 * s, y - 10 * s), (x - 60 * s, y - 40 * s)], CREAM, seed, 10 * s, shadow=sh)
    shp(c, [(x - 95 * s, y + 30 * s), (x + 95 * s, y + 30 * s), (x + 60 * s, y + 60 * s), (x + 55 * s, y + 380 * s), (x - 55 * s, y + 380 * s), (x - 60 * s, y + 60 * s)], CREAM, seed + 1, 10 * s, shadow=sh)
    if pain > 0:
        for j in range(5):
            a = -math.pi + j * math.pi / 4
            line(c, [(x + 120 * s * math.cos(a), y + 10 * s + 120 * s * math.sin(a) * .6), (x + (170 + 20 * pain) * s * math.cos(a), y + 10 * s + (170 + 20 * pain) * s * math.sin(a) * .6)], 9 * s, seed + 5 + j, RED)

def sun(c, x, y, r, seed=101):
    for j in range(12):
        a = j * math.pi / 6 + FR * .04
        shp(c, [(x + (r + 20) * math.cos(a - .12), y + (r + 20) * math.sin(a - .12)), (x + (r + 75) * math.cos(a), y + (r + 75) * math.sin(a)), (x + (r + 20) * math.cos(a + .12), y + (r + 20) * math.sin(a + .12))], YEL, seed + j, 6, amp=1.2)
    shp(c, ell(x, y, r, r, 14), YEL, seed, 10)

def moon(c, x, y, r, seed=111, bg=TEAL):
    shp(c, ell(x, y, r, r, 16), YEL, seed, 9)
    poly(c, ell(x + r * .45, y - r * .25, r * .85, r * .85, 16)); c.set_source_rgb(*bg); c.fill()

def star(c, x, y, r, seed=121):
    P = [(x + (r if i % 2 == 0 else r * .4) * math.cos(i * math.pi / 5 - math.pi / 2), y + (r if i % 2 == 0 else r * .4) * math.sin(i * math.pi / 5 - math.pi / 2)) for i in range(10)]
    shp(c, P, YEL, seed, 5, amp=1)

def almond(c, x, y, s, rot=0, seed=131, mood='happy'):
    P = [(0, -110), (55, -40), (62, 40), (0, 110), (-62, 40), (-55, -40)]
    c.save(); c.translate(x, y); c.rotate(rot)
    shp(c, [(px * s, py * s) for px, py in P], ORANGE, seed, 9 * s + 1)
    face(c, 0, 0, s * .6, mood, seed + 2); c.restore()

def walnut(c, x, y, s, seed=141, mood='happy'):
    P = [(x + s * (95 + 16 * math.sin(a * 9 + seed)) * math.cos(a), y + s * (85 + 14 * math.sin(a * 7)) * math.sin(a)) for a in [i * 2 * math.pi / 16 for i in range(16)]]
    shp(c, P, SKIN, seed, 10 * s)
    line(c, [(x, y - 85 * s), (x + 10 * s, y), (x, y + 85 * s)], 6 * s, seed + 1)
    face(c, x, y, s * .65, mood, seed + 3)

def spoon(c, x, y, s, seeds=True, seed=151):
    shp(c, [(x - 10 * s, y), (x + 10 * s, y), (x + 8 * s, y + 260 * s), (x - 8 * s, y + 260 * s)], CREAM, seed, 7 * s)
    shp(c, ell(x, y - 50 * s, 70 * s, 85 * s, 14), CREAM, seed + 1, 9 * s)
    if seeds:
        for j in range(9): shp(c, ell(x + (-40 + (j % 3) * 38) * s, y + (-80 + (j // 3) * 30) * s, 14 * s, 8 * s, 8, rot=j), ORANGE, seed + 5 + j, 3, amp=.8)

def calendar(c, x, y, s, flip=0.0, seed=161, sh=None):
    shp(c, [(x - 200 * s, y - 220 * s), (x + 200 * s, y - 220 * s), (x + 200 * s, y + 220 * s), (x - 200 * s, y + 220 * s)], CREAM, seed, 11 * s, shadow=sh)
    shp(c, [(x - 200 * s, y - 220 * s), (x + 200 * s, y - 220 * s), (x + 200 * s, y - 120 * s), (x - 200 * s, y - 120 * s)], RED, seed + 1, 10 * s)
    for r in range(3):
        for k in range(4):
            cx, cy = x + (-135 + k * 90) * s, y + (-50 + r * 95) * s
            shp(c, [(cx - 30 * s, cy - 30 * s), (cx + 30 * s, cy - 30 * s), (cx + 30 * s, cy + 30 * s), (cx - 30 * s, cy + 30 * s)], PAPER, seed + 10 + r * 4 + k, 5 * s, amp=1)
            if r * 4 + k < int(12 * flip): line(c, [(cx - 18 * s, cy), (cx - 4 * s, cy + 16 * s), (cx + 22 * s, cy - 18 * s)], 7 * s, seed + 40 + r * 4 + k, TEAL)

# ---------- shots: (start, fn(c, t, dur), bg)
def push(c, t, d, a=1.0, b=1.12, cx=W / 2, cy=1050):
    k = a + (b - a) * min(t / d, 1); c.translate(cx, cy); c.scale(k, k); c.translate(-cx, -cy)

def pan(c, t, d, dx=-80):
    c.translate(dx * (t / d - .5), 0)

def S1(c, t, d):   # close-up on the leg's pained face
    push(c, t, d, 1.0, 1.15, W / 2, 900)
    leg(c, 540, 1700, 2.3, 'pain', sh=dk(ORANGE))
def S2(c, t, d):   # makhana dives into milk
    push(c, t, d, 1.05, 1.0)
    glass(c, 540, 1250, 1.6, 1.0, n=int(min(t / d, 1) * 4), sh=dk(TEAL))
    yy = 560 + 520 * min(t / (d * .8), 1)
    if t < d * .8: makhana(c, 540, yy, .7, 'wow', sh=None)
def S3(c, t, d):   # evening, heavy calf with weights
    pan(c, t, d, 60)
    sun(c, 850, 760, 70)
    leg(c, 420, 1540, 1.2, 'sad', sh=dk(ORANGE))
    for j in range(2):
        shp(c, [(640 + j * 40, 1060 + j * 120), (860 + j * 40, 1060 + j * 120), (840 + j * 40, 1160 + j * 120), (660 + j * 40, 1160 + j * 120)], INK, 300 + j, 6)
def S4(c, t, d):   # stairs + knee
    stairs(c, 560, 1440, 1.1, sh=dk(PAPER))
    knee(c, 760, 930, .85, pain=.6 + .4 * abs(math.sin(FR * .9)), sh=dk(PAPER))
def S5(c, t, d):   # hungry bone, empty plate
    push(c, t, d, 1.0, 1.1)
    bone(c, 540, 960, 1.4, 'sad', sh=dk(TEAL))
    plate(c, 540, 1300, 1.4, sh=dk(TEAL))
def S6(c, t, d):   # hungry knotted muscle
    muscle(c, 540, 1050, 1.6, knot=1.0, mood='pain', sh=dk(ORANGE))
def S7(c, t, d):   # makhana reveal, push in
    push(c, t, d, .9, 1.2)
    k = min(t / .5, 1)
    makhana(c, 540, 1050, 2.3 * (.6 + .4 * k), 'happy', sh=dk(TEAL))
    for j, (sx, sy) in enumerate(((220, 700), (880, 760), (190, 1360), (900, 1400))): star(c, sx, sy, 34, 400 + j)
def S8(c, t, d):   # calcium + phosphorus -> bone gets fed
    makhana(c, 300, 1130, 1.1, 'happy', sh=dk(PAPER))
    k = min(t / d, 1)
    for j in range(3):
        px = 400 + (740 - 400) * min(max(k * 1.6 - j * .25, 0), 1)
        shp(c, ell(px, 1050 + j * 40, 20, 20, 8), YEL, 500 + j, 5, amp=1)
    bone(c, 780, 1000, 1.0, 'happy' if k > .5 else 'sad', sh=dk(PAPER), rot=-.3)
def S9(c, t, d):   # magnesium loosens the knot
    k = min(t / (d * .8), 1)
    muscle(c, 600, 1050, 1.3, knot=1 - k, mood='happy' if k > .7 else 'pain', sh=dk(TEAL))
    makhana(c, 250, 1420, .75, 'happy')
def S10(c, t, d):  # close-up: cramp gone
    push(c, t, d, 1.1, 1.0, W / 2, 900)
    leg(c, 540, 1700, 2.3, 'happy', sh=dk(ORANGE), ache=0)
def S11(c, t, d):  # protein repairs: makhana with a bandage patch
    muscle(c, 640, 1050, 1.2, knot=.2, mood='happy', sh=dk(PAPER))
    makhana(c, 250, 1300, .8, 'happy')
    k = min(t / (d * .6), 1)
    shp(c, [(560, 1000 - 200 * (1 - k)), (720, 990 - 200 * (1 - k)), (725, 1060 - 200 * (1 - k)), (565, 1070 - 200 * (1 - k))], YEL, 600, 7)
def S12(c, t, d):  # night, warm milk glass
    moon(c, 820, 720, 80, bg=TEAL); [star(c, 180 + j * 140, 640 + (j % 2) * 90, 22, 700 + j) for j in range(4)]
    glass(c, 540, 1250, 1.5, 1.0, n=0, sh=dk(TEAL), warm=1.0)
def S13(c, t, d):  # makhana drop in, count 10-15
    moon(c, 860, 700, 60, bg=TEAL)
    n = int(min(t / (d * .85), 1) * 12)
    glass(c, 540, 1250, 1.5, 1.0, n=n, mood='wow', sh=dk(TEAL))
    if n < 12: makhana(c, 540 + 60 * math.sin(FR), 600 + 300 * ((t * 3) % 1), .35, 'happy')
def S14(c, t, d):  # morning, chew
    sun(c, 840, 760, 80)
    makhana(c, 540, 1150, 1.6, 'shut' if (FR // 3) % 2 else 'happy', sh=dk(ORANGE), bob=8 * math.sin(FR * 1.5))
def S15(c, t, d):  # drink the milk
    sun(c, 840, 760, 60)
    glass(c, 540, 1230, 1.5, level=1 - min(t / d, 1), n=0, mood='happy', sh=dk(ORANGE))
def S16(c, t, d):  # strength: makhana flexing (lifts a dumbbell)
    push(c, t, d, 1.0, 1.1)
    makhana(c, 540, 1150, 1.4, 'angry', sh=dk(TEAL))
    yy = 820 - 40 * abs(math.sin(FR * .7))
    shp(c, [(380, yy), (700, yy), (700, yy + 26), (380, yy + 26)], INK, 800, 5)
    for bx in (360, 720): shp(c, [(bx - 30, yy - 50), (bx + 30, yy - 50), (bx + 30, yy + 76), (bx - 30, yy + 76)], RED, 810 + bx, 7)
def S17(c, t, d):  # 3 almonds, 2 walnuts
    for j in range(3):
        if t > j * .25: almond(c, 250 + j * 290, 950 + (j % 2) * 70, 1.4, rot=-.3 + .3 * j, seed=900 + j)
    for j in range(2):
        if t > .9 + j * .3: walnut(c, 360 + j * 360, 1280, 1.35, seed=950 + j)
def S18(c, t, d):  # spoon of flax
    push(c, t, d, 1.0, 1.15)
    spoon(c, 540, 1000, 2.0)
def S19(c, t, d):  # not magic: weeks on the calendar
    calendar(c, 540, 1050, 1.5, flip=min(t / d, 1), sh=dk(ORANGE))
def S20(c, t, d):  # 15 min sun -> vitamin D -> bone
    sun(c, 300, 760, 110)
    bone(c, 680, 1250, 1.0, 'happy', sh=dk(PAPER), rot=-.2)
    for j in range(4):
        ph = ((t * 1.2) + j / 4) % 1
        x0, y0 = 360 + (640 - 360) * ph, 820 + (1200 - 820) * ph
        line(c, [(x0, y0), (x0 + 40, y0 + 52)], 10, 1000 + j, YEL)
def S21(c, t, d):  # payoff: happy leg + makhana
    pan(c, t, d, -70)
    leg(c, 400, 1560, 1.15, 'happy', sh=dk(TEAL), ache=0)
    makhana(c, 800, 1150, 1.0, 'happy', sh=dk(TEAL), bob=10 * math.sin(FR * .8))

SHOTS = [(0.0, S1, ORANGE), (1.7, S2, TEAL), (3.3, S3, ORANGE), (5.4, S4, PAPER), (7.9, S5, TEAL), (9.8, S6, ORANGE),
         (11.6, S7, TEAL), (14.3, S8, PAPER), (16.8, S9, TEAL), (19.65, S10, ORANGE), (20.55, S11, PAPER),
         (23.9, S12, TEAL), (26.0, S13, TEAL), (29.0, S14, ORANGE), (31.1, S15, ORANGE), (32.5, S16, TEAL),
         (33.95, S17, PAPER), (36.4, S18, ORANGE), (38.85, S19, ORANGE), (41.7, S20, PAPER), (47.05, S21, TEAL)]

# ---------- paper grain + subtitles (PIL)
rng = np.random.default_rng(7)
GRAIN = (rng.normal(0, 1, (H // 2, W // 2)) * 9).astype(np.float32)
GRAIN = np.kron(GRAIN, np.ones((2, 2), np.float32))[..., None]
SUBS = json.load(open(f'{D}/subs.json'))
FNT = ImageFont.truetype('/home/claude/studio/fonts/doc/nsd-900.ttf', 70, layout_engine=ImageFont.Layout.RAQM)
SUBCOL = (0xF4, 0xC5, 0x43)

def sub_at(T):
    for g in SUBS:
        if g['s'] <= T < g['e'] + .05: return ' '.join(g['w'])
    return None

def frame(i):
    global FR
    FR = i; T = i / FPS
    k = max(j for j, s in enumerate(SHOTS) if s[0] <= T)
    t0, fn, bgc = SHOTS[k]; d = (SHOTS[k + 1][0] if k + 1 < len(SHOTS) else TOTAL) - t0
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
    c.set_source_rgb(*bgc); c.paint()
    c.save(); fn(c, T - t0, d); c.restore()
    a = np.ndarray((H, W, 4), np.uint8, surf.get_data())[..., [2, 1, 0]].astype(np.float32)
    a = np.clip(a + GRAIN, 0, 255).astype(np.uint8)
    im = Image.fromarray(a)
    s = sub_at(T)
    if s:
        dr = ImageDraw.Draw(im); bb = dr.textbbox((0, 0), s, font=FNT, stroke_width=9)
        dr.text(((W - (bb[2] - bb[0])) / 2 - bb[0], 1470), s, font=FNT, fill=SUBCOL, stroke_width=9, stroke_fill=(27, 22, 18))
    return im

if __name__ == '__main__':
    if sys.argv[1] == 'stills':
        for ts in sys.argv[2].split(','):
            frame(int(float(ts) * FPS)).save(f'/tmp/ink_{float(ts):.1f}.png')
    else:
        out = sys.argv[2]; n = int(TOTAL * FPS)
        p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                              '-vf', 'fps=30', '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
        for i in range(n): p.stdin.write(frame(i).tobytes())
        p.stdin.close(); p.wait()
