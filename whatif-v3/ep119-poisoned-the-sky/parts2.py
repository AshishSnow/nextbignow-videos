# Extra cast + sets + props for ep119 (all original, same locked palette and ink kit).
from cast import *
import sys
P = '/home/claude/midgley/parts/'
# ---------- Midgley pyjama body (bed scene) and arm-up body
def pyjama_body():
    s = ''; torso = [(150, 260), (210, 120), (300, 80), (380, 72), (460, 80), (550, 120), (610, 260), (640, 880), (120, 880)]
    s += fill(torso, CREAM, 401) + clip('pj', torso, ''.join(fill([(120 + k * 70, 0), (150 + k * 70, 0), (150 + k * 70, 900), (120 + k * 70, 900)], COB_L, 402 + k, 0, 1, op=.85) for k in range(8)) + fill([(380, 0), (800, 0), (800, 900), (520, 900)], CREAM_D, 420, 0, op=.45))
    s += outline(torso, 4.2, 421) + ink([(330, 80), (380, 200), (430, 80)], 3.4, 422)
    return s
def neck():
    nk = [(330, 0), (430, 0), (440, 120), (320, 120)]; return fill(nk, SKIN_D, 430, 1, 1) + ink([(330, 0), (322, 120)], 3, 431) + ink([(430, 0), (440, 120)], 3, 432)
# ---------- worker (thin, tall, cap, overalls)
def worker(expr='sick', seed=900):
    s = ''; body = [(150, 420), (210, 380), (310, 380), (370, 420), (380, 1000), (140, 1000)]
    s += fill(body, COB, seed) + clip(f'wb{seed}', body, fill([(260, 360), (500, 360), (500, 1000), (280, 1000)], COB_D, seed + 1, 0)) + outline(body, 4, seed + 2)
    s += fill([(190, 400), (230, 400), (232, 1000), (192, 1000)], COB_L, seed + 3, .6, op=.6) + fill([(290, 400), (330, 400), (332, 1000), (292, 1000)], COB_L, seed + 4, .6, op=.6)
    hd = [(170, 200), (200, 120), (260, 100), (320, 120), (350, 200), (350, 300), (320, 370), (260, 390), (200, 370), (170, 300)]
    tint = '#b9b86a' if expr == 'sick' else SKIN
    s += fill(hd, tint, seed + 5) + clip(f'wh{seed}', hd, fill([(270, 80), (500, 80), (500, 420), (250, 420)], '#8f8f4a' if expr == 'sick' else SKIN_D, seed + 6, 0)) + outline(hd, 4, seed + 7)
    for sx in (-1, 1):
        ex, ey = 260 + sx * 40, 230
        s += fill(ellipse_pts(ex, ey, 22, 22, 16), LILAC, seed + 10 + sx, .6)
        sp = [(ex + 14 * (t / 12) * math.cos(t), ey + 14 * (t / 12) * math.sin(t)) for t in [k * .5 for k in range(26)]]
        s += ink(sp, 2.6, seed + 12 + sx, INK, 1, (.1, .2), .2, 2)
    s += fill([(222, 316), (300, 312), (290, 336), (232, 340)], MOUTH, seed + 20, 1) + ink([(220, 314), (302, 310)], 3, seed + 21)
    cap = [(160, 170), (200, 100), (260, 84), (320, 100), (360, 170), (420, 182), (410, 196), (160, 190)]
    s += fill(cap, CREAM_D, seed + 22) + outline(cap, 4, seed + 23) + ticks(260, 130, 60, 20, 14, seed + 24, 2, 6, None, '#8a7450', .8)
    for k in range(3):  # wavy "sick" lines
        x = 380 + k * 22; s += ink([(x, 150), (x + 10, 180), (x - 6, 210), (x + 8, 240)], 2.4, seed + 30 + k, GREEN_D, .8)
    return s
