"""110 aankh v3 — continuity edit: one continuous world, the camera glides left->right between stations,
wider framing (characters smaller), elements drift in (no pops), eyelines lead to the next station, smaller type."""
import sys, math, subprocess
sys.path.insert(0, '/home/claude/studio/projects/110-aankh'); sys.path.insert(0, '/home/claude/studio/projects/109-makhana/style2')
import ink, eye as E
from ink import shp, line, dot, ell, poly, star, sun, moon, calendar, muscle, dk, W, H, PAPER, INK, ORANGE, TEAL, CREAM, SKIN, YEL, RED, GRAIN
from ink2 import card, paste_card, ease, cl, P_, Y_, C_
from eye import eye, cup, phone, bed, zz, nerves, clock, tree, cloth, head, chart, SHOTS as OLD, LABELS, SUBS
import cairo, numpy as np
from PIL import Image, ImageDraw, ImageFont

FPS, TOTAL = 24, 53.4
GAP = 1250                 # world distance between stations (direction: always left -> right)
STARTS = [s[0] for s in OLD]
BG = [s[2] for s in OLD]
N = len(STARTS)

def sx(i): return 540 + i * GAP          # station centre x in world coords

class enter:
    """drift in from the left (direction continuity) with a fade; no scale pops"""
    def __init__(s, c, t, delay=0.0, dur=.7, dist=90):
        s.c, s.k, s.d = c, ease((t - delay) / dur), dist
    def __enter__(s):
        s.c.push_group(); s.c.save(); s.c.translate(-s.d * (1 - s.k), 0); return s.k > .01
    def __exit__(s, *a):
        s.c.restore(); s.c.pop_group_to_source(); s.c.paint_with_alpha(s.k)

def sw(a=1.0, sp=1.0, ph=0.0): return a * math.sin(E.TT * sp * 2 * math.pi + ph)

# ---------- stations (local coords centred on x=540; local time t, may be negative while the camera arrives)
def T0(c, t):   # twitching eye (hero), looks right towards what comes next
    eye(c, 540, 1050, 1.25, open_=.9, look=(.35 + .15 * sw(1, .3), 0), twitch=1.0, mood='wow', sh=dk(ORANGE))
def T1(c, t):
    with enter(c, t, 0): eye(c, 330, 1060, .7, open_=.95, twitch=.6, mood='sad', sh=dk(TEAL), seed=12, look=(-.4, 0))
    with enter(c, t, 1.3): eye(c, 750, 1060, .7, open_=.95, twitch=.6, mood='happy', sh=dk(TEAL), seed=13, look=(.4, 0))
    with enter(c, t, .4): line(c, [(300, 1300), (360, 1360)], 12, 220, RED); line(c, [(360, 1300), (300, 1360)], 12, 221, RED)
    with enter(c, t, 1.7): line(c, [(715, 1330), (745, 1358), (795, 1300)], 12, 222, YEL)
def T2(c, t):   # same hero eye again, muscle highlighted on the lid
    eye(c, 540, 1080, 1.05, open_=.85, sh=dk(PAPER), mood='happy', seed=14, look=(.3, 0))
    with enter(c, t, .8): muscle(c, 540, 905, .45, knot=0, mood='happy', seed=230)
def T3(c, t):
    c.save(); c.translate(4 * math.sin(E.TT * 38), 0)
    muscle(c, 540, 1060, 1.15, knot=.4, mood='pain', sh=dk(ORANGE), seed=240); c.restore()
def T4(c, t):
    with enter(c, t, .1): moon(c, 260, 1050 + sw(8, .3), 70, bg=TEAL)
    with enter(c, t, .6): cup(c, 540, 1100 + sw(8, .3, 1), .68, 'angry', seed=260)
    with enter(c, t, 1.1): phone(c, 820, 1090 + sw(8, .3, 2), .5, 'angry', glow=0, seed=270)
def T5(c, t):
    moon(c, 820, 760, 65, bg=TEAL)
    for j in range(4): star(c, 230 + j * 130, 700 + (j % 2) * 80, 16 * (.7 + .3 * abs(math.sin(E.TT * 1.5 + j))), 280 + j)
    bed(c, 540, 1290, .95, sh=dk(TEAL))
    eye(c, 445, 1135, .45, open_=1.0, look=(sw(1, .25), -.2), mood='sad', seed=15, mouth=False)
def T6(c, t):
    sun(c, 820, 760, 60)
    eye(c, 540, 1090, 1.05, open_=.55 + .1 * sw(1, .35), twitch=.8, mood='angry', sh=dk(ORANGE), seed=16, look=(.3, 0))
def T7(c, t):
    with enter(c, t, 0): cup(c, 360, 1120, .8, 'angry', sh=dk(PAPER), jitter=.6, seed=290)
    with enter(c, t, 1.8): nerves(c, 730, 1060, .7, k=1.0)
