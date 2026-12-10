
# ---------- 99 six organs six drinks: organ characters + juice glasses
TOTAL = 70.5
BGC = dict(s1='2E9E6B', s2='F0A23B', s3='9C5BB8', s4='3A8FD1', s5='C0612B', s6='17756B', s7='E0617A', s8='3A3F8F', s9='145C45')

def jglass(c, x, y, s, T, col='F28C28', mood='happy', seed=4501, level=1.0, steam_k=0.0, bubbles=False):
    if s <= .01: return
    shadow(c, x, y + 150 * s, 80 * s); c.save(); c.translate(x, y); c.scale(s, s)
    body = [(-85, -120), (85, -120), (70, 140), (-70, 140)]
    ink(c, 'EEF7FB', T, body, seed, 8, amp=.9)
    top = 135 - 250 * level
    ink(c, col, T, [(-80 + 15 * (1 - level), top), (80 - 15 * (1 - level), top), (70, 135), (-70, 135)], seed + 1, 4, amp=.7)
    c.move_to(-60, -100); c.line_to(-52, 110); c.set_source_rgba(1, 1, 1, .55); c.set_line_width(10); c.stroke()
    if bubbles:
        for j in range(5):
            ph = (T * .5 + j / 5) % 1; c.arc(-40 + j * 20, 120 - 200 * ph, 6, 0, 6.29); c.set_source_rgba(1, 1, 1, .7 * (1 - ph)); c.fill()
    face2(c, 0, 40, .85, mood, T); c.restore()
    if steam_k > 0: steam(c, x, y - 130 * s, T, 3)

