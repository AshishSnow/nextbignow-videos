# ---------- d09 kela fridge (Dietocare, reuses FNH kela audio): banana with a face is the hero
TOTAL = 41.0
YEL, YEL_D, GRN, BLK, FLESH = 'F6D33C', 'C99A12', '9CCB4A', '3A2A1C', 'FFF3CF'

def _banana_pts(L=400, Hh=105):
    """crescent: centre line curves up at the ends (smile), thickness tapers to the tips"""
    N = 24; top = []; bot = []
    for i in range(N + 1):
        u = 2 * i / N - 1; x = L / 2 * u; yc = -95 * u * u
        th = Hh * (1 - u ** 4) ** .6 * .5 + 6
        top.append((x, yc - th)); bot.append((x, yc + th))
    return top + bot[::-1]

def banana(c, x, y, s, T, peel=YEL, mood='happy', seed=9101, spots=0.0, rot=0.0, open_k=0.0):
    """smile-curved banana with a face; open_k>0 = upright half-peeled banana (flesh up, peel petals down)"""
    if s <= .01: return
    shadow(c, x, y + 130 * s, 150 * s)
    c.save(); c.translate(x, y); c.rotate(rot + .04 * math.sin(T * 2.2 + seed)); c.scale(s, s)
    if open_k > 0:
        k = clamp(open_k)
        F = [(-62, 140), (-66, -40), (-52, -150), (-20, -205), (20, -205), (52, -150), (66, -40), (62, 140)]
        F = [(px, py + 120 * (1 - k)) for px, py in F]
        ink(c, FLESH, T, F, seed + 5, 7, amp=.6); _shade(c, wob_pts(F, T, .6, seed + 5), 'FFFBEA', 'E0C680')
        path(c, wob_pts(F, T, .6, seed + 5)); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
        ink(c, peel, T, [(-75, 40), (75, 40), (70, 175), (-70, 175)], seed + 6, 7, amp=.5)
        for j, sx in enumerate((-1, 0, 1)):
            ang = sx * (.25 + .9 * k)
            c.save(); c.translate(sx * 45, 45); c.rotate(math.pi + ang)
            ink(c, peel, T, [(-34, 0), (34, 0), (26, 150), (0, 185), (-26, 150)], seed + 8 + j, 7, amp=.5); c.restore()
        ink(c, '5A4126', T, [(-14, 175), (14, 175), (10, 205), (-10, 205)], seed + 2, 5, amp=.3)
        face2(c, 0, -80 + 120 * (1 - k), .95, mood, T, blink=((int(T * 8) + seed) % 37 == 0))
        c.restore(); return
    P = _banana_pts()
    ink(c, peel, T, P, seed, 8, amp=.7)
    _shade(c, wob_pts(P, T, .7, seed), 'FFFFFF' if peel != BLK else '6A5240', YEL_D if peel == YEL else ('5E8A26' if peel == GRN else '120C08'))
    path(c, wob_pts(P, T, .7, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    c.move_to(-170, -70); c.curve_to(-60, 25, 60, 25, 170, -70); c.set_source_rgba(0, 0, 0, .18); c.set_line_width(5); c.stroke()   # ridge
    ink(c, '5A4126', T, [(190, -112), (232, -150), (246, -136), (204, -98)], seed + 2, 6, amp=.3)   # stem
    ink(c, '2A1E12', T, ellipse_pts(-200, -96, 10, 8, 10), seed + 3, 4, amp=.2)   # tip
    face2(c, 0, -20, 1.05, mood, T, blink=((int(T * 8) + seed) % 37 == 0))
    c.restore()

def flake(c, x, y, r, T, a=1.0, seed=0):
    c.save(); c.translate(x, y); c.rotate(T * .8 + seed)
    for j in range(6):
        c.save(); c.rotate(j * math.pi / 3); c.move_to(0, 0); c.line_to(0, -r)
        c.move_to(0, -r * .55); c.line_to(-r * .25, -r * .8); c.move_to(0, -r * .55); c.line_to(r * .25, -r * .8); c.restore()
    c.set_source_rgba(.25, .6, .9, a); c.set_line_width(max(2, r * .14)); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); c.restore()

def snow(c, T, k=1.0, n=14, y0=700, y1=1500, seed=9150):
    for j in range(n):
        ph = (T * .18 + j / n) % 1
        flake(c, 120 + (j * 137) % 840 + 25 * math.sin(T + j), y0 + (y1 - y0) * ph, 16 + (j % 3) * 8, T, k * .8, seed + j)

def fridge(c, x, y, s, T, door=0.0, seed=9170):
    c.save(); c.translate(x, y); c.scale(s, s)
    ink(c, 'EAF4FB', T, [(-230, -380), (230, -380), (230, 380), (-230, 380)], seed, 8, amp=.6)
    ink(c, None, T, [(-230, -120), (230, -120)], seed + 1, 6, close=False, amp=.4)
    ink(c, 'B8C7D3', T, [(160, -300), (180, -300), (180, -200), (160, -200)], seed + 2, 4, amp=.3)
    ink(c, 'B8C7D3', T, [(160, -60), (180, -60), (180, 80), (160, 80)], seed + 3, 4, amp=.3)
    face2(c, -40, -250, .8, 'happy', T)
    c.restore()

def ship(c, x, y, s, T, seed=9190):
    c.save(); c.translate(x, y + 8 * math.sin(T * 1.5)); c.rotate(.03 * math.sin(T * 1.3)); c.scale(s, s)
    ink(c, '2D6FB0', T, [(-300, 0), (300, 0), (240, 120), (-250, 120)], seed, 8, amp=.6)
    for j, col in enumerate(('E2584F', 'F6D33C', '4FAF6B', 'E0A32B')):
        ink(c, col, T, [(-230 + j * 115, -90), (-130 + j * 115, -90), (-130 + j * 115, 0), (-230 + j * 115, 0)], seed + 1 + j, 6, amp=.4)
    face2(c, 0, 60, .8, 'happy', T)
    c.restore()
    for j in range(3):   # waves
        yy = y + 150 + j * 18
        c.move_to(x - 420, yy)
        for i in range(17): c.line_to(x - 420 + i * 52, yy + 10 * math.sin(i * 1.2 + T * 2 + j))
        c.set_source_rgba(.25, .55, .85, .6 - .15 * j); c.set_line_width(6); c.stroke()

def cells(c, x, y, T, broken=0.0, dark=0.0, seed=9210):
    """zoom-in of peel cells: grid of rounded cells that crack and go dark"""
    import random; R = random.Random(seed)
    for i in range(5):
        for j in range(4):
            cx, cy = x + (i - 2) * 130 + (j % 2) * 30, y + (j - 1.5) * 110
            d = clamp(dark * 1.6 - R.random() * .6)
            col = mix_hex(YEL, '4A3524', d) if 'mix_hex' in globals() else (YEL if d < .5 else '4A3524')
            ink(c, col, T, ellipse_pts(cx, cy, 56, 46, 20), seed + i * 7 + j, 6, amp=.6)
            if broken > R.random():
                ink(c, None, T, [(cx - 20, cy - 30), (cx - 2, cy - 5), (cx - 14, cy + 6), (cx + 12, cy + 32)], seed + 50 + i * 7 + j, 4, close=False, amp=.3)

def appear(t, d=0.0, dur=.45): return back(clamp((t - d) / dur))

# ---------- scenes
def scene_s1(fr, t, T):   # cover / hook (0-4.4)
    fr[:] = bg('fff'); s, c = layer()
    snow(c, T, .6)
    banana(c, CX, 1200, 1.5, T, BLK, 'sad')
    comp(fr, s); title(fr, 'केला फ्रिज में', t + 2, 0, 116); title2(fr, '= खराब?', t + 2, 3, 124)
    if t > 3.3: pcard(fr, 'फेंकने वाले हो?', CX, 790, t - 3.3, 52, 2, -2)

def scene_s2(fr, t, T):   # wait! outside black, inside fresh (4.4-9.7)
    fr[:] = bg('fff'); s, c = layer()
    ok = ease((t - 2.4) / 1.2)
    banana(c, CX, 1180, 1.45, T, BLK, 'happy' if ok > .5 else 'squint', open_k=ok if ok > 0 else 0.0)
    comp(fr, s); title(fr, 'रुको!', t + .2, 0, 130)
    if t > .6: title2(fr, 'बाहर से काला', t - .6, 0, 100)
    if t > 3.4: pcard(fr, 'अंदर से एकदम ताज़ा', CX, 790, t - 3.4, 56, 2, -2)

def scene_s3(fr, t, T):   # cold hurts only the peel: cells break, enzyme darkens (9.7-16.2)
    fr[:] = bg('fff'); s, c = layer()
    snow(c, T, 1.0, n=10, y0=860, y1=980)
    cells(c, CX, 1090, T, broken=ease((t - 2.8) / 1.6), dark=ease((t - 4.8) / 1.5))
    comp(fr, s); title(fr, 'ठंड सिर्फ़ छिलके को', t + .2, 0, 96)
    if t > 1.2: title2(fr, 'चोट पहुँचाती है', t - 1.2, 3, 100)
    if t > 2.9: pcard(fr, 'कोशिकाएँ टूटती हैं', CX, 770, t - 2.9, 50, 0, -2)
    if t > 4.9: pcard(fr, 'एंज़ाइम = काला', CX, 1360, t - 4.9, 50, 2, 2)

def scene_s4(fr, t, T):   # inside firm, sweet; ripens slowly, +2-3 days (16.2-24.4)
    fr[:] = bg('fff'); s, c = layer()
    if t < 4.1:
        banana(c, CX, 1180, 1.4, T, BLK, 'happy', open_k=1.0)
        for j in range(3): star(c, CX - 260 + j * 260, 900 + 20 * math.sin(T * 2 + j), 30 * appear(t, .3 + .3 * j)) if 'star' in globals() else None
        comp(fr, s); title(fr, 'अंदर से', t + .2, 0, 116); title2(fr, 'सख़्त, मीठा, ठीक', t - .6, 3, 100)
    else:
        u = t - 4.1
        banana(c, 380, 1200, .95, T, BLK, 'happy')
        calendar(c, 790, 1140, .7 * appear(u, .2) + .01, T, min(3, 1 + int(u * 1.2)))
        snow(c, T, .5, n=8, y0=700, y1=1500)
        comp(fr, s); title(fr, 'ठंड में धीरे पकता', u + .2, 0, 100); title2(fr, '2-3 दिन ज़्यादा चलता', u - .6, 3, 96)

def scene_s5(fr, t, T):   # mistake: raw green banana in the fridge (24.4-30.1)
    fr[:] = bg('fff'); s, c = layer()
    fridge(c, 300, 1120, .68, T)
    banana(c, 760, 1160, .95, T, GRN, 'sad' if t > 3.8 else 'happy', seed=9131)
    if t > 1.9: big_x(c, 300, 1120, 220 * appear(t, 1.9), appear(t, 1.9))
    comp(fr, s); title(fr, 'बस एक गलती मत करना', t + .2, 0, 92)
    if t > 1.8: title2(fr, 'कच्चा हरा केला', t - 1.8, 3, 108)
    if t > 4.2: pcard(fr, 'फिर पकता ही नहीं', CX, 790, t - 4.2, 54, 2, -2)

def scene_s6(fr, t, T):   # ships at ~13 degrees (30.1-35.6)
    fr[:] = bg('fff'); s, c = layer()
    ship(c, CX, 1180, 1.0, T)
    thermo(c, 900, 900, .9, .45 * ease((t - 1.2) / 1.0), T)
    if t > 3.6: snow(c, T, ease((t - 3.6) / .6), n=10, y0=760, y1=1100)
    comp(fr, s); title(fr, 'जहाज़ में भी', t + .2, 0, 112); title2(fr, 'करीब 13°C पर', t - .6, 3, 112)
    if t > 3.6: pcard(fr, 'ज़्यादा ठंड = छिलका काला', CX, 790, t - 3.6, 50, 0, -2)

def scene_s7(fr, t, T):   # payoff (35.6-41)
    fr[:] = bg('fff'); s, c = layer()
    banana(c, 330, 1200, .9, T, BLK, 'happy', rot=-.2)
    banana(c, 760, 1200, .9, T, BLK, 'happy', open_k=ease((t - 2.2) / 1.0) + .001, seed=9141, rot=.1)
    comp(fr, s); title(fr, 'काला केला मत फेंकना', t + .2, 0, 96)
    if t > 2.3: title2(fr, 'छिलका काला, केला ज़िंदा!', t - 2.3, 3, 88)