def T8(c, t):
    with enter(c, t, 0): phone(c, 360, 1110, .65, 'happy', sh=dk(TEAL), seed=300)
    dry = ease((t - 1.6) / 1.8)
    eye(c, 760, 1040, .65, open_=.75, twitch=.6 * dry, dry=dry, mood='pain' if dry > .5 else 'wow', sh=dk(TEAL), seed=17, look=(-.6, 0))
def T9(c, t):
    eye(c, 540, 1070, 1.05, open_=1.0, mood='happy', sh=dk(ORANGE), seed=18, look=(.25 + .2 * sw(1, .3), 0))
    with enter(c, t, .4): line(c, [(800, 800), (840, 840), (910, 760)], 14, 320, YEL)
def T10(c, t):
    moon(c, 820, 760, 65, bg=TEAL)
    bed(c, 540, 1290, .95, sh=dk(TEAL))
    eye(c, 445, 1135, .45, open_=.0, mood='happy', seed=19, mouth=False); zz(c, 520, 1060, .8)
def T11(c, t):
    for j in range(2):
        with enter(c, t, j * .5): cup(c, 380 + j * 320, 1120 + sw(6, .3, j), .62, 'happy', sh=dk(PAPER), seed=330 + j)
def T12(c, t):
    with enter(c, t, 0): clock(c, 270, 800, 85, speed=1.5)
    shp(c, [(600, 690), (930, 690), (930, 960), (600, 960)], dk(TEAL, .9), 340, 9)
    tree(c, 765, 880, .7)
    look = ease((t - .8) / 1.0)
    eye(c, 470, 1180, .85, open_=1.0, look=(.9 * look, -.9 * look), mood='happy', sh=dk(ORANGE), seed=20)
def T13(c, t):
    down = ease(t / 1.6)
    eye(c, 540, 1120, 1.0, open_=1.0 - .9 * down, mood='happy', sh=dk(TEAL), seed=21)
    cloth(c, 540, 760 + 230 * down, .95)
def T14(c, t):
    with enter(c, t, 0): calendar(c, 520, 1080, 1.1, flip=ease(t / 2.6), sh=dk(PAPER))
    eye(c, 850, 820, .38, open_=.9, twitch=1.0, mood='sad', seed=22, mouth=False)
def T15(c, t):
    with enter(c, t, 0): head(c, 360, 1090, .72, twitch=1.0, sh=dk(ORANGE))
    with enter(c, t, 1.6): chart(c, 790, 1090, .7, sh=dk(ORANGE))
def T16(c, t):
    moon(c, 820, 760, 65, bg=TEAL)
    eye(c, 540, 1120, 1.0, open_=.0, mood='happy', sh=dk(TEAL), seed=23)
    zz(c, 680, 950, 1.0)
    for j, (x, y) in enumerate(((240, 760), (320, 1330), (860, 1320))): E.glint(c, x, y, .8, j)
STATIONS = [T0, T1, T2, T3, T4, T5, T6, T7, T8, T9, T10, T11, T12, T13, T14, T15, T16]
# camera zoom per shot: wide by default; closer only for the hook and the eyelid detail (clear size change)
ZOOM = [1.0, .82, 1.12, .9, .8, .82, .86, .82, .8, .86, .82, .82, .8, .88, .82, .8, .86]
MOVE = .9   # seconds the camera glides between stations

def lerp(a, b, k): return a + (b - a) * k
def mix(c1, c2, k): return tuple(lerp(a, b, k) for a, b in zip(c1, c2))

def camera(T):
    k = max(j for j, s in enumerate(STARTS) if s <= T)
    u = ease((T - STARTS[k]) / MOVE) if k > 0 else 1.0
    x = lerp(sx(k - 1), sx(k), u) if k > 0 else sx(0)
    z = lerp(ZOOM[k - 1], ZOOM[k], u) if k > 0 else ZOOM[0]
    hold = T - STARTS[k]; z *= 1 + .02 * min(hold / 4, 1)          # slow push-in while holding
    x += 14 * math.sin(T * .35)                                     # gentle float
    bg = mix(BG[k - 1], BG[k], u) if k > 0 else BG[0]
    return k, u, x, z, bg

