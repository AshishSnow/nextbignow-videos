"""110 aankh v4 — ONE room, everything already there. The eye-character lives in it and moves a little;
the camera only breathes (gentle zoom in/out to what we're talking about). Window turns night<->day."""
import sys, math, subprocess
sys.path.insert(0, '/home/claude/studio/projects/110-aankh'); sys.path.insert(0, '/home/claude/studio/projects/109-makhana/style2')
import ink, eye as E
from ink import shp, line, dot, ell, poly, star, sun, moon, calendar, muscle, dk, W, H, PAPER, INK, ORANGE, TEAL, CREAM, SKIN, YEL, RED, GRAIN
from ink2 import card, paste_card, ease, cl, P_, Y_, C_
from eye import eye, cup, phone, bed, zz, nerves, clock, tree, cloth, head, chart, LABELS, SUBS
import cairo, numpy as np
from PIL import Image, ImageDraw, ImageFont

FPS, TOTAL = 24, 53.4
STARTS = [0.0, 3.75, 6.7, 9.65, 12.1, 14.25, 17.1, 20.0, 24.3, 29.7, 31.4, 33.0, 35.0, 38.25, 42.9, 45.6, 49.2]

def lerp(a, b, k): return a + (b - a) * k
def mixc(c1, c2, k): return tuple(lerp(a, b, k) for a, b in zip(c1, c2))
def sw(a=1.0, sp=1.0, ph=0.0): return a * math.sin(E.TT * sp * 2 * math.pi + ph)

# ---------- key states per shot: camera (x, y, zoom), eye spot, night(0/1)
HOME, BED, DESK, WIN = (540, 1150), (150, 1575), (930, 1330), (380, 1020)
#        cam x, cam y, zoom, eye pos, eye scale, night
KEYS = [(540, 1110, 1.4, HOME, .8, 0),   # 0 hook: close on the eye
        (540, 1010, 1.0, HOME, .8, 0),    # 1 superstition bubble
        (540, 1020, 2.0, HOME, .8, 0),    # 2 eyelid muscle (closer)
        (540, 1020, 2.0, HOME, .8, 0),    # 3 tired muscle
        (560, 1120, .72, HOME, .8, 0),    # 4 pull back: whole room, 3 culprits glow
        (280, 1540, 1.1, BED, .4, 1),     # 5 night, awake in bed
        (540, 1150, 1.05, HOME, .8, 0),   # 6 day, grumpy
        (960, 1420, 1.15, DESK, .45, 0),  # 7 tea
        (1030, 1420, 1.15, DESK, .45, 0), # 8 phone
        (560, 1120, .8, HOME, .8, 0),     # 9 fix
        (280, 1540, 1.1, BED, .4, 1),     # 10 sleep
        (960, 1420, 1.15, DESK, .45, 0),  # 11 two cups
        (330, 820, 1.0, WIN, .55, 0),     # 12 20-20-20 at the window
        (540, 1090, 1.2, HOME, .8, 0),    # 13 warm cloth
        (900, 700, 1.2, HOME, .8, 0),     # 14 calendar on the wall
        (1080, 900, 1.1, HOME, .8, 0),    # 15 eye chart + mirror
        (560, 1120, .72, BED, .4, 1)]     # 16 wide, night, sleeping
MOVE = 1.3

def state(T):
    k = max(j for j, s in enumerate(STARTS) if s <= T)
    u = ease((T - STARTS[k]) / MOVE) if k > 0 else 1.0
    a, b = KEYS[k - 1] if k > 0 else KEYS[0], KEYS[k]
    cam = (lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u) * (1 + .025 * min((T - STARTS[k]) / 4, 1)))
    hop = math.sin(math.pi * u) * 60 if a[3] != b[3] else 0
    ep = (lerp(a[3][0], b[3][0], u), lerp(a[3][1], b[3][1], u) - hop)
    es = lerp(a[4], b[4], u)
    night = lerp(a[5], b[5], u)
    return k, u, cam, ep, es, night

