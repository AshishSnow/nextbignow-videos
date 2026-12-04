
# ---------- 93 pathri: stones, crystals, citrate shield, jau, kulthi, seed waters
TOTAL = 71.3
BGC = dict(s1='1F8A8A', s2='9C5BB8', s3='3A8FD1', s4='F0A23B', s5='8A5A3B', s6='2E9E6B', s7='E0617A', s8='145C45')

def stone(c, x, y, r, T, mood=None, seed=3301, col='B9A98E'):
    P = []
    for i in range(9):
        a = 2 * math.pi * i / 9; rr = r * (.75 + .3 * ((seed * (i + 3) * 37) % 11) / 11); P.append((x + rr * math.cos(a), y + rr * math.sin(a)))
    ink(c, col, T, P, seed, 5, amp=.6); _shade(c, wob_pts(P, T, .6, seed), 'E4D9C4', '7A6A50')
    path(c, wob_pts(P, T, .6, seed)); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    if mood: face2(c, x, y + r * .1, r / 110, mood, T)
def crystal(c, x, y, r, T, seed=3321, a0=0.0):
    P = [(x + r * math.cos(a0 + k * math.pi / 3) * (1 if k % 2 == 0 else .45), y + r * math.sin(a0 + k * math.pi / 3) * (1 if k % 2 == 0 else .45)) for k in range(6)]
    ink(c, 'F4F1E6', T, P, seed, 4, amp=.4)
