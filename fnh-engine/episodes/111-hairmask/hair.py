"""111 hair mask — girl-in-one-room continuity style. Dressing table + mirror; herbs come out of tins as characters."""
import sys, math, subprocess
sys.path.insert(0, '/home/claude/studio/projects/110-aankh'); sys.path.insert(0, '/home/claude/studio/projects/109-makhana/style2')
import ink, eye as E, room as Rm, girl as G
from ink import shp, line, dot, ell, poly, star, sun, moon, calendar, dk, W, H, PAPER, INK, ORANGE, TEAL, CREAM, SKIN, YEL, RED, GRAIN
from ink2 import card, ease, cl, P_, Y_, C_
from eye import clock, tree, bed
import cairo, numpy as np
from PIL import Image, ImageDraw, ImageFont

FPS, TOTAL = 24, 58.5
D = '/home/claude/studio/projects/111-hairmask'
STARTS = [0.0, 4.3, 6.85, 9.7, 12.95, 17.6, 24.95, 29.45, 32.45, 35.9, 37.85, 40.05, 42.9, 46.15, 48.65, 51.95, 54.5]
def lerp(a, b, k): return a + (b - a) * k
def mixc(c1, c2, k): return tuple(lerp(a, b, k) for a, b in zip(c1, c2))
def sw(a=1.0, sp=1.0, ph=0.0): return a * math.sin(E.TT * sp * 2 * math.pi + ph)
GREEN = (0.36, 0.58, 0.25); BLUE = (0.45, 0.72, 0.88); STEEL = (0.75, 0.78, 0.82)
FLOOR = 1750; HOME_X = 540; SIT_X = 700
TAB_Y = 1560   # dressing table top
TINS = [(820, 'आं', GREEN), (930, 'भृं', dk(GREEN, .75)), (1040, 'गु', RED)]
BOWL = (1150, 1525)

# ---------- herb characters
def amla(c, x, y, s, mood='happy', seed=901):
    P = ell(x, y, 95 * s, 88 * s, 22)
    shp(c, P, (0.72, 0.84, 0.45), seed, 9 * s + 1)
    for j in range(-2, 3): line(c, [(x + j * 32 * s, y - 80 * s), (x + j * 40 * s, y), (x + j * 32 * s, y + 80 * s)], 3 * s + 1, seed + j, dk((0.72, 0.84, 0.45), .7), amp=.4)
    shp(c, [(x - 6 * s, y - 88 * s), (x + 6 * s, y - 88 * s), (x + 10 * s, y - 120 * s), (x - 2 * s, y - 118 * s)], dk(GREEN, .7), seed + 9, 4 * s, amp=.3)
    ink.face(c, x, y, s * .8, mood, seed + 3)
def bhring(c, x, y, s, mood='happy', seed=921):
    P = []
    for i in range(24):
        a = i * 2 * math.pi / 24; r = (1 + .08 * (i % 2))
        P.append((x + 70 * s * r * math.cos(a), y + 140 * s * r * math.sin(a)))
    shp(c, P, (0.4, 0.66, 0.32), seed, 9 * s + 1)
    line(c, [(x, y - 140 * s), (x, y + 170 * s)], 5 * s, seed + 1, dk(GREEN, .6), amp=.4)
    for j in range(5): dot(c, x + 60 * s, y - 150 * s + j * 6 * s, 8 * s, CREAM)
    ink.face(c, x, y - 10 * s, s * .75, mood, seed + 3)
def gudhal(c, x, y, s, mood='happy', seed=941):
    rot = .2 * math.sin(E.TT * .7)
    for j in range(5):
        a = rot + j * 2 * math.pi / 5
        px, py = x + 70 * s * math.cos(a), y + 70 * s * math.sin(a)
        shp(c, ell(px, py, 68 * s, 48 * s, 14, rot=a), (0.85, 0.2, 0.25), seed + j, 7 * s + 1)
    shp(c, ell(x, y, 46 * s, 46 * s, 14), YEL, seed + 7, 7 * s)
    line(c, [(x + 20 * s, y - 20 * s), (x + 90 * s, y - 110 * s)], 6 * s, seed + 8, YEL, amp=.4)
    ink.face(c, x, y, s * .55, mood, seed + 3)
HERBS = [amla, bhring, gudhal]

