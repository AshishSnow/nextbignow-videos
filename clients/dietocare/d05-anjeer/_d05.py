
# ---------- d05 anjeer for constipation: fig is the hero character; gut character wakes up; dost only on the side
FIG = '7A3B5E'

def fig(c, x, y, s, T, mood='happy', swell=0.0, wet=0.0, seed=7101, cut=False):
    """teardrop fig with stem + face; swell 0..1 grows it rounder"""
    if s <= .01: return
    k = 1 + .25 * swell
    c.save(); c.translate(x, y); c.scale(s, s)
    P = [(0, -150)] + [((95 * k) * math.sin(a), 20 + (95 * k) * -math.cos(a) * -1) for a in [math.pi * (0.25 + i * 1.5 / 24) for i in range(25)]]
    P = [(0, -150 - 10 * swell)] + [((100 * k) * math.cos(a), 30 + (95 * k) * math.sin(a)) for a in [math.pi * (-0.2 + i * 1.4 / 24) for i in range(25)]]
    ink(c, FIG, T, P, seed, 8, amp=.9); _shade(c, wob_pts(P, T, .9, seed), 'B0608A', '3E1A2E')
    path(c, wob_pts(P, T, .9, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    if cut:
        ink(c, 'F3C9A0', T, ellipse_pts(0, 40, 60 * k, 70 * k, 24), seed + 1, 5, amp=.4)
        for j in range(14):
            a = j * 2.4; r = 15 + (j % 4) * 12
            c.arc(r * math.cos(a), 40 + r * 1.1 * math.sin(a), 4, 0, 6.29); c.set_source_rgb(.85, .45, .2); c.fill()
    c.move_to(0, -150 - 10 * swell); c.curve_to(10, -185, 25, -195, 30, -210); c.set_source_rgb(*h2('5A7A2A')[:3]); c.set_line_width(12); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    if wet > 0:
        for j in range(3):
            ph = (T * .8 + j / 3) % 1; c.arc(-60 + j * 60, -40 + 140 * ph, 8, 0, 6.29); c.set_source_rgba(.6, .85, 1, .9 * wet * (1 - ph)); c.fill()
    if not cut: face2(c, 0, 30, 1.0 + .1 * swell, mood, T)
    c.restore()

def cup(c, x, y, s, T, water=1.0, figs=0, swell=0.0, steam_k=0.0, seed=7121):
    c.save(); c.translate(x, y); c.scale(s, s)
    body = [(-130, -90), (130, -90), (105, 130), (-105, 130)]
    ink(c, 'EEF7FB', T, body, seed, 8, amp=.7)
    if water > 0:
        top = 125 - 200 * water
        ink(c, '9FD3F0', T, [(-125 + 25 * (1 - water), top), (125 - 25 * (1 - water), top), (103, 125), (-103, 125)], seed + 1, 0, amp=.6)
    c.restore()
    for j in range(figs):
        fig(c, x + (j - (figs - 1) / 2) * 90 * s, y + 40 * s, .42 * s, T, 'squint' if swell < .5 else 'happy', swell=swell, seed=7101 + j)
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-110, -70); c.line_to(-90, 110); c.set_source_rgba(1, 1, 1, .55); c.set_line_width(10); c.stroke()
    c.restore()
    if steam_k > 0: steam(c, x, y - 110 * s, T, 2)

def gut(c, x, y, s, T, awake=0.0, flow=0.0, seed=7141):
    """coiled intestine character: sleepy -> awake; flow dots move along"""
    c.save(); c.translate(x, y); c.scale(s, s)
    pts = []
    for i in range(80):
        u = i / 79; a = u * 5 * math.pi
        pts.append((150 * math.sin(a) * (1 - .25 * u), -150 + 300 * u + 25 * math.cos(a * 2)))
    path(c, pts, close=False); c.set_source_rgb(*INK); c.set_line_width(64); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    path(c, pts, close=False); c.set_source_rgb(*h2('F4A6B8')[:3]); c.set_line_width(48); c.stroke()
    if flow > 0:
        for j in range(5):
            u = (T * .25 + j / 5) % 1; px, py = pts[int(u * 79)]
            c.arc(px, py, 12, 0, 6.29); c.set_source_rgba(.55, .35, .2, .9 * flow); c.fill()
    face2(c, 0, -160, .9, 'happy' if awake > .5 else 'squint', T)
    c.restore()
    if awake < .5: zzz(c, x + 120 * s, y - 260 * s, T)

# ---------- scenes
def scene_s1(fr, t, T):   # cover (0-5.9)
    fr[:] = bg('fff'); s, c = layer()
    moon(c, 860, 830, 60, T)
    fig(c, 330, 1180, 1.25, T, 'happy', swell=.2, wet=.6)
    cup(c, 780, 1260, .9, T, water=.85, figs=2, swell=.3)
    comp(fr, s)
    title(fr, 'पेट साफ़ नहीं होता?', t + 2, 0, 104); title2(fr, 'रात को 2 अंजीर भिगो दो', t + 2, 3, 92)

def scene_s2(fr, t, T):   # fibre swells (0-6.8)
    fr[:] = bg('fff'); s, c = layer()
    sw = clamp((t - 1.0) / 2.5)
    fig(c, 330, 1180, 1.15, T, 'happy', swell=sw, cut=False)
    fig(c, 780, 1180, 1.0, T, 'happy', swell=sw, cut=True)
    for j in range(4):
        ph = (T * .7 + j / 4) % 1; c.arc(600 + 80 * ph, 900 + 200 * ph, 10, 0, 6.29); c.set_source_rgba(.4, .7, 1, .9 * (1 - ph)); c.fill()
    comp(fr, s); title(fr, 'अंजीर का फ़ाइबर', t + .2, 0, 104)
    if t > .87: title2(fr, 'पानी सोखकर फूलता है', t - .87, 3, 96)
    if t > 3.64: pcard(fr, 'पेट नरम, साफ़', CX, 790, t - 3.64, 54, 2, -2)

def scene_s3(fr, t, T):   # soaking (0-4.95)
    fr[:] = bg('fff'); s, c = layer()
    moon(c, 860, 830, 60, T)
    cup(c, CX, 1230, 1.25, T, water=.9, figs=2, swell=clamp(t / 3.0))
    comp(fr, s); title(fr, 'भिगोने से', t + .2, 0, 116); title2(fr, 'अंजीर नरम', t - .2, 3, 112)
    if t > 2.82: pcard(fr, 'पानी भी काम का', CX, 790, t - 2.82, 52, 2, 2)

def scene_s4(fr, t, T):   # warm water wakes gut (0-5.5)
    fr[:] = bg('fff'); s, c = layer()
    sun(c, 860, 840, 70, T)
    glass(c, 290, 1230, .9, T, 'happy', steam_k=1.0)
    gut(c, 720, 1200, .95, T, awake=clamp((t - 1.9) / .5), flow=clamp((t - 3.64) / .8))
    comp(fr, s); title(fr, 'सुबह गुनगुना पानी', t + .2, 0, 104)
    if t > 1.91: title2(fr, 'आँतें जागीं', t - 1.91, 3, 112)
    if t > 3.64: pcard(fr, 'पेट अपने आप चले', CX, 790, t - 3.64, 50, 2, -2)

def scene_s5(fr, t, T):   # method (0-7.85)
    fr[:] = bg('fff'); s, c = layer()
    if t < 4.55:
        moon(c, 860, 830, 60, T)
        figs_in = clamp((t - .9) / .8)
        cup(c, 560, 1250, 1.15, T, water=.85, figs=2 if figs_in > .5 else 0, swell=0)
        if figs_in <= .5:
            for j in range(2): fig(c, 470 + j * 180, 900 + 250 * figs_in * 2, .5, T, 'happy', seed=7101 + j)
        comp(fr, s); title(fr, 'तरीका', t + .2, 0, 120); title2(fr, 'रात को 2 अंजीर', t - .9, 3, 108)
        if t > 2.87: pcard(fr, '1 कप पानी में', CX, 790, t - 2.87, 50, 0, -2)
    else:
        u = t - 4.55
        sun(c, 860, 840, 70, T)
        dost(c, 300, 1450, .6, T, 'happy', arm='open')
        if u > 1.2: fig(c, 430, 1150 - 10 * abs(math.sin(T * 6)), .38, T, 'happy', swell=1.0)
        cup(c, 740, 1250, 1.0, T, water=.8 * (1 - clamp((u - 2.2) / 1.0)), figs=2 if u < 1.2 else 0, swell=1.0)
        comp(fr, s); title(fr, 'सुबह खाली पेट', u + .2, 0, 112); title2(fr, 'अंजीर चबाओ', u - .2, 3, 112)
        if u > 2.12: pcard(fr, 'वही पानी पी लो', CX, 790, u - 2.12, 50, 2, 2)

def scene_s6(fr, t, T):   # caution (0-5.4)
    fr[:] = bg('fff'); s, c = layer()
    fig(c, 330, 1180, 1.1, T, 'happy')
    fig(c, 780, 1180, 1.1, T, 'squint', seed=7111); big_x(c, 780, 1180, 150, back(clamp((t - 1.3) / .3)))
    comp(fr, s); title(fr, 'शुगर है?', t + .2, 0, 120)
    if t > 1.3: title2(fr, 'तो एक ही अंजीर', t - 1.3, 3, 108)
    if t > 3.4: pcard(fr, 'दिन भर पानी पूरा', CX, 790, t - 3.4, 52, 2, -2)

def scene_s7(fr, t, T):   # recap
    fr[:] = bg('fff'); s, c = layer()
    fig(c, 280, 1230, .9, T, 'happy', swell=.5)
    gut(c, 760, 1200, .85, T, awake=1.0, flow=1.0)
    comp(fr, s); title(fr, 'याद रखो', t + .2, 3, 120)
    for i, (txt, ts) in enumerate((('रात को 2 अंजीर', 1.33), ('सुबह खाली पेट', 2.91), ('पानी के साथ', 4.17))):
        if t > ts: pcard(fr, txt, CX, 700 + i * 100, t - ts, 48, 2 if i == 1 else 0, (-2, 2, -1)[i])
