"""110 aankh phadakna — ink style, smooth 24 fps, crossfades, no drum hits."""
import sys, json, math, subprocess
sys.path.insert(0, '/home/claude/studio/projects/109-makhana/style2')
import ink
from ink import shp, line, dot, ell, poly, face, star, sun, moon, calendar, muscle, dk, W, H, PAPER, INK, ORANGE, TEAL, CREAM, SKIN, YEL, RED, GRAIN
from ink2 import card, paste_card, back, ease, cl, P_, Y_, C_
import cairo, numpy as np
from PIL import Image, ImageDraw, ImageFont

FPS = 24
TOTAL = 53.4
D = '/home/claude/studio/projects/110-aankh'
TT = 0.0          # global time for smooth motion

def sw(a=1.0, sp=1.0, ph=0.0): return a * math.sin(TT * sp * 2 * math.pi + ph)

class grow:
    def __init__(s, c, x, y, t, delay=0.0, dur=.55):
        s.c, s.x, s.y, s.k = c, x, y, ease((t - delay) / dur) * (1 + .06 * math.sin(math.pi * cl((t - delay) / dur)))
    def __enter__(s):
        s.c.save(); s.c.translate(s.x, s.y); s.c.scale(max(s.k, .001), max(s.k, .001)); s.c.translate(-s.x, -s.y); return s.k > .02
    def __exit__(s, *a): s.c.restore()

# ---------- backgrounds (smooth drift)
def decor(c, bgc, seed, t):
    import random
    R = random.Random(seed)
    n = 9; r0 = 430; rot = TT * .06
    P = [(540 + (r0 + 30 * math.sin(i * 2.3 + seed)) * math.cos(i * 2 * math.pi / n + rot), 1040 + (r0 + 30 * math.sin(i * 1.7)) * math.sin(i * 2 * math.pi / n + rot)) for i in range(n)]
    poly(c, P); c.set_source_rgb(*dk(bgc, .86)); c.fill()
    poly(c, [(-20, 1430), (1100, 1415), (1100, 1950), (-20, 1950)]); c.set_source_rgb(*dk(bgc, .8)); c.fill()
    line(c, [(-20, 1430), (1100, 1415)], 9, seed + 2, amp=1.2)
    light = PAPER if bgc != PAPER else dk(PAPER, .88)
    for j in range(14):
        x = R.uniform(70, 1010) + 12 * math.sin(TT * .5 + j); y0 = R.uniform(280, 1380)
        y = 280 + (y0 - 280 - TT * 22 * (1 + j % 3 * .3)) % 1100
        col = light if j % 3 else YEL
        if j % 3 == 0:
            line(c, [(x - 13, y), (x + 13, y)], 6, seed + j, col, amp=.6); line(c, [(x, y - 13), (x, y + 13)], 6, seed + 30 + j, col, amp=.6)
        elif j % 3 == 1: dot(c, x, y, 7, col)
        else: line(c, [(x - 18, y), (x - 6, y - 9), (x + 6, y + 5), (x + 18, y - 4)], 5, seed + 50 + j, col, amp=.6)

def glint(c, x, y, s, ph=0): star(c, x, y, 28 * s * (.65 + .35 * abs(math.sin(TT * 1.6 + ph))), int(ph * 10) + 3)