def tin(c, x, y, s, col, txt, seed, open_=0.0):
    shp(c, [(x - 42 * s, y - 90 * s), (x + 42 * s, y - 90 * s), (x + 42 * s, y), (x - 42 * s, y)], STEEL, seed, 7 * s)
    shp(c, [(x - 42 * s, y - 60 * s), (x + 42 * s, y - 60 * s), (x + 42 * s, y - 30 * s), (x - 42 * s, y - 30 * s)], col, seed + 1, 5 * s)
    c.save(); c.translate(x - 42 * s, y - 90 * s); c.rotate(-1.2 * open_)
    shp(c, [(0, -14 * s), (88 * s, -14 * s), (88 * s, 0), (0, 0)], dk(STEEL, .85), seed + 2, 6 * s); c.restore()

def bowl(c, x, y, s, fill=0.0, paste=0.0, lid=0.0, seed=961, steel=False):
    body = [(x - 95 * s, y - 70 * s), (x + 95 * s, y - 70 * s), (x + 65 * s, y), (x - 65 * s, y)]
    if fill > 0:
        top = y - 70 * s * fill
        poly(c, [(x - 65 * s - 30 * s * fill, top), (x + 65 * s + 30 * s * fill, top), (x + 65 * s, y), (x - 65 * s, y)])
        c.set_source_rgb(*mixc((0.55, 0.42, 0.25), GREEN, paste)); c.fill()
    poly(c, body); c.set_source_rgba(*(STEEL if steel else (0.8, 0.92, 0.97)), 1 if steel else .45); c.fill()
    shp(c, body, None, seed, 7 * s)
    if lid > 0:
        ly = y - 70 * s - 160 * s * (1 - lid)
        shp(c, [(x - 105 * s, ly), (x + 105 * s, ly), (x + 90 * s, ly - 22 * s), (x - 90 * s, ly - 22 * s)], CREAM, seed + 3, 6 * s)

def shampoo(c, x, y, s, seed=971):
    shp(c, [(x - 40 * s, y - 150 * s), (x + 40 * s, y - 150 * s), (x + 45 * s, y), (x - 45 * s, y)], (0.55, 0.75, 0.95), seed, 7 * s)
    shp(c, [(x - 18 * s, y - 190 * s), (x + 18 * s, y - 190 * s), (x + 18 * s, y - 150 * s), (x - 18 * s, y - 150 * s)], RED, seed + 1, 5 * s)
    for j in range(3): dot(c, x - 15 * s + j * 15 * s, y - 80 * s, 7 * s, CREAM)

def kettle(c, x, y, s, seed=981):
    shp(c, ell(x, y - 70 * s, 85 * s, 70 * s, 16), RED, seed, 7 * s)
    shp(c, [(x + 70 * s, y - 90 * s), (x + 140 * s, y - 140 * s), (x + 145 * s, y - 120 * s), (x + 80 * s, y - 60 * s)], RED, seed + 1, 6 * s)
    for j in range(3):
        ph = (E.TT * .6 + j / 3) % 1
        line(c, [(x + 140 * s + j * 18 * s, y - 160 * s - 90 * ph * s), (x + 155 * s + j * 18 * s, y - 190 * s - 90 * ph * s), (x + 140 * s + j * 18 * s, y - 220 * s - 90 * ph * s)], 6 * s, seed + 5 + j, PAPER, amp=.4)

def bigx(c, x, y, r, k, seed):
    if k <= 0: return
    d = r * k
    line(c, [(x - d, y - d), (x + d, y + d)], 16, seed, RED, amp=.8); line(c, [(x + d, y - d), (x - d, y + d)], 16, seed + 1, RED, amp=.8)

def tclock(c, x, y, s, speed=1.0, seed=991):
    shp(c, ell(x, y, 55 * s, 55 * s, 16), CREAM, seed, 7 * s)
    a = E.TT * speed * 3; line(c, [(x, y), (x + 40 * s * math.cos(a), y + 40 * s * math.sin(a))], 6 * s, seed + 1, amp=.3)
    line(c, [(x, y), (x + 26 * s * math.cos(a / 12), y + 26 * s * math.sin(a / 12))], 8 * s, seed + 2, amp=.3)
    line(c, [(x - 30 * s, y + 55 * s), (x - 40 * s, y + 75 * s)], 6 * s, seed + 3, amp=.3); line(c, [(x + 30 * s, y + 55 * s), (x + 40 * s, y + 75 * s)], 6 * s, seed + 4, amp=.3)

