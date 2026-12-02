
# ---------- 87 kidney-ishare: kidney char, bed/toilet trips, puffy face, ankle press, foam jar, bone/blood, itch, test tube
TOTAL = 67.7
BGC = dict(s1='8E44AD', s2='5B6BD6', s3='2B3A7A', s4='E0617A', s5='F0A23B', s6='17756B', s7='9C5BB8', s8='2E9E6B', s9='145C45')

def kidney(c, x, y, s, T, mood='happy', seed=2201, dmg=0.0, rot=0.0, hop_=0.0):
    y -= 40 * hop_ * s; shadow(c, x, y + 150 * s, 90 * s)
    c.save(); c.translate(x, y); c.rotate(rot + math.pi / 2); c.scale(max(s, 1e-3), max(s, 1e-3))
    P = kidney_pts(140, 92)
    ink(c, 'D0607A', T, P, seed, 8, amp=1.0); _shade(c, wob_pts(P, T, 1.0, seed), 'F29AAD', '8A2A40')
    if dmg > 0:
        c.save(); path(c, wob_pts(P, T, 1.0, seed)); c.clip(); c.rectangle(-160, 100 - 220 * dmg, 320, 300); c.set_source_rgba(.45, .42, .45, .75); c.fill(); c.restore()
    path(c, wob_pts(P, T, 1.0, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    c.restore()
    c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3)); face2(c, 0, -10, .9, mood, T, blink=((int(T * 8) + seed) % 37 == 0)); c.restore()