# ---------- characters
def eye(c, x, y, s, open_=1.0, look=(0, 0), twitch=0.0, dry=0.0, mood='happy', seed=11, sh=None, mouth=True):
    """big almond eye character: lids, iris, little mouth below"""
    tw = twitch * (6 * math.sin(TT * 42) + 4 * math.sin(TT * 67)) * s
    W2, H2 = 230 * s, 150 * s
    outline = [(x - W2, y)] + [(x - W2 + 2 * W2 * i / 12, y - H2 * math.sin(math.pi * i / 12)) for i in range(1, 12)] + [(x + W2, y)] + \
              [(x + W2 - 2 * W2 * i / 12, y + H2 * .85 * math.sin(math.pi * i / 12)) for i in range(1, 12)]
    shp(c, outline, CREAM if dry < .5 else dk(CREAM, .93), seed, 12 * s + 2, shadow=sh)
    if dry > 0:
        for j in range(3): line(c, [(x - 150 * s + j * 120 * s, y + 70 * s), (x - 120 * s + j * 120 * s, y + 40 * s), (x - 100 * s + j * 120 * s, y + 80 * s)], 4 * s, seed + 40 + j, RED, amp=.8)
    ix, iy = x + look[0] * 70 * s, y + look[1] * 30 * s
    c.save(); poly(c, outline); c.clip()
    shp(c, ell(ix, iy, 92 * s, 92 * s, 18), TEAL, seed + 2, 8 * s + 1)
    dot(c, ix, iy, 46 * s, INK); dot(c, ix + 26 * s, iy - 28 * s, 18 * s, CREAM)
    # upper lid (skin) coming down
    lid = (1 - open_) * 2 * H2 + tw
    poly(c, [(x - W2 - 20, y - H2 - 40), (x + W2 + 20, y - H2 - 40), (x + W2 + 20, y - H2 + lid), (x - W2 - 20, y - H2 + lid)]); c.set_source_rgb(*SKIN); c.fill()
    if lid > 4: line(c, [(x - W2, y - H2 + lid), (x + W2, y - H2 + lid)], 8 * s + 1, seed + 5, amp=1)
    c.restore()
    shp(c, outline, None, seed, 12 * s + 2)
    for j in range(5):   # lashes
        a = math.pi * (.15 + .7 * j / 4); bx = x - W2 + 2 * W2 * (j + 1) / 6; by = y - H2 * math.sin(math.pi * (j + 1) / 6) + tw * .3
        line(c, [(bx, by - 4), (bx + (j - 2) * 8 * s, by - 34 * s)], 7 * s, seed + 60 + j, amp=.6)
    # brow
    by = y - H2 - 70 * s + tw * .4
    if mood in ('sad', 'pain'): line(c, [(x - 150 * s, by - 10 * s), (x + 150 * s, by + 18 * s)], 14 * s, seed + 70, amp=1)
    elif mood == 'angry': line(c, [(x - 150 * s, by + 18 * s), (x + 150 * s, by - 10 * s)], 14 * s, seed + 70, amp=1)
    else: line(c, [(x - 150 * s, by), (x, by - 22 * s), (x + 150 * s, by)], 14 * s, seed + 70, amp=1)
    if mouth:
        my = y + H2 + 70 * s
        if mood in ('sad', 'pain'): line(c, [(x - 40 * s, my + 12 * s), (x, my - 8 * s), (x + 40 * s, my + 12 * s)], 9 * s, seed + 80, amp=.8)
        elif mood == 'wow': shp(c, ell(x, my, 20 * s, 26 * s, 10), RED, seed + 81, 6 * s, amp=.6)
        else: shp(c, [(x - 44 * s, my - 10 * s), (x + 44 * s, my - 12 * s), (x + 6 * s, my + 26 * s)], RED, seed + 82, 6 * s, amp=.6)

def cup(c, x, y, s, mood='angry', seed=21, sh=None, steam=True, jitter=0.0):
    x += jitter * 5 * math.sin(TT * 50)
    shp(c, [(x - 130 * s, y - 120 * s), (x + 130 * s, y - 120 * s), (x + 100 * s, y + 120 * s), (x - 100 * s, y + 120 * s)], CREAM, seed, 11 * s + 1, shadow=sh)
    shp(c, ell(x + 160 * s, y - 10 * s, 50 * s, 60 * s, 14), None, seed + 1, 12 * s)
    shp(c, ell(x, y - 120 * s, 125 * s, 22 * s, 14), dk(ORANGE, .55), seed + 2, 8 * s)
    face(c, x, y + 10 * s, s * 1.1, mood, seed + 3)
    if steam:
        for j in range(3):
            ph = (TT * .5 + j / 3) % 1; wx = x + (j - 1) * 50 * s
            line(c, [(wx, y - 160 * s - 120 * s * ph), (wx + 14 * s, y - 200 * s - 120 * s * ph), (wx - 10 * s, y - 240 * s - 120 * s * ph)], 7 * s, seed + 10 + j, PAPER, amp=.6)