# ---------- room
def room(c, T, k, t):
    poly(c, [(-900, -900), (2000, -900), (2000, FLOOR), (-900, FLOOR)]); c.set_source_rgb(*PAPER); c.fill()
    for j in range(-6, 16):
        x = j * 130; poly(c, [(x, -900), (x + 40, -900), (x + 40, FLOOR), (x, FLOOR)]); c.set_source_rgba(*dk(PAPER, .9), .35); c.fill()
    poly(c, [(-900, FLOOR), (2000, FLOOR), (2000, 3200), (-900, 3200)]); c.set_source_rgb(*dk((0.86, 0.55, 0.62), 1.0)); c.fill()
    line(c, [(-900, FLOOR), (2000, FLOOR)], 10, 1, amp=1)
    wx, wy, ww, wh = 60, 380, 420, 460
    poly(c, [(wx, wy), (wx + ww, wy), (wx + ww, wy + wh), (wx, wy + wh)]); c.set_source_rgb(0.55, 0.78, 0.86); c.fill()
    c.save(); poly(c, [(wx, wy), (wx + ww, wy), (wx + ww, wy + wh), (wx, wy + wh)]); c.clip()
    sun(c, wx + 310, wy + 120, 45); tree(c, wx + 140, wy + 360, .7); c.restore()
    shp(c, [(wx, wy), (wx + ww, wy), (wx + ww, wy + wh), (wx, wy + wh)], None, 2, 14)
    line(c, [(wx + ww / 2, wy), (wx + ww / 2, wy + wh)], 9, 3); line(c, [(wx, wy + wh / 2), (wx + ww, wy + wh / 2)], 9, 4)
    clock(c, 640, 330, 75, speed=1.0)
    calendar(c, 930, 560, .5, flip=ease((t - .4) / 2.2) if k == 15 else (1.0 if k == 16 else .2))
    bed(c, 300, 1690, 1.0)
    # dressing table + mirror
    shp(c, [(760, TAB_Y), (1300, TAB_Y), (1300, TAB_Y + 40), (760, TAB_Y + 40)], (0.62, 0.36, 0.42), 10, 9)
    for lx in (790, 1270): shp(c, [(lx - 12, TAB_Y + 40), (lx + 12, TAB_Y + 40), (lx + 12, FLOOR), (lx - 12, FLOOR)], (0.55, 0.3, 0.36), 11 + lx, 7)
    shp(c, ell(1030, 1230, 160, 200, 22), (0.62, 0.36, 0.42), 12, 10)
    shp(c, ell(1030, 1230, 135, 175, 22), (0.8, 0.9, 0.95), 13, 7)
    line(c, [(950, 1150), (1000, 1100)], 8, 14, CREAM, amp=.4); line(c, [(965, 1185), (1035, 1115)], 6, 15, CREAM, amp=.4)
    # chair
    shp(c, [(640, 1520), (760, 1520), (760, 1555), (640, 1555)], (0.55, 0.3, 0.36), 140, 7)
    for lx in (650, 750): shp(c, [(lx - 8, 1555), (lx + 8, 1555), (lx + 8, FLOOR), (lx - 8, FLOOR)], (0.5, 0.28, 0.33), 141 + lx, 5)
    shp(c, [(625, 1290), (650, 1290), (650, 1555), (625, 1555)], (0.55, 0.3, 0.36), 143, 6)
    # shampoo bottle: visible until the herbs take over
    sa = 1.0 if k < 3 else (1 - ease((t - .2) / .8) if k == 3 else 0)
    if sa > 0.01:
        c.push_group(); shampoo(c, 1240, TAB_Y, .6); c.pop_group_to_source(); c.paint_with_alpha(sa)
    # three tins (always there), lids open from shot 3/4
    for j, (tx, txt, col) in enumerate(TINS):
        op = ease((t - .5 - .3 * j) / .5) if k == 3 else (1.0 if k > 3 else 0)
        tin(c, tx, TAB_Y, .8, col, txt, 200 + j, op)
    # glass bowl (always there from shot 7)
    if k >= 7:
        fill = ease((t - .2) / 2.0) if k == 7 else 1.0
        paste = ease((t - .2) / 2.5) if k == 8 else (1.0 if k > 8 else 0)
        lid = ease((t - .2) / .7) if k == 9 else 0
        bowl(c, BOWL[0], BOWL[1], .75, fill * (0 if k > 10 else 1), paste, lid)
        if k == 9: tclock(c, BOWL[0] - 220, TAB_Y - 110, .7, speed=4.0)
    # comb lying on the table late in the story
    if k >= 16 or k == 0:
        shp(c, [(860, TAB_Y - 18), (1000, TAB_Y - 18), (1000, TAB_Y - 2), (860, TAB_Y - 2)], YEL, 230, 5)

