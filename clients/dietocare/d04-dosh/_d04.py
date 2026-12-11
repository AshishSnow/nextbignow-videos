
# ---------- d04 vata pitta kapha: three dosha icons (wind / fire / water), dost character, white theme
VATA, PITTA, KAPHA = '7FB8E6', 'F07A2A', '3FA37A'

def wind(c, x, y, s, T, k=1.0, seed=6001):
    if k <= .01: return
    c.save(); c.translate(x, y); c.scale(s * k, s * k)
    ink(c, 'E6F2FB', T, ellipse_pts(0, 0, 110, 110, 36), seed, 7, amp=.6)
    for j in range(3):
        yy = -45 + j * 45; ph = T * 2 + j
        c.move_to(-75, yy); c.curve_to(-30, yy - 25 * math.sin(ph), 20, yy + 25 * math.sin(ph), 60, yy)
        c.arc(60, yy - 16, 16, math.pi / 2, math.pi * 2.2)
        c.set_source_rgb(*h2(VATA)[:3]); c.set_line_width(12); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    c.restore()

def fire(c, x, y, s, T, k=1.0, seed=6011):
    if k <= .01: return
    c.save(); c.translate(x, y); c.scale(s * k, s * k)
    ink(c, 'FDEBDD', T, ellipse_pts(0, 0, 110, 110, 36), seed, 7, amp=.6)
    c.restore(); flame(c, x, y + 30 * s * k, .85 * s * k, T)

def water(c, x, y, s, T, k=1.0, seed=6021):
    if k <= .01: return
    c.save(); c.translate(x, y); c.scale(s * k, s * k)
    ink(c, 'E2F3EA', T, ellipse_pts(0, 0, 110, 110, 36), seed, 7, amp=.6)
    b = 4 * math.sin(T * 3)
    P = [(0, -75 + b)] + [(48 * math.sin(a), 15 + 48 * math.cos(a) * -1 * -1 + b) for a in [i * math.pi / 14 for i in range(-10, 11)]]
    P = [(0, -80 + b)] + [(50 * math.cos(a), 20 + 50 * math.sin(a) + b) for a in [math.pi * (-0.15 + i * 1.3 / 20) for i in range(21)]]
    ink(c, KAPHA, T, P, seed + 1, 6, amp=.5)
    c.arc(-16, 15 + b, 10, 0, 6.29); c.set_source_rgba(1, 1, 1, .8); c.fill(); c.restore()

ICON = dict(vata=wind, pitta=fire, kapha=water)
NAME = dict(vata='वात', pitta='पित्त', kapha='कफ')

def dosh_row(c, T, t, y=1000, s=.85, t0=(0, 0, 0)):
    for i, kd in enumerate(('vata', 'pitta', 'kapha')):
        ICON[kd](c, 210 + i * 330, y, s, T, back(clamp((t - t0[i]) / .3)))

# ---------- scenes
def scene_s1(fr, t, T):   # cover (0-5.0)
    fr[:] = bg('fff'); s, c = layer()
    dosh_row(c, T, 9, y=780, s=.62)
    dost(c, CX, 1480, .6, T, 'worried', arm='chin')
    comp(fr, s)
    for i, kd in enumerate(('vata', 'pitta', 'kapha')): pcard(fr, NAME[kd], 210 + i * 330, 885, 9, 46, 2 if i == 1 else 0, (-2, 0, 2)[i])
    title(fr, 'वात, पित्त या कफ?', t + 2, 0, 104); title2(fr, 'आपका कौन-सा बढ़ा है?', t + 2, 3, 96)

def scene_s2(fr, t, T):   # intro (0-8.7)
    fr[:] = bg('fff'); s, c = layer()
    dosh_row(c, T, t, y=780, s=.62, t0=(3.85, 4.4, 4.95))
    dost(c, CX, 1480, .6, T, 'smile' if t < 5.7 else 'worried', arm='open')
    comp(fr, s); title(fr, 'आयुर्वेद कहता है', t + .2, 0, 104)
    if t > 1.62: title2(fr, 'शरीर में 3 दोष', t - 1.62, 3, 108)
    for i, (kd, ts) in enumerate((('vata', 3.85), ('pitta', 4.4), ('kapha', 4.95))):
        if t > ts: pcard(fr, NAME[kd], 210 + i * 330, 885, t - ts, 46, 2 if i == 1 else 0, (-2, 0, 2)[i])

def scene_s3(fr, t, T):   # symptoms (0-12.65)
    fr[:] = bg('fff'); s, c = layer()
    blocks = [('vata', 0.0, 4.0, ['गैस', 'पेट फूलना', 'रूखी त्वचा', 'कच्ची नींद'], [.14, .9, 1.87, 2.87], 'worried', 'head'),
              ('pitta', 5.11, 3.72, ['एसिडिटी', 'गुस्सा', 'गर्मी'], [5.11, 6.0, 7.2], 'sad', 'chin'),
              ('kapha', 8.73, 3.74, ['सुस्ती', 'भारी शरीर', 'बार-बार सर्दी'], [8.73, 9.6, 10.6], 'sad', 'down')]
    cur = [b for b in blocks if t >= b[1]][-1]
    kd, t0, tn, chips, tcs, mood, arm = cur
    ICON[kd](c, 780, 1080, 1.15, T, back(clamp((t - t0 - tn) / .3)) if t > t0 + tn else 0)
    dost(c, 300, 1450, .68, T, mood, arm=arm)
    if kd == 'pitta': steam(c, 300, 900, T, 2)
    if kd == 'kapha' and True: zzz(c, 420, 900, T)
    comp(fr, s)
    title(fr, 'पहचानो', t + .2, 0, 112)
    for i, (txt, ts) in enumerate(zip(chips, tcs)):
        if t > ts: pcard(fr, txt, (300, 780, 300, 780)[i], (700, 700, 800, 800)[i], t - ts, 48, 0, (-2, 2, 1, -1)[i])
    if t > t0 + tn: pcard(fr, NAME[kd] + ' बढ़ा है', 780, 1290, t - t0 - tn, 56, 2, -2)

