"""110 aankh v5 — one room, a girl lives the story. Eye talk = full girl + circle zoom on her eye.
Sleep = she sleeps. Tea = she drinks at her desk. Screen = phone glow on her face. Camera only breathes."""
import sys, math, subprocess
sys.path.insert(0, '/home/claude/studio/projects/110-aankh'); sys.path.insert(0, '/home/claude/studio/projects/109-makhana/style2')
import ink, eye as E, room as Rm
from ink import shp, line, dot, ell, poly, star, sun, moon, muscle, dk, W, H, PAPER, INK, ORANGE, TEAL, CREAM, SKIN, YEL, RED, GRAIN
from ink2 import card, ease, cl, P_, Y_, C_
from eye import eye, cup, phone, zz, nerves, cloth, head, LABELS, SUBS
import cairo, numpy as np
from PIL import Image, ImageDraw, ImageFont

FPS, TOTAL = 24, 53.4
STARTS = Rm.STARTS
def lerp(a, b, k): return a + (b - a) * k
def sw(a=1.0, sp=1.0, ph=0.0): return a * math.sin(E.TT * sp * 2 * math.pi + ph)
HAIR = dk(INK, 1.4)
STYLE = dict(kurta=RED, dupatta=YEL, pants=TEAL, hair='pony', skin=SKIN, dots=False, bindi=False, earrings=False)

# ---------- the girl (feet at origin, height ~820)
def g_eye(c, x, y, s, closed=False, twitch=0.0, look=0.0, seed=1):
    if closed:
        line(c, [(x - 16 * s, y), (x, y + 6 * s), (x + 16 * s, y)], 5 * s, seed, amp=.4); return
    tw = twitch * (3 * math.sin(E.TT * 42) + 2 * math.sin(E.TT * 67)) * s
    shp(c, [(x - 18 * s, y + tw * .3), (x, y - 11 * s + tw), (x + 18 * s, y - 2 * s), (x + 2 * s, y + 9 * s)], CREAM, seed, 3.5 * s, amp=.4)
    dot(c, x + look * 6 * s, y - 1 * s + tw * .3, 6 * s, INK)
    if twitch > 0: line(c, [(x - 20 * s, y - 15 * s + tw), (x + 20 * s, y - 17 * s + tw)], 5 * s, seed + 2, amp=.3)

