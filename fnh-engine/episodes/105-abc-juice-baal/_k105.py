
# ---------- 105 triple ABC juice for hair: fruits lineup, mixer, red juice glass, hair blob
TOTAL = 55.8
BGC = dict(s1='E25C8A', s2='F0A23B', s3='2E9E6B', s4='B03A2E', s5='E9893A', s6='C0392B', s7='3A3F8F', s8='F2B632', s9='7B4FC9', s10='145C45')
JUICE = '9E1B3B'

def mixer(c, x, y, s, T, fill=0.0, spin=0.0, col=JUICE, seed=9001):
    c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    ink(c, '5A6B7B', T, [(-130, 140), (130, 140), (110, 300), (-110, 300)], seed, 7, amp=.5)
    c.arc(0, 220, 22, 0, 6.29); c.set_source_rgb(.9, .2, .2); c.fill()
    jar_ = [(-110, -220), (110, -220), (90, 140), (-90, 140)]
    ink(c, 'EEF7FB', T, jar_, seed + 1, 8, amp=.6)
    if fill > 0:
        top = 140 - 330 * fill
        ink(c, col, T, [(-100 + 20 * (1 - fill), top), (100 - 20 * (1 - fill), top), (90, 138), (-90, 138)], seed + 2, 0, amp=.8 + 2 * spin)
        if spin > 0:
            for j in range(3):
                a = T * 12 + j * 2.1; c.arc(40 * math.cos(a), 60 + 30 * math.sin(a), 18, 0, 6.29); c.set_source_rgba(1, 1, 1, .35); c.fill()
    ink(c, '2A3440', T, [(-120, -250), (120, -250), (115, -215), (-115, -215)], seed + 3, 6, amp=.3)
    c.move_to(-80, -200); c.line_to(-70, 120); c.set_source_rgba(1, 1, 1, .5); c.set_line_width(10); c.stroke()
    c.restore()

def sieve(c, x, y, s, T, seed=9021):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.arc(0, 0, 90, 0, math.pi); c.set_source_rgb(.75, .78, .8); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    for j in range(-3, 4): c.move_to(j * 22, 0); c.line_to(j * 22, 80 - abs(j) * 12)
    c.set_source_rgba(.3, .3, .3, .6); c.set_line_width(3); c.stroke()
    c.move_to(90, 0); c.line_to(220, -20); c.set_source_rgb(*INK); c.set_line_width(14); c.stroke(); c.restore()

FRUITS = [('amla', 'आंवला'), ('anar', 'अनार'), ('apple', 'सेब'), ('beet', 'चुकंदर'), ('carrot', 'गाजर')]
def fruit(c, kind, x, y, s, T, seed=9101):
    if s <= .01: return
    if kind == 'amla': amla(c, x, y, .75 * s, T)
    elif kind == 'anar': anar(c, x, y, 1.0 * s, T)
    elif kind == 'apple': apple(c, x, y, .75 * s, T)
    elif kind == 'beet': beet(c, x, y, .7 * s, T)
    else: carrot(c, x, y, .75 * s, T)

def hairy(c, x, y, s, T, mood='happy', fall_k=0.0):
    gblob(c, x, y, s, T, mood, grey=0, seed=31)
    if fall_k > 0:
        for j in range(6):
            ph = (T * .45 + j / 6) % 1; px = x + (j - 3) * 50 * s; py = y - 120 * s + 300 * ph
            c.move_to(px, py); c.curve_to(px + 18, py + 25, px - 18, py + 50, px, py + 75)
            c.set_source_rgba(.18, .11, .07, .9 * fall_k * (1 - ph * .7)); c.set_line_width(8); c.stroke()

def roots(c, x, y, T, k=1.0):
    ink(c, 'F2C9A8', T, ellipse_pts(x, y, 260, 110, 40), 9031, 8, amp=.8)
    for j in range(7):
        px = x - 180 + j * 60; c.move_to(px, y - 20); c.curve_to(px + 10, y - 120, px - 10, y - 220, px + 6, y - 320 * (.6 + .4 * k))
        c.set_source_rgb(*INK); c.set_line_width(16); c.stroke()
        c.move_to(px, y - 20); c.curve_to(px + 10, y - 120, px - 10, y - 220, px + 6, y - 320 * (.6 + .4 * k))
        c.set_source_rgb(*h2('3B2414')[:3]); c.set_line_width(9); c.stroke()
        c.arc(px, y - 10, 13, 0, 6.29); c.set_source_rgb(*h2('F4E2A0')[:3]); c.fill()

