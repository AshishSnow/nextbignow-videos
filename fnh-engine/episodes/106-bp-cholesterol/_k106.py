
# ---------- 106 BP + cholesterol: hero objects = garlic, arjun bark, methi seeds; villains = yellow cholesterol blobs
TOTAL = 65.9
BGC = dict(s1='6A3FB5', s2='3A3F8F', s3='8A5A2B', s4='2E9E6B', s5='E9893A', s6='B03A2E', s7='145C45')

def garlic(c, x, y, s, T, mood='happy', seed=9201, arms=0.0):
    if s <= .01: return
    c.save(); c.translate(x, y); c.scale(s, s)
    for sx in (-1, 0, 1):
        P = [(sx * 55, -120), (sx * 55 + 70, -20), (sx * 55 + 60, 90), (sx * 55, 120), (sx * 55 - 60, 90), (sx * 55 - 70, -20)]
        ink(c, 'FBF6EE' if sx == 0 else 'F1E7D8', T, P, seed + sx, 7, amp=.8); _shade(c, wob_pts(P, T, .8, seed + sx), 'FFFFFF', 'C9B89A')
        path(c, wob_pts(P, T, .8, seed + sx)); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    c.move_to(0, -120); c.curve_to(10, -170, -10, -190, 15, -230); c.set_source_rgb(*h2('C9B89A')[:3]); c.set_line_width(14); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    for j in range(5): c.move_to(-30 + j * 15, 120); c.line_to(-40 + j * 20, 150)
    c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    if arms > 0:
        for sx in (-1, 1):
            c.move_to(sx * 120, 10); c.line_to(sx * (150 + 20 * math.sin(T * 6)), -40 * arms); c.set_source_rgb(*INK); c.set_line_width(10); c.stroke()
            c.arc(sx * (150 + 20 * math.sin(T * 6)), -40 * arms, 16, 0, 6.29); c.set_source_rgb(*h2('FBF6EE')[:3]); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    face2(c, 0, 20, 1.0, mood, T); c.restore()

