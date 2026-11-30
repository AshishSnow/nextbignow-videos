
# ---------- 84 daant-keeda: tooth, bacteria, acid drops, worm, toothbrush, carrot/radish/apple, sweets, cotton
TOTAL = 75.8
BGC = dict(s1='F2B632', s2='5B6BD6', s3='E0617A', s4='2B3A7A', s5='2E9E6B', s6='9C5BB8', s7='F0A23B', s8='E9893A', s9='145C45')
TOOTH = [(-115, -110), (-85, -150), (-45, -140), (-10, -118), (25, -140), (70, -150), (110, -115), (120, -30), (100, 40), (85, 140), (60, 195), (35, 170), (20, 90), (0, 70),
         (-20, 90), (-35, 170), (-60, 195), (-85, 140), (-100, 40), (-120, -30)]

def tooth(c, x, y, s, T, mood='happy', hole=0.0, spot=0.0, filled=0.0, shiver=0.0, seed=1601, hop_=0.0, cotton=0.0):
    y -= 40 * hop_ * s; x += 8 * shiver * math.sin(T * 45)
    shadow(c, x, y + 215 * s, 110 * s); c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    ink(c, 'FFFFFF', T, TOOTH, seed, 8, amp=1.0); _shade(c, wob_pts(TOOTH, T, 1.0, seed), 'FFFFFF', 'BFCAD6')
    path(c, wob_pts(TOOTH, T, 1.0, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    c.move_to(-80, -110); c.curve_to(-70, -128, -50, -128, -40, -118); c.set_source_rgba(1, 1, 1, .9); c.set_line_width(9); c.stroke()
    if spot > 0: ink(c, '3A2A20', T, ellipse_pts(-62, -70, 22 * spot + .01, 16 * spot + .01, 18), seed + 3, 4, amp=.5)
    if hole > 0:
        ink(c, '2A1A14', T, ellipse_pts(50, -95, 40 * hole + .01, 30 * hole + .01, 22), seed + 1, 5, amp=.7)
        if filled > 0: ink(c, 'C9CDD2', T, ellipse_pts(50, -95, 42 * filled + .01, 32 * filled + .01, 22), seed + 2, 5, amp=.5)
    face2(c, 0, 0, 1.0, mood, T, blink=((int(T * 8) + seed) % 37 == 0))
    if cotton > 0:
        c.save(); c.translate(50, -140); c.scale(max(cotton, 1e-3), max(cotton, 1e-3))
        for j in range(5): ink(c, 'FFFFFF', T, ellipse_pts(-36 + j * 18, -6 * (j % 2), 24, 20, 18), seed + 10 + j, 4, amp=.6)
        c.arc(10, -10, 10, 0, 6.28); c.set_source_rgba(.85, .6, .2, .7); c.fill(); c.restore()
    c.restore()
def bacteria(c, x, y, s, T, seed=1631, mood='angry', col='9BD34A'):
    c.save(); c.translate(x, y + 6 * math.sin(T * 6 + seed)); c.rotate(.2 * math.sin(T * 3 + seed)); c.scale(max(s, 1e-3), max(s, 1e-3))
    P = [((52 + (10 if i % 2 else 0)) * math.cos(2 * math.pi * i / 16), (46 + (10 if i % 2 else 0)) * math.sin(2 * math.pi * i / 16)) for i in range(16)]
    ink(c, col, T, P, seed, 6, amp=1.2); face2(c, 0, 4, .55, mood, T); c.restore()
def acid_drop(c, x, y, s, T, seed=1651):
    ink(c, 'D7F25A', T, [(x, y - 30 * s), (x + 18 * s, y), (x + 14 * s, y + 16 * s), (x, y + 22 * s), (x - 14 * s, y + 16 * s), (x - 18 * s, y)], seed, 4, amp=.4)
def worm(c, x, y, s, T, seed=1661):
    c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    for j in range(6):
        ink(c, 'F7A1B5', T, ellipse_pts(j * 30, -j * 22 + 8 * math.sin(T * 6 + j), 24, 22, 18), seed + j, 5, amp=.5)
    face2(c, 150, -110, .45, 'happy', T); c.restore()
def toothbrush(c, x, y, s, T, rot=0.0, seed=1671):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(max(s, 1e-3), max(s, 1e-3))
    ink(c, '3A8FD1', T, [(-20, -40), (300, -26), (300, 4), (-20, 18)], seed, 6, amp=.6)
    ink(c, 'FFFFFF', T, [(-130, -70), (-20, -70), (-20, -40), (-130, -40)], seed + 1, 5, amp=.5)
    for j in range(6): c.move_to(-125 + j * 20, -70); c.line_to(-125 + j * 20, -40)
    c.set_source_rgba(.7, .75, .8, 1); c.set_line_width(3); c.stroke()
    ink(c, 'BFE3F5', T, [(-135, -100), (-15, -100), (-15, -72), (-135, -72)], seed + 2, 4, amp=.8)
    c.restore()
def foam(c, x, y, T, n=8, spread=200):
    for j in range(n):
        ph = (T * 1.5 + j / n) % 1; bx = x - spread / 2 + (j * 61) % spread; by = y - 60 * ph
        ink(c, 'FFFFFF', T, ellipse_pts(bx, by, 14 + 10 * ph, 14 + 10 * ph, 16), 1680 + j, 3, amp=.4)
def carrot(c, x, y, s, T, mood='happy', seed=1701):
    shadow(c, x, y + 170 * s, 50 * s); c.save(); c.translate(x, y); c.rotate(.15); c.scale(max(s, 1e-3), max(s, 1e-3))
    P = [(-55, -120), (55, -120), (10, 170), (-10, 170)]
    ink(c, 'F28C28', T, P, seed, 8, amp=.8); _shade(c, wob_pts(P, T, .8, seed), 'FFB466', 'B85A10')
    for j in range(3): ink(c, None, T, [(-40 + j * 10, -60 + j * 60), (-10 + j * 10, -55 + j * 60)], seed + 3 + j, 3, close=False, amp=.4)
    for j in range(3): ink(c, '3FAE5A', T, [(-20 + j * 20, -120), (-40 + j * 40, -200), (-10 + j * 20, -125)], seed + 6 + j, 5, amp=.5)
    face2(c, 0, -40, .75, mood, T); c.restore()
def mooli(c, x, y, s, T, mood='happy', seed=1721):
    shadow(c, x, y + 170 * s, 50 * s); c.save(); c.translate(x, y); c.rotate(-.12); c.scale(max(s, 1e-3), max(s, 1e-3))
    P = [(-50, -110), (50, -110), (40, 120), (0, 175), (-40, 120)]
    ink(c, 'FBF7EE', T, P, seed, 8, amp=.8); _shade(c, wob_pts(P, T, .8, seed), 'FFFFFF', 'C9C2B0')
    for j in range(3): ink(c, '3FAE5A', T, [(-20 + j * 20, -110), (-50 + j * 50, -210), (-5 + j * 20, -115)], seed + 6 + j, 5, amp=.5)
    face2(c, 0, -30, .75, mood, T); c.restore()
def apple(c, x, y, s, T, mood='happy', seed=1741):
    shadow(c, x, y + 120 * s, 90 * s); c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    P = [(0, -80), (50, -115), (110, -70), (115, 20), (70, 110), (0, 95), (-70, 110), (-115, 20), (-110, -70), (-50, -115)]
    ink(c, 'E6464F', T, P, seed, 8, amp=.9); _shade(c, wob_pts(P, T, .9, seed), 'FF8A8F', '9E1E28')
    path(c, wob_pts(P, T, .9, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    ink(c, None, T, [(0, -85), (8, -140)], seed + 1, 7, close=False, amp=.3); ink(c, '3FAE5A', T, [(8, -125), (60, -150), (20, -115)], seed + 2, 5, amp=.4)
    face2(c, 0, 10, .85, mood, T); c.restore()
def candy(c, x, y, s, T, col='F25C9A', seed=1761, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(max(s, 1e-3), max(s, 1e-3))
    for sd in (-1, 1): ink(c, col, T, [(sd * 50, 0), (sd * 95, -35), (sd * 95, 35)], seed + (sd > 0), 5, amp=.5)
    ink(c, col, T, ellipse_pts(0, 0, 55, 45, 24), seed + 2, 6, amp=.6)
    c.move_to(-40, -20); c.line_to(40, 20); c.move_to(-40, 10); c.line_to(20, 35); c.set_source_rgba(1, 1, 1, .8); c.set_line_width(6); c.stroke(); c.restore()
def ice(c, x, y, s, T, seed=1781):
    ink(c, 'CFEFFF', T, [(x - 60 * s, y - 60 * s), (x + 60 * s, y - 50 * s), (x + 55 * s, y + 60 * s), (x - 55 * s, y + 55 * s)], seed, 6, amp=.7)
    c.move_to(x - 30 * s, y - 30 * s); c.line_to(x - 5 * s, y - 35 * s); c.set_source_rgba(1, 1, 1, .9); c.set_line_width(7); c.stroke()

# ---------- scenes
def scene_s1(fr, t, T):   # hook / cover (0-5.03)
    fr[:] = bg(BGC['s1']); s, c = layer()
    tooth(c, 540, 1110, 1.35, T, 'sad', hole=1.0)
    if t < 3.01 or True:
        worm(c, 590, 1000, .9, T)
    if t > 3.01: big_x(c, 720, 860, 110, back(clamp((t - 3.01) / .3)))
    comp(fr, s)
    title(fr, 'दाँत में कीड़ा?', t + 2, 3, 120)
    title2(fr, 'सच ये है' if t < 3.01 else 'कोई कीड़ा नहीं', (t + 2) if t < 3.01 else (t - 3.01), 0, 112)

def scene_s2(fr, t, T):   # bacteria + acid (0-7.22)
    fr[:] = bg(BGC['s2']); s, c = layer()
    hole = .3 + .7 * ease(clamp((t - 4.4) / 1.6))
    tooth(c, 540, 1150, 1.25, T, 'sad' if t > 2.1 else 'wow', hole=hole)
    for j, (bx, by) in enumerate(((240, 900), (840, 920), (220, 1250), (860, 1260), (380, 830))):
        k = back(clamp((t - .2 - .15 * j) / .3))
        if k > 0: bacteria(c, bx, by, 1.1 * k, T, 1631 + j)
    if t > 2.1:
        candy(c, 540, 820, .7 * back(clamp((t - 2.1) / .3)), T, rot=.3)
        for j in range(5):
            ph = ((t - 2.1) * .8 + j / 5) % 1; acid_drop(c, 420 + j * 60, 900 + ph * 180, 1.2, T, 1651 + j)
    comp(fr, s); title(fr, 'छेद बनाते हैं', t + .2, 0, 116); title2(fr, 'बैक्टीरिया', t, 3, 120)
    if 2.13 < t < 4.43: pcard(fr, 'मीठा खाकर एसिड', 540, 1430 - 40, t - 2.13, 52, 0, -2)
    if t > 4.43: pcard(fr, 'एसिड = खोखला दाँत', 540, 1430 - 40, t - 4.43, 52, 0, 2)

def scene_s3(fr, t, T):   # hole can't refill + 4 habits (0-8.77)
    fr[:] = bg(BGC['s3']); s, c = layer()
    if t < 4.62:
        tooth(c, 330, 1150, 1.1, T, 'sad', hole=1.0)
        if t > 2.0:
            oil_bottle(c, 820, 1160, .9 * back(clamp((t - 2.0) / .35)), T, tilt=.3)
            big_x(c, 820, 1160, 130, back(clamp((t - 2.6) / .3)))
        comp(fr, s); title(fr, 'छेद बन गया तो', t + .2, 0, 116)
        if t > 2.21: title2(fr, 'नुस्खा नहीं भरता', t - 2.21, 3, 110)
    else:
        u = t - 4.62
        tooth(c, 540, 1130, 1.1, T, 'happy', hop_=.3 * hop(T, .6))
        for j, (lab, x, y) in enumerate((('रात को ब्रश', 250, 900), ('गाजर चबाओ', 830, 920), ('मीठा एक बार', 250, 1340), ('दर्द में लौंग', 830, 1350))):
            v = u - 2.8 - .3 * j
            if v > 0: tick(c, x, y - 80, 30, back(clamp(v / .3)))
        comp(fr, s); title(fr, 'नया छेद रुकेगा', u + .2, 0, 116)
        if u > 2.3: title2(fr, 'इन 4 आदतों से', u - 2.3, 3, 112)
        for j, (lab, x, y) in enumerate((('रात को ब्रश', 250, 900), ('गाजर चबाओ', 830, 920), ('मीठा एक बार', 250, 1340), ('दर्द में लौंग', 830, 1350))):
            v = u - 2.8 - .3 * j
            if v > 0: pcard(fr, lab, x, y, v, 42, 2, (-3, 3, -2, 2)[j])

def scene_s4(fr, t, T):   # 1 night brush (0-8.28)
    fr[:] = bg(BGC['s4']); s, c = layer()
    moon(c, 860, 880, 80, T)
    for j in range(6):
        sx, sy = 150 + j * 150, 840 + (j % 3) * 60; star(c, sx, sy, 10 + 4 * math.sin(T * 3 + j), 'FFF1B0')
    if t < 2.61:
        tooth(c, 480, 1160, 1.2, T, 'squint'); bx = 600 + 60 * math.sin(T * 14)
        toothbrush(c, bx, 1020, 1.0, T, -.2); foam(c, 480, 1000, T, 8, 240)
        comp(fr, s); title(fr, '1  रात को ब्रश', t + .2, 0, 116); title2(fr, 'ज़रूर', t, 3, 120)
    else:
        u = t - 2.61
        tooth(c, 540, 1160, 1.2, T, 'squint', hole=.35 * ease(clamp((u - 2.5) / 3)))
        zzz(c, 700, 960, T)
        for j, (bx, by) in enumerate(((240, 1000), (840, 1250), (230, 1300))):
            bacteria(c, bx + 20 * math.sin(T * 3 + j), by, .95, T, 1640 + j, 'happy')
        if u > 2.5:
            for j in range(4):
                ph = ((u - 2.5) * .8 + j / 4) % 1; acid_drop(c, 440 + j * 70, 960 + ph * 150, 1.1, T, 1655 + j)
        comp(fr, s); title(fr, 'सोते वक़्त', u + .2, 0, 116)
        title2(fr, 'थूक कम बनता' if u < 2.52 else 'बैक्टीरिया की पार्टी', u if u < 2.52 else (u - 2.52), 3, 106)

def scene_s5(fr, t, T):   # 2 crunchy (0-9.12)
    fr[:] = bg(BGC['s5']); s, c = layer()
    if t < 4.34:
        for j, (fn, x, t0) in enumerate(((carrot, 220, 1.74), (mooli, 540, 2.64), (apple, 860, 3.34))):
            if t > t0 - .2: fn(c, x, 1150, 1.1 * back(clamp((t - t0 + .2) / .35)), T, 'happy')
        comp(fr, s); title(fr, '2  खाने के बाद', t + .2, 0, 116); title2(fr, 'गाजर, मूली, सेब', t - .3, 3, 108)
    else:
        u = t - 4.34
        tooth(c, 380, 1150, 1.1, T, 'happy'); carrot(c, 820, 1150, 1.0, T, 'happy')
        c.move_to(560, 1000 + 20 * math.sin(T * 10)); c.line_to(660, 1000 - 20 * math.sin(T * 10)); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
        if u > 1.6:
            drops(c, 300, 850, 330, 1080, u - 1.6, '9FD6F0', 4)
        for j in range(3):
            v = u - 1.9 - .2 * j
            if v > 0: acid_drop(c, 300 + j * 70, 1260 + 200 * ease(clamp(v / .8)), 1.0, T, 1660 + j)
        comp(fr, s); title(fr, 'दाँत रगड़ते हैं', u + .2, 0, 116)
        if u > 1.64: title2(fr, 'थूक एसिड धो देता', u - 1.64, 3, 104)

def scene_s6(fr, t, T):   # 3 sugar (0-6.61)
    fr[:] = bg(BGC['s6']); s, c = layer()
    if t < 2.71:
        for j, (x, y) in enumerate(((200, 950), (540, 900), (880, 960), (300, 1250), (780, 1260))):
            v = t - .1 * j
            if v > 0: candy(c, x, y, .9 * back(clamp(v / .3)), T, ('F25C9A', 'F2C14E', '5BC0EB', 'F28C28', '9BD34A')[j], 1765 + j, .4 * math.sin(j))
        tooth(c, 540, 1120, .8, T, 'wow'); big_x(c, 540, 1100, 260, back(clamp((t - 1.5) / .3)))
        comp(fr, s); title(fr, '3  मीठा बार-बार', t + .2, 0, 112); title2(fr, 'नहीं', t - .2, 3, 124)
    else:
        u = t - 2.71
        candy(c, 300, 1120, 1.1, T, 'F25C9A', 1770)
        tick(c, 300, 960, 40, back(clamp(u / .3)))
        glass(c, 760, 1150, 1.0 * back(clamp((u - 2.3) / .35)), T, 'happy', steam_k=0)
        comp(fr, s); title(fr, 'एक बार में खाओ', u + .2, 0, 112)
        if u > 2.32: title2(fr, 'फिर पानी से कुल्ला', u - 2.32, 3, 104)

def scene_s7(fr, t, T):   # 4 laung (0-9.96)
    fr[:] = bg(BGC['s7']); s, c = layer()
    if t < 2.65:
        tooth(c, 330, 1160, 1.1, T, 'sad', hole=.8); laung(c, 790, 1150, 1.25 * back(clamp(t / .35)), T, 'happy')
        comp(fr, s); title(fr, '4  दर्द हो तो', t + .2, 0, 116); title2(fr, 'लौंग', t - .1, 3, 124)
    elif t < 7.37:
        u = t - 2.65
        tooth(c, 380, 1170, 1.15, T, 'squint' if u > 2.6 else 'sad', hole=.8, cotton=back(clamp((u - 2.6) / .35)))
        oil_bottle(c, 820, 1150, .85, T, tilt=-.5 * ease(clamp(u / .5)))
        if u < 2.6: drops(c, 760, 1000, 460, 1000, u, 'F2C14E', 1)
        comp(fr, s); title(fr, 'रुई पर 1 बूँद', u + .2, 0, 116); title2(fr, 'लौंग का तेल', u, 3, 112)
    else:
        u = t - 7.37
        tooth(c, 540, 1170, 1.15, T, 'wow', hole=.8)
        ink(c, 'F28CA0', T, [(380, 1300), (700, 1300), (700, 1360), (380, 1360)], 1790, 6, amp=1.0)
        big_x(c, 540, 1330, 70, back(clamp((u - .3) / .3)))
        comp(fr, s); title(fr, 'मसूड़े पर सीधा', u + .2, 0, 112); title2(fr, 'नहीं, जलन होगी', u, 3, 108)

def scene_s8(fr, t, T):   # signs → fill (0-7.67)
    fr[:] = bg(BGC['s8']); s, c = layer()
    if t < 5.7:
        tooth(c, 540, 1150, 1.25, T, 'sad', spot=back(clamp((t - 1.59) / .35)), shiver=1.0 if t < 3.6 else 0)
        ice(c, 220, 1000, 1.0 * back(clamp(t / .3)), T); chai_cup(c, 860, 1020, .65 * back(clamp((t - .4) / .3)), T, 'happy', cubes=0)
        steam(c, 860, 920, T, 2)
        comp(fr, s); title(fr, 'ठंडा-गरम लगे?', t + .2, 0, 116)
        if t > 1.59: title2(fr, 'या काला दाग?', t - 1.59, 3, 110)
        if t > 3.66: pcard(fr, 'छेद बन चुका है', 540, 1400 - 40, t - 3.66, 52, 0, -2)
    else:
        u = t - 5.7
        tooth(c, 540, 1150, 1.25, T, 'happy', hole=1.0, filled=back(clamp(u / .4)))
        tick(c, 760, 900, 55, back(clamp((u - .5) / .3)))
        comp(fr, s); title(fr, 'भरवाना ही', u + .2, 0, 120); title2(fr, 'इलाज है', u, 3, 120)

def scene_s9(fr, t, T):   # recap
    fr[:] = bg(BGC['s9']); s, c = layer()
    tooth(c, 540, 1290, .85, T, 'happy', hop_=.25 * hop(T, .6))
    comp(fr, s); title(fr, 'याद रखो', t + .2, 3, 120)
    if t > 1.32: title2(fr, 'कीड़ा नहीं, बैक्टीरिया', t - 1.32, 0, 100)
    for j, (txt, x, y, ts, r_) in enumerate((('रात को ब्रश', 300, 790, 3.17, -3), ('खाने के बाद गाजर', 760, 880, 4.36, 3), ('मीठा एक बार में', 300, 980, 6.06, 2), ('दर्द में लौंग', 780, 1070, 7.66, -2))):
        if t > ts: pcard(fr, txt, x, y, t - ts, 52, 2, r_)