def herbs(c, T, k, t):
    """herbs hop out of their tins and stay floating above the table from their shot on"""
    for j, (tx, txt, col) in enumerate(TINS):
        start = 4 + j
        if k < start: continue
        u = ease((t - .2) / .8) if k == start else 1.0
        if k >= 7:   # they dive into the bowl during mixing, then stay small beside it
            m = ease((t - .2 - .5 * j) / .8) if k == 7 else 1.0
            hx, hy = lerp(tx, BOWL[0] - 60 + j * 60, m), lerp(TAB_Y - 300, TAB_Y - 160, m)
            sc = lerp(.55, .25, m)
            if k > 8: continue
        else:
            hx, hy = tx, lerp(TAB_Y - 80, TAB_Y - 300, u) + sw(10, .4, j)
            sc = lerp(.2, .55, u)
        HERBS[j](c, hx, hy, sc, 'happy', 901 + 20 * j)

# ---------- camera + girl states
#        cam (x, y, z)            girl (x, pose, face, hold)
KEYS = [((580, 1230, 1.1), (HOME_X, 'stand', 1, None)),     # 0 hook
        ((860, 1380, 1.1), (SIT_X, 'sit', 1, 'comb')),      # 1 comb clump
        ((860, 1380, 1.2), (SIT_X, 'sit', 1, 'comb')),      # 2 dry, snapping
        ((950, 1420, 1.05), (SIT_X, 'sit', 1, None)),       # 3 shampoo out, tins open
        ((900, 1420, 1.25), (SIT_X, 'sit', 1, None)),       # 4 amla
        ((960, 1420, 1.25), (SIT_X, 'sit', 1, None)),       # 5 bhringraj
        ((1010, 1420, 1.25), (SIT_X, 'sit', 1, None)),      # 6 gudhal
        ((1060, 1460, 1.3), (SIT_X, 'sit', 1, None)),       # 7 into the bowl
        ((1100, 1470, 1.4), (SIT_X, 'sit', 1, None)),       # 8 warm water, paste
        ((1050, 1460, 1.3), (SIT_X, 'sit', 1, None)),       # 9 cover, half hour
        ((580, 1220, 1.15), (HOME_X, 'stand', 1, 'head')),  # 10 apply roots to tips
        ((580, 1220, 1.15), (HOME_X, 'stand', 1, None)),    # 11 wash plain water
        ((960, 1300, 1.0), (SIT_X, 'sit', 1, None)),        # 12 no shampoo, no hot water
        ((960, 1300, 1.0), (SIT_X, 'sit', 1, None)),        # 13 no steel bowl
        ((580, 1180, 1.3), (HOME_X, 'stand', 1, 'ear')),    # 14 patch test
        ((880, 760, 1.05), (HOME_X + 200, 'stand', 1, None)),  # 15 weeks on the calendar
        ((880, 1370, 1.05), (SIT_X, 'sit', 1, 'comb'))]     # 16 mirror shine
MOVE = 1.3

def state(T):
    k = max(j for j, s in enumerate(STARTS) if s <= T)
    u = ease((T - STARTS[k]) / MOVE) if k > 0 else 1.0
    a = KEYS[k - 1] if k > 0 else KEYS[0]; b = KEYS[k]
    cam = tuple(lerp(p, q, u) for p, q in zip(a[0], b[0]))
    cam = (cam[0] + 10 * math.sin(T * .3), cam[1], cam[2] * (1 + .025 * min((T - STARTS[k]) / 4, 1)))
    return k, u, cam, a[1], b[1]

def hair_state(k, t):
    if k == 10: return 'green', ease((t - .4) / 1.6)
    if k == 11: return 'green', 1 - ease((t - .6) / 1.4)
    if k == 16: return 'shine', ease((t - .3) / 1.0)
    if k in (0, 1, 2): return 'dry', 1.0
    return 'plain', 0

def head_pos(gx, pose):
    s = .9 if pose == 'stand' else .85
    return gx, FLOOR + (230 * s if pose == 'sit' else 0) - 690 * s, s

