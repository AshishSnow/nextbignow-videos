
# ---------- 95 muh ki badbu: big mouth, stink waves, rotten egg, nose, mouthwash, tongue scraper
TOTAL = 75.5
BGC = dict(s1='E9893A', s2='3A8FD1', s3='2E9E6B', s4='9C5BB8', s5='8A5A3B', s6='17756B', s7='F0A23B', s8='E0617A', s9='145C45')

def stink(c, x, y, T, k=1.0, n=3, h=160, col=(.45, .75, .25)):
    if k <= 0: return
    for j in range(n):
        xx = x + (j - (n - 1) / 2) * 50; c.move_to(xx, y)
        for i in range(1, 13):
            yy = y - h * i / 12; c.line_to(xx + 18 * math.sin(i * .9 + T * 5 + j), yy)
        c.set_source_rgba(col[0], col[1], col[2], .85 * k); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
def mouth(c, x, y, s, T, open_=1.0, seed=3501, tongue_dirt=0.0, bugs=0):
    c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    oy = 90 * open_ + 20
    P = [(-200, 0), (-120, -oy), (0, -oy - 20), (120, -oy), (200, 0), (120, oy), (0, oy + 20), (-120, oy)]
    ink(c, 'E86A6A', T, P, seed, 10, amp=.8)
    ink(c, '6A1F2A', T, [(-170, 0), (-110, -oy + 20), (0, -oy + 10), (110, -oy + 20), (170, 0), (110, oy - 20), (0, oy), (-110, oy - 20)], seed + 1, 0, amp=.7)
    for j in range(6):
        tx = -125 + j * 50; ink(c, 'FFFFFF', T, [(tx - 20, -oy + 12), (tx + 20, -oy + 12), (tx + 18, -oy + 50), (tx - 18, -oy + 50)], seed + 2 + j, 3, amp=.3)
    ink(c, 'F08C9A', T, ellipse_pts(0, oy - 50, 120, 46 * open_ + 8, 28), seed + 10, 5, amp=.6)
    if tongue_dirt > 0:
        for j in range(9): c.arc(-60 + (j * 37) % 130, oy - 70 + (j * 13) % 30, 7, 0, 6.29); c.set_source_rgba(.85, .85, .7, tongue_dirt); c.fill()
    c.restore()
    for j in range(bugs): bacteria(c, x + (-110 + j * 75) * s, y + (40 + 25 * (j % 2)) * s, .35 * s, T, seed=3520 + j)
def egg(c, x, y, s, T, seed=3541):
    c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    P = [(-70, 30), (-55, -60), (0, -100), (55, -60), (70, 30), (40, 90), (-40, 90)]; ink(c, 'F6EFD9', T, P, seed, 7, amp=.7)
    c.move_to(-60, -10); c.line_to(-25, 10); c.line_to(0, -15); c.line_to(25, 10); c.line_to(60, -10); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    face2(c, 0, 40, .55, 'sad', T); c.restore()