# ---------- props
def newspaper():
    w, h = 760, 560; pg = [(0, 0), (w, 6), (w - 8, h), (6, h - 6)]
    s = fill(pg, CREAM, 1001, 1, 1) + outline(pg, 4, 1002, n=1)
    s += '<text x="40" y="70" font-family="Playfair Display" font-weight="900" font-size="54" fill="#170b08">THE DAILY HERALD</text>'
    s += ink([(30, 92), (730, 96)], 3, 1003) + ink([(30, 104), (730, 108)], 1.8, 1004)
    s += '<text x="40" y="230" font-family="Inter" font-weight="900" font-size="104" fill="#170b08" letter-spacing="-3">"LOONY GAS"</text>'
    s += '<text x="44" y="300" font-family="Inter" font-weight="800" font-size="40" fill="#4d140a">WORKERS GO MAD AT GAS PLANT</text>'
    for r in range(7): s += ink([(40, 340 + r * 28), (360 + (r % 3) * 20, 340 + r * 28)], 2, 1010 + r, FINE, .45) + ink([(400, 340 + r * 28), (720 - (r % 2) * 30, 340 + r * 28)], 2, 1020 + r, FINE, .45)
    s += '<text x="44" y="540" font-family="IBM Plex Mono" font-size="22" fill="#4d140a">OCTOBER 1924</text>'
    return svg(w + 10, h + 10, s)
def stopwatch():
    s = fill(ellipse_pts(200, 220, 160, 160, 30), CREAM, 1101) + outline(ellipse_pts(200, 220, 160, 160, 30), 6, 1102)
    s += fill([(180, 30), (220, 30), (224, 64), (176, 64)], GOLD, 1103) + outline([(180, 30), (220, 30), (224, 64), (176, 64)], 4, 1104, n=1)
    for k in range(12):
        a = k / 12 * 6.283; s += ink([(200 + 130 * math.sin(a), 220 - 130 * math.cos(a)), (200 + 146 * math.sin(a), 220 - 146 * math.cos(a))], 5 if k % 3 == 0 else 3, 1110 + k)
    return svg(400, 400, s)
def letter():
    pg = [(0, 0), (520, 8), (510, 640), (8, 630)]; s = fill(pg, CREAM, 1201, 1, 1) + outline(pg, 3.4, 1202, n=1)
    s += '<text x="40" y="70" font-family="Caveat" font-weight="700" font-size="44" fill="#22140e">Jan. 1923</text>'
    s += '<text x="40" y="170" font-family="Caveat" font-weight="700" font-size="58" fill="#22140e">"I find that I</text><text x="40" y="240" font-family="Caveat" font-weight="700" font-size="58" fill="#22140e">have a touch of</text><text x="40" y="310" font-family="Caveat" font-weight="700" font-size="58" fill="#4d140a">lead poisoning."</text>'
    s += '<text x="280" y="560" font-family="Caveat" font-weight="700" font-size="52" fill="#22140e">— T. M.</text>'
    return svg(530, 650, s)
def gas_pump():
    s = ''; b = [(60, 160), (300, 160), (300, 980), (60, 980)]
    s += fill(b, GOLD, 1301, 1, 1) + clip('gp', b, fill([(200, 140), (340, 140), (340, 1000), (230, 1000)], GOLD_D, 1302, 0)) + outline(b, 5, 1303, n=1)
    g = ellipse_pts(180, 120, 120, 100, 24); s += fill(g, CREAM, 1304) + outline(g, 5, 1305)
    s += '<text x="98" y="140" font-family="Inter" font-weight="900" font-size="52" fill="#4d140a">ETHYL</text>'
    s += fill([(100, 300), (260, 300), (260, 460), (100, 460)], CREAM, 1306, 1, 1) + outline([(100, 300), (260, 300), (260, 460), (100, 460)], 4, 1307, n=1)
    s += ink([(300, 520), (390, 560), (400, 760), (360, 900)], 9, 1308) + fill([(330, 880), (380, 870), (392, 940), (342, 950)], '#333a48', 1309) + outline([(330, 880), (380, 870), (392, 940), (342, 950)], 3, 1310)
    s += fill([(84, 280), (100, 272), (112, 284), (98, 296)], '#ffffff', 1311, 0)
    return svg(440, 1000, s)