def phone(c, x, y, s, mood='happy', seed=31, sh=None, glow=1.0):
    if glow > 0:
        for j in range(10):
            a = j * math.pi / 5 + TT * .2; r1, r2 = 280 * s, (360 + 30 * math.sin(TT * 2 + j)) * s
            line(c, [(x + r1 * math.cos(a), y + r1 * math.sin(a) * 1.3), (x + r2 * math.cos(a), y + r2 * math.sin(a) * 1.3)], 8 * s, seed + j, YEL, amp=.6)
    shp(c, [(x - 140 * s, y - 260 * s), (x + 140 * s, y - 260 * s), (x + 140 * s, y + 260 * s), (x - 140 * s, y + 260 * s)], INK, seed, 10 * s, shadow=sh)
    shp(c, [(x - 115 * s, y - 225 * s), (x + 115 * s, y - 225 * s), (x + 115 * s, y + 215 * s), (x - 115 * s, y + 215 * s)], YEL, seed + 1, 6 * s)
    face(c, x, y - 10 * s, s * 1.2, mood, seed + 2)

def bed(c, x, y, s, seed=41, sh=None):
    shp(c, [(x - 330 * s, y - 60 * s), (x + 330 * s, y - 60 * s), (x + 330 * s, y + 80 * s), (x - 330 * s, y + 80 * s)], ORANGE, seed, 11 * s, shadow=sh)
    shp(c, [(x - 340 * s, y - 220 * s), (x - 290 * s, y - 220 * s), (x - 290 * s, y + 140 * s), (x - 340 * s, y + 140 * s)], dk(ORANGE, .7), seed + 1, 9 * s)
    shp(c, ell(x - 190 * s, y - 100 * s, 110 * s, 55 * s, 14), CREAM, seed + 2, 9 * s)

def zz(c, x, y, s, seed=51):
    for j in range(3):
        ph = (TT * .45 + j / 3) % 1; zx, zy, k = x + 90 * ph * s, y - 220 * ph * s, (24 + 26 * ph) * s
        line(c, [(zx - k, zy - k), (zx + k, zy - k), (zx - k, zy + k), (zx + k, zy + k)], 7 * s, seed + j, PAPER, amp=.6)

def nerves(c, x, y, s, k=1.0, seed=61):
    for j in range(4):
        yy = y + (j - 1.5) * 60 * s
        pts = [(x - 260 * s + i * 40 * s, yy + (18 * s * k * (1 if i % 2 else -1)) * (1 + .4 * math.sin(TT * 30 + j))) for i in range(14)]
        line(c, pts, 7 * s, seed + j, YEL, amp=.6)

def clock(c, x, y, r, seed=71, speed=1.0):
    shp(c, ell(x, y, r, r, 18), CREAM, seed, 10)
    for j in range(12): a = j * math.pi / 6; dot(c, x + r * .8 * math.cos(a), y + r * .8 * math.sin(a), 5)
    a = TT * speed * 2; line(c, [(x, y), (x + r * .7 * math.cos(a), y + r * .7 * math.sin(a))], 8, seed + 1, amp=.5)
    line(c, [(x, y), (x + r * .45 * math.cos(a / 12 - 1), y + r * .45 * math.sin(a / 12 - 1))], 11, seed + 2, amp=.5)

def tree(c, x, y, s, seed=81):
    shp(c, [(x - 14 * s, y), (x + 14 * s, y), (x + 14 * s, y + 90 * s), (x - 14 * s, y + 90 * s)], dk(ORANGE, .6), seed, 6 * s)
    for j in range(3):
        w = (110 - 25 * j) * s; yy = y - j * 70 * s + 4 * math.sin(TT * 1.2 + j) * s
        shp(c, [(x - w, yy + 20 * s), (x + w, yy + 20 * s), (x, yy - 110 * s)], TEAL, seed + 1 + j, 8 * s)

def cloth(c, x, y, s, seed=91):
    shp(c, [(x - 230 * s, y - 50 * s), (x + 230 * s, y - 62 * s), (x + 220 * s, y + 50 * s), (x - 225 * s, y + 58 * s)], CREAM, seed, 10 * s)
    for j in range(3): line(c, [(x - 230 * s, y - 20 * s + j * 30 * s), (x + 225 * s, y - 30 * s + j * 30 * s)], 4 * s, seed + 1 + j, ORANGE, amp=.6)
    for j in range(3):
        ph = (TT * .5 + j / 3) % 1; wx = x + (j - 1) * 90 * s
        line(c, [(wx, y - 90 * s - 100 * ph * s), (wx + 14 * s, y - 130 * s - 100 * ph * s), (wx - 10 * s, y - 170 * s - 100 * ph * s)], 7 * s, seed + 10 + j, PAPER, amp=.6)

