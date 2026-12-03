# Sets in depth layers. Interiors: cool cobalt room, one warm shaft of light split by a hard diagonal edge.
from ink import *
SW, SH = 1400, 2200   # set canvas (bigger than frame so the camera can drift)
def press_back(seed=700):
    """1924 lab/press room back wall: masonry courses, tall window throwing a warm shaft, flask shelf."""
    s = f'<rect width="{SW}" height="{SH}" fill="{COB_D}"/>'
    # masonry courses with broken lines + cracks
    for r in range(28):
        y = 60 + r * 62; s += ink([(0, y), (SW * .35, y + 3), (SW * .6, y - 2), (SW, y + 2)], 2.4, seed + r, '#16245e', .8, (.02, .02), 1.6, 5)
        off = (r % 2) * 70
        for c in range(10): x = off + c * 140; s += ink([(x, y), (x + 2, y + 62)], 2.2, seed + 100 + r * 10 + c, '#16245e', .7, (.1, .1), .8, 3)
    s += ink([(980, 520), (1010, 600), (990, 660), (1030, 760)], 2.6, seed + 400, '#121d4c') + ink([(1010, 600), (1060, 630)], 2, seed + 401, '#121d4c')
    # window (pale moon-less daylight) top-left
    win = [(140, 260), (520, 260), (520, 900), (140, 900)]
    s += fill(win, '#c9dbf5', seed + 500, 1, 1) + ''.join(ink([(140 + k * 127, 260), (140 + k * 127, 900)], 7, seed + 510 + k) for k in range(4)) + ink([(140, 580), (520, 580)], 7, seed + 520) + outline(win, 8, seed + 521, n=1)
    # warm light shaft: hard diagonal edges onto the floor
    shaft = [(140, 260), (520, 260), (1300, 2200), (560, 2200)]
    s += fill(shaft, SKIN_L, seed + 530, 0, 1, op=.38)
    # shelf with flasks (glints)
    s += fill([(800, 640), (1300, 640), (1300, 668), (800, 668)], '#6b4a36', seed + 540, 1, 1) + outline([(800, 640), (1300, 640), (1300, 668), (800, 668)], 3, seed + 541, n=1)
    for k, (x, col) in enumerate(((860, GREEN), (980, GOLD), (1100, CREAM), (1210, GREEN))):
        fl = [(x - 18, 540), (x + 18, 540), (x + 18, 580), (x + 46, 636), (x - 46, 636), (x - 18, 580)]
        liq = [(x - 32, 606), (x + 32, 606), (x + 46, 636), (x - 46, 636)]
        s += fill(fl, '#e9f1ff', seed + 550 + k, 1, op=.75) + fill(liq, col, seed + 560 + k, .6) + outline(fl, 3, seed + 570 + k)
        s += fill([(x - 10, 590), (x - 4, 584), (x + 2, 590), (x - 4, 596)], '#ffffff', seed + 580 + k, 0)
    # floor
    s += fill([(0, 1500), (SW, 1500), (SW, SH), (0, SH)], '#1c2c6e', seed + 600, 0, 1) + ink([(0, 1500), (SW, 1504)], 4, seed + 601)
    for k in range(9): s += ink([(k * 180 - 100, SH), (700, 1500)], 2, seed + 610 + k, '#121d4c', .7, (.0, .2), 1, 4)
    s += fill([(380, 1500), (920, 1500), (1300, 2200), (520, 2200)], SKIN_L, seed + 620, 0, 1, op=.3)
    return svg(SW, SH, s)
def press_table(seed=800):
    """foreground lab table with the poison beaker (green, glint) and a microphone stand."""
    s = ''
    top = [(60, 1480), (1340, 1480), (1400, 1560), (0, 1560)]
    s += fill(top, '#7a5238', seed, 1, 1) + fill([(0, 1560), (1400, 1560), (1400, 1640), (0, 1640)], '#5a3a26', seed + 1, 1, 1) + outline(top, 4, seed + 2, n=1)
    for k in range(14): x = 40 + k * 95; s += ink([(x, 1500), (x + 40, 1500)], 1.8, seed + 10 + k, '#4a2c1a', .7)
    # beaker
    b = [(920, 1260), (1060, 1260), (1060, 1300), (1090, 1480), (890, 1480), (920, 1300)]
    liq = [(900, 1360), (1080, 1360), (1090, 1480), (890, 1480)]
    s += fill(b, '#e9f1ff', seed + 30, 1, op=.7) + fill(liq, GREEN, seed + 31, .8) + fill([(900, 1360), (1080, 1360), (1078, 1374), (902, 1374)], GREEN_D, seed + 32, .5) + outline(b, 4, seed + 33)
    s += fill([(930, 1320), (944, 1306), (956, 1320), (944, 1334)], '#ffffff', seed + 34, 0) + ''.join(ink([(1000 + k * 22, 1440), (1004 + k * 22, 1420)], 2, seed + 40 + k, '#ffffff', .6) for k in range(3))
    s += '<text x="925" y="1430" font-family="Inter" font-weight="900" font-size="34" fill="#170b08" fill-opacity=".8">TEL</text>'
    # microphone
    s += ink([(300, 1480), (300, 1180)], 9, seed + 50) + fill(ellipse_pts(300, 1150, 40, 56, 16), '#444a5a', seed + 51) + outline(ellipse_pts(300, 1150, 40, 56, 16), 4, seed + 52)
    s += ''.join(ink([(270, 1120 + k * 14), (330, 1120 + k * 14)], 1.8, seed + 60 + k, '#9aa0b0', .7) for k in range(5)) + fill([(285, 1120), (294, 1110), (300, 1120), (292, 1128)], '#ffffff', seed + 70, 0)
    return svg(SW, SH, s)