def eye(c, x, y, s, T, mood='happy', seed=4521, glow=0.0):
    c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    if glow > 0:
        rg = cairo.RadialGradient(0, 0, 40, 0, 0, 260); rg.add_color_stop_rgba(0, 1, .9, .4, .6 * glow); rg.add_color_stop_rgba(1, 1, .9, .4, 0); c.arc(0, 0, 260, 0, 6.29); c.set_source(rg); c.fill()
    E = ellipse_pts(0, 0, 170, 160, 48); ink(c, 'FFFFFF', T, E, seed, 8, amp=.8); _shade(c, wob_pts(E, T, .8, seed), 'FFFFFF', 'C9D2DC')
    path(c, wob_pts(E, T, .8, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    for j in range(5):
        a = 2.4 + j * .35; c.move_to(170 * math.cos(a), 160 * math.sin(a)); c.line_to(120 * math.cos(a + .1), 110 * math.sin(a + .1))
    c.set_source_rgba(.85, .2, .2, .5); c.set_line_width(3); c.stroke()
    lx = 14 * math.sin(T * 1.3)
    ink(c, '3C8DBC', T, ellipse_pts(lx, -10, 70, 70, 30), seed + 1, 6, amp=.4)
    c.arc(lx, -10, 32, 0, 6.29); c.set_source_rgb(*INK); c.fill(); c.arc(lx - 20, -32, 14, 0, 6.29); c.set_source_rgb(1, 1, 1); c.fill()
    c.restore()

def brain(c, x, y, s, T, mood='happy', seed=4541, flow=0.0):
    c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    P = [(200 * math.cos(a) * (1 + .06 * math.sin(a * 9)), 140 * math.sin(a) * (1 + .06 * math.cos(a * 7)) - 10) for a in [i * 2 * math.pi / 60 for i in range(60)]]
    ink(c, 'F4A6B8', T, P, seed, 8, amp=1.0); _shade(c, wob_pts(P, T, 1.0, seed), 'FFD3DD', 'C9627E')
    path(c, wob_pts(P, T, 1.0, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    c.move_to(0, -150); c.curve_to(-20, -80, 20, -40, 0, 20); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    for j in range(6):
        sx = -150 + (j % 3) * 100 + (40 if j > 2 else 0); sy = -70 + (j // 3) * 80
        c.move_to(sx, sy); c.curve_to(sx + 20, sy - 25, sx + 40, sy + 25, sx + 60, sy); c.set_source_rgba(.6, .2, .3, .8); c.set_line_width(5); c.stroke()
    face2(c, 0, 40, 1.0, mood, T)
    if flow > 0:
        for j in range(6):
            ph = (T * .7 + j / 6) % 1; a = ph * 6.28; c.arc(230 * math.cos(a), 170 * math.sin(a), 11, 0, 6.29); c.set_source_rgba(.85, .1, .2, .9 * flow); c.fill()
    c.restore()

def lungs(c, x, y, s, T, mood='happy', seed=4561, calm=1.0):
    br = 1 + .05 * math.sin(T * 2.5); c.save(); c.translate(x, y); c.scale(max(s * br, 1e-3), max(s * br, 1e-3))
    c.move_to(0, -220); c.line_to(0, -80); c.move_to(0, -80); c.line_to(-50, -40); c.move_to(0, -80); c.line_to(50, -40)
    c.set_source_rgb(*INK); c.set_line_width(26); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    c.move_to(0, -220); c.line_to(0, -80); c.set_source_rgb(*h2('E8B4BC')[:3]); c.set_line_width(14); c.stroke()
    for sx in (-1, 1):
        P = [(sx * 40, -110), (sx * 120, -150), (sx * 170, -60), (sx * 180, 80), (sx * 140, 150), (sx * 50, 120), (sx * 40, 0)]
        ink(c, mix_hex('C0504D', 'F29CA3', calm), T, P, seed + sx, 8, amp=1.0); _shade(c, wob_pts(P, T, 1.0, seed + sx), 'FFD0D4', '9A3B45')
        path(c, wob_pts(P, T, 1.0, seed + sx)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    face2(c, 0, 40, .85, mood, T); c.restore()

def mix_hex(a, b, k):
    A = [int(a[i:i + 2], 16) for i in (0, 2, 4)]; B = [int(b[i:i + 2], 16) for i in (0, 2, 4)]
    return ''.join('%02X' % int(lerp(A[i], B[i], clamp(k))) for i in range(3))

def coconut(c, x, y, s, T, seed=4581):
    ink(c, '6B4226', T, ellipse_pts(x, y, 95 * s, 85 * s, 30), seed, 7, amp=1.2)
    ink(c, 'FFFFFF', T, ellipse_pts(x, y - 30 * s, 70 * s, 30 * s, 24), seed + 1, 5, amp=.4)
    c.move_to(x + 20 * s, y - 30 * s); c.line_to(x + 60 * s, y - 150 * s); c.set_source_rgb(*INK); c.set_line_width(14 * s); c.stroke()
    c.move_to(x + 20 * s, y - 30 * s); c.line_to(x + 60 * s, y - 150 * s); c.set_source_rgb(.95, .45, .7); c.set_line_width(8 * s); c.stroke()

def anar(c, x, y, s, T, seed=4591):
    ink(c, 'C0392B', T, ellipse_pts(x, y, 85 * s, 80 * s, 30), seed, 7, amp=.8); _shade(c, wob_pts(ellipse_pts(x, y, 85 * s, 80 * s, 30), T, .8, seed), 'F06A5A', '7A1A12')
    path(c, wob_pts(ellipse_pts(x, y, 85 * s, 80 * s, 30), T, .8, seed)); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    ink(c, 'A93226', T, [(x - 25 * s, y - 75 * s), (x - 15 * s, y - 105 * s), (x, y - 85 * s), (x + 15 * s, y - 105 * s), (x + 25 * s, y - 75 * s)], seed + 1, 5, amp=.4)
    for j in range(6): c.arc(x + 170 * s + (j % 3) * 22 * s, y + 50 * s - (j // 3) * 20 * s, 10 * s, 0, 6.29); c.set_source_rgb(.8, .1, .2); c.fill()

def soda(c, x, y, s, T, seed=4601):
    c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    ink(c, '3B1F14', T, [(-55, -120), (55, -120), (60, 150), (-60, 150)], seed, 7, amp=.5); ink(c, 'C0392B', T, [(-58, -10), (58, -10), (58, 50), (-58, 50)], seed + 1, 4, amp=.3)
    ink(c, '7F8C8D', T, [(-30, -160), (30, -160), (30, -120), (-30, -120)], seed + 2, 5, amp=.3); c.restore()

def organ_scene(fr, t, T, bgk, title_txt, drink_txt, t_drink, organ_fn, drink_fn, cards):
    fr[:] = bg(BGC[bgk]); s, c = layer()
    organ_fn(c, t, T)
    if t > t_drink: drink_fn(c, t, T, back(clamp((t - t_drink) / .3)))
    if t > t_drink:
        k = clamp((t - t_drink - .3) / .4); c.move_to(470, 1180); c.line_to(470 + 120 * k, 1180)
        c.set_source_rgb(1, 1, 1); c.set_line_width(12); c.stroke()
        if k > .9: c.move_to(570, 1150); c.line_to(600, 1180); c.line_to(570, 1210); c.stroke()
    comp(fr, s); title(fr, title_txt, t + .2, 0, 120)
    if t > t_drink: title2(fr, drink_txt, t - t_drink, 3, 110)
    for txt, x, y, ts, kind in cards:
        if t > ts: pcard(fr, txt, x, y, t - ts, 50, kind, 0)

# ---------- scenes
def scene_s1(fr, t, T):   # cover
    fr[:] = bg(BGC['s1']); s, c = layer()
    for j, (fn, x, y) in enumerate(((lambda: eye(c, 200, 870, .6, T), 0, 0), (lambda: brain(c, 540, 870, .65, T), 0, 0), (lambda: lungs(c, 880, 890, .65, T), 0, 0),
                                    (lambda: liver(c, 210, 1240, .75, T), 0, 0), (lambda: kidney(c, 540, 1240, .95, T), 0, 0), (lambda: heart(c, 880, 1240, .75, T), 0, 0))):
        fn()
    comp(fr, s)
    title(fr, '6 अंग, 6 ड्रिंक', t + 2, 0, 116); title2(fr, 'किसके लिए कौन-सा?', t + 2, 3, 104)

def scene_s2(fr, t, T):   # eyes (0-9.1)
    organ_scene(fr, t, T, 's2', 'आँखें', 'गाजर का जूस', .83,
                lambda c, t, T: eye(c, 290, 1180, .95, T, glow=clamp((t - 6.25) / .8)),
                lambda c, t, T, k: (jglass(c, 790, 1180, 1.0 * k, T, 'F28C28', 'happy'), carrot(c, 940, 1350, .85 * k + .01, T)),
                [('बीटा-कैरोटीन', 300, 800, 1.85, 0), ('= विटामिन ए', 790, 800, 4.01, 2), ('कम रोशनी में देखना', CX, 905, 6.25, 0)])

def scene_s3(fr, t, T):   # brain (0-7.05)
    organ_scene(fr, t, T, 's3', 'दिमाग़', 'चुकंदर का जूस', .99,
                lambda c, t, T: brain(c, 300, 1180, .95, T, flow=clamp((t - 4.61) / .6)),
                lambda c, t, T, k: (jglass(c, 790, 1180, 1.0 * k, T, '8E1B4C', 'happy'), beet(c, 940, 1360, .8 * k + .01, T)),
                [('नाइट्रेट नसें खोले', CX, 800, 2.35, 0), ('खून का बहाव', CX, 905, 4.61, 2)])

def scene_s4(fr, t, T):   # lungs (0-5.3)
    organ_scene(fr, t, T, 's4', 'फेफड़े', 'अदरक की चाय', .94,
                lambda c, t, T: lungs(c, 290, 1200, .95, T, calm=clamp((t - 2.14) / 1.5)),
                lambda c, t, T, k: (jglass(c, 790, 1180, 1.0 * k, T, 'D4A24C', 'happy', steam_k=1.0), ginger(c, 950, 1360, .8 * k + .01, T)),
                [('सर्दी-खाँसी में आराम', CX, 800, 2.14, 2)])

def scene_s5(fr, t, T):   # liver (0-10.15)
    if t < 2.18:
        organ_scene(fr, t, T, 's5', 'लिवर', 'नींबू पानी', 1.02,
                    lambda c, t, T: liver(c, 290, 1180, .95, T, 'happy'),
                    lambda c, t, T, k: (jglass(c, 790, 1180, 1.0 * k, T, 'F5E66B', 'happy', bubbles=True), lemon(c, 950, 1360, .8 * k + .01, T)), [])
        return
    u = t - 2.18
    fr[:] = bg(BGC['s5']); s, c = layer()
    fat = clamp((u - 5.2) / 2.0)
    liver(c, 300, 1250, .9, T, 'sad' if fat > .3 else 'happy', fat=fat)
    if u < 4.95:
        jglass(c, 760, 1180, .9, T, 'F5E66B', 'happy', bubbles=True)
        if u > 2.2: soda(c, 900, 1200, .9 * back(clamp((u - 2.2) / .3)) + .01, T); big_x(c, 900, 1200, 140, back(clamp((u - 2.6) / .3)))
    else:
        soda(c, 800, 1200, 1.0, T); sugar_cube(c, 820, 950, .9, T) if 'sugar_cube' in globals() else None
    comp(fr, s); title(fr, 'असली कमाल?', u + .2, 0, 120)
    if u < 4.95:
        title2(fr, 'नींबू नहीं', u - .2, 3, 112)
        if u > 2.2: pcard(fr, 'कोल्ड ड्रिंक की जगह', CX, 800, u - 2.2, 52, 2, -2)
    else:
        title2(fr, 'चीनी = लिवर पर चर्बी', u - 4.95, 3, 100)

def scene_s6(fr, t, T):   # kidney (0-11.05)
    if t < 6.24:
        organ_scene(fr, t, T, 's6', 'किडनी', 'नारियल पानी', .9,
                    lambda c, t, T: kidney(c, 300, 1180, 1.25, T, 'happy'),
                    lambda c, t, T, k: (jglass(c, 790, 1180, 1.0 * k, T, 'E4F2E8', 'happy'), coconut(c, 950, 1370, .8 * k + .01, T)),
                    [('पानी की कमी पूरी', CX, 800, 2.09, 0), ('किडनी आराम से छाने', CX, 905, 3.88, 0)])
        return
    u = t - 6.24
    fr[:] = bg(BGC['s6']); s, c = layer()
    kidney(c, 320, 1200, 1.25, T, 'sad', dmg=.6); coconut(c, 780, 1250, 1.0, T); big_x(c, 780, 1200, 170, back(clamp((u - .2) / .3)))
    comp(fr, s); title(fr, 'किडनी की बीमारी?', u + .2, 0, 108); title2(fr, 'तो मत लेना', u - .2, 3, 116)
    if u > 2.85: pcard(fr, 'पोटैशियम बहुत', CX, 800, u - 2.85, 54, 2, -2)

def scene_s7(fr, t, T):   # heart (0-7.2)
    organ_scene(fr, t, T, 's7', 'दिल', 'अनार का जूस', .89,
                lambda c, t, T: heart(c, 290, 1180, 1.0, T, 'happy'),
                lambda c, t, T, k: (jglass(c, 790, 1180, 1.0 * k, T, 'A3122A', 'happy'), anar(c, 920, 1370, .8 * k + .01, T)),
                [('बीपी थोड़ा कम', CX, 800, 2.07, 0), ('घर का, बिना चीनी', CX, 905, 5.09, 2)])

def scene_s8(fr, t, T):   # truth (0-6)
    fr[:] = bg(BGC['s8']); s, c = layer()
    moon(c, 860, 880, 70, T)
    jglass(c, 330, 1200, .9, T, 'F28C28', 'squint'); big_x(c, 330, 1200, 170, back(clamp((t - 2.6) / .3)))
    if t > 4.59: calendar(c, 790, 1200, .8 * back(clamp((t - 4.59) / .3)) + .01, T, '365')
    comp(fr, s); title(fr, 'एक सच', t + .2, 0, 120)
    if t > 1.19: title2(fr, 'रातों-रात कुछ नहीं', t - 1.19, 3, 104)
    if t > 4.59: pcard(fr, 'रोज़ की आदत', CX, 800, t - 4.59, 58, 2, -2)

def scene_s9(fr, t, T):   # recap
    fr[:] = bg(BGC['s9']); s, c = layer()
    cols = ['F28C28', '8E1B4C', 'D4A24C', 'F5E66B', 'E4F2E8', 'A3122A']
    for i in range(6):
        ts = (1.32, 1.94, 2.68, 3.3, 3.92, 4.4)[i]
        if t > ts: jglass(c, 180 + (i % 3) * 360, 870 + (i // 3) * 340, .6 * back(clamp((t - ts) / .3)) + .01, T, cols[i], 'happy', seed=4501 + i * 3)
    comp(fr, s); title(fr, 'याद रखो', t + .2, 3, 124)
    for i, txt in enumerate(('गाजर', 'चुकंदर', 'अदरक', 'नींबू', 'नारियल', 'अनार')):
        ts = (1.32, 1.94, 2.68, 3.3, 3.92, 4.4)[i]
        if t > ts: pcard(fr, txt, 180 + (i % 3) * 360, 1010 + (i // 3) * 340, t - ts, 44, 2 if i % 2 else 0, 0)
