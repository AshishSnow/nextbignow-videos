# Original caricature cast for "the inventor who poisoned the sky" (historical figure as caricature, new design).
# Midgley: bulbous cranium, long narrow jaw, round wire specs, slick centre-parted hair, gold bow tie.
from ink import *
HW, HH = 600, 760   # head canvas
HP = [(300, 92), (382, 98), (452, 132), (500, 196), (518, 276), (510, 348), (494, 410), (474, 470), (446, 538), (410, 598), (366, 646), (324, 670), (278, 670), (236, 646), (192, 598), (156, 538), (128, 470), (108, 410), (92, 348), (84, 276), (102, 196), (150, 132), (220, 98)]
def head_pts(jaw=0.0):
    return [(x, y + (jaw * 70 * (y - 440) / 230 if y > 440 else 0)) for x, y in HP]
def head(expr='neutral', jaw=None):
    """expr: neutral, blink, smug, shock, anger, fear. Returns SVG body (600x760)."""
    if jaw is None: jaw = {'shock': 1.0, 'smug': .25, 'fear': .35}.get(expr, 0.0)
    P = head_pts(jaw); s = ''
    # ears
    for sx in (-1, 1):
        e = ellipse_pts(300 + sx * 200, 360, 34, 52, 16, .06, 3 + sx)
        s += fill(e, SKIN, 11 + sx) + ink(e[2:14] if sx > 0 else e[-14:-2], 3.2, 12 + sx) + ink([(300 + sx * 196, 340), (300 + sx * 210, 372), (300 + sx * 198, 395)], 2.2, 13 + sx, FINE, .8)
    s += fill(P, SKIN, 21)
    # flat shade: hard diagonal split (light from upper left)
    shade = [(400, -50), (700, -50), (700, 900), (250, 900), (300, 560), (350, 380)]
    s += clip(f'hs{expr}', P, fill(shade, SKIN_D, 22, 0) + fill([(70, 120), (220, 70), (190, 190)], SKIN_L, 23, 0, op=.9))
    s += outline(P, 4.4, 24)
    # slick hair cap, centre part, barbed edge
    hair = [(108, 250), (130, 170), (190, 115), (262, 92), (300, 100), (338, 92), (410, 115), (470, 170), (492, 250), (470, 222), (452, 205), (430, 195), (400, 182), (360, 165), (305, 140), (300, 150), (295, 140), (240, 165), (200, 182), (170, 195), (148, 205), (128, 222)]
    s += fill(hair, HAIR, 31, 1.0) + ink([(300, 104), (302, 150)], 3, 32, CREAM_D, .7)
    for k in range(9): x = 150 + k * 37; s += ink([(x, 140 + abs(x - 300) * .2), (x + 14, 120 + abs(x - 300) * .2)], 1.8, 33 + k, '#6b4a36', .7)
    # forehead wrinkle ticks
    s += ''.join(ink([(220 + k * 4, 215 + k * 13), (380 - k * 4, 215 + k * 13)], 2.0, 40 + k, FINE, .55, (.3, .3), 1.4, 6) for k in range(3))
    # brows
    by = {'shock': -26, 'fear': -16, 'anger': 12, 'smug': -6}.get(expr, 0)
    for sx in (-1, 1):
        inner = {'anger': 22, 'fear': -16}.get(expr, 0)
        p = [(300 + sx * 150, 262 + by - (8 if expr == 'smug' and sx > 0 else 0)), (300 + sx * 95, 250 + by), (300 + sx * 40, 262 + by + inner)]
        s += ink(p, 9, 50 + sx, HAIR, 1, (.2, .5), .5)
    # eyes behind round specs
    for sx in (-1, 1):
        ex, ey = 300 + sx * 88, 318
        big = expr in ('shock', 'fear')
        if expr == 'blink':
            s += ink([(ex - 30, ey + 2), (ex, ey + 12), (ex + 30, ey + 2)], 5, 60 + sx)
        else:
            rx, ry = (34, 34) if big else (28, 17)
            s += fill(ellipse_pts(ex, ey, rx, ry, 20), LILAC, 61 + sx, .8)
            pr = 4 if big else (5 if expr == 'anger' else 9)
            s += f'<circle cx="{ex + sx * 2}" cy="{ey + (0 if big else 2)}" r="{pr}" fill="{INK}"/>'
            if not big:  # hooded lid + thick lash line
                s += fill([(ex - 31, ey - 4), (ex, ey - 22), (ex + 31, ey - 4), (ex + 28, ey - 8), (ex, ey - 15), (ex - 28, ey - 8)], SKIN_D, 62 + sx, .6)
                s += ink([(ex - 32, ey - 2), (ex - 10, ey - 15), (ex + 14, ey - 15), (ex + 32, ey - 3)], 6.5, 63 + sx)
            else:
                s += ink([(ex - 34, ey - 6), (ex, ey - 36), (ex + 34, ey - 6)], 3, 64 + sx)
        # stacked bags
        for k in range(2): s += ink([(ex - 24 + k * 4, ey + 30 + k * 11), (ex, ey + 38 + k * 12), (ex + 24 - k * 4, ey + 30 + k * 11)], 2, 66 + sx * 3 + k, FINE, .6)
        # wire spectacles
        s += ink(ellipse_pts(ex, ey, 52, 48, 28) + [ellipse_pts(ex, ey, 52, 48, 28)[0]], 3.4, 70 + sx, INK, 1, (0, 0), .4)
        s += f'<path d="M{ex - 30} {ey - 30} q 10 -8 22 -6" stroke="#ffffff" stroke-opacity=".0"/>'
        s += fill([(ex - 34, ey - 26), (ex - 20, ey - 36), (ex - 16, ey - 30), (ex - 30, ey - 20)], '#ffffff', 72 + sx, .5, op=.55)
    s += ink([(352, 312), (300, 302), (248, 312)], 3, 75)
    s += ink([(140, 315), (110, 300)], 3, 76) + ink([(460, 315), (490, 300)], 3, 77)
    # nose: bulb with nostril ticks
    nose = [(300, 330), (322, 380), (338, 412), (326, 432), (300, 438), (274, 432), (262, 412), (278, 380)]
    s += fill(nose, SKIN_D if False else SKIN, 80, .8) + ink(nose[1:6], 3.4, 81)
    s += fill(ellipse_pts(286, 425, 7, 4, 8), INK, 82, .3) + fill(ellipse_pts(316, 425, 7, 4, 8), INK, 83, .3)
    if expr == 'anger': s += ink([(268, 410), (258, 422)], 3, 84) + ink([(332, 410), (342, 422)], 3, 85)
    # nose-to-jowl folds + jowl
    jy = 60 * jaw
    s += ink([(255, 410), (232, 470 + jy * .5), (226, 520 + jy * .6)], 2.6, 86, FINE, .75) + ink([(345, 410), (368, 470 + jy * .5), (374, 520 + jy * .6)], 2.6, 87, FINE, .75)
    # mouth
    my = 488 + jy * .55
    if expr in ('neutral', 'blink'):
        s += ink([(255, my), (285, my + 6), (320, my + 4), (345, my - 4)], 4, 90)
    elif expr == 'anger':
        s += fill([(226, my - 4), (374, my - 4), (360, my + 34), (240, my + 34)], MOUTH, 91, .6)
        for k in range(8): s += fill([(236 + k * 16, my - 2), (250 + k * 16, my - 2), (250 + k * 16, my + 14), (236 + k * 16, my + 14)], CREAM, 92 + k, .4) + fill([(240 + k * 15, my + 16), (253 + k * 15, my + 16), (253 + k * 15, my + 31), (240 + k * 15, my + 31)], CREAM_D, 120 + k, .4)
        s += ink([(224, my - 6), (300, my - 14), (376, my - 6)], 4.4, 99) + ink([(238, my + 36), (300, my + 42), (362, my + 36)], 3.4, 100)
    else:
        if expr == 'smug': top, bot, l, r_ = my - 8, my + 40, 222, 378
        elif expr == 'shock': top, bot, l, r_ = my - 14, my + 110, 250, 350
        else: top, bot, l, r_ = my - 4, my + 30, 248, 352
        m = [(l, top + 6), (300, top), (r_, top + 6), (r_ - 6, (top + bot) / 2), (300, bot), (l + 6, (top + bot) / 2)]
        if expr == 'smug': m = [(l, top), (300, top + 6), (r_, top - 4), (r_ - 14, top + 20), (300, bot), (l + 12, top + 22)]
        s += fill(m, MOUTH, 101, .8)
        s += clip(f'mc{expr}', m, fill(ellipse_pts(300, bot - 4, 40, 18, 12), TONGUE, 102) +
                  ''.join(fill([(l + 8 + k * ((r_ - l - 16) / 7), top - 2), (l + 8 + (k + 1) * ((r_ - l - 16) / 7) - 2, top - 2), (l + 8 + (k + 1) * ((r_ - l - 16) / 7) - 3, top + 15), (l + 9 + k * ((r_ - l - 16) / 7), top + 15)], CREAM, 103 + k, .3) for k in range(7)) +
                  (''.join(fill([(l + 16 + k * ((r_ - l - 32) / 6), bot - 14), (l + 16 + (k + 1) * ((r_ - l - 32) / 6) - 2, bot - 14), (l + 16 + (k + 1) * ((r_ - l - 32) / 6) - 3, bot + 2), (l + 17 + k * ((r_ - l - 32) / 6), bot + 2)], CREAM_D, 111 + k, .3) for k in range(6)) if expr != 'shock' else ''))
        s += ink(m + m[:1], 4, 120, INK, 1, (0, 0), .5)
        if expr == 'smug': s += ink([(r_ - 4, top - 6), (r_ + 14, top - 18)], 3, 121)
    if expr == 'fear':
        dr = [(470, 230), (484, 262), (478, 276), (462, 276), (456, 262)]; s += fill(dr, '#cfe6ff', 140, .5) + outline(dr, 2.6, 141)
    # chin cleft + stubble dots
    s += ink([(292, 612 + jy), (300, 622 + jy), (308, 612 + jy)], 2.4, 130, FINE, .7)
    s += dots(300, 560 + jy * .8, 70, 30, 40, 131, 1.3, INK, .35) + ticks(300, 230, 90, 30, 10, 132, 1.6, 6, 1.4, FINE, .4)
    return s