# ---------- the room (always drawn, everything present)
SKY_D, SKY_N = (0.55, 0.78, 0.86), dk(TEAL, .7)
def room(c, T, k, t, night, ep, es):
    # wall + floor
    poly(c, [(-900, -900), (2000, -900), (2000, 1750), (-900, 1750)]); c.set_source_rgb(*mixc(PAPER, dk(PAPER, .7), night)); c.fill()
    for j in range(-6, 16):   # wallpaper stripes
        x = j * 130; poly(c, [(x, -900), (x + 40, -900), (x + 40, 1750), (x, 1750)]); c.set_source_rgba(*dk(PAPER, .9), .35); c.fill()
    poly(c, [(-900, 1750), (2000, 1750), (2000, 3200), (-900, 3200)]); c.set_source_rgb(*mixc(ORANGE, dk(ORANGE, .6), night)); c.fill()
    line(c, [(-900, 1750), (2000, 1750)], 10, 1, amp=1)
    # window with sky (night <-> day), tree, moon/sun
    wx, wy, ww, wh = 60, 380, 420, 460
    poly(c, [(wx, wy), (wx + ww, wy), (wx + ww, wy + wh), (wx, wy + wh)]); c.set_source_rgb(*mixc(SKY_D, SKY_N, night)); c.fill()
    c.save(); poly(c, [(wx, wy), (wx + ww, wy), (wx + ww, wy + wh), (wx, wy + wh)]); c.clip()
    if night > .5:
        moon(c, wx + 300, wy + 130, 55, bg=mixc(SKY_D, SKY_N, night))
        for j in range(4): star(c, wx + 70 + j * 90, wy + 70 + (j % 2) * 60, 12 * (.7 + .3 * abs(math.sin(T * 1.5 + j))), 40 + j)
    else:
        sun(c, wx + 310, wy + 120 + 60 * night, 45)
    tree(c, wx + 140, wy + 360, .7)
    c.restore()
    shp(c, [(wx, wy), (wx + ww, wy), (wx + ww, wy + wh), (wx, wy + wh)], None, 2, 14)
    line(c, [(wx + ww / 2, wy), (wx + ww / 2, wy + wh)], 9, 3); line(c, [(wx, wy + wh / 2), (wx + ww, wy + wh / 2)], 9, 4)
    # wall clock, calendar, eye chart
    clock(c, 640, 330, 75, speed=1.0 if k != 12 else 3.0)
    calendar(c, 930, 560, .5, flip=ease((t - .5) / 2.5) if k == 14 else (1.0 if k > 14 else .25))
    chart(c, 1200, 920, .42)
    # bed
    bed(c, 300, 1690, 1.0)
    # desk with cups + phone + lamp
    shp(c, [(760, 1560), (1300, 1560), (1300, 1600), (760, 1600)], dk(ORANGE, .7), 10, 9)
    for lx in (790, 1270): shp(c, [(lx - 12, 1600), (lx + 12, 1600), (lx + 12, 1750), (lx - 12, 1750)], dk(ORANGE, .6), 11 + lx, 7)
    shp(c, [(1230, 1560), (1250, 1560), (1250, 1410), (1230, 1410)], INK, 20, 4); shp(c, [(1180, 1410), (1300, 1410), (1270, 1340), (1210, 1340)], YEL, 21, 7)
    ncups = 4 if k < 11 else 2
    for j in range(ncups):
        vis = 1.0 if k != 11 or j < 2 else 1 - ease(t / 1.2)
        if vis <= .02: continue
        c.push_group()
        cup(c, 820 + j * 75, 1510, .28, 'angry' if (k in (4, 7) and j == 0) else 'happy', seed=500 + j, steam=(j == 0), jitter=(1 if k == 7 and j == 0 else 0))
        c.pop_group_to_source(); c.paint_with_alpha(vis)
    phone(c, 1130, 1495, .2, 'angry' if k in (4, 8) else 'happy', glow=1.0 if k == 8 else 0, seed=520)
    # culprit glow rings during the reveal (shot 4) — already-present things light up, nothing pops
    if k == 4:
        for j, (gx, gy, r) in enumerate(((wx + ww / 2, wy + wh / 2, 300), (880, 1500, 130), (1130, 1495, 110))):
            g = ease((t - .3 - .6 * j) / .5)
            if g > 0:
                c.arc(gx, gy, r * (1 + .04 * math.sin(T * 4)), 0, 6.29); c.set_source_rgba(*YEL, .9 * g); c.set_line_width(12); c.stroke()

