
# ---------- 81 rasoi-zehar: doodle cast — rajma bean, nutmeg, sweet/bitter almond, rice bowl, cooker, pot
TOTAL = 82.3
BGC = dict(s1='E9893A', s1b='3A8FD1', s2='9C5BB8', s3='2E9E6B', s4='E0617A', s5='5B6BD6', s6='F0A23B', s7='17756B', s8='145C45')

def kidney_pts(rx=110, ry=72, n=44):
    out = []
    for i in range(n):
        a = 2 * math.pi * i / n; x = rx * math.cos(a); y = ry * math.sin(a)
        if y < 0: y += 34 * math.exp(-(x / 48) ** 2)
        out.append((x, y))
    return out
def legs(c, T, seed, xs=(-36, 36), y0=60, y1=100):
    for lx in xs:
        ink(c, None, T, [(lx, y0), (lx, y1)], seed + lx, 7, close=False, amp=.8)
        ink(c, '1E102C', T, ellipse_pts(lx + (9 if lx > 0 else -9), y1 + 6, 18, 8), seed + lx + 2, 3, amp=.6)
def bean(c, x, y, s, T, mood='angry', raw=True, seed=301, rot=0.0, hop_=0.0):
    y -= 40 * hop_ * s; shadow(c, x, y + 112 * s, 90 * s)
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(max(s, 1e-3), max(s, 1e-3))
    legs(c, T, seed)
    P = kidney_pts(); col, hi, lo = ('7E2233', 'B9566A', '4A0F1C') if raw else ('C0606C', 'EFA3AC', '7E2E3A')
    ink(c, col, T, P, seed, 8, amp=1.0); _shade(c, wob_pts(P, T, 1.0, seed), hi, lo)
    path(c, wob_pts(P, T, 1.0, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    face2(c, 0, 4, .95, mood, T, blink=((int(T * 8) + seed) % 37 == 0), dark=True)
    if not raw:
        for j in range(3):
            ph = (T * .8 + j / 3) % 1; sx = -40 + j * 40; sy = -70 - ph * 90
            c.move_to(sx, sy); c.curve_to(sx + 14, sy - 20, sx - 14, sy - 40, sx, sy - 60); c.set_source_rgba(1, 1, 1, .8 * (1 - ph)); c.set_line_width(6); c.stroke()
    c.restore()
def nutmeg(c, x, y, s, T, mood='happy', seed=331, hop_=0.0):
    y -= 40 * hop_ * s; shadow(c, x, y + 135 * s, 90 * s)
    c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    legs(c, T, seed, y0=95, y1=125)
    P = ellipse_pts(0, 0, 100, 118, 50)
    ink(c, 'A8693A', T, P, seed, 8, amp=1.0); _shade(c, wob_pts(P, T, 1.0, seed), 'D9A06A', '5E3415')
    for j in range(5):                                   # wrinkly nutmeg grooves
        yy = -90 + j * 42
        ink(c, None, T, [(-80 + 10 * (j % 2), yy), (-40, yy + 12), (0, yy - 4), (40, yy + 10), (78 - 8 * (j % 2), yy)], seed + 10 + j, 3, close=False, amp=.9)
    path(c, wob_pts(P, T, 1.0, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    ink(c, 'F7E3C4', T, ellipse_pts(0, 6, 62, 46, 30), seed + 20, 4, amp=.6)          # face patch so the face reads
    face2(c, 0, 6, .95, mood, T, blink=((int(T * 8) + seed) % 41 == 0))
    c.restore()
def almond_pts(w=72, h=112, n=44):
    out = []
    for i in range(n):
        a = 2 * math.pi * i / n; f = .32 + .68 * ((1 - math.cos(a)) / 2)
        out.append((w * math.sin(a) * f, -h * math.cos(a)))
    return out
def almond(c, x, y, s, T, mood='happy', bitter=False, seed=361, rot=0.0, hop_=0.0):
    y -= 40 * hop_ * s; shadow(c, x, y + 125 * s, 70 * s)
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(max(s, 1e-3), max(s, 1e-3))
    legs(c, T, seed, xs=(-26, 26), y0=100, y1=128)
    P = almond_pts(); col, hi, lo = ('6E4423', 'A0703F', '3A200C') if bitter else ('D49A5B', 'F5CB92', '8A5524')
    ink(c, col, T, P, seed, 8, amp=.9); _shade(c, wob_pts(P, T, .9, seed), hi, lo)
    for j in range(4): ink(c, None, T, [(-30 + j * 20, -40 + (j % 2) * 30), (-24 + j * 20, -10 + (j % 2) * 30)], seed + 5 + j, 3, close=False, amp=.5)
    path(c, wob_pts(P, T, .9, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    face2(c, 0, 40, .85, mood, T, blink=((int(T * 8) + seed) % 43 == 0), dark=bitter)
    c.restore()
def rice_bowl(c, x, y, s, T, mood='happy', brown=False, dots=0, seed=391, hop_=0.0):
    y -= 40 * hop_ * s; shadow(c, x, y + 120 * s, 150 * s)
    c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    grain = 'C9965E' if brown else 'FFFDF6'
    ink(c, grain, T, [(-150, -10), (-120, -80), (-60, -118), (0, -128), (60, -118), (120, -80), (150, -10)], seed, 7, amp=1.0)
    rng = np.random.default_rng(seed)
    for j in range(22):
        gx, gy = rng.uniform(-115, 115), rng.uniform(-100, -20)
        if abs(gx) > 120 + gy * .6: continue
        c.save(); c.translate(gx, gy); c.rotate(rng.uniform(0, 3)); c.scale(1, .45); c.arc(0, 0, 12, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(*h2('8C5A2E' if brown else 'D9D2C0', .8)); c.set_line_width(2.5); c.stroke()
    for j in range(int(dots)):
        gx, gy = rng.uniform(-110, 110), rng.uniform(-95, -20); c.arc(gx, gy, 9, 0, 2 * math.pi); c.set_source_rgba(.33, .36, .4, .95); c.fill()
    body = [(-165, -10), (165, -10), (140, 80), (80, 120), (-80, 120), (-140, 80)]
    ink(c, 'EAF3FA', T, body, seed + 1, 8, amp=.9); _shade(c, wob_pts(body, T, .9, seed + 1), 'FFFFFF', '9DB4C8')
    path(c, wob_pts(body, T, .9, seed + 1)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    ink(c, '3A8FD1', T, [(-158, 14), (158, 14), (152, 34), (-152, 34)], seed + 2, 4, amp=.6)
    face2(c, 0, 68, .85, mood, T, blink=((int(T * 8) + seed) % 39 == 0))
    c.restore()
def cooker(c, x, y, s, T, whistle=1.0, seed=421):
    c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    jig = 3 * math.sin(T * 40) * whistle; c.translate(jig, 0)
    shadow(c, 0, 190, 200)
    body = [(-170, -60), (170, -60), (175, 150), (140, 185), (-140, 185), (-175, 150)]
    ink(c, 'C9CDD2', T, body, seed, 8, amp=.9); _shade(c, wob_pts(body, T, .9, seed), 'F2F4F6', '7F868D')
    path(c, wob_pts(body, T, .9, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    ink(c, 'AEB4BA', T, [(-185, -95), (185, -95), (185, -60), (-185, -60)], seed + 1, 7, amp=.7)
    ink(c, '2B2B2B', T, [(180, -92), (400, -110), (405, -78), (180, -64)], seed + 2, 6, amp=.7)
    wy = -150 - 12 * abs(math.sin(T * 14)) * whistle
    ink(c, '2B2B2B', T, [(-24, wy), (24, wy), (24, -95), (-24, -95)], seed + 3, 6, amp=.5)
    face2(c, 0, 60, 1.0, 'happy', T)
    c.restore()
    if whistle > 0: steam(c, x, y + (-170 - 12) * s, T, 3)
def pot(c, x, y, s, T, tilt=0.0, water=1.0, starch=0.0, seed=451):
    c.save(); c.translate(x, y); c.rotate(tilt); c.scale(max(s, 1e-3), max(s, 1e-3))
    body = [(-190, -110), (190, -110), (180, 120), (140, 160), (-140, 160), (-180, 120)]
    ink(c, 'B9C0C7', T, body, seed, 8, amp=.9); _shade(c, wob_pts(body, T, .9, seed), 'EEF1F4', '6F7880')
    path(c, wob_pts(body, T, .9, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    if water > 0: ink(c, 'F4F1E6' if starch > .3 else 'BFE3F5', T, ellipse_pts(0, -110, 180, 34), seed + 1, 6, amp=.8)
    for sx in (-1, 1): ink(c, '2B2B2B', T, [(sx * 190, -90), (sx * 250, -96), (sx * 250, -66), (sx * 190, -60)], seed + 2 + sx, 6, amp=.6)
    face2(c, 0, 30, 1.0, 'happy', T)
    c.restore()
def ache(c, x, y, T, k=1.0):
    if k <= 0: return
    for j in range(3):
        ph = (T * 2 + j / 3) % 1; a = -1.2 + j * 1.2; r0 = 40 + 40 * ph
        cx_, cy_ = x + r0 * math.cos(a), y + r0 * math.sin(a)
        c.move_to(cx_, cy_); c.line_to(cx_ + 18, cy_ + 10); c.line_to(cx_ + 4, cy_ + 18); c.line_to(cx_ + 24, cy_ + 32)
        c.set_source_rgba(*h2('FFE14D', k * (1 - ph * .6))); c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
def star(c, x, y, r, col='FFE14D'):
    pts = [(x + (r if i % 2 == 0 else r * .45) * math.cos(-math.pi / 2 + i * math.pi / 5), y + (r if i % 2 == 0 else r * .45) * math.sin(-math.pi / 2 + i * math.pi / 5)) for i in range(10)]
    path(c, pts); c.set_source_rgba(*h2(col)); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
def dizzy(c, x, y, T, k=1.0, R=120):
    if k <= 0: return
    for j in range(4):
        a = T * 4 + j * math.pi / 2; star(c, x + R * math.cos(a), y + .35 * R * math.sin(a), 22 * k)
def tick(c, x, y, r, k):
    if k <= 0: return
    c.save(); c.translate(x, y); c.scale(max(k, 1e-3), max(k, 1e-3))
    ink(c, '2FB36B', 0, ellipse_pts(0, 0, r, r, 30), 501, 6, amp=.5)
    c.move_to(-r * .45, 0); c.line_to(-r * .1, r * .35); c.line_to(r * .5, -r * .35); c.set_source_rgb(1, 1, 1); c.set_line_width(r * .2); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); c.restore()
def bubbles(c, x, y, T, n=6, spread=140, seed=700):
    for j in range(n):
        ph = (T * 1.2 + j / n) % 1; bx = x - spread / 2 + (j * 53) % spread + 10 * math.sin(T * 3 + j); by = y - 120 * ph
        ink(c, 'FFFFFF', T, ellipse_pts(bx, by, 10 + 8 * ph, 10 + 8 * ph, 16), seed + j, 3, amp=.4)
def soil_water(c, y, T):
    ink(c, '8C5A3C', T, [(60, y), (1020, y), (1020, y + 90), (60, y + 90)], 811, 6, amp=1.2)
    for j in range(9): c.arc(110 + j * 105, y + 45, 9, 0, 2 * math.pi)
    c.set_source_rgba(.45, .28, .16, 1); c.fill()
    pts = [(60 + i * 40, y - 18 + 8 * math.sin(i * 1.1 + T * 3)) for i in range(25)] + [(1020, y), (60, y)]
    ink(c, '6FC1EA', T, pts, 812, 5, amp=.8)

# ---------- scenes
NAMES = (('राजमा', 'bean'), ('जायफल', 'nut'), ('कड़वा बादाम', 'alm'), ('चावल', 'rice'))
def cast(c, kind, x, y, s, T, mood, hop_=0.0, seed=0):
    if kind == 'bean': bean(c, x, y, s, T, mood, seed=600 + seed, hop_=hop_)
    elif kind == 'nut': nutmeg(c, x, y, s, T, mood, seed=630 + seed, hop_=hop_)
    elif kind == 'alm': almond(c, x, y, s, T, mood, bitter=True, seed=660 + seed, hop_=hop_)
    else: rice_bowl(c, x, y, s, T, mood, brown=True, seed=690 + seed, hop_=hop_)

def scene_s1(fr, t, T):   # hook — cover frame (0-5.08)
    fr[:] = bg(BGC['s1']); s, c = layer()
    for i, (x, y, sc) in enumerate(((265, 1000, 1.25), (805, 1000, 1.2), (270, 1300, 1.2), (790, 1310, .98))):
        k = NAMES[i][1]; cast(c, k, x, y, sc, T, 'angry', hop_=.25 * hop(T + i * .2, .7), seed=i)
    comp(fr, s)
    title(fr, 'रसोई की 4 चीज़ें', t + 2, 3, 116); title2(fr, 'जो ज़हर बन जाती हैं', t + 2, 0, 100)

def scene_s1b(fr, t, T):   # four items line-up (0-3.93)
    fr[:] = bg(BGC['s1b']); s, c = layer()
    xs = (145, 400, 670, 935)
    for i, x in enumerate(xs):
        v = t - (.15 + i * .38)
        if v <= 0: continue
        y = 1150 - 300 * (1 - eout(v / .35)) - 30 * hop(v, .5) * (v > .35)
        cast(c, NAMES[i][1], x, y, .82 if i < 3 else .66, T, 'squint' if v > 2 else 'wow', seed=10 + i)
    comp(fr, s)
    title(fr, 'हर एक का', t + .1, 0, 116); title2(fr, 'सही तरीका', t - .1, 3, 116)
    for i, x in enumerate(xs):
        v = t - (.45 + i * .38)
        if v > 0: pcard(fr, NAMES[i][0], x, 1340, v, 40, 2, (-3, 2, -2, 3)[i])

def scene_s2(fr, t, T):   # raw rajma (0-10.02)
    fr[:] = bg(BGC['s2']); s, c = layer()
    if t < 5.79:
        bean(c, 290, 1140, 1.6 * back(clamp(t / .35)), T, 'angry', seed=611)
        for j, (bx, by, r_) in enumerate(((120, 1340, -.4), (430, 1350, .3))): bean(c, bx, by, .45, T, 'angry', seed=620 + j, rot=r_)
        if t > 1.6:
            blob(c, 770, 1130, 1.15 * back(clamp((t - 1.6) / .35)), T, 'sad' if t > 3.0 else 'wow', scarf=False)
            ache(c, 900, 1230, T, ease(clamp((t - 3.0) / .4)))
        comp(fr, s)
        title(fr, '1  राजमा', t + .3, 0, 124)
        if t > 1.83: title2(fr, 'कच्चा या अधपका', t - 1.83, 3, 104)
        if t > 3.1: pcard(fr, 'पेट में ज़हर जैसा', 770, 1360, t - 3.1, 50, 2, 3)
    else:
        u = t - 5.79
        for j in range(5):
            v = u - .15 * j
            if v > 0: bean(c, 160 + j * 190, 1010, .58 * back(clamp(v / .3)), T, 'angry', seed=640 + j, rot=(-.2, .15, -.1, .2, -.15)[j])
        blob(c, 540, 1250, 1.0, T, 'sad', scarf=False); ache(c, 680, 1300, T)
        comp(fr, s)
        title(fr, 'सिर्फ़ 4-5 दाने', u + .2, 3, 118)
        if u > .6: title2(fr, 'कच्चे भी काफ़ी', u - .6, 0, 104)
        if u > 1.8: pcard(fr, 'उल्टी', 250, 1250, u - 1.8, 56, 0, -4)
        if u > 2.3: pcard(fr, 'पेट दर्द', 830, 1250, u - 2.3, 56, 0, 4)

def scene_s3(fr, t, T):   # rajma right way (0-8.09)
    fr[:] = bg(BGC['s3']); s, c = layer()
    if t < 2.66:
        moon(c, 820, 840, 70 * back(clamp((t - 1.2) / .3)), T)
        bowl(c, 540, 1170, 1.25 * back(clamp((t - .2) / .35)), T, '7FC4E8')
        for j in range(4): bean(c, 440 + j * 65, 1150 + 8 * math.sin(T * 3 + j), .28, T, 'squint', seed=650 + j, rot=.3 * j)
        bubbles(c, 540, 1140, T, 5, 220)
        comp(fr, s); title(fr, 'सही तरीका', t + .3, 0, 120)
        if t > 1.26: title2(fr, 'रात भर भिगोओ', t - 1.26, 3, 108)
    elif t < 4.07:
        u = t - 2.66; tl = -.55 * ease(clamp(u / .4))
        c.save(); c.translate(540, 1170); c.rotate(tl); c.translate(-540, -1170); bowl(c, 540, 1170, 1.25, T, '7FC4E8'); c.restore()
        drops(c, 330, 1130, 260, 1420, u, '7FC4E8', 5)
        for j in range(3): bean(c, 520 + j * 70, 1180, .28, T, 'happy', seed=660 + j)
        comp(fr, s); title(fr, 'सही तरीका', 2, 0, 120); title2(fr, 'वो पानी फेंक दो', u + .1, 3, 108)
    elif t < 5.97:
        u = t - 4.07
        cooker(c, 450, 1150, 1.15 * back(clamp(u / .35)), T, whistle=clamp((u - .6) / .3))
        comp(fr, s); title(fr, 'सही तरीका', 2, 0, 120); title2(fr, 'कुकर में पकाओ', u + .1, 3, 108)
    else:
        u = t - 5.97
        bean(c, 540, 1140, 1.35 * back(clamp(u / .35)), T, 'happy', raw=False, seed=670)
        tick(c, 800, 960, 60, back(clamp((u - .5) / .3)))
        comp(fr, s); title(fr, 'सही तरीका', 2, 0, 120); title2(fr, 'दाना पूरा गल जाए', u + .1, 3, 104)

def scene_s4(fr, t, T):   # nutmeg (0-12.29)
    fr[:] = bg(BGC['s4']); s, c = layer()
    if t < 4.12:
        nutmeg(c, 290, 1140, 1.4 * back(clamp(t / .35)), T, 'happy')
        if t > 1.9:
            u = t - 1.9; bowl(c, 770, 1200, .85 * back(clamp(u / .35)), T, 'E8A54A')
            for j in range(10): c.arc(700 + (j * 37) % 140, 1195 + (j * 13) % 14, 6, 0, 2 * math.pi)
            c.set_source_rgba(.45, .25, .1, 1); c.fill(); tick(c, 900, 1030, 50, back(clamp((u - .4) / .3)))
        comp(fr, s); title(fr, '2  जायफल', t + .3, 0, 124)
        if t > 1.95: title2(fr, 'चुटकी भर = ठीक', t - 1.95, 3, 106)
    elif t < 8.37:
        u = t - 4.12
        spoon(c, 250, 1120, 1.2 * back(clamp(u / .3)), T, rot=-.35)
        c.save(); c.translate(250, 1120); c.rotate(-.35); c.translate(0, -50)
        for j in range(14): c.arc(-40 + (j * 29) % 80, -10 - (j * 17) % 40, 11, 0, 2 * math.pi)
        c.set_source_rgba(.6, .36, .16, 1); c.fill(); c.restore()
        nutmeg(c, 300, 820, .5, T, 'angry', seed=335)
        blob(c, 760, 1150, 1.15, T, 'squint' if int(T * 3) % 2 else 'wow', scarf=False)
        dizzy(c, 760, 980, T, ease(clamp((u - 1.7) / .3)))
        comp(fr, s); title(fr, 'चम्मच भर', u + .2, 0, 120); title2(fr, 'तो ख़तरा', u - .1, 3, 108)
        for j, (lab, ts, x, y) in enumerate((('चक्कर', 1.87, 560, 900), ('घबराहट', 2.67, 900, 1330), ('उल्टी', 3.3, 560, 1340))):
            if u > ts: pcard(fr, lab, x, y, u - ts, 52, 0, (-4, 3, -2)[j])
    else:
        u = t - 8.37
        nutmeg(c, 320, 1140, 1.3, T, 'happy', seed=336)
        c.save(); c.translate(760, 1170); k = back(clamp((u - .9) / .3)); c.scale(max(k, 1e-3), max(k, 1e-3))
        for j in range(8): c.arc(-30 + (j * 23) % 60, -(j * 11) % 30, 9, 0, 2 * math.pi)
        c.set_source_rgba(.6, .36, .16, 1); c.fill(); c.restore()
        tick(c, 760, 1000, 55, back(clamp((u - 1.3) / .3)))
        comp(fr, s); title(fr, 'सही तरीका', u + .2, 0, 120)
        if u > 1.1: title2(fr, 'चुटकी से ज़्यादा नहीं', u - 1.1, 3, 100)

def scene_s5(fr, t, T):   # bitter almond (0-14.23)
    fr[:] = bg(BGC['s5']); s, c = layer()
    if t < 5.8:
        xs = (130, 330, 540, 750, 950)
        for j, x in enumerate(xs):
            if j == 2 and t > 2.25: continue
            almond(c, x, 1130, .95 * back(clamp((t - .1 * j) / .3)), T, 'happy' if t < 2.6 else 'wow', seed=700 + j, hop_=.3 * hop(T + j * .17, .6))
        if t > 2.25:
            u = t - 2.25; x = lerp(1200, 540, eout(u / .6))
            almond(c, x, 1130, 1.08, T, 'angry', bitter=True, seed=710)
        comp(fr, s); title(fr, '3  कड़वा बादाम', t + .3, 0, 116)
        if t > 2.25: title2(fr, 'मीठों में छुपा', t - 2.25, 3, 106)
        if t > 3.0: pcard(fr, 'कड़वा', 540, 1360, t - 3.0, 50, 0, -3)
    elif t < 8.38:
        u = t - 5.8
        almond(c, 540, 1100, 1.8 * back(clamp(u / .35)), T, 'angry', bitter=True, seed=711)
        for j, (x, d) in enumerate(((180, -1), (900, 1))): almond(c, x + d * 60 * eout(u / .8), 1250, .75, T, 'wow', seed=720 + j)
        comp(fr, s); title(fr, 'कड़वे में', u + .2, 0, 120); title2(fr, 'ज़हर होता है', u, 3, 110)
    else:
        u = t - 8.38
        if u < 3.97:
            blob(c, 330, 1150, 1.2, T, 'angry' if u > 1.1 else 'squint', scarf=False)
            if u > 1.1:
                v = u - 1.1; ax = lerp(450, 900, eout(v / .7)); ay = 1100 - 180 * math.sin(math.pi * clamp(v / .7))
                almond(c, ax, ay, .5, T, 'wow', bitter=True, seed=712, rot=v * 6)
                for j in range(3): c.move_to(440, 1110 + (j - 1) * 30); c.line_to(500 + 40 * clamp(v / .3), 1100 + (j - 1) * 40)
                c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
            comp(fr, s); title(fr, 'सही तरीका', u + .2, 0, 120)
            if u > 1.08: title2(fr, 'कड़वा लगे? थूक दो', u - 1.08, 3, 102)
        else:
            v = u - 3.97
            blob(c, 330, 1170, 1.0 * back(clamp(v / .35)), T, 'wow', scarf=False, baby=True)
            almond(c, 760, 1160, .95, T, 'happy', seed=713)
            comp(fr, s); title(fr, 'बच्चों को', v + .2, 0, 120); title2(fr, 'ख़ास ध्यान से', v, 3, 110)

def scene_s6(fr, t, T):   # rice + arsenic (0-8.99)
    fr[:] = bg(BGC['s6']); s, c = layer()
    if t < 6.54:
        up = ease(clamp((t - 3.5) / .5))
        if t > 3.5: soil_water(c, 1290, T)
        rice_bowl(c, 290, 1110 - 40 * up, 1.0 * back(clamp(t / .35)), T, 'happy', brown=False, seed=741)
        rice_bowl(c, 770, 1110 - 40 * up, 1.22 * back(clamp((t - 2.2) / .35)), T, 'wow' if t > 3.6 else 'happy', brown=True, dots=clamp((t - 3.8) / 2.2) * 10, seed=742)
        if t > 3.6:
            for j in range(6):
                ph = ((t - 3.6) * .9 + j / 6) % 1; c.arc(700 + j * 28, 1290 - 210 * ph, 9, 0, 2 * math.pi); c.set_source_rgba(.33, .36, .4, 1 - ph * .5); c.fill()
        comp(fr, s); title(fr, '4  चावल', t + .3, 0, 124)
        if t > 2.3: title2(fr, 'ख़ासकर ब्राउन राइस', t - 2.3, 3, 100)
        if t > 3.8: pcard(fr, 'आर्सेनिक', 770, 830, t - 3.8, 54, 0, 3)
        if t > 3.6: pcard(fr, 'मिट्टी और पानी से', 400, 1235, t - 3.6, 40, 2, -2)
    else:
        u = t - 6.54
        rice_bowl(c, 250, 1180, .8, T, 'wow', brown=True, dots=8, seed=743)
        blob(c, 770, 1130, 1.2, T, 'sad', scarf=False)
        n = int(clamp(u / 2.2) * 14)
        for j in range(n): c.arc(690 + (j * 41) % 160, 1215 + (j * 29) % 50, 9, 0, 2 * math.pi)
        c.set_source_rgba(.33, .36, .4, .95); c.fill()
        c.move_to(420, 1150); c.line_to(560, 1150); c.move_to(530, 1125); c.line_to(560, 1150); c.line_to(530, 1175)
        c.set_source_rgb(*INK); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
        comp(fr, s); title(fr, 'धीरे-धीरे', u + .2, 0, 120); title2(fr, 'शरीर में जमा', u, 3, 110)

def scene_s7(fr, t, T):   # rice right way (0-7.79)
    fr[:] = bg(BGC['s7']); s, c = layer()
    if t < 3.38:
        bowl(c, 540, 1180, 1.25 * back(clamp(t / .35)), T, 'F4F1E6')
        for j in range(16):
            a = T * 4 + j * .6; r = 30 + j * 7; c.arc(540 + r * math.cos(a), 1180 + .22 * r * math.sin(a), 6, 0, 2 * math.pi)
        c.set_source_rgba(.85, .66, .42, 1); c.fill(); bubbles(c, 540, 1160, T, 6, 260)
        comp(fr, s); title(fr, 'सही तरीका', t + .3, 0, 120)
        if t > 1.28: title2(fr, '3-4 बार धोओ', t - 1.28, 3, 110)
    elif t < 4.98:
        u = t - 3.38
        bowl(c, 400, 1200, 1.1, T, 'BFE3F5'); clock(c, 800, 1060, 110, T, back(clamp(u / .3)))
        comp(fr, s); title(fr, 'सही तरीका', 2, 0, 120); title2(fr, 'आधा घंटा भिगोओ', u + .1, 3, 104)
    else:
        u = t - 4.98; tl = -.5 * ease(clamp((u - 1.65) / .4))
        pot(c, 560, 1150, 1.0 * back(clamp(u / .35)), T, tilt=tl, starch=clamp((u - .8) / .6))
        if u < 1.65: steam(c, 560, 980, T, 3)
        if u > 1.9: drops(c, 360, 1060, 260, 1400, u, 'F7F4EA', 6)
        comp(fr, s); title(fr, 'सही तरीका', 2, 0, 120)
        title2(fr, 'ज़्यादा पानी में पकाओ' if u < 1.65 else 'माँड़ निकाल दो', (u + .1) if u < 1.65 else (u - 1.65), 3, 100)

def scene_s8(fr, t, T):   # recap (0-11.9)
    fr[:] = bg(BGC['s8']); s, c = layer()
    P = ((290, 900), (790, 900), (290, 1200), (790, 1200)); ts = (1.36, 3.16, 4.89, 6.79)
    for i, ((x, y), t0) in enumerate(zip(P, ts)):
        v = t - t0
        if v <= -0.0: continue
        sc = .78 * back(clamp(v / .35))
        if i == 0: bean(c, x, y, sc, T, 'happy', raw=False, seed=760)
        elif i == 1: nutmeg(c, x, y, sc * .9, T, 'happy', seed=761)
        elif i == 2: almond(c, x, y, sc, T, 'happy', seed=762)
        else: rice_bowl(c, x, y, sc * .9, T, 'happy', brown=True, seed=763)
        tick(c, x + 150, y - 80, 36, back(clamp((v - .3) / .3)))
    comp(fr, s)
    title(fr, 'याद रखो', t + .3, 3, 120)
    if t > 8.25: title2(fr, 'रसोई वाले को भेजो', t - 8.25, 0, 104)
    for i, ((x, y), t0, lab) in enumerate(zip(P, ts, ('पूरा पका राजमा', 'जायफल चुटकी भर', 'कड़वा? थूक दो', 'चावल धोकर'))):
        if t > t0 + .2: pcard(fr, lab, x, y + 150, t - t0 - .2, 40, 2, (-3, 3, -2, 2)[i])
