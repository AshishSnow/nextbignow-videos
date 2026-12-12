
# ---------- 104 joint pain: knee joint diagram, elder blob, milk, weight scale, walking, sun
TOTAL = 51.9
BGC = dict(s1='E9893A', s2='3A3F8F', s3='C0612B', s4='7B4FC9', s5='2E9E6B', s6='F0A23B', s7='145C45')

def knee(c, x, y, s, T, wear=0.0, pain=0.0, swell=0.0, seed=8001):
    """front view knee: femur on top, tibia below, blue cartilage pads between"""
    c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    if pain > 0:
        r = 170 + 20 * math.sin(T * 6)
        rg = cairo.RadialGradient(0, 0, 20, 0, 0, r); rg.add_color_stop_rgba(0, .95, .15, .15, .55 * pain); rg.add_color_stop_rgba(1, .95, .15, .15, 0)
        c.arc(0, 0, r, 0, 6.29); c.set_source(rg); c.fill()
    F = [(-60, -330), (60, -330), (70, -90), (120, -60), (110, -20), (-110, -20), (-120, -60), (-70, -90)]
    ink(c, 'F6EEDC', T, F, seed, 8, amp=.8); _shade(c, wob_pts(F, T, .8, seed), 'FFFFFF', 'C8B898')
    path(c, wob_pts(F, T, .8, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    Tb = [(-110, 20), (110, 20), (100, 60), (60, 90), (55, 330), (-55, 330), (-60, 90), (-100, 60)]
    ink(c, 'F6EEDC', T, Tb, seed + 1, 8, amp=.8); _shade(c, wob_pts(Tb, T, .8, seed + 1), 'FFFFFF', 'C8B898')
    path(c, wob_pts(Tb, T, .8, seed + 1)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    th = 22 * (1 - .8 * wear)
    for sx in (-1, 1):
        ink(c, '7FC4E8', T, [(sx * 105, -20), (sx * 10, -20), (sx * 10, -20 + th), (sx * 100, -20 + th)], seed + 2 + sx, 5, amp=.4)
        ink(c, '7FC4E8', T, [(sx * 105, 20 - th), (sx * 10, 20 - th), (sx * 10, 20), (sx * 100, 20)], seed + 4 + sx, 5, amp=.4)
    if wear > .3:
        for j in range(5):
            px = -90 + j * 45; c.move_to(px, -20 + th + 2); c.line_to(px + 10, -10); c.line_to(px + 20, -20 + th + 2)
        c.set_source_rgba(.6, .1, .1, wear); c.set_line_width(4); c.stroke()
    if swell > 0:
        ink(c, 'F29CA3', T, ellipse_pts(0, 0, 150 + 30 * swell, 60 + 20 * swell, 30), seed + 9, 0, amp=.6)
        c.restore(); return
    c.restore()

def weight_block(c, x, y, s, T, txt, col='5A6B7B', seed=8021):
    P = [(x - 70 * s, y - 50 * s), (x + 70 * s, y - 50 * s), (x + 90 * s, y + 60 * s), (x - 90 * s, y + 60 * s)]
    ink(c, col, T, P, seed, 7, amp=.6); _shade(c, wob_pts(P, T, .6, seed), '8899AA', '2A3440')
    path(c, wob_pts(P, T, .6, seed)); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    c.arc(x, y - 65 * s, 22 * s, math.pi, 0); c.set_line_width(10); c.stroke()
    c.select_font_face('DejaVu Sans', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(52 * s); e = c.text_extents(txt)
    c.move_to(x - e.width / 2 - e.x_bearing, y + 25 * s); c.set_source_rgb(1, 1, 1); c.show_text(txt)

def elder(c, x, y, s, T, mood='sad', seed=41):
    gblob(c, x, y, s, T, mood, grey=.85, seed=seed)

def stick(c, x, y, s, T):
    c.move_to(x, y - 160 * s); c.line_to(x + 10 * s, y + 150 * s); c.set_source_rgb(*h2('8A5A2B')[:3]); c.set_line_width(14 * s); c.stroke()
    c.arc(x - 20 * s, y - 160 * s, 22 * s, math.pi, 0); c.set_line_width(14 * s); c.stroke()

# ---------- scenes
def scene_s1(fr, t, T):   # hook (0-7.3)
    fr[:] = bg(BGC['s1']); s, c = layer()
    elder(c, 320, 1230, 1.25, T, 'sad'); stick(c, 470, 1280, 1.0, T)
    knee(c, 800, 1150, .85, T, wear=.6, pain=1.0)
    comp(fr, s); title(fr, 'जोड़ों का दर्द', t + 2, 0, 116); title2(fr, '4 चीज़ें जो मदद करें', t + 2, 3, 100)
    if t > 2.0: pcard(fr, 'एक दिन में खत्म?', CX, 800, t - 2.0, 50, 0, -2)

def scene_s2(fr, t, T):   # truth (0-6.45)
    fr[:] = bg(BGC['s2']); s, c = layer()
    knee(c, CX, 1180, 1.15, T, wear=clamp((t - 1.3) / 1.5), pain=clamp((t - 3.8) / .5) * .4 + .3)
    comp(fr, s); title(fr, 'सच ये है', t + .2, 0, 120)
    if t > 1.3: title2(fr, 'कार्टिलेज वापस नहीं उगता', t - 1.3, 3, 90)
    if t > 3.8: pcard(fr, 'पर दर्द, सूजन कम हो सकते हैं', CX, 800, t - 3.8, 46, 2, -2)

def scene_s3(fr, t, T):   # milk (0-8.95)
    fr[:] = bg(BGC['s3']); s, c = layer()
    moon(c, 860, 880, 65, T)
    glass(c, 380, 1200, 1.05, T, 'happy', steam_k=1.0)
    if t > 1.5: ginger(c, 700, 1180, .8 * back(clamp((t - 1.5) / .3)) + .01, T)
    if t > 2.3:
        k = back(clamp((t - 2.3) / .3)); ink(c, 'F2B632', T, ellipse_pts(900, 1270, 85 * k + 1, 35 * k + 1, 22), 8041, 6, amp=1.2); ink(c, 'E0A020', T, ellipse_pts(900, 1245, 55 * k + 1, 25 * k + 1, 18), 8042, 0, amp=1.0)
    if t > 4.2:
        for j in range(6): c.arc(700 + j * 30, 1400 - (j % 2) * 20, 10, 0, 6.29); c.set_source_rgb(.12, .1, .1); c.fill()
    comp(fr, s); title(fr, '1  रात का गुनगुना दूध', t + .2, 0, 100)
    if t > 1.07: title2(fr, 'अदरक + हल्दी', t - 1.07, 3, 112)
    if t > 4.2: pcard(fr, '+ चुटकी काली मिर्च', 750, 1500 - 160, t - 4.2, 46, 0, 2)
    if t > 6.38: pcard(fr, 'सूजन शांत', CX, 800, t - 6.38, 56, 2, -2)

def scene_s4(fr, t, T):   # weight (0-7.85)
    fr[:] = bg(BGC['s4']); s, c = layer()
    knee(c, 760, 1200, .8, T, wear=.4, pain=.6 * (1 - clamp((t - 5.9) / 1.0)))
    k1 = back(clamp((t - 2.0) / .3))
    if t > 2.0: weight_block(c, 300, 1050 + 220 * clamp((t - 3.0) / .6), .9 * k1 + .01, T, '1')
    if t > 5.95:
        k2 = clamp((t - 5.95) / .7)
        weight_block(c, 920, 1010 - 90 * k2, .8, T, '4', 'E0453A')
    comp(fr, s); title(fr, '2  वज़न', t + .2, 0, 120)
    if t > 2.0: title2(fr, '1 किलो कम', t - 2.0, 3, 112)
    if t > 5.95: pcard(fr, 'घुटनों पर 4 किलो कम बोझ', CX, 800, t - 5.95, 48, 2, -2)

def scene_s5(fr, t, T):   # walking (0-8.1)
    fr[:] = bg(BGC['s5']); s, c = layer()
    if t < 5.56:
        x = 260 + 140 * (t / 5.56)
        elder(c, x, 1260 - 25 * abs(math.sin(T * 4)), 1.05, T, 'happy')
        knee(c, 800, 1150, .7, T, wear=.3)
        for j in range(4):
            ph = (T * .6 + j / 4) % 1; c.arc(800 + 140 * math.cos(ph * 6.28), 1150 + 60 * math.sin(ph * 6.28), 9, 0, 6.29); c.set_source_rgba(.55, .85, 1, .9); c.fill()
        comp(fr, s); title(fr, '3  रोज़ चलना', t + .2, 0, 120)
        if t > 2.25: title2(fr, 'हिलने से गद्दी को खाना', t - 2.25, 3, 96)
    else:
        u = t - 5.56
        chair(c, CX, 1200, 1.0, T); elder(c, CX + 20, 1150, 1.1, T, 'sad')
        comp(fr, s); title(fr, 'बैठे रहोगे तो', u + .2, 0, 112); title2(fr, 'जोड़ जकड़ेगा', u - .3, 3, 112)

def scene_s6(fr, t, T):   # sun + dairy (0-6.75)
    fr[:] = bg(BGC['s6']); s, c = layer()
    sun(c, 300, 960, 90, T)
    if t > 1.5: glass(c, 640, 1200, .7 * back(clamp((t - 1.5) / .3)) + .01, T, 'happy', steam_k=0); bowl(c, 870, 1260, .6 * back(clamp((t - 1.8) / .3)) + .01, T, 'FFFDF6')
    elder(c, 300, 1300, .9, T, 'happy')
    comp(fr, s); title(fr, '4  सुबह की धूप', t + .2, 0, 112)
    if t > 1.5: title2(fr, 'दूध-दही', t - 1.5, 3, 116)
    if t > 3.54: pcard(fr, 'विटामिन डी + कैल्शियम', CX, 800, t - 3.54, 50, 2, -2)

def scene_s7(fr, t, T):   # recap
    fr[:] = bg(BGC['s7']); s, c = layer()
    elder(c, CX, 1280, 1.2, T, 'happy')
    comp(fr, s); title(fr, 'याद रखो', t + .2, 3, 124)
    for i, (txt, ts) in enumerate((('दूध', .94), ('वज़न', 1.88), ('चलना', 2.56), ('धूप', 3.16))):
        if t > ts: pcard(fr, txt, (270, 810, 270, 810)[i], (760, 760, 880, 880)[i], t - ts, 58, 2 if i % 2 else 0, (-2, 2, 1, -1)[i])
