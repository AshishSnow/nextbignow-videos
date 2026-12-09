
# ---------- 97 testosterone: T & E badges, aromatase scissors, phone, chair, shilajit resin
TOTAL = 78.6
BGC = dict(s1='2F80D1', s2='9C5BB8', s3='E0617A', s4='3A3F8F', s5='F0A23B', s6='2E9E6B', s7='5A3A2A', s8='7B4FC9', s9='145C45')

def badge(c, x, y, r, T, letter='T', col='2F80D1', mood='happy', seed=3801):
    if r <= 1: return
    P = ellipse_pts(x, y, r, r, 30); ink(c, col, T, P, seed, 7, amp=.6); _shade(c, wob_pts(P, T, .6, seed), 'FFFFFF', '222244')
    path(c, wob_pts(P, T, .6, seed)); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    c.select_font_face('DejaVu Sans', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(r * .8); e = c.text_extents(letter)
    c.move_to(x - e.width / 2 - e.x_bearing, y - r * .2 - e.height / 2 - e.y_bearing); c.set_source_rgb(1, 1, 1); c.show_text(letter)
    face2(c, x, y + r * .35, r / 220, mood, T)
def scissors(c, x, y, s, T, k=1.0, seed=3821):
    a = .35 * abs(math.sin(T * 6)) * k + .05
    c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    for sg in (-1, 1):
        c.save(); c.rotate(sg * a); ink(c, 'C9D3DC', T, [(0, -12), (150, -6), (150, 6), (0, 12)], seed + sg, 5, amp=.3)
        ink(c, 'E0453A', T, ellipse_pts(-45, sg * 28, 32, 22, 16), seed + 3 + sg, 6, amp=.4); c.restore()
    c.restore()
def phone(c, x, y, s, T, glow=1.0, seed=3841):
    if glow > 0:
        rg = cairo.RadialGradient(x, y, 20, x, y, 300 * s); rg.add_color_stop_rgba(0, .6, .8, 1, .55 * glow); rg.add_color_stop_rgba(1, .6, .8, 1, 0)
        c.arc(x, y, 300 * s, 0, 6.29); c.set_source(rg); c.fill()
    c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    ink(c, '222833', T, [(-70, -130), (70, -130), (70, 130), (-70, 130)], seed, 7, amp=.4)
    ink(c, '8FD0FF', T, [(-56, -110), (56, -110), (56, 105), (-56, 105)], seed + 1, 0, amp=.3); c.restore()
def chair(c, x, y, s, T, seed=3861):
    c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    ink(c, '8A5A2B', T, [(-130, -320), (-90, -320), (-90, 0), (-130, 0)], seed, 6, amp=.4)
    ink(c, 'A86E3A', T, [(-130, -20), (140, -20), (140, 20), (-130, 20)], seed + 1, 6, amp=.4)
    for xx in (-120, 120): ink(c, '8A5A2B', T, [(xx - 14, 20), (xx + 14, 20), (xx + 14, 200), (xx - 14, 200)], seed + 2 + xx, 5, amp=.3)
    c.restore()
def resin(c, x, y, s, T, seed=3881):
    P = [(x - 70 * s, y), (x - 40 * s, y - 55 * s), (x + 30 * s, y - 60 * s), (x + 75 * s, y - 10 * s), (x + 50 * s, y + 45 * s), (x - 30 * s, y + 50 * s)]
    ink(c, '1C1410', T, P, seed, 6, amp=1.0); _shade(c, wob_pts(P, T, 1.0, seed), '6B5345', '000000')
    path(c, wob_pts(P, T, 1.0, seed)); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    c.arc(x - 20 * s, y - 25 * s, 12 * s, 0, 6.29); c.set_source_rgba(1, 1, 1, .6); c.fill()
def pea(c, x, y, r, T, seed=3891):
    ink(c, '1C1410', T, ellipse_pts(x, y, r, r, 18), seed, 5, amp=.4); c.arc(x - r * .3, y - r * .3, r * .25, 0, 6.29); c.set_source_rgba(1, 1, 1, .6); c.fill()

# ---------- scenes
def scene_s1(fr, t, T):   # cover (0-3.4)
    fr[:] = bg(BGC['s1']); s, c = layer()
    blob(c, 330, 1170, 1.35, T, 'sad', scarf=False, seed=31)
    badge(c, 780, 1060, 120, T, 'T', '2F80D1', 'happy'); resin(c, 780, 1300, 1.3, T)
    for j in range(3): c.move_to(700 + j * 80, 900); c.line_to(720 + j * 80, 860); c.line_to(740 + j * 80, 900)
    c.set_source_rgb(1, 1, 1); c.set_line_width(8); c.stroke()
    comp(fr, s)
    title(fr, 'टेस्टोस्टेरोन बढ़ेगा', t + 2, 0, 108); title2(fr, 'दिन में बस 1 बार ये लो!', t + 2, 3, 100)

def scene_s2(fr, t, T):   # signs (0-10.85)
    fr[:] = bg(BGC['s2']); s, c = layer()
    mood = 'sad' if t < 2.97 else ('angry' if t < 4.89 else 'sad')
    blob(c, CX, 1180, 1.55, T, mood, scarf=False, seed=31)
    if t < 1.81: zzz(c, 680, 930, T)
    if t > 1.81:
        rg = cairo.RadialGradient(CX, 1250, 20, CX, 1250, 170); rg.add_color_stop_rgba(0, 1, .85, .3, .5); rg.add_color_stop_rgba(1, 1, .85, .3, 0); c.arc(CX, 1250, 170, 0, 6.29); c.set_source(rg); c.fill()
    if 2.97 < t < 4.89: steam(c, CX - 90, 930, T, 2); steam(c, CX + 90, 930, T, 2)
    if t > 8.19: badge(c, 850, 1080, 80 * back(clamp((t - 8.19) / .3)), T, 'T', '2F80D1', 'sad')
    comp(fr, s)
    for i, (txt, x, y, ts) in enumerate((('सुबह थकान', 260, 760, .1), ('पेट पर चर्बी', 800, 760, 1.81), ('चिड़चिड़ापन', 270, 880, 2.97), ('जोश गायब', 800, 880, 4.89))):
        if t > ts: pcard(fr, txt, x, y, t - ts, 50, 2 if i % 2 else 0, (-2, 2, 1, -1)[i])
    if t < 6.69: title(fr, 'ये इशारे दिखते हैं?', t + .2, 0, 106)
    else: title(fr, 'सिर्फ़ उम्र नहीं', t - 6.49, 0, 112); title2(fr, 'टेस्टोस्टेरोन कम', t - 8.0, 3, 110)

def scene_s3(fr, t, T):   # 4 habits intro + belly fat (0-9.65)
    fr[:] = bg(BGC['s3']); s, c = layer()
    if t < 2.93:
        for j in range(4): badge(c, 210 + j * 220, 1150, 85 * back(clamp((t - .3 - .3 * j) / .3)), T, str(j + 1), 'E0453A', 'angry', 3801 + j)
        comp(fr, s); title(fr, '4 आदतें', t + .2, 3, 130); title2(fr, 'जो इसे गिराती हैं', t - .2, 0, 110)
    else:
        u = t - 2.93
        blob(c, 260, 1200, 1.25, T, 'sad', scarf=False, seed=31)
        k = clamp((u - 2.2) / 2.0)
        badge(c, lerp(560, 860, k), 1120, 90, T, 'T' if k < .55 else 'E', '2F80D1' if k < .55 else 'E25C8A', 'happy' if k < .55 else 'squint', 3811)
        if u > 1.79: scissors(c, 690, 1000, 1.0, T, 1.0)
        comp(fr, s); title(fr, '1  पेट की चर्बी', u + .2, 0, 116)
        if u > 1.79: title2(fr, 'एंज़ाइम बनाती है', u - 1.79, 3, 108)
        if u > 4.12: pcard(fr, 'टेस्टोस्टेरोन से फ़ीमेल हॉर्मोन', CX, 1400 - 50, u - 4.12, 44, 2, -2)

def scene_s4(fr, t, T):   # sleep (0-5.9)
    fr[:] = bg(BGC['s4']); s, c = layer()
    moon(c, 860, 870, 70, T)
    blob(c, 420, 1200, 1.3, T, 'squint', scarf=False, seed=31); phone(c, 690, 1120, .9 * back(clamp((t - 1.77) / .3)) + .01, T, glow=clamp((t - 1.77) / .4))
    if t > 3.63: badge(c, 830, 1340, 70, T, 'T', '2F80D1', 'sad')
    comp(fr, s); title(fr, '2  कम नींद', t + .2, 0, 120)
    if t > 1.77: title2(fr, 'रात तक मोबाइल', t - 1.77, 3, 112)

def scene_s5(fr, t, T):   # ghee (0-8.65)
    fr[:] = bg(BGC['s5']); s, c = layer()
    jar(c, 330, 1180, 1.2, T, fill=.8)
    for j in range(3): almond(c, 720 + (j - 1) * 90, 1220 - (j % 2) * 40, .7, T, 'happy', seed=3900 + j)
    if t < 3.38: big_x(c, CX, 1180, 300, back(clamp((t - .87) / .3)))
    elif t > 6.08: tick(c, 330, 940, 60, back(clamp((t - 6.08) / .3)))
    comp(fr, s); title(fr, '3  घी, मेवे बंद?', t + .2, 0, 116)
    if t > 3.38: title2(fr, 'हॉर्मोन को चर्बी चाहिए', t - 3.38, 3, 100)
    if t > 6.08: pcard(fr, 'दिन में 1-2 चम्मच घी', CX, 1400 - 40, t - 6.08, 50, 2, -2)

def scene_s6(fr, t, T):   # sitting (0-4.9)
    fr[:] = bg(BGC['s6']); s, c = layer()
    if t < 2.36:
        chair(c, CX, 1200, 1.1, T); blob(c, CX + 20, 1150, 1.2, T, 'sad', scarf=False, seed=31)
        comp(fr, s); title(fr, '4  दिन भर बैठे', t + .2, 0, 116)
    else:
        u = t - 2.36
        blob(c, 380 + 120 * math.sin(u * 2), 1200 - 30 * hop(u, .4), 1.3, T, 'happy', scarf=False, seed=31)
        clock(c, 800, 1000, 100, T, back(clamp(u / .3)))
        comp(fr, s); title(fr, 'रोज़ 30 मिनट', u + .2, 0, 120); title2(fr, 'तेज़ वॉक या स्क्वैट', u - .2, 3, 106)

def scene_s7(fr, t, T):   # shilajit (0-13.95)
    fr[:] = bg(BGC['s7']); s, c = layer()
    if t < 4.42:
        resin(c, CX, 1150, 2.6 * back(clamp((t - 1.5) / .35)) + .01, T)
        if t > 2.97: pea(c, 820, 1330, 26 * back(clamp((t - 2.97) / .3)), T)
        comp(fr, s); title(fr, 'अब वो एक चीज़', t + .2, 0, 112)
        if t > 1.65: title2(fr, 'शुद्ध शिलाजीत', t - 1.65, 3, 120)
        if t > 2.97: pcard(fr, 'मटर के दाने जितना', 820, 1420 - 40, t - 2.97, 46, 2, 3)
    elif t < 9.79:
        u = t - 4.42
        moon(c, 860, 880, 70, T); glass(c, 420, 1180, 1.15, T, 'happy', steam_k=.6); pea(c, 680, 1260, 26, T)
        if u > 3.07: calendar(c, 790, 1150, .8 * back(clamp((u - 3.07) / .3)), T, '90')
        comp(fr, s); title(fr, 'रात को, गुनगुने दूध से', u + .2, 0, 100)
        if u > 3.07: title2(fr, '2-3 महीने लगातार', u - 3.07, 3, 106)
    else:
        u = t - 9.79
        resin(c, 330, 1180, 1.5, T); tick(c, 330, 980, 60, back(clamp((u - 1.4) / .3)))
        resin(c, 790, 1180, 1.5, T, seed=3895); big_x(c, 790, 1180, 120, back(clamp((u - 1.4) / .3)))
        comp(fr, s); title(fr, 'असर धीरे आता है', u + .2, 0, 112)
        if u > 1.47: pcard(fr, 'शोधित', 330, 1380 - 40, u - 1.47, 50, 2, -2); pcard(fr, 'कच्चा', 790, 1380 - 40, u - 1.47, 50, 0, 2)

def scene_s8(fr, t, T):   # safety (0-10.15)
    fr[:] = bg(BGC['s8']); s, c = layer()
    for j in range(3): pill(c, 220 + j * 320, 1150, .9 * back(clamp((t - 1.31 - .3 * j) / .3)) + .01, T, 'squint')
    if t > 4.59: kidney(c, 380, 1350 - 30, .8 * back(clamp((t - 4.59) / .3)), T, 'sad')
    if t > 5.95:
        for j in range(3): rbc(c, 700 + j * 70, 1330 - (j % 2) * 50, 50 * back(clamp((t - 5.95 - .15 * j) / .3)) + .01, T, 2321 + j)
    comp(fr, s); title(fr, 'बस एक बात', t + .2, 0, 120)
    if t > 1.31:
        for i, w in enumerate(('शुगर', 'बीपी', 'थायरॉइड')): pcard(fr, w, 220 + i * 320, 950, t - 1.31 - .3 * i, 50, 0, 0)
    if t > 7.95: title2(fr, 'तो अपने आप शुरू मत करो', t - 7.95, 3, 92)

def scene_s9(fr, t, T):   # recap
    fr[:] = bg(BGC['s9']); s, c = layer()
    blob(c, CX, 1280, 1.25, T, 'happy', scarf=False, seed=31); badge(c, 840, 1080, 80, T, 'T', '2F80D1', 'happy')
    comp(fr, s); title(fr, 'याद रखो', t + .2, 3, 124)
    for txt, x, y, ts, r_ in (('पेट कम', 270, 720, 1.19, -3), ('नींद पूरी', 770, 720, 2.07, 3), ('थोड़ा घी', 270, 830, 3.14, 2), ('रोज़ वॉक', 770, 830, 4.11, -2), ('शुद्ध शिलाजीत', CX, 940, 5.02, 0)):
        if t > ts: pcard(fr, txt, x, y, t - ts, 52, 2, r_)
