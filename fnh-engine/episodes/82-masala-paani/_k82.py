
# ---------- 82 masala-paani: jeera, dalchini, laung, masala glass, chai cup, pan, strainer
TOTAL = 62.3
BGC = dict(s1='7B4FC9', s2='2E9E6B', s2a='F0A23B', s2b='5B6BD6', s2c='E0617A', s3='17756B', s4='3A8FD1', s5='145C45')

def jeera(c, x, y, s, T, mood='happy', seed=1001, rot=-.35, hop_=0.0):
    y -= 40 * hop_ * s; shadow(c, x, y + 120 * s, 80 * s)
    c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3)); legs(c, T, seed, xs=(-26, 26), y0=80, y1=110)
    c.save(); c.rotate(rot)
    P = [(60 * math.sin(a) * (1 - .25 * abs(math.cos(a))), -130 * math.cos(a)) for a in [2 * math.pi * i / 40 for i in range(40)]]
    ink(c, 'A99158', T, P, seed, 8, amp=.9); _shade(c, wob_pts(P, T, .9, seed), 'D7C287', '6C5A2C')
    for j in (-30, -10, 10, 30): ink(c, None, T, [(j, -110 + abs(j)), (j, 110 - abs(j))], seed + 5 + j, 3, close=False, amp=.5)
    path(c, wob_pts(P, T, .9, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    ink(c, None, T, [(0, -130), (8, -165)], seed + 2, 6, close=False, amp=.4)
    c.restore()
    ink(c, 'FBF3DC', T, ellipse_pts(0, 10, 44, 34, 24), seed + 3, 4, amp=.5)
    face2(c, 0, 12, .8, mood, T, blink=((int(T * 8) + seed) % 41 == 0)); c.restore()
def dalchini(c, x, y, s, T, mood='happy', seed=1031, hop_=0.0):
    y -= 40 * hop_ * s; shadow(c, x, y + 175 * s, 70 * s)
    c.save(); c.translate(x, y); c.rotate(.12); c.scale(max(s, 1e-3), max(s, 1e-3)); legs(c, T, seed, xs=(-24, 24), y0=150, y1=175)
    P = [(-55, -170), (55, -170), (58, 160), (-58, 160)]
    ink(c, 'B4652F', T, P, seed, 8, amp=.8); _shade(c, wob_pts(P, T, .8, seed), 'DE9561', '6E3511')
    for j in (-30, 0, 30): ink(c, None, T, [(j, -150), (j + 4, 150)], seed + 4 + j, 3, close=False, amp=.6)
    path(c, wob_pts(P, T, .8, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    ink(c, '8E4A1E', T, ellipse_pts(0, -170, 55, 20, 26), seed + 1, 6, amp=.5)
    c.arc(0, -170, 14, 0, 6.28); c.arc_negative(0, -170, 30, 6.28, 0); c.set_source_rgb(*INK); c.set_line_width(3); c.stroke()
    ink(c, 'FBF3DC', T, ellipse_pts(0, 10, 46, 36, 24), seed + 3, 4, amp=.5)
    face2(c, 0, 12, .8, mood, T, blink=((int(T * 8) + seed) % 43 == 0)); c.restore()
def laung(c, x, y, s, T, mood='happy', seed=1061, hop_=0.0):
    y -= 40 * hop_ * s; shadow(c, x, y + 150 * s, 60 * s)
    c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3)); legs(c, T, seed, xs=(-20, 20), y0=125, y1=150)
    P = [(-60, -60), (60, -60), (34, 130), (-34, 130)]
    ink(c, '6B4128', T, P, seed, 8, amp=.7); _shade(c, wob_pts(P, T, .7, seed), '9A6A47', '3A2010')
    for j in range(4):
        a = -math.pi / 2 + (j - 1.5) * .7; ink(c, '5A3420', T, [(30 * math.cos(a) * .6, -60), (70 * math.cos(a), -60 + 70 * math.sin(a)), (40 * math.cos(a), -95)], seed + 10 + j, 6, amp=.5)
    ink(c, '7E5236', T, ellipse_pts(0, -115, 40, 40, 24), seed + 1, 7, amp=.6)
    ink(c, 'FBF3DC', T, ellipse_pts(0, 15, 40, 32, 24), seed + 3, 4, amp=.5)
    face2(c, 0, 17, .75, mood, T, blink=((int(T * 8) + seed) % 37 == 0)); c.restore()
def masala_glass(c, x, y, s, T, mood='happy', fill=1.0, col='D9A24A', steam_k=1.0, seed=1091):
    shadow(c, x, y + 160 * s, 100 * s); c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    G = [(-110, -150), (110, -150), (85, 150), (-85, 150)]
    if fill > 0:
        top = 150 - 280 * fill
        c.save(); path(c, wob_pts(G, T, .8, seed)); c.clip(); c.rectangle(-120, top, 240, 320); c.set_source_rgba(*h2(col, .95)); c.fill()
        c.arc(-40, top + 60, 8, 0, 6.28); c.arc(30, top + 120, 6, 0, 6.28); c.set_source_rgba(1, 1, 1, .5); c.fill(); c.restore()
    path(c, wob_pts(G, T, .8, seed)); c.set_source_rgba(1, 1, 1, .25); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    c.move_to(-80, -120); c.line_to(-66, 120); c.set_source_rgba(1, 1, 1, .7); c.set_line_width(10); c.stroke()
    face2(c, 0, 50, .95, mood, T, blink=((int(T * 8) + seed) % 39 == 0)); c.restore()
    if steam_k > 0: steam(c, x, y - 170 * s, T, 3)
def chai_cup(c, x, y, s, T, mood='happy', cubes=1.0, seed=1121):
    shadow(c, x, y + 120 * s, 120 * s); c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    C = [(-130, -90), (130, -90), (105, 100), (70, 120), (-70, 120), (-105, 100)]
    ink(c, 'FFFFFF', T, C, seed, 8, amp=.8); _shade(c, wob_pts(C, T, .8, seed), 'FFFFFF', 'B8C3CC')
    path(c, wob_pts(C, T, .8, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    ink(c, 'B9773F', T, ellipse_pts(0, -90, 128, 26), seed + 1, 6, amp=.6)
    c.arc(150, 0, 48, -1.3, 1.3); c.set_source_rgb(*INK); c.set_line_width(14); c.stroke()
    face2(c, 0, 20, .95, mood, T)
    for j in range(int(3 * cubes)): ink(c, 'FFFFFF', T, [(-40 + j * 40 - 22, -150 - j * 10), (-40 + j * 40 + 22, -150 - j * 10), (-40 + j * 40 + 22, -110 - j * 10), (-40 + j * 40 - 22, -110 - j * 10)], seed + 3 + j, 5, amp=.5)
    c.restore()
def sugar_cube(c, x, y, s, T, seed=1151):
    ink(c, 'FFFFFF', T, [(x - 45 * s, y - 45 * s), (x + 45 * s, y - 45 * s), (x + 45 * s, y + 45 * s), (x - 45 * s, y + 45 * s)], seed, 6, amp=.6)
    for j in range(5): c.arc(x - 25 * s + (j * 23 % 50) * s, y - 20 * s + (j * 17 % 40) * s, 4 * s, 0, 6.28)
    c.set_source_rgba(.8, .8, .85, 1); c.fill()
def samosa(c, x, y, s, T, seed=1161):
    ink(c, 'E7A64B', T, [(x, y - 90 * s), (x + 95 * s, y + 70 * s), (x - 95 * s, y + 70 * s)], seed, 7, amp=.8)
    for j in range(4): c.arc(x - 30 * s + j * 20 * s, y + 20 * s - (j % 2) * 25 * s, 5 * s, 0, 6.28)
    c.set_source_rgba(.6, .35, .1, 1); c.fill()
def pan(c, x, y, s, T, liquid='D9A24A', boil=1.0, seed=1171):
    c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    B = [(-170, -70), (170, -70), (150, 80), (-150, 80)]
    ink(c, 'B9C0C7', T, B, seed, 8, amp=.8); _shade(c, wob_pts(B, T, .8, seed), 'EEF1F4', '6F7880')
    path(c, wob_pts(B, T, .8, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    ink(c, liquid, T, ellipse_pts(0, -70, 165, 28), seed + 1, 6, amp=.6)
    ink(c, '2B2B2B', T, [(170, -60), (360, -80), (362, -50), (170, -34)], seed + 2, 6, amp=.6)
    for j in range(5):
        ph = (T * 2 + j / 5) % 1; c.arc(-110 + j * 55, -72 - 20 * ph, 8 + 6 * ph, 0, 6.28); c.set_source_rgba(1, 1, 1, boil * (1 - ph)); c.fill()
    face2(c, 0, 10, .9, 'happy', T); c.restore()
def strainer(c, x, y, s, T, rot=0.0, seed=1191):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(max(s, 1e-3), max(s, 1e-3))
    ink(c, 'DDE1E5', T, ellipse_pts(0, 0, 80, 80, 30), seed, 7, amp=.6)
    for j in range(-3, 4): c.move_to(j * 20, -75 + abs(j) * 8); c.line_to(j * 20, 75 - abs(j) * 8)
    for j in range(-3, 4): c.move_to(-75 + abs(j) * 8, j * 20); c.line_to(75 - abs(j) * 8, j * 20)
    c.set_source_rgba(.5, .55, .6, 1); c.set_line_width(2); c.stroke()
    ink(c, '2B2B2B', T, [(78, -8), (240, -16), (240, 12), (78, 8)], seed + 1, 5, amp=.5); c.restore()
def stick_pair(c, T, k1, k2):
    for j, (x, thin) in enumerate(((330, True), (760, False))):
        k = k1 if thin else k2
        if k <= 0: continue
        c.save(); c.translate(x, 1150); c.rotate(.15); c.scale(max(k, 1e-3), max(k, 1e-3))
        if thin:
            ink(c, 'D9A06A', T, [(-50, -220), (50, -220), (50, 220), (-50, 220)], 1201, 7, amp=.7)
            for r in range(6): c.arc(0, -220, 8 + r * 7, 0, 6.28)
            c.set_source_rgb(*INK); c.set_line_width(2.5); c.stroke()
            for r in range(5): ink(c, None, T, [(-40 + r * 20, -200), (-40 + r * 20, 200)], 1210 + r, 2, close=False, amp=.4)
        else:
            ink(c, '6E3511', T, [(-70, -200), (70, -200), (75, 200), (-75, 200)], 1221, 8, amp=1.2)
            ink(c, '4A220A', T, ellipse_pts(0, -200, 70, 26, 24), 1222, 6, amp=.6)
            c.arc(-10, -200, 30, 0, 6.28); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
        c.restore()

def three_spices(c, T, mood='happy', k=(1, 1, 1), y=1300, xs=(210, 540, 870), sc=.75):
    if k[0] > 0: jeera(c, xs[0], y - 20, sc * k[0], T, mood, hop_=.25 * hop(T, .6))
    if k[1] > 0: dalchini(c, xs[1], y - 60, sc * .9 * k[1], T, mood, hop_=.25 * hop(T + .2, .6))
    if k[2] > 0: laung(c, xs[2], y - 30, sc * k[2], T, mood, hop_=.25 * hop(T + .4, .6))

# ---------- scenes
def scene_s1(fr, t, T):   # hook + cover (0-8.65)
    fr[:] = bg(BGC['s1']); s, c = layer()
    if t < 1.71 or t >= 3.87:
        u = 0 if t < 1.71 else t - 3.87
        masala_glass(c, 540, 975, .92 * (1 if t < 1.71 else back(clamp(u / .35))), T, 'happy')
        if t < 1.71: three_spices(c, T, 'happy', y=1340, sc=.9)
        else: three_spices(c, T, 'happy', k=(back(clamp((t - 6.03) / .35)), back(clamp((t - 7.04) / .35)), back(clamp((t - 8.1) / .35))), y=1340, sc=.9)
        comp(fr, s)
        if t < 1.71: title(fr, 'वज़न के लिए', t + 2, 3, 112); title2(fr, '3 मसालों वाला पानी', t + 2, 0, 104)
        else:
            title(fr, 'ये पानी पियो', u + .2, 0, 116); title2(fr, '3 मसालों वाला', u, 3, 108)
    else:
        u = t - 1.71
        chai_cup(c, 540, 1120, 1.3 * back(clamp(u / .35)), T, 'happy' if u < .9 else 'sad', cubes=1.0)
        big_x(c, 540, 1120, 200, back(clamp((u - .9) / .3)))
        comp(fr, s); title(fr, 'सुबह की मीठी चाय', u + .2, 0, 110); title2(fr, 'छोड़ो', u - .5, 3, 120)

def scene_s2(fr, t, T):   # one job each (0-2.0)
    fr[:] = bg(BGC['s2']); s, c = layer()
    three_spices(c, T, 'happy', k=tuple(back(clamp((t - .15 * j) / .35)) for j in range(3)), y=1220, sc=.95)
    comp(fr, s); title(fr, 'हर मसाले का', t + .2, 0, 116); title2(fr, 'एक काम', t, 3, 116)

def scene_s2a(fr, t, T):  # jeera (0-4.33)
    fr[:] = bg(BGC['s2a']); s, c = layer()
    jeera(c, 280, 1150, 1.25 * back(clamp(t / .35)), T, 'happy')
    puff = 1.0 - .25 * ease(clamp((t - 2.9) / .8))
    c.save(); c.translate(770, 1150); c.scale(1.3 * puff, 1.0); c.translate(-770, -1150)
    blob(c, 770, 1150, .95, T, 'sad' if t < 2.9 else 'happy', scarf=False); c.restore()
    if t > 2.9: tick(c, 900, 960, 50, back(clamp((t - 3.3) / .3)))
    comp(fr, s); title(fr, '1  जीरा', t + .2, 0, 124)
    title2(fr, 'खाना पचाता है' if t < 2.83 else 'पेट फूलना कम', (t - .8) if t < 2.83 else (t - 2.83), 3, 108)

def scene_s2b(fr, t, T):  # dalchini (0-5.27)
    fr[:] = bg(BGC['s2b']); s, c = layer()
    dalchini(c, 230, 1160, 1.05 * back(clamp(t / .35)), T, 'happy')
    gx0, gx1, gy = 420, 990, 1330
    ink(c, 'FBF7EE', T, [(gx0 - 20, 880), (gx1 + 10, 880), (gx1 + 10, gy + 30), (gx0 - 20, gy + 30)], 1301, 6, amp=.6)
    c.move_to(gx0, 900); c.line_to(gx0, gy); c.line_to(gx1, gy); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    k1 = clamp((t - 1.2) / 1.2); k2 = clamp((t - 2.66) / 1.4)
    def curve(amp, k, col, w, dash=False):
        n = int(60 * k)
        if n < 2: return
        for i in range(n):
            xx = gx0 + (gx1 - gx0) * i / 60; yy = gy - 20 - amp * math.exp(-((i / 60 - .35) / .14) ** 2)
            (c.move_to if i == 0 else c.line_to)(xx, yy)
        c.set_source_rgba(*h2(col)); c.set_line_width(w); c.set_dash([18, 12] if dash else []); c.stroke(); c.set_dash([])
    curve(360, k1, '8E8E99', 8, True); curve(150, k2, '2FB36B', 11)
    comp(fr, s); title(fr, '2  दालचीनी', t + .2, 0, 120)
    if t > 1.24: title2(fr, 'शुगर एकदम ऊपर नहीं', t - 1.24, 3, 100)
    if t > 1.6: pcard(fr, 'मीठे के बाद', 700, 1420 - 30, t - 1.6, 44, 0, -2)

def scene_s2c(fr, t, T):  # laung (0-5.4)
    fr[:] = bg(BGC['s2c']); s, c = layer()
    laung(c, 260, 1160, 1.25 * back(clamp(t / .35)), T, 'happy')
    masala_glass(c, 760, 1130, .95, T, 'happy')
    for j in range(3):
        ph = (T * .7 + j / 3) % 1; ax = 420 + 260 * ph; ay = 1000 - 60 * math.sin(ph * 6)
        c.arc(ax, ay, 14 + 8 * ph, 0, 6.28); c.set_source_rgba(1, .9, .6, .8 * (1 - ph)); c.fill()
    if t > 2.4:
        sugar_cube(c, 540, 1380 - 40, .9, T); big_x(c, 540, 1340, 70, back(clamp((t - 2.6) / .3)))
    comp(fr, s); title(fr, '3  लौंग', t + .2, 0, 124)
    title2(fr, 'ख़ुशबू और स्वाद' if t < 2.4 else 'बिना चीनी भी अच्छा', (t - .75) if t < 2.4 else (t - 2.4), 3, 104)

def scene_s3(fr, t, T):   # recipe (0-15.54)
    fr[:] = bg(BGC['s3']); s, c = layer()
    if t < 5.92:
        if t < 3.79:
            grinder(c, 540, 1150, 1.15 * back(clamp((t - 1.4) / .35)), T, spin=1.0 if t > 2.2 else 0.0)
            three_spices(c, T, 'wow', k=(1, 1, 1), y=1450 - 60, sc=.45, xs=(220, 540, 860)) if t < 2.2 else None
        else:
            u = t - 3.79; jar(c, 540, 1150, 1.2 * back(clamp(u / .35)), T, fill=.75)
        comp(fr, s); title(fr, 'बनाने का तरीका', t + .2, 0, 116)
        if t > 1.63: title2(fr, 'तीनों बराबर पीस लो' if t < 3.79 else 'डिब्बे में बंद रखो', (t - 1.63) if t < 3.79 else (t - 3.79), 3, 100)
    elif t < 9.27:
        u = t - 5.92
        masala_glass(c, 420, 1150, 1.15, T, 'happy', fill=.8, col='BFE3F5', steam_k=0)
        spoon(c, 760, 1000, .9, T, rot=-.9)
        if u > 1.4: drops(c, 690, 1000, 470, 1020, u - 1.4, 'C9965E', 4)
        comp(fr, s); title(fr, 'एक गिलास पानी', u + .2, 0, 116)
        if u > 1.25: title2(fr, 'चौथाई चम्मच पाउडर', u - 1.25, 3, 100)
    elif t < 12.12:
        u = t - 9.27
        tawa(c, 470, 1250, .8, T, fire=1.0)
        pan(c, 470, 1140, .95, T, boil=1.0); steam(c, 470, 1020, T, 3)
        clock(c, 860, 900, 90, T, back(clamp(u / .3)))
        if u > 1.68: strainer(c, 840, 1250, .8 * back(clamp((u - 1.68) / .3)), T, rot=.2)
        comp(fr, s); title(fr, '5 से 7 मिनट उबालो', u + .2, 0, 104)
        if u > 1.68: title2(fr, 'फिर छान लो', u - 1.68, 3, 112)
    else:
        u = t - 12.12
        masala_glass(c, 400, 1150, 1.15, T, 'happy', fill=.8)
        honey_jar(c, 800, 1180, .8, T, 'happy')
        if u > 1.71: drops(c, 760, 1030, 470, 1000, u - 1.71, 'F2C14E', 3)
        comp(fr, s); title(fr, 'हल्का गुनगुना हो', u + .2, 0, 112)
        if u > 1.71: title2(fr, 'एक चम्मच शहद', u - 1.71, 3, 108)

def scene_s4(fr, t, T):   # when + rules (0-10.22)
    fr[:] = bg(BGC['s4']); s, c = layer()
    if t < 3.85:
        sun(c, 830, 900, 90 * back(clamp(t / .35)), T)
        masala_glass(c, 420, 1160, 1.15, T, 'happy')
        comp(fr, s); title(fr, 'कब पीना है?', t + .2, 0, 120)
        if t > .97: title2(fr, 'सुबह खाली पेट', t - .97, 3, 110)
        if t > 2.3: pcard(fr, 'रोज़ एक कप', 800, 1250, t - 2.3, 56, 2, 3)
    elif t < 6.13:
        u = t - 3.85
        honey_jar(c, 540, 1150, 1.15 * back(clamp(u / .35)), T, 'sad')
        big_x(c, 540, 1150, 190, back(clamp((u - .88) / .3)))
        comp(fr, s); title(fr, 'शुगर है?', u + .2, 3, 124)
        if u > .88: title2(fr, 'तो शहद मत डालो', u - .88, 0, 108)
    else:
        u = t - 6.13
        stick_pair(c, T, back(clamp(u / .35)), back(clamp((u - .25) / .35)))
        tick(c, 330, 870, 60, back(clamp((u - 1.88) / .3))); big_x(c, 760, 1150, 120, back(clamp((u - 2.2) / .3)))
        comp(fr, s); title(fr, 'दालचीनी सीलोन वाली', u + .2, 0, 100)
        if u > 1.88: title2(fr, 'पतली परतों वाली', u - 1.88, 3, 106)

def scene_s5(fr, t, T):   # recap (0-10.9)
    fr[:] = bg(BGC['s5']); s, c = layer()
    masala_glass(c, 540, 1140, .95, T, 'happy')
    if t > 3.3: sugar_cube(c, 200, 1000, 1.0 * back(clamp((t - 3.3) / .3)), T); big_x(c, 200, 1000, 70, back(clamp((t - 3.5) / .3)))
    if t > 4.15: samosa(c, 880, 1000, back(clamp((t - 4.15) / .3)), T); big_x(c, 880, 1000, 70, back(clamp((t - 4.35) / .3)))
    if t > 5.65:
        u = t - 5.65; bx = 160 + ((u * 160) % 800)
        blob(c, bx, 1380 - 30 * hop(u, .35), .5, T, 'happy', scarf=False)
    comp(fr, s)
    title(fr, 'याद रखो', t + .2, 3, 120)
    if 1.35 < t < 7.68: title2(fr, 'ये तभी काम करेगा', t - 1.35, 0, 104)
    if t > 7.68: title2(fr, 'अगला नुस्खा? कमेंट करो', t - 7.68, 0, 96)
    for j, (lab, ts, x, y) in enumerate((('मीठा कम', 3.3, 200, 1130), ('तला कम', 4.15, 880, 1130), ('रोज़ थोड़ा चलो', 5.65, 540, 845))):
        if t > ts + .15: pcard(fr, lab, x, y, t - ts - .15, 48, 2, (-3, 3, -2)[j])
