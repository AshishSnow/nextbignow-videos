
# ---------- 112 muhasa: pimple-popping. Classic FNH look (bold colour bg, 2 title cards, objects with faces) + smoother motion:
# continuous (interpolated) line boil, eased glides instead of pops, soft crossfades between scenes, persistent set pieces.
import doodle as _dd
TOTAL = 61.9
BGC = dict(s1='F07B5A', s2='F07B5A', s3='9C5BB8', s4='9C5BB8', s5='3A6FB8', s6='2E9E6B', s7='E0A32B', s8='17756B', s9='C0504D', s10='E0617A')
SKIN_C, SKIN_D, DERM = 'F0BE98', 'D99A70', 'F4A9A3'

def _wob_smooth(pts, T, amp=2.2, seed=0):
    """line boil that drifts smoothly (interpolated between 8 fps keys) instead of snapping"""
    f = T * 8; s0 = int(f); k = f - s0; k = k * k * (3 - 2 * k)
    r0 = np.random.default_rng(abs(int(seed)) * 997 + s0); r1 = np.random.default_rng(abs(int(seed)) * 997 + s0 + 1)
    a = r0.normal(0, amp * .7, (len(pts), 2)); b = r1.normal(0, amp * .7, (len(pts), 2)); d = a * (1 - k) + b * k
    return [(x + d[i, 0], y + d[i, 1]) for i, (x, y) in enumerate(pts)]
_dd.wob_pts = _wob_smooth; wob_pts = _wob_smooth

def pcard(fr, txt, x, y, t, size=100, kind=0, rot=0.0):
    """cards glide up and fade in (no pop), then sway gently"""
    if t <= 0: return
    k = eout(t / .45)
    im = card(txt, size, kind); s0 = min(1.0, (W - 110) / im.shape[1])
    put(fr, im, x, y + 40 * (1 - k), s0 * (.94 + .06 * k), k, rot + .5 * math.sin(t * 1.6 + y * .01))

def appear(t, d=0.0, dur=.55): return eout((t - d) / dur)

# ---------- cast
def skin(c, y, T, layers=False, seed=1200):
    """skin surface (and, for the cut-away, the layers below it)"""
    if layers:
        ink(c, DERM, T, [(-60, y + 110), (1140, y + 110), (1140, 1960), (-60, 1960)], seed + 1, 0, amp=.6)
        for j in range(4):   # tiny vessels
            yy = y + 260 + j * 110
            ink(c, None, T, [(-40, yy), (220, yy - 30), (480, yy + 20), (760, yy - 25), (1120, yy + 10)], seed + 10 + j, 4, close=False, amp=1.0)
        ink(c, SKIN_C, T, [(-60, y), (1140, y), (1140, y + 120), (-60, y + 120)], seed, 7, amp=.6)
        for j in range(12): ink(c, None, T, [(40 + j * 90, y + 60), (70 + j * 90, y + 70)], seed + 30 + j, 3, close=False, amp=.4)
    else:
        ink(c, SKIN_C, T, [(-60, y), (1140, y), (1140, 1960), (-60, 1960)], seed, 8, amp=.8)
        for j in range(9): ink(c, None, T, [(60 + j * 120, y + 80 + 40 * (j % 3)), (95 + j * 120, y + 86 + 40 * (j % 3))], seed + 30 + j, 4, close=False, amp=.4)