def hero(c, T, k, t, ep, es, night):
    x, y = ep
    if k in (5, 10, 16) or (night > .5 and ep == BED):
        mood = 'sad' if k == 5 else 'happy'
        eye(c, x, y, es, open_=1.0 if k == 5 else 0.0, look=(sw(1, .25), -.2) if k == 5 else (0, 0), mood=mood, seed=15, mouth=False)
        if k in (10, 16): zz(c, x + 140, y - 140, .7)
        return
    tw = {0: 1.0, 1: .6, 2: .3, 3: 1.0, 6: .8, 8: .6 * ease((t - 1.6) / 1.8), 14: 1.0, 15: 1.0}.get(k, 0)
    look = (.3 + .15 * sw(1, .3), 0)
    if k == 12: lk = ease((t - .8) / 1.0); look = (-.9 * lk, -.5 * lk)
    if k == 7: look = (.8, .4)
    if k == 8: look = (.9, .3)
    if k == 14: look = (.9, -.6)
    if k == 15: look = (.9, -.3)
    mood = {0: 'wow', 1: 'happy', 3: 'pain', 6: 'angry', 8: 'pain' if t > 2 else 'wow', 9: 'happy', 14: 'sad', 15: 'sad'}.get(k, 'happy')
    op = .55 + .1 * sw(1, .35) if k == 6 else (1.0 - .9 * ease((t - .4) / 1.6) if k == 13 else .9)
    eye(c, x, y + sw(8, .35), es, open_=op, look=look, twitch=tw, dry=ease((t - 1.6) / 1.8) if k == 8 else 0, mood=mood, sh=None, seed=10)
    if k in (2, 3):   # the lid muscle, glowing on the same eye
        c.save(); c.translate(x, y - 150 * es)
        if k == 3: c.translate(3 * math.sin(T * 38), 0)
        muscle(c, 0, 0, .3 * es / .8, knot=0 if k == 2 else .4, mood='happy' if k == 2 else 'pain', seed=230); c.restore()
    if k == 1:        # thought bubble: left = bad, right = good
        g = ease((t - .2) / .6)
        if g > 0:
            c.push_group()
            bx, by = x + 10, y - 330
            shp(c, ell(bx, by, 260, 130, 20), CREAM, 600, 9)
            dot(c, x + 120, y - 190, 18, CREAM); dot(c, x + 150, y - 150, 10, CREAM)
            eye(c, bx - 120, by, .3, open_=.95, twitch=.6, mood='sad', seed=601, mouth=False)
            eye(c, bx + 120, by, .3, open_=.95, twitch=.6, mood='happy', seed=602, mouth=False)
            line(c, [(bx - 150, by + 70), (bx - 90, by + 110)], 9, 603, RED); line(c, [(bx - 90, by + 70), (bx - 150, by + 110)], 9, 604, RED)
            if t > 1.6: line(c, [(bx + 95, by + 90), (bx + 115, by + 108), (bx + 150, by + 70)], 9, 605, YEL)
            c.pop_group_to_source(); c.paint_with_alpha(g)
    if k == 7 and t > 1.8: nerves(c, x - 10, y - 250, .45, k=ease((t - 1.8) / .8))
    if k == 9: line(c, [(x + 170, y - 190), (x + 200, y - 160), (x + 260, y - 230)], 12, 320, YEL)
    if k == 13: cloth(c, x, y - 360 + 230 * ease((t - .2) / 1.6), .6)
    if k == 15 and t > .8:   # mirror on the wall shows the whole face twitching
        g = ease((t - .8) / .8)
        c.push_group(); head(c, 960, 930, .3, twitch=1.0); c.pop_group_to_source(); c.paint_with_alpha(g)