def head(c, x, y, s, twitch=1.0, seed=101, sh=None):
    tw = twitch * 5 * math.sin(TT * 45)
    shp(c, [(x - 210 * s, y - 230 * s), (x + 210 * s, y - 240 * s), (x + 230 * s, y + 60 * s), (x + 120 * s, y + 250 * s), (x - 120 * s, y + 250 * s), (x - 230 * s, y + 60 * s)], SKIN, seed, 12 * s, shadow=sh)
    shp(c, [(x - 220 * s, y - 230 * s), (x + 215 * s, y - 240 * s), (x + 200 * s, y - 150 * s), (x - 205 * s, y - 140 * s)], INK, seed + 1, 8 * s)
    c.save(); c.translate(tw, tw * .6)
    face(c, x, y + 10 * s, s * 2.2, 'pain', seed + 2); c.restore()
    for sx in (-1, 1):
        line(c, [(x + sx * 260 * s, y - 40 * s), (x + sx * 300 * s, y - 10 * s), (x + sx * 270 * s, y + 20 * s)], 8 * s, seed + 10 + sx, RED, amp=.8)

def chart(c, x, y, s, seed=111, sh=None):
    shp(c, [(x - 170 * s, y - 250 * s), (x + 170 * s, y - 250 * s), (x + 170 * s, y + 250 * s), (x - 170 * s, y + 250 * s)], CREAM, seed, 10 * s, shadow=sh)
    for r, (w, h) in enumerate(((110, 50), (85, 36), (65, 28), (48, 22), (34, 16))):
        yy = y - 190 * s + r * 85 * s
        for k in range(r + 1):
            xx = x + ((k - r / 2) * (w + 18)) * s * .55
            shp(c, [(xx - w * s * .22, yy), (xx + w * s * .22, yy), (xx + w * s * .22, yy + h * s), (xx - w * s * .22, yy + h * s)], INK, seed + r * 10 + k, 3, amp=.5)
    shp(c, ell(x, y - 290 * s, 60 * s, 30 * s, 12), RED, seed + 99, 6 * s)
    line(c, [(x - 24 * s, y - 290 * s), (x + 24 * s, y - 290 * s)], 7 * s, seed + 98, CREAM); line(c, [(x, y - 312 * s), (x, y - 268 * s)], 7 * s, seed + 97, CREAM)

# ---------- shots
def S1(c, t, d):    # hook: twitching eye close-up
    decor(c, ORANGE, 201, t)
    z = 1 + .06 * ease(t / d); c.translate(540, 1050); c.scale(z, z); c.translate(-540, -1050)
    eye(c, 540, 1040, 1.5, open_=.9, look=(.2 * sw(1, .3), 0), twitch=1.0, mood='wow', sh=dk(ORANGE))
    for j in range(3):
        a = -2.2 + j * .45
        line(c, [(540 + 430 * math.cos(a), 870 + 300 * math.sin(a)), (540 + 500 * math.cos(a), 870 + 350 * math.sin(a))], 9, 210 + j, PAPER, amp=.6)
def S2(c, t, d):    # left bad / right good superstition
    decor(c, TEAL, 202, t)
    with grow(c, 290, 1100, t, 0): eye(c, 290, 1060, .85, open_=.95, twitch=.7, mood='sad', sh=dk(TEAL), seed=12)
    with grow(c, 790, 1100, t, 1.3): eye(c, 790, 1060, .85, open_=.95, twitch=.7, mood='happy', sh=dk(TEAL), seed=13)
    with grow(c, 290, 1340, t, .4): line(c, [(250, 1300), (330, 1380)], 14, 220, RED); line(c, [(330, 1300), (250, 1380)], 14, 221, RED)
    if t > 1.7:
        with grow(c, 790, 1340, t, 1.7): line(c, [(745, 1335), (780, 1365), (840, 1305)], 14, 222, YEL)
def S3(c, t, d):    # zoom into the eyelid muscle
    decor(c, PAPER, 203, t)
    z = 1 + .35 * ease(t / d); c.translate(540, 880); c.scale(z, z); c.translate(-540, -880)
    eye(c, 540, 1060, 1.25, open_=.85, sh=dk(PAPER), mood='happy', seed=14)
    with grow(c, 540, 870, t, .8): muscle(c, 540, 880, .55, knot=0, mood='happy', seed=230)
