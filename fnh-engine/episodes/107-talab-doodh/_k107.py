
# ---------- 107 craving milk: hero = haldi-laung milk mug; villains = cigarette + liquor glass; grey craving cloud
TOTAL = 46.8
BGC = dict(s1='1F8A8A', s2='F0A23B', s3='3A3F8F', s4='C0612B', s5='2E9E6B', s6='B03A2E', s7='145C45')
MILK = 'F3D36B'

def mug(c, x, y, s, T, mood='happy', fill=1.0, steam_k=1.0, seed=9401, arms=0.0):
    if s <= .01: return
    c.save(); c.translate(x, y); c.scale(s, s)
    body = [(-110, -120), (110, -120), (100, 130), (-100, 130)]
    ink(c, 'F4F1EA', T, body, seed, 8, amp=.7); _shade(c, wob_pts(body, T, .7, seed), 'FFFFFF', 'C9C2B4')
    path(c, wob_pts(body, T, .7, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    c.arc(135, 0, 50, -1.3, 1.3); c.set_line_width(22); c.stroke(); c.arc(135, 0, 50, -1.3, 1.3); c.set_source_rgb(*h2('F4F1EA')[:3]); c.set_line_width(10); c.stroke()
    if fill > 0: ink(c, MILK, T, ellipse_pts(0, -112, 102, 16, 24), seed + 1, 4, amp=.3)
    if arms > 0:
        for sx in (-1, 1):
            c.move_to(sx * 105, 20); c.line_to(sx * 170, -40 * arms + 15 * math.sin(T * 6 + sx)); c.set_source_rgb(*INK); c.set_line_width(12); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    face2(c, 0, 20, 1.1, mood, T); c.restore()
    if steam_k > 0: steam(c, x, y - 150 * s, T, 2)

def laung(c, x, y, s, T, mood='happy', rot=0.0, seed=9421):
    if s <= .01: return
    c.save(); c.translate(x, y); c.rotate(rot + .1 * math.sin(T * 3 + seed)); c.scale(s, s)
    ink(c, '6B3A1E', T, [(-16, -40), (16, -40), (10, 170), (-10, 170)], seed, 6, amp=.4)
    for j in range(4):
        a = j * 1.571 + .785; ink(c, '7A4424', T, ellipse_pts(32 * math.cos(a), -60 + 32 * math.sin(a), 26, 26, 14), seed + 1 + j, 5, amp=.4)
    ink(c, '8A5230', T, ellipse_pts(0, -60, 26, 26, 14), seed + 6, 5, amp=.3)
    face2(c, 0, 40, .55, mood, T); c.restore()

def haldi(c, x, y, s, T, mood='happy', seed=9441):
    if s <= .01: return
    P = [(x - 130 * s, y + 60 * s), (x - 70 * s, y - 50 * s), (x, y - 90 * s), (x + 70 * s, y - 50 * s), (x + 130 * s, y + 60 * s)]
    ink(c, 'F2B632', T, P, seed, 7, amp=1.2); _shade(c, wob_pts(P, T, 1.2, seed), 'FFD66B', 'C98A10')
    path(c, wob_pts(P, T, 1.2, seed)); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    face2(c, x, y + 10 * s, .8 * s, mood, T)

def tumbler(c, x, y, s, T, mood='angry', seed=9461):
    if s <= .01: return
    c.save(); c.translate(x, y); c.scale(s, s)
    ink(c, 'E8F2F6', T, [(-90, -110), (90, -110), (80, 110), (-80, 110)], seed, 8, amp=.6)
    ink(c, 'C9782A', T, [(-86, -10), (86, -10), (80, 106), (-80, 106)], seed + 1, 0, amp=.5)
    for j in range(2): ink(c, 'DFF3FA', T, [(-40 + j * 45, -20), (0 + j * 45, -25), (5 + j * 45, 15), (-35 + j * 45, 20)], seed + 2 + j, 4, amp=.3)
    face2(c, 0, 50, .9, mood, T); c.restore()

def badcig(c, x, y, s, T, mood='angry'):
    if s <= .01: return
    cig(c, x, y, s, T); face2(c, x - 30 * s, y + 10 * s, .7 * s, mood, T)

def craving(c, x, y, s, T, mood='angry', seed=9481):
    if s <= .02: return
    P = [(x + s * (120 + 25 * math.sin(a * 5 + T * 3)) * math.cos(a), y + s * (95 + 20 * math.sin(a * 4 + T * 2)) * math.sin(a)) for a in [i * 6.283 / 30 for i in range(30)]]
    ink(c, '6E7280', T, P, seed, 7, amp=1.0); _shade(c, wob_pts(P, T, 1.0, seed), '9AA0AE', '3C404A')
    path(c, wob_pts(P, T, 1.0, seed)); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    face2(c, x, y + 10 * s, .9 * s, mood, T)

def honey(c, x, y, s, T, k=1.0):
    jar(c, x, y, s, T, fill=.7)
    c.move_to(x + 20, y - 120 * s); c.line_to(x + 20, y - 120 * s - 60 * k); c.set_source_rgb(.85, .6, .1); c.set_line_width(8); c.stroke()


def milkpot(c, x, y, s, T, liquid='FAFAF5', boil=1.0, seed=9281):
    c.save(); c.translate(x, y); c.scale(s, s)
    ink(c, '9AA5B1', T, [(-150, -60), (150, -60), (125, 110), (-125, 110)], seed, 8, amp=.6)
    ink(c, liquid, T, ellipse_pts(0, -60, 145, 26, 30), seed + 1, 4, amp=.4)
    for sx in (-1, 1): c.move_to(sx * 150, -40); c.line_to(sx * 200, -55)
    c.set_source_rgb(*INK); c.set_line_width(12); c.stroke(); c.restore()
    if boil > 0:
        for j in range(4):
            ph = (T * 1.2 + j / 4) % 1; c.arc(x + (j - 1.5) * 60 * s, y - 60 * s - 20 * ph, 10 * s * (1 - ph) + 2, 0, 6.29); c.set_source_rgba(1, 1, 1, .6 * (1 - ph)); c.fill()
        steam(c, x, y - 120 * s, T, 2)

# ---------- scenes
def scene_s1(fr, t, T):   # hook (0-5.1)
    fr[:] = bg(BGC['s1']); s, c = layer()
    mug(c, 330, 1190, 1.25, T, 'angry', arms=1.0)
    badcig(c, 780, 1050, .85, T, 'squint'); tumbler(c, 800, 1320, .8, T, 'squint')
    comp(fr, s); title(fr, 'शराब-सिगरेट की तलब?', t + 2, 0, 100); title2(fr, 'ये दूध पियो!', t + 2, 3, 116)

def scene_s2(fr, t, T):   # recipe (0-10.7)
    fr[:] = bg(BGC['s2']); s, c = layer()
    milkpot(c, 560, 1250, 1.0, T, liquid=MILK if t > 1.6 else 'FAFAF5', boil=clamp((t - .2) / .5))
    if t > 1.7 and t < 5.5: haldi(c, 260, 1020, .7 * back(clamp((t - 1.7) / .3)), T, 'happy')
    if t > 3.4 and t < 5.5:
        for j in range(3): laung(c, 760 + j * 70, 980, .5 * back(clamp((t - 3.4 - .15 * j) / .3)) + .01, T, 'happy', rot=-.3 + j * .3, seed=9421 + j * 7)
    if t > 7.9: honey(c, 870, 1210, .5, T)
    comp(fr, s); title(fr, '1 कप दूध गरम', t + .2, 0, 112)
    if t > 1.7: title2(fr, '+ आधा चम्मच हल्दी + 2-3 लौंग', t - 1.7, 3, 84)
    if t > 5.4: pcard(fr, '2 मिनट उबालो', CX, 800, t - 5.4, 50, 0, -2)
    if t > 8.0: pcard(fr, 'थोड़ा ठंडा + 1 चम्मच शहद', CX, 900, t - 8.0, 46, 2, 2)

def scene_s3(fr, t, T):   # craving 10-15 min passes (0-8.05)
    fr[:] = bg(BGC['s3']); s, c = layer()
    shrink = 1 - clamp((t - 4.5) / 3.0) * .85
    craving(c, 330, 1160, 1.5 * shrink, T, 'angry' if shrink > .5 else 'sad')
    clock(c, 800, 1000, 95, T, back(clamp((t - .9) / .3)))
    if t > 3.85: mug(c, 790, 1330, .7, T, 'happy')
    comp(fr, s); title(fr, 'क्यों?', t + .2, 0, 120)
    if t > .9: title2(fr, 'तलब 10-15 मिनट की', t - .9, 3, 104)
    if t > 6.6: pcard(fr, 'वक़्त निकल गया', 330, 800, t - 6.6, 52, 2, -2)

def scene_s4(fr, t, T):   # laung + haldi (0-5.7)
    fr[:] = bg(BGC['s4']); s, c = layer()
    if t < 2.9:
        laung(c, 330, 1170, 1.4, T, 'happy', rot=-.15)
        for j in range(5):
            a = j * 1.25 + T * 2; c.move_to(560 + 30 * math.cos(a), 1000 + 30 * math.sin(a)); c.line_to(560 + 70 * math.cos(a), 1000 + 70 * math.sin(a))
        c.set_source_rgba(1, .5, .2, .9); c.set_line_width(8); c.stroke()
        mug(c, 790, 1220, .6, T, 'happy')
        comp(fr, s); title(fr, 'लौंग का तीखा स्वाद', t + .2, 0, 100); title2(fr, 'मुँह बिज़ी', t - .5, 3, 116)
    else:
        u = t - 2.9
        haldi(c, 330, 1250, 1.2, T, 'happy'); mug(c, 790, 1200, .9, T, 'happy')
        comp(fr, s); title(fr, 'हल्दी वाला दूध', u + .2, 0, 108); title2(fr, 'मन शांत', u - .5, 3, 116)

def scene_s5(fr, t, T):   # swap (0-4.45)
    fr[:] = bg(BGC['s5']); s, c = layer()
    badcig(c, 260, 1050, .7, T, 'sad'); tumbler(c, 260, 1320, .7, T, 'sad')
    if t > 2.05: big_x(c, 260, 1180, 230, back(clamp((t - 2.05) / .3)))
    mug(c, 760, 1200, 1.15 * back(clamp((t - 3.4) / .35)) + .01, T, 'happy', arms=1.0)
    comp(fr, s); title(fr, 'जब तलब उठे', t + .2, 0, 116)
    if t > 2.05: title2(fr, 'उसकी जगह, यही कप', t - 2.05, 3, 104)

def scene_s6(fr, t, T):   # caution (0-7.35)
    fr[:] = bg(BGC['s6']); s, c = layer()
    tumbler(c, 300, 1200, 1.0, T, 'squint')
    if t > 3.87:
        gblob(c, 680, 1260, .9, T, 'happy', grey=.3, seed=41); gblob(c, 870, 1260, .8, T, 'happy', grey=0, seed=31)
    comp(fr, s); title(fr, 'बस एक बात', t + .2, 0, 120)
    if t > 1.23: title2(fr, 'रोज़ बहुत ज़्यादा पीते हैं?', t - 1.23, 3, 92)
    if t > 3.87: pcard(fr, 'अचानक अकेले मत छोड़ो', CX, 800, t - 3.87, 48, 0, -2)
    if t > 5.93: pcard(fr, 'सहारे के साथ छोड़ो', CX, 905, t - 5.93, 50, 2, 2)

def scene_s7(fr, t, T):   # outro
    fr[:] = bg(BGC['s7']); s, c = layer()
    mug(c, CX, 1200, 1.2, T, 'happy', arms=1.0); laung(c, 260, 1260, .7, T, 'happy'); haldi(c, 830, 1320, .6, T, 'happy')
    comp(fr, s); title(fr, 'नुस्खा संभालकर रखो', t + .2, 0, 100); title2(fr, 'ज़रूरत वाले घर भेजो', t - 1.9, 3, 100)
