"""111 hair mask v2 — new girl (long open hair, teal kurta), new setting: sunny balcony garden where the 3 herbs grow.
Simple first frame (plain wall + girl + big title). Time passing = sun crossing the sky; 3 months = day/night cycles while plants grow."""
import sys, math, subprocess
sys.path.insert(0, '/home/claude/studio/projects/111-hairmask'); sys.path.insert(0, '/home/claude/studio/projects/110-aankh'); sys.path.insert(0, '/home/claude/studio/projects/109-makhana/style2')
import ink, eye as E, room as Rm, girl as G, hair as Hm
from ink import shp, line, dot, ell, poly, star, sun, moon, dk, W, H, PAPER, INK, ORANGE, TEAL, CREAM, SKIN, YEL, RED, GRAIN
from ink2 import ease, cl, P_, Y_
from hair import amla, bhring, gudhal, bowl, shampoo, kettle, bigx, inset, LABELS, SUBS, TFONT, LFONT, FNT, GREEN, BLUE, STEEL, lerp, mixc, sw
import cairo, numpy as np
from PIL import Image, ImageDraw

G.STYLE.update(kurta=(0.93, 0.74, 0.22), dupatta=None, pants=(0.28, 0.42, 0.68), hair='long', skin=(0.74, 0.5, 0.34), dots=True, bindi=True, earrings=True)
BROWN = (0.32, 0.18, 0.1)
FPS, TOTAL = 24, 58.5
STARTS = Hm.STARTS
FLOOR = 1750
WALL = (0.93, 0.66, 0.6)        # plain warm wall behind her for the hook
EDGE = 980                      # where the wall ends and the open balcony begins
GX = 600; WX = 1010             # her spot at the wall, her spot on the balcony
POTS = [(1170, 'amla'), (1420, 'bhring'), (1680, 'gudhal')]
TABLE = (1060, 1440, 1600)      # x0, x1, top y
BOWL = (1300, 1565)
JARS = [(1110, GREEN), (1170, dk(GREEN, .75)), (1230, RED)]

def sky_state(k, t):
    """returns (night 0..1, sun position 0..1 across the sky)"""
    if k == 9: return 0, .2 + .5 * ease(t / 1.9)
    if k == 15:
        ph = (t / 2.55) * 3 % 1
        return (.5 - .5 * math.cos(ph * 2 * math.pi)), ph
    return 0, .25

def pot(c, x, s, seed):
    shp(c, [(x - 90 * s, FLOOR - 170 * s), (x + 90 * s, FLOOR - 170 * s), (x + 65 * s, FLOOR), (x - 65 * s, FLOOR)], (0.78, 0.42, 0.28), seed, 8 * s)
    shp(c, [(x - 100 * s, FLOOR - 190 * s), (x + 100 * s, FLOOR - 190 * s), (x + 100 * s, FLOOR - 160 * s), (x - 100 * s, FLOOR - 160 * s)], (0.68, 0.36, 0.24), seed + 1, 7 * s)