def draw_girl(c, g, k, t, walk=0.0, x=None):
    gx, pose, face, hold = g
    gx = gx if x is None else x
    kind, amt = hair_state(k, t)
    G.HAIR = mixc(dk(INK, 1.4), GREEN, amt) if kind == 'green' else dk(INK, 1.4)
    mood = {0: 'worried', 1: 'sad', 2: 'pain', 4: 'happy', 10: 'happy', 12: 'worried', 13: 'worried', 15: 'happy', 16: 'happy'}.get(k, 'happy')
    hk = ease((t - .3) / .8) if hold in ('comb', 'ear', 'head') else 0
    G.girl(c, gx, FLOOR, .9 if pose == 'stand' else .85, pose, face, mood, closed=(k == 11 and t < 2.0), look={3: .6, 4: .7, 5: .7, 6: .7, 7: .8, 8: .8, 9: .8, 12: .6, 13: .6, 15: .6}.get(k, .3),
           hold=hold, step=walk, hand_to_eye=hk, tilt={15: -.12}.get(k, 0))
    hx, hy, s = head_pos(gx, pose)
    if kind == 'dry':        # frizz strands sticking out
        for j in range(7):
            a = -math.pi * (.15 + .7 * j / 6); r = 120 * s
            bx, by = hx + r * math.cos(a), hy - 30 * s + r * math.sin(a) * .9
            line(c, [(bx, by), (bx + 18 * math.cos(a) * s + 6 * math.sin(E.TT * 3 + j), by + 26 * math.sin(a) * s), (bx + 32 * math.cos(a) * s, by + 40 * math.sin(a) * s)], 4, 300 + j, dk(INK, 1.4), amp=.6)
    if kind == 'shine' and amt > 0:
        for j in range(3):
            a = -math.pi * (.3 + .2 * j)
            c.arc(hx, hy - 30 * s, (100 + 10 * j) * s, a - .25, a + .1); c.set_source_rgba(1, 1, 1, .85 * amt); c.set_line_width(7); c.stroke()
        for j, (ox, oy) in enumerate(((-150, -170), (140, -190), (170, -60))):
            star(c, hx + ox * s, hy + oy * s, 20 * amt * (.7 + .3 * abs(math.sin(E.TT * 2 + j))), 320 + j)
    if k == 11:              # plain water pours over her head from a mug
        mx, my = hx + 40 * s, hy - 300 * s
        shp(c, [(mx - 45, my - 40), (mx + 45, my - 40), (mx + 38, my + 40), (mx - 38, my + 40)], STEEL if False else (0.55, 0.75, 0.95), 330, 6)
        for j in range(8):
            ph = (E.TT * 1.3 + j / 8) % 1
            dot(c, mx - 30 + (j % 4) * 20, my + 60 + 200 * ph * s, 8 * (1 - ph * .4), BLUE)
    if pose == 'sit' and g[0] == SIT_X:   # her reflection in the mirror
        c.save(); poly(c, ell(1030, 1230, 135, 175, 22)); c.clip()
        c.push_group(); c.translate(1030 + (hx - 1030) * 0 - 0, 0)
        c.translate(1030, 1300); c.scale(-.55, .55); c.translate(-hx, -hy)
        G.g_head(c, s, mood, False, 0, .3, 0, 0, 0)
        c.translate(0, 0)
        c.pop_group_to_source(); c.paint_with_alpha(.85); c.restore()

def girl_draw(c, T, k, u, a, b, t):
    if a == b or u >= 1:
        draw_girl(c, b, k, t); return
    if a[1] == b[1] == 'stand':
        x = lerp(a[0], b[0], u); walk = (T * 1.6) % 1 if abs(a[0] - b[0]) > 20 else 0
        draw_girl(c, (x, 'stand', 1 if b[0] >= a[0] else -1, b[3]), k, t, walk=walk); return
    w = ease((u - .35) / .3)
    if w < 1: c.push_group(); draw_girl(c, a, k - 1, STARTS[k] - STARTS[k - 1] + t); c.pop_group_to_source(); c.paint_with_alpha(1 - w)
    if w > 0: c.push_group(); draw_girl(c, b, k, t); c.pop_group_to_source(); c.paint_with_alpha(w)

