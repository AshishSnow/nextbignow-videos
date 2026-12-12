
# ---------- 103 kids' eye power: daylight vs indoor, eyeball stretching, 3 habits, glasses myth
TOTAL = 58.6
BGC = dict(s1='3A8FD1', s2='F0A23B', s3='2E9E6B', s4='3A3F8F', s5='4CAF50', s6='7B4FC9', s7='C0612B', s8='E0617A', s9='145C45')

def specs(c, x, y, s, T):
    for sx in (-1, 1):
        c.arc(x + sx * 48 * s, y - 20 * s, 34 * s, 0, 6.29); c.set_source_rgba(.8, .9, 1, .35); c.fill_preserve()
        c.set_source_rgb(*INK); c.set_line_width(7 * s); c.stroke()
    c.move_to(x - 14 * s, y - 22 * s); c.line_to(x + 14 * s, y - 22 * s); c.set_line_width(6 * s); c.stroke()

def kid(c, x, y, s, T, mood='happy', glasses=False, seed=33):
    gblob(c, x, y, s, T, mood, grey=0, seed=seed)
    if glasses: specs(c, x, y - 10 * s, 1.15 * s, T)

def bulb(c, x, y, s, T, k=1.0):
    rg = cairo.RadialGradient(x, y, 10, x, y, 160 * s); rg.add_color_stop_rgba(0, 1, .95, .7, .35 * k); rg.add_color_stop_rgba(1, 1, .95, .7, 0)
    c.arc(x, y, 160 * s, 0, 6.29); c.set_source(rg); c.fill()
    ink(c, 'FFF3B0', T, ellipse_pts(x, y, 55 * s, 60 * s, 24), 7001, 6, amp=.4)
    ink(c, '9AA5B1', T, [(x - 28 * s, y + 55 * s), (x + 28 * s, y + 55 * s), (x + 24 * s, y + 95 * s), (x - 24 * s, y + 95 * s)], 7002, 5, amp=.3)

def bars(fr, t, T, a_lbl, b_lbl, a_h, b_h, k):
    s, c = layer()
    for i, (h, col) in enumerate(((a_h, 'F2C14E'), (b_h, 'C9D3DC'))):
        x = 330 + i * 420; hh = h * k
        ink(c, col, T, [(x - 90, 1250 - hh), (x + 90, 1250 - hh), (x + 90, 1250), (x - 90, 1250)], 7010 + i, 7, amp=.6)
    comp(fr, s)
    pcard(fr, a_lbl, 330, 1300, 9, 46, 2, -2); pcard(fr, b_lbl, 750, 1300, 9, 46, 0, 2)