def dots_flow(c, x0, y0, x1, y1, T, col=(.85, .1, .2), n=6, k=1.0):
    for j in range(n):
        ph = (T * .7 + j / n) % 1; c.arc(lerp(x0, x1, ph), lerp(y0, y1, ph), 11, 0, 6.29); c.set_source_rgba(col[0], col[1], col[2], .9 * k); c.fill()

# ---------- scenes
def scene_s1(fr, t, T):   # hook (0-3.7)
    fr[:] = bg(BGC['s1']); s, c = layer()
    hairy(c, 320, 1240, 1.25, T, 'happy')
    jglass(c, 780, 1200, 1.05, T, JUICE, 'happy')
    comp(fr, s); title(fr, 'बाल ग्रो करने हैं?', t + 2, 0, 108); title2(fr, 'तो ये जूस पियो!', t + 2, 3, 112)

def scene_s2(fr, t, T):   # lineup (0-6.1)
    fr[:] = bg(BGC['s2']); s, c = layer()
    xs = [180, 360, 540, 720, 900]; ts = [2.77, 3.44, 4.07, 4.74, 5.38]
    for i, (kd, nm) in enumerate(FRUITS):
        fruit(c, kd, xs[i], 1150 - (i % 2) * 60, back(clamp((t - ts[i]) / .3)), T, 9101 + i)
    comp(fr, s); title(fr, 'ट्रिपल ए बी सी जूस', t + .2, 0, 104)
    for i, (kd, nm) in enumerate(FRUITS):
        if t > ts[i]: pcard(fr, nm, xs[i], 1320 - (i % 2) * 60, t - ts[i], 42, 2 if i % 2 else 0, 0)

def scene_s3(fr, t, T):   # amla -> iron absorb (0-7.05)
    fr[:] = bg(BGC['s3']); s, c = layer()
    amla(c, 280, 1080, 1.1, T)
    if t > .9:
        k = clamp((t - .9) / .6); dots_flow(c, 380, 1080, 760, 1080, T, (.35, .35, .4), 5, k)
    if t > 4.77: roots(c, 760, 1290, T, clamp((t - 4.77) / 1.5)); dots_flow(c, 760, 1100, 760, 1250, T, (.35, .35, .4), 4, 1)
    comp(fr, s); title(fr, 'आंवला', t + .2, 0, 124)
    if t > .9: title2(fr, 'विटामिन सी', t - .9, 3, 116)
    if t > 2.3: pcard(fr, 'आयरन सोखने में मदद', 760, 1000, t - 2.3, 46, 0, 2)
    if t > 4.77: pcard(fr, 'जड़ों को आयरन चाहिए', CX, 800, t - 4.77, 48, 2, -2)

def scene_s4(fr, t, T):   # anar + beet -> blood (0-5.05)
    fr[:] = bg(BGC['s4']); s, c = layer()
    anar(c, 240, 1050, 1.2, T); beet(c, 520, 1060, .9, T)
    if t > 1.56: dots_flow(c, 380, 1150, 780, 1250, T, (.85, .1, .2), 7, 1)
    if t > 2.89: roots(c, 790, 1300, T, .8)
    comp(fr, s); title(fr, 'अनार + चुकंदर', t + .2, 0, 112)
    if t > 1.56: title2(fr, 'खून बढ़ाने वाले', t - 1.56, 3, 108)
    if t > 2.89: pcard(fr, 'जड़ों तक पोषण', CX, 800, t - 2.89, 52, 2, -2)

def scene_s5(fr, t, T):   # carrot (0-3.9)
    fr[:] = bg(BGC['s5']); s, c = layer()
    carrot(c, 300, 1150, 1.2, T)
    if t > 2.05: roots(c, 760, 1290, T, 1.0)
    comp(fr, s); title(fr, 'गाजर', t + .2, 0, 124)
    if t > 1.03: title2(fr, 'विटामिन ए', t - 1.03, 3, 116)
    if t > 2.05: pcard(fr, 'स्कैल्प हेल्दी', 760, 1000, t - 2.05, 50, 0, 2)