TFONT = ImageFont.truetype('/home/claude/studio/fonts/doc/nsd-900.ttf', 70, layout_engine=ImageFont.Layout.RAQM)
LFONT = ImageFont.truetype('/home/claude/studio/fonts/doc/nsd-900.ttf', 54, layout_engine=ImageFont.Layout.RAQM)
FNT = ImageFont.truetype('/home/claude/studio/fonts/doc/nsd-900.ttf', 54, layout_engine=ImageFont.Layout.RAQM)

def fade_card(im, txt, font, fill, cx, cy, a, rot):
    if a <= .02: return
    cd = card(txt, font, fill).rotate(rot, expand=True, resample=Image.BICUBIC)
    if a < 1: al = cd.getchannel('A').point(lambda v: int(v * a)); cd = cd.copy(); cd.putalpha(al)
    im.alpha_composite(cd, (int(cx - cd.width / 2), int(cy - cd.height / 2)))

def frame(i):
    T = i / FPS; E.TT = T; ink.FR = i // 3
    k, u, cam, ep, es, night = state(T); t = T - STARTS[k]
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
    c.translate(540, 960); c.scale(cam[2], cam[2]); c.translate(-cam[0], -cam[1])
    room(c, T, k, t, night, ep, es)
    hero(c, T, k, t, ep, es, night)
    a = np.ndarray((H, W, 4), np.uint8, surf.get_data())[..., [2, 1, 0]].astype(np.float32)
    a = np.clip(a + GRAIN * .8, 0, 255).astype(np.uint8)
    im = Image.fromarray(a).convert('RGBA')
    fl = 3 * math.sin(T * 1.1)
    ta = 1.0 if k == 0 else (1 - ease((T - STARTS[1]) / .6) if k == 1 else 0)
    fade_card(im, 'आँख फड़क रही है?', TFONT, P_, W / 2, 330 + fl, ta, 1.5)
    fade_card(im, 'शगुन नहीं, शरीर बोल रहा!', TFONT, Y_, W / 2, 450 + fl, ta, -1.5)
    if k > 0 and LABELS[k]:
        fade_card(im, LABELS[k], LFONT, Y_, W / 2, 330 + fl, ease((t - .5) / .6), (-1.5, 1.5)[k % 2])
    if k > 1 and LABELS[k - 1] and t < .5:
        fade_card(im, LABELS[k - 1], LFONT, Y_, W / 2, 330 + fl, 1 - ease(t / .4), (-1.5, 1.5)[(k - 1) % 2])
    for s0, e0, txt in SUBS:
        if s0 <= T < e0 + .04:
            dr = ImageDraw.Draw(im); bb = dr.textbbox((0, 0), txt, font=FNT, stroke_width=7)
            dr.text(((W - (bb[2] - bb[0])) / 2 - bb[0], 1490), txt, font=FNT, fill=(0xF4, 0xC5, 0x43), stroke_width=7, stroke_fill=(27, 22, 18))
            break
    return im.convert('RGB')

if __name__ == '__main__':
    if sys.argv[1] == 'stills':
        for ts in sys.argv[2].split(','):
            frame(int(float(ts) * FPS)).save(f'/tmp/room_{float(ts):.2f}.png')
    elif sys.argv[1] == 'thumb':
        frame(12).save(sys.argv[2], quality=93)
    else:
        out = sys.argv[2]; a0, a1 = int(sys.argv[3]), int(sys.argv[4])
        p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                              '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
        for i in range(a0, a1): p.stdin.write(frame(i).tobytes())
        p.stdin.close(); p.wait()