def world(c, T, camx, z, bg):
    c.set_source_rgb(*bg); c.paint()
    c.save(); c.translate(540, 1050); c.scale(z, z); c.translate(-camx, -1050)
    # continuous floor and drifting marks across the whole world
    x0, x1 = camx - 900 / z, camx + 900 / z
    poly(c, [(x0, 1440), (x1, 1440), (x1, 2600), (x0, 2600)]); c.set_source_rgb(*dk(bg, .82)); c.fill()
    line(c, [(x0, 1440), (x1, 1440)], 9, 7, amp=1.0)
    import random
    for j in range(int(x0 // 140) - 1, int(x1 // 140) + 2):
        R = random.Random(j); x = j * 140 + R.uniform(0, 120); y0 = R.uniform(200, 1360)
        y = 200 + (y0 - 200 - T * 18) % 1160
        col = PAPER if j % 4 else YEL
        if j % 3 == 0: dot(c, x, y, 7, col)
        elif j % 3 == 1: line(c, [(x - 12, y), (x + 12, y)], 5, j, col, amp=.5); line(c, [(x, y - 12), (x, y + 12)], 5, j + 9, col, amp=.5)
        else: line(c, [(x - 16, y), (x - 5, y - 8), (x + 5, y + 5), (x + 16, y - 3)], 5, j, col, amp=.5)
    for i in range(N):
        cx = sx(i)
        if abs(cx - camx) > 1300 / z: continue
        # station backdrop shape in its own tone
        n = 9; r0 = 400; rot = T * .05 + i
        P = [(cx + (r0 + 28 * math.sin(q * 2.3 + i)) * math.cos(q * 2 * math.pi / n + rot), 1040 + (r0 + 28 * math.sin(q * 1.7)) * math.sin(q * 2 * math.pi / n + rot)) for q in range(n)]
        poly(c, P); c.set_source_rgba(*dk(BG[i], .85), .9); c.fill()
        c.save(); c.translate(cx - 540, 0)
        STATIONS[i](c, T - STARTS[i] + MOVE * .6)                    # elements start settling while the camera arrives
        c.restore()
    c.restore()

FNT = ImageFont.truetype('/home/claude/studio/fonts/doc/nsd-900.ttf', 54, layout_engine=ImageFont.Layout.RAQM)
LFONT = ImageFont.truetype('/home/claude/studio/fonts/doc/nsd-900.ttf', 54, layout_engine=ImageFont.Layout.RAQM)
TFONT = ImageFont.truetype('/home/claude/studio/fonts/doc/nsd-900.ttf', 70, layout_engine=ImageFont.Layout.RAQM)

def frame(i):
    T = i / FPS; E.TT = T; ink.FR = i // 3
    k, u, camx, z, bg = camera(T)
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
    world(c, T, camx, z, bg)
    a = np.ndarray((H, W, 4), np.uint8, surf.get_data())[..., [2, 1, 0]].astype(np.float32)
    a = np.clip(a + GRAIN * .8, 0, 255).astype(np.uint8)
    im = Image.fromarray(a).convert('RGBA')
    fl = 3 * math.sin(T * 1.1)
    if k == 0:
        paste_card(im, 'आँख फड़क रही है?', TFONT, P_, W / 2, 330 + fl, 1.0, 1.5)
        paste_card(im, 'शगुन नहीं, शरीर बोल रहा!', TFONT, Y_, W / 2, 450 + fl, 1.0, -1.5)
    else:
        # label slides with the camera: old one leaves left, new one arrives from the right
        if LABELS[k]:
            paste_card(im, LABELS[k], LFONT, C_ if BG[k] != PAPER else Y_, W / 2 + 700 * (1 - u), 340 + fl, 1.0, (-1.5, 1.5)[k % 2])
        prev = LABELS[k - 1] if k > 1 else None
        if prev and u < 1:
            paste_card(im, prev, LFONT, C_ if BG[k - 1] != PAPER else Y_, W / 2 - 700 * u, 340 + fl, 1.0, (-1.5, 1.5)[(k - 1) % 2])
        elif k == 1 and u < 1:
            paste_card(im, 'आँख फड़क रही है?', TFONT, P_, W / 2 - 800 * u, 330 + fl, 1.0, 1.5)
            paste_card(im, 'शगुन नहीं, शरीर बोल रहा!', TFONT, Y_, W / 2 - 800 * u, 450 + fl, 1.0, -1.5)
    for s0, e0, txt in SUBS:
        if s0 <= T < e0 + .04:
            dr = ImageDraw.Draw(im); bb = dr.textbbox((0, 0), txt, font=FNT, stroke_width=7)
            dr.text(((W - (bb[2] - bb[0])) / 2 - bb[0], 1490), txt, font=FNT, fill=(0xF4, 0xC5, 0x43), stroke_width=7, stroke_fill=(27, 22, 18))
            break
    return im.convert('RGB')

if __name__ == '__main__':
    if sys.argv[1] == 'stills':
        for ts in sys.argv[2].split(','):
            frame(int(float(ts) * FPS)).save(f'/tmp/eye3_{float(ts):.2f}.png')
    elif sys.argv[1] == 'thumb':
        frame(12).save(sys.argv[2], quality=93)
    else:
        out = sys.argv[2]; a0, a1 = int(sys.argv[3]), int(sys.argv[4])
        p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                              '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
        for i in range(a0, a1): p.stdin.write(frame(i).tobytes())
        p.stdin.close(); p.wait()
