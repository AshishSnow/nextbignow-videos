
# ---------- 91 chai 3 galti: cups (plastic/paper/glass/steel/kulhad), tannin grabbers, iron dots
TOTAL = 65.1
BGC = dict(s1='C0612B', s2='2E9E6B', s3='9C5BB8', s4='3A8FD1', s5='E0617A', s6='17756B', s7='5B6BD6', s8='F0A23B', s9='145C45')

def cup(c, x, y, s, T, kind='glass', mood='happy', seed=2901, tea=True):
    shadow(c, x, y + 130 * s, 90 * s); c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    if kind == 'kulhad':
        B = [(-95, -110), (95, -110), (80, 60), (50, 120), (-50, 120), (-80, 60)]; col, hi, lo = 'C8673A', 'E89A6B', '7E3518'
    elif kind == 'steel':
        B = [(-85, -125), (85, -125), (72, 125), (-72, 125)]; col, hi, lo = 'C9D3DC', 'FFFFFF', '7B8A97'
    elif kind == 'paper':
        B = [(-95, -125), (95, -125), (68, 125), (-68, 125)]; col, hi, lo = 'FBF7EE', 'FFFFFF', 'C9BFAE'
    elif kind == 'plastic':
        B = [(-92, -125), (92, -125), (66, 125), (-66, 125)]; col, hi, lo = 'F4F7FA', 'FFFFFF', 'B8C3CC'
    else:
        B = [(-85, -125), (85, -125), (75, 125), (-75, 125)]; col, hi, lo = 'E6F4FB', 'FFFFFF', 'A9CBDD'
    ink(c, col, T, B, seed, 8, amp=.7); _shade(c, wob_pts(B, T, .7, seed), hi, lo)
    if kind == 'glass' and tea: ink(c, 'B9773F', T, [(-80, -70), (80, -70), (75, 120), (-75, 120)], seed + 1, 0, amp=.5)
    elif tea: ink(c, 'B9773F', T, ellipse_pts(0, -125, (95 if kind != 'steel' else 85) - 6, 18), seed + 1, 5, amp=.5)
    if kind == 'paper': ink(c, 'E05A47', T, [(-86, -40), (86, -40), (82, 0), (-82, 0)], seed + 2, 4, amp=.4)
    if kind == 'plastic':
        for j in range(5): c.move_to(-60 + j * 30, -100); c.line_to(-46 + j * 23, 110)
        c.set_source_rgba(.6, .65, .7, .6); c.set_line_width(3); c.stroke()
    if kind == 'steel':
        for yy in (-90, 90): c.move_to(-80 + abs(yy) * .05, yy); c.line_to(80 - abs(yy) * .05, yy)
        c.set_source_rgba(.45, .5, .56, .7); c.set_line_width(4); c.stroke()
    path(c, wob_pts(B, T, .7, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    face2(c, 0, 30, .75, mood, T, blink=((int(T * 8) + seed) % 41 == 0)); c.restore()
def iron(c, x, y, r, T, seed=2931):
    ink(c, 'C0392B', T, ellipse_pts(x, y, r, r, 18), seed, 5, amp=.6)
    c.arc(x - r * .3, y - r * .3, r * .25, 0, 6.28); c.set_source_rgba(1, 1, 1, .5); c.fill()
def tannin(c, x, y, s, T, seed=2941):
    c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    P = ellipse_pts(0, 0, 50, 44, 22); ink(c, '7A4A22', T, P, seed, 6, amp=.9)
    for a in (-2.4, -.7, .9, 2.5):
        c.move_to(44 * math.cos(a), 40 * math.sin(a)); c.line_to(70 * math.cos(a + .2), 66 * math.sin(a + .2)); c.line_to(80 * math.cos(a + .5), 70 * math.sin(a + .5))
    c.set_source_rgb(*INK); c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    face2(c, 0, 4, .5, 'angry', T); c.restore()
def particles(c, x0, y0, x1, y1, T, n=10, seed=2961):
    for j in range(n):
        ph = (T * .5 + j / n) % 1; xx = lerp(x0, x1, ph) + 30 * math.sin(j * 2.3 + T * 3); yy = lerp(y0, y1, ph) + 20 * math.cos(j * 1.7)
        c.rectangle(xx - 5, yy - 5, 10, 10); c.set_source_rgba(.95, .95, 1, 1 - .5 * ph); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(2); c.stroke()
def arrow(c, x0, y, x1, k=1.0):
    if k <= 0: return
    xe = lerp(x0, x1, k); c.move_to(x0, y); c.line_to(xe, y); c.move_to(xe - 30, y - 26); c.line_to(xe, y); c.line_to(xe - 30, y + 26)
    c.set_source_rgb(1, 1, 1); c.set_line_width(14); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()

# ---------- scenes
def scene_s1(fr, t, T):   # cover (0-3.96)
    fr[:] = bg(BGC['s1']); s, c = layer()
    chai_cup(c, 540, 1180, 1.6, T, 'happy', cubes=0); steam(c, 540, 990, T, 3)
    comp(fr, s)
    for j, (xx, yy, r_) in enumerate(((170, 900, -6), (910, 900, 6), (910, 1320, -2))):
        pcard(fr, str(j + 1), xx, yy, t + 2 - .0, 90, 3, r_)
    title(fr, 'चाय कभी नुकसान नहीं करेगी', t + 2, 0, 96); title2(fr, 'बस ये 3 गलतियां छोड़ दो!', t + 2, 3, 100)

def scene_s2(fr, t, T):   # don't quit (0-3.56)
    fr[:] = bg(BGC['s2']); s, c = layer()
    blob(c, 330, 1140, 1.25, T, 'happy', scarf=False)
    chai_cup(c, 770, 1180, 1.0 * back(clamp((t - .3) / .3)), T, 'happy', cubes=0); steam(c, 770, 1060, T, 2)
    comp(fr, s); title(fr, 'चाय छोड़नी नहीं', t + .2, 0, 116)
    if t > 1.74: title2(fr, 'बस 3 चीज़ें बदलो', t - 1.74, 3, 112)

def scene_s3(fr, t, T):   # mistake 1: chai with meal (0-11.34)
    fr[:] = bg(BGC['s3']); s, c = layer()
    if t < 2.84:
        rice_bowl(c, 320, 1180, 1.05, T, 'happy')
        chai_cup(c, 770, 1180, .95 * back(clamp((t - 1.0) / .3)), T, 'happy', cubes=0)
        comp(fr, s); title(fr, 'गलती 1', t + .2, 3, 130)
        if t > 1.18: title2(fr, 'खाने के साथ चाय', t - 1.18, 0, 108)
    elif t < 7.48:
        u = t - 2.84
        for j in range(6):
            ix, iy = 220 + (j % 3) * 320, 950 + (j // 3) * 330
            k = clamp((u - 1.0 - .35 * j) / .6)
            iron(c, ix, iy, 42, T, 2931 + j)
            if k > 0: tannin(c, lerp(ix + (300 if j % 2 else -300), ix + 40, ease(k)), lerp(iy - 200, iy - 30, ease(k)), .85, T, 2941 + j)
        comp(fr, s); title(fr, 'चाय का टैनिन', u + .2, 0, 112)
        if u > 1.1: title2(fr, 'आयरन से चिपक जाता', u - 1.1, 3, 106)
        if u > .3: pcard(fr, 'आयरन', 540, 1115, u - .3, 50, 2, -2)
    else:
        u = t - 7.48
        blob(c, 540, 1160, 1.35, T, 'sad', scarf=False); zzz(c, 700, 960, T)
        comp(fr, s); title(fr, 'आयरन मिलता नहीं', u + .2, 0, 112)
        if u > 2.0: title2(fr, 'दिन भर थकान', u - 2.0, 3, 116)

def scene_s4(fr, t, T):   # fix: 1 hour gap (0-4.62)
    fr[:] = bg(BGC['s4']); s, c = layer()
    rice_bowl(c, 220, 1220, .8, T, 'happy'); chai_cup(c, 870, 1220, .75, T, 'happy', cubes=0)
    clock(c, 540, 1000, 120, T, back(clamp(t / .3))); arrow(c, 360, 1260, 700, ease(clamp((t - .5) / .8)))
    comp(fr, s); title(fr, 'खाने और चाय के बीच', t + .2, 0, 104)
    if t > 2.06: title2(fr, 'कम से कम 1 घंटा', t - 2.06, 3, 116)

def scene_s5(fr, t, T):   # mistake 2: sugar (0-9.18)
    fr[:] = bg(BGC['s5']); s, c = layer()
    if t < 2.52:
        chai_cup(c, 540, 1200, 1.4, T, 'squint', cubes=clamp((t - .6) / 1.2))
        comp(fr, s); title(fr, 'गलती 2', t + .2, 3, 130)
        if t > .7: title2(fr, 'चाय में चीनी', t - .7, 0, 116)
    elif t < 6.7:
        u = t - 2.52
        for j in range(4): chai_cup(c, 170 + j * 245, 1300, .62 * back(clamp((u - .2 * j) / .3)), T, 'happy', cubes=0)
        for j in range(8):
            k = back(clamp((u - 1.7 - .15 * j) / .25))
            if k > 0: sugar_cube(c, 180 + (j % 4) * 240, 960 + (j // 4) * 120, k * .9, T, 1151 + j)
        comp(fr, s); title(fr, 'दिन की 3-4 कप', u + .2, 0, 116)
        if u > 1.7: title2(fr, '6-8 चम्मच चीनी', u - 1.7, 3, 116)
    else:
        u = t - 6.7
        sugar_graph(c, T, clamp(u / 1.2), 0)
        comp(fr, s); title(fr, 'हर कप', u + .2, 0, 124); title2(fr, 'शुगर ऊपर', u - .1, 3, 124)

def scene_s6(fr, t, T):   # fix: cut slowly (0-4.6)
    fr[:] = bg(BGC['s6']); s, c = layer()
    n = 3 - int(clamp(t / 1.6) * 2)
    chai_cup(c, 540, 1250, 1.2, T, 'happy', cubes=n / 3)
    calendar(c, 850, 930, .8, T, '14') if t > 2.1 else None
    comp(fr, s); title(fr, 'चीनी धीरे-धीरे कम', t + .2, 0, 110)
    if t > 2.1: title2(fr, '2 हफ़्ते में आदत', t - 2.1, 3, 112)

def scene_s7(fr, t, T):   # mistake 3: plastic / paper (0-10.12)
    fr[:] = bg(BGC['s7']); s, c = layer()
    if t < 2.92:
        cup(c, 330, 1180, 1.25, T, 'plastic', 'sad'); cup(c, 760, 1180, 1.25, T, 'paper', 'sad', seed=2911)
        comp(fr, s); title(fr, 'गलती 3', t + .2, 3, 130)
        if t > 1.0: title2(fr, 'प्लास्टिक या पेपर कप', t - 1.0, 0, 104)
    elif t < 6.52:
        u = t - 2.92
        cup(c, 540, 1180, 1.7, T, 'plastic', 'sad'); heat_lines(c, 540, 930, T)
        particles(c, 440, 1250, 560, 990, T, 12)
        comp(fr, s); title(fr, 'गर्म चाय', u + .2, 0, 120)
        if u > 1.0: title2(fr, 'बारीक कण खींच लेती', u - 1.0, 3, 106)
    else:
        u = t - 6.52
        for j, kd in enumerate(('glass', 'steel', 'kulhad')):
            k = back(clamp((u - .3 * j) / .3)); xx = 220 + j * 320
            if k > 0: cup(c, xx, 1200, k * 1.0, T, kd, 'happy', seed=2915 + 3 * j)
            if u > 1.4 + .2 * j: tick(c, xx, 960, 42, back(clamp((u - 1.4 - .2 * j) / .3)))
        comp(fr, s); title(fr, 'चाय पियो', u + .2, 0, 120); title2(fr, 'काँच, स्टील, मिट्टी', u - .2, 3, 112)

def scene_s8(fr, t, T):   # bonus: empty stomach (0-7.64)
    fr[:] = bg(BGC['s8']); s, c = layer()
    if t < 3.04:
        sun(c, 870, 900, 70, T); stomach(c, 330, 1180, 1.0, T, 'sad'); chai_cup(c, 780, 1220, .8, T, 'happy', cubes=0)
        if t > .8: big_x(c, 780, 1220, 120, back(clamp((t - .8) / .3)))
        comp(fr, s); title(fr, 'बोनस', t + .2, 3, 130)
        if t > .76: title2(fr, 'खाली पेट चाय नहीं', t - .76, 0, 108)
    else:
        u = t - 3.04
        glass(c, 220, 1200, .9, T, 'happy', steam_k=.6)
        if u > 1.6:
            for j in range(3): almond(c, 470 + j * 70, 1240 - 30 * (j == 1), .55, T, 'happy', seed=2970 + j)
        if u > 3.1: arrow(c, 660, 1220, 780, ease(clamp((u - 3.1) / .4))); chai_cup(c, 900, 1220, .6, T, 'happy', cubes=0)
        comp(fr, s); title(fr, 'पहले गुनगुना पानी', u + .2, 0, 108)
        if u > 1.6: title2(fr, 'या भीगे बादाम', u - 1.6, 3, 112)
        if u > 3.1: pcard(fr, 'फिर चाय', 900, 1420, u - 3.1, 54, 2, 3)

def scene_s9(fr, t, T):   # recap
    fr[:] = bg(BGC['s9']); s, c = layer()
    for j, kd in enumerate(('glass', 'steel', 'kulhad')): cup(c, 250 + j * 290, 1280, .95, T, kd, 'happy', seed=2930 + 3 * j)
    comp(fr, s); title(fr, 'याद रखो', t + .2, 3, 120)
    for txt, x, y, ts, r_ in (('खाने से 1 घंटा दूर', 330, 840, .98, -3), ('चीनी कम', 760, 960, 3.3, 3), ('काँच या स्टील का कप', 420, 1080, 4.36, 2)):
        if t > ts: pcard(fr, txt, x, y, t - ts, 54, 2, r_)
    if t > 5.88: title2(fr, 'चाय वाले को भेजो', t - 5.88, 0, 104)