def scene_s4(fr, t, T):   # mistake + rule (0-10.25)
    fr[:] = bg('fff'); s, c = layer()
    if t < 6.87:
        dost(c, 330, 1450, .7, T, 'worried', arm='head')
        fire(c, 790, 1060, 1.0, T, 1.0); c.save(); c.translate(790, 1060); c.scale(1 + .15 * clamp((t - 4.06) / 1.5), 1 + .15 * clamp((t - 4.06) / 1.5)); c.restore()
        if t > 4.06:
            k = clamp((t - 4.06) / .6); c.move_to(790, 870); c.line_to(790, 870 - 80 * k); c.move_to(760, 840 - 50 * k + 30); c.line_to(790, 870 - 80 * k); c.line_to(820, 840 - 50 * k + 30)
            c.set_source_rgb(.85, .1, .1); c.set_line_width(10); c.stroke()
        comp(fr, s); title(fr, 'सबसे बड़ी गलती', t + .2, 0, 108)
        if t > 1.71: pcard(fr, 'हेल्दी चीज़', 790, 1300, t - 1.71, 52, 0, -2)
        if t > 4.06: title2(fr, 'दोष और बढ़ा', t - 4.06, 3, 108)
    else:
        u = t - 6.87
        fire(c, 300, 1080, 1.0, T); water(c, 780, 1080, 1.0, T)
        k = clamp((u - 1.6) / .5); c.move_to(450, 1080); c.line_to(450 + 180 * k, 1080); c.set_source_rgb(.15, .15, .15); c.set_line_width(12); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
        if k > .9: c.move_to(600, 1050); c.line_to(632, 1080); c.line_to(600, 1110); c.stroke()
        comp(fr, s); title(fr, 'नियम सीधा', u + .2, 0, 116)
        if u > 1.38: title2(fr, 'जो बढ़ा, उसका उल्टा', u - 1.38, 3, 100)

def remedy(fr, t, T, kd, stop, take, t_stop, t_take, props):
    fr[:] = bg('fff'); s, c = layer()
    ICON[kd](c, 230, 900, .75, T)
    props(c, t, T)
    comp(fr, s); title(fr, NAME[kd] + ' बढ़ा है?', t + .2, 0, 108)
    if t > t_stop: pcard(fr, stop, 640, 860, t - t_stop, 50, 0, -2)
    if t > t_stop: pcard(fr, 'बंद / कम', 640, 960, t - t_stop - .2, 40, 2, 2)
    if t > t_take: pcard(fr, take, CX, 1320, t - t_take, 54, 2, -1)

def scene_s5(fr, t, T):   # vata remedy (0-4.95)
    def props(c, t, T):
        if t > 1.26: big_x(c, 640, 910, 150, back(clamp((t - 1.26) / .3)))
        if t > 3.0: glass(c, 380, 1170, .6 * back(clamp((t - 3.0) / .3)) + .01, T, 'happy', steam_k=1.0); jar(c, 700, 1170, .75 * back(clamp((t - 3.2) / .3)) + .01, T, fill=.8)
    remedy(fr, t, T, 'vata', 'ठंडा, सूखा', 'गरम खाना + थोड़ा घी', 1.26, 3.0, props)

def scene_s6(fr, t, T):   # pitta remedy (0-4.55)
    def props(c, t, T):
        if t > 1.15: big_x(c, 640, 910, 150, back(clamp((t - 1.15) / .3)))
        if t > 2.84: glass(c, 400, 1170, .6 * back(clamp((t - 2.84) / .3)) + .01, T, 'happy', steam_k=0); food(c, 'beej', 700, 1180, 1.0 * back(clamp((t - 3.1) / .3)), T, 6101)
    remedy(fr, t, T, 'pitta', 'तीखा, तला', 'नारियल पानी + सौंफ', 1.15, 2.84, props)

def scene_s7(fr, t, T):   # kapha remedy (0-5.1)
    def props(c, t, T):
        if t > 1.18: big_x(c, 640, 910, 150, back(clamp((t - 1.18) / .3)))
        if t > 3.3: glass(c, 400, 1170, .6 * back(clamp((t - 3.3) / .3)) + .01, T, 'happy', steam_k=1.0); ginger(c, 700, 1180, .8 * back(clamp((t - 3.5) / .3)) + .01, T)
    remedy(fr, t, T, 'kapha', 'मीठा, रात का दही', 'अदरक वाला गुनगुना पानी', 1.18, 3.3, props)

def scene_s8(fr, t, T):   # end
    fr[:] = bg('fff'); s, c = layer()
    dosh_row(c, T, 9, y=780, s=.62)
    dost(c, CX, 1480, .6, T, 'happy', arm='up', wave=1.0)
    comp(fr, s); title(fr, 'आपका कौन-सा?', t + .2, 0, 112); title2(fr, 'कमेंट में लिखो', t - .3, 3, 108)
    for i, kd in enumerate(('vata', 'pitta', 'kapha')): pcard(fr, NAME[kd], 210 + i * 330, 885, 9, 46, 2 if i == 1 else 0, (-2, 0, 2)[i])