def g_head(c, s, mood='happy', closed=False, twitch=0.0, look=0.0, glow=0.0, tilt=0.0, yawn=0.0):
    c.save(); c.translate(0, -690 * s); c.rotate(tilt)
    # ponytail swinging behind
    sway = 6 * math.sin(E.TT * 1.4)
    if STYLE['hair'] == 'long':
        pass   # long hair is drawn behind the body in girl()
    else:
        shp(c, [(-60 * s, -60 * s), (-130 * s + sway, -10 * s), (-150 * s + sway, 110 * s), (-95 * s + sway, 60 * s), (-70 * s, 0)], HAIR, 30, 7 * s, amp=.8)
    shp(c, [(-75 * s, -80 * s), (75 * s, -90 * s), (85 * s, 20 * s), (40 * s, 90 * s), (-40 * s, 90 * s), (-85 * s, 20 * s)], STYLE['skin'], 31, 8 * s, amp=.8)
    if glow > 0:
        poly(c, [(-75 * s, -80 * s), (75 * s, -90 * s), (85 * s, 20 * s), (40 * s, 90 * s), (-40 * s, 90 * s), (-85 * s, 20 * s)]); c.set_source_rgba(*YEL, .35 * glow); c.fill()
    shp(c, [(-88 * s, -40 * s), (-80 * s, -105 * s), (0, -125 * s), (80 * s, -110 * s), (90 * s, -35 * s), (40 * s, -70 * s), (-20 * s, -55 * s)], HAIR, 32, 7 * s, amp=.8)
    g_eye(c, -32 * s, 0, s, closed, 0, look, 33); g_eye(c, 32 * s, 0, s, closed, twitch, look, 34)
    line(c, [(-48 * s, -30 * s), (-16 * s, -34 * s)], 5 * s, 35, amp=.3)
    if mood in ('sad', 'pain', 'worried'): line(c, [(16 * s, -38 * s), (48 * s, -28 * s)], 5 * s, 36, amp=.3)
    else: line(c, [(16 * s, -34 * s), (48 * s, -32 * s)], 5 * s, 36, amp=.3)
    if yawn > 0: shp(c, ell(0, 52 * s, 14 * s, 18 * s * yawn + 4 * s, 10), RED, 37, 4 * s, amp=.4)
    elif mood in ('sad', 'pain', 'worried'): line(c, [(-16 * s, 56 * s), (0, 48 * s), (16 * s, 56 * s)], 5 * s, 38, amp=.3)
    elif mood == 'wow': shp(c, ell(0, 52 * s, 9 * s, 12 * s, 8), RED, 39, 4 * s, amp=.4)
    else: shp(c, [(-20 * s, 44 * s), (20 * s, 42 * s), (2 * s, 60 * s)], RED, 40, 4 * s, amp=.4)
    dot(c, -55 * s, 30 * s, 9 * s, (0.93, 0.6, 0.55)); dot(c, 55 * s, 30 * s, 9 * s, (0.93, 0.6, 0.55))
    if STYLE.get('bindi'): dot(c, 0, -42 * s, 6 * s, RED)
    if STYLE.get('earrings'):
        for sx in (-1, 1): line(c, [(sx * 86 * s, 10 * s), (sx * 88 * s, 34 * s)], 3 * s, 41, YEL, amp=.2); dot(c, sx * 88 * s, 40 * s, 8 * s, YEL)
    c.restore()

def arm(c, s, sx, hand, seed, sleeve=None):
    sleeve = sleeve or STYLE['kurta']
    shx, shy = sx * 68 * s, -545 * s
    ex, ey = (shx + hand[0]) / 2 + sx * 22 * s, (shy + hand[1]) / 2 + 20 * s
    line(c, [(shx, shy), (ex, ey)], 30 * s, seed, sleeve, amp=.6); line(c, [(shx, shy), (ex, ey)], 6 * s, seed + 1, amp=.6)
    line(c, [(ex, ey), hand], 22 * s, seed + 2, STYLE['skin'], amp=.6)
    dot(c, hand[0], hand[1], 18 * s, STYLE['skin'])