def nose(c, x, y, s, T, seed=3551, mood='squint'):
    c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    P = [(-30, -150), (30, -150), (70, 40), (100, 90), (40, 120), (0, 100), (-40, 120), (-100, 90), (-70, 40)]
    ink(c, 'F2C9A8', T, P, seed, 8, amp=.7); _shade(c, wob_pts(P, T, .7, seed), 'FFE3CC', 'B98563')
    path(c, wob_pts(P, T, .7, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    for sx in (-1, 1): ink(c, '5A3A2A', T, ellipse_pts(45 * sx, 92, 20, 12, 14), seed + 3 + sx, 0, amp=.3)
    face2(c, 0, -30, .55, mood, T); c.restore()
def spray(c, x, y, s, T, mood='happy', seed=3561, puff=0.0):
    c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    ink(c, '4FC3E8', T, [(-70, -60), (70, -60), (80, 150), (-80, 150)], seed, 7, amp=.7); _shade(c, wob_pts([(-70, -60), (70, -60), (80, 150), (-80, 150)], T, .7, seed), 'A8E6F8', '1E7FA6')
    ink(c, 'FFFFFF', T, [(-25, -110), (25, -110), (25, -60), (-25, -60)], seed + 1, 6, amp=.4)
    face2(c, 0, 50, .8, mood, T); c.restore()
    if puff > 0:
        for j in range(5):
            ph = (T * .8 + j / 5) % 1; r = (20 + 40 * ph) * s
            c.arc(x + (60 + 160 * ph) * s, y - 100 * s - 30 * ph * s, r, 0, 6.29); c.set_source_rgba(1, 1, 1, puff * (1 - ph) * .8); c.fill()
def scraper(c, x, y, s, T, seed=3571, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(max(s, 1e-3), max(s, 1e-3))
    c.arc(0, 0, 120, math.pi * 1.1, math.pi * 1.9); c.set_source_rgb(*h2('D9DEE3')[:3]); c.set_line_width(26); c.stroke()
    c.arc(0, 0, 120, math.pi * 1.1, math.pi * 1.9); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    for sx in (-1, 1):
        ax = 120 * math.cos(math.pi * (1.5 + .4 * sx)); ay = 120 * math.sin(math.pi * (1.5 + .4 * sx))
        ink(c, '4FA3E0', T, [(ax - 18, ay), (ax + 18, ay), (ax + 18 * sx + 18, ay + 140), (ax + 18 * sx - 18, ay + 140)], seed + sx, 5, amp=.4)
    c.restore()

# ---------- scenes
def scene_s1(fr, t, T):   # cover (0-4.0)
    fr[:] = bg(BGC['s1']); s, c = layer()
    mouth(c, 540, 1150, 1.4, T, 1.0, bugs=3); stink(c, 540, 990, T, 1.0, 3, 200)
    laung(c, 150, 1330, .8, T, 'happy'); dalchini(c, 935, 1330, .8, T, 'happy')
    comp(fr, s)
    title(fr, 'मुंह की बदबू ऐसे गायब', t + 2, 0, 100); title2(fr, 'जैसे कभी थी ही नहीं!', t + 2, 3, 100)

def scene_s2(fr, t, T):   # nose adapts (0-8.2)
    fr[:] = bg(BGC['s2']); s, c = layer()
    if t < 6.99:
        blob(c, 360, 1180, 1.4, T, 'happy', scarf=False); stink(c, 520, 1000, T, 1 - .7 * clamp((t - 4.91) / 1.5), 2, 160)
        nose(c, 820, 1150, 1.1 * back(clamp((t - 4.6) / .3)) + .01, T, mood='happy' if t > 5.6 else 'squint')
        comp(fr, s); title(fr, 'अपनी बदबू', t + .2, 0, 120)
        if t > 1.59: title2(fr, 'खुद पता नहीं चलती', t - 1.59, 3, 106)
        if t > 4.91: pcard(fr, 'नाक आदी हो जाती है', CX, 790, t - 4.91, 52, 2, -2)
    else:
        u = t - 6.99
        spray(c, 540, 1180, 1.3, T, 'happy', puff=1.0)
        comp(fr, s); title(fr, 'जैसे परफ़्यूम', u + .2, 0, 120)

def scene_s3(fr, t, T):   # bacteria + sulfur (0-10.6)
    fr[:] = bg(BGC['s3']); s, c = layer()
    if t < 7.06:
        mouth(c, 540, 1180, 1.5, T, 1.0, tongue_dirt=clamp((t - 2.31) / .6), bugs=int(clamp((t - .1) / .9) * 4))
        if t > 4.79: stink(c, 540, 1010, T, clamp((t - 4.79) / .5), 2, 140)
        comp(fr, s); title(fr, 'वजह: बैक्टीरिया', t + .2, 0, 112)
        if t > 2.31: title2(fr, 'जीभ के पीछे, दांतों के बीच', t - 2.31, 3, 90)
        if t > 4.79: pcard(fr, 'बचा खाना सड़ाते हैं', CX, 790, t - 4.79, 50, 2, -2)
    else:
        u = t - 7.06
        egg(c, 540, 1180, 1.6, T); stink(c, 540, 980, T, 1.0, 3, 200)
        comp(fr, s); title(fr, 'सल्फ़र वाली गैस', u + .2, 0, 112)
        if u > 2.22: title2(fr, 'सड़े अंडे जैसी', u - 2.22, 3, 116)

def scene_s4(fr, t, T):   # mouthwash masks (0-4.7)
    fr[:] = bg(BGC['s4']); s, c = layer()
    spray(c, 320, 1180, 1.15, T, 'happy' if t < 2.6 else 'sad', puff=1.0 if t < 2.6 else .2)
    mouth(c, 770, 1200, 1.0, T, .8, bugs=2)
    if t > 2.6: stink(c, 770, 1090, T, clamp((t - 2.6) / .5), 2, 140); clock(c, 540, 900, 70, T, back(clamp((t - 2.6) / .3)))
    comp(fr, s); title(fr, 'माउथवॉश बस ढकता है', t + .2, 0, 106)
    if t > 2.6: title2(fr, '10 मिनट में वापस', t - 2.6, 3, 108)

def scene_s5(fr, t, T):   # clove + cinnamon (0-11.9)
    fr[:] = bg(BGC['s5']); s, c = layer()
    if t < 3.57:
        laung(c, 330, 1180, 1.3 * back(clamp((t - 1.24) / .3)) + .01, T, 'happy'); dalchini(c, 760, 1180, 1.2 * back(clamp((t - 1.6) / .3)) + .01, T, 'happy')
        comp(fr, s); title(fr, 'इलाज', t + .2, 3, 130)
        if t > 1.24: title2(fr, 'लौंग + दालचीनी गरारा', t - 1.24, 0, 100)
    elif t < 7.2:
        u = t - 3.57
        laung(c, 300, 1180, 1.25, T, 'angry' if u < 2 else 'happy')
        for j in range(3):
            bx = 700 + (j - 1) * 150; bacteria(c, bx, 1180 + (j % 2) * 80, 1.0 * (1 - clamp((u - .9 - .3 * j) / .5)) + .01, T, seed=3530 + j)
        comp(fr, s); title(fr, 'लौंग', u + .2, 3, 130)
        if u > .74: title2(fr, 'बैक्टीरिया की दीवार तोड़े', u - .74, 0, 96)
    else:
        u = t - 7.2
        dalchini(c, 300, 1180, 1.25, T, 'happy')
        for j in range(2): bacteria(c, 680 + j * 200, 1180, 1.0, T, seed=3535 + j, mood='sad')
        stink(c, 785, 1060, T, 1 - clamp((u - 1.0) / 1.5), 2, 120)
        comp(fr, s); title(fr, 'दालचीनी', u + .2, 3, 124)
        if u > .93: title2(fr, 'गैस बनना कम', u - .93, 0, 112)

def scene_s6(fr, t, T):   # method (0-13.9)
    fr[:] = bg(BGC['s6']); s, c = layer()
    if t < 7.72:
        pan(c, 540, 1200, 1.25, T, liquid='C98A4A', boil=1.0 if t > 5.14 else .4)
        for j in range(5): laung(c, 380 + j * 80, 1080, .32 * back(clamp((t - 1.5 - .1 * j) / .3)) + .01, T, 'happy', seed=1061 + j) if t > 1.5 else None
        if t > 3.2: dalchini(c, 860, 1040, .55 * back(clamp((t - 3.2) / .3)), T, 'happy')
        comp(fr, s); title(fr, '1 गिलास पानी', t + .2, 0, 116)
        if t > 1.5: title2(fr, '4-5 लौंग + दालचीनी', t - 1.5, 3, 100)
        if t > 5.14: pcard(fr, '5 मिनट उबालो, गुनगुना', CX, 790, t - 5.14, 48, 2, -2)
    else:
        u = t - 7.72
        blob(c, 540, 1180, 1.5, T, 'squint' if u < 4.2 else 'happy', scarf=False)
        if 1.06 < u < 4.2: bubbles(c, 540, 1080, T, 6, 160)
        if u > 4.2: big_x(c, 860, 1000, 70, back(clamp((u - 5.2) / .3))) if u > 5.2 else None
        comp(fr, s); title(fr, '30 सेकंड घुमाओ', u + .2, 0, 112)
        if u > 2.88: title2(fr, 'गरारा करो, थूक दो', u - 2.88, 3, 104)
        if u > 5.2: pcard(fr, 'निगलना नहीं', 860, 1180, u - 5.2, 50, 2, 3)

def scene_s7(fr, t, T):   # 2x a day (0-5.5)
    fr[:] = bg(BGC['s7']); s, c = layer()
    sun(c, 300, 1050, 110 * back(clamp((t - 1.34) / .3)) + .01, T); toothbrush(c, 300, 1250, .8, T) if t > 1.34 else None
    if t > 2.64: moon(c, 780, 1050, 110 * back(clamp((t - 2.64) / .3)), T)
    comp(fr, s); title(fr, 'दिन में 2 बार', t + .2, 0, 120)
    if t > 1.34: pcard(fr, 'ब्रश के बाद', 300, 1340, t - 1.34, 46, 2, -2)
    if t > 2.64: pcard(fr, 'सोने से पहले', 780, 1340, t - 2.64, 46, 2, 2)
    if t > 4.25: title2(fr, 'रोज़ ताज़ा बनाओ', t - 4.25, 3, 108)

def scene_s8(fr, t, T):   # safety + habits (0-7.15)
    fr[:] = bg(BGC['s8']); s, c = layer()
    if t < 4.32:
        clock(c, 540, 1150, 260, T, back(clamp((t - 1.16) / .3)) + .01)
        comp(fr, s); title(fr, 'बस एक बात', t + .2, 0, 120)
        if t > 1.16: title2(fr, 'आधा घंटा कुछ नहीं', t - 1.16, 3, 106)
    else:
        u = t - 4.32
        mouth(c, 360, 1200, .95, T, .9, tongue_dirt=1 - clamp((u - .3) / 1.2)); scraper(c, 360, 1060, .75 * back(clamp(u / .3)) + .01, T)
        if u > 1.86: glass(c, 800, 1200, 1.0, T, 'happy', steam_k=0)
        comp(fr, s); title(fr, 'रोज़ जीभ साफ़', u + .2, 0, 116)
        if u > 1.86: title2(fr, 'पानी पीते रहो', u - 1.86, 3, 112)

def scene_s9(fr, t, T):   # recap
    fr[:] = bg(BGC['s9']); s, c = layer()
    laung(c, 330, 1250, 1.3, T, 'happy', hop_=.3 * hop(T, .7)); dalchini(c, 760, 1250, 1.3, T, 'happy', hop_=.3 * hop(T + .3, .7))
    comp(fr, s); title(fr, 'याद रखो', t + .2, 3, 124)
    for txt, x, y, ts, r_ in (('लौंग + दालचीनी', 330, 780, 1.07, -3), ('दिन में 2 बार', 760, 880, 2.87, 3), ('जीभ साफ़', 420, 990, 4.18, 2)):
        if t > ts: pcard(fr, txt, x, y, t - ts, 54, 2, r_)