def car(col=COB, seed=1400):
    s = ''; b = [(20, 220), (60, 160), (160, 150), (220, 70), (420, 66), (500, 150), (620, 170), (650, 230), (640, 280), (20, 280)]
    s += fill(b, col, seed) + clip(f'cr{seed}', b, fill([(0, 220), (700, 220), (700, 300), (0, 300)], COB_D if col == COB else GOLD_D, seed + 1, 0, 1)) + outline(b, 5, seed + 2)
    w = [(240, 90), (330, 88), (330, 150), (210, 152)]; s += fill(w, '#c9dbf5', seed + 3, 1, 1) + outline(w, 3.4, seed + 4, n=1)
    w2 = [(350, 88), (412, 88), (470, 150), (350, 150)]; s += fill(w2, '#c9dbf5', seed + 5, 1, 1) + outline(w2, 3.4, seed + 6, n=1)
    for x in (150, 520):
        s += fill(ellipse_pts(x, 285, 58, 58, 20), INK, seed + 10 + x) + fill(ellipse_pts(x, 285, 24, 24, 12), CREAM_D, seed + 20 + x) + ticks(x, 285, 30, 30, 6, seed + 30 + x, 2, 6, None, CREAM, .5)
    s += fill(ellipse_pts(630, 200, 16, 12, 10), CREAM, seed + 40) + fill([(240, 100), (260, 92), (270, 104), (250, 112)], '#ffffff', seed + 41, 0)
    return svg(680, 360, s)
def fridge():
    s = ''; b = [(40, 160), (360, 160), (360, 880), (40, 880)]
    s += fill(b, CREAM, 1501, 1, 1) + clip('fr', b, fill([(260, 140), (400, 140), (400, 900), (280, 900)], CREAM_D, 1502, 0)) + outline(b, 5, 1503, n=1)
    top = ellipse_pts(200, 150, 140, 60, 20); s += fill(top, '#cfd8e8', 1504) + outline(top, 4, 1505)
    for k in range(6): s += ink([(90 + k * 44, 110), (90 + k * 44, 150)], 3, 1510 + k)
    s += ink([(44, 420), (356, 420)], 4, 1520) + fill([(300, 300), (322, 300), (322, 380), (300, 380)], '#9aa0b0', 1521, 1, 1) + outline([(300, 300), (322, 300), (322, 380), (300, 380)], 3, 1522, n=1)
    s += fill([(70, 190), (90, 180), (100, 196), (82, 206)], '#ffffff', 1523, 0)
    return svg(400, 900, s)
def canister():
    b = [(60, 120), (220, 120), (232, 600), (48, 600)]; s = fill(b, COB_L, 1601, 1, 1) + clip('cn', b, fill([(170, 100), (260, 100), (260, 620), (180, 620)], COB, 1602, 0)) + outline(b, 5, 1603, n=1)
    s += fill([(110, 60), (170, 60), (176, 122), (104, 122)], '#9aa0b0', 1604, 1, 1) + outline([(110, 60), (170, 60), (176, 122), (104, 122)], 4, 1605, n=1)
    s += fill([(60, 280), (226, 280), (228, 400), (56, 400)], CREAM, 1606, 1, 1) + outline([(60, 280), (226, 280), (228, 400), (56, 400)], 3.4, 1607, n=1)
    s += '<text x="68" y="360" font-family="Inter" font-weight="900" font-size="50" fill="#2f4fb5">FREON</text>'
    return svg(290, 640, s)