def S4(c, t, d):    # tired muscle shivering
    decor(c, ORANGE, 204, t)
    c.save(); c.translate(6 * math.sin(TT * 38), 0)
    muscle(c, 540, 1050, 1.5, knot=.4, mood='pain', sh=dk(ORANGE), seed=240); c.restore()
    for j in range(2):
        ph = (TT * .7 + j * .5) % 1; shp(c, [(760 + j * 50, 830 + 120 * ph - 22), (773 + j * 50, 830 + 120 * ph + 6), (747 + j * 50, 830 + 120 * ph + 6)], CREAM, 250 + j, 4, amp=.6)
def S5(c, t, d):    # three culprits
    decor(c, TEAL, 205, t)
    with grow(c, 220, 1100, t, .1): moon(c, 220, 1060 + sw(10, .4), 90, bg=TEAL)
    with grow(c, 540, 1180, t, .6): cup(c, 540, 1090 + sw(10, .4, 1), .85, 'angry', steam=True, seed=260)
    with grow(c, 860, 1180, t, 1.1): phone(c, 860, 1080 + sw(10, .4, 2), .62, 'angry', glow=0, seed=270)
def S6(c, t, d):    # 1: no sleep at night
    decor(c, TEAL, 206, t)
    moon(c, 830, 680, 80, bg=TEAL)
    for j in range(4): star(c, 180 + j * 150, 620 + (j % 2) * 90, 20 * (.7 + .3 * abs(math.sin(TT * 1.5 + j))), 280 + j)
    bed(c, 540, 1300, 1.2, sh=dk(TEAL))
    eye(c, 420, 1100, .55, open_=1.0, look=(sw(1, .25), -.2), mood='sad', seed=15, mouth=False)
def S7(c, t, d):    # ...so the day complains
    decor(c, ORANGE, 207, t)
    sun(c, 860, 700, 75)
    eye(c, 540, 1080, 1.35, open_=.55 + .1 * sw(1, .35), twitch=.8, mood='angry', sh=dk(ORANGE), seed=16)
def S8(c, t, d):    # 2: tea/coffee -> restless nerves
    decor(c, PAPER, 208, t)
    with grow(c, 300, 1200, t, 0): cup(c, 300, 1100, .95, 'angry', sh=dk(PAPER), jitter=.6, seed=290)
    if t > 1.8:
        with grow(c, 720, 1050, t, 1.8): nerves(c, 720, 1050, .9, k=1.0)
def S9(c, t, d):    # 3: hours of screen -> dry eye
    decor(c, TEAL, 209, t)
    with grow(c, 330, 1150, t, 0): phone(c, 330, 1120, .8, 'happy', sh=dk(TEAL), seed=300)
    dry = ease((t - 1.6) / 1.5)
    eye(c, 790, 1000, .8, open_=.75, twitch=.6 * dry, dry=dry, mood='pain' if dry > .5 else 'wow', sh=dk(TEAL), seed=17, look=(-.6, 0))
def S10(c, t, d):   # the fix is simple
    decor(c, ORANGE, 210, t)
    eye(c, 540, 1060, 1.3, open_=1.0, mood='happy', sh=dk(ORANGE), seed=18, look=(.25 * sw(1, .3), 0))
    with grow(c, 860, 760, t, .4): line(c, [(800, 760), (850, 810), (940, 700)], 18, 320, YEL)
def S11(c, t, d):   # sleep fully tonight
    decor(c, TEAL, 211, t)
    moon(c, 830, 680, 80, bg=TEAL)
    bed(c, 540, 1300, 1.2, sh=dk(TEAL))
    eye(c, 420, 1100, .55, open_=.0, mood='happy', seed=19, mouth=False); zz(c, 520, 1000, 1.0)
def S12(c, t, d):   # tea: one or two cups
    decor(c, PAPER, 212, t)
    for j in range(2):
        with grow(c, 340 + j * 400, 1220, t, j * .5): cup(c, 340 + j * 400, 1120 + sw(8, .4, j), .75, 'happy', sh=dk(PAPER), seed=330 + j)
def S13(c, t, d):   # 20-20-20
    decor(c, ORANGE, 213, t)
    with grow(c, 230, 760, t, 0): clock(c, 230, 760, 110, speed=1.5)
    shp(c, [(560, 620), (980, 620), (980, 960), (560, 960)], dk(TEAL, .9), 340, 10)
    tree(c, 770, 840, .9)
    look = ease((t - .8) / .8)
    eye(c, 470, 1180, 1.0, open_=1.0, look=(.9 * look, -.9 * look), mood='happy', sh=dk(ORANGE), seed=20)
