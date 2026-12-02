
# ---------- 89 rosemary-baal: rosemary sprig, essential-oil dropper, scalp root, girl
TOTAL = 70.9
BGC = dict(s1='2E9E6B', s2='9C5BB8', s3='5B6BD6', s4='F0A23B', s5='17756B', s6='E0617A', s7='145C45')

def sprig(c, x, y, s, T, rot=0.0, seed=2401):
    c.save(); c.translate(x, y); c.rotate(rot + .04 * math.sin(T * 2 + seed)); c.scale(max(s, 1e-3), max(s, 1e-3))
    ink(c, None, T, [(0, 180), (4, 60), (0, -60), (-6, -190)], seed, 7, close=False, amp=.6)
    for j in range(11):
        yy = 150 - j * 32; ln = 70 - j * 4
        for sd in (-1, 1):
            a = sd * (.9 - j * .03)
            P = [(0, yy), (sd * ln * .5, yy - 22), (sd * ln, yy - 38 - 6 * sd), (sd * ln * .55, yy - 10)]
            ink(c, '4E9F5A' if (j + (sd > 0)) % 2 else '6DBB6E', T, P, seed + 3 + j * 2 + (sd > 0), 4, amp=.4)
    for j in range(3): ink(c, 'B8A2E8', T, ellipse_pts(-10 + j * 12, -200 - j * 14, 12, 10, 12), seed + 40 + j, 3, amp=.3)
    c.restore()
