
# ---------- 98 safed baal: hair strands with melanin dots, grey-haired blob, nutrients
TOTAL = 79.8
BGC = dict(s1='F2B632', s2='7B4FC9', s3='2F80D1', s4='F0A23B', s5='2E9E6B', s6='C0612B', s7='4A4E5A', s8='E0617A', s9='3A3F8F', s10='145C45')

def mix_hex(a, b, k):
    A = [int(a[i:i + 2], 16) for i in (0, 2, 4)]; B = [int(b[i:i + 2], 16) for i in (0, 2, 4)]
    return ''.join('%02X' % int(lerp(A[i], B[i], clamp(k))) for i in range(3))
def gblob(c, x, y, s, T, mood='sad', grey=0.0, seed=7):
    """FNH blob with hair that greys (0 dark -> 1 white-grey)"""
    shadow(c, x, y + 150 * s, 110 * s)
    c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    for lx in (-40, 40): ink(c, None, T, [(lx, 110), (lx, 140)], seed + lx, 7, close=False, amp=.8); ink(c, '1E102C', T, ellipse_pts(lx + (10 if lx > 0 else -10), 146, 20, 9), seed + lx + 2, 3, amp=.6)
    E = ellipse_pts(0, 0, 120, 125, 60)
    ink(c, 'FFD9B8', T, E, seed, 8, amp=1.0); _shade(c, wob_pts(E, T, 1.0, seed), 'FFF1E4', 'B07A55')
    path(c, wob_pts(E, T, 1.0, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    ink(c, mix_hex('2E1B12', 'D8DCE0', grey), T, [(-100, -70), (-60, -112), (0, -126), (60, -112), (100, -70), (60, -86), (20, -100), (-20, -88), (-60, -96)], seed + 5, 6, amp=.8)
    face2(c, 0, -10, 1.15, mood, T, blink=((int(T * 8) + seed) % 37 == 0)); c.restore()
def badge(c, x, y, r, T, letter='B12', col='2F80D1', mood='happy', seed=3801):
    if r <= 2: return
    P = ellipse_pts(x, y, r, r, 30); ink(c, col, T, P, seed, 7, amp=.6); _shade(c, wob_pts(P, T, .6, seed), 'FFFFFF', '222244')
    path(c, wob_pts(P, T, .6, seed)); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    c.select_font_face('DejaVu Sans', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(r * (.8 if len(letter) < 2 else .55)); e = c.text_extents(letter)
    c.move_to(x - e.width / 2 - e.x_bearing, y - r * .2 - e.height / 2 - e.y_bearing); c.set_source_rgb(1, 1, 1); c.show_text(letter)
    face2(c, x, y + r * .4, r / 240, mood, T)
def strand(c, x, y, L, T, grey=0.0, dots=1.0, seed=4001):
    """a big wavy hair strand growing from a root bulb, with melanin dots inside"""
    pts = [(x + 26 * math.sin(i * .5 + T * 1.5 + seed), y - i * L / 20) for i in range(21)]
    path(c, pts, close=False); c.set_source_rgb(*INK); c.set_line_width(40); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    path(c, pts, close=False); c.set_source_rgb(*h2(mix_hex('3B2414', 'E6E8EA', grey))[:3]); c.set_line_width(28); c.stroke()
    ink(c, 'F2C9A8', T, ellipse_pts(x, y + 30, 50, 60, 24), seed, 7, amp=.6)
    for j in range(7):
        if dots * 7 > j: px, py = pts[2 + j * 2]; c.arc(px, py, 7, 0, 6.29); c.set_source_rgb(*h2('1A0D06')[:3]); c.fill()
def gud(c, x, y, s, T, seed=4021):
    P = [(x - 90 * s, y - 50 * s), (x + 80 * s, y - 60 * s), (x + 95 * s, y + 55 * s), (x - 85 * s, y + 60 * s)]
    ink(c, 'B8742A', T, P, seed, 7, amp=1.2); _shade(c, wob_pts(P, T, 1.2, seed), 'E0A050', '6B3D10'); path(c, wob_pts(P, T, 1.2, seed)); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    face2(c, x, y, .8 * s, 'happy', T)
def leaf(c, x, y, s, T, rot=0.0, seed=4031):
    c.save(); c.translate(x, y); c.rotate(rot + .12 * math.sin(T * 3 + seed)); c.scale(max(s, 1e-3), max(s, 1e-3))
    P = [(0, 0), (-60, -80), (-40, -180), (0, -230), (40, -180), (60, -80)]
    ink(c, '3DA35D', T, P, seed, 6, amp=.8); c.move_to(0, -10); c.line_to(0, -210); c.set_source_rgb(*h2('1F6B3A')[:3]); c.set_line_width(5); c.stroke(); c.restore()
def seedpile(c, x, y, kind, s, T, seed=4041):
    import random; R = random.Random(seed)
    for j in range(9):
        px = x + R.uniform(-90, 90) * s; py = y + R.uniform(-30, 30) * s - (j // 3) * 14 * s
        if kind == 'kaddu': ink(c, 'CFE3A0', T, ellipse_pts(px, py, 26 * s, 14 * s, 14), seed + j, 4, amp=.3)
        elif kind == 'til': ink(c, 'FFF6E0', T, ellipse_pts(px, py, 11 * s, 7 * s, 10), seed + j, 3, amp=.2)
        else: ink(c, 'D9A066', T, ellipse_pts(px, py, 30 * s, 18 * s, 14), seed + j, 4, amp=.4)
def cig(c, x, y, s, T, seed=4061):
    c.save(); c.translate(x, y); c.rotate(-.25); c.scale(max(s, 1e-3), max(s, 1e-3))
    ink(c, 'FFFFFF', T, [(-180, -22), (120, -22), (120, 22), (-180, 22)], seed, 6, amp=.3); ink(c, 'E59A4A', T, [(-260, -22), (-180, -22), (-180, 22), (-260, 22)], seed + 1, 6, amp=.3)
    ink(c, 'F05A28', T, [(120, -22), (150, -18), (150, 18), (120, 22)], seed + 2, 4, amp=.3); c.restore()
    for j in range(4):
        ph = (T * .6 + j / 4) % 1; c.arc(x + 160 * s + 30 * math.sin(ph * 6 + j), y - 60 * s - 260 * ph * s, (20 + 40 * ph) * s, 0, 6.29); c.set_source_rgba(.85, .85, .9, .7 * (1 - ph)); c.fill()

# ---------- scenes
def scene_s1(fr, t, T):   # cover
    fr[:] = bg(BGC['s1']); s, c = layer()
    gblob(c, 360, 1200, 1.45, T, 'sad', grey=.85, seed=31)
    strand(c, 800, 1360, 520, T, grey=.5, dots=.45)
    comp(fr, s); title(fr, 'बाल जल्दी सफ़ेद?', t + 2, 0, 112); title2(fr, 'अंदर की ये 4 कमी!', t + 2, 3, 108)

def scene_s2(fr, t, T):   # melanin (0-11.2)
    fr[:] = bg(BGC['s2']); s, c = layer()
    if t < 6.86:
        g = clamp((t - 2.6) / 3.5)
        strand(c, 360, 1420, 480, T, grey=0, dots=1, seed=4001); strand(c, 720, 1420, 480, T, grey=g, dots=1 - g, seed=4003)
        comp(fr, s); title(fr, 'बालों का रंग', t + .2, 0, 116); title2(fr, 'मेलानिन से', t - .2, 3, 112)
        if t > 2.48: pcard(fr, 'रंग कम बना', 720, 800, t - 2.48, 48, 2, 2)
    else:
        u = t - 6.86
        gblob(c, CX, 1220, 1.5, T, 'squint', grey=.8, seed=31)
        for j in range(5):
            a = j * 1.256 + T; c.arc(CX + 250 * math.cos(a), 1220 + 250 * math.sin(a) * .5, 14, 0, 6.29); c.set_source_rgba(1, .85, .3, .9); c.fill()
        comp(fr, s); title(fr, 'वजह सिर के ऊपर नहीं', u + .2, 0, 100)
        if u > 2.7: title2(fr, 'शरीर के अंदर', u - 2.7, 3, 116)

def scene_s3(fr, t, T):   # B12 (0-8.6)
    fr[:] = bg(BGC['s3']); s, c = layer()
    badge(c, CX, 1000, 120 * back(clamp((t - 1.1) / .3)), T, 'B12', 'E0453A', 'sad' if t < 6.2 else 'happy')
    if t > 2.66: strand(c, 230, 1450, 360, T, grey=clamp((t - 2.66) / 2), dots=1 - clamp((t - 2.66) / 2), seed=4005)
    if t > 6.2:
        k = back(clamp((t - 6.2) / .3))
        glass(c, 500, 1330, .8 * k + .01, T, 'happy', steam_k=0); bowl(c, 760, 1380, .7 * k + .01, T, 'FFFDF6')
        ink(c, 'FFF8E6', T, [(880, 1300), (980, 1290), (990, 1380), (885, 1390)], 4071, 6, amp=.4)
    comp(fr, s); title(fr, 'पहली कमी', t + .2, 0, 112)
    if t > 1.1: title2(fr, 'विटामिन B12', t - 1.1, 3, 116)
    if t > 6.2: pcard(fr, 'दूध, दही, पनीर', CX, 800, t - 6.2, 56, 2, -2)

def scene_s4(fr, t, T):   # D3 (0-5.1)
    fr[:] = bg(BGC['s4']); s, c = layer()
    sun(c, 820, 960, 95 * back(clamp((t - 1.0) / .3)) + 1, T)
    gblob(c, 400, 1250, 1.35, T, 'happy', grey=.3, seed=31)
    if t > 2.5: clock(c, 800, 1320, 95, T, back(clamp((t - 2.5) / .3)))
    comp(fr, s); title(fr, 'दूसरी', t + .2, 0, 112)
    if t > 1.0: title2(fr, 'विटामिन D3', t - 1.0, 3, 116)
    if t > 2.5: pcard(fr, 'सुबह 15-20 मिनट धूप', CX, 800, t - 2.5, 52, 2, 2)

def scene_s5(fr, t, T):   # iron (0-8.1)
    fr[:] = bg(BGC['s5']); s, c = layer()
    k = back(clamp((t - 1.8) / .3))
    if t > 1.8:
        gud(c, 300, 1080, 1.1 * k + .01, T)
        for j in range(3): leaf(c, 680 + j * 90, 1230, .9 * k + .01, T, (j - 1) * .35, 4031 + j)
    if t > 4.2:
        k2 = back(clamp((t - 4.2) / .3)); amla(c, 380, 1300, .6 * k2 + .01, T); lemon(c, 740, 1320, .6 * k2 + .01, T)
    comp(fr, s); title(fr, 'तीसरी', t + .2, 0, 112)
    if t > .9: title2(fr, 'आयरन', t - .9, 3, 124)
    if t > 6.47: pcard(fr, 'आयरन अच्छे से लगे', CX, 800, t - 6.47, 50, 2, -2)

def scene_s6(fr, t, T):   # zinc copper (0-6)
    fr[:] = bg(BGC['s6']); s, c = layer()
    badge(c, 380, 930, 90 * back(clamp((t - .9) / .3)), T, 'Zn', '5A6B7B'); badge(c, 700, 930, 90 * back(clamp((t - 1.2) / .3)), T, 'Cu', 'C9783A')
    for j, (kd, x, ts) in enumerate((('kaddu', 250, 2.37), ('til', CX, 3.5), ('mung', 830, 4.0))):
        if t > ts: seedpile(c, x, 1130, kd, 1.3 * back(clamp((t - ts) / .3)) + .01, T, 4041 + j * 20)
    comp(fr, s); title(fr, 'चौथी', t + .2, 0, 112)
    if t > .9: title2(fr, 'ज़िंक और कॉपर', t - .9, 3, 112)
    for txt, x, ts in (('कद्दू बीज', 250, 2.37), ('तिल', CX, 3.5), ('मूंगफली', 830, 4.0)):
        if t > ts: pcard(fr, txt, x, 1250, t - ts, 46, 0, 0)
    if t > 4.81: pcard(fr, 'रोज़ एक मुट्ठी', CX, 770, t - 4.81, 54, 2, 2)

def scene_s7(fr, t, T):   # smoking + stress (0-5.1)
    fr[:] = bg(BGC['s7']); s, c = layer()
    gblob(c, 330, 1260, 1.3, T, 'angry', grey=clamp(t / 4.5) * .9, seed=31)
    if t > 2.86: steam(c, 260, 1060, T, 2); steam(c, 400, 1060, T, 2)
    if t > 1.0: cig(c, 760, 1250, 1.0 * back(clamp((t - 1.0) / .3)) + .01, T)
    if t > 2.86: big_x(c, 760, 1250, 200, back(clamp((t - 2.86) / .3)))
    comp(fr, s); title(fr, 'ये इसे तेज़ करती हैं', t + .2, 0, 104)
    if t > 2.86: title2(fr, 'सिगरेट और टेंशन', t - 2.86, 3, 112)

def scene_s8(fr, t, T):   # blood test (0-6.5)
    fr[:] = bg(BGC['s8']); s, c = layer()
    test_tube(c, 380, 1150, 1.4 * back(clamp((t - 2.58) / .3)) + .01, T)
    badge(c, 720, 1080, 85, T, 'B12', 'E0453A', 'squint'); badge(c, 760, 1300, 85, T, 'D3', 'F0A23B', 'squint', 3811)
    comp(fr, s); title(fr, 'कमी लगे तो', t + .2, 0, 112)
    if t > 2.58: title2(fr, 'एक बार ब्लड टेस्ट', t - 2.58, 3, 108)
    if t > 4.43: pcard(fr, 'सही मात्रा उसी से', CX, 800, t - 4.43, 50, 2, -2)

def scene_s9(fr, t, T):   # the truth (0-16.5)
    fr[:] = bg(BGC['s9']); s, c = layer()
    if t < 7.22:
        for j, (x, sc) in enumerate(((250, 1.1), (CX, 1.25), (830, 1.1))):
            gblob(c, x, 1250 - (40 if j == 1 else 0), sc, T, 'squint', grey=.85, seed=31 + j * 7)
        comp(fr, s); title(fr, 'एक सच भी', t + .2, 0, 116)
        if t > 1.38: title2(fr, 'घर में सबके सफ़ेद?', t - 1.38, 3, 104)
        if t > 4.18: pcard(fr, 'ये जीन्स हैं', CX, 800, t - 4.18, 58, 0, 2)
    else:
        u = t - 7.22
        gblob(c, 330, 1250, 1.3, T, 'happy', grey=.35, seed=31)
        thali(c, 760, 1300, .8, T) if 'thali' in globals() else None
        if u > 5.5: calendar(c, 790, 1020, .7 * back(clamp((u - 5.5) / .3)) + .01, T, '90')
        comp(fr, s); title(fr, 'कमी वाले केस में', u + .2, 0, 110)
        if u > 1.65: title2(fr, 'रफ़्तार धीमी होगी', u - 1.65, 3, 108)
        if u > 5.5: pcard(fr, 'रातों-रात नहीं, 3 महीने', CX, 800, u - 5.5, 50, 2, -2)

def scene_s10(fr, t, T):   # recap (0-8.5)
    fr[:] = bg(BGC['s10']); s, c = layer()
    gblob(c, CX, 1300, 1.3, T, 'happy', grey=0, seed=31)
    comp(fr, s); title(fr, 'याद रखो', t + .2, 3, 124)
    for txt, x, y, ts, r_ in (('B12', 300, 760, 1.15, -3), ('धूप', 780, 760, 2.04, 3), ('आयरन', 300, 880, 2.72, 2), ('बीज', 780, 880, 3.28, -2)):
        if t > ts: pcard(fr, txt, x, y, t - ts, 62, 2, r_)