def puffy_face(c, x, y, s, T, puff=1.0, mood='sad', seed=2231):
    c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    P = ellipse_pts(0, 0, 175 + 15 * puff, 190, 50)
    ink(c, 'F4C9A0', T, P, seed, 8, amp=1.0); _shade(c, wob_pts(P, T, 1.0, seed), 'FFE3C4', 'C9906A')
    path(c, wob_pts(P, T, 1.0, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    ink(c, '3B2216', T, [(-170, -60), (-150, -150), (-60, -195), (60, -195), (150, -150), (170, -60), (110, -120), (0, -140), (-110, -120)], seed + 1, 6, amp=.8)
    face2(c, 0, 0, 1.6, mood, T)
    if puff > 0:
        for sx in (-1, 1):
            path(c, ellipse_pts(sx * 50, 78, 46 * puff + .01, 18 * puff + .01, 20)); c.set_source_rgba(.85, .55, .45, .55); c.fill()
    c.restore()
def bed(c, x, y, s, T, sleeper=True):
    ink(c, '8E6BBF', T, [(x - 300 * s, y - 40 * s), (x + 300 * s, y - 40 * s), (x + 300 * s, y + 60 * s), (x - 300 * s, y + 60 * s)], 2241, 7, amp=.8)
    ink(c, 'FFFFFF', T, ellipse_pts(x - 220 * s, y - 70 * s, 70 * s, 34 * s, 20), 2242, 5, amp=.6)
    ink(c, '5B8DEF', T, [(x - 140 * s, y - 80 * s), (x + 290 * s, y - 80 * s), (x + 290 * s, y - 30 * s), (x - 140 * s, y - 30 * s)], 2243, 6, amp=.8)
def toilet(c, x, y, s, T, seed=2251):
    c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    ink(c, 'FFFFFF', T, [(-60, -260), (60, -260), (60, -90), (-60, -90)], seed, 7, amp=.6)
    ink(c, 'FFFFFF', T, ellipse_pts(0, -60, 130, 40, 30), seed + 1, 7, amp=.6)
    ink(c, 'FFFFFF', T, [(-110, -60), (110, -60), (60, 120), (-60, 120)], seed + 2, 7, amp=.6); c.restore()
def leg(c, x, y, s, T, dent=0.0, thumb=0.0, seed=2261, puff=1.0):
    c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    P = [(-80 - 10 * puff, -320), (80 + 10 * puff, -320), (75 + 18 * puff, -60), (70, 40), (260, 70), (270, 140), (-70, 140), (-80, 40), (-85 - 18 * puff, -60)]
    ink(c, 'F4C9A0', T, P, seed, 8, amp=.9); _shade(c, wob_pts(P, T, .9, seed), 'FFE3C4', 'C9906A')
    path(c, wob_pts(P, T, .9, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    if dent > 0: ink(c, 'D9A57A', T, ellipse_pts(20, -70, 34 * dent + .01, 22 * dent + .01, 20), seed + 1, 4, amp=.4)
    c.restore()
    if thumb > 0: hand(c, x + 130 * s, y - 110 * s - 30 * (1 - thumb) * s, .8 * s, T, -1.4, seed + 5)
def foam_jar(c, x, y, s, T, foam=1.0, seed=2281):
    masala_glass(c, x, y, s, T, 'wow', fill=.7, col='F2D45A', steam_k=0, seed=seed)
    for j in range(int(14 * foam)):
        bx = x + (-85 + (j * 37) % 170) * s; by = y + (-80 - 22 * ((j * 7) % 4)) * s
        ink(c, 'FFFFFF', T, ellipse_pts(bx, by, (18 + (j % 3) * 6) * s, (18 + (j % 3) * 6) * s, 16), seed + 10 + j, 3, amp=.4)
def bone(c, x, y, s, T, seed=2301):
    c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    ink(c, 'FBF3DC', T, [(-150, -26), (150, -26), (150, 26), (-150, 26)], seed, 7, amp=.6)
    for sx in (-1, 1):
        for sy in (-1, 1): ink(c, 'FBF3DC', T, ellipse_pts(sx * 160, sy * 30, 40, 40, 20), seed + 3 + sx + sy, 7, amp=.5)
    face2(c, 0, 4, .55, 'happy', T); c.restore()
def rbc(c, x, y, r, T, seed=2321):
    ink(c, 'E25C6A', T, ellipse_pts(x, y, r, r * .8, 18), seed, 4, amp=.4); ink(c, 'B83246', T, ellipse_pts(x, y, r * .45, r * .35, 14), seed + 1, 0, amp=.2)
def test_tube(c, x, y, s, T, col='B83246', seed=2341):
    c.save(); c.translate(x, y); c.rotate(.15); c.scale(max(s, 1e-3), max(s, 1e-3))
    ink(c, col, T, [(-38, -40), (38, -40), (38, 160), (0, 200), (-38, 160)], seed, 0, amp=.4)
    ink(c, None, T, [(-42, -200), (-42, 160), (0, 205), (42, 160), (42, -200)], seed + 1, 8, close=False, amp=.5)
    ink(c, '5B8DEF', T, [(-55, -230), (55, -230), (55, -195), (-55, -195)], seed + 2, 6, amp=.5); c.restore()
def scratch(c, x, y, T, k=1.0):
    for j in range(3):
        ph = (T * 3 + j / 3) % 1
        c.move_to(x - 40 + j * 30, y - 30 + 30 * ph); c.line_to(x - 10 + j * 30, y + 10 + 30 * ph)
    c.set_source_rgba(1, 1, 1, .9 * k); c.set_line_width(6); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()

# ---------- scenes
def scene_s1(fr, t, T):   # hook / cover (0-9.29)
    fr[:] = bg(BGC['s1']); s, c = layer()
    if t < 2.78:
        moon(c, 860, 860, 70, T)
        kidney(c, 430, 1100, 1.35, T, 'sad', dmg=.5, rot=-.15)
        toilet(c, 850, 1260, .6, T)
        blob(c, lerp(330, 640, (t * .5) % 1), 1340, .5, T, 'sad', scarf=False)
        comp(fr, s); title(fr, 'किडनी के', t + 2, 0, 116); title2(fr, '5 चुपचाप इशारे', t + 2, 3, 112)
    elif t < 7.46:
        u = t - 2.78
        puffy_face(c, 540, 1130, 1.05, T, 1.0, 'sad')
        comp(fr, s); title(fr, 'सुबह आँखों के नीचे', u + .2, 0, 104); title2(fr, 'सूजन?', u, 3, 120)
        if u > 1.9: pcard(fr, 'उम्र या नींद मत समझो', 540, 1400 - 40, u - 1.9, 46, 0, -2)
    else:
        u = t - 7.46
        kidney(c, 540, 1130, 1.4 * back(clamp(u / .35)), T, 'wow', dmg=.4)
        comp(fr, s); title(fr, 'ये किडनी के', u + .2, 0, 116); title2(fr, 'इशारे हैं', u, 3, 120)

def scene_s2(fr, t, T):   # silent half damage (0-5.71)
    fr[:] = bg(BGC['s2']); s, c = layer()
    kidney(c, 540, 1120, 1.5, T, 'happy' if t < 1.6 else 'squint', dmg=.5 * ease(clamp((t - .4) / 1.6)))
    if t > 3.22:
        for j in range(5): tick(c, 200 + j * 170, 1400 - 60, 30, back(clamp((t - 3.3 - .15 * j) / .3)))
    comp(fr, s); title(fr, 'आधी ख़राब होकर भी', t + .2, 0, 104); title2(fr, 'दर्द नहीं', t - .2, 3, 120)

def scene_s3(fr, t, T):   # 1 night urination (0-7.1)
    fr[:] = bg(BGC['s3']); s, c = layer()
    moon(c, 860, 860, 70, T)
    for j in range(5): star(c, 160 + j * 150, 830 + (j % 2) * 70, 10, 'FFF1B0')
    bed(c, 330, 1200, .85, T)
    if t < 2.83:
        blob(c, 300, 1110, .6, T, 'squint', scarf=False); zzz(c, 400, 1000, T)
    else:
        ph = ((t - 2.83) * .6) % 1; bx = lerp(330, 800, math.sin(ph * math.pi))
        blob(c, bx, 1280, .55, T, 'sad', scarf=False)
    toilet(c, 860, 1240, .7, T)
    clock(c, 540, 930, 70, T, 1.0)
    comp(fr, s); title(fr, '1  रात में', t + .2, 0, 120); title2(fr, 'बार-बार पेशाब', t, 3, 110)

def scene_s4(fr, t, T):   # 2 puffiness + ankle test (0-8.66)
    fr[:] = bg(BGC['s4']); s, c = layer()
    if t < 4.53:
        if t < 3.07: puffy_face(c, 540, 1120, 1.0, T, 1.0, 'sad')
        else: leg(c, 480, 1260, 1.0, T, puff=1.0)
        comp(fr, s); title(fr, '2  सूजन', t + .2, 0, 124)
        title2(fr, 'सुबह आँखों के नीचे' if t < 3.07 else 'शाम को पैरों में', t if t < 3.07 else (t - 3.07), 3, 104)
    else:
        u = t - 4.53; press = clamp((u - .3) / .6) * (1 - clamp((u - 1.5) / .3))
        leg(c, 480, 1260, 1.0, T, dent=clamp((u - 1.6) / .3), thumb=press)
        if u > 1.6: clock(c, 860, 900, 60, T, back(clamp((u - 1.6) / .3)))
        comp(fr, s); title(fr, '10 सेकंड दबाओ', u + .2, 0, 116)
        if u > 1.5: title2(fr, 'गड्ढा रहे = इशारा', u - 1.5, 3, 106)

def scene_s5(fr, t, T):   # 3 foam (0-7.84)
    fr[:] = bg(BGC['s5']); s, c = layer()
    foam_jar(c, 540, 1150, 1.4 * back(clamp(t / .35)), T, foam=clamp((t - .5) / 1.5))
    if t > 2.54: tick(c, 820, 900, 0, 0) if False else None
    comp(fr, s); title(fr, '3  पेशाब में झाग', t + .2, 0, 112)
    if 2.54 < t < 5.44: title2(fr, 'फ़्लश के बाद भी टिका', t - 2.54, 3, 100)
    if t > 5.44: title2(fr, 'प्रोटीन बाहर निकल रहा', t - 5.44, 3, 100)

def scene_s6(fr, t, T):   # 4 tiredness + blood (0-8.85)
    fr[:] = bg(BGC['s6']); s, c = layer()
    if t < 2.72:
        blob(c, 540, 1180, 1.2, T, 'sad', scarf=False); zzz(c, 680, 1000, T)
        comp(fr, s); title(fr, '4  थकान', t + .2, 0, 124); title2(fr, 'और खून की कमी', t - 1.4, 3, 110)
    else:
        u = t - 2.72; weak = u > 2.6
        kidney(c, 230, 1120, .85, T, 'sad' if weak else 'happy', dmg=.5 if weak else 0)
        bone(c, 780, 1130, .85, T)
        for j in range(3):
            ph = (T * .8 + j / 3) % 1
            c.arc(lerp(330, 640, ph), 1120 - 60 * math.sin(ph * math.pi), 10, 0, 6.28); c.set_source_rgba(1, .95, .6, (.35 if weak else 1) * (1 - ph * .3)); c.fill()
        n = 2 if weak else 7
        for j in range(n): rbc(c, 650 + (j * 61) % 280, 1330 + (j % 2) * 40, 26, T, 2321 + 2 * j)
        comp(fr, s); title(fr, 'खून बनाने का सिग्नल', u + .2, 0, 104); title2(fr, 'किडनी देती है', u, 3, 110)
        if u > 2.6: pcard(fr, 'आयरन से भी न बढ़े?', 540, 880, u - 2.6, 46, 0, -2)

def scene_s7(fr, t, T):   # 5 itching (0-4.95)
    fr[:] = bg(BGC['s7']); s, c = layer()
    moon(c, 860, 870, 60, T)
    blob(c, 540, 1180, 1.2, T, 'squint', scarf=False)
    hand(c, 460 + 20 * math.sin(T * 20), 1160, .8, T, .4)
    for x, y in ((420, 1100), (660, 1230), (520, 1300)): scratch(c, x, y, T)
    comp(fr, s); title(fr, '5  पूरे शरीर में खुजली', t + .2, 0, 100)
    if t > 2.0: title2(fr, 'बिना दाने, रात में', t - 2.0, 3, 106)

def scene_s8(fr, t, T):   # 2 tests (0-10.37)
    fr[:] = bg(BGC['s8']); s, c = layer()
    if t < 6.85:
        foam_jar(c, 300, 1170, .9 * back(clamp((t - .4) / .35)), T, foam=0)
        test_tube(c, 780, 1130, .9 * back(clamp((t - .8) / .35)), T)
        comp(fr, s); title(fr, 'दो टेस्ट करवाओ', t + .2, 0, 116)
        if t > 3.32: pcard(fr, 'पेशाब में प्रोटीन', 300, 1400 - 40, t - 3.32, 44, 2, -2)
        if t > 5.1: pcard(fr, 'क्रिएटिनिन', 780, 1400 - 40, t - 5.1, 48, 2, 3)
    else:
        u = t - 6.85
        calendar(c, 540, 1130, 1.1 * back(clamp(u / .35)), T, 1)
        sugar_cube(c, 230, 1000, 1.0, T, 2361); thermo(c, 860, 1150, .7, .7, T)
        comp(fr, s); title(fr, 'शुगर या बीपी है?', u + .2, 0, 112); title2(fr, 'हर साल ये टेस्ट', u - .3, 3, 108)

def scene_s9(fr, t, T):   # recap / share
    fr[:] = bg(BGC['s9']); s, c = layer()
    kidney(c, 380, 1230, 1.0, T, 'happy', rot=-.15, hop_=.2 * hop(T, .6)); kidney(c, 720, 1230, 1.0, T, 'happy', rot=.15, seed=2209, hop_=.2 * hop(T + .3, .6))
    comp(fr, s); title(fr, 'किडनी चुप रहती है', t + .2, 0, 104); title2(fr, 'इशारे पहचानो', t, 3, 112)
    for j, (txt, x, y, r_) in enumerate((('रात में पेशाब', 280, 780, -3), ('सूजन', 790, 790, 3), ('झाग', 300, 900, 2), ('थकान', 780, 910, -2), ('खुजली', 540, 1010, 2))):
        if t > .6 + .35 * j: pcard(fr, txt, x, y, t - .6 - .35 * j, 50, 2, r_)