def girl(c, x, y, s, pose='stand', face=1, mood='happy', closed=False, twitch=0.0, look=0.3, hold=None, step=0.0, glow=0.0, yawn=0.0, hand_to_eye=0.0, point=0.0, tilt=0.0):
    c.save(); c.translate(x, y); c.scale(face, 1)
    if pose == 'lie':
        c.restore(); return girl_lie(c, x, y, s, closed, mood, look)
    sit = pose == 'sit'
    if sit:
        c.translate(0, 230 * s)
        line(c, [(-35 * s, -250 * s), (110 * s, -245 * s)], 46 * s, 50, TEAL, amp=.6); line(c, [(110 * s, -245 * s), (115 * s, -30 * s)], 40 * s, 51, TEAL, amp=.6)
        line(c, [(35 * s, -250 * s), (150 * s, -240 * s)], 46 * s, 52, dk(TEAL, .85), amp=.6); line(c, [(150 * s, -240 * s), (160 * s, -30 * s)], 40 * s, 53, dk(TEAL, .85), amp=.6)
        shp(c, [(95 * s, -40 * s), (150 * s, -40 * s), (160 * s, 0), (90 * s, 0)], INK, 54, 4 * s); shp(c, [(140 * s, -40 * s), (195 * s, -40 * s), (205 * s, 0), (135 * s, 0)], INK, 55, 4 * s)
    else:
        for sx, ph in ((-1, 0), (1, math.pi)):
            lift = max(0, math.sin(step * 2 * math.pi + ph)) * 30 * s
            lx = sx * 34 * s + math.sin(step * 2 * math.pi + ph) * 20 * s
            shp(c, [(lx - 26 * s, -260 * s), (lx + 26 * s, -260 * s), (lx + 22 * s, -30 * s - lift), (lx - 22 * s, -30 * s - lift)], STYLE['pants'], 60 + sx, 6 * s, amp=.5)
            shp(c, [(lx - 26 * s, -34 * s - lift), (lx + 40 * s, -34 * s - lift), (lx + 44 * s, -lift), (lx - 26 * s, -lift)], INK, 62 + sx, 4 * s, amp=.4)
    if STYLE['hair'] == 'long':   # long open hair falls behind the shoulders
        sway = 6 * math.sin(E.TT * 1.4)
        shp(c, [(-92 * s, -760 * s), (92 * s, -765 * s), (125 * s + sway, -470 * s), (60 * s + sway, -440 * s), (-60 * s + sway, -440 * s), (-125 * s + sway, -470 * s)], HAIR, 29, 7 * s, amp=.8)
    breathe = 1 + .012 * math.sin(E.TT * 1.6)
    c.save(); c.translate(0, -560 * s); c.scale(1, breathe); c.translate(0, 560 * s)
    shp(c, [(-72 * s, -575 * s), (72 * s, -580 * s), (115 * s, -240 * s), (-115 * s, -235 * s)], STYLE['kurta'], 70, 8 * s, amp=.6)
    if STYLE['dots']:
        for j in range(14):
            px = (-80 + (j % 4) * 50 + (25 if (j // 4) % 2 else 0)) * s; py = (-540 + (j // 4) * 80) * s
            if abs(px) < (72 + (-(py / s) - 575) * -0.13) * s + 30 * s: dot(c, px, py, 7 * s, CREAM)
    if STYLE['dupatta'] is not None:
        shp(c, [(-72 * s, -575 * s), (-30 * s, -578 * s), (60 * s, -250 * s), (20 * s, -248 * s)], STYLE['dupatta'], 71, 5 * s, amp=.5)   # dupatta
    shp(c, [(-22 * s, -610 * s), (22 * s, -610 * s), (22 * s, -570 * s), (-22 * s, -570 * s)], STYLE['skin'], 72, 5 * s, amp=.3)
    # arms + held items
    if hold == 'cup':
        hx, hy = 60 * s, -560 * s + (-40 * s if (E.TT % 3) < 1 else 40 * s) * 1
        sipping = (E.TT % 3) < 1
        hx, hy = (40 * s, -650 * s) if sipping else (95 * s, -440 * s)
        arm(c, s, -1, (-95 * s, -300 * s), 80); arm(c, s, 1, (hx, hy), 82)
        cup(c, hx + 30 * s, hy - 10 * s, .22 * s / .8, 'happy', seed=700, steam=True, jitter=0)
    elif hold == 'phone':
        arm(c, s, -1, (40 * s, -520 * s), 80); arm(c, s, 1, (90 * s, -520 * s), 82)
        phone(c, 70 * s, -570 * s, .16 * s / .8, 'happy', glow=0, seed=710)
    elif hold == 'cloth':
        k = hand_to_eye
        arm(c, s, -1, (-95 * s, -300 * s), 80); arm(c, s, 1, (lerp(95, 40, k) * s, lerp(-300, -700, k) * s), 82)
    elif hold == 'comb':
        k = hand_to_eye; yy = -700 * s - 40 * s * math.sin(E.TT * 3) * k
        arm(c, s, -1, (-95 * s, -300 * s), 80); arm(c, s, 1, (lerp(95, 70, k) * s, lerp(-300, -760, k) * s + (yy + 760 * s) * k), 82)
        hx, hy = lerp(95, 70, k) * s, lerp(-300, -760, k) * s + (yy + 760 * s) * k
        shp(c, [(hx - 10 * s, hy - 60 * s), (hx + 10 * s, hy - 60 * s), (hx + 10 * s, hy + 60 * s), (hx - 10 * s, hy + 60 * s)], YEL, 85, 4 * s, amp=.3)
        for j in range(6): line(c, [(hx + 10 * s, hy - 50 * s + j * 20 * s), (hx + 30 * s, hy - 50 * s + j * 20 * s)], 3 * s, 86 + j, INK, amp=.2)
    elif hold == 'ear':
        k = hand_to_eye
        arm(c, s, -1, (-95 * s, -300 * s), 80); arm(c, s, 1, (lerp(95, 92, k) * s, lerp(-300, -690, k) * s), 82)
    elif hold == 'head':
        k = hand_to_eye
        arm(c, s, -1, (lerp(-95, -70, k) * s, lerp(-300, -800, k) * s), 80); arm(c, s, 1, (lerp(95, 70, k) * s, lerp(-300, -800, k) * s), 82)
    elif point > 0:
        arm(c, s, -1, (-95 * s, -300 * s), 80); arm(c, s, 1, (lerp(95, 230, point) * s, lerp(-300, -650, point) * s), 82)
    else:
        sw_ = math.sin(step * 2 * math.pi) * 30 * s
        arm(c, s, -1, (-95 * s + sw_, -300 * s), 80); arm(c, s, 1, (95 * s - sw_, -300 * s), 82)
    c.restore()
    g_head(c, s, mood, closed, twitch, look, glow, tilt, yawn)
    if hold == 'cloth' and hand_to_eye > .05:
        c.save(); c.translate(32 * s, -700 * s); c.rotate(-.2)
        shp(c, [(-60 * s, -26 * s), (60 * s, -30 * s), (55 * s, 26 * s), (-58 * s, 30 * s)], CREAM, 90, 6 * s, amp=.5)
        for j in range(2): line(c, [(-55 * s, -8 * s + j * 16 * s), (55 * s, -10 * s + j * 16 * s)], 3 * s, 91 + j, ORANGE, amp=.3)
        c.restore()
        for j in range(3):
            ph = (E.TT * .5 + j / 3) % 1; wx = (10 + j * 30) * s
            line(c, [(wx, -760 * s - 80 * ph * s), (wx + 10 * s, -790 * s - 80 * ph * s), (wx - 6 * s, -820 * s - 80 * ph * s)], 5 * s, 95 + j, PAPER, amp=.4)
    c.restore()

def girl_lie(c, x, y, s, closed, mood, look):
    """lying in bed: head on the pillow (x,y = pillow centre), blanket over the body"""
    c.save(); c.translate(x, y); c.rotate(-math.pi / 2 + .08)
    c.translate(0, 690 * s)
    g_head(c, s, mood, closed, 0, look, 0, 0, 0)
    c.restore()
    breathe = 4 * math.sin(E.TT * 1.4)
    shp(c, [(x + 60, y - 30 - breathe), (x + 520, y - 40 - breathe * .5), (x + 540, y + 90), (x + 55, y + 95)], YEL, 120, 9, amp=.8)
    for j in range(3): line(c, [(x + 150 + j * 120, y - 30 - breathe), (x + 170 + j * 120, y + 90)], 5, 121 + j, ORANGE, amp=.5)

# ---------- shot states: girl position/pose, camera, extras
HOME_X, WIN_X, CAL_X, CHART_X, FLOOR = 560, 360, 800, 960, 1750
DESK_X = 700
PILLOW = (130, 1585)
#     cam x, y, zoom ; girl (x, pose, facing)
KEYS = [((560, 1180, 1.15), (HOME_X, 'stand', 1)),   # 0 hook
        ((560, 1080, .95), (HOME_X, 'stand', 1)),    # 1 superstition
        ((560, 1150, 1.25), (HOME_X, 'stand', 1)),   # 2 lid muscle
        ((560, 1150, 1.25), (HOME_X, 'stand', 1)),   # 3 tired
        ((600, 1150, .72), (HOME_X, 'stand', 1)),    # 4 wide: 3 culprits
        ((330, 1520, 1.15), (0, 'lie', 1)),          # 5 night awake
        ((560, 1220, 1.05), (HOME_X, 'stand', 1)),   # 6 day grumpy
        ((880, 1370, 1.1), (DESK_X, 'sit', 1)),      # 7 tea
        ((900, 1370, 1.15), (DESK_X, 'sit', 1)),     # 8 phone
        ((580, 1200, .85), (HOME_X, 'stand', 1)),    # 9 fix
        ((330, 1520, 1.15), (0, 'lie', 1)),          # 10 sleep
        ((880, 1370, 1.1), (DESK_X, 'sit', 1)),      # 11 two cups
        ((360, 1000, .95), (WIN_X, 'stand', -1)),    # 12 20-20-20 at the window
        ((560, 1180, 1.1), (HOME_X, 'stand', 1)),    # 13 warm cloth
        ((820, 900, 1.0), (CAL_X, 'stand', 1)),      # 14 calendar
        ((1060, 1120, .95), (CHART_X, 'stand', 1)),  # 15 eye chart
        ((600, 1150, .72), (0, 'lie', 1))]           # 16 wide, asleep
MOVE = 1.3

def state(T):
    k = max(j for j, s in enumerate(STARTS) if s <= T)
    u = ease((T - STARTS[k]) / MOVE) if k > 0 else 1.0
    a = KEYS[k - 1] if k > 0 else KEYS[0]; b = KEYS[k]
    cam = tuple(lerp(p, q, u) for p, q in zip(a[0], b[0]))
    cam = (cam[0] + 10 * math.sin(T * .3), cam[1], cam[2] * (1 + .025 * min((T - STARTS[k]) / 4, 1)))
    night = lerp(1 if k - 1 in (5, 10, 16) else 0, 1 if k in (5, 10, 16) else 0, u) if k > 0 else 0
    return k, u, cam, a[1], b[1], night

def draw_girl_state(c, g, k, t, walk=0.0, x=None):
    gx, pose, face = g
    gx = gx if x is None else x
    if pose == 'lie':
        girl(c, PILLOW[0], PILLOW[1], .5, 'lie', closed=(k in (10, 16)), mood='sad' if k == 5 else 'happy', look=.4 * math.sin(E.TT * .5))
        if k in (10, 16): zz(c, PILLOW[0] + 120, PILLOW[1] - 140, .6)
        return
    tw = {0: 1.0, 2: .3, 3: 1.0, 6: .8, 14: 1.0, 15: 1.0}.get(k, 0)
    mood = {0: 'wow', 1: 'worried', 3: 'pain', 6: 'sad', 8: 'pain' if t > 2.4 else 'happy', 14: 'worried', 15: 'worried'}.get(k, 'happy')
    hold = {7: 'cup', 8: 'phone', 11: 'cup', 13: 'cloth'}.get(k)
    look = {12: -.6, 14: .7, 15: .8, 7: .6, 8: .3}.get(k, .3)
    tilt = {12: .12, 14: -.1}.get(k, 0)
    girl(c, gx, FLOOR, .9 if pose == 'stand' else .85, pose, face, mood, closed=(k == 13 and t > 1.2), twitch=tw, look=look, hold=hold, step=walk,
         glow=(1.0 if k == 8 else 0), yawn=(ease((t - .4) / .5) * (1 - ease((t - 1.8) / .5)) if k == 6 else 0),
         hand_to_eye=ease((t - .3) / 1.0) if k == 13 else 0, point=ease((t - .5) / .8) if k == 15 else 0, tilt=tilt)

def girl_draw(c, T, k, u, a, b, t):
    if a == b or u >= 1:
        draw_girl_state(c, b, k, t); return
    if a[1] == b[1] == 'stand':   # walk between spots
        x = lerp(a[0], b[0], u); walk = (T * 1.6) % 1 if abs(a[0] - b[0]) > 20 else 0
        draw_girl_state(c, (x, 'stand', 1 if b[0] >= a[0] else -1), k, t, walk=walk); return
    w = ease((u - .35) / .3)   # quick dissolve in the middle of the camera move, no long ghosting
    if w < 1: c.push_group(); draw_girl_state(c, a, k - 1, STARTS[k] - STARTS[k - 1] + t); c.pop_group_to_source(); c.paint_with_alpha(1 - w)
    if w > 0: c.push_group(); draw_girl_state(c, b, k, t); c.pop_group_to_source(); c.paint_with_alpha(w)

def room_scene(c, T, k, t, night):
    Rm.room(c, T, k if k not in (7, 8) else k, t, night, (0, 0), .5)
    # chair at the desk
    shp(c, [(640, 1520), (760, 1520), (760, 1555), (640, 1555)], dk(ORANGE, .55), 140, 7)
    for lx in (650, 750): shp(c, [(lx - 8, 1555), (lx + 8, 1555), (lx + 8, 1750), (lx - 8, 1750)], dk(ORANGE, .5), 141 + lx, 5)
    shp(c, [(625, 1290), (650, 1290), (650, 1555), (625, 1555)], dk(ORANGE, .55), 143, 6)
    # mirror on the wall near the eye chart
    shp(c, ell(1010, 720, 85, 110, 18), mixc((.8, .9, .95), PAPER, .3), 150, 8)

def mixc(c1, c2, k): return tuple(lerp(a, b, k) for a, b in zip(c1, c2))

# ---------- circle zoom inset on her eye (screen space)
def inset(c, k, t, anchor):
    if k not in (0, 2, 3, 6, 8, 14, 15): return
    g = ease((t - .5) / .6) if k not in (3,) else 1.0
    if k == 0: g = 1.0
    if g <= .01: return
    cx, cy, r = 800, 770, 190
    c.push_group()
    line(c, [anchor, (cx - r * .7, cy + r * .7)], 7, 160, INK, amp=.6)
    c.arc(anchor[0], anchor[1], 34, 0, 6.29); c.set_source_rgb(*YEL); c.set_line_width(7); c.stroke()
    c.arc(cx + 8, cy + 10, r, 0, 6.29); c.set_source_rgb(*INK); c.fill()
    c.save(); c.arc(cx, cy, r, 0, 6.29); c.clip(); c.set_source_rgb(*SKIN); c.paint()
    if k == 15:
        head(c, cx, cy + 20, .55, twitch=1.0)
    else:
        dry = ease((t - 2.0) / 1.8) if k == 8 else 0
        eye(c, cx, cy + 20, .62, open_=.9, look=(.2, 0), twitch=0 if k == 2 else 1.0, dry=dry, mood='pain' if k in (3, 6, 8) else 'wow', seed=170, mouth=False)
        if k in (2, 3):
            c.save(); c.translate(cx + (3 * math.sin(E.TT * 38) if k == 3 else 0), cy - 85)
            muscle(c, 0, 0, .3, knot=0 if k == 2 else .5, mood='happy' if k == 2 else 'pain', seed=231); c.restore()
    c.restore()
    c.arc(cx, cy, r, 0, 6.29); c.set_source_rgb(*INK); c.set_line_width(12); c.stroke()
    c.pop_group_to_source(); c.paint_with_alpha(g)

TFONT = ImageFont.truetype('/home/claude/studio/fonts/doc/nsd-900.ttf', 66, layout_engine=ImageFont.Layout.RAQM)
LFONT = ImageFont.truetype('/home/claude/studio/fonts/doc/nsd-900.ttf', 52, layout_engine=ImageFont.Layout.RAQM)
FNT = ImageFont.truetype('/home/claude/studio/fonts/doc/nsd-900.ttf', 52, layout_engine=ImageFont.Layout.RAQM)

def frame(i):
    T = i / FPS; E.TT = T; ink.FR = i // 3
    k, u, cam, a, b, night = state(T); t = T - STARTS[k]
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
    c.save(); c.translate(540, 960); c.scale(cam[2], cam[2]); c.translate(-cam[0], -cam[1])
    room_scene(c, T, k, t, night)
    girl_draw(c, T, k, u, a, b, t)
    if k == 1:   # thought bubble over her head
        gb = ease((t - .2) / .6); c.push_group()
        bx, by = HOME_X + 40, FLOOR - 960
        shp(c, ell(bx, by, 210, 105, 20), CREAM, 600, 8)
        dot(c, HOME_X + 30, FLOOR - 830, 14, CREAM); dot(c, HOME_X + 15, FLOOR - 790, 8, CREAM)
        eye(c, bx - 95, by, .24, open_=.95, twitch=.6, mood='sad', seed=601, mouth=False)
        eye(c, bx + 95, by, .24, open_=.95, twitch=.6, mood='happy', seed=602, mouth=False)
        line(c, [(bx - 120, by + 55), (bx - 72, by + 88)], 8, 603, RED); line(c, [(bx - 72, by + 55), (bx - 120, by + 88)], 8, 604, RED)
        if t > 1.6: line(c, [(bx + 75, by + 72), (bx + 92, by + 86)] + [(bx + 122, by + 55)], 8, 605, YEL)
        c.pop_group_to_source(); c.paint_with_alpha(gb)
    if k == 7 and t > 1.8: nerves(c, DESK_X + 60, FLOOR - 820, .32, k=ease((t - 1.8) / .8))
    if k == 9: line(c, [(HOME_X + 120, FLOOR - 860), (HOME_X + 145, FLOOR - 835), (HOME_X + 195, FLOOR - 895)], 11, 320, YEL)
    if k == 8:
        for j in range(6):
            a_ = -math.pi * .9 + j * .2; ox, oy = DESK_X + 120, FLOOR - 410
            line(c, [(ox + 40 * math.cos(a_), oy + 40 * math.sin(a_)), (ox + (75 + 8 * math.sin(T * 3 + j)) * math.cos(a_), oy + (75 + 8 * math.sin(T * 3 + j)) * math.sin(a_))], 5, 330 + j, YEL, amp=.4)
    # her right-eye position in world -> screen, for the circle zoom pointer
    gx = lerp(a[0], b[0], u) if a[1] == b[1] == 'stand' else b[0]
    ex, ey = gx + 32 * .9, FLOOR - 690 * .9
    sx, sy = c.user_to_device(ex, ey)
    c.restore()
    inset(c, k, t, (sx, sy))
    a_ = np.ndarray((H, W, 4), np.uint8, surf.get_data())[..., [2, 1, 0]].astype(np.float32)
    a_ = np.clip(a_ + GRAIN * .8, 0, 255).astype(np.uint8)
    im = Image.fromarray(a_).convert('RGBA')
    fl = 3 * math.sin(T * 1.1)
    ta = 1.0 if k == 0 else (1 - ease((T - STARTS[1]) / .6) if k == 1 else 0)
    Rm.fade_card(im, 'आँख फड़क रही है?', TFONT, P_, W / 2, 330 + fl, ta, 1.5)
    Rm.fade_card(im, 'शगुन नहीं, शरीर बोल रहा!', TFONT, Y_, W / 2, 445 + fl, ta, -1.5)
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
            frame(int(float(ts) * FPS)).save(f'/tmp/girl_{float(ts):.2f}.png')
    elif sys.argv[1] == 'thumb':
        frame(12).save(sys.argv[2], quality=93)
    else:
        out = sys.argv[2]; a0, a1 = int(sys.argv[3]), int(sys.argv[4])
        p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                              '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
        for i in range(a0, a1): p.stdin.write(frame(i).tobytes())
        p.stdin.close(); p.wait()
