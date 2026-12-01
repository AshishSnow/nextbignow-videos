
# ---------- 86 chukandar-drink: beet, garlic, lemon, vein narrow/open, mouthwash, blue pill
TOTAL = 74.5
BGC = dict(s1='E9893A', s2='5B6BD6', s3='9C5BB8', s4='2E9E6B', s5='F0A23B', s6='17756B', s7='3A8FD1', s8='E0617A', s9='145C45')
BEET = 'A3195B'

def beet(c, x, y, s, T, mood='happy', seed=2001, hop_=0.0):
    y -= 40 * hop_ * s; shadow(c, x, y + 130 * s, 90 * s); c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    for j in range(3): ink(c, '3FAE5A', T, [(-15 + j * 15, -95), (-70 + j * 70, -230), (-5 + j * 15, -100)], seed + 10 + j, 6, amp=.6)
    P = [(0, -100), (70, -85), (110, -20), (95, 60), (40, 115), (0, 160), (-40, 115), (-95, 60), (-110, -20), (-70, -85)]
    ink(c, BEET, T, P, seed, 8, amp=.9); _shade(c, wob_pts(P, T, .9, seed), 'D9487F', '5E0A30')
    path(c, wob_pts(P, T, .9, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    ink(c, 'FBF3DC', T, ellipse_pts(0, 5, 50, 38, 24), seed + 3, 4, amp=.5)
    face2(c, 0, 7, .85, mood, T, blink=((int(T * 8) + seed) % 37 == 0)); c.restore()
def garlic(c, x, y, s, T, mood='happy', seed=2031, crushed=0.0):
    shadow(c, x, y + 110 * s, 90 * s); c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s * (1 - .35 * crushed), 1e-3))
    for j, dx in enumerate((-55, 55, 0)):
        P = [(dx + 50 * math.sin(a) * (1 - .3 * math.cos(a)), 20 - 100 * math.cos(a) * (.8 if j < 2 else 1)) for a in [2 * math.pi * i / 30 for i in range(30)]]
        ink(c, 'FBF7EE', T, P, seed + j, 7, amp=.7); _shade(c, wob_pts(P, T, .7, seed + j), 'FFFFFF', 'CFC3A8')
    ink(c, None, T, [(0, -80), (6, -125)], seed + 5, 6, close=False, amp=.4)
    face2(c, 0, 40, .8, mood, T); c.restore()
