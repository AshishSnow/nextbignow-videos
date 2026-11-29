# ---------- 80 khansi: doodle cast — sick blob "Golu", tired syrup bottle, honey-jar hero, ginger, gargle glass, throat tube
TOTAL = 83.15
BGC = dict(s1='17756B', s1b='2B6CB0', s2='E9A23B', s3='C8743A', s4='3A8FD1', s5='9C5BB8', s6='2E9E6B', s7='E0617A', s8='145C45')

def blob(c, x, y, s, T, mood='sad', cough=0.0, scarf=True, cap=False, baby=False, seed=7):
    """round sick kid 'Golu': scarf, red nose when coughing"""
    sh_ = 1 + .08 * cough
    shadow(c, x, y + 150 * s, 110 * s)
    c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s * sh_, 1e-3))
    for lx in (-40, 40): ink(c, None, T, [(lx, 110), (lx, 140)], seed + lx, 7, close=False, amp=.8); ink(c, '1E102C', T, ellipse_pts(lx + (10 if lx > 0 else -10), 146, 20, 9), seed + lx + 2, 3, amp=.6)
    ink(c, 'FFD9B8', T, ellipse_pts(0, 0, 120, 125, 60), seed, 8, amp=1.0)
    _shade(c, wob_pts(ellipse_pts(0, 0, 120, 125, 60), T, 1.0, seed), 'FFF1E4', 'B07A55')
    path(c, wob_pts(ellipse_pts(0, 0, 120, 125, 60), T, 1.0, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    ink(c, '2E1B12', T, [(-100, -70), (-60, -112), (0, -126), (60, -112), (100, -70), (60, -86), (20, -100), (-20, -88), (-60, -96)], seed + 5, 6, amp=.8)   # hair
    if scarf and not baby:
        ink(c, 'E05A47', T, [(-112, 50), (112, 50), (104, 86), (-104, 86)], seed + 6, 6, amp=.8); ink(c, 'E05A47', T, [(50, 80), (80, 80), (90, 150), (56, 150)], seed + 7, 6, amp=.8)
    if baby:
        ink(c, '7FC4E8', T, ellipse_pts(0, 60, 26, 20), seed + 8, 5, amp=.6)    # pacifier
    face2(c, 0, -10, 1.15, mood, T, blink=((int(T * 8) + seed) % 37 == 0))
    if cough > 0: c.arc(0, 18, 9, 0, 2 * math.pi); c.set_source_rgba(.95, .35, .35, 1); c.fill()
    if cap:
        ink(c, '7FA7E8', T, [(-90, -90), (0, -190), (90, -90)], seed + 9, 6, amp=.8); ink(c, 'FFFFFF', T, ellipse_pts(0, -196, 20, 20), seed + 10, 5, amp=.6)
    c.restore()
def cough_burst(c, x, y, k, T, left=False):
    if k <= 0: return
    d = -1 if left else 1
    for j in range(3):
        a = (-.4 + j * .4); L = 60 + 90 * k
        c.move_to(x + d * 30 * math.cos(a), y + 30 * math.sin(a)); c.line_to(x + d * L * math.cos(a), y + L * math.sin(a))
    c.set_source_rgb(*INK); c.set_line_width(8); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    for j in range(4):
        px = x + d * (90 + 40 * j) * k; py = y - 20 + 25 * math.sin(j * 2 + T * 6); ink(c, 'FFFFFF', T, ellipse_pts(px, py, 16 + 4 * j, 12 + 3 * j), 600 + j, 4, amp=.8)
def syrup(c, x, y, s, T, mood='squint', yawn=False, seed=71, tilt=0.0):
    shadow(c, x, y + 150 * s, 70 * s); c.save(); c.translate(x, y); c.rotate(tilt); c.scale(max(s, 1e-3), max(s, 1e-3))
    ink(c, 'B5462F', T, [(-70, -70), (70, -70), (75, 140), (-75, 140)], seed, 7, amp=.9)
    ink(c, 'E9E9E9', T, [(-28, -120), (28, -120), (28, -70), (-28, -70)], seed + 1, 6, amp=.6)
    ink(c, 'FBF7EE', T, [(-55, 20), (55, 20), (55, 90), (-55, 90)], seed + 2, 4, amp=.6)
    face2(c, 0, -20, .8, mood, T)
    if yawn: c.save(); c.translate(0, -2); c.scale(1, 1.3); c.arc(0, 0, 10, 0, 2 * math.pi); c.restore(); c.set_source_rgb(*INK); c.fill()
    c.restore()
def honey_jar(c, x, y, s, T, mood='happy', seed=81, crown=False, arms=None):
    shadow(c, x, y + 150 * s, 100 * s); c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    sw = math.sin(T * 5 + seed) * 14
    for (ax0, ay0, ax1, ay1) in (arms or [(-100, 20, -140, 50 + sw), (100, 20, 140, 50 - sw)]):
        ink(c, None, T, [(ax0, ay0), ((ax0 + ax1) / 2, (ay0 + ay1) / 2 - 6), (ax1, ay1)], seed + int(ax1), 6, close=False, amp=.8); c.arc(ax1, ay1, 7, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill()
    body = [(-100, -80), (100, -80), (115, -40), (115, 120), (90, 145), (-90, 145), (-115, 120), (-115, -40)]
    ink(c, 'F2A93B', T, body, seed, 8, amp=.9); _shade(c, wob_pts(body, T, .9, seed), 'FFD978', 'A0600F'); path(c, wob_pts(body, T, .9, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    ink(c, 'E8D7B8', T, [(-110, -130), (110, -130), (110, -80), (-110, -80)], seed + 1, 7, amp=.7)
    ink(c, 'C0392B', T, [(-60, -130), (-40, -100), (-20, -130), (0, -100), (20, -130), (40, -100), (60, -130)], seed + 2, 4, close=False, amp=.5)
    face2(c, 0, 30, 1.0, mood, T, blink=((int(T * 8) + seed) % 41 == 0))
    if crown: ink(c, 'FFD65C', T, [(-50, -130), (-50, -190), (-25, -160), (0, -200), (25, -160), (50, -190), (50, -130)], seed + 3, 6, amp=.6)
    c.restore()
def ginger(c, x, y, s, T, mood='happy', seed=91):
    shadow(c, x, y + 120 * s, 100 * s); c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    body = [(-120, 40), (-130, -10), (-90, -40), (-70, -110), (-30, -120), (-20, -60), (20, -70), (40, -130), (80, -120), (90, -50), (130, -30), (125, 40), (60, 90), (-60, 90)]
    ink(c, 'D9A35C', T, body, seed, 8, amp=1.2); _shade(c, wob_pts(body, T, 1.2, seed), 'F2CC8C', '7A4A1A'); path(c, wob_pts(body, T, 1.2, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    for j in range(3): ink(c, None, T, [(-80 + j * 70, 60), (-60 + j * 70, 50)], seed + 5 + j, 3, close=False, amp=.5)
    face2(c, 0, 10, 1.0, mood, T); c.restore()
def glass(c, x, y, s, T, mood='happy', seed=101, steam_k=1.0, salt=False):
    shadow(c, x, y + 150 * s, 80 * s); c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    body = [(-85, -120), (85, -120), (70, 140), (-70, 140)]
    ink(c, 'DDF0FA', T, body, seed, 8, amp=.9); ink(c, 'A9D8F2', T, [(-80, -60), (80, -60), (70, 135), (-70, 135)], seed + 1, 4, amp=.7)
    face2(c, 0, 30, .9, mood, T)
    if salt:
        for j in range(8): c.arc(-50 + (j * 37) % 100, -40 + (j * 23) % 30, 5, 0, 2 * math.pi)
        c.set_source_rgb(1, 1, 1); c.fill()
    c.restore()
    if steam_k > 0: steam(c, x, y - 130 * s, T, 3)
def throat(c, x, y, s, T, itch=1.0, coat=0.0, warm=0.0, swell=0.0, seed=111):
    """side view of the throat: a pink tube with an angry itchy lining that calms down"""
    c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    if warm > 0:
        rg = cairo.RadialGradient(0, 0, 20, 0, 0, 330); rg.add_color_stop_rgba(0, 1, .6, .2, .55 * warm); rg.add_color_stop_rgba(1, 1, .6, .2, 0)
        c.arc(0, 0, 330, 0, 2 * math.pi); c.set_source(rg); c.fill()
    w = 120 + 40 * swell
    head = ellipse_pts(-30, -330, 190, 170, 50)                         # side-profile head so it reads as a throat
    ink(c, 'FFD9B8', T, head, seed + 40, 8, amp=1.0)
    c.arc(-10, -370, 12, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill()
    ink(c, None, T, [(110, -300), (150, -290), (120, -270)], seed + 41, 6, close=False, amp=.6)
    ink(c, 'F4A7A0', T, [(-w, -200), (w, -200), (w, 300), (-w, 300)], seed, 8, amp=1.0)
    ink(c, 'C8605A', T, [(-w + 40, -200), (w - 40, -200), (w - 40, 300), (-w + 40, 300)], seed + 1, 5, amp=1.0)
    if itch > 0:
        for j in range(7):
            yy = -170 + j * 66; jx = 8 * math.sin(T * 30 + j) * itch
            for side in (-1, 1):
                x0 = side * (w - 40)
                ink(c, 'E0453A', T, [(x0, yy), (x0 - side * 34 * itch + jx, yy + 18), (x0, yy + 36)], seed + 10 + j * 2 + side, 4, amp=.6)
    if coat > 0:
        h = 500 * coat
        c.rectangle(-w + 40, -200, 2 * (w - 40), h); c.set_source_rgba(.97, .7, .2, .75); c.fill()
        for j in range(3): c.arc(-30 + j * 30, -200 + h, 14, 0, math.pi); c.set_source_rgba(.97, .7, .2, .85); c.fill()
    c.restore()
def zzz(c, x, y, T):
    c.select_font_face('DejaVu Sans', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    for j in range(3):
        ph = (T * .6 + j / 3) % 1; c.set_font_size(30 + 30 * ph); c.move_to(x + 40 * j + 30 * ph, y - 90 * ph - 40 * j); c.set_source_rgba(1, 1, 1, 1 - ph); c.show_text('z')
def bed(c, x, y, s, T):
    c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    ink(c, '8C5A3C', T, [(-260, 0), (260, 0), (260, 120), (-260, 120)], 121, 7); ink(c, 'FBF7EE', T, [(-250, -40), (-120, -40), (-120, 10), (-250, 10)], 122, 5)
    ink(c, '7FA7E8', T, [(-130, -60), (250, -60), (250, 20), (-130, 20)], 123, 6); c.restore()
def grater(c, x, y, s, T):
    c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    ink(c, 'C9CDD2', T, [(-70, -160), (70, -160), (90, 160), (-90, 160)], 131, 7)
    for j in range(5):
        for i in range(3): ink(c, None, T, [(-40 + i * 40, -110 + j * 55), (-30 + i * 40, -98 + j * 55)], 132 + i + j * 3, 4, close=False, amp=.4)
    ink(c, '6B3A1E', T, [(-30, -200), (30, -200), (30, -160), (-30, -160)], 150, 5); c.restore()
def drops(c, x0, y0, x1, y1, t, col='F2C14E', n=3):
    for j in range(n):
        ph = (t * 1.6 + j / n) % 1; c.arc(lerp(x0, x1, ph), lerp(y0, y1, ph * ph), 12, 0, 2 * math.pi); c.set_source_rgba(*h2(col, 1 - .3 * ph)); c.fill()
def clock(c, x, y, r, T, k=1.0):
    c.save(); c.translate(x, y); c.scale(max(k, 1e-3), max(k, 1e-3)); ink(c, 'FBF7EE', T, ellipse_pts(0, 0, r, r, 40), 141, 7)
    a = T * 2; c.move_to(0, 0); c.line_to(r * .7 * math.cos(a), r * .7 * math.sin(a)); c.move_to(0, 0); c.line_to(0, -r * .5); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke(); c.restore()
def big_x(c, x, y, r, k):
    if k <= 0: return
    c.set_source_rgba(.85, .2, .25, 1); c.set_line_width(22 * k); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(x - r, y - r); c.line_to(x + r, y + r); c.move_to(x + r, y - r); c.line_to(x - r, y + r); c.stroke()
def sun2(c, x, y, r, T): sun(c, x, y, r, T)

# ---------- scenes
def scene_s1(fr, t, T):
    if t < 3.55:
        fr[:] = bg(BGC['s1']); s, c = layer()
        for j, (bx, by, r_) in enumerate(((170, 1330, -.3), (290, 1360, .2), (860, 1340, .35), (950, 1310, -.2))):   # pile of used syrups
            syrup(c, bx, by, .55, T, 'squint', seed=200 + j, tilt=r_)
        ck = abs(math.sin(T * 7)) if (t % 1.2) < .6 else 0
        blob(c, 540, 1080, 1.65, T, 'sad', cough=ck)
        cough_burst(c, 700, 1060, ck, T); cough_burst(c, 380, 1060, ck * .7, T, left=True)
        syrup(c, 820, 1240, .9, T, 'squint', yawn=True, seed=230, tilt=.15)
        comp(fr, s)
        title(fr, 'खाँसी रुक नहीं रही?', 2, 3, 118); title2(fr, 'सिरप पीकर थक गए?', 2, 0, 100)
    else:
        u = t - 3.55; fr[:] = bg(BGC['s1b']); s, c = layer()
        for i, (fn, x, ts) in enumerate(((honey_jar, 220, 3.1), (ginger, 540, 3.75), (glass, 860, 4.5))):
            v = t - ts if ts > 3.55 else u
            v = t - ts
            if v <= 0: continue
            y = 1160 - 300 * (1 - eout(v / .35)) - 40 * hop(v, .5) * (v > .35)
            if fn is honey_jar: honey_jar(c, x, y, .9, T)
            elif fn is ginger: ginger(c, x, y + 20, .95, T)
            else: glass(c, x, y, .85, T, salt=True)
        comp(fr, s)
        title(fr, 'रसोई का नुस्खा', u + .2, 0, 118); title2(fr, 'सिर्फ़ 3 चीज़ें', u - .4, 3, 104)
        for i, (lab, x, ts) in enumerate((('शहद', 220, 3.1), ('अदरक', 540, 3.75), ('गुनगुना पानी', 860, 4.5))):
            if t > ts + .3: pcard(fr, lab, x, 1380, t - ts - .3, 52, 2, (-3, 2, -2)[i])

def scene_s2(fr, t, T):   # honey (local 0 = 9.45)
    fr[:] = bg(BGC['s2']); s, c = layer()
    if t < 7.3:
        honey_jar(c, 250, 1180, 1.0 * back(clamp(t / .35)), T, 'happy', arms=[(-100, 20, -140, 60), (100, 20, 170, -40)])
        coat = ease(clamp((t - 2.6) / 2.2)); itch = 1 - coat
        throat(c, 720, 1150, .75 * back(clamp((t - 2.2) / .35)), T, itch=itch, coat=coat)
        if 2.6 < t < 5.2: drops(c, 420, 1000, 690, 860, t)
        comp(fr, s)
        title(fr, '1  शहद', t + .3, 0, 124)
        if t > 2.3: title2(fr, 'गले पर परत', t - 2.3, 3, 104)
        if t > 4.8: pcard(fr, 'खुजली शांत', 720, 1400, t - 4.8, 60, 2, 3)
    else:
        u = t - 7.3
        bed(c, 560, 1250, 1.2, T)
        blob(c, 380, 1140, .8, T, 'squint', scarf=False, cap=True)
        zzz(c, 470, 1000, T)
        moon(c, 860, 820, 70, T)
        honey_jar(c, 860, 1180, .75, T, 'happy', crown=u > 4.0)
        if u < 4.0: syrup(c, 160, 1330, .6, T, 'sad', seed=240, tilt=-.2)
        comp(fr, s)
        title(fr, 'रिसर्च', u + .2, 0, 110)
        if u > 1.7: title2(fr, 'दवा से भी बेहतर', u - 1.7, 3, 104)
        if u > 7.0: pcard(fr, 'नींद भी अच्छी', CX, 800, u - 7.0, 66, 2, -2)

def scene_s3(fr, t, T):   # ginger (local 0 = 25.7)
    fr[:] = bg(BGC['s3']); s, c = layer()
    ginger(c, 260, 1200, 1.15 * back(clamp(t / .35)), T, 'happy')
    w = ease(clamp((t - 2.2) / 1.2))
    throat(c, 730, 1150, .72 * back(clamp((t - 1.8) / .35)), T, itch=1 - .8 * ease(clamp((t - 4.4) / 1.2)), warm=w)
    comp(fr, s)
    title(fr, '2  अदरक', t + .3, 0, 124)
    if t > 2.3: title2(fr, 'गले को गर्माहट', t - 2.3, 3, 104)
    if t > 4.4: pcard(fr, 'खराश में आराम', 730, 1400, t - 4.4, 60, 2, 3)

def scene_s4(fr, t, T):   # salt-water gargle (local 0 = 32.2)
    fr[:] = bg(BGC['s4']); s, c = layer()
    glass(c, 230, 1180, .95 * back(clamp(t / .35)), T, 'happy', salt=True)
    if t > 3.4:
        u = t - 3.4
        blob(c, 690, 1100, 1.05, T, 'squint', scarf=False)
        for j in range(6):                                            # gargle bubbles
            ph = (u * 1.4 + j / 6) % 1; bx = 690 + 40 * math.sin(j * 2 + u * 3); by = 1040 - 260 * ph
            ink(c, 'DDF0FA', T, ellipse_pts(bx, by, 16 + 10 * ph, 16 + 10 * ph, 18), 700 + j, 4, amp=.5)
    else:
        throat(c, 720, 1150, .72 * back(clamp((t - .8) / .35)), T, itch=.7, swell=1 - ease(clamp((t - 1.6) / 1.6)))
    comp(fr, s)
    title(fr, '3  नमक वाला पानी', t + .3, 0, 112)
    if t > 1.6: title2(fr, 'सूजन और खराश कम', t - 1.6, 3, 100)
    if t > 3.6: pcard(fr, 'गरारे', 690, 1400, t - 3.6, 64, 2, 3)

def scene_s5(fr, t, T):   # recipe (local 0 = 39.2)
    fr[:] = bg(BGC['s5']); s, c = layer()
    bowl(c, 640, 1250, .9 * back(clamp((t - .4) / .35)), T, 'F2C14E' if t > 7.0 else 'FBF7EE')
    if t < 7.0:
        grater(c, 280, 1080, .9 * back(clamp((t - 1.8) / .35)), T)
        if t > 2.2: ginger(c, 280, 860 + 30 * math.sin(T * 14), .45, T, 'wow', seed=95)
        if 3.4 < t < 6.6: drops(c, 330, 1180, 600, 1240, t, 'E8C67A')
    if 6.6 < t < 9.4:
        honey_jar(c, 360, 960, .7, T, 'happy', seed=85); drops(c, 450, 1000, 620, 1230, t)
    if t > 8.6:
        k = ease(clamp((t - 8.6) / .6))
        for j in range(16):
            a = T * 6 + j * .4; r = 20 + j * 5; c.arc(640 + r * math.cos(a), 1250 + .25 * r * math.sin(a), 5, 0, 2 * math.pi)
        c.set_source_rgba(.6, .35, .1, k); c.fill()
    comp(fr, s)
    title(fr, 'बनाने का तरीका', t - .1, 0, 118)
    if 2.1 < t < 6.8: title2(fr, 'अदरक का रस', t - 2.1, 3, 104)
    if 5.6 < t < 6.8: pcard(fr, 'आधा चम्मच', 300, 1400, t - 5.6, 60, 2, -3)
    if 6.8 < t < 9.1: title2(fr, '+ 1 चम्मच शहद', t - 6.8, 3, 104)
    if t > 9.1: title2(fr, 'नुस्खा तैयार', t - 9.1, 3, 110)

def scene_s6(fr, t, T):   # when + gargle routine (local 0 = 50.1)
    fr[:] = bg(BGC['s6']); s, c = layer()
    if t < 5.1:
        if t > 1.3: sun2(c, 300, 960, 80 * back(clamp((t - 1.3) / .3)), T)
        if t > 2.6: moon(c, 780, 960, 90 * back(clamp((t - 2.6) / .3)), T)
        if t > 2.6: blob(c, 780, 1240, .55, T, 'squint', scarf=False, cap=True)
        honey_jar(c, 300, 1240, .6, T, 'happy', seed=86)
        comp(fr, s); title(fr, 'कब लेना है', t + .2, 0, 118)
        if t > 1.3: pcard(fr, 'सुबह 1 बार', 300, 1420, t - 1.3, 56, 2, -3)
        if t > 2.6: pcard(fr, 'रात को सोने से पहले', 760, 1420, t - 2.6, 50, 2, 3)
    elif t < 10.5:
        u = t - 5.1
        glass(c, 300, 1160, .8, T, 'sad', steam_k=0); big_x(c, 300, 1170, 120, back(clamp(u / .3)))
        clock(c, 760, 960, 110, T, back(clamp((u - .3) / .3)))
        throat(c, 760, 1260, .45, T, itch=0, coat=ease(clamp((u - 3.0) / 1.0)))
        comp(fr, s); title(fr, 'आधा घंटा', u + .2, 0, 118); title2(fr, 'पानी नहीं', u - .2, 3, 108)
        if u > 3.1: pcard(fr, 'शहद की परत रहने दो', CX, 800, u - 3.1, 56, 2, -2)
    else:
        u = t - 10.5
        glass(c, 330, 1170, .9, T, 'happy', salt=True)
        c.save(); c.translate(760, 1150); k = back(clamp((u - .9) / .3)); c.scale(max(k, 1e-3), max(k, 1e-3))
        ink(c, 'FBF7EE', T, [(-60, -110), (60, -110), (70, 120), (-70, 120)], 175, 7); ink(c, 'C9CDD2', T, ellipse_pts(0, -110, 62, 22), 176, 6); c.restore()
        comp(fr, s); title(fr, 'और गरारे', u + .2, 0, 118)
        if u > 1.0: title2(fr, 'आधा चम्मच नमक', u - 1.0, 3, 104)
        if u > 4.3: pcard(fr, 'दिन में 2-3 बार', CX, 800, u - 4.3, 62, 2, -2)

def scene_s7(fr, t, T):   # kids (local 0 = 66.35)
    fr[:] = bg(BGC['s7']); s, c = layer()
    if t < 5.5:
        blob(c, 300, 1150, .9 * back(clamp(t / .35)), T, 'happy', scarf=False)
        honey_jar(c, 760, 1160, .65 * back(clamp((t - 2.9) / .3)), T, 'happy', seed=87)
        if t > 4.5: ginger(c, 760, 860, .5, T, 'sad', seed=97); big_x(c, 760, 860, 80, back(clamp((t - 4.6) / .3)))
        comp(fr, s); title(fr, 'बच्चों के लिए', t + .2, 0, 118)
        if t > 1.5: title2(fr, '1 से 5 साल', t - 1.5, 3, 110)
        if t > 2.9: pcard(fr, 'आधा चम्मच शहद', 760, 1400, t - 2.9, 56, 2, 3)
        if t > 4.5: pcard(fr, 'अदरक नहीं', 760, 700, t - 4.5, 52, 0, -3)
    else:
        u = t - 5.5
        blob(c, 330, 1170, .75, T, 'wow', scarf=False, baby=True)
        honey_jar(c, 770, 1170, .6, T, 'sad', seed=88); big_x(c, 770, 1170, 130, back(clamp((u - .6) / .3)))
        comp(fr, s); title(fr, '1 साल से छोटे', u + .2, 3, 118); title2(fr, 'शहद कभी नहीं', u - .3, 0, 110)

def scene_s8(fr, t, T):   # outro (local 0 = 75.2)
    fr[:] = bg(BGC['s8']); s, c = layer()
    syrup(c, 260, 1220, .75, T, 'sad', seed=250, tilt=-.15)
    honey_jar(c, 700, 1150, 1.05, T, 'happy', crown=True, arms=[(-100, 20, -150, -40), (100, 20, 150, -40)])
    ginger(c, 930, 1330, .45, T, 'happy', seed=98)
    comp(fr, s)
    title(fr, 'पहले सिरप नहीं', t + .2, 0, 116)
    if t > 2.5: title2(fr, 'रसोई का शहद', t - 2.5, 3, 116)
    if t > 4.2: pcard(fr, 'आपका नुस्खा क्या है', CX, 800, t - 4.2, 60, 2, -2)