def mistakes(c, k, t):
    if k not in (12, 13): return
    items = [(800, 1180), (1000, 1180), (1200, 1180)]
    for j, (x, y) in enumerate(items):
        if k == 12 and j == 2: continue
        al = ease((t - (0 if k == 12 and j == 0 else (1.6 if k == 12 else 0)) ) / .5) if not (k == 13 and j < 2) else 1.0
        if al <= 0: continue
        c.push_group()
        shp(c, ell(x, y, 105, 105, 18), CREAM, 400 + j, 8)
        if j == 0: shampoo(c, x, y + 75, .55)
        elif j == 1: kettle(c, x - 25, y + 75, .55)
        else: bowl(c, x, y + 35, .6, steel=True)
        xk = ease((t - (0.4 if j == 0 else 2.0) if k == 12 else (t - .5 if j == 2 else 9)) / .35) if not (k == 13 and j < 2) else 1.0
        bigx(c, x, y, 70, xk, 410 + j)
        c.pop_group_to_source(); c.paint_with_alpha(al)

# ---------- circle inset (screen space)
def inset(c, k, t, anchor):
    if k not in (1, 2, 4, 5, 6, 10, 14, 16): return
    g = ease((t - .5) / .6) if k not in (2,) else 1.0
    if g <= .01: return
    cx, cy, r = 790, 760, 185
    c.push_group()
    line(c, [anchor, (cx - r * .7, cy + r * .7)], 7, 160, INK, amp=.6)
    c.arc(anchor[0], anchor[1], 40, 0, 6.29); c.set_source_rgb(*YEL); c.set_line_width(7); c.stroke()
    c.arc(cx + 8, cy + 10, r, 0, 6.29); c.set_source_rgb(*INK); c.fill()
    c.save(); c.arc(cx, cy, r, 0, 6.29); c.clip(); c.set_source_rgb(*SKIN); c.paint()
    HC = dk(INK, 1.4)
    if k == 1:   # comb full of fallen hair
        shp(c, [(cx - 120, cy - 30), (cx + 120, cy - 30), (cx + 120, cy + 10), (cx - 120, cy + 10)], YEL, 500, 7)
        for j in range(12): line(c, [(cx - 110 + j * 20, cy + 10), (cx - 110 + j * 20, cy + 60)], 6, 501 + j, YEL)
        for j in range(7): line(c, [(cx - 90 + j * 25, cy + 40), (cx - 60 + j * 22, cy + 90 + 10 * math.sin(j)), (cx - 100 + j * 30, cy + 140)], 4, 520 + j, HC, amp=.8)
    elif k in (2, 4, 6, 16):   # a hair strand: dry & snapping -> strong -> smooth -> shiny
        thick = {2: 7, 4: 7 + 9 * ease((t - .8) / 1.5), 6: 14, 16: 15}[k]
        if k == 2:
            snap = ease((t - .6) / .5)
            line(c, [(cx - 150, cy - 120), (cx - 40, cy - 20)], thick, 530, HC, amp=1.6)
            line(c, [(cx - 20 + 20 * snap, cy + 10 + 30 * snap), (cx + 150, cy + 130 + 30 * snap)], thick, 531, HC, amp=1.6)
            for j in range(5): line(c, [(cx - 30, cy - 5), (cx - 30 + 30 * math.cos(j * 1.25), cy - 5 + 30 * math.sin(j * 1.25))], 4, 540 + j, RED, amp=.3)
        else:
            line(c, [(cx - 150, cy - 130), (cx - 50, cy - 30), (cx + 50, cy + 40), (cx + 150, cy + 130)], thick, 550, HC, amp=.4 if k != 4 else 1.0)
            if k == 4: amla(c, cx + 90, cy - 90, .45, 'happy', 560)
            if k == 6:
                gudhal(c, cx + 90, cy - 90, .4, 'happy', 570)
                for j in range(3): line(c, [(cx - 120 + j * 40, cy + 120), (cx - 110 + j * 40, cy + 100)], 5, 575 + j, CREAM, amp=.3)
            if k == 16:
                line(c, [(cx - 100, cy - 95), (cx, cy - 5)], 5, 580, CREAM, amp=.3)
                for j in range(3): star(c, cx - 90 + j * 90, cy + 90 - j * 60, 18 * (.7 + .3 * abs(math.sin(E.TT * 2 + j))), 590 + j)
    elif k == 5:   # scalp + roots, cool waves
        poly(c, [(cx - 200, cy + 40), (cx + 200, cy + 40), (cx + 200, cy + 200), (cx - 200, cy + 200)]); c.set_source_rgb(*dk(SKIN, .92)); c.fill()
        for j in range(7): line(c, [(cx - 150 + j * 50, cy + 60), (cx - 150 + j * 50 + 10, cy - 120)], 8, 600 + j, HC, amp=.5)
        for j in range(3):
            ph = (E.TT * .5 + j / 3) % 1
            line(c, [(cx - 120, cy + 120 - 100 * ph), (cx - 60, cy + 105 - 100 * ph), (cx, cy + 120 - 100 * ph), (cx + 60, cy + 105 - 100 * ph), (cx + 120, cy + 120 - 100 * ph)], 7, 610 + j, BLUE, amp=.4)
        bhring(c, cx + 110, cy - 90, .3, 'happy', 620)
    elif k == 10:  # paste coating root to tip
        cov = ease((t - .5) / 1.8)
        for j in range(5):
            x0 = cx - 120 + j * 60
            line(c, [(x0, cy - 150), (x0 + 15, cy + 150)], 12, 630 + j, HC, amp=.5)
            line(c, [(x0, cy - 150), (x0 + 15 * cov, cy - 150 + 300 * cov)], 16, 640 + j, GREEN, amp=.5)
    elif k == 14:  # ear with a dab of paste behind it
        shp(c, [(cx - 50, cy - 110), (cx + 40, cy - 120), (cx + 80, cy - 20), (cx + 40, cy + 110), (cx - 30, cy + 90), (cx - 10, cy)], dk(SKIN, .9), 650, 9)
        line(c, [(cx + 10, cy - 70), (cx + 40, cy - 10), (cx + 10, cy + 50)], 6, 651, dk(SKIN, .6), amp=.4)
        if t > 1.0: shp(c, ell(cx + 110, cy, 30 * ease((t - 1.0) / .4) + .1, 40 * ease((t - 1.0) / .4) + .1, 10), GREEN, 652, 5)
    c.restore()
    c.arc(cx, cy, r, 0, 6.29); c.set_source_rgb(*INK); c.set_line_width(12); c.stroke()
    c.pop_group_to_source(); c.paint_with_alpha(g)

