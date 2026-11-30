
# ---------- 83 thyroid-goli: thyroid butterfly, pill, capsules, milk, isabgol, vein
TOTAL = 71.4
BGC = dict(s1='27A06B', s2='5B6BD6', s3='E0617A', s4='F0A23B', s5='9C5BB8', s6='145C45')

def thyroid(c, x, y, s, T, mood='sad', seed=1401, glow=0.0):
    c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    if glow > 0:
        rg = cairo.RadialGradient(0, 0, 40, 0, 0, 260); rg.add_color_stop_rgba(0, 1, .95, .6, .55 * glow); rg.add_color_stop_rgba(1, 1, .95, .6, 0)
        c.arc(0, 0, 260, 0, 6.28); c.set_source(rg); c.fill()
    flap = .06 * math.sin(T * 5)
    for side in (-1, 1):
        c.save(); c.rotate(side * flap)
        W = [(side * 30, -40), (side * 120, -130), (side * 200, -110), (side * 215, 10), (side * 170, 120), (side * 80, 130), (side * 30, 50)]
        ink(c, 'F28CA0', T, W, seed + (side > 0), 8, amp=1.0); _shade(c, wob_pts(W, T, 1.0, seed + (side > 0)), 'FFC4CF', 'B8526A')
        path(c, wob_pts(W, T, 1.0, seed + (side > 0))); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
        face2(c, side * 120, 10, .75, mood, T, blink=((int(T * 8) + seed + side) % 41 == 0))
        c.restore()
    ink(c, 'E46F8A', T, ellipse_pts(0, 30, 44, 50, 24), seed + 5, 7, amp=.6)
    c.restore()