def scene_s6(fr, t, T):   # apple (0-3.5)
    fr[:] = bg(BGC['s6']); s, c = layer()
    apple(c, 320, 1180, 1.25, T); hairy(c, 780, 1240, 1.0, T, 'happy')
    comp(fr, s); title(fr, 'और सेब', t + .2, 0, 120)
    if t > 1.17: title2(fr, 'स्वाद के लिए', t - 1.17, 3, 112)
    if t > 2.22: pcard(fr, 'रोज़ पी सको', CX, 800, t - 2.22, 54, 2, -2)

def scene_s7(fr, t, T):   # recipe (0-9.1)
    fr[:] = bg(BGC['s7']); s, c = layer()
    fill = clamp((t - 1.0) / 2.2); spin = 1.0 if 2.9 < t < 4.6 else 0.0
    mixer(c, 330, 1170, .95, T, fill=fill, spin=spin)
    if t < 1.6:
        for i, (kd, nm) in enumerate(FRUITS): fruit(c, kd, 230 + i * 50, 830 + 200 * clamp((t - .2 * i) / 1.0), .45, T, 9101 + i)
    if t > 4.3: sieve(c, 780, 1080, .9, T); big_x(c, 830, 1080, 140, back(clamp((t - 4.3) / .3)))
    if t > 7.5: sugar_cube(c, 790, 1350, .9, T); big_x(c, 790, 1350, 110, back(clamp((t - 7.5) / .3)))
    comp(fr, s); title(fr, 'बनाने का तरीका', t + .2, 0, 112)
    if t > 1.87: title2(fr, 'थोड़ा-थोड़ा, पीसो', t - 1.87, 3, 104)
    if t > 5.46: pcard(fr, 'छानो मत: फ़ाइबर रहे', 760, 1210, t - 5.46, 42, 2, 2)

def scene_s8(fr, t, T):   # morning, 2-3 months (0-4.05)
    fr[:] = bg(BGC['s8']); s, c = layer()
    sun(c, 840, 900, 80, T)
    jglass(c, 330, 1200, 1.1, T, JUICE, 'happy')
    if t > 2.15: calendar(c, 790, 1220, .7 * back(clamp((t - 2.15) / .3)) + .01, T, '90')
    comp(fr, s); title(fr, 'सुबह खाली पेट', t + .2, 0, 112); title2(fr, '1 गिलास', t - .6, 3, 116)
    if t > 2.15: pcard(fr, '2-3 महीने लगातार', CX, 800, t - 2.15, 52, 2, -2)

def scene_s9(fr, t, T):   # truth (0-9.3)
    fr[:] = bg(BGC['s9']); s, c = layer()
    if t < 5.09:
        gblob(c, 330, 1240, 1.2, T, 'sad', grey=.2, seed=41)
        c.arc(330, 1080, 70, math.pi, 0); c.set_source_rgba(1, .9, .8, .9); c.fill()
        jglass(c, 790, 1200, .9, T, JUICE, 'squint'); big_x(c, 790, 1200, 150, back(clamp((t - 2.0) / .3)))
        comp(fr, s); title(fr, 'एक सच', t + .2, 0, 120)
        if t > 1.71: title2(fr, 'गंजापन जूस से नहीं', t - 1.71, 3, 100)
    else:
        u = t - 5.09
        hairy(c, 330, 1240, 1.2, T, 'happy', fall_k=1 - clamp((u - 1.0) / 2.0))
        jglass(c, 790, 1200, .9, T, JUICE, 'happy'); tick(c, 790, 980, 55, back(clamp((u - 2.1) / .3)))
        comp(fr, s); title(fr, 'कमी से झड़ते बाल?', u + .2, 0, 104)
        if u > 2.1: title2(fr, 'ये जूस सपोर्ट करेगा', u - 2.1, 3, 100)

def scene_s10(fr, t, T):   # outro
    fr[:] = bg(BGC['s10']); s, c = layer()
    hairy(c, 330, 1240, 1.15, T, 'happy'); jglass(c, 790, 1200, 1.0, T, JUICE, 'happy')
    comp(fr, s); title(fr, 'सेव करो', t + .2, 0, 124); title2(fr, 'और भेजो', t - .5, 3, 116)