def plants(c, k, t, grow):
    sway = lambda j: 6 * math.sin(E.TT * .9 + j)
    # amla tree
    x = POTS[0][0]; pot(c, x, 1.0, 700)
    line(c, [(x, FLOOR - 190), (x + 5, FLOOR - 420 - 60 * grow)], 18, 701, (0.45, 0.3, 0.2), amp=.6)
    for j, (ox, oy, r) in enumerate(((-70, -470, 95), (60, -500, 100), (0, -580, 105))):
        shp(c, ell(x + ox + sway(j), FLOOR + oy - 60 * grow, r, r * .8, 14), (0.35, 0.62, 0.3), 702 + j, 8)
    for j, (ox, oy) in enumerate(((-90, -440), (50, -470), (-10, -560), (90, -540))):
        if k == 4 and j == 1: continue
        shp(c, ell(x + ox + sway(j), FLOOR + oy - 60 * grow, 18, 16, 10), (0.72, 0.84, 0.45), 710 + j, 4, amp=.4)
    # bhringraj bush
    x = POTS[1][0]; pot(c, x, .85, 720)
    for j in range(7):
        a = -math.pi / 2 + (j - 3) * .32
        L = 190 + 40 * grow
        tip = (x + L * math.cos(a) + sway(j), FLOOR - 165 + L * math.sin(a))
        line(c, [(x, FLOOR - 165), tip], 6, 721 + j, (0.3, 0.5, 0.25), amp=.5)
        shp(c, ell(tip[0], tip[1], 22, 40, 10, rot=a + math.pi / 2), (0.4, 0.66, 0.32), 730 + j, 4, amp=.4)
        if j % 2 == 0: dot(c, tip[0], tip[1] - 30, 9, CREAM)
    # hibiscus shrub
    x = POTS[2][0]; pot(c, x, .95, 740)
    for j, (ox, oy, r) in enumerate(((-70, -330, 85), (60, -360, 90), (0, -430, 95))):
        shp(c, ell(x + ox + sway(j + 3), FLOOR + oy - 50 * grow, r, r * .8, 14), (0.3, 0.55, 0.28), 741 + j, 8)
    nfl = 3 + int(3 * grow)
    for j, (ox, oy) in enumerate(((-80, -360), (70, -390), (0, -470), (-30, -310), (100, -330), (40, -440))[:nfl]):
        if k == 6 and j == 2: continue
        cx, cy = x + ox + sway(j + 3), FLOOR + oy - 50 * grow
        for p in range(5):
            a = p * 2 * math.pi / 5
            poly(c, ell(cx + 16 * math.cos(a), cy + 16 * math.sin(a), 17, 12, 8, rot=a)); c.set_source_rgb(0.85, 0.2, 0.25); c.fill()
        dot(c, cx, cy, 6, YEL)

def scene(c, T, k, t):
    night, sp = sky_state(k, t)
    day_sky, night_sky = (0.6, 0.82, 0.92), (0.12, 0.2, 0.36)
    poly(c, [(EDGE, -900), (2600, -900), (2600, FLOOR), (EDGE, FLOOR)]); c.set_source_rgb(*mixc(day_sky, night_sky, night)); c.fill()
    # sun / moon on an arc
    ax = lerp(EDGE + 80, 2000, sp); ay = 650 - 380 * math.sin(math.pi * sp)
    if night < .5: sun(c, ax, ay, 55)
    else: moon(c, ax, ay, 45, bg=mixc(day_sky, night_sky, night))
    if night > .3:
        for j in range(6): star(c, EDGE + 120 + j * 160, 300 + (j % 2) * 120, 12 * night, 760 + j)
    # far city skyline
    for j in range(10):
        bx = EDGE + 20 + j * 120; bh = 220 + 120 * ((j * 37) % 5) / 4
        poly(c, [(bx, 1450 - bh), (bx + 100, 1450 - bh), (bx + 100, 1450), (bx, 1450)]); c.set_source_rgb(*mixc((0.72, 0.84, 0.88), (0.2, 0.26, 0.42), night)); c.fill()
        for w in range(3):
            if night > .4: dot(c, bx + 25 + w * 25, 1450 - bh + 40, 6, YEL)
    # railing
    poly(c, [(EDGE, 1440), (2600, 1440), (2600, 1470), (EDGE, 1470)]); c.set_source_rgb(*dk(PAPER, .9)); c.fill()
    line(c, [(EDGE, 1440), (2600, 1440)], 8, 770, amp=.8)
    for j in range(14): line(c, [(EDGE + 40 + j * 110, 1470), (EDGE + 40 + j * 110, FLOOR)], 7, 771 + j, dk(PAPER, .6), amp=.5)
    # plain wall (left) — the clean backdrop of the hook
    poly(c, [(-900, -900), (EDGE, -900), (EDGE, FLOOR), (-900, FLOOR)]); c.set_source_rgb(*mixc(WALL, dk(WALL, .55), night)); c.fill()
    line(c, [(EDGE, -900), (EDGE, FLOOR)], 14, 780, amp=1)
    # floor tiles
    poly(c, [(-900, FLOOR), (2600, FLOOR), (2600, 3200), (-900, 3200)]); c.set_source_rgb(*mixc((0.86, 0.74, 0.58), (0.4, 0.35, 0.3), night)); c.fill()
    line(c, [(-900, FLOOR), (2600, FLOOR)], 10, 781, amp=1)
    for j in range(-8, 30): line(c, [(j * 120, FLOOR), (j * 120 - 60, 2400)], 4, 782 + j, dk((0.86, 0.74, 0.58), .8), amp=.4)
    grow = ease(t / 2.4) if k == 15 else (1.0 if k == 16 else 0)
    plants(c, k, t, grow)
    # work table with the three powder jars (always there) and the glass bowl
    x0, x1, ty = TABLE
    shp(c, [(x0, ty), (x1, ty), (x1, ty + 34), (x0, ty + 34)], (0.62, 0.44, 0.3), 790, 8)
    for lx in (x0 + 30, x1 - 30): shp(c, [(lx - 11, ty + 34), (lx + 11, ty + 34), (lx + 11, FLOOR), (lx - 11, FLOOR)], (0.55, 0.38, 0.26), 791 + lx, 6)
    for j, (jx, col) in enumerate(JARS):
        open_ = ease((t - .5 - .3 * j) / .5) if k == 3 else (1.0 if k > 3 else 0)
        Hm.tin(c, jx, ty, .62, col, '', 800 + j, open_)
    if k >= 7:
        fill = ease((t - .2) / 2.0) if k == 7 else 1.0
        paste = ease((t - .2) / 2.5) if k == 8 else (1.0 if k > 8 else 0)
        lid = ease((t - .2) / .7) if k == 9 else 0
        bowl(c, BOWL[0], BOWL[1], .75, fill * (0 if k > 10 else 1), paste, lid)
    # shampoo bottle: in her hand-side on the table until she sets it aside
    sa = 1.0 if k < 3 else (1 - ease((t - .3) / .8) if k == 3 else 0)
    if sa > .01:
        c.push_group(); shampoo(c, 1400, ty, .6); c.pop_group_to_source(); c.paint_with_alpha(sa)

