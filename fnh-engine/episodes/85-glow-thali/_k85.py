
# ---------- 85 glow-thali: girl dull->glow, cream jars, thali, amla, egg, dal, walnut, collagen springs
TOTAL = 63.4
BGC = dict(s1='E25C8A', s2='9C5BB8', s3='F0A23B', s4='5B6BD6', s5='17756B', s6='3A8FD1', s7='7B4FC9', s8='145C45')

def glow_girl(c, x, y, s, T, mood='happy', dull=0.0, glow=0.0, seed=1801):
    if glow > 0:
        rg = cairo.RadialGradient(x, y, 40 * s, x, y, 330 * s); rg.add_color_stop_rgba(0, 1, .95, .7, .65 * glow); rg.add_color_stop_rgba(1, 1, .95, .7, 0)
        c.arc(x, y, 330 * s, 0, 6.28); c.set_source(rg); c.fill()
    girl(c, x, y, s, T, mood, shine=glow, seed=seed, L=.45)
    if dull > 0:
        c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
        path(c, ellipse_pts(0, 0, 110, 120, 40)); c.set_source_rgba(.55, .55, .5, .38 * dull); c.fill(); c.restore()
def cream_jar(c, x, y, s, T, col='F7B2C4', seed=1821, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(max(s, 1e-3), max(s, 1e-3))
    ink(c, col, T, [(-80, -40), (80, -40), (75, 70), (-75, 70)], seed, 7, amp=.6)
    ink(c, 'FFFFFF', T, [(-88, -80), (88, -80), (88, -40), (-88, -40)], seed + 1, 6, amp=.5)
    ink(c, 'FFF6D8', T, ellipse_pts(0, 15, 40, 22, 20), seed + 2, 4, amp=.4); c.restore()
def thali(c, x, y, s, T, k=1.0, seed=1841):
    c.save(); c.translate(x, y); c.scale(max(s * k, 1e-3), max(s * k, 1e-3))
    ink(c, 'D9DEE3', T, ellipse_pts(0, 0, 230, 90, 40), seed, 8, amp=.8); ink(c, 'EEF1F4', T, ellipse_pts(0, -6, 185, 66, 36), seed + 1, 4, amp=.6)
    c.restore()
def amla(c, x, y, s, T, mood='happy', seed=1861, hop_=0.0):
    y -= 40 * hop_ * s; shadow(c, x, y + 110 * s, 90 * s); c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    P = ellipse_pts(0, 0, 105, 98, 40)
    ink(c, 'B7D65A', T, P, seed, 8, amp=.9); _shade(c, wob_pts(P, T, .9, seed), 'E2F59A', '6E8E22')
    for a in (-1.0, -.35, .35, 1.0): ink(c, None, T, [(100 * math.sin(a) * .9, -95 * math.cos(a)), (60 * math.sin(a), 0), (100 * math.sin(a) * .9, 95 * math.cos(a))], seed + int(a * 10) + 20, 3, close=False, amp=.4)
    path(c, wob_pts(P, T, .9, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    face2(c, 0, 10, .9, mood, T, blink=((int(T * 8) + seed) % 39 == 0)); c.restore()
def egg(c, x, y, s, T, mood='happy', seed=1881):
    shadow(c, x, y + 120 * s, 70 * s); c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    P = [(70 * math.sin(a) * (1 - .18 * math.cos(a)), -110 * math.cos(a)) for a in [2 * math.pi * i / 40 for i in range(40)]]
    ink(c, 'FFF6E8', T, P, seed, 8, amp=.7); _shade(c, wob_pts(P, T, .7, seed), 'FFFFFF', 'D9C9AE')
    path(c, wob_pts(P, T, .7, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    face2(c, 0, 20, .8, mood, T); c.restore()
def walnut(c, x, y, s, T, mood='happy', seed=1901):
    shadow(c, x, y + 95 * s, 75 * s); c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    P = ellipse_pts(0, 0, 90, 82, 36)
    ink(c, 'C79A5E', T, P, seed, 8, amp=1.3); _shade(c, wob_pts(P, T, 1.3, seed), 'E8C08A', '7A5228')
    ink(c, None, T, [(0, -82), (6, -30), (-4, 20), (0, 82)], seed + 2, 4, close=False, amp=.8)
    for j in range(4): ink(c, None, T, [(-70 + j * 40, -40 + 30 * (j % 2)), (-50 + j * 40, -10 + 30 * (j % 2))], seed + 5 + j, 3, close=False, amp=.8)
    path(c, wob_pts(P, T, 1.3, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    face2(c, 0, 15, .75, mood, T); c.restore()
def springs(c, x, y, s, T, stiff=0.0, n=4):
    for j in range(n):
        yy = y - 120 * s + j * 80 * s; amp = 26 * s * (1 - .7 * stiff); fq = 8
        pts = [(x - 260 * s + i * 520 * s / 60, yy + amp * math.sin(i / 60 * fq * 2 * math.pi + T * (3 - 2.5 * stiff) + j)) for i in range(61)]
        c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]
        c.set_source_rgba(*h2('F7B2C4' if stiff < .5 else 'C9A27A')); c.set_line_width(14 * s); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke_preserve()
        c.set_source_rgba(0, 0, 0, .0); c.stroke()
        if stiff > 0:
            for i in range(5):
                bx = x - 200 * s + i * 100 * s + 20 * j * s; c.arc(bx, yy, 16 * s * stiff, 0, 6.28); c.set_source_rgba(.95, .95, .98, .95 * stiff); c.fill()

# ---------- scenes
def scene_s1(fr, t, T):   # hook / cover (0-6.16)
    fr[:] = bg(BGC['s1']); s, c = layer()
    glow_girl(c, 540, 1060, 1.25, T, 'sad', dull=1.0)
    for j, (x, y, col) in enumerate(((200, 1250, 'F7B2C4'), (880, 1240, 'BFE3F5'), (240, 1430 - 60, 'FFE14D'))):
        cream_jar(c, x, y, .8, T, col, 1821 + j, .1 * math.sin(j))
    if t > 2.99:
        for j, (x, y) in enumerate(((200, 1250), (880, 1240), (240, 1370))): big_x(c, x, y, 60, back(clamp((t - 3.0 - .15 * j) / .3)))
        thali(c, 830, 1420 - 50, .55, T, back(clamp((t - 4.9) / .35)))
    comp(fr, s)
    title(fr, 'महँगी क्रीम, फिर भी', t + 2, 0, 100); title2(fr, 'चेहरा फीका?', t + 2, 3, 116)

def scene_s2(fr, t, T):   # 4 things (0-3.58)
    fr[:] = bg(BGC['s2']); s, c = layer()
    thali(c, 540, 1230, 1.6, T, back(clamp(t / .35)))
    for j, (fn, x, y, sc, t0) in enumerate(((amla, 300, 1110, .75, .61), (egg, 460, 1100, .7, 1.01), (walnut, 630, 1120, .75, 1.81), (glass, 800, 1100, .7, 2.41))):
        k = back(clamp((t - t0) / .3))
        if k > 0:
            if fn is glass: glass(c, x, y, sc * k, T, 'happy', steam_k=0)
            else: fn(c, x, y, sc * k, T, 'happy')
    comp(fr, s); title(fr, 'चमक थाली से', t + .2, 3, 116); title2(fr, 'ये 4 चीज़ें', t - .2, 0, 112)

def scene_s3(fr, t, T):   # 1 amla (0-12.04)
    fr[:] = bg(BGC['s3']); s, c = layer()
    if t < 6.39:
        amla(c, 280, 1160, 1.25 * back(clamp(t / .35)), T, 'happy')
        if t > 1.7:
            stiff = 0.0 if t > 3.7 else 0.0
            springs(c, 760, 1150, .75, T, 0.0)
            if t > 3.74: pcard(fr if False else None, '', 0, 0, 0) if False else None
        comp(fr, s); title(fr, '1  आँवला', t + .2, 0, 124)
        if t > 1.72: title2(fr, 'कोलेजन बनाता है', t - 1.72, 3, 108); pcard(fr, 'कोलेजन', 760, 930, t - 1.9, 44, 0, -2)
        if t > 3.74: pcard(fr, 'विटामिन सी ज़रूरी', 760, 1380 - 40, t - 3.74, 48, 2, 3)
    elif t < 9.27:
        u = t - 6.39
        amla(c, 540, 1130, 1.6, T, 'happy', hop_=.3 * hop(T, .6))
        for j in range(6):
            a = T * 1.5 + j * 1.05; sx, sy = 540 + 280 * math.cos(a), 1130 + 200 * math.sin(a)
            star(c, sx, sy, 18, 'FFF1B0')
        comp(fr, s); title(fr, 'विटामिन सी का', u + .2, 0, 116); title2(fr, 'खज़ाना', u, 3, 124)
    else:
        u = t - 9.27
        amla(c, 330, 1160, 1.1, T, 'happy'); bowl(c, 780, 1220, 1.0 * back(clamp((u - 1.0) / .35)), T, '7CC46A')
        comp(fr, s); title(fr, 'रोज़ एक आँवला', u + .2, 0, 116)
        if u > 1.0: title2(fr, 'कच्चा या चटनी', u - 1.0, 3, 110)

def scene_s4(fr, t, T):   # 2 protein (0-11.15)
    fr[:] = bg(BGC['s4']); s, c = layer()
    if t < 3.78:
        egg(c, 230, 1150, 1.0 * back(clamp((t - 1.88) / .35)), T, 'happy')
        if t > 2.29: bowl(c, 490, 1220, 1.0 * back(clamp((t - 2.29) / .35)), T, 'F2C14E')
        if t > 3.09: milk_set(c, 600, 1200, 1.0, T, (0, 0, back(clamp((t - 3.09) / .3))))
        comp(fr, s); title(fr, '2  प्रोटीन', t + .2, 0, 124)
        if t > 1.88: title2(fr, 'अंडा, दाल, पनीर', t - 1.88, 3, 108)
    else:
        u = t - 3.78
        low = ease(clamp((u - 1.8) / .8))
        glow_girl(c, 540, 1060, 1.05, T, 'sad' if low > .5 else 'happy', dull=low)
        if u > 1.8: falling_hair(c, 540, 1180, T, 1.0, 4, 300, 220)
        comp(fr, s); title(fr, 'त्वचा प्रोटीन से', u + .2, 0, 112)
        if u > 1.8: title2(fr, 'कमी = बाल, नाखून, त्वचा', u - 1.8, 3, 96)

def scene_s5(fr, t, T):   # 3 nuts (0-6.62)
    fr[:] = bg(BGC['s5']); s, c = layer()
    almond(c, 330, 1130, 1.15 * back(clamp((t - 1.2) / .35)), T, 'happy', seed=1911)
    walnut(c, 760, 1140, 1.35 * back(clamp((t - 2.0) / .35)), T, 'happy')
    if t > 3.05:
        for j in range(5):
            ph = ((t - 3.05) * .7 + j / 5) % 1; drops(c, 0, 0, 0, 0, 0, 'FFFFFF', 0) if False else None
            c.arc(540 + 240 * math.cos(j * 1.25 + T), 960 + 70 * math.sin(j * 1.25 + T), 12, 0, 6.28); c.set_source_rgba(.75, .9, 1, .9); c.fill()
    comp(fr, s); title(fr, '3  मुट्ठी भर', t + .2, 0, 120); title2(fr, 'बादाम या अखरोट', t - .1, 3, 108)
    if t > 3.05: pcard(fr, 'नमी बाँधकर रखती', 540, 860, t - 3.05, 50, 2, -2)

def scene_s6(fr, t, T):   # 4 water (0-4.63)
    fr[:] = bg(BGC['s6']); s, c = layer()
    if t < 1.71:
        glass(c, 540, 1150, 1.6 * back(clamp(t / .35)), T, 'happy', steam_k=0)
        comp(fr, s); title(fr, '4  पानी', t + .2, 0, 124)
    else:
        u = t - 1.71
        glow_girl(c, 380, 1080, .95, T, 'sad', dull=1.0)
        glass(c, 820, 1210, .9, T, 'sad', steam_k=0)
        comp(fr, s); title(fr, 'पानी कम', u + .2, 0, 120); title2(fr, 'त्वचा सूखी, बेजान', u, 3, 108)

def scene_s7(fr, t, T):   # sugar (0-8.04)
    fr[:] = bg(BGC['s7']); s, c = layer()
    if t < 2.67:
        for j, (x, y) in enumerate(((300, 1130), (540, 1180), (780, 1130))):
            sugar_cube(c, x, y, 1.3 * back(clamp((t - 1.9 - .1 * j) / .3)), T, 1931 + j)
        comp(fr, s); title(fr, 'एक चीज़ कम करो', t + .2, 0, 112)
        if t > 2.05: title2(fr, 'चीनी', t - 2.05, 3, 124)
    else:
        u = t - 2.67
        stiff = ease(clamp((u - 2.1) / 1.5))
        springs(c, 540, 1130, 1.0, T, stiff)
        sugar_cube(c, 190, 900, 1.3, T, 1935); sugar_cube(c, 890, 1350, 1.2, T, 1936)
        comp(fr, s); title(fr, 'कोलेजन से चिपककर', u + .2, 0, 106)
        if u > 3.2: title2(fr, 'सख़्त और कमज़ोर', u - 3.2, 3, 110)
        if u < 2.1: pcard(fr, 'कोलेजन', 540, 880, u - .3, 50, 2, -2)

def scene_s8(fr, t, T):   # recap (0-11.2)
    fr[:] = bg(BGC['s8']); s, c = layer()
    glow_girl(c, 540, 1240, 1.0, T, 'happy', glow=ease(clamp((t - 5.6) / 1.0)))
    comp(fr, s); title(fr, 'याद रखो', t + .2, 3, 120)
    for j, (txt, x, y, ts, r_) in enumerate((('आँवला', 280, 760, 1.24, -3), ('प्रोटीन', 800, 770, 2.01, 3), ('मुट्ठी भर मेवे', 300, 880, 2.81, 2), ('भरपूर पानी', 790, 900, 4.31, -2), ('चीनी कम', 540, 1000, 5.61, 2))):
        if t > ts: pcard(fr, txt, x, y, t - ts, 54, 2, r_)
    if t > 6.82: title2(fr, 'क्रीम वाले को भेजो', t - 6.82, 0, 104)
