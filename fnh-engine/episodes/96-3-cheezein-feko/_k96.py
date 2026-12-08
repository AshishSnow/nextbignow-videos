
# ---------- 96 teen cheezein: dustbin, liver, factory, packets, swaps
TOTAL = 70.4
BGC = dict(s1='E25C8A', s2='9C5BB8', s3='2E9E6B', s4='E9893A', s5='17756B', s6='3A8FD1', s7='2E9E6B', s8='7B4FC9', s9='145C45')

def bin_(c, x, y, s, T, lid=0.0, seed=3601, mood='happy'):
    shadow(c, x, y + 170 * s, 130 * s); c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    B = [(-120, -120), (120, -120), (100, 170), (-100, 170)]; ink(c, '5D6D7E', T, B, seed, 8, amp=.6); _shade(c, wob_pts(B, T, .6, seed), '8899AA', '34404D')
    path(c, wob_pts(B, T, .6, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    for j in range(3): c.move_to(-60 + j * 60, -80); c.line_to(-50 + j * 50, 140)
    c.set_source_rgba(0, 0, 0, .25); c.set_line_width(6); c.stroke()
    c.save(); c.translate(-130, -125); c.rotate(-lid * 1.0); ink(c, '4A5866', T, [(0, -22), (260, -22), (260, 8), (0, 8)], seed + 1, 7, amp=.5); c.restore()
    face2(c, 0, 30, .75, mood, T); c.restore()
def liver(c, x, y, s, T, mood='happy', fat=0.0, seed=3621):
    c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    P = [(-200, -40), (-120, -110), (40, -120), (190, -90), (220, -40), (120, 40), (-20, 90), (-150, 60)]
    ink(c, 'A8433A', T, P, seed, 8, amp=.9); _shade(c, wob_pts(P, T, .9, seed), 'D06A5E', '6E241D')
    path(c, wob_pts(P, T, .9, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    for j in range(int(9 * fat)): ink(c, 'FFE38A', T, ellipse_pts(-140 + (j * 47) % 300, -70 + (j * 31) % 110, 18, 14, 14), seed + 5 + j, 3, amp=.5)
    face2(c, 0, -10, .8, mood, T); c.restore()
def factory(c, x, y, s, T, seed=3641):
    c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    ink(c, '8E8E9A', T, [(-200, -40), (-120, -110), (-120, -40), (-40, -110), (-40, -40), (40, -110), (40, -40), (200, -40), (200, 150), (-200, 150)], seed, 7, amp=.5)
    ink(c, '6B6B78', T, [(120, -230), (170, -230), (170, -40), (120, -40)], seed + 1, 6, amp=.4)
    for j in range(3): ink(c, 'FFD35A', T, [(-150 + j * 110, 30), (-100 + j * 110, 30), (-100 + j * 110, 80), (-150 + j * 110, 80)], seed + 2 + j, 4, amp=.3)
    c.restore()
    for j in range(4):
        ph = (T * .5 + j / 4) % 1; c.arc(x + 145 * s + 30 * ph * s, y - 260 * s - 150 * ph * s, (20 + 40 * ph) * s, 0, 6.29); c.set_source_rgba(.8, .8, .85, .8 * (1 - ph)); c.fill()
def smoke(c, x, y, T, k=1.0, col=(.3, .3, .3)):
    for j in range(5):
        ph = (T * .6 + j / 5) % 1; c.arc(x + 40 * math.sin(j * 2 + T) , y - 200 * ph, 20 + 40 * ph, 0, 6.29); c.set_source_rgba(col[0], col[1], col[2], .55 * k * (1 - ph)); c.fill()
def packet(c, x, y, s, T, kind='chips', mood='happy', seed=3661):
    c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    if kind == 'chips':
        P = [(-90, -140), (90, -140), (100, -110), (95, 120), (100, 150), (-100, 150), (-95, 120), (-100, -110)]; col = 'E8453C'
    elif kind == 'biscuit':
        P = [(-120, -60), (120, -60), (120, 60), (-120, 60)]; col = 'F2A23B'
    elif kind == 'noodles':
        P = [(-90, -110), (90, -110), (65, 130), (-65, 130)]; col = 'FFD23F'
    else:
        P = [(-70, -140), (70, -140), (70, 140), (-70, 140)]; col = '7BC86C'
    ink(c, col, T, P, seed, 8, amp=.6); _shade(c, wob_pts(P, T, .6, seed), 'FFFFFF', '444444')
    path(c, wob_pts(P, T, .6, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    if kind == 'juice': ink(c, 'FFFFFF', T, [(20, -140), (32, -140), (40, -200), (28, -200)], seed + 1, 4, amp=.3)
    if kind == 'noodles':
        for j in range(4): c.move_to(-60 + j * 40, -110); c.curve_to(-50 + j * 40, -150, -70 + j * 40, -160, -60 + j * 40, -190)
        c.set_source_rgb(1, .9, .5); c.set_line_width(7); c.stroke()
    face2(c, 0, 10, .6, mood, T); c.restore()
def label(c, x, y, s, T, n=8, k=1.0, seed=3681):
    c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    ink(c, 'FBF7EE', T, [(-170, -230), (170, -230), (170, 230), (-170, 230)], seed, 7, amp=.5)
    for j in range(int(n * k)):
        c.move_to(-130, -170 + j * 48); c.line_to(-130 + 200 + 60 * math.sin(j * 1.7), -170 + j * 48); c.set_source_rgba(.25, .25, .3, .8); c.set_line_width(12); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    c.restore()
def balls(c, x, y, s, T, col='FFF8E8', n=9, r=26, seed=3691):
    for j in range(n):
        xx = x + ((j * 53) % 100 / 100 - .5) * 180 * s; yy = y + ((j * 29) % 100 / 100 - .5) * 70 * s
        ink(c, col, T, ellipse_pts(xx, yy, r * s, r * .9 * s, 16), seed + j, 4, amp=.8)
def gud(c, x, y, s, T, seed=3701):
    ink(c, '9A5A1E', T, [(x - 70 * s, y - 50 * s), (x + 70 * s, y - 60 * s), (x + 75 * s, y + 50 * s), (x - 65 * s, y + 55 * s)], seed, 7, amp=1.2)

# ---------- scenes
def scene_s1(fr, t, T):   # cover (0-4.0)
    fr[:] = bg(BGC['s1']); s, c = layer()
    bin_(c, CX, 1230, 1.3, T, lid=.6, mood='happy')
    for j in range(4): sugar_cube(c, 360 + j * 40, 960 - (j % 2) * 30, .8, T, 1151 + j)
    oil_bottle(c, CX, 930, .8, T, tilt=.4); packet(c, 760, 960, .6, T, 'chips', 'sad')
    comp(fr, s)
    title(fr, 'कुछ भी खाओ, बस ये 3', t + 2, 0, 100); title2(fr, 'आज ही कचरे में फेंको!', t + 2, 3, 100)

def scene_s2(fr, t, T):   # sugar (0-11.9)
    fr[:] = bg(BGC['s2']); s, c = layer()
    if t < 6.21:
        for j in range(9): sugar_cube(c, 330 + (j % 3) * 210, 980 + (j // 3) * 150, 1.6 * back(clamp((t - .6 - .06 * j) / .3)) + .01, T, 1151 + j)
        comp(fr, s); title(fr, '1  सफ़ेद चीनी', t + .2, 0, 120)
        if t > 1.94: title2(fr, 'सिर्फ़ कैलोरी', t - 1.94, 3, 116)
        if t > 3.63:
            for i, w in enumerate(('विटामिन', 'मिनरल', 'फ़ाइबर')): pcard(fr, w + ' 0', 230 + i * 310, 760, t - 3.63 - .5 * i, 46, 2, (-2, 1, 2)[i])
    else:
        u = t - 6.21
        liver(c, CX, 1130, 1.6, T, 'sad' if u > 1.5 else 'happy', fat=clamp((u - .6) / 2.0))
        for j in range(3): sugar_cube(c, 300 + j * 240, 890 + 40 * math.sin(T * 3 + j), .7, T, 1160 + j)
        comp(fr, s); title(fr, 'लिवर में चर्बी', u + .2, 0, 120)
        if u > 2.97: title2(fr, 'और खाने का मन', u - 2.97, 3, 112)

def scene_s3(fr, t, T):   # swap sugar (0-3.55)
    fr[:] = bg(BGC['s3']); s, c = layer()
    apple(c, 330, 1180, 1.3 * back(clamp((t - .87) / .3)) + .01, T, 'happy'); gud(c, 760, 1200, 1.4 * back(clamp((t - 2.5) / .3)) + .01, T)
    comp(fr, s); title(fr, 'बदलो', t + .2, 3, 130)
    if t > .87: title2(fr, 'फल या थोड़ा गुड़', t - .87, 0, 108)

def scene_s4(fr, t, T):   # refined oil (0-9.85)
    fr[:] = bg(BGC['s4']); s, c = layer()
    if t < 5.8:
        factory(c, 380, 1200, 1.2 * back(clamp((t - 1.9) / .3)) + .01, T)
        oil_bottle(c, 820, 1180, 1.25, T)
        comp(fr, s); title(fr, '2  रिफ़ाइंड तेल', t + .2, 0, 116)
        if t > 2.06: title2(fr, 'तेज़ गर्मी + केमिकल', t - 2.06, 3, 104)
    else:
        u = t - 5.8
        pan(c, CX, 1130, 1.4, T, liquid='E8B84A', boil=1.0); smoke(c, CX, 960, T, clamp(u / .6))
        for j in range(3): flame(c, 420 + j * 120, 1330, .6, T, 3170 + j)
        comp(fr, s); title(fr, 'बार-बार गरम', u + .2, 0, 120)
        if u > 2.2: title2(fr, 'नुकसान वाले कंपाउंड', u - 2.2, 3, 100)

def scene_s5(fr, t, T):   # swap oil (0-8.2)
    fr[:] = bg(BGC['s5']); s, c = layer()
    if t < 6.02:
        oil_bottle(c, 330, 1180, 1.2 * back(clamp((t - .89) / .3)) + .01, T)
        if t > 3.81: jar(c, 780, 1180, 1.2 * back(clamp((t - 3.81) / .3)), T, fill=.8)
        comp(fr, s); title(fr, 'बदलो', t + .2, 3, 130)
        if t > .89: title2(fr, 'कच्ची घानी तेल', t - .89, 0, 108)
        if t > 3.81: pcard(fr, 'या देसी घी, थोड़ा', 780, 1400, t - 3.81, 46, 2, 2)
    else:
        u = t - 6.02
        pan(c, CX, 1200, 1.3, T, liquid='8A5A2B', boil=.3); big_x(c, CX, 1150, 200, back(clamp((u - .3) / .3)))
        comp(fr, s); title(fr, 'तला तेल दोबारा नहीं', u + .2, 0, 106)

def scene_s6(fr, t, T):   # packaged food (0-12.2)
    fr[:] = bg(BGC['s6']); s, c = layer()
    if t < 6.4:
        for j, (kd, ts) in enumerate((('biscuit', 2.19), ('chips', 2.96), ('noodles', 3.8), ('juice', 5.0))):
            packet(c, 200 + j * 227, 1150 + (j % 2) * 60, 1.2 * back(clamp((t - ts) / .3)) + .01, T, kd, 'happy', 3661 + j)
        comp(fr, s); title(fr, '3  पैकेट वाला खाना', t + .2, 0, 110)
    else:
        u = t - 6.4
        packet(c, CX, 1180, 1.6, T, 'chips', 'angry')
        comp(fr, s); title(fr, 'मैदा, चीनी, नमक', u + .2, 0, 112)
        if u > 1.5: pcard(fr, '+ प्रिज़र्वेटिव', CX, 620, u - 1.5, 54, 2, -2)
        if u > 4.17: title2(fr, 'ताकि खाते रहो', u - 4.17, 3, 112)

def scene_s7(fr, t, T):   # swap packaged (0-2.6)
    fr[:] = bg(BGC['s7']); s, c = layer()
    bowl(c, 250, 1240, 1.0 * back(clamp((t - .7) / .3)) + .01, T, 'F7EFD8'); balls(c, 250, 1190, 1.0, T, 'C9A25A', 9, 20) if t > .8 else None
    bowl(c, 540, 1240, 1.0 * back(clamp((t - 1.4) / .3)) + .01, T, 'F7EFD8'); balls(c, 540, 1180, 1.0, T, 'FFF8E8', 8, 28) if t > 1.5 else None
    apple(c, 830, 1190, .9 * back(clamp((t - 1.9) / .3)) + .01, T, 'happy')
    comp(fr, s); title(fr, 'बदलो', t + .2, 3, 130); title2(fr, 'भुना चना, मखाना, फल', t - .5, 0, 100)

def scene_s8(fr, t, T):   # label rule (0-6.45)
    fr[:] = bg(BGC['s8']); s, c = layer()
    label(c, 420, 1150, 1.15, T, 9, clamp((t - 1.9) / 1.8))
    if t > 4.0:
        c.move_to(250, 1080); c.line_to(600, 1080); c.set_source_rgb(.9, .2, .2); c.set_line_width(6); c.set_dash([16, 10]); c.stroke(); c.set_dash([])
    if t > 5.5: packet(c, 840, 1120, .8, T, 'chips', 'sad'); big_x(c, 840, 1120, 120, back(clamp((t - 5.5) / .3)))
    comp(fr, s); title(fr, 'बस एक नियम', t + .2, 0, 120)
    if t > 2.04: title2(fr, 'लिस्ट 5 से लंबी?', t - 2.04, 3, 110)
    if t > 5.5: pcard(fr, 'वापस रख दो', 840, 1320, t - 5.5, 50, 2, 3)

def scene_s9(fr, t, T):   # recap
    fr[:] = bg(BGC['s9']); s, c = layer()
    bin_(c, CX, 1230, 1.25, T, lid=.4 + .2 * math.sin(T * 3), mood='happy')
    comp(fr, s); title(fr, 'याद रखो', t + .2, 3, 124)
    for txt, y, ts, r_ in (('चीनी नहीं, गुड़ और फल', 740, 1.19, -2), ('रिफ़ाइंड नहीं, कच्ची घानी', 850, 3.38, 2), ('पैकेट नहीं, भुना चना', 960, 5.57, -1)):
        if t > ts: pcard(fr, txt, CX, y, t - ts, 52, 2, r_)