def candle(lit=True):
    s = fill([(60, 200), (140, 200), (140, 560), (60, 560)], CREAM, 1701, 1, 1) + clip('cd', [(60, 200), (140, 200), (140, 560), (60, 560)], fill([(110, 180), (160, 180), (160, 580), (115, 580)], CREAM_D, 1702, 0, 1)) + outline([(60, 200), (140, 200), (140, 560), (60, 560)], 4, 1703, n=1)
    s += fill([(70, 200), (90, 230), (100, 212), (120, 236), (130, 204)], CREAM, 1704) + ink([(100, 200), (100, 170)], 3.4, 1705)
    s += fill(ellipse_pts(100, 600, 120, 26, 20), GOLD, 1706) + outline(ellipse_pts(100, 600, 120, 26, 20), 4, 1707)
    return svg(220, 640, s)
def flame():
    f = [(50, 150), (20, 110), (30, 60), (50, 0), (70, 60), (80, 110)]; s = fill(f, GOLD, 1801) + fill([(50, 140), (36, 112), (42, 80), (50, 50), (58, 80), (64, 112)], CREAM, 1802) + outline(f, 3, 1803, FINE)
    return svg(100, 160, s)
def pulley():
    s = fill(ellipse_pts(120, 120, 100, 100, 30), '#9aa0b0', 1901) + outline(ellipse_pts(120, 120, 100, 100, 30), 6, 1902) + fill(ellipse_pts(120, 120, 72, 72, 24), '#6b7080', 1903) + fill(ellipse_pts(120, 120, 18, 18, 12), INK, 1904)
    for k in range(6): a = k / 6 * 6.283; s += ink([(120 + 22 * math.cos(a), 120 + 22 * math.sin(a)), (120 + 70 * math.cos(a), 120 + 70 * math.sin(a))], 7, 1910 + k)
    s += fill([(110, 24), (130, 18), (136, 30), (116, 36)], '#ffffff', 1920, 0)
    return svg(240, 240, s)
def wheelchair():
    s = ''
    for x in (110, 330): s += ink(ellipse_pts(x, 360, 100, 100, 30) + [ellipse_pts(x, 360, 100, 100, 30)[0]], 7, 2000 + x) + ''.join(ink([(x, 360), (x + 96 * math.cos(k * .8), 360 + 96 * math.sin(k * .8))], 2.4, 2010 + x + k, INK, .8) for k in range(8))
    seat = [(120, 220), (320, 220), (330, 260), (110, 260)]; s += fill(seat, '#7a5238', 2050, 1, 1) + outline(seat, 4, 2051, n=1)
    s += ink([(320, 240), (360, 40)], 9, 2052) + ink([(120, 240), (110, 380)], 7, 2053) + fill([(300, 60), (360, 40), (370, 210), (316, 220)], '#7a5238', 2054, 1, 1) + outline([(300, 60), (360, 40), (370, 210), (316, 220)], 4, 2055, n=1)
    return svg(460, 480, s)
# ---------- sets (each a single back plate; foreground props are separate layers)
SW, SH = 1400, 2200
def plant_night():
    s = f'<rect width="{SW}" height="{SH}" fill="{COB_D}"/>'
    s += fill(ellipse_pts(1050, 300, 190, 190, 30), '#3c5cc0', 2101, 0, op=.6) + fill(ellipse_pts(1050, 300, 90, 90, 30), CREAM, 2102) + outline(ellipse_pts(1050, 300, 90, 90, 30), 3, 2103, FINE)
    for k, (x, w, h) in enumerate(((120, 260, 700), (460, 200, 900), (760, 300, 620), (1100, 220, 820))):
        tk = [(x, 1500 - h), (x + w, 1500 - h), (x + w, 1500), (x, 1500)]
        s += fill(tk, SKIN, 2110 + k, 1, 1) + clip(f'tk{k}', tk, fill([(x + w * .55, 0), (x + w + 20, 0), (x + w + 20, 2000), (x + w * .3, 2000)], COB, 2120 + k, 0, 1)) + outline(tk, 5, 2130 + k, n=1)
        for r in range(int(h / 90)): s += ink([(x, 1500 - h + 60 + r * 90), (x + w, 1500 - h + 64 + r * 90)], 2.2, 2140 + k * 20 + r, FINE, .6)
        s += fill(ellipse_pts(x + w / 2, 1500 - h, w / 2, 30, 20), SKIN_L, 2190 + k) + outline(ellipse_pts(x + w / 2, 1500 - h, w / 2, 30, 20), 4, 2195 + k)
    s += ink([(0, 900), (460, 920), (900, 880), (1400, 900)], 14, 2200, '#3a2a40') + ink([(0, 1100), (1400, 1120)], 10, 2201, '#3a2a40')
    s += fill([(0, 1500), (SW, 1500), (SW, SH), (0, SH)], '#1a2560', 2210, 0, 1) + fill([(300, 1500), (900, 1500), (1100, 2200), (200, 2200)], SKIN, 2211, 0, 1, op=.25)
    return svg(SW, SH, s)