# ---------- type
LABELS = ['', 'कंघी में गुच्छा', 'छूते ही टूटे', 'शैम्पू नहीं, रसोई', 'आंवला: मज़बूती', 'भृंगराज: ठंडक, पोषण', 'गुड़हल: मुलायम, खुजली कम', '1-1 चम्मच, कांच की कटोरी',
          'गुनगुना पानी, गाढ़ा लेप', 'आधा घंटा ढककर', 'जड़ से सिरे तक', '40 मिनट, सादा पानी', 'शैम्पू नहीं, गर्म पानी नहीं', 'लोहे-स्टील की कटोरी नहीं', 'कान के पीछे टेस्ट',
          'हफ़्ते में 1-2 बार, 3 महीने', 'कम टूट, ज़्यादा चमक']
PH = [(0.0, 4.2, 'बाल रूखे, टूटते हैं? हफ़्ते में एक बार ये लेप!'), (4.38, 6.8, 'हर सुबह कंघी में बालों का गुच्छा'), (6.88, 9.6, 'और बाल ऐसे रूखे कि छूते ही टूट जाएँ?'),
      (9.74, 12.95, 'तो शैम्पू बदलने से पहले, रसोई के तीन डिब्बे खोलो'), (13.0, 17.55, 'आंवला, जिसका विटामिन C बालों को अंदर से मज़बूत करता है'),
      (17.66, 21.85, 'उसके साथ भृंगराज, जिसे पुराने लोग केशराज कहते थे'), (21.9, 24.9, 'क्योंकि ये स्कैल्प को ठंडक और पोषण देता है'), (25.0, 25.95, 'और गुड़हल'),
      (26.0, 29.4, 'जो बालों को मुलायम बनाकर खुजली भी शांत करता है'), (29.5, 32.4, 'तीनों का एक-एक चम्मच कांच की कटोरी में डालो'),
      (32.52, 35.8, 'थोड़ा गुनगुना पानी मिलाकर गाढ़ा लेप बनाओ'), (35.94, 37.8, 'और आधा घंटा ढककर छोड़ दो'), (37.88, 40.0, 'फिर जड़ों से सिरे तक लगाओ'),
      (40.08, 42.85, 'और चालीस मिनट बाद सादे पानी से धो लो'), (42.94, 45.9, 'बस उस दिन शैम्पू नहीं, गर्म पानी नहीं'), (46.2, 48.6, 'और लोहे-स्टील की कटोरी तो बिल्कुल नहीं'),
      (48.72, 51.8, 'पहली बार कान के पीछे थोड़ा लगाकर देख लेना'), (52.0, 54.4, 'हफ़्ते में एक-दो बार, तीन महीने तक'), (54.6, 56.3, 'कंघी में बाल कम आएँगे'), (56.36, 58.3, 'और आईने में चमक ज़्यादा')]