def S14(c, t, d):   # warm cloth on the lid
    decor(c, TEAL, 214, t)
    down = ease(t / 1.2)
    eye(c, 540, 1120, 1.25, open_=1.0 - .9 * down, mood='happy', sh=dk(TEAL), seed=21)
    cloth(c, 540, 650 + 300 * down, 1.15)
def S15(c, t, d):   # weeks without stopping
    decor(c, PAPER, 215, t)
    with grow(c, 540, 1270, t, 0): calendar(c, 540, 1050, 1.4, flip=ease(t / d), sh=dk(PAPER))
    eye(c, 880, 720, .45, open_=.9, twitch=1.0, mood='sad', seed=22, mouth=False)
def S16(c, t, d):   # whole face twitching -> eye doctor
    decor(c, ORANGE, 216, t)
    with grow(c, 330, 1120, t, 0): head(c, 330, 1080, .9, twitch=1.0, sh=dk(ORANGE))
    with grow(c, 800, 1150, t, 1.6): chart(c, 800, 1080, .85, sh=dk(ORANGE))
def S17(c, t, d):   # payoff: count sleep, not omens
    decor(c, TEAL, 217, t)
    moon(c, 820, 700, 80, bg=TEAL)
    eye(c, 540, 1120, 1.2, open_=.0, mood='happy', sh=dk(TEAL), seed=23)
    zz(c, 700, 920, 1.3)
    for j, (sx, sy) in enumerate(((200, 680), (300, 1350), (880, 1320))): glint(c, sx, sy, 1.0, j)

SHOTS = [(0.0, S1, ORANGE), (3.75, S2, TEAL), (6.7, S3, PAPER), (9.65, S4, ORANGE), (12.1, S5, TEAL), (14.25, S6, TEAL), (17.1, S7, ORANGE),
         (20.0, S8, PAPER), (24.3, S9, TEAL), (29.7, S10, ORANGE), (31.4, S11, TEAL), (33.0, S12, PAPER), (35.0, S13, ORANGE),
         (38.25, S14, TEAL), (42.9, S15, PAPER), (45.6, S16, ORANGE), (49.2, S17, TEAL)]
LABELS = ['', 'बाईं बुरी, दाईं अच्छी?', 'पलक की छोटी मसल', 'थककर काँप रही', '3 वजहें', '1. कम नींद', 'दिन में शिकायत', '2. ज़्यादा चाय-कॉफ़ी',
          '3. घंटों स्क्रीन', 'इलाज सीधा है', 'पूरी नींद', '1-2 कप चाय', '20 मिनट में, 20 सेकंड दूर', 'गुनगुना कपड़ा, 2 मिनट',
          'हफ़्तों तक न रुके?', 'आँखों के डॉक्टर', 'नींद गिनो!']

PH = [(0.0, 3.7, 'आँख फड़क रही है? शगुन नहीं, शरीर कुछ कह रहा है!'), (3.8, 6.7, 'बाईं फड़के तो बुरा, दाईं फड़के तो अच्छा?'),
      (6.76, 9.65, 'असल में ये पलक की एक छोटी-सी मसल है'), (9.72, 12.1, 'जो थककर बार-बार काँप रही है'), (12.18, 14.2, 'और उसे थकाती हैं तीन चीज़ें'),
      (14.32, 15.85, 'पहली, कम नींद'), (15.88, 17.95, 'आँखों को रात में आराम नहीं मिला'), (17.98, 19.95, 'तो दिन में शिकायत करती हैं'),
      (20.06, 22.0, 'दूसरी, ज़्यादा चाय-कॉफ़ी'), (22.08, 24.3, 'कैफ़ीन नसों को बेचैन रखता है'), (24.38, 26.0, 'तीसरी, घंटों स्क्रीन'),
      (26.0, 29.7, 'आँखें सूख जाती हैं, पलक ज़ोर लगाती है'), (29.8, 31.4, 'तो इलाज भी सीधा है'), (31.5, 32.95, 'आज रात पूरी नींद लो'),
      (33.38, 35.0, 'चाय एक-दो कप तक रखो'), (35.02, 38.25, 'और हर बीस मिनट में, बीस सेकंड दूर देखो'), (38.3, 40.9, 'गुनगुना कपड़ा पलक पर दो मिनट रखो'),
      (40.9, 42.95, 'मसल ढीली हो जाएगी'), (43.02, 47.1, 'हाँ, अगर हफ़्तों तक न रुके, या पूरा चेहरा फड़कने लगे'), (47.14, 49.2, 'तो आँखों के डॉक्टर को दिखा लो'),
      (49.3, 51.9, 'अगली बार आँख फड़के, तो शगुन मत गिनो'), (52.0, 53.3, 'नींद गिनो')]