def head_svg(expr):
    return svg(HW, HH, head(expr))
BW, BH = 760, 900
def body(arm='down'):
    """suit torso with gold bow tie; neck top at (380, 70). arm: down / up (gesture) / cup (holding beaker)."""
    s = ''
    torso = [(150, 260), (210, 120), (300, 80), (380, 72), (460, 80), (550, 120), (610, 260), (640, 880), (120, 880)]
    s += fill(torso, COB, 201) + clip('tc', torso, fill([(380, 0), (800, 0), (800, 900), (520, 900)], COB_D, 202, 0))
    s += outline(torso, 4.2, 203)
    shirt = [(320, 78), (380, 72), (440, 78), (420, 300), (380, 360), (340, 300)]
    s += fill(shirt, CREAM, 204) + ink(shirt[3:] + shirt[:1], 3, 205)
    for sx in (-1, 1):  # lapels
        lap = [(380 + sx * 60, 78), (380 + sx * 140, 150), (380 + sx * 70, 330), (380 + sx * 8, 360)]
        s += fill(lap, COB_L if sx < 0 else COB_D, 206 + sx) + ink(lap, 3.4, 208 + sx)
    bow = [(330, 92), (378, 112), (330, 140), (322, 116)]; bow2 = [(430, 92), (382, 112), (430, 140), (438, 116)]
    s += fill(bow, GOLD, 211) + fill(bow2, GOLD_D, 212) + fill(ellipse_pts(380, 115, 14, 16, 10), GOLD_D, 213) + outline(bow, 3, 214) + outline(bow2, 3, 215) + outline(ellipse_pts(380, 115, 14, 16, 10), 3, 216)
    s += ticks(250, 600, 70, 220, 26, 217, 2, 8, 1.2, COB_D, .9) + ticks(520, 600, 70, 220, 26, 218, 2, 8, 1.2, '#16245e', .9)
    s += ''.join(f'<circle cx="380" cy="{420 + k * 90}" r="9" fill="{GOLD}" stroke="none"/>' for k in range(3)) + ''.join(ink(ellipse_pts(380, 420 + k * 90, 9, 9, 10), 2.4, 220 + k, INK, 1, (0, 0), .3, closed=True) for k in range(3))
    return s