def stage():
    s = f'<rect width="{SW}" height="{SH}" fill="#5a0f1a"/>'
    for k in range(14):
        x = k * 105; c = [(x, 0), (x + 105, 0), (x + 95, 1500), (x + 10, 1500)]
        s += fill(c, '#a3172b' if k % 2 else '#7d1020', 2301 + k, 1, 1) + ink([(x + 52, 0), (x + 50, 1500)], 2, 2320 + k, FINE, .6)
    s += fill([(0, 0), (SW, 0), (SW, 160), (0, 160)], GOLD, 2340, 1, 1) + ''.join(ink([(k * 70, 160), (k * 70 + 35, 210), (k * 70 + 70, 160)], 4, 2341 + k, GOLD_D) for k in range(21))
    s += fill([(0, 1500), (SW, 1500), (SW, SH), (0, SH)], '#7a5238', 2370, 0, 1) + ''.join(ink([(0, 1540 + k * 70), (SW, 1544 + k * 70)], 2.4, 2371 + k, '#4a2c1a', .7) for k in range(10))
    s += fill([(450, 0), (950, 0), (1150, 2200), (250, 2200)], CREAM, 2390, 0, 1, op=.22)
    pod = [(520, 1260), (880, 1260), (840, 1700), (560, 1700)]; s += fill(pod, '#6b4a36', 2391, 1, 1) + outline(pod, 5, 2392, n=1)
    s += '<text x="560" y="1420" font-family="Playfair Display" font-weight="900" font-size="56" fill="#e8b33a">1930</text>'
    return svg(SW, SH, s)
def space():
    s = f'<rect width="{SW}" height="{SH}" fill="#0f1838"/>'
    r = random.Random(5)
    for k in range(160):
        x, y = r.uniform(0, SW), r.uniform(0, SH); s += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r.uniform(1, 3.2):.1f}" fill="{CREAM}" fill-opacity="{r.uniform(.4, 1):.2f}"/>'
    return svg(SW, SH, s)
def earth(hole=0.0):
    s = fill(ellipse_pts(450, 450, 400, 400, 40), COB, 2401) + clip('ea', ellipse_pts(450, 450, 400, 400, 40),
        fill([(200, 220), (380, 160), (470, 300), (390, 470), (250, 420)], GREEN, 2402) + fill([(520, 420), (700, 380), (760, 560), (640, 720), (540, 640)], GREEN, 2403) + fill([(300, 640), (420, 620), (430, 760), (320, 780)], GREEN, 2404) +
        fill([(500, -50), (950, -50), (950, 950), (220, 950)], COB_D, 2405, 0, op=.55))
    s += outline(ellipse_pts(450, 450, 400, 400, 40), 5, 2406)
    # ozone shell
    sh = ellipse_pts(450, 450, 440, 440, 50); s += ink(sh + [sh[0]], 26, 2407, '#bfe3ff', .45, (0, 0), .5)
    if hole > 0:
        hp = ellipse_pts(450, 70, 150 * hole, 70 * hole, 20, .15, 9); s += fill(hp, '#0f1838', 2408, 3) + ink(hp + [hp[0]], 4, 2409, FINE)
    return svg(900, 900, s)
