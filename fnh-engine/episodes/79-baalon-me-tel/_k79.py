
# ---------- 79 baalon-me-tel: girl "Pari" with long hair, hands, coconut, oil bowl, shampoo
TOTAL = 72.9
BGC = dict(s1='F4845F', s1b='9C5BB8', s2='5B6BD6', s3='2E9E6B', s4='F0A23B', s5='17756B', s6='145C45')
HAIR = '3B2216'

def girl(c, x, y, s, T, mood='happy', oil=0.0, tight=0.0, flakes=0.0, shine=0.0, seed=801, L=.8):
    c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    ink(c, 'F28C6A', T, [(-190, 300), (-150, 200), (-60, 165), (60, 165), (150, 200), (190, 300)], seed + 1, 7, amp=.9)   # top / kurta
    hb = None
    if tight < .5:
        yb = 120 + 230 * L
        hb = [(-128, -60), (-150, 40), (-162, 150), (-168, yb - 20)] + [(-168 + j * 28, yb + (16 if j % 2 else 0)) for j in range(13)] + [(168, yb - 20), (162, 150), (150, 40), (128, -60), (0, -150)]
        ink(c, HAIR, T, hb, seed, 8, amp=1.1)
        for j in range(5): ink(c, None, T, [(-110 + j * 55, 40), (-118 + j * 58, yb - 30)], seed + 20 + j, 3, close=False, amp=.8)
        if oil > 0:
            c.save(); path(c, wob_pts(hb, T, 1.1, seed)); c.clip()
            gy = yb - 260 * oil
            lg = cairo.LinearGradient(0, gy, 0, yb + 20); lg.add_color_stop_rgba(0, 1, .8, .3, 0); lg.add_color_stop_rgba(.4, 1, .8, .3, .55); lg.add_color_stop_rgba(1, 1, .85, .35, .75)
            c.rectangle(-200, gy, 400, yb + 40 - gy); c.set_source(lg); c.fill()
            for j in range(4):
                c.move_to(-120 + j * 75, yb - 160 * oil); c.line_to(-110 + j * 75, yb - 40); c.set_source_rgba(1, 1, .85, .8 * oil); c.set_line_width(5); c.stroke()
            c.restore()
    else:   # tight high ponytail
        ink(c, HAIR, T, [(-30, -150), (30, -150), (60, -230), (120, -180), (170, -60), (190, 60), (150, 120), (120, 0), (80, -120), (20, -200)], seed + 2, 8, amp=1.0)
        ink(c, 'F0A23B', T, ellipse_pts(0, -160, 34, 20, 20), seed + 3, 5, amp=.5)
    ink(c, 'FFD9B8', T, [(-34, 120), (34, 120), (34, 175), (-34, 175)], seed + 4, 6, amp=.6)
    P = ellipse_pts(0, 0, 112, 122, 50)
    ink(c, 'FFD9B8', T, P, seed + 5, 8, amp=1.0); _shade(c, wob_pts(P, T, 1.0, seed + 5), 'FFF1E4', 'C9906A')
    path(c, wob_pts(P, T, 1.0, seed + 5)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    if tight >= .5:
        ink(c, HAIR, T, [(-116, -20), (-108, -92), (-56, -128), (0, -136), (56, -128), (108, -92), (116, -20), (90, -86), (0, -110), (-90, -86)], seed + 6, 6, amp=.7)
        for j in range(7):
            a = math.pi + .35 + j * .4; r0, r1 = 135, 165 + 10 * math.sin(T * 20 + j)
            c.move_to(r0 * math.cos(a), -20 + r0 * math.sin(a)); c.line_to(r1 * math.cos(a), -20 + r1 * math.sin(a))
        c.set_source_rgb(*h2('FFE14D')[:3]); c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    else:
        ink(c, HAIR, T, [(-120, -10), (-112, -92), (-58, -130), (0, -138), (58, -130), (112, -92), (120, -10), (82, -66), (30, -84), (-24, -68), (-74, -80)], seed + 6, 6, amp=.8)
    if flakes > 0:
        rng = np.random.default_rng(5)
        for j in range(int(18 * flakes)): c.arc(rng.uniform(-100, 100), rng.uniform(-125, -70), 6, 0, 2 * math.pi)
        c.set_source_rgb(1, 1, 1); c.fill()
    face2(c, 0, 25, 1.05, mood, T, blink=((int(T * 8) + seed) % 37 == 0))
    if shine > 0:
        for j, (px, py) in enumerate(((-130, 120), (140, 220), (-90, 300), (60, -150))):
            r = 24 * shine * (.8 + .3 * math.sin(T * 7 + j))
            c.move_to(px - r, py); c.line_to(px + r, py); c.move_to(px, py - r); c.line_to(px, py + r); c.set_source_rgba(1, 1, 1, shine); c.set_line_width(6); c.stroke()
    c.restore()
def hand(c, x, y, s, T, rot=0.0, seed=851):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(max(s, 1e-3), max(s, 1e-3))
    ink(c, 'F2C9A8', T, [(-34, 0), (34, 0), (30, 90), (-30, 90)], seed, 6, amp=.6)
    ink(c, 'FFD9B8', T, ellipse_pts(0, -20, 52, 44, 26), seed + 1, 6, amp=.6)
    for j in range(4): ink(c, 'FFD9B8', T, ellipse_pts(-36 + j * 24, -66 - 6 * (j in (1, 2)), 12, 22, 16), seed + 2 + j, 5, amp=.4)
    c.restore()
def coconut(c, x, y, s, T, mood='happy', seed=871):
    shadow(c, x, y + 125 * s, 110 * s); c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    legs(c, T, seed, y0=100, y1=128)
    P = ellipse_pts(0, 0, 125, 115, 50)
    ink(c, '7A4A26', T, P, seed, 8, amp=1.2); _shade(c, wob_pts(P, T, 1.2, seed), 'A87346', '4A2A12')
    for j in range(10): a = j * .63; ink(c, None, T, [(110 * math.cos(a), 100 * math.sin(a)), (128 * math.cos(a + .1), 118 * math.sin(a + .1))], seed + 5 + j, 3, close=False, amp=.4)
    path(c, wob_pts(P, T, 1.2, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    ink(c, 'FFFBF0', T, ellipse_pts(0, 8, 84, 74, 36), seed + 1, 6, amp=.7)
    face2(c, 0, 14, 1.0, mood, T, blink=((int(T * 8) + seed) % 41 == 0))
    c.restore()
def shampoo(c, x, y, s, T, mood='happy', seed=891):
    shadow(c, x, y + 160 * s, 80 * s); c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    ink(c, 'F7B2C4', T, [(-75, -80), (75, -80), (85, 150), (-85, 150)], seed, 7, amp=.9)
    ink(c, 'FFFFFF', T, [(-20, -130), (20, -130), (20, -80), (-20, -80)], seed + 1, 6, amp=.5)
    ink(c, 'FFFFFF', T, [(-20, -150), (60, -150), (60, -130), (-20, -130)], seed + 2, 5, amp=.5)
    face2(c, 0, 40, .9, mood, T); c.restore()
def thermo(c, x, y, s, k, T):
    c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    ink(c, 'FBF7EE', T, [(-22, -150), (22, -150), (22, 90), (-22, 90)], 901, 6, amp=.5); ink(c, 'F26B3A', T, ellipse_pts(0, 110, 40, 40, 24), 902, 6, amp=.5)
    h = 230 * k; c.rectangle(-10, 90 - h, 20, h); c.set_source_rgb(*h2('F26B3A')[:3]); c.fill(); c.restore()
def comment_bubble(fr, txt, x, y, t, rot):
    pcard(fr, txt, x, y, t, 46, 0, rot)
def heat_lines(c, x, y, T, k=1.0):
    for j in range(3):
        ph = (T * 1.5 + j / 3) % 1; sx = x - 50 + j * 50; sy = y - ph * 80
        c.move_to(sx, sy); c.curve_to(sx + 14, sy - 20, sx - 14, sy - 40, sx, sy - 60); c.set_source_rgba(1, .55, .2, k * (1 - ph)); c.set_line_width(7); c.stroke()

# ---------- scenes
def scene_s1(fr, t, T):   # hook / cover
    fr[:] = bg(BGC['s1']); s, c = layer()
    girl(c, 470, 1090, 1.2, T, 'sad')
    falling_hair(c, 470, 1190, T, 1.0, 4, 300, 260)
    hair_pile(c, 470, 1420, T, 14)
    oil_bottle(c, 860, 1240, .85, T, tilt=.12)
    comp(fr, s)
    title(fr, 'बालों में तेल लगाते हो?', t + 2, 3, 104); title2(fr, 'फिर भी बाल टूटते हैं?', t + 2, 0, 96)
    if t > 3.35: pcard(fr, 'गलती तरीके में है', 540, 820, t - 3.35, 58, 2, -2)

def scene_s1b(fr, t, T):   # comments asked
    fr[:] = bg(BGC['s1b']); s, c = layer()
    girl(c, 540, 1180, 1.0 * back(clamp(t / .35)), T, 'happy')
    oil_bottle(c, 850, 1300, .7, T)
    comp(fr, s)
    title(fr, 'आपने पूछा था', t + .2, 0, 116)
    if t > 1.93: title2(fr, 'तेल लगाने का सही तरीका', t - 1.93, 3, 92)
    for j, (txt, x, y, ts, r_) in enumerate((('कौन सा तेल?', 270, 860, .3, -4), ('कितनी देर रखें?', 800, 920, .7, 3), ('कैसे लगाएँ?', 260, 1000, 1.1, 2))):
        if t > ts and (t < 1.93 or True): comment_bubble(fr, txt, x, y if t < 1.93 else y + 20, t - ts, r_)

def scene_s2(fr, t, T):   # 3 mistakes (0-15.13)
    fr[:] = bg(BGC['s2']); s, c = layer()
    if t < 1.68:
        for j in range(3): big_x(c, 260 + j * 280, 1150, 70, back(clamp((t - .3 - .25 * j) / .3)))
        girl(c, 540, 1300, .55, T, 'wow')
        comp(fr, s); title(fr, 'पहले 3 गलतियाँ', t + .2, 3, 118); return
    if t < 5.86:
        u = t - 1.68; jx = 34 * math.sin(T * 26)
        girl(c, 540, 1150, 1.15, T, 'sad')
        hand(c, 400 + jx, 1000, 1.0, T, -.5); hand(c, 680 - jx, 1000, 1.0, T, .5)
        for side in (-1, 1):
            for j in range(3): c.move_to(540 + side * (230 + j * 18), 930 + j * 40); c.line_to(540 + side * (270 + j * 18), 930 + j * 40)
        c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
        if u > 1.6: falling_hair(c, 540, 1260, T, 1.0, 5, 340, 200)
        big_x(c, 900, 860, 44, back(clamp((u - .3) / .3)))
        comp(fr, s); title(fr, '1  ज़ोर से रगड़ना', u + .2, 0, 110)
        if u > 1.82: title2(fr, 'बाल जड़ से टूटते', u - 1.82, 3, 104)
    elif t < 9.84:
        u = t - 5.86
        tawa(c, 330, 1210, .7, T, fire=1.0)
        c.save(); c.translate(330, 1195); ink(c, 'F2C14E', T, ellipse_pts(0, 0, 150, 30), 921, 4, amp=.6); c.restore()
        heat_lines(c, 330, 1130, T); steam(c, 330, 1110, T, 3)
        thermo(c, 120, 1120, .7, ease(clamp(u / 1.5)), T)
        if u > 1.8:
            girl(c, 800, 1150, .75 * back(clamp((u - 1.8) / .35)), T, 'sad'); heat_lines(c, 800, 1000, T, 1.0)
        big_x(c, 900, 860, 44, back(clamp((u - .3) / .3)))
        comp(fr, s); title(fr, '2  बहुत गरम तेल', u + .2, 0, 110)
        if u > 2.12: title2(fr, 'स्कैल्प जलता है', u - 2.12, 3, 104)
    else:
        u = t - 9.84
        girl(c, 540, 1150, 1.15, T, 'sad', tight=1.0)
        hand(c, 820, 840 - 20 * abs(math.sin(T * 6)), .9, T, .3)
        if u > 2.9: falling_hair(c, 540, 1280, T, 1.0, 4, 300, 180)
        big_x(c, 900, 860, 44, back(clamp((u - .3) / .3)))
        comp(fr, s); title(fr, '3  कसकर चोटी', u + .2, 0, 112)
        if u > 2.72: title2(fr, 'जड़ें खिंचती हैं', u - 2.72, 3, 104)

def scene_s3(fr, t, T):   # coconut oil (0-8.37)
    fr[:] = bg(BGC['s3']); s, c = layer()
    if t < 3.34:
        coconut(c, 300, 1150, 1.15 * back(clamp((t - 1.5) / .35)), T, 'happy')
        oil_bottle(c, 770, 1170, 1.15 * back(clamp((t - 1.8) / .35)), T)
        comp(fr, s); title(fr, 'अब सही तरीका', t + .2, 0, 118)
        if t > 1.63: title2(fr, 'नारियल का तेल', t - 1.63, 3, 108)
    else:
        u = t - 3.34
        k = ease(clamp(u / 1.6))
        c.save(); c.translate(540, 1150); c.rotate(-.08)
        ink(c, HAIR, T, [(-420, -60), (420, -60), (420, 60), (-420, 60)], 931, 8, amp=1.0)
        c.rectangle(-410, -50, 820 * k, 100); c.set_source_rgba(1, .8, .3, .7); c.fill()
        for j in range(5): ink(c, None, T, [(-400 + j * 10, -30 + j * 15), (400, -30 + j * 15)], 932 + j, 2, close=False, amp=.6)
        c.restore()
        drops(c, 300, 850, 420, 1090, u, 'F2C14E', 3); drops(c, 760, 850, 680, 1080, u + .3, 'F2C14E', 3)
        oil_bottle(c, 540, 870, .6, T, tilt=3.14 * 0)
        if u > 1.76: tick(c, 880, 1300, 60, back(clamp((u - 1.76) / .3)))
        comp(fr, s); title(fr, 'बाल के अंदर तक', u + .2, 0, 110)
        if u > 1.76: title2(fr, 'टूटने से बचाता है', u - 1.76, 3, 104)

def scene_s4(fr, t, T):   # 4 steps (0-20.47)
    fr[:] = bg(BGC['s4']); s, c = layer()
    if t < 5.48:
        bowl(c, 540, 1230, 1.3 * back(clamp(t / .35)), T, '9FD6F0')
        c.save(); c.translate(540, 1200); ink(c, 'DDE1E5', T, [(-110, -20), (-90, 50), (90, 50), (110, -20)], 941, 6, amp=.6); ink(c, 'F2C14E', T, ellipse_pts(0, -20, 110, 22), 942, 5, amp=.5); c.restore()
        heat_lines(c, 540, 1130, T, .8)
        spoon(c, 820, 1000, .8, T, rot=.6)
        if t > 3.62:
            hand(c, 700, 1070 + 20 * math.sin(T * 4), 1.0, T, 2.8); tick(c, 860, 1120, 50, back(clamp((t - 3.9) / .3)))
        comp(fr, s); title(fr, '1  दो चम्मच तेल', t + .2, 0, 112)
        if 1.12 < t < 3.62: title2(fr, 'हल्का गुनगुना', t - 1.12, 3, 108)
        if t > 3.62: title2(fr, 'उँगली सह सके इतना', t - 3.62, 3, 100)
    elif t < 12.22:
        u = t - 5.48
        girl(c, 540, 1060, 1.1, T, 'happy', oil=ease(clamp((u - .6) / 2.5)))
        drops(c, 340, 1180, 380, 1380, u, 'F2C14E', 3); drops(c, 740, 1180, 700, 1380, u + .4, 'F2C14E', 3)
        if u > 4.46:
            for side in (-1, 1):
                ax = 540 + side * 330; c.move_to(ax, 1250); c.line_to(ax - side * 80, 1340); c.move_to(ax - side * 80, 1290); c.line_to(ax - side * 80, 1340); c.line_to(ax - side * 30, 1340)
            c.set_source_rgb(*INK); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
        comp(fr, s); title(fr, '2  लंबाई और सिरों पर', u + .2, 0, 104)
        if u > 4.46: title2(fr, 'यहीं से टूटते हैं', u - 4.46, 3, 106)
    elif t < 17.07:
        u = t - 12.22
        girl(c, 540, 1150, 1.15, T, 'squint', oil=.6)
        for side in (-1, 1):
            a = T * 7 * side; hand(c, 540 + side * 110 + 14 * math.cos(a), 955 + 10 * math.sin(a), .85, T, side * .35, 960 + side)
        if u > 2.89: clock(c, 880, 1300, 85, T, back(clamp((u - 2.89) / .3)))
        comp(fr, s); title(fr, '3  हल्की मालिश', u + .2, 0, 114); title2(fr, 'उँगलियों के पोरों से', u, 3, 100)
        if u > 2.89: pcard(fr, '4 मिनट', 880, 1150, u - 2.89, 56, 2, 3)
    else:
        u = t - 17.07
        clock(c, 320, 1120, 130, T, back(clamp(u / .3)))
        if u > 2.15:
            shampoo(c, 760, 1140, 1.0 * back(clamp((u - 2.15) / .35)), T); bubbles(c, 760, 980, T, 6, 200)
        comp(fr, s); title(fr, '4  आधा घंटा रखो', u + .2, 0, 112)
        pcard(fr, '30 मिनट', 320, 1340, u - .4, 52, 2, -3)
        if u > 2.15: title2(fr, 'फिर शैम्पू से धो लो', u - 2.15, 3, 100)

def scene_s5(fr, t, T):   # when + dandruff (0-8.07)
    fr[:] = bg(BGC['s5']); s, c = layer()
    if t < 3.79:
        for j in range(7):
            lit = j in (1, 4); k = back(clamp((t - .3 - .08 * j) / .3))
            ink(c, 'F4845F' if lit and t > 1.0 else 'FBF7EE', T, ellipse_pts(180 + j * 120, 1080, 46 * k + .01, 46 * k + .01, 24), 970 + j, 6, amp=.6)
            if lit and t > 1.2: tick(c, 180 + j * 120, 1080, 30, back(clamp((t - 1.2) / .3)))
        oil_bottle(c, 540, 1300, .6, T)
        comp(fr, s); title(fr, 'कब लगाएँ?', t + .2, 0, 118)
        if t > .57: title2(fr, 'हफ़्ते में 2 बार', t - .57, 3, 110)
        if t > 2.0: pcard(fr, 'धोने से पहले', 540, 930, t - 2.0, 54, 2, -2)
    else:
        u = t - 3.79
        girl(c, 540, 1130, 1.1, T, 'sad' if u < 1.1 else 'happy', oil=ease(clamp((u - 1.1) / 1.2)) * .8, flakes=1.0)
        big_x(c, 540, 930, 60, back(clamp((u - 1.1) / .3)))
        if u > 1.4: tick(c, 860, 1300, 55, back(clamp((u - 1.4) / .3)))
        comp(fr, s); title(fr, 'डैंड्रफ़ है?', u + .2, 3, 118)
        if u > 1.1: title2(fr, 'स्कैल्प पर तेल नहीं', u - 1.1, 0, 100)
        if u > 1.4: pcard(fr, 'सिर्फ़ लंबाई पर', 820, 1150, u - 1.4, 46, 2, 3)

def scene_s6(fr, t, T):   # recap
    fr[:] = bg(BGC['s6']); s, c = layer()
    girl(c, 540, 1220, 1.0, T, 'happy', oil=.5, shine=1.0)
    oil_bottle(c, 860, 1330, .55, T)
    comp(fr, s)
    title(fr, 'याद रखो', t + .2, 3, 120)
    for j, (txt, x, y, ts, r_) in enumerate((('गुनगुना नारियल तेल', 330, 780, 1.36, -3), ('सिरों पर ज़्यादा', 760, 880, 2.66, 3), ('हल्के हाथ', 300, 980, 4.36, 2), ('धोने से पहले', 780, 1060, 5.16, -2))):
        if t > ts: pcard(fr, txt, x, y, t - ts, 46, 2, r_)
    if t > 6.73: title2(fr, 'आप कौन सा तेल लगाते हो?', t - 6.73, 0, 88)