def hand(x, y, sc=1.0, lit=True, rot=0, seed=300, ring=False):
    """padded mitt-like hand with finger joints, knuckle ticks, short dark nails stopping at fingertips."""
    col = SKIN if lit else SKIN_D; s = f'<g transform="translate({x} {y}) rotate({rot}) scale({sc})">'
    palm = [(-40, -10), (40, -12), (48, 40), (30, 70), (-30, 72), (-48, 40)]
    s += fill(palm, col, seed) + outline(palm, 3.6, seed + 1)
    for k in range(4):
        fx = -33 + k * 22; f = [(fx - 10, -8), (fx + 10, -8), (fx + 11, -48 - (k % 2) * 6), (fx, -58 - (k % 2) * 6), (fx - 11, -48 - (k % 2) * 6)]
        s += fill(f, col, seed + 10 + k) + ink(f[1:] + f[:1], 3, seed + 20 + k)
        s += ink([(fx - 6, -30), (fx + 6, -30)], 1.8, seed + 30 + k, FINE, .7)
        s += fill([(fx - 5, -50 - (k % 2) * 6), (fx + 5, -50 - (k % 2) * 6), (fx + 4, -56 - (k % 2) * 6), (fx - 4, -56 - (k % 2) * 6)], '#5a2a22', seed + 40 + k, .3)
    th = [(42, 20), (70, 0), (84, -16), (78, -26), (60, -14), (40, 0)]
    s += fill(th, col, seed + 50) + ink(th, 3, seed + 51)
    if ring: s += fill([(-14, -14), (2, -14), (2, -6), (-14, -6)], GOLD, seed + 52, .3)
    return s + '</g>'
