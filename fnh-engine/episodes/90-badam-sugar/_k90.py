
# ---------- 90 badam-sugar: glucometer, sugar graph, stomach, fibre net, insulin keys, almonds
TOTAL = 60.4
BGC = dict(s1='2F80D1', s2='9C5BB8', s3='F0A23B', s4='2E9E6B', s5='E0617A', s6='17756B', s7='5B6BD6', s8='145C45')

def glucometer(c, x, y, s, T, val='98', mood='happy', seed=2601):
    c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    B = [(-110, -170), (110, -170), (120, 150), (60, 190), (-60, 190), (-120, 150)]
    ink(c, '3A4A5C', T, B, seed, 8, amp=.7); _shade(c, wob_pts(B, T, .7, seed), '5E7189', '1E2833')
    path(c, wob_pts(B, T, .7, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    ink(c, 'D8F0D0' if mood != 'sad' else 'F7C9C9', T, [(-80, -130), (80, -130), (80, 0), (-80, 0)], seed + 1, 6, amp=.5)
    c.restore()
    img = card_img(val, 74, 0);
    return img
def gluco_draw(fr, c, x, y, s, T, val, mood='happy', seed=2601):
    glucometer(c, x, y, s, T, val, mood, seed)
def stomach(c, x, y, s, T, mood='happy', seed=2621, slow=0.0):
    shadow(c, x, y + 170 * s, 120 * s); c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    P = [(-60, -170), (10, -170), (40, -110), (150, -60), (170, 40), (120, 130), (20, 160), (-70, 110), (-100, 20), (-90, -80)]
    ink(c, 'F29AAD', T, P, seed, 8, amp=1.0); _shade(c, wob_pts(P, T, 1.0, seed), 'FFC4CF', 'B8526A')
    path(c, wob_pts(P, T, 1.0, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    ink(c, 'F29AAD', T, [(110, 130), (200, 180), (210, 230), (170, 230), (90, 170)], seed + 1, 7, amp=.6)
    face2(c, 30, 0, .9, mood, T); c.restore()
def gdot(c, x, y, r, T, seed=2641):
    ink(c, 'FFFFFF', T, [(x - r, y - r), (x + r, y - r), (x + r, y + r), (x - r, y + r)], seed, 4, amp=.3)
def key(c, x, y, s, T, seed=2661, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(max(s, 1e-3), max(s, 1e-3))
    ink(c, 'F7D83A', T, ellipse_pts(0, -40, 42, 42, 24), seed, 6, amp=.5)
    ink(c, 'F7D83A', T, [(-12, 0), (12, 0), (12, 120), (-12, 120)], seed + 1, 6, amp=.4)
    ink(c, 'F7D83A', T, [(12, 70), (40, 70), (40, 90), (12, 90)], seed + 2, 5, amp=.3); ink(c, 'F7D83A', T, [(12, 100), (34, 100), (34, 118), (12, 118)], seed + 3, 5, amp=.3)
    face2(c, 0, -40, .45, 'happy', T); c.restore()
def sugar_graph(c, T, k1, k2, x0=180, x1=900, y=1330, top=880):
    ink(c, 'FBF7EE', T, [(x0 - 40, top - 30), (x1 + 30, top - 30), (x1 + 30, y + 40), (x0 - 40, y + 40)], 2681, 6, amp=.6)
    c.move_to(x0, top); c.line_to(x0, y); c.line_to(x1, y); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    def curve(amp, k, col, w, dash=False):
        n = int(60 * k)
        if n < 2: return
        for i in range(n):
            xx = x0 + (x1 - x0) * i / 60; yy = y - 30 - amp * math.exp(-((i / 60 - .35) / .16) ** 2)
            (c.move_to if i == 0 else c.line_to)(xx, yy)
        c.set_source_rgba(*h2(col)); c.set_line_width(w); c.set_dash([18, 12] if dash else []); c.stroke(); c.set_dash([])
    curve(380, k1, 'E25C6A', 9, True); curve(170, k2, '2FB36B', 12)

# ---------- scenes
def scene_s1(fr, t, T):   # cover (0-3.54)
    fr[:] = bg(BGC['s1']); s, c = layer()
    glucometer(c, 270, 1130, 1.25, T)
    for j in range(3): almond(c, 640 + j * 150, 1180 - 40 * (j == 1), .95, T, 'happy', seed=2700 + j, rot=.15 * (j - 1))
    comp(fr, s)
    pcard(fr, '98', 270, 1015, t + 2, 84, 2, 0)
    title(fr, 'अब से शुगर नहीं बढ़ेगी', t + 2, 0, 100); title2(fr, 'खाने से पहले ये खाओ!', t + 2, 3, 100)

def scene_s2(fr, t, T):   # spike + almonds (0-7.26)
    fr[:] = bg(BGC['s2']); s, c = layer()
    if t < 3.47:
        sugar_graph(c, T, clamp(t / 2.5), 0)
        comp(fr, s); title(fr, 'खाना खाते ही', t + .2, 0, 116); title2(fr, 'शुगर ऊपर', t - .2, 3, 120)
    else:
        u = t - 3.47
        clock(c, 540, 900, 110, T, back(clamp(u / .3)))
        for j in range(5): almond(c, 200 + j * 170, 1250 - (j % 2) * 50, .85 * back(clamp((u - 1.4 - .12 * j) / .3)), T, 'happy', seed=2710 + j)
        comp(fr, s); title(fr, 'खाने से आधा घंटा पहले', u + .2, 0, 100)
        if u > 1.88: title2(fr, 'मुट्ठी भर बादाम', u - 1.88, 3, 112)

def scene_s3(fr, t, T):   # how + 1 fat slows stomach (0-8.04)
    fr[:] = bg(BGC['s3']); s, c = layer()
    if t < 2.42:
        almond(c, 540, 1130, 1.6 * back(clamp(t / .35)), T, 'happy', seed=2720)
        comp(fr, s); title(fr, 'काम कैसे करता है?', t + .2, 0, 112)
        if t > 1.62: title2(fr, '3 बातें', t - 1.62, 3, 120)
    else:
        u = t - 2.42
        stomach(c, 520, 1130, 1.25, T, 'happy')
        almond(c, 200, 1000, .85, T, 'happy', seed=2721)
        for j in range(5):
            ph = (u * .25 + j / 5) % 1; gx = 640 + 260 * ph; gy = 1290 + 30 * math.sin(ph * 6)
            gdot(c, gx, gy, 16, T, 2641 + j)
        comp(fr, s); title(fr, '1  अच्छी चर्बी', u + .2, 0, 116)
        if u > 2.95: title2(fr, 'पेट धीरे खाली', u - 2.95, 3, 112)

def scene_s4(fr, t, T):   # 2 fibre (0-4.62)
    fr[:] = bg(BGC['s4']); s, c = layer()
    for j in range(6):
        c.move_to(180 + j * 140, 880); c.curve_to(240 + j * 140, 1000, 120 + j * 140, 1150, 200 + j * 140, 1300)
    c.set_source_rgba(.35, .75, .4, 1); c.set_line_width(14); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    for j in range(8):
        ph = (T * .18 + j / 8) % 1; gdot(c, 160 + (j * 101) % 760, 880 + 420 * ph, 18, T, 2650 + j)
    comp(fr, s); title(fr, '2  फ़ाइबर', t + .2, 0, 124)
    if t > 1.0: title2(fr, 'ग्लूकोज़ धीरे-धीरे', t - 1.0, 3, 108)

def scene_s5(fr, t, T):   # 3 insulin + result (0-7.28)
    fr[:] = bg(BGC['s5']); s, c = layer()
    if t < 4.37:
        for j in range(5):
            k = back(clamp((t - .4 - .18 * j) / .3))
            if k > 0: key(c, 200 + j * 170, 1130 + 30 * math.sin(T * 4 + j), k, T, 2661 + 4 * j, .2 * math.sin(T * 3 + j))
        comp(fr, s); title(fr, '3  इंसुलिन पहले से', t + .2, 0, 106)
        if t > 2.27: title2(fr, 'तैयार', t - 2.27, 3, 124)
    else:
        u = t - 4.37
        sugar_graph(c, T, 1.0, clamp(u / 1.5))
        comp(fr, s); title(fr, 'खाना वही', u + .2, 0, 120); title2(fr, 'उछाल कम', u - .1, 3, 124)

def scene_s6(fr, t, T):   # method (0-9.55)
    fr[:] = bg(BGC['s6']); s, c = layer()
    if t < 3.83:
        for j in range(15): almond(c, 220 + (j % 5) * 160, 980 + (j // 5) * 150, .45 * back(clamp((t - .2 - .05 * j) / .25)), T, 'happy', seed=2730 + j, rot=.2 * ((j % 3) - 1))
        comp(fr, s); title(fr, '20 ग्राम', t + .2, 0, 124)
        if t > 2.26: title2(fr, 'करीब 15 बादाम', t - 2.26, 3, 112)
    elif t < 5.89:
        u = t - 3.83
        clock(c, 540, 1100, 150, T, back(clamp(u / .3)))
        comp(fr, s); title(fr, 'खाने से', u + .2, 0, 120); title2(fr, 'आधा घंटा पहले', u - .1, 3, 112)
    else:
        u = t - 5.89
        bowl(c, 330, 1220, 1.3, T, '9FD6F0')
        for j in range(3): almond(c, 250 + j * 80, 1150, .55, T, 'squint', seed=2750 + j)
        almond(c, 790, 1150, 1.2, T, 'happy', seed=2760)
        if u > 1.7: tick(c, 330, 980, 45, back(clamp((u - 1.7) / .3))); tick(c, 780, 980, 45, back(clamp((u - 1.9) / .3)))
        comp(fr, s); title(fr, 'भिगोकर या सूखे', u + .2, 0, 112)
        if u > 1.7: title2(fr, 'दोनों चलेंगे', u - 1.7, 3, 116)

def scene_s7(fr, t, T):   # medicine + check (0-9.49)
    fr[:] = bg(BGC['s7']); s, c = layer()
    if t < 5.63:
        pill(c, 300, 1150, 1.8, T, 'happy'); almond(c, 790, 1130, 1.35, T, 'happy', seed=2770)
        c.move_to(500, 1150); c.line_to(600, 1150); c.move_to(550, 1100); c.line_to(550, 1200); c.set_source_rgb(1, 1, 1); c.set_line_width(14); c.stroke()
        comp(fr, s); title(fr, 'ये दवा की जगह नहीं', t + .2, 0, 104)
        if t > 2.79: title2(fr, 'दवा मत छोड़ना', t - 2.79, 3, 116)
    else:
        u = t - 5.63
        glucometer(c, 340, 1130, 1.35, T); clock(c, 800, 1000, 90, T, back(clamp(u / .3)))
        comp(fr, s); pcard(fr, '120', 340, 1015, u + .3, 84, 2, 0); pcard(fr, '2 घंटे बाद', 800, 1220, u - .2, 50, 2, 3)
        title(fr, 'शुगर चेक करो', u + .2, 0, 116)
        if u > 2.28: title2(fr, 'फ़र्क ख़ुद दिखेगा', u - 2.28, 3, 108)

def scene_s8(fr, t, T):   # recap
    fr[:] = bg(BGC['s8']); s, c = layer()
    for j in range(5): almond(c, 220 + j * 160, 1300 - (j % 2) * 40, .8, T, 'happy', seed=2780 + j, hop_=.2 * hop(T + j * .2, .6))
    comp(fr, s); title(fr, 'याद रखो', t + .2, 3, 120)
    for j, (txt, x, y, ts, r_) in enumerate((('मुट्ठी भर बादाम', 300, 840, 1.3, -3), ('खाने से आधा घंटा पहले', 690, 960, 2.3, 3), ('दवा साथ में', 360, 1080, 4.5, 2))):
        if t > ts: pcard(fr, txt, x, y, t - ts, 54, 2, r_)
    if t > 6.16: title2(fr, 'शुगर वाले को भेजो', t - 6.16, 0, 104)
