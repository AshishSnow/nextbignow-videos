
# ---------- props: lips, flakes, legs, grey tufts, foods
def flake(c, x, y, r, T, seed=3441):
    P = [(x + r * math.cos(k * math.pi / 3 + seed) * (1 if k % 2 else .6), y + r * math.sin(k * math.pi / 3 + seed) * (1 if k % 2 else .6)) for k in range(6)]
    path(c, P); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgba(.4, .4, .5, .9); c.set_line_width(2); c.stroke()
def lips(c, x, y, s, T, crack=1.0, seed=4001):
    c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    U = [(-220, 0), (-120, -70), (-40, -80), (0, -55), (40, -80), (120, -70), (220, 0), (0, 10)]
    D = [(-220, 0), (0, 10), (220, 0), (130, 90), (0, 110), (-130, 90)]
    for P, sd in ((D, seed), (U, seed + 1)):
        ink(c, 'E2626E', T, P, sd, 8, amp=.6); _shade(c, wob_pts(P, T, .6, sd), 'F59AA2', 'A8323E')
        path(c, wob_pts(P, T, .6, sd)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    if crack > 0:
        for (cx, cy) in ((-90, 50), (-20, 60), (60, 50), (-60, -40), (70, -45)):
            c.move_to(cx, cy - 25); c.line_to(cx + 8, cy - 5); c.line_to(cx - 6, cy + 10); c.line_to(cx + 4, cy + 28)
        c.set_source_rgba(.45, .05, .1, crack); c.set_line_width(5); c.stroke()
        for sx in (-1, 1):
            c.arc(sx * 215, 0, 26, 0, 6.29); c.set_source_rgba(.85, .1, .15, .6 * crack); c.fill()
    c.restore()
def legs2(c, x, y, s, T, shake=1.0, seed=4021):
    for j, ox in enumerate((-70, 70)):
        jit = shake * 10 * math.sin(T * 30 + j * 2)
        c.save(); c.translate(x + ox * s + jit, y); c.scale(max(s, 1e-3), max(s, 1e-3))
        P = [(-38, -260), (38, -260), (34, 120), (90, 150), (90, 190), (-40, 190), (-38, 120)]
        ink(c, 'F2C9A8', T, P, seed + j, 8, amp=.7); _shade(c, wob_pts(P, T, .7, seed + j), 'FFE3CC', 'B98563')
        path(c, wob_pts(P, T, .7, seed + j)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke(); c.restore()
    if shake > 0:
        for sx in (-1, 1):
            for k in range(3):
                xx = x + sx * (180 + 30 * k) * s; c.move_to(xx, y - 60 * s)
                for i in range(1, 6): c.line_to(xx + (12 if i % 2 else -12) * sx, y - 60 * s + i * 30 * s)
                c.set_source_rgba(.85, .15, .2, shake * .9); c.set_line_width(5); c.stroke()
def grey_tufts(c, x, y, s, T, k=1.0):
    g0 = (.23, .15, .1); g1 = (.78, .78, .8); col = tuple(lerp(g0[i], g1[i], k) for i in range(3))
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-150, 30); c.curve_to(-170, -120, -60, -175, 0, -170); c.curve_to(60, -175, 170, -120, 150, 30)
    c.curve_to(120, -60, 60, -95, 0, -90); c.curve_to(-60, -95, -120, -60, -150, 30); c.close_path()
    c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    for j in range(7):
        xx = -110 + j * 36; c.move_to(xx, -150 + abs(xx) * .25); c.curve_to(xx + 10, -120, xx - 5, -100, xx + 6, -85)
    c.set_source_rgba(1, 1, 1, .5 * k); c.set_line_width(4); c.stroke(); c.restore()
def pile(c, x, y, s, T, col, n=16, rx=12, ry=8, seed=4051, w=150):
    for j in range(n):
        xx = x + ((j * 53) % 100 / 100 - .5) * w * s; yy = y + ((j * 29) % 100 / 100 - .5) * w * .45 * s
        c.save(); c.translate(xx, yy); c.rotate(j * .9); path(c, ellipse_pts(0, 0, rx * s, ry * s, 12)); c.set_source_rgba(*h2(col)); c.fill_preserve()
        c.set_source_rgb(*INK); c.set_line_width(2.5); c.stroke(); c.restore()
def food(c, kind, x, y, s, T, seed=4100):
    if s <= .01: return
    if kind == 'dahi':
        bowl(c, x, y + 40 * s, 1.0 * s, T, 'FFFFFF')
    elif kind == 'paneer':
        for j in range(3):
            ox = (j - 1) * 80 * s; ink(c, 'FFF6DA', T, [(x + ox - 36 * s, y - 36 * s), (x + ox + 36 * s, y - 36 * s), (x + ox + 36 * s, y + 36 * s), (x + ox - 36 * s, y + 36 * s)], seed + j, 5, amp=.4)
    elif kind == 'anda':
        ink(c, 'FFFDF5', T, ellipse_pts(x, y, 58 * s, 75 * s, 30), seed, 6, amp=.5); c.arc(x - 18 * s, y - 25 * s, 10 * s, 0, 6.29); c.set_source_rgba(1, 1, 1, .9); c.fill()
    elif kind in ('beej', 'alsi', 'chana', 'anaj', 'til'):
        col, rx, ry = {'beej': ('7FB24A', 14, 8), 'alsi': ('8A5A2B', 10, 6), 'chana': ('C9A25A', 13, 12), 'anaj': ('D9B26A', 14, 7), 'til': ('F4EBD5', 8, 5)}[kind]
        bowl(c, x, y + 40 * s, .9 * s, T, 'F7EFD8'); pile(c, x, y + 10 * s, s, T, col, 18, rx, ry, seed, 140)
    elif kind == 'akhrot':
        for j in range(2):
            ox = (j - .5) * 70 * s; P = ellipse_pts(x + ox, y, 42 * s, 38 * s, 22); ink(c, 'A9773F', T, P, seed + j, 5, amp=1.4)
            c.move_to(x + ox, y - 36 * s); c.line_to(x + ox, y + 36 * s); c.set_source_rgb(*INK); c.set_line_width(3); c.stroke()
    elif kind == 'moongfali':
        for j in range(2):
            ox = (j - .5) * 80 * s; c.save(); c.translate(x + ox, y); c.rotate(.6 - 1.2 * j)
            ink(c, 'D9B477', T, ellipse_pts(0, -26 * s, 24 * s, 30 * s, 18) + ellipse_pts(0, 26 * s, 24 * s, 30 * s, 18), seed + j, 5, amp=.6); c.restore()
    elif kind == 'gajar':
        carrot(c, x, y, .7 * s, T, 'happy')
    elif kind == 'palak':
        for j in range(3):
            c.save(); c.translate(x + (j - 1) * 40 * s, y + 20 * s); c.rotate((j - 1) * .45)
            ink(c, '3E9B3A', T, ellipse_pts(0, -45 * s, 30 * s, 60 * s, 20), seed + j, 5, amp=.5)
            c.move_to(0, -95 * s); c.line_to(0, 15 * s); c.set_source_rgb(.85, 1, .8); c.set_line_width(3); c.stroke(); c.restore()
    elif kind == 'badam':
        for j in range(3): almond(c, x + (j - 1) * 50 * s, y + (j % 2) * 15 * s, .4 * s, T, 'happy', seed=4130 + j, rot=.3 * (j - 1))
    elif kind == 'kela':
        c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
        c.move_to(-90, -40); c.curve_to(-60, 60, 60, 70, 100, -30); c.curve_to(60, 30, -40, 20, -90, -40)
        c.set_source_rgb(1, .87, .25); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke(); c.restore()
    elif kind == 'kaju':
        for j in range(3):
            c.save(); c.translate(x + (j - 1) * 55 * s, y); c.rotate(j * .7); c.arc(0, 0, 34 * s, math.pi * .2, math.pi * 1.3)
            c.set_source_rgb(*INK); c.set_line_width(32 * s); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke_preserve(); c.set_source_rgb(.97, .88, .68); c.set_line_width(24 * s); c.stroke()
            c.restore()
    elif kind == 'gud':
        ink(c, '9A5A1E', T, [(x - 55 * s, y - 40 * s), (x + 55 * s, y - 50 * s), (x + 60 * s, y + 40 * s), (x - 50 * s, y + 45 * s)], seed, 6, amp=1.2)
    elif kind == 'doodh':
        glass(c, x, y, .65 * s, T, 'happy', steam_k=0)
        c.save(); c.translate(x, y); c.scale(.65 * s, .65 * s); ink(c, 'FFFFFF', T, [(-75, -40), (75, -40), (68, 120), (-68, 120)], seed, 0, amp=.4); c.restore()
FNAME = dict(dahi='दही', paneer='पनीर', anda='अंडा', beej='कद्दू के बीज', alsi='अलसी', akhrot='अखरोट', moongfali='मूंगफली', gajar='गाजर', palak='पालक', badam='बादाम',
             kela='केला', chana='भुना चना', anaj='साबुत अनाज', kaju='काजू', til='तिल', gud='गुड़', doodh='दूध')

def sign_scene(fr, t, T, num, name, symptom, nutrients, t_kami, t_nut, t_khao, foods):
    fr[:] = bg('fff'); s, c = layer()
    if t < t_khao:
        symptom(c, t, T)
    else:
        u = t - t_khao; n = len(foods); xs = [CX + (i - (n - 1) / 2) * (900 / max(n, 1)) for i in range(n)]
        for i, (kind, ts) in enumerate(foods):
            k = back(clamp((t - ts) / .3)); food(c, kind, xs[i], 1070, (1.5 if n <= 3 else 1.15) * k, T, 4100 + 7 * i)
    comp(fr, s)
    title(fr, f'{num}  {name}', t + .2, 0, 106)
    if t > t_kami: pcard(fr, 'कमी', CX, 590, t - t_kami, 58, 2, 0)
    for i, nu in enumerate(nutrients):
        if t > t_nut + .45 * i: pcard(fr, nu, CX + (i - 1) * 320, 700, t - t_nut - .45 * i, 52, 0, (-2, 0, 2)[i])
    if t > t_khao:
        n = len(foods); xs = [CX + (i - (n - 1) / 2) * (900 / max(n, 1)) for i in range(n)]
        pcard(fr, 'खाओ', CX, 840, t - t_khao, 58, 2, 0)
        for i, (kind, ts) in enumerate(foods):
            if t > ts: pcard(fr, FNAME[kind], xs[i], 1290, t - ts, 46 if n > 3 else 54, 0, 0)

def sym_lips(c, t, T): lips(c, CX, 1080, 1.5, T, crack=clamp((t - .6) / .8))
def sym_dandruff(c, t, T):
    girl(c, CX, 1060, 1.35, T, 'sad')
    for j in range(int(14 * clamp((t - .6) / 1.0))): flake(c, 420 + (j * 47) % 240, 880 + (j * 31) % 90, 11, T, 3460 + j)
    for j in range(6):
        ph = (T * .35 + j / 6) % 1; flake(c, 380 + (j * 61) % 330, 1150 + 220 * ph, 10, T, 3480 + j)
def sym_skin(c, t, T):
    blob(c, CX, 1110, 1.5, T, 'sad', scarf=False, seed=21)
    k = clamp((t - .6) / .8)
    for j, (dx, dy) in enumerate(((-90, -10), (80, 20), (-40, 90), (110, -70))):
        for i in range(3): flake(c, CX + dx + i * 16, 1110 + dy + (i % 2) * 12, 9 * k + .1, T, 3500 + j * 3 + i)
    scratch(c, CX + 200, 940, T, k)
def sym_legs(c, t, T):
    moon(c, 860, 820, 60, T); legs2(c, CX, 1050, 1.25, T, shake=clamp((t - .6) / .5))
def sym_grey(c, t, T):
    blob(c, CX, 1130, 1.5, T, 'sad', scarf=False, seed=23); grey_tufts(c, CX, 1110, 1.5, T, clamp((t - .6) / 1.2))

# ---------- scenes
def scene_s1(fr, t, T):   # cover (0-4.95)
    fr[:] = bg('fff'); s, c = layer()
    blob(c, CX, 1130, 1.6, T, 'sad', scarf=False, seed=19)
    comp(fr, s)
    for i, (txt, x, y) in enumerate((('फटे होंठ', 250, 860), ('डैंड्रफ', 830, 860), ('रूखी त्वचा', 240, 1250), ('पैरों में बेचैनी', 820, 1250), ('सफ़ेद बाल', CX, 1360))):
        pcard(fr, f'{i + 1}. {txt}', x, y, t + 2, 50, 0, (-3, 3, 2, -2, 0)[i])
    title(fr, 'शरीर की ये 5 निशानियाँ', t + 2, 0, 96); title2(fr, 'किस चीज़ की कमी है?', t + 2, 3, 96)

def scene_s2(fr, t, T): sign_scene(fr, t, T, 1, 'फटे होंठ', sym_lips, ['विटामिन बी12', 'आयरन', 'ज़िंक'], 3.33, 3.95, 6.8, [('dahi', 7.47), ('paneer', 8.0), ('anda', 8.6), ('beej', 9.3)])
def scene_s3(fr, t, T): sign_scene(fr, t, T, 2, 'बार-बार डैंड्रफ', sym_dandruff, ['ओमेगा-3', 'ज़िंक', 'विटामिन बी6'], 2.23, 2.86, 6.09, [('alsi', 6.74), ('akhrot', 7.2), ('moongfali', 7.9)])
def scene_s4(fr, t, T): sign_scene(fr, t, T, 3, 'रूखी त्वचा', sym_skin, ['ओमेगा-3', 'विटामिन ए', 'विटामिन ई'], 2.72, 3.35, 6.13, [('gajar', 6.77), ('palak', 7.3), ('badam', 7.95)])
def scene_s5(fr, t, T): sign_scene(fr, t, T, 4, 'पैरों में बेचैनी', sym_legs, ['मैग्नीशियम', 'आयरन', 'विटामिन बी1'], 3.62, 4.24, 7.23, [('kela', 7.87), ('chana', 8.4), ('anaj', 9.3)])
def scene_s6(fr, t, T): sign_scene(fr, t, T, 5, 'कम उम्र में सफ़ेद बाल', sym_grey, ['कॉपर', 'आयरन', 'विटामिन बी12'], 2.69, 3.3, 6.09, [('kaju', 6.74), ('til', 7.25), ('gud', 7.95), ('doodh', 8.4)])

def scene_s7(fr, t, T):   # safety (0-7.5)
    fr[:] = bg('fff'); s, c = layer()
    blob(c, 360, 1150, 1.3, T, 'sad' if t < 3.83 else 'happy', scarf=False, seed=25)
    if t > 3.83: test_tube(c, 800, 1120, 1.3 * back(clamp((t - 3.83) / .3)), T)
    comp(fr, s); title(fr, 'बस एक बात', t + .2, 0, 116)
    if t > 1.28: title2(fr, 'एक निशानी, कई वजहें', t - 1.28, 3, 96)
    if t > 5.6: pcard(fr, '2-3 दिखें तो ब्लड टेस्ट', CX, 790, t - 5.6, 56, 2, -2)

def scene_s8(fr, t, T):   # recap
    fr[:] = bg('fff'); s, c = layer()
    blob(c, CX, 1200, 1.45, T, 'happy', scarf=False, seed=27)
    comp(fr, s); title(fr, 'याद रखो', t + .2, 3, 120)
    if t > 1.28: title2(fr, 'शरीर इशारा पहले देता है', t - 1.28, 0, 92)
    if t > 3.53: pcard(fr, 'बीमारी बाद में', CX, 770, t - 3.53, 60, 2, -2)
    if t > 4.95: pcard(fr, 'ये वीडियो उन्हें भेजो', CX, 900, t - 4.95, 56, 0, 1)