# ---------- extras
def reporter(expr='neutral', seed=500):
    """short reporter: huge square jaw, fedora with PRESS card, cream trench coat. 520x900."""
    s = ''
    coat = [(110, 470), (180, 400), (340, 400), (410, 470), (440, 900), (80, 900)]
    s += fill(coat, CREAM, seed) + clip(f'rc{seed}', coat, fill([(260, 380), (600, 380), (600, 900), (300, 900)], CREAM_D, seed + 1, 0)) + outline(coat, 4, seed + 2)
    s += ink([(260, 410), (240, 560), (262, 900)], 3, seed + 3)
    hd = [(150, 220), (190, 150), (260, 130), (330, 150), (370, 220), (390, 330), (370, 400), (260, 430), (150, 400), (130, 330)]
    s += fill(hd, SKIN, seed + 4) + clip(f'rh{seed}', hd, fill([(300, 100), (500, 100), (500, 500), (280, 500)], SKIN_D, seed + 5, 0)) + outline(hd, 4.2, seed + 6)
    s += dots(260, 380, 90, 30, 50, seed + 7, 1.5, INK, .45)
    eyes_big = expr == 'shock'
    for sx in (-1, 1):
        ex, ey = 260 + sx * 42, 255
        s += fill(ellipse_pts(ex, ey, 18 if eyes_big else 14, 18 if eyes_big else 9, 14), LILAC, seed + 10 + sx, .6) + f'<circle cx="{ex}" cy="{ey + 1}" r="{3 if eyes_big else 5}" fill="{INK}"/>'
        if not eyes_big: s += ink([(ex - 16, ey - 2), (ex, ey - 9), (ex + 16, ey - 2)], 5, seed + 12 + sx)
        s += ink([(ex - 20, ey - 26 - (10 if eyes_big else 0)), (ex + 18, ey - 22 - (10 if eyes_big else 0))], 7, seed + 14 + sx, HAIR)
    s += ink([(250, 270), (238, 312), (262, 318)], 3.2, seed + 16)
    if expr == 'shock': s += fill(ellipse_pts(260, 372, 30, 26, 14), MOUTH, seed + 17, .6) + outline(ellipse_pts(260, 372, 30, 26, 14), 3.6, seed + 18)
    else: s += ink([(220, 362), (262, 368), (300, 358)], 4, seed + 19)
    hat = [(120, 190), (180, 175), (200, 95), (260, 70), (320, 95), (340, 175), (400, 190), (390, 205), (130, 205)]
    s += fill(hat, '#5b4636', seed + 20) + fill([(198, 150), (322, 150), (330, 178), (190, 178)], INK, seed + 21, .5) + outline(hat, 4, seed + 22)
    card = [(285, 142), (325, 138), (328, 168), (288, 172)]; s += fill(card, CREAM, seed + 23, .4) + outline(card, 2.4, seed + 24)
    s += '<text x="290" y="160" font-family="Inter" font-weight="900" font-size="11" fill="#170b08">PRESS</text>'
    pad = [(330, 560), (420, 540), (432, 660), (342, 676)]; s += fill(pad, CREAM, seed + 25) + outline(pad, 3, seed + 26) + ''.join(ink([(345, 590 + k * 18), (420, 578 + k * 18)], 1.6, seed + 30 + k, FINE, .6) for k in range(4))
    s += hand(330, 640, .7, True, -20, seed + 40) + hand(170, 640, .7, False, 20, seed + 60)
    return s
