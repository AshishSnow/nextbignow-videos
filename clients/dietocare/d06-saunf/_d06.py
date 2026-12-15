
# ---------- d06 saunf + ajwain for bloating: saunf seed + ajwain seed are the heroes; balloon tummy; dost on the side
TOTAL = 31.2
import random

def saunf(c, x, y, s, T, mood='happy', seed=7201, rot=-.25):
    """long ridged green fennel seed with a face"""
    if s <= .01: return
    shadow(c, x, y + 170 * s, 70 * s); c.save(); c.translate(x, y); c.rotate(rot + .08 * math.sin(T * 3 + seed)); c.scale(s, s)
    P = ellipse_pts(0, 0, 62, 160, 40)
    ink(c, '8DB255', T, P, seed, 8, amp=.7); _shade(c, wob_pts(P, T, .7, seed), 'C4E08A', '4E6E22')
    for dx in (-30, 0, 30): c.move_to(dx * .8, -145); c.curve_to(dx * 1.3, -50, dx * 1.3, 50, dx * .8, 145)
    c.set_source_rgba(.25, .38, .1, .65); c.set_line_width(5); c.stroke()
    path(c, wob_pts(P, T, .7, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    c.move_to(0, -160); c.line_to(8, -195); c.set_source_rgb(*h2('5A7A2A')[:3]); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    face2(c, 0, 0, .9, mood, T, blink=((int(T * 8) + seed) % 37 == 0)); c.restore()

def ajwain(c, x, y, s, T, mood='happy', seed=7221, rot=.3):
    """small round-oval brown carom seed with stripes + face"""
    if s <= .01: return
    shadow(c, x, y + 110 * s, 70 * s); c.save(); c.translate(x, y); c.rotate(rot + .1 * math.sin(T * 3.5 + seed)); c.scale(s, s)
    P = ellipse_pts(0, 0, 85, 105, 36)
    ink(c, 'A87A44', T, P, seed, 8, amp=.7); _shade(c, wob_pts(P, T, .7, seed), 'D8AE74', '5E3E18')
    for dx in (-45, -15, 15, 45): c.move_to(dx * .7, -95); c.curve_to(dx, -30, dx, 30, dx * .7, 95)
    c.set_source_rgba(.95, .9, .75, .7); c.set_line_width(5); c.stroke()
    path(c, wob_pts(P, T, .7, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    face2(c, 0, 5, .85, mood, T, blink=((int(T * 8) + seed) % 41 == 0)); c.restore()

def tummy(c, x, y, s, T, puff=1.0, mood='sad', seed=7241, gas=0.0):
    """round balloon belly character: puff 1 = big tight balloon with a knot, 0 = calm"""
    if s <= .01: return
    R = 150 + 60 * puff + 6 * math.sin(T * 4) * puff
    shadow(c, x, y + R * s + 10 * s, R * .7 * s); c.save(); c.translate(x, y); c.scale(s, s)
    P = ellipse_pts(0, 0, R, R * .95, 44)
    ink(c, 'F4B8C4', T, P, seed, 8, amp=.8); _shade(c, wob_pts(P, T, .8, seed), 'FFE0E6', 'C0607A')
    path(c, wob_pts(P, T, .8, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    if puff > .4:
        c.arc(-R * .45, -R * .45, R * .12, 0, 6.29); c.set_source_rgba(1, 1, 1, .7); c.fill()
        for j in range(3):                                          # tight stress lines
            a = -2.3 + j * .25; c.move_to((R + 15) * math.cos(a), (R + 15) * math.sin(a)); c.line_to((R + 45) * math.cos(a), (R + 45) * math.sin(a))
        c.set_source_rgb(*INK); c.set_line_width(6); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    face2(c, 0, 10, 1.2, mood, T); c.restore()
    if gas > 0:
        for j in range(4):
            ph = (T * .9 + j / 4) % 1; gx = x + (R + 30) * s + 140 * ph; gy = y + 40 * s - 60 * ph + (j - 1.5) * 30
            c.arc(gx, gy, (14 + 20 * ph) * s, 0, 6.29); c.set_source_rgba(.75, .85, .55, .7 * (1 - ph) * gas); c.fill()

def dabba(c, x, y, s, T, k=1.0, seed=7261):
    """steel masala tin full of mixed seeds"""
    c.save(); c.translate(x, y); c.scale(s, s)
    ink(c, 'D9DEE3', T, [(-120, -70), (120, -70), (110, 90), (-110, 90)], seed, 8, amp=.5)
    _shade(c, wob_pts([(-120, -70), (120, -70), (110, 90), (-110, 90)], T, .5, seed), 'FFFFFF', '8A95A0')
    ink(c, 'B9C1C9', T, ellipse_pts(0, -70, 120, 22, 24), seed + 1, 6, amp=.4)
    R = random.Random(seed)
    for j in range(int(26 * k)):
        px, py = R.uniform(-95, 95), -72 + R.uniform(-12, 12)
        c.save(); c.translate(px, py); c.rotate(R.uniform(0, 3)); c.scale(1, .45 if j % 2 else .7)
        c.arc(0, 0, 11 if j % 2 else 8, 0, 6.29); c.restore()
        c.set_source_rgb(*h2('8DB255' if j % 2 else 'A87A44')[:3]); c.fill()
    c.restore()

def spoon2(c, x, y, s, T, rot=-.4, full=True):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    ink(c, 'C9CED6', T, [(-8, 0), (8, 0), (6, 200), (-6, 200)], 7281, 5, amp=.3)
    ink(c, 'D9DEE3', T, ellipse_pts(0, -40, 48, 60, 24), 7282, 6, amp=.4)
    if full:
        for j in range(7): c.arc(-22 + (j % 4) * 14, -50 + (j // 4) * 20, 8, 0, 6.29); c.set_source_rgb(*h2('8DB255' if j % 2 else 'A87A44')[:3]); c.fill()
    c.restore()

def walker(c, x, y, s, T):
    dost(c, x + 30 * math.sin(T * 1.5), y - 15 * abs(math.sin(T * 5)), s, T, 'happy', arm='open', hop_=0.0)

# ---------- scenes
def scene_s1(fr, t, T):   # cover (0-3.4)
    fr[:] = bg('fff'); s, c = layer()
    tummy(c, 330, 1180, .95, T, puff=1.0, mood='sad')
    saunf(c, 720, 1180, .95, T, 'happy', rot=-.2); ajwain(c, 880, 1290, .6, T, 'happy')
    comp(fr, s); title(fr, 'पेट फूलता है?', t + 2, 0, 116); title2(fr, 'खाने के बाद आधा चम्मच', t + 2, 3, 92)

def scene_s2(fr, t, T):   # balloon -> answer in kitchen (0-5.74)
    fr[:] = bg('fff'); s, c = layer()
    if t < 2.8:
        tummy(c, CX, 1170, 1.2, T, puff=clamp(t / 1.5), mood='sad')
        dost(c, 230, 1450, .55, T, 'sad', arm='down')
        comp(fr, s); title(fr, 'खाते ही पेट', t + .2, 0, 112); title2(fr, 'गुब्बारे जैसा?', t - .4, 3, 116)
    else:
        u = t - 2.8
        dabba(c, CX, 1330, 1.0, T)
        if u > 1.24: saunf(c, 380, 1080, .8 * back(clamp((u - 1.24) / .35)) + .01, T, 'happy')
        if u > 1.9: ajwain(c, 720, 1110, .65 * back(clamp((u - 1.9) / .35)) + .01, T, 'happy')
        comp(fr, s); title(fr, 'जवाब रसोई में', u + .2, 0, 112)
        if u > 1.24: title2(fr, 'सौंफ + अजवाइन', u - 1.24, 3, 116)

def scene_s3(fr, t, T):   # what each does (0-4.96)
    fr[:] = bg('fff'); s, c = layer()
    if t < 2.64:
        saunf(c, 300, 1150, .95, T, 'happy')
        tummy(c, 760, 1180, .7, T, puff=1 - clamp((t - .6) / 1.8), mood='squint', gas=1.0)
        comp(fr, s); title(fr, 'सौंफ', t + .2, 0, 120); title2(fr, 'फँसी गैस बाहर', t - .5, 3, 112)
    else:
        u = t - 2.64
        ajwain(c, 300, 1170, .85, T, 'happy')
        stomach(c, 760, 1170, 1.0, T, 'happy')
        for j in range(3):
            ph = (T * .8 + j / 3) % 1; c.arc(700 + j * 50, 1060 + 180 * ph, 14, 0, 6.29); c.set_source_rgba(.95, .7, .2, .9 * (1 - ph)); c.fill()
        comp(fr, s); title(fr, 'अजवाइन', u + .2, 0, 120); title2(fr, 'खाना जल्दी पचे', u - .3, 3, 112)

def scene_s4(fr, t, T):   # method (0-7.46)
    fr[:] = bg('fff'); s, c = layer()
    if t < 4.2:
        tawa(c, CX, 1250, 1.1, T, fire=1.0)
        for j in range(5):
            saunf(c, 400 + j * 70, 1170 - 8 * abs(math.sin(T * 7 + j)), .22, T, 'happy', seed=7201 + j, rot=j * .6)
        for j in range(4):
            ajwain(c, 430 + j * 75, 1215 - 6 * abs(math.sin(T * 8 + j)), .16, T, 'happy', seed=7221 + j)
        comp(fr, s); title(fr, 'तरीका', t + .2, 0, 120); title2(fr, 'हल्का भूनो', t - 1.5, 3, 112)
        if t > 3.0: pcard(fr, 'डिब्बे में रख लो', CX, 780, t - 3.0, 50, 2, -2)
    else:
        u = t - 4.2
        bowl(c, 330, 1230, .9, T, liquid='F2C14E')
        dabba(c, 780, 1300, .8, T)
        spoon2(c, 600, 1050, 1.0, T, rot=-.3 + .1 * math.sin(T * 3))
        comp(fr, s); title(fr, 'हर खाने के बाद', u + .2, 0, 108); title2(fr, 'आधा चम्मच', u - .8, 3, 116)
        if u > 1.8: pcard(fr, 'धीरे-धीरे चबाओ', CX, 780, u - 1.8, 52, 2, 2)

def scene_s5(fr, t, T):   # walk (0-2.64)
    fr[:] = bg('fff'); s, c = layer()
    bed(c, 270, 1250, .5, T); big_x(c, 270, 1220, 150, back(clamp((t - .6) / .3)))
    walker(c, 700, 1430, .62, T); clock(c, 880, 830, 65, T, 1.0)
    comp(fr, s); title(fr, 'खाते ही लेटो मत', t + .2, 0, 104)
    if t > 1.44: title2(fr, '10 मिनट टहलो', t - 1.44, 3, 116)

def scene_s6(fr, t, T):   # caution (0-1.84)
    fr[:] = bg('fff'); s, c = layer()
    ajwain(c, CX, 1170, .95, T, 'squint')
    comp(fr, s); title(fr, 'प्रेग्नेंसी में', t + .2, 0, 112); title2(fr, 'अजवाइन कम', t + .0, 3, 116)

def scene_s7(fr, t, T):   # share
    fr[:] = bg('fff'); s, c = layer()
    saunf(c, 260, 1180, .8, T, 'happy'); ajwain(c, 450, 1300, .5, T, 'happy')
    tummy(c, 780, 1200, .75, T, puff=0.0, mood='happy')
    comp(fr, s); title(fr, 'सौंफ + अजवाइन', t + .2, 0, 112); title2(fr, '+ 10 मिनट वॉक', t - .2, 3, 112)
    if t > 1.0: pcard(fr, 'उसे भेजो जिसका पेट फूलता है', CX, 790, t - 1.0, 46, 2, -2)