def pill(c, x, y, s, T, mood='happy', seed=1431, rot=0.0, hop_=0.0):
    y -= 40 * hop_ * s; shadow(c, x, y + 80 * s, 75 * s)
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(max(s, 1e-3), max(s, 1e-3))
    P = ellipse_pts(0, 0, 95, 72, 40)
    ink(c, 'FFFFFF', T, P, seed, 8, amp=.7); _shade(c, wob_pts(P, T, .7, seed), 'FFFFFF', 'B8C3CC')
    path(c, wob_pts(P, T, .7, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    c.move_to(-80, -6); c.line_to(80, -6); c.set_source_rgba(.6, .65, .7, .7); c.set_line_width(3); c.stroke()
    face2(c, 0, 22, .7, mood, T, blink=((int(T * 8) + seed) % 37 == 0)); c.restore()
def capsule(c, x, y, s, T, col='FFFFFF', col2='E25C6A', mood='happy', rot=0.0, seed=1451):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(max(s, 1e-3), max(s, 1e-3))
    L_ = [(-120, -48), (0, -48), (0, 48), (-120, 48)]
    for j, (pts, cc) in enumerate(((L_, col), ([(0, -48), (120, -48), (120, 48), (0, 48)], col2))):
        ink(c, cc, T, pts, seed + j, 8, amp=.6)
    ink(c, None, T, ellipse_pts(-120, 0, 48, 48, 24), seed + 3, 0, amp=0)
    face2(c, 0, 4, .6, mood, T); c.restore()
def milk_set(c, x, y, s, T, k=(1, 1, 1)):
    if k[0] > 0: masala_glass(c, x - 210 * s, y, .7 * s * k[0], T, 'happy', fill=.85, col='FFFFFF', steam_k=0, seed=1471)
    if k[1] > 0: bowl(c, x + 20 * s, y + 50 * s, .8 * s * k[1], T, 'FFFDF6')
    if k[2] > 0:
        for j in range(3):
            cx_, cy_ = x + 230 * s + (j % 2) * 50 * s, y + 70 * s - j * 50 * s
            ink(c, 'FFF6D8', T, [(cx_ - 34 * s * k[2], cy_ - 30 * s * k[2]), (cx_ + 34 * s * k[2], cy_ - 30 * s * k[2]), (cx_ + 34 * s * k[2], cy_ + 30 * s * k[2]), (cx_ - 34 * s * k[2], cy_ + 30 * s * k[2])], 1480 + j, 5, amp=.5)
def isabgol(c, x, y, s, T, mood='happy', seed=1491):
    masala_glass(c, x, y, s, T, mood, fill=.8, col='E8DCC0', steam_k=0, seed=seed)
    rng = np.random.default_rng(3)
    for j in range(14):
        c.save(); c.translate(x + rng.uniform(-70, 70) * s, y + rng.uniform(-60, 120) * s); c.rotate(rng.uniform(0, 3)); c.scale(1, .4)
        c.arc(0, 0, 9 * s, 0, 6.28); c.restore(); c.set_source_rgba(.75, .62, .4, .9); c.fill()
def vein(c, y, T, k=1.0):
    ink(c, 'F7B8C2', T, [(60, y - 70), (1020, y - 70), (1020, y + 70), (60, y + 70)], 1501, 7, amp=1.0)
    for j in range(9):
        cx_ = 60 + ((T * 160 + j * 120) % 960); ink(c, 'E25C6A', T, ellipse_pts(cx_, y + 18 * math.sin(j), 34, 22, 20), 1510 + j, 4, amp=.4)
def glue(c, x0, y0, x1, y1, T):
    for j in range(3):
        c.move_to(x0, y0 - 20 + j * 20); c.curve_to((x0 + x1) / 2, y0 - 40 + j * 20 + 10 * math.sin(T * 6 + j), (x0 + x1) / 2, y1 + 20 * j, x1, y1 - 20 + j * 20)
    c.set_source_rgba(1, 1, 1, .85); c.set_line_width(8); c.stroke()

# ---------- scenes
def scene_s1(fr, t, T):   # hook / cover (0-8.2)
    fr[:] = bg(BGC['s1']); s, c = layer()
    thyroid(c, 540, 990, 1.3, T, 'sad')
    pill(c, 260, 1330, 1.25, T, 'happy', hop_=.3 * hop(T, .7))
    if t > 2.0:
        blob(c, 820, 1300, .95 * back(clamp((t - 2.0) / .35)), T, 'sad', scarf=False); zzz(c, 900, 1080, T)
    comp(fr, s)
    if t < 4.3: title(fr, 'थायराइड की गोली', t + 2, 3, 116); title2(fr, 'असर क्यों नहीं?', t + 2, 0, 108)
    else: title(fr, 'गोली ठीक है', t - 4.3, 0, 116); title2(fr, 'तरीका गलत', t - 4.4, 3, 116)

def scene_s2(fr, t, T):   # 3 mistakes + base right way (0-8.79)
    fr[:] = bg(BGC['s2']); s, c = layer()
    if t < 4.0:
        for j in range(3): big_x(c, 260 + j * 280, 1150, 70, back(clamp((t - .4 - .25 * j) / .3)))
        pill(c, 540, 1360, 1.0, T, 'wow')
        comp(fr, s); title(fr, '3 गलतियाँ', t + .2, 3, 124); title2(fr, 'जो असर कम करती हैं', t - .3, 0, 100)
    else:
        u = t - 4.0
        sun(c, 860, 900, 80 * back(clamp(u / .35)), T)
        pill(c, 320, 1180, 1.4, T, 'happy')
        glass(c, 760, 1180, 1.3 * back(clamp((u - 2.0) / .35)), T, 'happy', steam_k=0)
        comp(fr, s); title(fr, 'पहले सही तरीका', u + .2, 0, 112)
        if u > 1.5: title2(fr, 'सुबह खाली पेट', u - 1.5, 3, 110)
        if u > 3.5: pcard(fr, 'सिर्फ़ सादा पानी', 720, 1380 - 20, u - 3.5, 52, 2, 3)

def scene_s3(fr, t, T):   # mistake 1: chai/coffee (0-13.43)
    fr[:] = bg(BGC['s3']); s, c = layer()
    if t < 7.4:
        if t < 4.75:
            pill(c, 290, 1170, 1.4, T, 'happy' if t < 3.1 else 'wow')
            if t > 1.81: chai_cup(c, 760, 1180, 1.25 * back(clamp((t - 1.81) / .35)), T, 'happy', cubes=0)
            comp(fr, s); title(fr, '1  गोली के तुरंत बाद', t + .2, 0, 100)
            if t > 1.81: title2(fr, 'चाय या कॉफ़ी', t - 1.81, 3, 112)
        else:
            u = t - 4.75
            vein(c, 1200, T)
            px = lerp(160, 420, clamp(u / .8)); py = 1020 - 60 * hop(u, .5) * (u > .8)
            pill(c, px, py, .95, T, 'sad')
            chai_cup(c, 660, 1000, .9, T, 'angry', cubes=0)
            big_x(c, 420, 1200, 60, back(clamp((u - 1.0) / .3)))
            comp(fr, s); title(fr, 'गोली खून तक', u + .2, 0, 116); title2(fr, 'पूरी नहीं पहुँचती', u, 3, 104)
    else:
        u = t - 7.4
        clock(c, 540, 1080, 170, T, back(clamp(u / .35)))
        for j, x in enumerate((220, 540, 860)):
            if u > 2.6 + .6 * j:
                v = u - 2.6 - .6 * j
                if j == 1: masala_glass(c, x, 1420 - 90, .45, T, 'happy', fill=.85, col='FFFFFF', steam_k=0, seed=1520)
                else: chai_cup(c, x, 1420 - 90, .5, T, 'sad', cubes=0, seed=1530 + j)
                big_x(c, x, 1330, 60, back(clamp((v - .2) / .3)))
        comp(fr, s); title(fr, 'सही तरीका', u + .2, 0, 116)
        if u > 1.07: title2(fr, 'कम से कम 1 घंटा', u - 1.07, 3, 108)

def scene_s4(fr, t, T):   # mistake 2: calcium/iron/milk (0-15.26)
    fr[:] = bg(BGC['s4']); s, c = layer()
    if t < 6.65:
        pill(c, 540, 980, 1.25, T, 'wow' if t > 1.6 else 'happy')
        if t > 1.62: capsule(c, 220, 1060, 1.1 * back(clamp((t - 1.62) / .35)), T, 'FFFFFF', 'BFE3F5', 'happy', -.3, 1541)
        if t > 2.51: capsule(c, 860, 1060, 1.1 * back(clamp((t - 2.51) / .35)), T, 'FFFFFF', '8E3B46', 'happy', .3, 1543)
        if t > 3.41: milk_set(c, 540, 1300, .85, T, (back(clamp((t - 3.41) / .3)), back(clamp((t - 4.0) / .3)), back(clamp((t - 4.6) / .3))))
        comp(fr, s); title(fr, '2  गोली के साथ', t + .2, 0, 116)
        if t > 1.62: title2(fr, 'कैल्शियम या आयरन', t - 1.62, 3, 104)
        if t > 1.9: pcard(fr, 'कैल्शियम', 230, 1180, t - 1.9, 40, 2, -3)
        if t > 2.8: pcard(fr, 'आयरन', 850, 1180, t - 2.8, 40, 2, 3)
    elif t < 12.03:
        u = t - 6.65; drop = 0 if u < 2.45 else (u - 2.45) ** 2 * 260
        pill(c, 540, 1100 + drop, 1.35, T, 'sad')
        capsule(c, 330, 1080 + drop, 1.0, T, 'FFFFFF', 'BFE3F5', 'angry', -.2, 1545)
        capsule(c, 750, 1080 + drop, 1.0, T, 'FFFFFF', '8E3B46', 'angry', .2, 1546)
        glue(c, 420, 1090 + drop, 430, 1100 + drop, T); glue(c, 650, 1100 + drop, 660, 1090 + drop, T)
        comp(fr, s); title(fr, 'गोली से चिपक जाते', u + .2, 0, 108)
        if u > 2.45: title2(fr, 'बिना काम निकल जाती', u - 2.45, 3, 100)
    else:
        u = t - 12.03
        pill(c, 210, 1180, 1.15, T, 'happy'); clock(c, 540, 1150, 130, T, back(clamp(u / .3)))
        capsule(c, 870, 1180, .95, T, 'FFFFFF', 'BFE3F5', 'happy', .2, 1547)
        comp(fr, s); title(fr, 'सही तरीका', u + .2, 0, 116)
        if u > 1.07: title2(fr, 'बीच में 4 घंटे', u - 1.07, 3, 110)

def scene_s5(fr, t, T):   # mistake 3: isabgol (0-11.25)
    fr[:] = bg(BGC['s5']); s, c = layer()
    if t < 7.62:
        isabgol(c, 780, 1150, 1.3 * back(clamp((t - 1.6) / .35)), T, 'happy')
        pill(c, 290, 1170, 1.35, T, 'happy' if t < 3.93 else 'sad')
        if t > 3.93:
            for j in range(5):
                a = T * 3 + j * 1.26; c.move_to(300 + 120 * math.cos(a), 1170 + 90 * math.sin(a)); c.line_to(300 + 140 * math.cos(a + .4), 1170 + 105 * math.sin(a + .4))
            c.set_source_rgba(.85, .72, .45, 1); c.set_line_width(12); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
        comp(fr, s); title(fr, '3  सुबह इसबगोल', t + .2, 0, 112)
        if t > 1.6: title2(fr, 'गोली के साथ', t - 1.6, 3, 112)
        if t > 3.93: pcard(fr, 'सोखने नहीं देता', 540, 1400 - 40, t - 3.93, 50, 0, -2)
    else:
        u = t - 7.62
        moon(c, 260, 900, 80, T); isabgol(c, 260, 1200, 1.0, T, 'happy', seed=1495)
        sun(c, 820, 900, 80, T); pill(c, 820, 1200, 1.3, T, 'happy')
        c.move_to(540, 880); c.line_to(540, 1350); c.set_source_rgba(1, 1, 1, .4); c.set_line_width(6); c.set_dash([16, 12]); c.stroke(); c.set_dash([])
        comp(fr, s); title(fr, 'सही तरीका', u + .2, 0, 116)
        if u > .51: title2(fr, 'इसबगोल रात को', u - .51, 3, 108)
        if u > 1.58: pcard(fr, 'गोली सुबह', 820, 1380 - 20, u - 1.58, 52, 2, 3)

def scene_s6(fr, t, T):   # recap
    fr[:] = bg(BGC['s6']); s, c = layer()
    thyroid(c, 540, 1300, .95, T, 'happy', glow=ease(clamp((t - 7.6) / .8)))
    comp(fr, s); title(fr, 'याद रखो', t + .2, 3, 120)
    for j, (txt, x, y, ts, r_) in enumerate((('खाली पेट', 300, 740, 1.42, -3), ('सादा पानी', 780, 760, 2.43, 3), ('1 घंटा चाय नहीं', 300, 880, 3.53, 2),
                                             ('4 घंटे कैल्शियम-आयरन नहीं', 560, 990, 5.13, -2), ('इसबगोल रात को', 330, 1080, 7.13, 2))):
        if t > ts: pcard(fr, txt, x, y, t - ts, 54, 2, r_)
    if t > 9.67: title2(fr, 'गोली वाले को भेजो', t - 9.67, 0, 104)