def bedroom():
    s = f'<rect width="{SW}" height="{SH}" fill="#1c2c6e"/>'
    for k in range(9): s += ink([(k * 170, 0), (k * 170 + 4, 1500)], 3, 2501 + k, '#16245e', .8)
    win = [(860, 300), (1220, 300), (1220, 860), (860, 860)]; s += fill(win, '#2a3f8c', 2510, 1, 1) + fill(ellipse_pts(1040, 480, 70, 70, 20), CREAM, 2511) + fill(ellipse_pts(1040, 480, 140, 140, 24), CREAM, 2512, 0, op=.18) + outline(win, 8, 2513, n=1) + ink([(1040, 300), (1040, 860)], 7, 2514) + ink([(860, 580), (1220, 580)], 7, 2515)
    s += fill([(860, 860), (1220, 860), (700, 2200), (200, 2200)], SKIN, 2516, 0, 1, op=.22)
    s += fill([(0, 1500), (SW, 1500), (SW, SH), (0, SH)], '#15205a', 2520, 0, 1)
    # bed
    bed = [(120, 1300), (1100, 1300), (1100, 1600), (120, 1600)]; s += fill(bed, CREAM, 2530, 1, 1) + clip('bd', bed, fill([(700, 1200), (1200, 1200), (1200, 1700), (600, 1700)], CREAM_D, 2531, 0, 1)) + outline(bed, 5, 2532, n=1)
    s += fill([(90, 1000), (170, 1000), (170, 1700), (90, 1700)], '#6b4a36', 2533, 1, 1) + outline([(90, 1000), (170, 1000), (170, 1700), (90, 1700)], 4, 2534, n=1)
    s += fill([(180, 1240), (420, 1230), (430, 1310), (170, 1316)], '#ffffff', 2535, 2) + outline([(180, 1240), (420, 1230), (430, 1310), (170, 1316)], 4, 2536)
    # ceiling beam + ropes
    s += fill([(0, 120), (SW, 120), (SW, 200), (0, 200)], '#6b4a36', 2540, 1, 1) + outline([(0, 120), (SW, 120), (SW, 200), (0, 200)], 4, 2541, n=1)
    return svg(SW, SH, s)
def harness():
    s = ink([(60, 0), (70, 300), (40, 520), (120, 640)], 6, 2601, '#d9c49a') + ink([(240, 0), (230, 280), (280, 520), (180, 640)], 6, 2602, '#d9c49a')
    s += ink([(40, 520), (280, 520), (200, 600), (60, 600), (40, 520)], 7, 2603, '#d9c49a') + ink([(120, 640), (60, 700), (200, 760), (260, 700), (180, 640)], 6, 2604, '#d9c49a')
    for k in range(10): s += ink([(70 + k * 20, 540), (78 + k * 20, 556)], 2, 2610 + k, '#8a7450', .8)
    return svg(320, 800, s)
if __name__ == '__main__':
    import os
    J = [('pj_body', svg(BW, BH, pyjama_body()), 1), ('neck', svg(760, 130, neck()), 1), ('worker_sick', svg(520, 1000, worker('sick')), 1),
         ('newspaper', newspaper(), 1), ('stopwatch', stopwatch(), 1), ('letter', letter(), 1), ('gas_pump', gas_pump(), 1), ('car_b', car(COB, 1400), 1), ('car_g', car(GOLD, 1450), 1),
         ('fridge', fridge(), 1), ('canister', canister(), 1), ('candle', candle(), 1), ('flame', flame(), 1), ('pulley', pulley(), 1), ('wheelchair', wheelchair(), 1),
         ('plant', plant_night(), .5), ('stage', stage(), .5), ('space', space(), .5), ('bedroom', bedroom(), .5), ('harness', harness(), 1)]
    for k in range(6): J.append((f'earth{k}', earth(k / 5), 1))
    for n, sv, sc in J: raster(sv, P + n + '.png', sc)
    print('ok', len(J))