def herbs(c, T, k, t):
    """each herb leaves its plant as a character, then dives into the bowl when mixing starts"""
    homes = [(POTS[0][0] + 50, FLOOR - 470), (POTS[1][0], FLOOR - 400), (POTS[2][0], FLOOR - 470)]
    for j in range(3):
        start = 4 + j
        if k < start or k > 8: continue
        if k == start:
            u = ease((t - .2) / .9)
            hx, hy = lerp(homes[j][0], homes[j][0] - 40, u), lerp(homes[j][1], homes[j][1] - 230, u) + sw(8, .4, j)
            sc = lerp(.15, .55, u)
        elif k < 7:
            hx, hy, sc = homes[j][0] - 40, homes[j][1] - 230 + sw(8, .4, j), .55
        else:
            m = ease((t - .2 - .4 * j) / .9) if k == 7 else 1.0
            if k == 8: continue
            hx = lerp(homes[j][0] - 40, BOWL[0] - 50 + 50 * j, m)
            hy = lerp(homes[j][1] - 230, BOWL[1] - 90, m) - 120 * math.sin(math.pi * m)
            sc = lerp(.55, .18, m)
        [amla, bhring, gudhal][j](c, hx, hy, sc, 'happy', 901 + 20 * j)

# camera (x, y, zoom) and girl (x, pose, face, hold)
KEYS = [((600, 1230, 1.55), (GX, 'stand', 1, 'comb')),    # 0 hook: plain wall, comb in hand
        ((600, 1150, 1.25), (GX, 'stand', 1, 'comb')),    # 1
        ((600, 1150, 1.35), (GX, 'stand', 1, 'comb')),    # 2
        ((1180, 1260, .82), (WX, 'stand', 1, None)),     # 3 out onto the balcony
        ((1170, 1240, 1.1), (WX, 'stand', 1, None)),     # 4 amla
        ((1360, 1260, 1.1), (WX, 'stand', 1, None)),     # 5 bhringraj
        ((1560, 1260, 1.05), (WX, 'stand', 1, None)),    # 6 gudhal
        ((1250, 1480, 1.2), (WX, 'stand', 1, None)),     # 7 into the bowl
        ((1290, 1500, 1.35), (WX, 'stand', 1, None)),    # 8 paste
        ((1400, 1050, .8), (WX, 'stand', 1, None)),      # 9 sun crosses the sky
        ((1000, 1190, 1.15), (WX, 'stand', 1, 'head')),  # 10 apply
        ((1000, 1190, 1.15), (WX, 'stand', 1, None)),    # 11 wash
        ((1180, 1270, 1.0), (WX, 'stand', 1, None)),     # 12 mistakes
        ((1180, 1270, 1.0), (WX, 'stand', 1, None)),     # 13
        ((1000, 1150, 1.3), (WX, 'stand', 1, 'ear')),    # 14 patch test
        ((1350, 1150, .72), (WX, 'stand', 1, None)),     # 15 3 months: days and nights
        ((1050, 1170, 1.15), (WX, 'stand', 1, 'comb'))]  # 16 shine in the breeze
