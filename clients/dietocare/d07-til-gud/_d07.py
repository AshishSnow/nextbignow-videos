
# ---------- d07 til-gud laddu in winter: til seed + gud block + laddu are the heroes; dost on the side
TOTAL = 32.0
import random

def til(c, x, y, s, T, mood='happy', seed=7301, rot=.2):
    """cream teardrop sesame seed with a face"""
    if s <= .01: return
    shadow(c, x, y + 130 * s, 60 * s); c.save(); c.translate(x, y); c.rotate(rot + .08 * math.sin(T * 3 + seed)); c.scale(s, s)
    P = [(0, -140)] + [(85 * math.cos(a), 25 + 100 * math.sin(a)) for a in [math.pi * (-0.15 + i * 1.3 / 24) for i in range(25)]]
    ink(c, 'F3E3BE', T, P, seed, 8, amp=.7); _shade(c, wob_pts(P, T, .7, seed), 'FFF8E6', 'B89C64')
    path(c, wob_pts(P, T, .7, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    c.move_to(0, -120); c.line_to(0, 110); c.set_source_rgba(.7, .58, .35, .5); c.set_line_width(4); c.stroke()
    face2(c, 0, 25, .85, mood, T, blink=((int(T * 8) + seed) % 37 == 0)); c.restore()

def gud(c, x, y, s, T, mood='happy', seed=7321, melt=0.0):
    """golden-brown jaggery block with a face; melt drips"""
    if s <= .01: return
    shadow(c, x, y + 130 * s, 120 * s); c.save(); c.translate(x, y); c.rotate(.04 * math.sin(T * 2.5)); c.scale(s, s)
    F = [(-120, -60), (100, -60), (100, 120), (-120, 120)]
    TOP = [(-120, -60), (-70, -110), (150, -110), (100, -60)]
    SIDE = [(100, -60), (150, -110), (150, 70), (100, 120)]
    ink(c, 'B8741A', T, SIDE, seed + 2, 7, amp=.5)
    ink(c, 'E0A040', T, TOP, seed + 1, 7, amp=.5)
    ink(c, 'C98A2E', T, F, seed, 8, amp=.5); _shade(c, wob_pts(F, T, .5, seed), 'E8B060', '7A4A10')
    path(c, wob_pts(F, T, .5, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    R = random.Random(seed)
    for j in range(10): c.arc(R.uniform(-100, 85), R.uniform(-45, 105), R.uniform(3, 7), 0, 6.29); c.set_source_rgba(.45, .25, .05, .5); c.fill()
    if melt > 0:
        for j, dx in enumerate((-80, -10, 60)):
            L = 20 + 40 * (.5 + .5 * math.sin(T * 1.6 + j * 2)) * melt
            ink(c, 'C98A2E', T, [(dx - 10, 115), (dx + 10, 115), (dx + 8, 115 + L), (dx - 8, 115 + L)], seed + 5 + j, 4, amp=.3)
    face2(c, -10, 35, 1.0, mood, T, blink=((int(T * 8) + seed) % 41 == 0)); c.restore()

def laddu(c, x, y, s, T, mood='happy', seed=7341, half=False):
    if s <= .01: return
    shadow(c, x, y + 120 * s, 100 * s); c.save(); c.translate(x, y); c.scale(s, s * (1 + .03 * math.sin(T * 5 + seed)))
    if half: c.rectangle(-200, -200, 200, 400); c.clip()
    P = [((115 + 6 * math.sin(a * 9 + seed)) * math.cos(a), (110 + 6 * math.sin(a * 7)) * math.sin(a)) for a in [i * 6.283 / 44 for i in range(44)]]
    ink(c, 'C68A3A', T, P, seed, 8, amp=.7); _shade(c, wob_pts(P, T, .7, seed), 'E8B56A', '6E4210')
    R = random.Random(seed)
    for j in range(40):
        px, py = R.uniform(-90, 90), R.uniform(-85, 85)
        if px * px + py * py > 8200: continue
        c.save(); c.translate(px, py); c.rotate(R.uniform(0, 3)); c.scale(1, .5); c.arc(0, 0, 7, 0, 6.29); c.restore()
        c.set_source_rgb(*h2('FFF3D6')[:3]); c.fill()
    path(c, wob_pts(P, T, .7, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    face2(c, 0, 10, 1.0, mood, T); c.restore()
    if half:
        c.save(); c.translate(x, y); c.scale(s, s); c.move_to(0, -112); c.line_to(0, 112); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke(); c.restore()

def bone(c, x, y, s, T, k=1.0, seed=7361):
    if k <= .01: return
    c.save(); c.translate(x, y); c.rotate(-.5 + .05 * math.sin(T * 3)); c.scale(s * k, s * k)
    for ex in (-110, 110):
        for ey in (-26, 26): ink(c, 'FBF6EA', T, ellipse_pts(ex, ey, 32, 32, 16), seed + ex + ey, 7, amp=.4)
    ink(c, 'FBF6EA', T, [(-110, -24), (110, -24), (110, 24), (-110, 24)], seed, 7, amp=.4)
    c.restore()

def bolt(c, x, y, s, T, k=1.0, seed=7381):
    if k <= .01: return
    c.save(); c.translate(x, y); c.scale(s * k * (1 + .06 * math.sin(T * 10)), s * k)
    ink(c, 'FFD23F', T, [(20, -120), (-60, 15), (0, 15), (-25, 120), (65, -25), (5, -25), (40, -120)], seed, 7, amp=.4)
    c.restore()

def lspoon(c, x, y, s, T, rot=-.4):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    ink(c, 'C9CED6', T, [(-8, 0), (8, 0), (6, 200), (-6, 200)], 7391, 5, amp=.3)
    ink(c, 'D9DEE3', T, ellipse_pts(0, -40, 48, 60, 24), 7392, 6, amp=.4)
    c.restore()

# ---------- scenes
def scene_s1(fr, t, T):   # cover (0-2.5)
    fr[:] = bg('fff'); s, c = layer()
    laddu(c, CX, 1180, 1.25, T, 'happy')
    til(c, 230, 1060, .55, T, 'happy'); gud(c, 860, 1300, .55, T, 'happy')
    comp(fr, s); title(fr, 'सर्दी में रोज़ खाओ', t + 2, 0, 104); title2(fr, 'ये एक लड्डू!', t + 2, 3, 116)

def scene_s2(fr, t, T):   # dadi-nani tradition (0-4.65)
    fr[:] = bg('fff'); s, c = layer()
    dost(c, 250, 1450, .6, T, 'happy', arm='open')
    for j in range(3):
        laddu(c, 560 + j * 150, 1240 - (j % 2) * 30, .45 * back(clamp((t - .8 - .2 * j) / .35)) + .01, T, 'happy', seed=7341 + j)
    comp(fr, s); title(fr, 'दादी-नानी के', t + .2, 0, 112); title2(fr, 'तिल-गुड़ लड्डू', t - .8, 3, 116)
    if t > 3.9: pcard(fr, 'वजह है!', CX, 790, t - 3.9, 56, 2, -2)

def scene_s3(fr, t, T):   # til: calcium + fat (0-5.3)
    fr[:] = bg('fff'); s, c = layer()
    til(c, 300, 1170, 1.15, T, 'happy')
    bone(c, 640, 1060, .7, T, back(clamp((t - 2.6) / .35)))
    if t > 3.9: dost(c, 830, 1450, .45, T, 'happy', arm='open', dry=0.0)
    comp(fr, s); title(fr, 'तिल', t + .2, 0, 124); title2(fr, 'कैल्शियम + अच्छा फैट', t - .5, 3, 96)
    if t > 2.6: pcard(fr, 'हड्डियों को सहारा', CX, 790, t - 2.6, 50, 0, -2)
    if t > 3.9: pcard(fr, 'रूखी स्किन को नमी', CX, 895, t - 3.9, 50, 2, 2)

def scene_s4(fr, t, T):   # gud: iron + energy (0-3.3)
    fr[:] = bg('fff'); s, c = layer()
    gud(c, 330, 1190, 1.05, T, 'happy')
    bolt(c, 760, 1150, 1.3, T, back(clamp((t - 1.5) / .3)))
    comp(fr, s); title(fr, 'गुड़', t + .2, 0, 124); title2(fr, 'थोड़ा आयरन', t - .5, 3, 112)
    if t > 1.5: pcard(fr, 'तुरंत एनर्जी', CX, 790, t - 1.5, 54, 2, -2)

def scene_s5(fr, t, T):   # method (0-7.15)
    fr[:] = bg('fff'); s, c = layer()
    if t < 3.3:
        tawa(c, CX, 1250, 1.1, T, fire=1.0)
        for j in range(6): til(c, 400 + j * 55, 1180 - 8 * abs(math.sin(T * 7 + j)), .16, T, 'happy', seed=7301 + j, rot=j * .7)
        if t > 1.9: gud(c, 790, 980, .45, T, 'happy', melt=1.0)
        comp(fr, s); title(fr, 'तरीका', t + .2, 0, 120); title2(fr, 'तिल भूनो, गुड़ मिलाओ', t - .6, 3, 96)
    else:
        u = t - 3.3
        for j in range(4):
            laddu(c, 240 + j * 200, 1220 - (j % 2) * 40, .5 * back(clamp((u - .2 * j) / .35)) + .01, T, 'happy', seed=7341 + j)
        comp(fr, s); title(fr, 'छोटे लड्डू', u + .2, 0, 116)
        if u > 1.8: title2(fr, 'दिन में बस एक', u - 1.8, 3, 112)
        if u > 2.9: pcard(fr, 'खाने के बाद', CX, 790, u - 2.9, 54, 2, -2)

def scene_s6(fr, t, T):   # caution (0-4.8)
    fr[:] = bg('fff'); s, c = layer()
    gud(c, 300, 1190, .85, T, 'squint')
    if t > 3.0: laddu(c, 760, 1190, .9 * back(clamp((t - 3.0) / .35)) + .01, T, 'happy', half=True)
    comp(fr, s); title(fr, 'गुड़ भी मीठा है', t + .2, 0, 112)
    if t > 3.0: title2(fr, 'शुगर है? आधा लड्डू', t - 3.0, 3, 100)

def scene_s7(fr, t, T):   # share
    fr[:] = bg('fff'); s, c = layer()
    laddu(c, CX, 1200, 1.0, T, 'happy')
    til(c, 220, 1250, .45, T, 'happy'); gud(c, 870, 1290, .42, T, 'happy')
    comp(fr, s); title(fr, 'सर्दी का साथी', t + .2, 0, 112); title2(fr, 'तिल-गुड़ लड्डू', t - .2, 3, 112)
    if t > 1.0: pcard(fr, 'उसे भेजो जो मिठाई ढूँढता है', CX, 790, t - 1.0, 46, 2, -2)