SUBS = []
for s0, e0, txt in PH:
    w = txt.split(); L = [len(x) + 2 for x in w]; tot = sum(L); ts = []; acc = 0
    for l in L: ts.append(s0 + (e0 - s0) * acc / tot); acc += l
    for i in range(0, len(w), 3):
        j = min(i + 3, len(w)); SUBS.append((ts[i], ts[j] if j < len(w) else e0, ' '.join(w[i:j])))
FNT = ImageFont.truetype('/home/claude/studio/fonts/doc/nsd-900.ttf', 70, layout_engine=ImageFont.Layout.RAQM)
LFONT = ImageFont.truetype('/home/claude/studio/fonts/doc/nsd-900.ttf', 76, layout_engine=ImageFont.Layout.RAQM)
TFONT = ImageFont.truetype('/home/claude/studio/fonts/doc/nsd-900.ttf', 92, layout_engine=ImageFont.Layout.RAQM)

def draw_shot(k, t, d):
    fn, bgc = SHOTS[k][1], SHOTS[k][2]
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
    c.set_source_rgb(*bgc); c.paint(); c.save(); fn(c, t, d); c.restore()
    return np.ndarray((H, W, 4), np.uint8, surf.get_data())[..., [2, 1, 0]].astype(np.float32)

def frame(i):
    global TT
    T = i / FPS; TT = T; ink.FR = i // 3            # line boil 8x/s, motion every frame
    k = max(j for j, s in enumerate(SHOTS) if s[0] <= T)
    t0 = SHOTS[k][0]; d = (SHOTS[k + 1][0] if k + 1 < len(SHOTS) else TOTAL) - t0; t = T - t0
    a = draw_shot(k, t, d)
    XF = .35
    if k > 0 and t < XF:                            # soft crossfade from the previous shot
        p0 = SHOTS[k - 1][0]; pd = t0 - p0
        b = draw_shot(k - 1, pd + t, pd)
        w = ease(t / XF); a = a * w + b * (1 - w)
    a = np.clip(a + GRAIN, 0, 255).astype(np.uint8)
    im = Image.fromarray(a).convert('RGBA')
    if k == 0:
        paste_card(im, 'आँख फड़क रही है?', TFONT, P_, W / 2, 360 + 4 * math.sin(T * 1.2), 1.0, 2)
        paste_card(im, 'शगुन नहीं, शरीर बोल रहा!', TFONT, Y_, W / 2, 520 + 4 * math.sin(T * 1.2 + 1), 1.0, -2)
    elif LABELS[k]:
        kk = ease(t / .45) * (1 + .05 * math.sin(math.pi * cl(t / .45)))
        paste_card(im, LABELS[k], LFONT, C_ if SHOTS[k][2] != PAPER else Y_, W / 2, 390 + 4 * math.sin(T * 1.2), kk, (-2, 2)[k % 2])
    for s0, e0, txt in SUBS:
        if s0 <= T < e0 + .04:
            dr = ImageDraw.Draw(im); bb = dr.textbbox((0, 0), txt, font=FNT, stroke_width=9)
            dr.text(((W - (bb[2] - bb[0])) / 2 - bb[0], 1470), txt, font=FNT, fill=(0xF4, 0xC5, 0x43), stroke_width=9, stroke_fill=(27, 22, 18))
            break
    return im.convert('RGB')

if __name__ == '__main__':
    if sys.argv[1] == 'stills':
        for ts in sys.argv[2].split(','):
            frame(int(float(ts) * FPS)).save(f'/tmp/eye_{float(ts):.1f}.png')
    elif sys.argv[1] == 'thumb':
        frame(12).save(sys.argv[2], quality=93)
    else:
        out = sys.argv[2]; a0, a1 = int(sys.argv[3]), int(sys.argv[4])
        p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                              '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
        for i in range(a0, a1): p.stdin.write(frame(i).tobytes())
        p.stdin.close(); p.wait()