MOVE = 1.3

def state(T):
    k = max(j for j, s in enumerate(STARTS) if s <= T)
    u = ease((T - STARTS[k]) / MOVE) if k > 0 else 1.0
    a = KEYS[k - 1] if k > 0 else KEYS[0]; b = KEYS[k]
    cam = tuple(lerp(p, q, u) for p, q in zip(a[0], b[0]))
    cam = (cam[0] + 8 * math.sin(T * .3), cam[1], cam[2] * (1 + .025 * min((T - STARTS[k]) / 4, 1)))
    return k, u, cam, a[1], b[1]

def draw_girl(c, g, k, t, walk=0.0, x=None):
    gx, pose, face, hold = g
    gx = gx if x is None else x
    kind, amt = Hm.hair_state(k, t)
    G.HAIR = mixc(BROWN, GREEN, amt) if kind == 'green' else BROWN
    mood = {0: 'worried', 1: 'sad', 2: 'pain', 12: 'worried', 13: 'worried'}.get(k, 'happy')
    hk = ease((t - .3) / .8) if hold in ('comb', 'ear', 'head') else 0
    if k == 0: hk = 1.0
    G.girl(c, gx, FLOOR, .9, 'stand', face, mood, closed=(k == 11 and t < 2.0), look={3: .7, 4: .8, 5: .8, 6: .8, 7: .8, 8: .8, 9: .6}.get(k, .3),
           hold=hold, step=walk, hand_to_eye=hk)
    hx, hy, s = gx, FLOOR - 690 * .9, .9
    if kind == 'dry':
        for j in range(9):
            a = -math.pi * (.08 + .84 * j / 8); r = 125 * s
            bx, by = hx + r * math.cos(a), hy - 20 * s + r * math.sin(a) * .95
            line(c, [(bx, by), (bx + 20 * math.cos(a) * s + 5 * math.sin(E.TT * 3 + j), by + 26 * math.sin(a) * s), (bx + 34 * math.cos(a) * s, by + 40 * math.sin(a) * s)], 4, 300 + j, BROWN, amp=.6)
    if kind == 'shine' and amt > 0:
        for j in range(3):
            a = -math.pi * (.3 + .2 * j)
            c.arc(hx, hy - 30 * s, (100 + 10 * j) * s, a - .25, a + .1); c.set_source_rgba(1, 1, 1, .85 * amt); c.set_line_width(7); c.stroke()
        for j in range(8):    # hibiscus petals drifting in the breeze
            ph = (E.TT * .25 + j / 8) % 1
            px, py = hx + 500 - 900 * ph, hy - 250 + 120 * math.sin(ph * 6 + j) + 300 * ph
            poly(c, ell(px, py, 14, 9, 8, rot=ph * 6 + j)); c.set_source_rgb(0.85, 0.2, 0.25); c.fill()
    if k == 11:
        mx, my = hx + 40 * s, hy - 300 * s
        shp(c, [(mx - 45, my - 40), (mx + 45, my - 40), (mx + 38, my + 40), (mx - 38, my + 40)], (0.55, 0.75, 0.95), 330, 6)
        for j in range(8):
            ph = (E.TT * 1.3 + j / 8) % 1
            dot(c, mx - 30 + (j % 4) * 20, my + 60 + 200 * ph * s, 8 * (1 - ph * .4), BLUE)

