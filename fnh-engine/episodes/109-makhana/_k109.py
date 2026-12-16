
# ---------- 109 makhana for leg pain: hero = makhana with a face; tired leg character; milk glass; almonds/walnut/flax
TOTAL = 52.0
BGC = dict(s1='2E5AAC', s2='E9893A', s3='3A8FD1', s4='17756B', s5='3A3F8F', s6='9C5BB8', s7='E0A32B', s8='2E9E6B')

def legguy(c, x, y, s, T, mood='sad', pain=1.0, seed=7401):
    """calf + foot with a face on the calf; zigzag aches"""
    if s <= .01: return
    leg(c, x, y, s, T, seed=seed, puff=.6)
    c.save(); c.translate(x, y); c.scale(s, s)
    face2(c, 0, -190, .9, mood, T, blink=((int(T * 8) + seed) % 37 == 0))
    if pain > 0:
        for j, (px, py) in enumerate(((-150, -200), (150, -120))):
            k = pain * (.7 + .3 * math.sin(T * 9 + j))
            c.move_to(px - 30 * k, py - 30); c.line_to(px - 10 * k, py - 10); c.line_to(px - 25 * k, py); c.line_to(px, py + 25)
            c.set_source_rgb(.9, .2, .15); c.set_line_width(8); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    c.restore()

def milkglass(c, x, y, s, T, mood='happy', n=0, soak=0.0, level=1.0, seed=7421):
    jglass(c, x, y, s, T, col='FAFAF2', mood=mood, seed=seed, level=level)
    for j in range(n):
        a = j * 2.1 + T * .3; mx = x + (55 * math.cos(a) * (1 - .3 * (j % 2))) * s; my = y + (-40 + 20 * (j % 3) + 6 * math.sin(T * 2 + j)) * s
        r = (22 + 8 * soak) * s
        ink(c, 'FBF6EA', T, ellipse_pts(mx, my, r, r * .9, 16), seed + 10 + j, 4, amp=.5)
        c.arc(mx - r * .3, my - r * .2, r * .22, 0, 6.29); c.set_source_rgba(.55, .32, .2, .5); c.fill()

def stairs(c, x, y, s, T, seed=7441):
    c.save(); c.translate(x, y); c.scale(s, s)
    for j in range(4):
        ink(c, 'D9C3A0', T, [(-200 + j * 100, -j * 80), (200, -j * 80), (200, -j * 80 + 80), (-200 + j * 100, -j * 80 + 80)], seed + j, 6, amp=.4)
    c.restore()

def bonek(c, x, y, s, T, k=1.0):
    if k > .01: bone(c, x, y, s * k, T)

def flax(c, x, y, s, T, mood='happy', seed=7461):
    seedguy(c, x, y, s, T, col='8A5A2B', mood=mood, seed=seed)

# ---------- scenes
def scene_s1(fr, t, T):   # hook (0-3.3)
    fr[:] = bg(BGC['s1']); s, c = layer()
    legguy(c, 300, 1250, .95, T, 'sad', pain=1.0)
    makhana(c, 720, 1170, 1.25, T, 'happy')
    milkglass(c, 900, 1290, .55, T, 'happy', n=3)
    comp(fr, s); title(fr, 'टांगों में दर्द?', t + 2, 0, 108); title2(fr, 'दूध में 10 मखाने भिगो दो!', t + 2, 3, 90)

def scene_s2(fr, t, T):   # symptoms (0-8.3)
    fr[:] = bg(BGC['s2']); s, c = layer()
    if t < 2.1:
        legguy(c, CX - 60, 1270, 1.1, T, 'sad', pain=1.0)
        comp(fr, s); title(fr, 'शाम तक', t + .2, 0, 120); title2(fr, 'पिंडलियाँ भारी?', t - .2, 3, 112)
    elif t < 4.6:
        u = t - 2.1
        stairs(c, CX, 1300, 1.1, T)
        knee(c, 640, 1060, .7, T, wear=.3, pain=1.0)
        comp(fr, s); title(fr, 'सीढ़ियाँ चढ़ते ही', u + .2, 0, 104); title2(fr, 'घुटने बोलते हैं', u - .2, 3, 112)
    else:
        u = t - 4.6
        bonek(c, 330, 1150, .8, T, back(clamp(u / .35)))
        legguy(c, 760, 1280, .8, T, 'sad', pain=.5)
        empty_plate = [(640, 1450), (880, 1450)]
        comp(fr, s); title(fr, 'हड्डियों-मसल्स को', u + .2, 0, 96); title2(fr, 'पूरा खाना नहीं', u - .6, 3, 112)

def scene_s3(fr, t, T):   # makhana reveal (0-2.7)
    fr[:] = bg(BGC['s3']); s, c = layer()
    makhana(c, CX, 1180, 1.6 * back(clamp(t / .4)) + .01, T, 'happy')
    sparkles(c, CX, 1150, T, 6, 300)
    comp(fr, s); title(fr, 'छुपा हीरो', t + .2, 0, 120); title2(fr, 'मखाना!', t - .5, 3, 130)