def shield(c, x, y, s, T, mood='happy', seed=3341):
    c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    P = [(-110, -120), (110, -120), (110, 10), (0, 140), (-110, 10)]; ink(c, 'FFD43B', T, P, seed, 8, amp=.7); _shade(c, wob_pts(P, T, .7, seed), 'FFF09A', 'C99A12')
    path(c, wob_pts(P, T, .7, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    face2(c, 0, -10, .9, mood, T); c.restore()
def grains(c, x, y, T, n=14, w=150, col='D9B26A', seed=3361, rx=14, ry=8):
    for j in range(n):
        xx = x + ((j * 53) % 100 / 100 - .5) * w; yy = y + ((j * 29) % 100 / 100 - .5) * w * .4
        c.save(); c.translate(xx, yy); c.rotate(j * .9); path(c, ellipse_pts(0, 0, rx, ry, 12)); c.set_source_rgba(*h2(col)); c.fill_preserve()
        c.set_source_rgb(*INK); c.set_line_width(2.5); c.stroke(); c.restore()
def seed_pile(c, x, y, T, col, seed, n=18, rx=9, ry=5, w=130):
    grains(c, x, y, T, n, w, col, seed, rx, ry)

# ---------- scenes
def scene_s1(fr, t, T):   # cover (0-4.0)
    fr[:] = bg(BGC['s1']); s, c = layer()
    kidney(c, 540, 1150, 2.2, T, 'sad')
    for j, (dx, dy, r) in enumerate(((-80, 60, 42), (60, -40, 34), (90, 100, 28))): stone(c, 540 + dx, 1150 + dy, r, T, seed=3301 + j)
    lemon(c, 200, 1400, 1.0, T, 'happy'); grains(c, 870, 1410, T, 18, 200, rx=20, ry=11)
    comp(fr, s)
    title(fr, 'पथरी कभी नहीं होगी', t + 2, 0, 104); title2(fr, 'बस ये 3 देसी नुस्खे!', t + 2, 3, 104)

def scene_s2(fr, t, T):   # recurrence (0-6.85)
    fr[:] = bg(BGC['s2']); s, c = layer()
    if t < 5.06:
        kidney(c, 320, 1180, 1.7, T, 'sad'); stone(c, 320, 1200, 50 * back(clamp((t - .3) / .3)) + .01, T, seed=3305)
        if t > 2.83: calendar(c, 790, 1120, .95 * back(clamp((t - 2.83) / .3)), T, '5')
        comp(fr, s); title(fr, 'एक बार पथरी बनी', t + .2, 0, 112)
        if t > 2.83: title2(fr, 'आधों में दोबारा', t - 2.83, 3, 112)
        if t > 3.5: pcard(fr, '5 साल में', 790, 1360, t - 3.5, 50, 2, 3)
    else:
        u = t - 5.06
        glass(c, 540, 1180, 1.3, T, 'sad', steam_k=0)
        comp(fr, s); title(fr, 'सिर्फ़ पानी', u + .2, 0, 120); title2(fr, 'काफ़ी नहीं', u - .2, 3, 124)

def scene_s3(fr, t, T):   # crystals + citrate (0-6.15)
    fr[:] = bg(BGC['s3']); s, c = layer()
    k = clamp((t - .4) / 2.4)
    for j in range(7):
        a = j * 2 * math.pi / 7 + T * .3; rr = 260 * (1 - k * (1 if t < 3.58 else 0)) + 30
        crystal(c, 540 + rr * math.cos(a), 1150 + rr * math.sin(a) * .8, 52, T, 3321 + j, a)
    if t < 3.58: stone(c, 540, 1150, 150 * k + .01, T, seed=3330)
    else:
        shield(c, 540, 1150, 1.5 * back(clamp((t - 3.58) / .35)), T, 'happy')
    comp(fr, s); title(fr, 'कैल्शियम के क्रिस्टल', t + .2, 0, 106)
    if t > 3.58: title2(fr, 'साइट्रेट रोकता है', t - 3.58, 3, 108)

def scene_s4(fr, t, T):   # remedy 1 lemon jau (0-17.5)
    fr[:] = bg(BGC['s4']); s, c = layer()
    if t < 2.6:
        lemon(c, 300, 1180, 1.3 * back(clamp((t - .9) / .3)), T, 'happy'); grains(c, 780, 1220, T, 22, 280, rx=22, ry=12)
        comp(fr, s); title(fr, 'पहला नुस्खा', t + .2, 3, 116)
        if t > 1.14: title2(fr, 'नींबू जौ पानी', t - 1.14, 0, 116)
    elif t < 6.21:
        u = t - 2.6
        lemon(c, 260, 1180, 1.15, T, 'happy'); shield(c, 760, 1150, 1.15, T, 'happy')
        for j in range(4): crystal(c, 760 + 250 * math.cos(j * 1.6 + T), 1150 + 220 * math.sin(j * 1.6 + T), 40, T, 3350 + j)
        comp(fr, s); title(fr, 'नींबू = साइट्रेट', u + .2, 0, 112)
        if u > 1.88: title2(fr, 'क्रिस्टल जुड़ते नहीं', u - 1.88, 3, 104)
    elif t < 9.91:
        u = t - 6.21
        kidney(c, 540, 1020, 1.6, T, 'happy')
        for j in range(5):
            ph = (T * .5 + j / 5) % 1; crystal(c, 540 + 20 * math.sin(j), 1220 + 230 * ph, 30, T, 3360 + j)
        drops(c, 540, 1180, 540, 1480, T, '7FC4E8', 4)
        comp(fr, s); title(fr, 'जौ = ज़्यादा पेशाब', u + .2, 0, 108)
        if u > 1.86: title2(fr, 'क्रिस्टल बह जाते', u - 1.86, 3, 108)
    elif t < 15.12:
        u = t - 9.91
        pan(c, 540, 1200, 1.2, T, liquid='E9D9A0', boil=clamp((u - 1.3) / .5))
        grains(c, 540, 1120, T, 12, 220, rx=20, ry=11)
        if u > 3.79: lemon(c, 840, 960, .7 * back(clamp((u - 3.79) / .3)), T, 'squint')
        comp(fr, s); title(fr, '1 चम्मच जौ', u + .2, 0, 116)
        if u > 1.27: title2(fr, '3 गिलास, 15 मिनट', u - 1.27, 3, 104)
        if u > 3.79: pcard(fr, 'आधा नींबू', 840, 1120, u - 3.79, 50, 2, 3)
    else:
        u = t - 15.12
        sun(c, 860, 900, 70, T); glass(c, 360, 1180, 1.15, T, 'happy', steam_k=0)
        for j in range(3): glass(c, 720 + j * 110, 1260, .5, T, 'happy', seed=110 + j, steam_k=0) if u > 1.27 else None
        comp(fr, s); title(fr, 'सुबह 1 गिलास', u + .2, 0, 116)
        if u > 1.27: title2(fr, 'बाकी दिन भर', u - 1.27, 3, 116)

def scene_s5(fr, t, T):   # kulthi (0-11.2)
    fr[:] = bg(BGC['s5']); s, c = layer()
    if t < 7.1:
        if t < 3.83:
            bowl(c, 540, 1230, 1.7, T, 'C9A27A'); seed_pile(c, 540, 1170, T, '8A5A2B', 3371, 30, 16, 11, 280)
        else:
            pan(c, 540, 1200, 1.25, T, liquid='B98552', boil=1.0)
            k = clamp((t - 4.6) / 2.2); c.move_to(860, 1050); c.line_to(860, 1050 + 220 * k); c.set_source_rgba(1, 1, 1, .8); c.set_line_width(14); c.stroke()
        comp(fr, s); title(fr, 'दूसरा: कुल्थी दाल', t + .2, 0, 108)
        if t > 2.43: title2(fr, '2 चम्मच, 2 कप पानी', t - 2.43, 3, 100)
        if t > 4.6: pcard(fr, '1 कप बचे तक', 540, 900, t - 4.6, 50, 2, -2)
    else:
        u = t - 7.1
        sun(c, 860, 900, 70, T); glass(c, 360, 1180, 1.1, T, 'happy', steam_k=1.0)
        if u > 1.66: calendar(c, 790, 1180, .75 * back(clamp((u - 1.66) / .3)), T, '21')
        comp(fr, s); title(fr, 'सुबह खाली पेट', u + .2, 0, 112)
        if u > 1.66: title2(fr, '2-3 हफ़्ते, फिर ब्रेक', u - 1.66, 3, 100)

def scene_s6(fr, t, T):   # dhaniya jeera saunf (0-7.9)
    fr[:] = bg(BGC['s6']); s, c = layer()
    if t < 5.21:
        if t < 2.73:
            ache(c, 540, 1150, T); kidney(c, 540, 1180, 1.7, T, 'sad')
        else:
            for j, (col, x, rx, ry) in enumerate((('C9A85A', 220, 11, 11), ('7A5A30', 540, 13, 5), ('9DBB5A', 860, 13, 6))):
                bowl(c, x, 1250, 1.0 * back(clamp((t - 2.73 - .2 * j) / .3)) + .01, T, 'FFFFFF'); seed_pile(c, x, 1205, T, col, 3380 + 10 * j, 18, rx * 1.3, ry * 1.3, 160)
        comp(fr, s); title(fr, 'तीसरा: पेशाब में जलन', t + .2, 0, 100)
        if t > 2.73: title2(fr, 'धनिया, जीरा, सौंफ', t - 2.73, 3, 106)
    else:
        u = t - 5.21
        thali(c, 330, 1220, .85, T); glass(c, 790, 1180, 1.0, T, 'happy', steam_k=.6)
        comp(fr, s); title(fr, 'खाने के 1 घंटे बाद', u + .2, 0, 106)
        if u > 1.72: title2(fr, 'खाली पेट नहीं', u - 1.72, 3, 112)

def scene_s7(fr, t, T):   # safety (0-7.1)
    fr[:] = bg(BGC['s7']); s, c = layer()
    kidney(c, 380, 1180, 1.75, T, 'sad'); stone(c, 380, 1200, 95, T, seed=3399)
    if t > 1.3: big_x(c, 830, 1160, 130, back(clamp((t - 1.3) / .3))); glass(c, 830, 1200, .9, T, 'sad', steam_k=0)
    comp(fr, s); title(fr, 'बस एक बात', t + .2, 0, 120)
    if t > 1.3: title2(fr, 'बड़ी पथरी नहीं घुलती', t - 1.3, 3, 102)
    if t > 3.37: pcard(fr, 'तेज़ दर्द या खून = इलाज', CX, 760, t - 3.37, 48, 2, -2)

def scene_s8(fr, t, T):   # recap
    fr[:] = bg(BGC['s8']); s, c = layer()
    kidney(c, 540, 1280, 1.6, T, 'happy', hop_=.2 * hop(T, .7))
    comp(fr, s); title(fr, 'याद रखो', t + .2, 3, 124)
    for txt, x, y, ts, r_ in (('रोज़ नींबू जौ पानी', 330, 800, 1.17, -3), ('कुल्थी का कोर्स', 760, 900, 3.0, 3), ('जलन: धनिया जीरा सौंफ', 420, 1010, 4.26, 2)):
        if t > ts: pcard(fr, txt, x, y, t - ts, 50, 2, r_)
