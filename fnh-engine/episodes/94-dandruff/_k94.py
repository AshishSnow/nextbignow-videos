
# ---------- 94 dandruff: fungus critters, oil drops, flakes, lather timer, comb, pillow
TOTAL = 73.1
BGC = dict(s1='7B4FC9', s2='2E9E6B', s3='E0617A', s4='3A8FD1', s5='F0A23B', s6='17756B', s7='E9893A', s8='145C45')

def fungus(c, x, y, r, T, mood='angry', seed=3401, k=1.0):
    if k <= 0: return
    r *= k; y += 4 * math.sin(T * 6 + seed)
    P = ellipse_pts(x, y, r, r * .85, 24); ink(c, 'A77BD9', T, P, seed, 5, amp=1.2); _shade(c, wob_pts(P, T, 1.2, seed), 'D2B6F2', '5E3A8E')
    for j in range(5):
        a = -2.6 + j * .6; c.move_to(x + r * math.cos(a), y + r * .85 * math.sin(a)); c.line_to(x + r * 1.35 * math.cos(a), y + r * 1.2 * math.sin(a))
    c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    path(c, wob_pts(P, T, 1.2, seed)); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    face2(c, x, y, r / 120, mood, T)
def oil_drop(c, x, y, r, T, seed=3421):
    c.move_to(x, y - r * 1.5); c.curve_to(x + r, y - r * .3, x + r, y + r, x, y + r); c.curve_to(x - r, y + r, x - r, y - r * .3, x, y - r * 1.5)
    c.set_source_rgba(1, .83, .25, 1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
def flake(c, x, y, r, T, seed=3441):
    P = [(x + r * math.cos(a) * (1 if i % 2 else .6), y + r * math.sin(a) * (1 if i % 2 else .6)) for i, a in enumerate([k * math.pi / 3 + seed for k in range(6)])]
    path(c, P); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgba(.4, .4, .5, .8); c.set_line_width(2); c.stroke()
def snow(c, x0, x1, y0, y1, T, n=14, k=1.0, seed=3450):
    for j in range(n):
        ph = (T * .35 + j / n) % 1; flake(c, x0 + (x1 - x0) * ((j * 37) % 100 / 100) + 15 * math.sin(T * 2 + j), y0 + (y1 - y0) * ph, 11 * k, T, seed + j)
def comb(c, x, y, s, T, seed=3461, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(max(s, 1e-3), max(s, 1e-3))
    ink(c, '4FA3E0', T, [(-160, -40), (160, -40), (160, 0), (-160, 0)], seed, 6, amp=.5)
    for j in range(16): c.move_to(-150 + j * 20, 0); c.line_to(-150 + j * 20, 70)
    c.set_source_rgb(*INK); c.set_line_width(7); c.stroke(); c.restore()
def pillow(c, x, y, s, T, seed=3471):
    c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    P = [(-190, -90), (0, -110), (190, -90), (210, 0), (190, 90), (0, 110), (-190, 90), (-210, 0)]
    ink(c, 'FBF7EE', T, P, seed, 7, amp=1.0); _shade(c, wob_pts(P, T, 1.0, seed), 'FFFFFF', 'C9BFAE')
    path(c, wob_pts(P, T, 1.0, seed)); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke(); c.restore()
def timer_ring(c, x, y, r, k, T):
    c.arc(x, y, r, 0, 6.29); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    if k > 0:
        c.move_to(x, y); c.arc(x, y, r - 14, -math.pi / 2, -math.pi / 2 + 2 * math.pi * k); c.close_path(); c.set_source_rgba(.23, .56, .82, .85); c.fill()
    c.select_font_face('DejaVu Sans', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(r * .7); e = c.text_extents('5')
    c.move_to(x - e.width / 2 - e.x_bearing, y - e.height / 2 - e.y_bearing); c.set_source_rgb(*INK); c.show_text('5')
def lather(c, x, y, w, T, k=1.0, seed=3481):
    for j in range(11):
        bx = x - w / 2 + w * j / 10; by = y - 20 * math.sin(j * 1.3) + 4 * math.sin(T * 3 + j); r = (34 + 10 * math.sin(j * 2.1)) * k
        if r > 1: ink(c, 'FFFFFF', T, ellipse_pts(bx, by, r, r * .85, 18), seed + j, 4, amp=.5)

# ---------- scenes
def scene_s1(fr, t, T):   # cover (0-3.5)
    fr[:] = bg(BGC['s1']); s, c = layer()
    girl(c, 540, 1060, 1.55, T, 'sad'); [flake(c, 400 + (j * 47) % 280, 880 + (j * 31) % 90, 11, T, 3460 + j) for j in range(12)]
    snow(c, 300, 780, 1250, 1470, T, 10)
    scratch(c, 790, 820, T)
    comp(fr, s)
    title(fr, 'कितना भी डैंड्रफ हो', t + 2, 0, 104); title2(fr, 'बस ये 1 तरीका!', t + 2, 3, 112)

def scene_s2(fr, t, T):   # cause (0-12.7)
    fr[:] = bg(BGC['s2']); s, c = layer()
    if t < 8.84:
        skin_root(c, 540, 1150, 1.4, T, 'sad' if t > 5.78 else 'happy')
        for j in range(4):
            fx = 270 + j * 180; fungus(c, fx, 1080, 60, T, 'angry' if t > 5.78 else 'happy', 3401 + j, back(clamp((t - 2.1 - .15 * j) / .3)))
            if t > 4.15: oil_drop(c, fx + 50 * math.sin(T + j), 1010 - 40 * ((T * .6 + j * .25) % 1), 14, T, 3421 + j)
        if t > 5.78:
            for j in range(6): c.move_to(260 + j * 110, 1195); c.line_to(275 + j * 110, 1225); c.line_to(250 + j * 110, 1255)
            c.set_source_rgb(.85, .15, .15); c.set_line_width(6); c.stroke()
        comp(fr, s); title(fr, 'डैंड्रफ गंदगी नहीं', t + .2, 0, 112)
        if t > 2.1: title2(fr, 'एक फंगस है', t - 2.1, 3, 120)
        if t > 4.15: pcard(fr, 'सिर का तेल खाता है', CX, 790, t - 4.15, 52, 2, -2)
    else:
        u = t - 8.84
        girl(c, 540, 1060, 1.5, T, 'sad'); [flake(c, 400 + (j * 47) % 270, 880 + (j * 31) % 90, 11, T, 3460 + j) for j in range(int(12 * clamp(u / 1.5)))]
        snow(c, 260, 820, 1150, 1480, T, 16, 1.2)
        comp(fr, s); title(fr, 'स्किन 4 गुना तेज़ झड़ती', u + .2, 0, 100)
        if u > 2.39: title2(fr, 'यही सफ़ेद परत', u - 2.39, 3, 112)

def scene_s3(fr, t, T):   # why it returns (0-7.7)
    fr[:] = bg(BGC['s3']); s, c = layer()
    skin_root(c, 540, 1150, 1.4, T, 'sad')
    if t < 2.0: snow(c, 300, 780, 1040, 1120, T, 8)
    lather(c, 540, 1060, 520, T, k=clamp(1 - (t - 1.5) / 1.0) if t > 1.5 else 1.0)
    for j in range(3): fungus(c, 380 + j * 160, 1240, 38, T, 'happy', 3410 + j)
    if t > 4.94: calendar(c, 860, 900, .55 * back(clamp((t - 4.94) / .3)), T, '3')
    comp(fr, s); title(fr, 'शैम्पू बस ऊपर धोता', t + .2, 0, 104)
    if t > 3.03: title2(fr, 'फंगस अंदर बचा', t - 3.03, 3, 112)

def scene_s4(fr, t, T):   # the trick (0-8.9)
    fr[:] = bg(BGC['s4']); s, c = layer()
    if t < 5.75:
        girl(c, 360, 1090, 1.3, T, 'happy'); lather(c, 360, 860, 340, T, k=back(clamp((t - 1.0) / .4)))
        timer_ring(c, 820, 1060, 120 * back(clamp((t - 1.65) / .3)) + .01, clamp((t - 2.0) / 3.5), T)
        comp(fr, s); title(fr, 'झाग 5 मिनट रहने दो', t + .2, 0, 106)
        if t > 4.99: title2(fr, 'फिर धोओ', t - 4.99, 3, 120)
    else:
        u = t - 5.75
        skin_root(c, 540, 1150, 1.4, T, 'happy')
        for j in range(3): fungus(c, 380 + j * 160, 1240, 38, T, 'squint', 3410 + j, 1 - clamp((u - .8) / 1.5))
        drops(c, 540, 900, 540, 1240, T, 'FFFFFF', 4)
        comp(fr, s); title(fr, 'तुरंत धोया तो', u + .2, 0, 116)
        if u > 1.13: title2(fr, 'दवा अंदर नहीं पहुँची', u - 1.13, 3, 100)

def scene_s5(fr, t, T):   # ingredients (0-7.5)
    fr[:] = bg(BGC['s5']); s, c = layer()
    shampoo(c, 540, 1160, 1.5 * back(clamp(t / .35)), T, 'happy')
    if t > 5.36:
        for j in range(3): fungus(c, 240 + j * 300 if j != 1 else 860, 1350 if j != 1 else 950, 40, T, 'sad', 3430 + j, 1 - clamp((t - 5.6) / 1.2))
    comp(fr, s); title(fr, 'शैम्पू पर लिखा हो', t + .2, 0, 110)
    if t > 1.7: pcard(fr, 'कीटोकोनाज़ोल', CX, 720, t - 1.7, 60, 2, -2)
    if t > 2.9: pcard(fr, 'या सेलेनियम सल्फ़ाइड', CX, 850, t - 2.9, 54, 0, 2)

def scene_s6(fr, t, T):   # 3 habits (0-16.45)
    fr[:] = bg(BGC['s6']); s, c = layer()
    if t < 7.84:
        calendar(c, 330, 1150, .9 * back(clamp((t - 1.65) / .3)) + .01, T, '2-3')
        shampoo(c, 790, 1170, 1.1, T, 'happy' if t < 4.56 else 'sad')
        if t > 4.56: big_x(c, 790, 1170, 120, back(clamp((t - 4.56) / .3)))
        comp(fr, s); title(fr, '1  हफ़्ते में 2-3 बार', t + .2, 0, 108)
        if t > 4.56: title2(fr, 'रोज़ नहीं', t - 4.56, 3, 124)
    elif t < 11.01:
        u = t - 7.84
        thermo(c, 330, 1150, 1.6, 1.0 if u < 2.3 else .5, T); heat_lines(c, 330, 900, T, 1.0 if u < 2.3 else .3)
        if u < 2.3: big_x(c, 330, 1150, 140, back(clamp((u - .62) / .3)))
        else: tick(c, 760, 1040, 60, back(clamp((u - 2.3) / .3))); glass(c, 760, 1220, .9, T, 'happy', steam_k=.5)
        comp(fr, s); title(fr, '2  बहुत गरम पानी नहीं', u + .2, 0, 100)
        if u > 2.3: title2(fr, 'गुनगुना', u - 2.3, 3, 124)
    else:
        u = t - 11.01
        pillow(c, 330, 1150, 1.25, T); comb(c, 790, 1170, 1.0, T, rot=-.3)
        for j in range(4): fungus(c, 250 + j * 70, 1060 + (j % 2) * 40, 22, T, 'angry', 3440 + j, 1 if u < 3.5 else 1 - clamp((u - 3.5) / 1))
        comp(fr, s); title(fr, '3  तकिया और कंघी', u + .2, 0, 108)
        if u > .62: title2(fr, 'हर हफ़्ते धोओ', u - .62, 3, 112)

def scene_s7(fr, t, T):   # oil (0-5.65)
    fr[:] = bg(BGC['s7']); s, c = layer()
    oil_bottle(c, 320, 1180, 1.5, T, tilt=.5 * clamp((t - 1.0) / .5))
    for j in range(3): fungus(c, 720 + (j - 1) * 130, 1230 - (j % 2) * 60, 55, T, 'happy', 3450 + j, back(clamp((t - 1.34 - .15 * j) / .3)))
    if t > 1.34:
        for j in range(4): oil_drop(c, 720 + (j - 1.5) * 90, 1050 + 60 * ((T * .7 + j * .25) % 1), 16, T)
    comp(fr, s); title(fr, 'बस एक बात', t + .2, 0, 120)
    if t > 1.34: title2(fr, 'ज़्यादा तेल मत छोड़ो', t - 1.34, 3, 100)
    if t > 4.28: pcard(fr, 'फंगस का खाना', CX, 790, t - 4.28, 56, 2, -2)

def scene_s8(fr, t, T):   # recap
    fr[:] = bg(BGC['s8']); s, c = layer()
    girl(c, 540, 1170, 1.35, T, 'happy', shine=1.0)
    comp(fr, s); title(fr, 'याद रखो', t + .2, 3, 124)
    for txt, x, y, ts, r_ in (('झाग 5 मिनट', 300, 760, 1.23, -3), ('हफ़्ते में 2-3 बार', 760, 760, 2.63, 3), ('तकिया-कंघी साफ़', 540, 880, 4.23, -1)):
        if t > ts: pcard(fr, txt, x, y, t - ts, 50, 2, r_)