def lemon(c, x, y, s, T, mood='happy', seed=2051):
    shadow(c, x, y + 90 * s, 80 * s); c.save(); c.translate(x, y); c.rotate(-.2); c.scale(max(s, 1e-3), max(s, 1e-3))
    P = [(115 * math.cos(a) * (1 + .12 * abs(math.cos(a)) ** 6), 80 * math.sin(a)) for a in [2 * math.pi * i / 36 for i in range(36)]]
    ink(c, 'F7D83A', T, P, seed, 8, amp=.8); _shade(c, wob_pts(P, T, .8, seed), 'FFF09A', 'B8961A')
    path(c, wob_pts(P, T, .8, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    face2(c, 0, 8, .8, mood, T); c.restore()
def vein2(c, y, T, open_=0.0, x0=80, x1=1000):
    w = 34 + 66 * open_
    ink(c, 'F7B8C2', T, [(x0, y - w), (x1, y - w), (x1, y + w), (x0, y + w)], 2071, 7, amp=1.0)
    n = int(3 + 7 * open_); sp = 60 + 220 * open_
    for j in range(n):
        cx_ = x0 + ((T * sp + j * (x1 - x0) / n) % (x1 - x0)); r = 18 + 10 * open_
        ink(c, 'E25C6A', T, ellipse_pts(cx_, y + .4 * w * math.sin(j * 2.1), r * 1.3, r, 18), 2080 + j, 4, amp=.4)
    if open_ < .5:
        for j in range(4):
            xx = x0 + 140 + j * 220; ink(c, 'F2C14E', T, ellipse_pts(xx, y - w + 10, 40, 16, 18), 2095 + j, 4, amp=.5); ink(c, 'F2C14E', T, ellipse_pts(xx + 90, y + w - 10, 40, 16, 18), 2099 + j, 4, amp=.5)
def mouthwash(c, x, y, s, T, seed=2111, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(max(s, 1e-3), max(s, 1e-3))
    ink(c, '2FC4B2', T, [(-70, -120), (70, -120), (80, 170), (-80, 170)], seed, 8, amp=.7); _shade(c, wob_pts([(-70, -120), (70, -120), (80, 170), (-80, 170)], T, .7, seed), '8FF0E2', '0E7E70')
    ink(c, 'FFFFFF', T, [(-40, -190), (40, -190), (40, -120), (-40, -120)], seed + 1, 6, amp=.5)
    ink(c, 'FFFFFF', T, [(-50, -10), (50, -10), (50, 70), (-50, 70)], seed + 2, 5, amp=.5)
    c.move_to(-25, 30); c.line_to(25, 30); c.move_to(0, 5); c.line_to(0, 55); c.set_source_rgb(*h2('2FC4B2')[:3]); c.set_line_width(10); c.stroke()
    face2(c, 0, -60, .7, 'angry', T); c.restore()
def flex_blob(c, x, y, s, T, mood='sad', strong=0.0):
    blob(c, x, y, s, T, mood, scarf=False)
    for side in (-1, 1):
        ax = x + side * 125 * s; ay = y - 10 * s
        if strong > .5:
            ink(c, 'F4C9A0', T, [(ax, ay), (ax + side * 70 * s, ay - 20 * s), (ax + side * 60 * s, ay - 110 * s), (ax + side * 30 * s, ay - 100 * s), (ax + side * 30 * s, ay - 30 * s), (ax, ay + 20 * s)], 2130 + side, 6, amp=.6)
            ink(c, 'F4C9A0', T, ellipse_pts(ax + side * 60 * s, ay - 50 * s, 34 * s, 26 * s, 18), 2140 + side, 5, amp=.5)
        else:
            ink(c, None, T, [(ax, ay), (ax + side * 40 * s, ay + 70 * s), (ax + side * 30 * s, ay + 130 * s)], 2150 + side, 7, close=False, amp=.6)

# ---------- scenes
def scene_s1(fr, t, T):   # hook / cover (0-7.12)
    fr[:] = bg(BGC['s1']); s, c = layer()
    flex_blob(c, 540, 1040, 1.35, T, 'sad', 0.0)
    c.save(); c.translate(540, 1330); c.scale(.7, .7); c.translate(-540, -1330); vein2(c, 1330, T, 0.0); c.restore()
    comp(fr, s)
    if t < 3.6: title(fr, 'मर्दाना कमज़ोरी?', t + 2, 3, 116); title2(fr, 'ताक़त की कमी नहीं', t + 2, 0, 104)
    else: title(fr, 'असली वजह', t - 3.6, 0, 116); title2(fr, 'खून का बहाव', t - 3.7, 3, 120)

def scene_s2(fr, t, T):   # narrow vs open vein (0-6.79)
    fr[:] = bg(BGC['s2']); s, c = layer()
    if t < 3.3:
        vein2(c, 1150, T, 0.0)
        comp(fr, s); title(fr, 'नसें सख़्त', t + .2, 0, 120); title2(fr, 'खून नहीं पहुँचता', t, 3, 108)
    else:
        u = t - 3.3; k = ease(clamp((u - .3) / 1.2))
        vein2(c, 1150, T, k)
        masala_glass(c, 880, 900, .55 * back(clamp(u / .35)), T, 'happy', fill=.85, col=BEET, steam_k=0, seed=2161)
        comp(fr, s); title(fr, 'एक ड्रिंक', u + .2, 0, 120); title2(fr, 'जो नसें खोले', u, 3, 112)

def scene_s3(fr, t, T):   # beet (0-9.48)
    fr[:] = bg(BGC['s3']); s, c = layer()
    if t < 3.25:
        for j, (fn, x) in enumerate(((beet, 230), (garlic, 540), (ginger, 850))):
            k = back(clamp((t - .4 - .4 * j) / .35))
            if k > 0:
                if fn is ginger: ginger(c, x, 1170, .9 * k, T)
                else: fn(c, x, 1150, .95 * k, T, 'happy')
        comp(fr, s); title(fr, '3 चीज़ें', t + .2, 3, 124); title2(fr, 'हर एक का एक काम', t - .2, 0, 104)
    else:
        u = t - 3.25
        beet(c, 270, 1130, 1.2, T, 'happy', hop_=.25 * hop(T, .6))
        c.save(); c.translate(770, 1150); c.scale(.5, .5); c.translate(-770, -1150); vein2(c, 1150, T, ease(clamp((u - 2.0) / 1.0)), 540, 1000); c.restore()
        comp(fr, s); title(fr, '1  चुकंदर', u + .2, 0, 124)
        if u > .79: title2(fr, 'नसें खोलता है', u - .79, 3, 110)
        if u > 4.39: pcard(fr, 'बीपी थोड़ा कम', 770, 1360, u - 4.39, 50, 2, 3)

def scene_s4(fr, t, T):   # garlic (0-7.3)
    fr[:] = bg(BGC['s4']); s, c = layer()
    if t < 2.96:
        garlic(c, 540, 1150, 1.4 * back(clamp(t / .35)), T, 'happy')
        comp(fr, s); title(fr, '2  लहसुन', t + .2, 0, 124)
        if t > 1.09: title2(fr, 'नसें ढीली करता', t - 1.09, 3, 110)
    else:
        u = t - 2.96; cr = ease(clamp(u / .4))
        garlic(c, 330, 1170, 1.1, T, 'squint', crushed=cr)
        spoon(c, 330, 1000 - 60 * (1 - cr), .8, T, rot=1.3)
        clock(c, 790, 1130, 120, T, back(clamp((u - .9) / .3)))
        comp(fr, s); title(fr, 'कूटकर 10 मिनट', u + .2, 0, 112)
        if u > 1.95: title2(fr, 'तभी असली असर', u - 1.95, 3, 110)

def scene_s5(fr, t, T):   # ginger + lemon (0-4.7)
    fr[:] = bg(BGC['s5']); s, c = layer()
    ginger(c, 300, 1170, 1.15 * back(clamp(t / .35)), T)
    lemon(c, 780, 1160, 1.15 * back(clamp((t - .4) / .35)), T, 'happy')
    comp(fr, s); title(fr, '3  अदरक और नींबू', t + .2, 0, 106)
    if t > 1.6: title2(fr, 'स्वाद + खून का बहाव', t - 1.6, 3, 100)

def scene_s6(fr, t, T):   # recipe (0-12.33)
    fr[:] = bg(BGC['s6']); s, c = layer()
    if t < 7.59:
        if t < 4.39:
            beet(c, 540, 1150, 1.3, T, 'happy')
            if t > 2.4: c.move_to(400, 1000); c.line_to(680, 1300); c.set_source_rgba(1, 1, 1, .8); c.set_line_width(10); c.stroke()
            comp(fr, s); title(fr, 'बनाने का तरीका', t + .2, 0, 116)
            if t > 1.66: title2(fr, '1 चुकंदर, टुकड़े', t - 1.66, 3, 106)
        else:
            u = t - 4.39
            ginger(c, 330, 1170, .9, T); garlic(c, 760, 1160, .9 * back(clamp((u - 1.4) / .35)), T, 'happy', crushed=.6)
            comp(fr, s); title(fr, '1 इंच अदरक', u + .2, 0, 116)
            if u > 1.4: title2(fr, '1 कुटा लहसुन', u - 1.4, 3, 112)
    else:
        u = t - 7.59
        if u < 2.79:
            grinder(c, 540, 1150, 1.15, T, spin=1.0 if u > .8 else 0.0)
            comp(fr, s); title(fr, 'पानी के साथ पीसो', u + .2, 0, 108); title2(fr, 'और छानो', u - .9, 3, 116)
        else:
            v = u - 2.79
            masala_glass(c, 420, 1160, 1.2, T, 'happy', fill=.85, col=BEET, steam_k=0, seed=2162)
            lemon(c, 800, 1000, .7, T, 'squint'); drops(c, 760, 1060, 470, 1000, v, 'F7D83A', 3)
            comp(fr, s); title(fr, 'आधा नींबू', v + .2, 0, 120); title2(fr, 'निचोड़ दो', v, 3, 116)

def scene_s7(fr, t, T):   # when (0-5.35)
    fr[:] = bg(BGC['s7']); s, c = layer()
    sun(c, 840, 880, 80, T)
    masala_glass(c, 360, 1160, 1.15, T, 'happy', fill=.85, col=BEET, steam_k=0, seed=2163)
    if t > 3.39: calendar(c, 800, 1180, .9 * back(clamp((t - 3.39) / .35)), T, 1)
    comp(fr, s); title(fr, 'सुबह नाश्ते के बाद', t + .2, 0, 104); title2(fr, '1 गिलास', t - .2, 3, 120)
    if t > 3.39: pcard(fr, '4 से 6 हफ़्ते रोज़', 760, 1380 - 30, t - 3.39, 48, 2, 3)

def scene_s8(fr, t, T):   # mouthwash mistake (0-9.76)
    fr[:] = bg(BGC['s8']); s, c = layer()
    if t < 3.5:
        mouthwash(c, 540, 1150, 1.25 * back(clamp((t - 1.9) / .35)), T)
        if t > 2.6: big_x(c, 540, 1150, 170, back(clamp((t - 2.6) / .3)))
        comp(fr, s); title(fr, 'एक गलती मत करना', t + .2, 0, 106)
        if t > 2.18: title2(fr, 'तेज़ माउथवॉश', t - 2.18, 3, 112)
    else:
        u = t - 3.5
        beet(c, 230, 1000, .7, T, 'happy')
        for j, (bx, by) in enumerate(((450, 1200), (620, 1260), (800, 1190), (560, 1080))):
            dead = u > 4.1
            bacteria(c, bx, by, .9, T, 2171 + j, 'sad' if dead else 'happy', col='9BB0A0' if dead else '7FD46A')
        if u > 4.04: mouthwash(c, 880, 950, .6, T, rot=-.6); drops(c, 820, 1000, 600, 1150, u - 4.04, '2FC4B2', 4)
        comp(fr, s); title(fr, 'अच्छे बैक्टीरिया', u + .2, 0, 110)
        title2(fr, 'फ़ायदा बनाते हैं' if u < 4.04 else 'माउथवॉश मार देता', u if u < 4.04 else (u - 4.04), 3, 104)

def scene_s9(fr, t, T):   # recap
    fr[:] = bg(BGC['s9']); s, c = layer()
    if t < 4.24:
        capsule(c, 540, 1150, 1.4, T, '5B8DEF', '5B8DEF', 'happy', .2, 2181)
        big_x(c, 540, 1150, 170, back(clamp((t - .6) / .3)))
        comp(fr, s); title(fr, 'नीली गोली नहीं', t + .2, 0, 112); title2(fr, 'धीरे काम करता नुस्खा', t - .3, 3, 100)
    else:
        u = t - 4.24
        flex_blob(c, 540, 1300, .8, T, 'happy', 1.0)
        comp(fr, s); title(fr, 'याद रखो', u + .2, 3, 120)
        for j, (txt, x, y, ts, r_) in enumerate((('चुकंदर', 290, 760, .83, -3), ('कुटा लहसुन', 790, 770, 1.75, 3), ('अदरक-नींबू', 300, 880, 2.95, 2), ('सुबह 1 गिलास', 780, 900, 3.75, -2), ('माउथवॉश नहीं', 540, 1010, 5.25, 2))):
            if u > ts: pcard(fr, txt, x, y, u - ts, 54, 2, r_)