def scene_s4(fr, t, T):   # nutrients (0-9.6)
    fr[:] = bg(BGC['s4']); s, c = layer()
    makhana(c, 260, 1200, .8, T, 'happy')
    if t < 2.5:
        bonek(c, 720, 1180, .8, T, back(clamp((t - .3) / .35)))
        comp(fr, s); title(fr, 'कैल्शियम + फॉस्फोरस', t + .2, 0, 92); title2(fr, 'हड्डियों के लिए', t - .3, 3, 108)
    elif t < 6.3:
        u = t - 2.5
        legguy(c, 720, 1290, .75, T, 'sad' if u < 2.0 else 'happy', pain=1 - clamp((u - 2.0) / .8))
        comp(fr, s); title(fr, 'मैग्नीशियम', u + .2, 0, 116); title2(fr, 'मसल्स ढीली', u - .5, 3, 112)
        if u > 3.2: pcard(fr, 'ऐंठन कम', CX, 790, u - 3.2, 54, 2, -2)
    else:
        u = t - 6.3
        legguy(c, 720, 1290, .75, T, 'happy', pain=0)
        for j in range(3):
            ph = (T * .6 + j / 3) % 1; c.arc(620 + j * 90, 1150 - 140 * ph, 12, 0, 6.29); c.set_source_rgba(1, 1, 1, .9 * (1 - ph)); c.fill()
        comp(fr, s); title(fr, 'प्रोटीन', u + .2, 0, 120); title2(fr, 'थकी मसल्स की मरम्मत', u - .9, 3, 96)

def scene_s5(fr, t, T):   # method (0-8.6)
    fr[:] = bg(BGC['s5']); s, c = layer()
    if t < 5.1:
        moon(c, 870, 860, 60, T)
        drop = clamp((t - 2.0) / 1.2)
        milkglass(c, CX, 1230, 1.25, T, 'happy', n=int(8 * drop), soak=clamp((t - 3.5) / 1.5))
        if drop < 1:
            for j in range(3): makhana(c, 380 + j * 160, 960 + 220 * drop, .3, T, 'happy', seed=9801 + j)
        comp(fr, s); title(fr, 'रात को', t + .2, 0, 120); title2(fr, 'गुनगुने दूध में', t - .8, 3, 108)
        if t > 3.3: pcard(fr, '10-15 मखाने', CX, 790, t - 3.3, 56, 2, -2)
    else:
        u = t - 5.1
        sun(c, 870, 860, 70, T)
        makhana(c, 340, 1190, .7, T, 'happy')
        milkglass(c, 740, 1230, .95, T, 'happy', n=0, level=1 - clamp((u - 2.2) / 1.2))
        comp(fr, s); title(fr, 'सुबह खाली पेट', u + .2, 0, 110); title2(fr, 'चबाओ + दूध पी लो', u - .6, 3, 104)

def scene_s6(fr, t, T):   # boost (0-6.3)
    fr[:] = bg(BGC['s6']); s, c = layer()
    makhana(c, CX, 1290, .7, T, 'happy')
    if t > 1.4:
        for j in range(3): almond(c, 220 + j * 90, 1080 - (j % 2) * 30, .55 * back(clamp((t - 1.4 - .12 * j) / .3)) + .01, T, 'happy', seed=361 + j, rot=-.3 + .3 * j)
    if t > 2.3:
        for j in range(2): walnut(c, 780 + j * 110, 1070 + j * 40, .5 * back(clamp((t - 2.3 - .15 * j) / .3)) + .01, T, 'happy', seed=1901 + j)
    if t > 3.6: flax(c, 540, 1010, 1.0 * back(clamp((t - 3.6) / .3)) + .01, T, 'happy')
    comp(fr, s); title(fr, 'ताक़त बढ़ानी है?', t + .2, 0, 108)
    if t > 1.4: title2(fr, '3 बादाम, 2 अखरोट', t - 1.4, 3, 100)
    if t > 3.6: pcard(fr, '+ 1 चम्मच अलसी', CX, 790, t - 3.6, 52, 2, 2)

def scene_s7(fr, t, T):   # not magic + sun (0-8.2)
    fr[:] = bg(BGC['s7']); s, c = layer()
    if t < 2.8:
        clock(c, CX, 1150, 140, T, 1.0)
        comp(fr, s); title(fr, 'जादू नहीं', t + .2, 0, 124); title2(fr, 'हफ़्तों तक रोज़', t - 1.2, 3, 108)
    else:
        u = t - 2.8
        sun(c, 760, 1020, 110, T)
        legguy(c, 330, 1290, .8, T, 'happy', pain=0)
        comp(fr, s); title(fr, 'रोज़ 15 मिनट धूप', u + .2, 0, 104); title2(fr, 'विटामिन डी ज़रूरी', u - 1.1, 3, 104)
        if u > 2.8: pcard(fr, 'वरना कैल्शियम बेकार', CX, 790, u - 2.8, 50, 2, -2)

def scene_s8(fr, t, T):   # payoff
    fr[:] = bg(BGC['s8']); s, c = layer()
    legguy(c, 320, 1280, .9, T, 'happy', pain=0)
    makhana(c, 760, 1180, 1.0, T, 'happy'); sparkles(c, 760, 1150, T, 5, 220)
    comp(fr, s); title(fr, 'टांगों को रोज़ खाना दो', t + .2, 0, 96); title2(fr, 'शिकायत कम!', t - 2.1, 3, 120)