def ess_bottle(c, x, y, s, T, mood='happy', seed=2451, drop=0.0):
    shadow(c, x, y + 150 * s, 80 * s); c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    B = [(-75, -60), (75, -60), (80, 140), (-80, 140)]
    ink(c, 'B8651E', T, B, seed, 8, amp=.7); _shade(c, wob_pts(B, T, .7, seed), 'E89A4E', '6E3A0E')
    path(c, wob_pts(B, T, .7, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    ink(c, '2B2B2B', T, [(-40, -110), (40, -110), (40, -60), (-40, -60)], seed + 1, 6, amp=.5)
    ink(c, 'FFFFFF', T, ellipse_pts(0, -150, 34, 44, 20), seed + 2, 6, amp=.5)
    ink(c, 'FBF3DC', T, [(-55, -20), (55, -20), (55, 90), (-55, 90)], seed + 3, 5, amp=.5)
    c.save(); c.translate(0, 35); c.scale(.28, .28); sprig(c, 0, 0, 1, T, 0, seed + 5); c.restore()
    c.restore()
    if drop > 0:
        ph = drop % 1; dy = y - 150 * s + 260 * s * ph
        ink(c, 'F2C14E', T, [(x, dy - 20 * s), (x + 12 * s, dy), (x, dy + 14 * s), (x - 12 * s, dy)], seed + 9, 3, amp=.3)
def blood_dots(c, x, y, T, k=1.0, n=6, w=220):
    for j in range(n):
        ph = (T * .9 + j / n) % 1
        rbc(c, x - w / 2 + (j * 47) % w, y + 220 - 200 * ph, 16 * k, T, 2501 + 2 * j)

# ---------- scenes
def scene_s1(fr, t, T):   # cover (0-4.92)
    fr[:] = bg(BGC['s1']); s, c = layer()
    girl(c, 360, 1110, 1.0, T, 'happy', L=.6, shine=.8)
    ess_bottle(c, 800, 1150, 1.1, T)
    sprig(c, 900, 1330, .6, T, .4)
    comp(fr, s)
    title(fr, 'नए बाल उगाने का', t + 2, 0, 108); title2(fr, 'सबसे असरदार तरीका', t + 2, 3, 104)
    pcard(fr, '1 महीने में फ़र्क दिखेगा', 540, 810, t + 2, 64, 2, -2)

def scene_s2(fr, t, T):   # hair fall + rosemary intro (0-11.35)
    fr[:] = bg(BGC['s2']); s, c = layer()
    if t < 4.46:
        girl(c, 540, 1100, 1.15, T, 'sad', L=.7)
        falling_hair(c, 540, 1150, T, 1.0, 5, 340, 260)
        if t > 2.51: hair_pile(c, 540, 1420, T, 16)
        comp(fr, s); title(fr, 'तकिए पर बाल', t + .2, 0, 116)
        title2(fr, 'कंघी में बाल' if t < 2.51 else 'माँग चौड़ी', (t - 1.2) if t < 2.51 else (t - 2.51), 3, 112)
    else:
        u = t - 4.46
        skin_root(c, 300, 1150, .75, T, 'happy' if u > 1.5 else 'sad', thick=.5 + .5 * ease(clamp((u - 1.5) / 2)))
        ess_bottle(c, 790, 1130, 1.1 * back(clamp(u / .35)), T)
        sprig(c, 900, 1360, .5, T, .4)
        comp(fr, s); title(fr, 'जड़ों को दोबारा जगाए', u + .2, 0, 104)
        if u > 4.24: title2(fr, 'रोज़मेरी = गुल मेहंदी', u - 4.24, 3, 104)

def scene_s3(fr, t, T):   # 3 actions (0-14.16)
    fr[:] = bg(BGC['s3']); s, c = layer()
    if t < 1.6:
        ess_bottle(c, 540, 1130, 1.3, T)
        comp(fr, s); title(fr, 'ये 3 काम करता है', t + .2, 3, 112); return
    if t < 6.4:
        u = t - 1.6
        skin_root(c, 540, 1000, 1.0, T, 'happy' if u > 1.2 else 'sad')
        blood_dots(c, 540, 1000, T, ease(clamp(u / .6)))
        comp(fr, s); title(fr, '1  खून का बहाव', u + .2, 0, 116)
        if u > 2.2: title2(fr, 'जड़ों को खाना', u - 2.2, 3, 112)
    elif t < 10.95:
        u = t - 6.4; th = .45 + .55 * ease(clamp((u - 1.6) / 1.5))
        skin_root(c, 540, 1000, 1.0, T, 'sad' if u < 1.6 else 'happy', thick=th)
        if u < 1.6:
            for j in range(3):
                a = T * 2 + j * 2.1; bacteria(c, 540 + 230 * math.cos(a), 1120 + 90 * math.sin(a), .5, T, 2551 + j, 'angry', col='C48BE8')
        comp(fr, s); title(fr, '2  हार्मोन का असर कम', u + .2, 0, 100)
        if u > 1.66: title2(fr, 'जड़ें नहीं सिकुड़तीं', u - 1.66, 3, 104)
    else:
        u = t - 10.95; calm = ease(clamp((u - .5) / 1.2))
        if calm < 1:
            rg = cairo.RadialGradient(540, 1100, 30, 540, 1100, 320); rg.add_color_stop_rgba(0, 1, .35, .35, .5 * (1 - calm)); rg.add_color_stop_rgba(1, 1, .35, .35, 0)
            c.arc(540, 1100, 320, 0, 6.28); c.set_source(rg); c.fill()
        skin_root(c, 540, 1000, 1.0, T, 'happy' if calm > .5 else 'sad', shine=calm)
        comp(fr, s); title(fr, '3  सूजन कम', u + .2, 0, 120); title2(fr, 'सिर की त्वचा शांत', u - .3, 3, 108)

def scene_s4(fr, t, T):   # right oil (0-6.26)
    fr[:] = bg(BGC['s4']); s, c = layer()
    ess_bottle(c, 300, 1150, 1.15 * back(clamp(t / .35)), T)
    tick(c, 300, 900, 50, back(clamp((t - 1.6) / .3)))
    if t > 3.4:
        oil_bottle(c, 790, 1150, 1.0 * back(clamp((t - 3.4) / .35)), T)
        big_x(c, 790, 1150, 140, back(clamp((t - 3.9) / .3)))
    comp(fr, s); title(fr, 'सही तेल लो', t + .2, 0, 120)
    if t > 1.5: title2(fr, 'एसेंशियल ऑयल', t - 1.5, 3, 112)
    if t > 1.7: pcard(fr, 'असली', 300, 1380 - 30, t - 1.7, 50, 2, -3)
    if t > 3.9: pcard(fr, 'सिर्फ़ नाम वाला', 790, 1380 - 30, t - 3.9, 44, 0, 3)

def scene_s5(fr, t, T):   # method (0-12.98)
    fr[:] = bg(BGC['s5']); s, c = layer()
    if t < 5.5:
        ess_bottle(c, 330, 1000, .9, T, drop=(t * 1.2) if t > .9 else 0)
        bowl(c, 330, 1300, .9, T, 'F7EFD8')
        if t > 2.51: oil_bottle(c, 790, 1150, .95 * back(clamp((t - 2.51) / .35)), T, tilt=-.4 * ease(clamp((t - 3.0) / .4)))
        comp(fr, s); title(fr, '3 से 5 बूँद', t + .2, 0, 120)
        if t > 2.51: title2(fr, '1 चम्मच नारियल तेल', t - 2.51, 3, 104)
    elif t < 8.2:
        u = t - 5.5
        skin_root(c, 540, 1050, .9, T, 'wow')
        ess_bottle(c, 540, 820, .6, T, drop=u * 1.2)
        big_x(c, 540, 1050, 160, back(clamp((u - .5) / .3)))
        comp(fr, s); title(fr, 'सीधा कभी नहीं', u + .2, 0, 120); title2(fr, 'जलन होगी', u - .2, 3, 116)
    else:
        u = t - 8.2
        girl(c, 540, 1130, 1.1, T, 'squint', L=.6, oil=.5)
        for side in (-1, 1):
            a = T * 7 * side; hand(c, 540 + side * 110 + 14 * math.cos(a), 935 + 10 * math.sin(a), .85, T, side * .35, 2560 + side)
        if u > 2.6: moon(c, 880, 860, 60, T)
        comp(fr, s); title(fr, 'जड़ों में हल्की मालिश', u + .2, 0, 104)
        if u > 2.6: title2(fr, 'रात भर, सुबह धो लो', u - 2.6, 3, 104)

def scene_s6(fr, t, T):   # frequency, timeline, not kids (0-9.06)
    fr[:] = bg(BGC['s6']); s, c = layer()
    if t < 1.45:
        for j in range(7):
            lit = j in (0, 2, 4); k = back(clamp((t - .1 - .06 * j) / .3))
            ink(c, '2E9E6B' if lit else 'FBF7EE', T, ellipse_pts(180 + j * 120, 1130, 46 * k + .01, 46 * k + .01, 24), 2570 + j, 6, amp=.6)
        comp(fr, s); title(fr, 'हफ़्ते में', t + .2, 0, 120); title2(fr, '3 बार', t, 3, 124)
    elif t < 6.88:
        u = t - 1.45; g = ease(clamp(u / 4.5))
        skin_root(c, 540, 1000, 1.0, T, 'happy', thick=.5 + .5 * g, shine=g)
        calendar(c, 880, 880, .6, T, 1 if u < 2.2 else 6)
        comp(fr, s); title(fr, 'फ़र्क 1 महीने में', u + .2, 0, 112)
        if u > 2.2: title2(fr, 'पूरा असर 3-6 महीने', u - 2.2, 3, 104)
    else:
        u = t - 6.88
        blob(c, 330, 1180, .8 * back(clamp(u / .35)), T, 'happy', scarf=False, baby=True)
        ess_bottle(c, 780, 1150, .9, T); big_x(c, 780, 1150, 130, back(clamp((u - .3) / .3)))
        comp(fr, s); title(fr, 'बच्चों पर नहीं', u + .2, 0, 116); title2(fr, 'प्रेग्नेंसी में नहीं', u - .3, 3, 108)

def scene_s7(fr, t, T):   # recap
    fr[:] = bg(BGC['s7']); s, c = layer()
    girl(c, 540, 1240, .9, T, 'happy', L=.6, shine=1.0)
    sprig(c, 160, 1360, .5, T, -.3); sprig(c, 920, 1360, .5, T, .3)
    comp(fr, s); title(fr, 'याद रखो', t + .2, 3, 120)
    for j, (txt, x, y, ts, r_) in enumerate((('एसेंशियल ऑयल', 300, 760, 1.32, -3), ('नारियल तेल में मिलाकर', 760, 780, 2.25, 3), ('जड़ों में', 290, 890, 4.15, 2), ('हफ़्ते में 3 बार', 780, 900, 5.05, -2), ('6 महीने सब्र', 540, 1010, 6.45, 2))):
        if t > ts: pcard(fr, txt, x, y, t - ts, 50, 2, r_)
    if t > 8.18: title2(fr, 'माँग चौड़ी? ये भेजो', t - 8.18, 0, 104)