def girl_draw(c, T, k, u, a, b, t):
    if a == b or u >= 1:
        draw_girl(c, b, k, t); return
    x = lerp(a[0], b[0], u); walk = (T * 1.6) % 1 if abs(a[0] - b[0]) > 20 else 0
    hold = b[3] if u > .5 else a[3]
    draw_girl(c, (x, 'stand', 1 if b[0] >= a[0] else -1, hold), k, t, walk=walk)

def mistakes(c, k, t):
    if k not in (12, 13): return
    items = [(1160, 1130), (1360, 1130), (1560, 1130)]
    for j, (x, y) in enumerate(items):
        if k == 12 and j == 2: continue
        if k == 13 and j < 2: al, xk = 1.0, 1.0
        else:
            d0 = 0 if (k == 12 and j == 0) else (1.6 if k == 12 else 0)
            al = ease((t - d0) / .5)
            xk = ease((t - d0 - .4) / .35)
        if al <= 0: continue
        c.push_group()
        shp(c, ell(x, y, 100, 100, 18), CREAM, 400 + j, 8)
        if j == 0: shampoo(c, x, y + 70, .5)
        elif j == 1: kettle(c, x - 25, y + 70, .5)
        else: bowl(c, x, y + 35, .55, steel=True)
        bigx(c, x, y, 66, xk, 410 + j)
        c.pop_group_to_source(); c.paint_with_alpha(al)

def frame(i):
    T = i / FPS; E.TT = T; ink.FR = i // 3
    k, u, cam, a, b = state(T); t = T - STARTS[k]
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
    c.save(); c.translate(540, 960); c.scale(cam[2], cam[2]); c.translate(-cam[0], -cam[1])
    scene(c, T, k, t)
    girl_draw(c, T, k, u, a, b, t)
    herbs(c, T, k, t)
    mistakes(c, k, t)
    gx = lerp(a[0], b[0], u)
    hx, hy, s = gx, FLOOR - 690 * .9, .9
    anc = (hx + 32 * s, hy) if k not in (1, 2, 5, 10, 16) else (hx - 20 * s, hy - 90 * s)
    if k == 14: anc = (hx + 85 * s, hy + 5 * s)
    sx, sy = c.user_to_device(*anc)
    c.restore()
    inset(c, k, t, (sx, sy))
    arr = np.ndarray((H, W, 4), np.uint8, surf.get_data())[..., [2, 1, 0]].astype(np.float32)
    arr = np.clip(arr + GRAIN * .7, 0, 255).astype(np.uint8)
    im = Image.fromarray(arr).convert('RGBA')
    fl = 3 * math.sin(T * 1.1)
    ta = 1.0 if k == 0 else (1 - ease((T - STARTS[1]) / .6) if k == 1 else 0)
    Rm.fade_card(im, 'बाल रूखे, टूटते हैं?', TFONT, P_, W / 2, 360 + fl, ta, 2)
    Rm.fade_card(im, 'हफ़्ते में 1 बार ये लेप!', TFONT, Y_, W / 2, 505 + fl, ta, -2)
    if k > 0 and LABELS[k]:
        Rm.fade_card(im, LABELS[k] if k != 15 else '3 महीने, हफ़्ते में 1-2 बार', LFONT, Y_, W / 2, 320 + fl, ease((t - .5) / .6), (-1.5, 1.5)[k % 2])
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
            frame(int(float(ts) * FPS)).save(f'/tmp/hair2_{float(ts):.2f}.png')
    elif sys.argv[1] == 'thumb':
        frame(0).save(sys.argv[2], quality=93)
    else:
        out = sys.argv[2]; a0, a1 = int(sys.argv[3]), int(sys.argv[4])
        p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                              '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
        for i in range(a0, a1): p.stdin.write(frame(i).tobytes())
        p.stdin.close(); p.wait()
