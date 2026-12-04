
# ---------- 92 hari mirch: chilli character, alarm, flame, heart
TOTAL = 73.4
BGC = dict(s1='D2453A', s2='5B6BD6', s3='E9893A', s4='2E9E6B', s5='F0A23B', s6='9C5BB8', s7='E0617A', s8='3A8FD1', s9='E25C8A', s10='17756B', s11='7B4FC9', s12='145C45')

def chilli(c, x, y, s, T, mood='happy', seed=3101, rot=0.0, hop_=0.0, cut=False):
    y -= 40 * hop_ * s; shadow(c, x, y + 150 * s, 110 * s); c.save(); c.translate(x, y); c.rotate(rot); c.scale(max(s, 1e-3), max(s, 1e-3))
    P = []
    def _c(u): return (-170 + 360 * u, -20 + 70 * u * u - 30 * u)
    def _w(u): return 36 * (1 - u ** 1.7) + 3
    for i in range(30):
        u = i / 29; cx, cy = _c(u); P.append((cx, cy - _w(u)))
    for i in range(29, -1, -1):
        u = i / 29; cx, cy = _c(u); P.append((cx, cy + _w(u)))
    ink(c, '3FAE3A', T, P, seed, 8, amp=.8); _shade(c, wob_pts(P, T, .8, seed), '8BDB6A', '1E6B1C')
    path(c, wob_pts(P, T, .8, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    if cut:
        for j in range(6): ink(c, 'FFF3C4', T, ellipse_pts(0 + j * 26, 10 + 8 * math.sin(j), 7, 5, 10), seed + 20 + j, 3, amp=.3)
    ink(c, '2D7A26', T, [(-168, -46), (-196, -40), (-204, -20), (-196, 0), (-168, 6)], seed + 1, 6, amp=.5)
    c.move_to(-200, -22); c.curve_to(-230, -30, -250, -60, -240, -95); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke()
    face2(c, -80, -22, .6, mood, T, blink=((int(T * 8) + seed) % 41 == 0)); c.restore()
def alarm(c, x, y, s, T, ring=1.0, seed=3141):
    sh = 8 * ring * math.sin(T * 40); c.save(); c.translate(x + sh, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    B = [(-90, 60), (-70, -60), (0, -110), (70, -60), (90, 60)]; ink(c, 'E0453A', T, B, seed, 8, amp=.7)
    ink(c, '3A3A3A', T, [(-110, 60), (110, 60), (110, 90), (-110, 90)], seed + 1, 6, amp=.5)
    ink(c, 'FFE14D', T, ellipse_pts(0, 110, 22, 18, 16), seed + 2, 5, amp=.4); c.restore()
    if ring > 0:
        for j in (-1, 1):
            for k in range(3):
                r0 = 140 + 40 * k; c.arc(x, y - 10, r0 * s, (-.5 if j > 0 else math.pi - .5) * 1, (.5 if j > 0 else math.pi + .5))
                c.set_source_rgba(1, 1, 1, ring * (.9 - .25 * k)); c.set_line_width(8); c.stroke(); c.new_path()
def flame(c, x, y, s, T, seed=3161):
    f = 1 + .08 * math.sin(T * 14 + seed); c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s * f, 1e-3))
    ink(c, 'FF8A1F', T, [(0, -120), (45, -40), (60, 30), (30, 80), (-30, 80), (-60, 30), (-40, -30)], seed, 6, amp=1.2)
    ink(c, 'FFD23F', T, [(0, -40), (25, 10), (25, 55), (-25, 55), (-25, 10)], seed + 1, 0, amp=1.0); c.restore()
def heart(c, x, y, s, T, mood='happy', seed=3181, beat=True):
    k = 1 + (.06 * max(0, math.sin(T * 8)) if beat else 0); c.save(); c.translate(x, y); c.scale(max(s * k, 1e-3), max(s * k, 1e-3))
    P = []
    for i in range(48):
        a = 2 * math.pi * i / 48; P.append((16 * math.sin(a) ** 3 * 9, -(13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a)) * 9))
    ink(c, 'E2403A', T, P, seed, 8, amp=.8); _shade(c, wob_pts(P, T, .8, seed), 'FF8C80', '8E1E18')
    path(c, wob_pts(P, T, .8, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    face2(c, 0, 0, .9, mood, T); c.restore()
def sparkles(c, x, y, T, n=6, R=200):
    for j in range(n):
        a = j * 2 * math.pi / n + T * .6; rr = R + 20 * math.sin(T * 3 + j)
        star(c, x + rr * math.cos(a), y + rr * math.sin(a) * .8, 24 + 6 * math.sin(T * 5 + j))
def sweat(c, x, y, T, k=1.0):
    for j in range(3):
        ph = (T * .9 + j / 3) % 1; xx = x + (j - 1) * 70; yy = y + ph * 90
        c.move_to(xx, yy - 18); c.curve_to(xx + 14, yy, xx + 10, yy + 14, xx, yy + 14); c.curve_to(xx - 10, yy + 14, xx - 14, yy, xx, yy - 18)
        c.set_source_rgba(.55, .82, 1, k * (1 - ph)); c.fill()

# ---------- scenes
def scene_s1(fr, t, T):   # cover (0-3.94)
    fr[:] = bg(BGC['s1']); s, c = layer()
    chilli(c, 420, 1080, 1.35, T, 'happy', rot=-.15); chilli(c, 620, 1330, 1.35, T, 'happy', seed=3105, rot=.1)
    comp(fr, s)
    title(fr, 'रोज़ 2 हरी मिर्च खाओ', t + 2, 0, 104); title2(fr, 'शरीर में होंगे 7 बदलाव!', t + 2, 3, 100)

def scene_s2(fr, t, T):   # signal (0-6.66)
    fr[:] = bg(BGC['s2']); s, c = layer()
    chilli(c, 300, 1200, 1.1, T, 'happy', rot=-.2)
    if t > 4.2: alarm(c, 760, 1150, 1.25, T, ring=clamp((t - 4.2) / .4))
    else: alarm(c, 760, 1150, 1.25, T, ring=0)
    comp(fr, s); title(fr, 'तीखापन स्वाद नहीं', t + .2, 0, 112)
    if t > 3.6: title2(fr, 'एक सिग्नल है', t - 3.6, 3, 116)

def scene_s3(fr, t, T):   # 1 metabolism (0-5.0)
    fr[:] = bg(BGC['s3']); s, c = layer()
    blob(c, 540, 1180, 1.5, T, 'squint', scarf=False)
    for j in range(5): flame(c, 220 + j * 160, 1420 - (j % 2) * 30, .7 * back(clamp((t - .9 - .12 * j) / .3)), T, 3161 + j)
    if t > 2.7: sweat(c, 540, 930, T)
    comp(fr, s); title(fr, '1  मेटाबॉलिज़्म तेज़', t + .2, 0, 108)
    if t > 2.71: title2(fr, 'ज़्यादा कैलोरी जलती', t - 2.71, 3, 104)

def scene_s4(fr, t, T):   # 2 digestion (0-6.5)
    fr[:] = bg(BGC['s4']); s, c = layer()
    if t < 3.47:
        stomach(c, 380, 1180, 1.2, T, 'happy'); chilli(c, 800, 1200, .85, T, 'happy', rot=.3)
        comp(fr, s); title(fr, '2  हाज़मा', t + .2, 0, 120)
        if t > 1.53: title2(fr, 'अल्सर नहीं बनाती', t - 1.53, 3, 108)
    else:
        u = t - 3.47
        stomach(c, 540, 1180, 1.4, T, 'happy'); drops(c, 540, 900, 540, 1080, T, '9BE07A')
        comp(fr, s); title(fr, 'पेट के रस बढ़ते', u + .2, 0, 112)
        if u > 2.2: title2(fr, 'भारीपन कम', u - 2.2, 3, 120)

def scene_s5(fr, t, T):   # 3 vit C (0-7.4)
    fr[:] = bg(BGC['s5']); s, c = layer()
    tl = 110 * ease(clamp((t - 2.6) / .8))
    c.move_to(140, 1300 - tl); c.line_to(940, 1300 + tl); c.set_source_rgb(*INK); c.set_line_width(12); c.stroke()
    ink(c, '6B4A2E', T, [(500, 1300), (580, 1300), (560, 1440), (520, 1440)], 3191, 6, amp=.5)
    lemon(c, 260, 1200 - tl * .85, .9, T, 'sad' if t > 3.4 else 'happy')
    for j in range(4):
        if t > 2.2 + .1 * j: chilli(c, 800, 1190 + tl * .85 - j * 50, .5, T, 'happy', seed=3110 + j, rot=.05 * (j - 1))
    comp(fr, s); title(fr, '3  विटामिन सी', t + .2, 0, 116)
    if t > 2.26: title2(fr, 'नींबू से 4 गुना', t - 2.26, 3, 112)
    if t > 5.17: pcard(fr, 'इम्यूनिटी + स्किन', CX, 760, t - 5.17, 54, 2, -2)

def scene_s6(fr, t, T):   # 4 sugar (0-4.5)
    fr[:] = bg(BGC['s6']); s, c = layer()
    sugar_graph(c, T, clamp(t / 1.0), clamp((t - 1.4) / 1.2))
    comp(fr, s); title(fr, '4  शुगर', t + .2, 0, 124)
    if t > 1.43: title2(fr, 'खाने के साथ = धीरे चढ़े', t - 1.43, 3, 96)

def scene_s7(fr, t, T):   # 5 heart (0-4.65)
    fr[:] = bg(BGC['s7']); s, c = layer()
    vein2(c, 1300, T, open_=clamp((t - 1.5) / 1.4))
    heart(c, 540, 1020, 1.0, T, 'happy')
    comp(fr, s); title(fr, '5  दिल', t + .2, 0, 124)
    if t > 1.52: title2(fr, 'नसें ढीली, बीपी ठीक', t - 1.52, 3, 104)

def scene_s8(fr, t, T):   # 6 pain (0-5.35)
    fr[:] = bg(BGC['s8']); s, c = layer()
    blob(c, 360, 1180, 1.35, T, 'sad' if t < 3.4 else 'happy', scarf=False, seed=11)
    ache(c, 240, 1080, T, k=1 - clamp((t - 3.0) / 1.2)); ache(c, 480, 1120, T, k=1 - clamp((t - 3.0) / 1.2))
    k = back(clamp((t - 1.6) / .3))
    if k > 0:
        c.save(); c.translate(790, 1180); c.rotate(-.25); c.scale(k, k)
        ink(c, 'FBF7EE', T, [(-70, -170), (70, -170), (60, 150), (-60, 150)], 3201, 7, amp=.6)
        ink(c, 'E0453A', T, [(-40, 150), (40, 150), (40, 210), (-40, 210)], 3202, 6, amp=.5)
        c.restore(); chilli(c, 790, 1150, .38 * k, T, 'happy', seed=3120, rot=-.25)
    comp(fr, s); title(fr, '6  दर्द', t + .2, 0, 124)
    if t > 1.58: title2(fr, 'दर्द की क्रीम में यही', t - 1.58, 3, 104)

def scene_s9(fr, t, T):   # 7 mood (0-4.65)
    fr[:] = bg(BGC['s9']); s, c = layer()
    blob(c, 540, 1180, 1.5, T, 'happy', scarf=False, seed=9); sparkles(c, 540, 1130, T, 7, 280)
    comp(fr, s); title(fr, '7  मूड', t + .2, 0, 124)
    if t > 1.48: title2(fr, 'खुशी वाले केमिकल', t - 1.48, 3, 108)

def scene_s10(fr, t, T):   # method (0-11.55)
    fr[:] = bg(BGC['s10']); s, c = layer()
    if t < 4.2:
        thali(c, 540, 1220, 1.0, T)
        for j in range(2): chilli(c, 420 + j * 240, 1050, .7 * back(clamp((t - .9 - .2 * j) / .3)), T, 'happy', seed=3130 + j, rot=.2 * (j * 2 - 1))
        if t > 4.0: pass
        comp(fr, s); title(fr, 'दिन में 2 छोटी मिर्च', t + .2, 0, 104)
        if t > 2.7: title2(fr, 'हमेशा खाने के साथ', t - 2.7, 3, 104)
        if t > 3.0: pcard(fr, 'खाली पेट नहीं', CX, 1420 - 60, t - 3.0, 48, 2, -2)
    elif t < 8.2:
        u = t - 4.2
        chilli(c, 540, 1180, 1.6, T, 'happy', cut=True)
        comp(fr, s); title(fr, 'ज़्यादा तीखी लगे?', u + .2, 0, 112); title2(fr, 'बीज निकाल दो', u - .7, 3, 116)
    else:
        u = t - 8.2
        glass(c, 260, 1180, .95, T, 'sad', steam_k=0); big_x(c, 260, 1180, 140, back(clamp((u - .3) / .3)))
        bowl(c, 780, 1240, 1.15, T, 'FFFFFF'); tick(c, 780, 1020, 46, back(clamp((u - 1.6) / .3)))
        comp(fr, s); title(fr, 'जलन? पानी नहीं', u + .2, 0, 112)
        if u > 1.6: title2(fr, 'दही या दूध', u - 1.6, 3, 120)

def scene_s11(fr, t, T):   # safety (0-5.4)
    fr[:] = bg(BGC['s11']); s, c = layer()
    stomach(c, 380, 1180, 1.2, T, 'sad'); chilli(c, 800, 1180, .9, T, 'sad', rot=.2)
    if t > 3.9: big_x(c, 800, 1180, 160, back(clamp((t - 3.9) / .3)))
    comp(fr, s); title(fr, 'बस एक बात', t + .2, 0, 120)
    if t > 1.25: title2(fr, 'एसिडिटी, अल्सर, बवासीर', t - 1.25, 3, 96)
    if t > 3.9: pcard(fr, 'तो मिर्च से दूर', CX, 760, t - 3.9, 56, 2, -2)

def scene_s12(fr, t, T):   # recap
    fr[:] = bg(BGC['s12']); s, c = layer()
    for j in range(2): chilli(c, 380 + j * 320, 1240, 1.0, T, 'happy', seed=3140 + j, rot=.25 * (j * 2 - 1), hop_=.3 * hop(T + j * .3, .6))
    comp(fr, s); title(fr, 'याद रखो', t + .2, 3, 124)
    for txt, x, y, ts, r_ in (('2 मिर्च', 290, 800, 1.17, -3), ('खाने के साथ', 700, 800, 2.12, 3), ('बीज निकालकर', 420, 920, 3.19, 2)):
        if t > ts: pcard(fr, txt, x, y, t - ts, 56, 2, r_)
    if t > 4.1: pcard(fr, 'मिर्च से डरने वाले को भेजो', CX, 1030, t - 4.1, 46, 0, -1)