def bark(c, x, y, s, T, mood='happy', seed=9221):
    if s <= .01: return
    c.save(); c.translate(x, y); c.rotate(.08 * math.sin(T * 2)); c.scale(s, s)
    P = [(-80, -170), (70, -180), (90, -40), (75, 170), (-70, 175), (-90, 20)]
    ink(c, '8A5A2B', T, P, seed, 8, amp=1.4); _shade(c, wob_pts(P, T, 1.4, seed), 'B5814A', '5A3416')
    path(c, wob_pts(P, T, 1.4, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    for j in range(5):
        yy = -140 + j * 65; c.move_to(-60, yy); c.curve_to(-20, yy + 15, 20, yy - 10, 60, yy + 8)
    c.set_source_rgba(.25, .13, .05, .7); c.set_line_width(5); c.stroke()
    face2(c, 0, 10, 1.0, mood, T); c.restore()

def seedguy(c, x, y, s, T, col='D9A441', mood='happy', seed=9241):
    if s <= .01: return
    ink(c, col, T, ellipse_pts(x, y, 42 * s, 30 * s, 18), seed, 5, amp=.5)
    face2(c, x, y + 4 * s, .42 * s, mood, T)

def chol(c, x, y, s, T, mood='angry', seed=9261):
    if s <= .01: return
    P = ellipse_pts(x, y, 60 * s, 52 * s, 22)
    ink(c, 'F6D86B', T, P, seed, 6, amp=1.6); _shade(c, wob_pts(P, T, 1.6, seed), 'FFF0A8', 'C9A22E')
    path(c, wob_pts(P, T, 1.6, seed)); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    face2(c, x, y + 4 * s, .55 * s, mood, T)

def gauge(c, x, y, r, T, v=0.8):
    c.arc(x, y, r, math.pi, 2 * math.pi); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    for j, col in enumerate(((.3, .75, .35), (.98, .78, .2), (.9, .2, .2))):
        c.arc(x, y, r - 16, math.pi + j * math.pi / 3, math.pi + (j + 1) * math.pi / 3); c.set_source_rgb(*col); c.set_line_width(18); c.stroke()
    a = math.pi + math.pi * clamp(v + .03 * math.sin(T * 9)); c.move_to(x, y); c.line_to(x + (r - 30) * math.cos(a), y + (r - 30) * math.sin(a))
    c.set_source_rgb(*INK); c.set_line_width(9); c.stroke(); c.arc(x, y, 12, 0, 6.29); c.fill()

def pot(c, x, y, s, T, liquid='7A3E1A', boil=1.0, seed=9281):
    c.save(); c.translate(x, y); c.scale(s, s)
    ink(c, '5A6B7B', T, [(-150, -60), (150, -60), (125, 110), (-125, 110)], seed, 8, amp=.6)
    ink(c, liquid, T, ellipse_pts(0, -60, 145, 26, 30), seed + 1, 4, amp=.4)
    for sx in (-1, 1): c.move_to(sx * 150, -40); c.line_to(sx * 200, -55)
    c.set_source_rgb(*INK); c.set_line_width(12); c.stroke(); c.restore()
    if boil > 0:
        for j in range(4):
            ph = (T * 1.2 + j / 4) % 1; c.arc(x + (j - 1.5) * 60 * s, y - 60 * s - 20 * ph, 10 * s * (1 - ph) + 2, 0, 6.29); c.set_source_rgba(1, 1, 1, .6 * (1 - ph)); c.fill()
        steam(c, x, y - 120 * s, T, 2)

# ---------- scenes
def scene_s1(fr, t, T):   # hook (0-5.8)
    fr[:] = bg(BGC['s1']); s, c = layer()
    garlic(c, 320, 1180, 1.4, T, 'angry', arms=1.0)
    chol(c, 790, 1120, 2.4, T, 'angry'); gauge(c, 790, 1420, 95, T, .85)
    comp(fr, s); title(fr, 'बीपी + कोलेस्ट्रॉल?', t + 2, 0, 104); title2(fr, 'रसोई की 3 चीज़ें!', t + 2, 3, 108)

def scene_s2(fr, t, T):   # plaque -> narrow -> BP up (0-6.05)
    fr[:] = bg(BGC['s2']); s, c = layer()
    pl = clamp((t - 2.4) / 1.2); nr = clamp((t - 3.83) / .8)
    artery(c, 1120, T, plaque=pl, narrow=nr)
    if t > 2.4:
        for j in range(3): chol(c, 300 + j * 250, 1120 + (-1) ** j * (120 * (1 - .45 * nr) - 10), .55 * pl + .01, T, 'angry', 9261 + j)
    if t > 4.95: gauge(c, CX, 1450, 110, T, .5 + .4 * clamp((t - 4.95) / .6))
    comp(fr, s); title(fr, 'दोनों साथ आते हैं', t + .2, 0, 104)
    if t > 2.4: title2(fr, 'नसों में चर्बी', t - 2.4, 3, 112)
    if t > 3.83: pcard(fr, 'नली पतली, बीपी ऊपर', CX, 800, t - 3.83, 50, 2, -2)

def scene_s3(fr, t, T):   # arjun (0-10.45)
    fr[:] = bg(BGC['s3']); s, c = layer()
    if t < 5.58:
        bark(c, 300, 1150, 1.15, T, 'happy')
        if t > 2.5: pot(c, 760, 1260, .9, T, boil=clamp((t - 2.5) / .5))
        comp(fr, s); title(fr, '1  अर्जुन की छाल', t + .2, 0, 104)
        if t > 2.5: title2(fr, '1 चम्मच, उबालो', t - 2.5, 3, 108)
    else:
        u = t - 5.58
        jglass(c, 330, 1200, 1.0, T, '7A3E1A', 'happy')
        heart(c, 780, 1170, 1.05, T, 'happy'); bark(c, 900, 1350, .45, T, 'happy')
        comp(fr, s); title(fr, 'आधा रहे, छानकर पियो', u + .2, 0, 96)
        if u > 1.96: title2(fr, 'दिल का टॉनिक', u - 1.96, 3, 112)

def scene_s4(fr, t, T):   # churan (0-14.65)
    fr[:] = bg(BGC['s4']); s, c = layer()
    if t < 3.86:
        for i, (col, nm, x) in enumerate((('C9A76A', 'धनिया', 250), ('D9A441', 'मेथी', CX), ('8F7A55', 'अजवाइन', 830))):
            k = back(clamp((t - 1.1 - .6 * i) / .3))
            for j in range(4): seedguy(c, x + (j - 1.5) * 55, 1150 - (j % 2) * 45, 1.5 * k, T, col, 'happy', 9241 + i * 10 + j)
        comp(fr, s); title(fr, '2  चूर्ण', t + .2, 0, 120)
        for i, (nm, x) in enumerate((('धनिया', 250), ('मेथी', CX), ('अजवाइन', 830))):
            if t > 1.1 + .6 * i: pcard(fr, nm, x, 1300, t - 1.1 - .6 * i, 46, 2 if i == 1 else 0, 0)
    elif t < 11.77:
        u = t - 3.86
        if u < 3.9:
            k = clamp((u - .8) / 2.6)
            for j in range(3):
                cx_ = lerp(700, 900, k) - j * 90; chol(c, cx_, 1130 + j * 50, 1.1, T, 'sad', 9261 + j)
            for j in range(4): seedguy(c, lerp(420, 620, k) - j * 75, 1250 - (j % 2) * 30, 1.7, T, 'D9A441', 'angry', 9251 + j)
            comp(fr, s); title(fr, 'मेथी का फ़ाइबर', u + .2, 0, 108); title2(fr, 'कोलेस्ट्रॉल बाहर', u - .8, 3, 108)
        else:
            v = u - 3.9
            for j in range(5): seedguy(c, 330 + (j - 2) * 70, 1150 - (j % 2) * 50, 1.7, T, 'C9A76A', 'happy', 9241 + j)
            for j in range(4):
                ph = (T * .8 + j / 4) % 1; c.arc(650 + 250 * ph, 1100 + 120 * math.sin(ph * 3), 14, 0, 6.29); c.set_source_rgba(.5, .8, 1, 1 - ph); c.fill()
                c.rectangle(650 + 250 * ph + 20, 1180 + 100 * math.sin(ph * 3), 16, 16); c.set_source_rgba(1, 1, 1, 1 - ph); c.fill()
            comp(fr, s); title(fr, 'धनिया', v + .2, 0, 120); title2(fr, 'एक्स्ट्रा पानी, नमक बाहर', v - .2, 3, 96)
    else:
        u = t - 11.77
        glass(c, 330, 1200, .9, T, 'happy', steam_k=1.0)
        for j in range(5): seedguy(c, 760 + (j - 2) * 50, 1200 - (j % 2) * 40, 1.2, T, ('C9A76A', 'D9A441', '8F7A55')[j % 3], 'happy', 9271 + j)
        comp(fr, s); title(fr, 'खाने के बाद', u + .2, 0, 116); title2(fr, 'आधा चम्मच', u - .2, 3, 112)

def scene_s5(fr, t, T):   # garlic drink (0-14.1)
    fr[:] = bg(BGC['s5']); s, c = layer()
    if t < 3.95:
        garlic(c, CX, 1170, 1.45, T, 'happy', arms=1.0)
        for j in range(8):
            a = j * .785 + T; c.move_to(CX + 230 * math.cos(a), 1170 + 230 * math.sin(a)); c.line_to(CX + 280 * math.cos(a), 1170 + 280 * math.sin(a))
        c.set_source_rgba(1, .95, .5, .9); c.set_line_width(8); c.stroke()
        comp(fr, s); title(fr, '3  सबसे पावरफ़ुल', t + .2, 0, 104)
        if t > 2.76: title2(fr, 'लहसुन ड्रिंक', t - 2.76, 3, 116)
    elif t < 7.4:
        u = t - 3.95
        garlic(c, 330, 1180, 1.0, T, 'squint' if u < 1.5 else 'happy')
        clock(c, 790, 1100, 95, T, back(clamp((u - 1.5) / .3)))
        comp(fr, s); title(fr, '2-3 कली कूटो', u + .2, 0, 112)
        if u > 1.5: title2(fr, '10 मिनट छोड़ दो', u - 1.5, 3, 108)
    else:
        u = t - 7.4
        garlic(c, 230, 1130, .6, T, 'happy'); lemon(c, 430, 1150, .6, T); ginger(c, 630, 1150, .6, T)
        if u > 3.2: jar(c, 840, 1150, .55, T, fill=.7)
        if u > 5.3: jglass(c, CX, 1330 - 10, .55, T, 'F2E6B0', 'happy')
        comp(fr, s); title(fr, 'नींबू + अदरक + पानी', u + .2, 0, 100)
        if u > 3.2: title2(fr, 'छानकर 1 चम्मच शहद', u - 3.2, 3, 96)
        if u > 5.3: pcard(fr, 'सुबह खाली पेट', CX, 800, u - 5.3, 52, 2, -2)

def scene_s6(fr, t, T):   # caution (0-8.4)
    fr[:] = bg(BGC['s6']); s, c = layer()
    pill(c, 320, 1150, 1.0, T, 'happy'); garlic(c, 600, 1170, .8, T, 'happy'); bark(c, 830, 1160, .6, T, 'happy')
    if t > 6.5: seedguy(c, CX, 1420, 1.6 * back(clamp((t - 6.5) / .3)) + .01, T, 'D9A441', 'squint'); big_x(c, CX, 1420, 90, back(clamp((t - 6.6) / .3)))
    comp(fr, s); title(fr, 'दवा चल रही है?', t + .2, 0, 108)
    if t > 1.2: title2(fr, 'बंद मत करना', t - 1.2, 3, 112)
    if t > 4.9: pcard(fr, 'ये उसके साथ चलेंगे', CX, 800, t - 4.9, 50, 2, -2)
    if t > 6.5: pcard(fr, 'प्रेग्नेंसी में मेथी नहीं', CX, 910, t - 6.5, 44, 0, 2)

def scene_s7(fr, t, T):   # recap
    fr[:] = bg(BGC['s7']); s, c = layer()
    for i, (fn, ts) in enumerate(((lambda k: bark(c, 230, 1180, .8 * k + .01, T, 'happy'), 1.3), (lambda k: [seedguy(c, 540 + (j - 1) * 60, 1180 - (j % 2) * 30, 1.3 * k, T, 'D9A441', 'happy', 9291 + j) for j in range(3)], 1.99), (lambda k: garlic(c, 850, 1180, .8 * k + .01, T, 'happy', arms=1.0), 2.52))):
        if t > ts: fn(back(clamp((t - ts) / .3)))
    comp(fr, s); title(fr, 'याद रखो', t + .2, 3, 124)
    for i, (txt, x, ts) in enumerate((('अर्जुन', 230, 1.3), ('चूर्ण', 540, 1.99), ('लहसुन', 850, 2.52))):
        if t > ts: pcard(fr, txt, x, 1380 - 40, t - ts, 54, 2 if i == 1 else 0, (-2, 0, 2)[i])
