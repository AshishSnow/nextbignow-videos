
# ---------- 108 balgam: 6 foods. heroes = the foods themselves with faces; balgam guard = small slime character
TOTAL = 78.0
BGC = dict(s1='4C9A2A', s2='E9893A', s3='3A8FD1', s4='3A3F8F', s5='D9533C', s6='E0617A', s7='2E9E6B', s8='9C5BB8', s9='17756B', s10='B03A2E', s11='1F8A8A')

def guard(c, x, y, s, T, mood='happy', seed=9601, cap=True, whistle=0.0):
    """balgam chaukidar: a lime slime blob with a guard cap"""
    if s <= .01: return
    shadow(c, x, y + 120 * s, 100 * s)
    c.save(); c.translate(x, y); c.scale(s, s * (1 + .05 * math.sin(T * 5 + seed)))
    P = [((105 + 8 * math.sin(a * 3 + T * 2 + seed)) * math.cos(a), (100 + 10 * math.sin(a * 4 + T * 3)) * math.sin(a) * (1.1 if math.sin(a) > 0 else 1)) for a in [i * 6.283 / 36 for i in range(36)]]
    ink(c, 'B9D85A', T, P, seed, 8, amp=.8); _shade(c, wob_pts(P, T, .8, seed), 'E4F59A', '6E8F1E')
    path(c, wob_pts(P, T, .8, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    ink(c, 'D8EE84', T, [(70, 95), (85, 95), (80, 150), (74, 150)], seed + 5, 4, amp=.3)          # drip
    if cap:
        ink(c, '2C3E70', T, [(-75, -88), (75, -88), (62, -138), (-62, -138)], seed + 1, 6, amp=.4)
        ink(c, '1B2A50', T, [(-95, -88), (95, -88), (95, -72), (-95, -72)], seed + 2, 5, amp=.3)
        ink(c, 'F2C94C', T, ellipse_pts(0, -112, 16, 14, 16), seed + 3, 4, amp=.3)
    face2(c, 0, 0, 1.15, mood, T, blink=((int(T * 8) + seed) % 37 == 0))
    if whistle > 0:
        ink(c, 'C0C7D0', T, [(20, 32), (60, 30), (62, 48), (22, 50)], seed + 6, 4, amp=.3)
        for j in range(3):
            a = -.6 + j * .5; c.move_to(80 + 20 * math.cos(a), 40 + 20 * math.sin(a)); c.line_to(80 + (50 + 10 * math.sin(T * 12)) * math.cos(a), 40 + (50 + 10 * math.sin(T * 12)) * math.sin(a))
        c.set_source_rgb(*INK); c.set_line_width(6); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    c.restore()

def slime(c, x, y, r, T, seed=9631):
    P = [(x + r * (1 + .15 * math.sin(a * 3 + T * 3 + seed)) * math.cos(a), y + r * (1 + .15 * math.sin(a * 2 + T * 2)) * math.sin(a)) for a in [i * 6.283 / 18 for i in range(18)]]
    ink(c, 'C3DE66', T, P, seed, 5, amp=.5)

def can(c, x, y, s, T, mood='angry', seed=9641, fizz=1.0):
    if s <= .01: return
    shadow(c, x, y + 170 * s, 80 * s); c.save(); c.translate(x, y); c.scale(s, s)
    B = [(-80, -150), (80, -150), (85, 160), (-85, 160)]
    ink(c, 'C0392B', T, B, seed, 8, amp=.5); _shade(c, wob_pts(B, T, .5, seed), 'F06A5A', '7A1A12')
    path(c, wob_pts(B, T, .5, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    ink(c, 'C9CED6', T, [(-70, -150), (70, -150), (60, -180), (-60, -180)], seed + 1, 6, amp=.3)
    ink(c, 'FFFFFF', T, [(-82, 70), (82, 60), (84, 90), (-84, 100)], seed + 2, 4, amp=.5)
    face2(c, 0, -20, 1.1, mood, T, blink=((int(T * 8) + seed) % 41 == 0)); c.restore()
    if fizz > 0:
        for j in range(7):
            ph = (T * .9 + j / 7) % 1; bx = x + (j - 3) * 18 * s + 10 * math.sin(T * 4 + j)
            c.arc(bx, y - 190 * s - 160 * ph * s, (5 + 5 * (j % 3)) * s, 0, 6.29); c.set_source_rgba(1, 1, 1, .85 * (1 - ph) * fizz); c.fill()

def choco(c, x, y, s, T, mood='squint', seed=9661, rot=-.08):
    if s <= .01: return
    shadow(c, x, y + 190 * s, 120 * s); c.save(); c.translate(x, y); c.rotate(rot + .05 * math.sin(T * 2)); c.scale(s, s)
    ink(c, 'C9A227', T, [(-125, 40), (125, 40), (125, 190), (-125, 190)], seed + 9, 7, amp=.5)        # gold wrapper below
    ink(c, '3E6FB0', T, [(-128, 80), (128, 80), (128, 190), (-128, 190)], seed + 10, 6, amp=.5)
    B = [(-120, -180), (120, -180), (120, 60), (-120, 60)]
    ink(c, '6B3A1E', T, B, seed, 8, amp=.5); _shade(c, wob_pts(B, T, .5, seed), 'A0603A', '3A1C0C')
    path(c, wob_pts(B, T, .5, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    for gx in (-40, 40): c.move_to(gx, -175); c.line_to(gx, 55)
    for gy in (-100, -20): c.move_to(-115, gy); c.line_to(115, gy)
    c.set_source_rgba(.2, .09, .03, .7); c.set_line_width(5); c.stroke()
    face2(c, 0, -60, 1.15, mood, T, blink=((int(T * 8) + seed) % 37 == 0)); c.restore()

def khajur(c, x, y, s, T, mood='happy', seed=9681, rot=.3):
    if s <= .01: return
    shadow(c, x, y + 80 * s, 70 * s); c.save(); c.translate(x, y); c.rotate(rot + .08 * math.sin(T * 3 + seed)); c.scale(s, s)
    P = ellipse_pts(0, 0, 70, 110, 36)
    ink(c, '7A3B1A', T, P, seed, 7, amp=.7); _shade(c, wob_pts(P, T, .7, seed), 'B5683A', '3E1A08')
    ink(c, None, T, [(-30, -70), (-20, 0), (-34, 70)], seed + 1, 4, close=False, amp=.6)
    face2(c, 0, 0, .8, mood, T); c.restore()

def tomato(c, x, y, s, T, mood='angry', seed=9701):
    if s <= .01: return
    shadow(c, x, y + 130 * s, 110 * s); c.save(); c.translate(x, y); c.scale(s, s * (1 + .04 * math.sin(T * 5)))
    P = [((125 + 8 * math.sin(a * 5)) * math.cos(a), 110 * math.sin(a)) for a in [i * 6.283 / 40 for i in range(40)]]
    ink(c, 'E2382B', T, P, seed, 8, amp=.7); _shade(c, wob_pts(P, T, .7, seed), 'FF8A70', '8A140C')
    path(c, wob_pts(P, T, .7, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    L = []
    for j in range(10):
        a = -math.pi / 2 + j * math.pi / 5; r = 70 if j % 2 == 0 else 22; L.append((r * math.cos(a) * 1.0, -100 + r * math.sin(a) * .45))
    ink(c, '3E8E4A', T, L, seed + 1, 5, amp=.5)
    ink(c, '2E6B36', T, [(-6, -118), (6, -118), (8, -160), (-4, -160)], seed + 2, 4, amp=.3)
    face2(c, 0, 10, 1.15, mood, T, blink=((int(T * 8) + seed) % 37 == 0)); c.restore()

def ketchup(c, x, y, s, T, mood='angry', seed=9721):
    if s <= .01: return
    shadow(c, x, y + 160 * s, 70 * s); c.save(); c.translate(x, y); c.rotate(.06 * math.sin(T * 3)); c.scale(s, s)
    B = [(-70, -90), (-50, -130), (50, -130), (70, -90), (75, 150), (-75, 150)]
    ink(c, 'C8241A', T, B, seed, 8, amp=.5); _shade(c, wob_pts(B, T, .5, seed), 'F0604A', '701008')
    path(c, wob_pts(B, T, .5, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    ink(c, 'FFFFFF', T, [(-40, -130), (40, -130), (30, -185), (-30, -185)], seed + 1, 6, amp=.3)
    ink(c, 'FFFFFF', T, [(-60, 60), (60, 60), (60, 115), (-60, 115)], seed + 2, 4, amp=.4)
    face2(c, 0, -20, 1.0, mood, T); c.restore()

def icecream(c, x, y, s, T, mood='squint', seed=9741, melt=1.0):
    if s <= .01: return
    shadow(c, x, y + 200 * s, 70 * s); c.save(); c.translate(x, y); c.rotate(.05 * math.sin(T * 2.5)); c.scale(s, s)
    C = [(-85, 0), (85, 0), (0, 200)]
    ink(c, 'E3A858', T, C, seed, 8, amp=.5); _shade(c, wob_pts(C, T, .5, seed), 'FFD08A', '9A6020')
    for j in range(-2, 3): c.move_to(-70 + j * 30, 10); c.line_to(10 + j * 30, 170)
    c.set_source_rgba(.55, .32, .1, .7); c.set_line_width(4); c.stroke()
    S2 = ellipse_pts(0, -150, 85, 75, 30); ink(c, 'F7B2C4', T, S2, seed + 1, 7, amp=.8); _shade(c, wob_pts(S2, T, .8, seed + 1), 'FFE0EA', 'C76A86')
    S1 = [((100 + 7 * math.sin(a * 6 + T * 2)) * math.cos(a), -20 + (85 + 6 * math.sin(a * 5)) * math.sin(a) * (1.0 if math.sin(a) < 0 else .45)) for a in [i * 6.283 / 36 for i in range(36)]]
    ink(c, 'FFF3D6', T, S1, seed + 2, 7, amp=.8); _shade(c, wob_pts(S1, T, .8, seed + 2), 'FFFFFF', 'C9B58A')
    if melt > 0:
        for j, dx in enumerate((-60, 10, 70)):
            L = 25 + 25 * (.5 + .5 * math.sin(T * 1.5 + j * 2)) * melt
            ink(c, 'FFF3D6', T, [(dx - 9, 10), (dx + 9, 10), (dx + 7, 10 + L), (dx - 7, 10 + L)], seed + 3 + j, 4, amp=.3)
    face2(c, 0, -40, 1.0, mood, T, blink=((int(T * 8) + seed) % 37 == 0)); c.restore()

def samosa2(c, x, y, s, T, mood='squint', seed=9761):
    if s <= .01: return
    shadow(c, x, y + 120 * s, 110 * s); c.save(); c.translate(x, y); c.scale(s, s * (1 + .04 * math.sin(T * 4)))
    P = [(0, -150), (150, 110), (-150, 110)]
    ink(c, 'E7A64B', T, P, seed, 8, amp=.9); _shade(c, wob_pts(P, T, .9, seed), 'FFD58A', '9A5A12')
    path(c, wob_pts(P, T, .9, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    for j in range(6): c.arc(-70 + j * 28, 75 - (j % 2) * 14, 6, 0, 6.28); c.set_source_rgba(.62, .36, .1, 1); c.fill()
    face2(c, 0, 20, 1.05, mood, T); c.restore()
    for j in range(3):                                               # oil shine drops
        ph = (T * .8 + j / 3) % 1; c.arc(x + (j - 1) * 80 * s, y + 120 * s + 30 * ph * s, 8 * s, 0, 6.29); c.set_source_rgba(1, .85, .3, .8 * (1 - ph)); c.fill()

def pakoda(c, x, y, s, T, seed=9781):
    P = [(x + s * (60 + 14 * math.sin(a * 6 + seed)) * math.cos(a), y + s * (45 + 10 * math.sin(a * 5)) * math.sin(a)) for a in [i * 6.283 / 24 for i in range(24)]]
    ink(c, 'C98A2E', T, P, seed, 6, amp=.8)

def makhana(c, x, y, s, T, mood='happy', seed=9801):
    if s <= .01: return
    shadow(c, x, y + 90 * s, 90 * s); c.save(); c.translate(x, y); c.scale(s, s * (1 + .05 * math.sin(T * 5 + 1)))
    P = [((95 + 12 * math.sin(a * 7 + seed)) * math.cos(a), (85 + 10 * math.sin(a * 6)) * math.sin(a)) for a in [i * 6.283 / 40 for i in range(40)]]
    ink(c, 'FBF6EA', T, P, seed, 7, amp=.9); _shade(c, wob_pts(P, T, .9, seed), 'FFFFFF', 'C9BFA6')
    for (bx, by, r) in ((-50, -40, 14), (45, -50, 11), (55, 40, 13), (-40, 45, 10)):
        c.arc(bx, by, r, 0, 6.29); c.set_source_rgba(.55, .32, .2, .55); c.fill()
    face2(c, 0, 5, 1.0, mood, T); c.restore()

def kcup(c, x, y, s, T, mood='angry', seed=9821, dark=True, steam_k=1.0):
    """kadak chai kulhad-style cup with face"""
    if s <= .01: return
    shadow(c, x, y + 140 * s, 110 * s); c.save(); c.translate(x, y); c.scale(s, s)
    B = [(-120, -110), (120, -110), (95, 130), (-95, 130)]
    ink(c, 'B5562C', T, B, seed, 8, amp=.6); _shade(c, wob_pts(B, T, .6, seed), 'E08A5A', '6A2A10')
    path(c, wob_pts(B, T, .6, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    ink(c, '5A2E12' if dark else 'C98A55', T, ellipse_pts(0, -108, 112, 20, 26), seed + 1, 5, amp=.3)
    face2(c, 0, 15, 1.1, mood, T, blink=((int(T * 8) + seed) % 37 == 0)); c.restore()
    if steam_k > 0: steam(c, x, y - 140 * s, T, 2)

def wglass(c, x, y, s, T, mood='happy', seed=9841, col='BFE6F5', lemon_=False):
    jglass(c, x, y, s, T, col=col, mood=mood, seed=seed)
    if lemon_:
        c.arc(x + 80 * s, y - 110 * s, 34 * s, 0, 6.29); c.set_source_rgb(*h2('F5E663')[:3]); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
        for j in range(6):
            a = j * 1.047; c.move_to(x + 80 * s, y - 110 * s); c.line_to(x + 80 * s + 28 * s * math.cos(a), y - 110 * s + 28 * s * math.sin(a))
        c.set_source_rgba(1, 1, 1, .8); c.set_line_width(3); c.stroke()

def neck(c, x, y, s, T, acid=0.0, gunk=0.0, night=0.0, seed=9861):
    """side figure: food pipe from the stomach up to the throat; acid rises, gunk at the top"""
    c.save(); c.translate(x, y); c.scale(s, s)
    stomach(c, 40, 230, .85, T, 'sad' if acid > .3 else 'happy')
    tube = [(-30, -360), (30, -360), (30, 80), (-30, 80)]
    ink(c, 'F6B3BE', T, tube, seed, 7, amp=.5)
    ink(c, 'F7C9D0', T, ellipse_pts(0, -380, 95, 50, 24), seed + 1, 7, amp=.6)          # throat bulb
    if acid > 0:
        top = 80 - 440 * acid
        ink(c, 'D7F25A', T, [(-24, 80), (24, 80), (24, top), (-24, top)], seed + 2, 0, amp=.4)
        for j in range(3):
            ph = (T * 1.4 + j / 3) % 1; acid_drop(c, (j - 1) * 14, 60 - (440 * acid) * ph, 1.0, T, seed + 3 + j)
    if gunk > 0:
        for j in range(5):
            a = j * 1.256 + .3; slime(c, 60 * math.cos(a), -380 + 30 * math.sin(a), 20 * gunk, T, seed + 10 + j)
    c.restore()

def item_scene(fr, t, T, key, num, name, t_name, villain, why, swap_txt, t_swap, hero, t_hero, size2=110):
    """numbered food scene: villain big on the left, X on swap, hero pops in on the right"""
    fr[:] = bg(BGC[key]); s, c = layer()
    k_out = ease(clamp((t - t_swap) / .5))
    vx, vs = lerp(CX, 290, k_out), lerp(1.25, .8, k_out)
    villain(c, vx, 1190 - 40 * k_out, vs * back(clamp((t - t_name + .2) / .35)) + .01)
    if t > t_swap: big_x(c, 290, 1150, 210, back(clamp((t - t_swap) / .3)))
    if t > t_hero: hero(c, 790, 1180, back(clamp((t - t_hero) / .35)) + .01)
    comp(fr, s)
    badge_txt = f'नंबर {num}'
    title(fr, badge_txt, t + .2, 0, 120)
    if t > t_name: title2(fr, name, t - t_name, 3, size2)
    for i, (tt, txt) in enumerate(why):
        if t > tt and t < t_swap: pcard(fr, txt, CX, 800 + 105 * i, t - tt, 50, 2 * (i % 2), (-2, 2)[i % 2])
    if t > t_swap: pcard(fr, swap_txt, CX, 800, t - t_swap, 54, 0, -1.5)

# ---------- scenes
def scene_s1(fr, t, T):   # hook (0-3.3)
    fr[:] = bg(BGC['s1']); s, c = layer()
    guard(c, CX, 1150, 1.45, T, 'sad', cap=False)
    can(c, 210, 1240, .55, T, 'angry', fizz=1); choco(c, 870, 1230, .5, T, 'angry', rot=.15)
    tomato(c, 240, 930, .45, T, 'angry'); kcup(c, 850, 930, .45, T, 'angry')
    comp(fr, s); title(fr, 'सुबह गले में बलगम?', t + 2, 0, 104); title2(fr, 'ये 6 चीज़ें कम करो!', t + 2, 3, 104)

def scene_s2(fr, t, T):   # morning throat clearing (0-5.5)
    fr[:] = bg(BGC['s2']); s, c = layer()
    if t < 2.8:
        sun(c, 860, 900, 80, T); alarm(c, 230, 930, .6, T, ring=1.0)
        neck(c, 560, 1170, .78, T, gunk=1.0)
        for j in range(3):                                   # "ahem" lines
            a = -.5 + j * .5; c.move_to(680 + 40 * math.cos(a), 870 + 40 * math.sin(a)); c.line_to(680 + 90 * math.cos(a), 870 + 90 * math.sin(a))
        c.set_source_rgb(*INK); c.set_line_width(8); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
        comp(fr, s); title(fr, 'हर सुबह', t + .2, 0, 120); title2(fr, 'गला साफ़ करना पड़ता है?', t - .4, 3, 96)
    else:
        u = t - 2.8
        kk = back(clamp(u / .4)); thali(c, CX, 1200, 1.15, T, k=kk)
        if u > .3:
            samosa2(c, 400, 1150, .35, T, 'squint'); tomato(c, 560, 1110, .3, T, 'squint'); choco(c, 700, 1150, .25, T, 'squint', rot=.3)
        magnifier(c, 780, 1050, .9 * back(clamp((u - .6) / .35)) + .01, T)
        comp(fr, s); title(fr, 'वजह?', u + .2, 0, 120); title2(fr, 'आपकी थाली में छुपी', u - .4, 3, 104)

def scene_s3(fr, t, T):   # balgam = guard (0-6.75)
    fr[:] = bg(BGC['s3']); s, c = layer()
    irritant = clamp((t - 3.4) / .4)
    guard(c, 330 if t > 3.3 else CX, 1180, 1.15 if t > 3.3 else 1.4, T, 'angry' if t > 3.4 else 'happy', whistle=1.0 if t > 3.4 else 0)
    if t > 3.4:
        chilli(c, 820, 1100, .8 * back(irritant) + .01, T, 'angry', rot=.4)
    if t > 5.2:
        for j in range(5):
            k = back(clamp((t - 5.2 - .12 * j) / .3)); slime(c, 180 + j * 90, 1380 - (j % 2) * 40, 30 * k + .1, T, 9900 + j)
    comp(fr, s)
    title(fr, 'बलगम दुश्मन नहीं', t + .2, 0, 104)
    if t > 1.8: title2(fr, 'गले का चौकीदार', t - 1.8, 3, 112)
    if t > 3.4: pcard(fr, 'गला परेशान = और बलगम', CX, 820, t - 3.4, 50, 2, -2)

def scene_s4(fr, t, T):   # acid at night (0-6.2)
    fr[:] = bg(BGC['s4']); s, c = layer()
    moon(c, 870, 880, 70, T)
    for j in range(5): star(c, 150 + j * 170, 820 + (j % 2) * 60, 10, 'FFE9A8')
    acid = clamp((t - 2.1) / 3.6)
    neck(c, 480, 1180, .82, T, acid=acid, gunk=clamp((t - 4.8) / .6))
    comp(fr, s)
    title(fr, 'सबसे बड़ा कारण?', t + .2, 0, 108)
    if t > 2.1: title2(fr, 'पेट का एसिड', t - 2.1, 3, 120)
    if t > 3.45: pcard(fr, 'रात को गले तक', 820, 1150, t - 3.45, 46, 2, 3)

def scene_s5(fr, t, T):
    item_scene(fr, t, T, 's5', 6, 'कोल्ड ड्रिंक', .9, lambda c, x, y, k: can(c, x, y, k, T, 'angry'),
               [(2.0, 'गैस पेट फुलाती है'), (3.7, 'एसिड ऊपर धकेलती है')], 'जगह: सादा नींबू पानी', 5.75,
               lambda c, x, y, k: wglass(c, x, y, k * 1.0, T, 'happy', col='F2EB8A', lemon_=True), 6.1)

def scene_s6(fr, t, T):
    item_scene(fr, t, T, 's6', 5, 'चॉकलेट', 1.2, lambda c, x, y, k: choco(c, x, y, k, T, 'squint'),
               [(2.0, 'पेट का दरवाज़ा ढीला')], 'मीठा चाहिए? 2 खजूर', 4.5,
               lambda c, x, y, k: (khajur(c, x - 70, y, k, T, 'happy', rot=.3), khajur(c, x + 80, y + 30, k * .9, T, 'happy', seed=9691, rot=-.25)), 5.48)

def scene_s7(fr, t, T):
    item_scene(fr, t, T, 's7', 4, 'टमाटर और केचप', 1.1, lambda c, x, y, k: (tomato(c, x - 70 * k, y + 40, k * .85, T, 'angry'), ketchup(c, x + 120 * k, y - 20, k * .75, T, 'angry')),
               [(2.8, 'पहले से खट्टे'), (3.6, '+ ऊपर से एसिड')], 'रात को कम, हरी चटनी लो', 4.9,
               lambda c, x, y, k: bowl(c, x, y + 40, k * 1.1, T, liquid='4FA845'), 6.55, size2=100)

def scene_s8(fr, t, T):
    item_scene(fr, t, T, 's8', 3, 'आइसक्रीम', 1.5, lambda c, x, y, k: icecream(c, x, y - 40, k, T, 'squint'),
               [(2.35, 'ठंडी, मीठी, गाढ़ी'), (4.25, 'गला फ़ौरन चिपचिपा')], 'जगह: कोई मीठा फल', 5.9,
               lambda c, x, y, k: apple(c, x, y, k * .95, T, 'happy'), 6.3)

def scene_s9(fr, t, T):
    def vil(c, x, y, k):
        samosa2(c, x - 30 * k, y, k, T, 'squint')
        if k > .3:
            pakoda(c, x + 150 * k, y + 110 * k, k * .8, T); pakoda(c, x - 190 * k, y + 120 * k, k * .7, T, seed=9791)
    item_scene(fr, t, T, 's9', 2, 'समोसा, पकोड़े', 1.2, vil,
               [(2.45, 'तला खाना देर से पचता'), (4.55, 'एसिड बढ़ाता है')], 'चाय के साथ: भुना मखाना', 6.0,
               lambda c, x, y, k: makhana(c, x, y, k * 1.05, T, 'happy'), 6.4)

def scene_s10(fr, t, T):   # #1 kadak chai (0-11.34)
    fr[:] = bg(BGC['s10']); s, c = layer()
    t_swap = 8.6; k_out = ease(clamp((t - t_swap) / .5))
    vx, vs = lerp(CX, 290, k_out), lerp(1.3, .8, k_out)
    kcup(c, vx, 1180 - 40 * k_out, vs * back(clamp((t - .9) / .35)) + .01, T, 'angry' if t < t_swap else 'squint')
    if 5.65 < t < t_swap:
        for j in range(4):
            k = back(clamp((t - 5.65 - .1 * j) / .3)); slime(c, 820 + (j % 2) * 70, 1130 + j * 60, 26 * k + .1, T, 9950 + j)
    if t > t_swap:
        c.save(); c.translate(250, 1090)
        for j in range(2): kcup(c, j * 90, j * 40, .32, T, 'happy', seed=9830 + j, steam_k=0)
        c.restore()
    if t > 9.8: wglass(c, 790, 1180, back(clamp((t - 9.8) / .35)) + .01, T, 'happy', col='D8F0FA')
    comp(fr, s)
    title(fr, 'नंबर 1', t + .2, 0, 120)
    if t > 1.2: title2(fr, 'दिन भर कड़क चाय', t - 1.2, 3, 104)
    W_ = [(2.9, 'एसिड बढ़ाती है'), (4.3, 'गला सुखाती है'), (5.65, 'सूखा गला = गाढ़ा बलगम')]
    for i, (tt, txt) in enumerate(W_):
        if tt < t < t_swap: pcard(fr, txt, CX, 800 + 100 * i, t - tt, 48, 2 * (i % 2), (-2, 2)[i % 2])
    if t > t_swap: pcard(fr, 'दिन में 2 कप', CX, 800, t - t_swap, 54, 0, -1.5)
    if t > 9.8: pcard(fr, 'बाकी गुनगुना पानी', CX, 905, t - 9.8, 50, 2, 2)

def scene_s11(fr, t, T):   # 3-hour gap outro (0-7.28)
    fr[:] = bg(BGC['s11']); s, c = layer()
    if t < 5.1:
        thali(c, 250, 1200, .7, T, k=1.0)
        clock(c, CX, 1050, 110, T, back(clamp((t - 1.3) / .35)))
        bed(c, 820, 1230, .55, T) if t > 2.0 else None
        if t > 2.0: moon(c, 880, 980, 45, T)
        comp(fr, s); title(fr, 'एक आदत', t + .2, 0, 120)
        if t > 1.3: title2(fr, 'खाने के 3 घंटे बाद नींद', t - 1.3, 3, 96)
    else:
        u = t - 5.1
        sun(c, 860, 920, 85, T)
        guard(c, CX, 1190, 1.2 * back(clamp(u / .35)) + .01, T, 'happy', cap=False)
        sparkles(c, CX, 1150, T, 6, 260)
        comp(fr, s); title(fr, 'सुबह गला', u + .2, 0, 120); title2(fr, 'ख़ुद हल्का!', u - .3, 3, 120)