def eyeball(c, x, y, s, T, elong=0.0, blur=0.0, seed=7021):
    rx = 210 * s * (1 + .35 * elong); ry = 190 * s
    E = ellipse_pts(x, y, rx, ry, 48)
    ink(c, 'FFFFFF', T, E, seed, 8, amp=.8); _shade(c, wob_pts(E, T, .8, seed), 'FFFFFF', 'C9D2DC')
    path(c, wob_pts(E, T, .8, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    lx = x - rx + 10
    ink(c, '8FD0FF', T, ellipse_pts(lx, y, 28 * s, 95 * s, 20), seed + 1, 5, amp=.3)
    c.move_to(x + rx - 6, y - ry * .5); c.curve_to(x + rx + 10, y - ry * .2, x + rx + 10, y + ry * .2, x + rx - 6, y + ry * .5)
    c.set_source_rgb(.85, .2, .25); c.set_line_width(14); c.stroke()
    fx = x + rx - 6 - 2 * rx * .28 * elong
    for dy in (-1, 1):
        c.move_to(lx - 260 * s, y + dy * 80 * s); c.line_to(lx, y + dy * 80 * s); c.line_to(fx, y)
    c.set_source_rgba(1, .85, .2, .95); c.set_line_width(6); c.stroke()
    c.arc(fx, y, 12, 0, 6.29); c.set_source_rgb(1, .8, .1); c.fill()
    if elong > .3:
        c.select_font_face('DejaVu Sans', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(60)
        c.move_to(x + rx + 30, y + 20); c.set_source_rgba(1, 1, 1, clamp((elong - .3) * 3)); c.show_text('X')

def tree(c, x, y, s, T, seed=7041):
    ink(c, '8A5A2B', T, [(x - 22 * s, y), (x + 22 * s, y), (x + 18 * s, y - 200 * s), (x - 18 * s, y - 200 * s)], seed, 6, amp=.5)
    for j, (dx, dy, r) in enumerate(((0, -280, 120), (-90, -220, 90), (90, -220, 90))):
        ink(c, '3DA35D', T, ellipse_pts(x + dx * s, y + dy * s, r * s, r * .85 * s, 26), seed + 1 + j, 6, amp=1.0)

def ball(c, x, y, r, T, seed=7051):
    ink(c, 'FFFFFF', T, ellipse_pts(x, y, r, r, 24), seed, 6, amp=.4)
    for a in range(5): c.arc(x + r * .55 * math.cos(a * 1.257 + T), y + r * .55 * math.sin(a * 1.257 + T), r * .2, 0, 6.29); c.set_source_rgb(*INK); c.fill()

def book(c, x, y, s, T, seed=7061):
    ink(c, 'E0453A', T, [(x - 90 * s, y - 60 * s), (x, y - 50 * s), (x, y + 60 * s), (x - 90 * s, y + 50 * s)], seed, 6, amp=.4)
    ink(c, '2F80D1', T, [(x, y - 50 * s), (x + 90 * s, y - 60 * s), (x + 90 * s, y + 50 * s), (x, y + 60 * s)], seed + 1, 6, amp=.4)

# ---------- scenes
def scene_s1(fr, t, T):   # hook (0-6.1)
    fr[:] = bg(BGC['s1']); s, c = layer()
    kid(c, 330, 1250, 1.2, T, 'sad', glasses=True)
    phone(c, 780, 1150, .9, T, glow=.8)
    if t > 3.3: big_x(c, 780, 1150, 170, back(clamp((t - 3.3) / .3)))
    comp(fr, s); title(fr, 'बच्चे का चश्मा', t + 2, 0, 112); title2(fr, 'क्यों बढ़ रहा है?', t + 2, 3, 108)
    if t > 3.3: pcard(fr, 'असली वजह मोबाइल नहीं', CX, 800, t - 3.3, 52, 2, -2)

def scene_s2(fr, t, T):   # outdoor vs indoor (0-7.75)
    fr[:] = bg(BGC['s2']); s, c = layer()
    if t < 3.9:
        sun(c, 820, 900, 90, T); tree(c, 260, 1450, .9, T)
        kid(c, 560, 1300, 1.0, T, 'happy'); ball(c, 760, 1420 - 120 * abs(math.sin(T * 3)), 45, T)
        if t > 1.3: big_x(c, CX, 1200, 260, back(clamp((t - 1.3) / .3)))
        comp(fr, s); title(fr, 'असली वजह', t + .2, 0, 116)
        if t > 1.3: title2(fr, 'बाहर धूप में खेल नहीं', t - 1.3, 3, 96)
    else:
        u = t - 3.9
        sun(c, 330, 800, 70, T); bulb(c, 750, 830, .8, T)
        comp(fr, s); title(fr, 'बाहर की रोशनी', u + .2, 0, 112); title2(fr, 'घर से कई गुना तेज़', u - .2, 3, 104)
        bars(fr, u, T, 'बाहर', 'घर में', 300, 40, clamp(u / 1.0))

def scene_s3(fr, t, T):   # signal (0-4.95)
    fr[:] = bg(BGC['s3']); s, c = layer()
    sun(c, 250, 900, 80, T)
    for j in range(4):
        ph = (T * .8 + j / 4) % 1; c.arc(250 + 470 * ph, 900 + 280 * ph, 12, 0, 6.29); c.set_source_rgba(1, .9, .3, 1 - ph * .5); c.fill()
    eyeball(c, 700, 1200, .8, T, elong=0)
    if t > 3.2: tick(c, 700, 930, 60, back(clamp((t - 3.2) / .3)))
    comp(fr, s); title(fr, 'तेज़ रोशनी = सिग्नल', t + .2, 0, 100)
    if t > 2.5: title2(fr, 'आँख सही साइज़ में', t - 2.5, 3, 104)

def scene_s4(fr, t, T):   # indoor -> elongation (0-12.3)
    fr[:] = bg(BGC['s4']); s, c = layer()
    if t < 5.2:
        bulb(c, 820, 860, .6, T, .6)
        kid(c, 330, 1260, 1.05, T, 'squint')
        for j, (fn, ts) in enumerate(((lambda: book(c, 650, 1130, 1.0, T), 2.2), (lambda: phone(c, 830, 1160, .6, T, glow=.5), 2.8), (lambda: None, 3.4))):
            if t > ts: fn()
        comp(fr, s); title(fr, 'दिन भर अंदर', t + .2, 0, 116)
        if t > 2.2: title2(fr, 'सब पास से देखे', t - 2.2, 3, 108)
    else:
        u = t - 5.2; el = clamp((u - .3) / 2.0)
        eyeball(c, 560, 1180, .85, T, elong=el)
        comp(fr, s); title(fr, 'आँख लंबी होती है', u + .2, 0, 108)
        if u > 2.9: title2(fr, 'दूर धुंधला', u - 2.9, 3, 116)
        if u > 5.1: pcard(fr, 'नंबर बढ़ता जाता है', CX, 800, u - 5.1, 52, 2, -2)

def scene_s5(fr, t, T):   # tip 1 (0-5.95)
    fr[:] = bg(BGC['s5']); s, c = layer()
    sun(c, 830, 880, 75, T); tree(c, 230, 1460, .85, T)
    kid(c, 560, 1300 - 40 * abs(math.sin(T * 4)), 1.0, T, 'happy'); ball(c, 800, 1400, 45, T)
    if t > 1.3: clock(c, 830, 1100, 80, T, back(clamp((t - 1.3) / .3)))
    comp(fr, s); title(fr, '1  रोज़ 2 घंटे बाहर', t + .2, 0, 104)
    if t > 4.7: title2(fr, 'टुकड़ों में भी चलेगा', t - 4.7, 3, 100)

def scene_s6(fr, t, T):   # tip 2 (0-4.3)
    fr[:] = bg(BGC['s6']); s, c = layer()
    phone(c, 300, 1200, .9, T, glow=.6); tree(c, 800, 1450, .8, T)
    k = clamp((t - 2.6) / .5); c.move_to(420, 1150); c.line_to(420 + 220 * k, 1150 - 80 * k); c.set_source_rgb(1, 1, 1); c.set_line_width(12); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    comp(fr, s); title(fr, '2  हर 20 मिनट', t + .2, 0, 116)
    if t > 2.6: title2(fr, '20 सेकंड दूर देखो', t - 2.6, 3, 104)

def scene_s7(fr, t, T):   # tip 3 (0-3.65)
    fr[:] = bg(BGC['s7']); s, c = layer()
    kid(c, 300, 1260, 1.05, T, 'happy'); book(c, 790, 1150, 1.1, T)
    k = clamp((t - 1.3) / .6); c.move_to(450, 1330); c.line_to(450 + 250 * k, 1330); c.set_source_rgb(1, 1, 1); c.set_line_width(10); c.stroke()
    for xx in (450, 450 + 250 * k): c.move_to(xx, 1300); c.line_to(xx, 1360); c.stroke()
    comp(fr, s); title(fr, '3  एक फ़ुट दूर', t + .2, 0, 116)
    if t > 1.3: title2(fr, 'किताब और मोबाइल', t - 1.3, 3, 104)

def scene_s8(fr, t, T):   # myth (0-6.75)
    fr[:] = bg(BGC['s8']); s, c = layer()
    kid(c, CX, 1250, 1.3, T, 'happy' if t > 3.95 else 'squint', glasses=True)
    comp(fr, s); title(fr, 'गलतफ़हमी', t + .2, 0, 120)
    if t > 1.43: title2(fr, 'चश्मे से नंबर नहीं बढ़ता', t - 1.43, 3, 92)
    if t > 3.95: pcard(fr, 'ना पहनाना ज़्यादा नुकसान', CX, 800, t - 3.95, 50, 2, -2)

def scene_s9(fr, t, T):   # outro
    fr[:] = bg(BGC['s9']); s, c = layer()
    sun(c, 820, 900, 75, T); kid(c, 400, 1260, 1.15, T, 'happy', glasses=False)
    if t > .2: calendar(c, 800, 1200, .55 * back(clamp((t - .2) / .3)) + .01, T, '1')
    comp(fr, s); title(fr, 'साल में 1 बार जाँच', t + .2, 0, 104); title2(fr, 'रोज़ 2 घंटे धूप', t - 2.4, 3, 112)