SUBS = []
for s0, e0, txt in PH:
    w = txt.split(); L = [len(x) + 2 for x in w]; tot = sum(L); ts = []; acc = 0
    for l in L: ts.append(s0 + (e0 - s0) * acc / tot); acc += l
    for i in range(0, len(w), 3):
        j = min(i + 3, len(w)); SUBS.append((ts[i], ts[j] if j < len(w) else e0, ' '.join(w[i:j])))
NSD = '/home/claude/studio/fonts/doc/nsd-900.ttf'
TFONT = ImageFont.truetype(NSD, 88, layout_engine=ImageFont.Layout.RAQM)
LFONT = ImageFont.truetype(NSD, 52, layout_engine=ImageFont.Layout.RAQM)
FNT = ImageFont.truetype(NSD, 52, layout_engine=ImageFont.Layout.RAQM)

def frame(i):
    T = i / FPS; E.TT = T; ink.FR = i // 3
    k, u, cam, a, b = state(T); t = T - STARTS[k]
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
    c.save(); c.translate(540, 960); c.scale(cam[2], cam[2]); c.translate(-cam[0], -cam[1])
    room(c, T, k, t)
    girl_draw(c, T, k, u, a, b, t)
    herbs(c, T, k, t)
    mistakes(c, k, t)
    gx = lerp(a[0], b[0], u) if a[1] == b[1] == 'stand' else b[0]
    pose = b[1] if (u >= .5 or a[1] == b[1]) else a[1]
    hx, hy, s = head_pos(gx, pose)
    anc = (hx + 32 * s, hy) if k not in (1, 2, 5, 10, 16) else (hx - 20 * s, hy - 90 * s)
    if k == 14: anc = (hx + 85 * s, hy + 5 * s)
    sx, sy = c.user_to_device(*anc)
    c.restore()
    inset(c, k, t, (sx, sy))
    arr = np.ndarray((H, W, 4), np.uint8, surf.get_data())[..., [2, 1, 0]].astype(np.float32)
    arr = np.clip(arr + GRAIN * .8, 0, 255).astype(np.uint8)
    im = Image.fromarray(arr).convert('RGBA')
    fl = 3 * math.sin(T * 1.1)
    ta = 1.0 if k == 0 else (1 - ease((T - STARTS[1]) / .6) if k == 1 else 0)
    Rm.fade_card(im, 'बाल रूखे, टूटते हैं?', TFONT, P_, W / 2, 345 + fl, ta, 2)
    Rm.fade_card(im, 'हफ़्ते में 1 बार ये लेप!', TFONT, Y_, W / 2, 490 + fl, ta, -2)
    if k > 0 and LABELS[k]:
        Rm.fade_card(im, LABELS[k], LFONT, Y_, W / 2, 320 + fl, ease((t - .5) / .6), (-1.5, 1.5)[k % 2])
    if k > 1 and LABELS[k - 1] and t < .5:
        Rm.fade_card(im, LABELS[k - 1], LFONT, Y_, W / 2, 320 + fl, 1 - ease(t / .4), (-1.5, 1.5)[(k - 1) % 2])
    for s0, e0, txt in SUBS:
        if s0 <= T < e0 + .04:
            dr = ImageDraw.Draw(im); bb = dr.textbbox((0, 0), txt, font=FNT, stroke_width=7)
            dr.text(((W - (bb[2] - bb[0])) / 2 - bb[0], 1490), txt, font=FNT, fill=(0xF4, 0xC5, 0x43), stroke_width=7, stroke_fill=(27, 22, 18))
            break
    return im.convert('RGB')

if __name__ == '__main__':
    if sys.argv[1] == 'stills':
        for ts in sys.argv[2].split(','):
            frame(int(float(ts) * FPS)).save(f'/tmp/hair_{float(ts):.2f}.png')
    elif sys.argv[1] == 'thumb':
        frame(12).save(sys.argv[2], quality=93)
    else:
        out = sys.argv[2]; a0, a1 = int(sys.argv[3]), int(sys.argv[4])
        p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                              '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
        for i in range(a0, a1): p.stdin.write(frame(i).tobytes())
        p.stdin.close(); p.wait()