def pimple(c, x, y, s, T, mood='angry', grow=1.0, halo=1.0, head=1.0, squish=0.0, flat=0.0, seed=1300):
    """red dome sitting on the skin line y; squish = fingers pressing; flat = healed away"""
    if s <= .01: return
    if halo > 0:
        c.save(); c.translate(x, y); c.scale(1, .35)
        c.arc(0, 0, (230 + 20 * math.sin(T * 3)) * s * grow * halo, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(.88, .3, .3, .28 * halo); c.fill()
    h = 170 * s * grow * (1 - .9 * flat) * (1 - .35 * squish); w = 150 * s * grow * (1 + .25 * squish)
    P = [(x - w, y)] + [(x - w + 2 * w * i / 20, y - h * math.sin(math.pi * i / 20) ** .8) for i in range(1, 20)] + [(x + w, y)]
    ink(c, 'E2584F' if flat < .6 else '8A5A44', T, P, seed, 8, amp=.8)
    if head > 0 and flat < .5:
        ink(c, 'FFF3D6', T, ellipse_pts(x, y - h + 26 * s * grow, 44 * s * grow * head, 26 * s * grow * head, 20), seed + 1, 5, amp=.4)
    if flat < .7:
        face2(c, x, y - h * .5, .9 * s * grow * (1 - .3 * squish), mood, T, blink=((int(T * 8) + seed) % 37 == 0))

def bug(c, x, y, s, T, seed=0, mood='angry'):
    wig = 6 * math.sin(T * 5 + seed)
    ink(c, '8E5BB8', T, ellipse_pts(x, y + wig * .3, 34 * s, 22 * s, 18, rot=.4 * math.sin(T * 2 + seed)), seed, 4, amp=.4)
    for sx in (-1, 1): dot_(c, x + sx * 10 * s, y - 3 * s, 4 * s)
    ink(c, None, T, [(x + 30 * s, y), (x + 48 * s, y + wig)], seed + 3, 3, close=False, amp=.3)

def dot_(c, x, y, r, col=(0.12, 0.06, 0.17)):
    c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgb(*col); c.fill()

def sac(c, x, y, s, T, n=7, burst=0.0, deep=0.0, seed=1400):
    """pus pocket under the pimple with bacteria; deep = pushed further down; burst = spilling into the skin"""
    yy = y + 260 * deep
    if burst > 0:
        c.save(); c.translate(x, yy); c.scale(1, .7); c.arc(0, 0, (150 + 220 * burst) * s, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(.85, .25, .25, .25 + .2 * burst); c.fill()
    ink(c, 'F6D36B', T, ellipse_pts(x, yy, 120 * s * (1 + .15 * deep), 150 * s * (1 - .1 * deep), 30), seed, 6, amp=.8)
    R = np.random.default_rng(seed)
    for j in range(n):
        a = j * 2.4 + T * .6; r = (40 + 50 * (j % 3)) * s
        bx = x + r * math.cos(a) * (1 + 1.6 * burst); by = yy + r * .9 * math.sin(a) * (1 + 1.2 * burst) + 80 * burst * (j % 2)
        bug(c, bx, by, .9 * s, T, seed + j)

def finger(c, x, y, s, T, side=1, seed=1500):
    """a big finger coming from the side; (x, y) = fingertip; side=+1 comes from the right"""
    c.save(); c.translate(x, y); c.scale(side * s, s); c.rotate(-.12)
    ink(c, SKIN_C, T, [(0, -55), (520, -70), (520, 70), (0, 55), (-25, 30), (-32, 0), (-25, -30)], seed, 8, amp=.8)
    ink(c, 'F7D5C0', T, [(2, -40), (70, -44), (74, 36), (2, 40), (-14, 20), (-18, 0), (-14, -20)], seed + 1, 5, amp=.5)
    for j in range(3): ink(c, None, T, [(170 + j * 14, -40), (176 + j * 14, 40)], seed + 2 + j, 3, close=False, amp=.4)
    c.restore()

def girl_face(c, x, y, s, T, mood='happy', spots=0.0, tri=0.0, sparkle=0.0, seed=1600):
    c.save(); c.translate(x, y); c.scale(s, s)
    ink(c, '2E1B12', T, [(-250, -120), (-200, -300), (0, -360), (200, -300), (250, -120), (270, 250), (190, 300), (200, -60), (-200, -60), (-190, 300), (-270, 250)], seed, 7, amp=1.0)
    P = ellipse_pts(0, 0, 210, 260, 50)
    ink(c, SKIN_C, T, P, seed + 1, 8, amp=1.0); _shade(c, wob_pts(P, T, 1.0, seed + 1), 'FFE0C8', 'C98A62')
    path(c, wob_pts(P, T, 1.0, seed + 1)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    ink(c, '2E1B12', T, [(-215, -60), (-150, -230), (0, -270), (150, -230), (215, -60), (120, -150), (0, -175), (-120, -150)], seed + 2, 6, amp=.8)
    face2(c, 0, -10, 1.9, mood, T, blink=((int(T * 8) + seed) % 41 == 0))
    ink(c, None, T, [(0, 20), (-14, 80), (10, 86)], seed + 3, 5, close=False, amp=.4)   # nose
    if tri > 0:   # nose-to-mouth danger triangle
        g = .55 + .45 * math.sin(T * 5)
        c.move_to(0, 10); c.line_to(-95, 170); c.line_to(95, 170); c.close_path()
        c.set_source_rgba(.95, .2, .2, .28 * tri * g); c.fill_preserve(); c.set_source_rgba(.85, .1, .1, tri); c.set_line_width(7); c.set_dash([18, 12]); c.stroke(); c.set_dash([])
    for j, (sx, sy, r) in enumerate(((-120, 40, 16), (130, 70, 14), (-60, -120, 12), (70, 140, 13))):
        if spots > j / 4: c.arc(sx, sy, r, 0, 2 * math.pi); c.set_source_rgb(.88, .34, .3); c.fill()
    c.restore()
    if sparkle > 0:
        for j, (ox, oy) in enumerate(((-260, -220), (250, -160), (230, 180), (-240, 160))):
            star(c, x + ox * s, y + oy * s, 34 * sparkle * (.6 + .4 * abs(math.sin(T * 2 + j))), 1650 + j)

def star(c, x, y, r, seed=1):
    P = [(x + (r if i % 2 == 0 else r * .42) * math.cos(i * math.pi / 5 - math.pi / 2), y + (r if i % 2 == 0 else r * .42) * math.sin(i * math.pi / 5 - math.pi / 2)) for i in range(10)]
    path(c, P); c.set_source_rgb(1, .92, .55); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()

def cloth(c, x, y, s, T, seed=1700):
    ink(c, 'FFF3D6', T, [(x - 200 * s, y - 50 * s), (x + 200 * s, y - 60 * s), (x + 190 * s, y + 50 * s), (x - 195 * s, y + 55 * s)], seed, 7, amp=.7)
    for j in range(3): ink(c, None, T, [(x - 190 * s, y - 20 * s + j * 28 * s), (x + 190 * s, y - 28 * s + j * 28 * s)], seed + 1 + j, 3, close=False, amp=.4)
    for j in range(3):
        ph = (T * .45 + j / 3) % 1; wx = x + (j - 1) * 90 * s
        c.move_to(wx, y - 80 * s - 120 * ph * s)
        c.curve_to(wx + 20 * s, y - 110 * s - 120 * ph * s, wx - 20 * s, y - 140 * s - 120 * ph * s, wx, y - 170 * s - 120 * ph * s)
        c.set_source_rgba(1, 1, 1, .85 * (1 - ph)); c.set_line_width(7 * s); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()

def bubbles(c, x, y, T, k=1.0, n=12, spread=260, seed=1750):
    for j in range(n):
        ph = (T * .35 + j / n) % 1; a = j * 2.4
        bx = x + spread * math.cos(a) * (.4 + .6 * ((j * 37) % 10) / 10); by = y + spread * .5 * math.sin(a) - 120 * ph
        r = (14 + 14 * ((j * 13) % 5) / 4) * k
        c.arc(bx, by, r, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, .75 * (1 - ph * .6)); c.fill_preserve()
        c.set_source_rgba(.2, .4, .6, .8 * (1 - ph * .6)); c.set_line_width(3); c.stroke()

def facewash(c, x, y, s, T, seed=1780):
    ink(c, '7FC4E8', T, [(x - 60 * s, y - 170 * s), (x + 60 * s, y - 170 * s), (x + 70 * s, y + 130 * s), (x - 70 * s, y + 130 * s)], seed, 7, amp=.6)
    ink(c, 'FFFFFF', T, [(x - 26 * s, y - 230 * s), (x + 26 * s, y - 230 * s), (x + 26 * s, y - 170 * s), (x - 26 * s, y - 170 * s)], seed + 1, 5, amp=.4)
    ink(c, 'FFFFFF', T, [(x - 45 * s, y - 40 * s), (x + 45 * s, y - 40 * s), (x + 45 * s, y + 50 * s), (x - 45 * s, y + 50 * s)], seed + 2, 4, amp=.4)
    face2(c, x, y + 5 * s, .55 * s, 'happy', T)

def pillow(c, x, y, s, T, fresh=1.0, seed=1800):
    col = 'FFFFFF' if fresh > .5 else 'D8C9A8'
    P = [(x - 230 * s, y - 90 * s), (x, y - 110 * s), (x + 230 * s, y - 90 * s), (x + 250 * s, y), (x + 230 * s, y + 90 * s), (x, y + 105 * s), (x - 230 * s, y + 90 * s), (x - 250 * s, y)]
    ink(c, col, T, P, seed, 8, amp=.8)
    if fresh < .5:
        for j in range(5): dot_(c, x - 150 * s + j * 70 * s, y + (20 if j % 2 else -30) * s, 9 * s, (.6, .5, .35))
    else:
        for j in range(3): star(c, x - 120 * s + j * 120 * s, y - 10 * s, 16 * s * (.7 + .3 * abs(math.sin(T * 2 + j))), 1810 + j)
    face2(c, x, y + 10 * s, .8 * s, 'happy' if fresh > .5 else 'sad', T)

def doc_board(c, x, y, s, T, seed=1850):
    ink(c, 'FFFFFF', T, [(x - 130 * s, y - 170 * s), (x + 130 * s, y - 170 * s), (x + 130 * s, y + 170 * s), (x - 130 * s, y + 170 * s)], seed, 7, amp=.6)
    ink(c, '8A6A4A', T, [(x - 55 * s, y - 195 * s), (x + 55 * s, y - 195 * s), (x + 55 * s, y - 150 * s), (x - 55 * s, y - 150 * s)], seed + 1, 5, amp=.4)
    ink(c, 'E2584F', T, [(x - 20 * s, y - 100 * s), (x + 20 * s, y - 100 * s), (x + 20 * s, y - 60 * s), (x + 60 * s, y - 60 * s), (x + 60 * s, y - 20 * s), (x + 20 * s, y - 20 * s), (x + 20 * s, y + 20 * s), (x - 20 * s, y + 20 * s), (x - 20 * s, y - 20 * s), (x - 60 * s, y - 20 * s), (x - 60 * s, y - 60 * s), (x - 20 * s, y - 60 * s)], seed + 2, 4, amp=.3)
    for j in range(3): ink(c, None, T, [(x - 90 * s, y + 60 * s + j * 32 * s), (x + 90 * s, y + 60 * s + j * 32 * s)], seed + 3 + j, 4, close=False, amp=.3)
    face2(c, x + 70 * s, y + 120 * s, .35 * s, 'happy', T)

SY = 1300   # skin line for the pimple scenes

# ---------- scenes
def scene_s1(fr, t, T):   # hook (0-3.85)
    fr[:] = bg(BGC['s1']); s, c = layer()
    skin(c, SY, T)
    pimple(c, CX, SY, 1.65, T, 'squint', head=1)
    finger(c, 215 - 25 * math.sin(T * 1.2), SY - 150, .85, T, side=-1)
    finger(c, 865 + 25 * math.sin(T * 1.2), SY - 150, .85, T, side=1, seed=1510)
    comp(fr, s)
    title(fr, 'मुहासा फोड़ते हो?', t + 2, 0, 112); title2(fr, 'दाग छोड़ जाता है!', t + 2, 3, 108)

def scene_s2(fr, t, T):   # people squeeze thinking it'll heal (3.85-9.3)
    fr[:] = bg(BGC['s2']); s, c = layer()
    skin(c, SY, T)
    press = ease((t - 1.2) / 1.6) * (.85 + .15 * math.sin(T * 6) if t > 2.8 else 1)
    gap = lerp(360, 215, press)
    pimple(c, CX, SY, 1.5, T, 'pain' if press > .4 else 'squint', squish=press)
    finger(c, CX - gap, SY - 130, .85, T, side=-1); finger(c, CX + gap, SY - 130, .85, T, side=1, seed=1510)
    if press > .3:
        for j in range(5):   # strain lines
            a = -math.pi * (.2 + .15 * j); r = 230 + 20 * math.sin(T * 9 + j)
            ink(c, None, T, [(CX + r * math.cos(a), SY - 150 + r * .6 * math.sin(a)), (CX + (r + 50) * math.cos(a), SY - 150 + (r + 50) * .6 * math.sin(a))], 1900 + j, 6, close=False, amp=.4)
    comp(fr, s)
    title(fr, 'दबाया तो जल्दी ठीक?', t + .2, 0, 100)
    if t > 3.4: title2(fr, 'उल्टा होता है', t - 3.4, 3, 108)

def scene_s3(fr, t, T):   # inside: pus + bacteria (9.3-14.35)
    fr[:] = bg(BGC['s3']); s, c = layer()
    y = 1000
    skin(c, y, T, layers=True)
    pimple(c, CX, y, 1.0, T, 'squint', halo=0)
    sac(c, CX, y + 260, 1.0 * appear(t, .2, .8) + .01, T, n=int(1 + 7 * appear(t, 1.8, 1.2)))
    comp(fr, s)
    title(fr, 'अंदर क्या है?', t + .2, 0, 112)
    if t > 2.0: pcard(fr, 'पस + बैक्टीरिया', CX, 1560, t - 2.0, 64, 2, -2)

def scene_s4(fr, t, T):   # squeeze: a little out, rest goes deeper (14.35-20.75)
    fr[:] = bg(BGC['s4']); s, c = layer()
    y = 1000
    skin(c, y, T, layers=True)
    press = ease((t - .3) / 1.2)
    deep = ease((t - 3.4) / 1.8)
    sac(c, CX, y + 260, 1.0, T, n=8, deep=deep, burst=ease((t - 4.4) / 1.4))
    pimple(c, CX, y, 1.0, T, 'pain', halo=0, squish=press, head=1 - ease((t - 1.6) / .6))
    gap = lerp(330, 175, press)
    finger(c, CX - gap, y - 90, .8, T, side=-1); finger(c, CX + gap, y - 90, .8, T, side=1, seed=1510)
    if 1.6 < t < 3.6:   # a little squirts out
        u = (t - 1.6) / 2.0
        for j in range(4): c.arc(CX + (j - 1.5) * 26, y - 150 - 160 * u + 120 * u * u, 13, 0, 2 * math.pi); c.set_source_rgb(.97, .85, .45); c.fill()
    if t > 3.4:   # arrows down: pushed deeper
        k = appear(t, 3.4, .5)
        for j, dx in enumerate((-170, 170)):
            ink(c, 'FFFFFF', T, [(CX + dx - 18, y + 140), (CX + dx + 18, y + 140), (CX + dx + 18, y + 140 + 200 * k), (CX + dx + 40, y + 140 + 200 * k), (CX + dx, y + 190 + 200 * k), (CX + dx - 40, y + 140 + 200 * k), (CX + dx - 18, y + 140 + 200 * k)], 1950 + j, 5, amp=.4)
    comp(fr, s)
    title(fr, 'थोड़ा बाहर…', t + .2, 0, 112)
    if t > 3.4: title2(fr, 'बाकी और अंदर!', t - 3.4, 3, 112)

def scene_s5(fr, t, T):   # swelling, bigger, then dark mark / pit (20.75-28.7)
    fr[:] = bg(BGC['s5']); s, c = layer()
    skin(c, SY, T)
    grow = 1 + .5 * ease(t / 1.6)
    heal = ease((t - 3.6) / 2.4)
    pimple(c, CX, SY, 1.1, T, 'angry' if heal < .5 else 'sad', grow=lerp(grow, 1.0, heal), halo=1 - heal, flat=heal)
    if heal > .6:   # the pit left behind
        k = (heal - .6) / .4
        c.save(); c.translate(CX + 220, SY + 4); c.scale(1, .35); c.arc(0, 0, 70 * k, 0, math.pi); c.restore()
        c.set_source_rgb(*h2('B9805C')[:3]); c.fill()
    comp(fr, s)
    title(fr, 'सूजन, बड़ा दाना', t + .2, 0, 108)
    if t > 3.6: title2(fr, 'फिर काला निशान', t - 3.6, 3, 108)

def scene_s6(fr, t, T):   # danger triangle (28.7-36.4)
    fr[:] = bg(BGC['s6']); s, c = layer()
    girl_face(c, CX, 1150, 1.0, T, 'worried' if False else 'sad', tri=appear(t, .6, .8))
    if t > 3.4:
        k = appear(t, 3.4, .4); big_x(c, CX + 260, 1250, 90 * k, k)
    comp(fr, s)
    title(fr, 'नाक से होंठ तक', t + .2, 0, 112)
    if t > 3.4: title2(fr, 'कभी मत छेड़ो', t - 3.4, 3, 112)

def scene_s7(fr, t, T):   # warm cloth -> face wash twice -> fresh pillow cover (36.4-45.9)
    fr[:] = bg(BGC['s7']); s, c = layer()
    if t < 2.7:
        skin(c, SY, T)
        pimple(c, CX, SY, 1.0, T, 'happy', halo=.6 - .4 * ease(t / 2.5))
        k = appear(t, .1, .9); cloth(c, CX, lerp(700, SY - 230, k), 1.0, T)
        comp(fr, s); title(fr, 'गुनगुनी सिकाई', t + .2, 0, 112)
    elif t < 6.4:
        u = t - 2.7
        girl_face(c, 420, 1150, .8, T, 'happy')
        facewash(c, 830, 1230, 1.0, T)
        bubbles(c, 420, 1230, T, k=appear(u, .3, .6))
        sun(c, 760, 820, 46, T); moon(c, 920, 830, 40, T)
        comp(fr, s); title(fr, 'दिन में 2 बार फ़ेसवॉश', u + .2, 0, 96)
    else:
        u = t - 6.4
        fresh = ease((u - .6) / .8)
        pillow(c, CX, 1200, 1.3, T, fresh=fresh)
        comp(fr, s); title(fr, 'तकिए का कवर बदलो', u + .2, 0, 104)

def scene_s8(fr, t, T):   # settles by itself (45.9-50.5)
    fr[:] = bg(BGC['s8']); s, c = layer()
    skin(c, SY, T)
    d = ease(t / 4.0)
    pimple(c, CX, SY, 1.0, T, 'happy', grow=1 - .55 * d, halo=.3 * (1 - d), head=1 - d, flat=max(0, d - .5) * 1.6)
    calendar(c, 870, 840, .55, T, min(5, 1 + int(t * 1.1)))
    comp(fr, s)
    title(fr, 'कुछ दिनों में', t + .2, 0, 112);
    if t > 1.2: title2(fr, 'अपने आप बैठ जाता', t - 1.2, 3, 100)

def scene_s9(fr, t, T):   # big painful, again and again -> skin doctor (50.5-56.6)
    fr[:] = bg(BGC['s9']); s, c = layer()
    skin(c, SY, T)
    for j, (dx, sc) in enumerate(((-280, .75), (0, 1.0), (280, .8))):
        k = appear(t, .2 + .35 * j, .6)
        pimple(c, CX + dx, SY, sc * k + .01, T, 'pain', grow=1.2, seed=1300 + j * 7)
    if t > 3.6: doc_board(c, CX, 800, .9 * appear(t, 3.6, .6) + .01, T)
    comp(fr, s)
    title(fr, 'बड़े, दर्द वाले, बार-बार?', t + .2, 0, 92)
    if t > 3.6: pcard(fr, 'स्किन डॉक्टर', CX, 1530, t - 3.6, 64, 2, -2)

def scene_s10(fr, t, T):   # payoff (56.6-61.9)
    fr[:] = bg(BGC['s10']); s, c = layer()
    girl_face(c, CX, 1150, 1.05, T, 'happy', sparkle=appear(t, .8, .8))
    k = appear(t, .2, 1.2)   # fingers wave goodbye and leave
    finger(c, lerp(260, -300, k), 1320 + 20 * math.sin(T * 3), .7, T, side=-1)
    finger(c, lerp(820, 1380, k), 1320 + 20 * math.sin(T * 3 + 1), .7, T, side=1, seed=1510)
    comp(fr, s)
    title(fr, 'कम छुओ', t + .2, 0, 120); title2(fr, 'साफ़ चेहरा!', t - .4, 3, 120)
