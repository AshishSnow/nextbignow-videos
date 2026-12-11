
# ---------- 102 hair tells what is missing: symptom (left) -> nutrient badge (right) -> foods
TOTAL = 47.0
BGC = dict(s1='17756B', s2='F0A23B', s3='3A3F8F', s4='C0612B', s5='2E9E6B', s6='9C5BB8', s7='B03A2E', s8='145C45')

def fall(c, x, y, T, k=1.0, n=6, col=(.18, .11, .07)):
    for j in range(n):
        ph = (T * .45 + j / n) % 1; px = x + (j - n / 2) * 55 + 25 * math.sin(T * 2 + j); py = y + 300 * ph
        c.move_to(px, py); c.curve_to(px + 18, py + 25, px - 18, py + 50, px, py + 75)
        c.set_source_rgba(col[0], col[1], col[2], .9 * k * (1 - ph * .7)); c.set_line_width(8); c.stroke()

def frizz(c, x, y, L, T, seed=5101):
    for j in range(5):
        pts = [(x + (j - 2) * 34 + 18 * ((i % 2) * 2 - 1) * (1 + .3 * math.sin(T * 3 + j)), y - i * L / 8) for i in range(9)]
        path(c, pts, close=False); c.set_source_rgb(*INK); c.set_line_width(14); c.stroke()
        path(c, pts, close=False); c.set_source_rgb(*h2('A0784A')[:3]); c.set_line_width(7); c.stroke()

def thin_vs(c, x, y, T, k):
    for j, w in enumerate((30, 30 - 20 * k)):
        pts = [(x - 90 + j * 180 + 22 * math.sin(i * .5 + T * 1.5 + j), y - i * 22) for i in range(21)]
        path(c, pts, close=False); c.set_source_rgb(*INK); c.set_line_width(w + 12); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
        path(c, pts, close=False); c.set_source_rgb(*h2('3B2414')[:3]); c.set_line_width(w); c.stroke()

def scalp(c, x, y, T, grow=0.0, seed=5121):
    ink(c, 'F2C9A8', T, ellipse_pts(x, y, 230, 110, 40), seed, 8, amp=.8); _shade(c, wob_pts(ellipse_pts(x, y, 230, 110, 40), T, .8, seed), 'FFE2CC', 'B07A55')
    path(c, wob_pts(ellipse_pts(x, y, 230, 110, 40), T, .8, seed)); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    for j in range(9):
        px = x - 170 + j * 42; py = y - 20 + 25 * math.sin(j * 1.3); h = 18 + 120 * grow * (.6 + .4 * math.sin(j))
        c.move_to(px, py); c.curve_to(px + 6, py - h * .4, px - 6, py - h * .7, px + 4, py - h)
        c.set_source_rgb(*h2('3B2414')[:3]); c.set_line_width(6); c.stroke()

def comb(c, x, y, s, T, clump=1.0, seed=5141):
    c.save(); c.translate(x, y); c.rotate(-.15); c.scale(max(s, 1e-3), max(s, 1e-3))
    ink(c, 'E25C8A', T, [(-200, -40), (200, -40), (200, 10), (-200, 10)], seed, 7, amp=.4)
    for j in range(16):
        tx = -185 + j * 24.5; ink(c, 'E25C8A', T, [(tx - 6, 10), (tx + 6, 10), (tx + 4, 110), (tx - 4, 110)], seed + j, 4, amp=.2)
    if clump > 0:
        for j in range(3):
            cx_ = -120 + j * 120
            for i in range(8):
                a = i * .8 + j; c.move_to(cx_, 60); c.curve_to(cx_ + 60 * math.cos(a), 60 + 50 * math.sin(a), cx_ - 40 * math.cos(a), 120 + 30 * math.sin(a), cx_ + 20 * math.cos(a * 2), 170 + 20 * math.sin(a))
            c.set_source_rgba(.18, .11, .07, .9 * clump); c.set_line_width(4); c.stroke()
    c.restore()

def nut_scene(fr, t, T, key, q, ans, t_ans, sym_fn, badge_args, foods, t_food):
    fr[:] = bg(BGC[key]); s, c = layer()
    sym_fn(c, t, T)
    if t > t_ans:
        k = back(clamp((t - t_ans) / .3)); txt, col = badge_args
        badge(c, 800, 1150, 115 * k + 1, T, txt, col, 'happy')
        a = clamp((t - t_ans - .2) / .4); c.move_to(520, 1150); c.line_to(520 + 120 * a, 1150); c.set_source_rgb(1, 1, 1); c.set_line_width(12); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
        if a > .9: c.move_to(610, 1120); c.line_to(642, 1150); c.line_to(610, 1180); c.stroke()
    comp(fr, s); title(fr, q, t + .2, 0, 104)
    if t > t_ans: title2(fr, ans, t - t_ans, 3, 112)
    for i, f in enumerate(foods):
        ts = t_food + .35 * i
        if t > ts:
            n = len(foods); x = CX + (i - (n - 1) / 2) * (240 if n > 3 else 280)
            pcard(fr, f, x, 800, t - ts, 46, 2 if i % 2 else 0, (-2, 2, 1, -1)[i % 4])

# ---------- scenes
def scene_s1(fr, t, T):   # cover (0-5.4)
    fr[:] = bg(BGC['s1']); s, c = layer()
    gblob(c, 330, 1210, 1.35, T, 'worried' if False else 'sad', grey=.35, seed=31)
    fall(c, 330, 1000, T, 1.0)
    c.select_font_face('DejaVu Sans', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(240)
    e = c.text_extents('?'); c.move_to(800 - e.width / 2, 1260); c.text_path('?'); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    comp(fr, s); title(fr, 'बाल बताते हैं', t + 2, 0, 116); title2(fr, 'अंदर क्या कम है!', t + 2, 3, 108)

def scene_s2(fr, t, T):   # D (0-6.2)
    nut_scene(fr, t, T, 's2', 'ज़्यादा झड़ रहे?', 'विटामिन डी कम', 1.87,
              lambda c, t, T: (gblob(c, 300, 1220, 1.2, T, 'sad', grey=0, seed=31), fall(c, 300, 1020, T, 1.0)),
              ('D', 'F0A23B'), ['सुबह की धूप', '15-20 मिनट'], 3.7)

def scene_s3(fr, t, T):   # B12 (0-4.7)
    nut_scene(fr, t, T, 's3', 'जल्दी सफ़ेद?', 'बी12 देखो', 1.83,
              lambda c, t, T: gblob(c, 300, 1220, 1.2, T, 'squint', grey=clamp(t / 1.2) * .9, seed=31),
              ('B12', 'E0453A'), ['दूध', 'दही', 'पनीर'], 3.19)

def scene_s4(fr, t, T):   # protein (0-5.3)
    nut_scene(fr, t, T, 's4', 'बाल पतले?', 'प्रोटीन कम', 2.1,
              lambda c, t, T: thin_vs(c, 300, 1400, T, clamp(t / 1.5)),
              ('P', '2F80D1'), ['दाल', 'चना', 'अंडा', 'पनीर'], 3.29)

def scene_s5(fr, t, T):   # zinc (0-4.25)
    nut_scene(fr, t, T, 's5', 'नए बाल नहीं उगते?', 'ज़िंक की कमी', 1.99,
              lambda c, t, T: scalp(c, 290, 1200, T, grow=.05 + .05 * math.sin(T * 2)),
              ('Zn', '5A6B7B'), ['कद्दू के बीज', 'तिल'], 3.22)

def scene_s6(fr, t, T):   # omega 3 (0-5.15)
    nut_scene(fr, t, T, 's6', 'रूखे, बेजान?', 'ओमेगा-3 कम', 2.45,
              lambda c, t, T: frizz(c, 300, 1400, 420, T),
              ('Ω3', 'E9A23B'), ['अलसी', 'अखरोट'], 3.95)

def scene_s7(fr, t, T):   # iron (0-6.2)
    nut_scene(fr, t, T, 's7', 'कंघी में गुच्छे?', 'आयरन कम', 2.3,
              lambda c, t, T: comb(c, 300, 1150, 1.05, T, clump=clamp(t / .8)),
              ('Fe', '8E2A2A'), ['गुड़', 'पालक', '+ नींबू'], 3.82)

def scene_s8(fr, t, T):   # outro (0-9.8)
    fr[:] = bg(BGC['s8']); s, c = layer()
    gblob(c, 330, 1240, 1.25, T, 'happy', grey=0, seed=31)
    for j, (txt, col) in enumerate((('D', 'F0A23B'), ('B12', 'E0453A'), ('P', '2F80D1'), ('Zn', '5A6B7B'), ('Ω3', 'E9A23B'), ('Fe', '8E2A2A'))):
        ts = .3 + .15 * j
        if t > ts: badge(c, 690 + (j % 2) * 190, 1000 + (j // 2) * 190, 75 * back(clamp((t - ts) / .3)) + 1, T, txt, col, 'happy', 3801 + j)
    if 1.25 < t < 2.7: pass
    comp(fr, s); title(fr, 'महँगे तेल से पहले', t - 1.0, 0, 104); title2(fr, 'अंदर की कमी पूरी करो', t - 2.7, 3, 100)
    if t > 4.39: pcard(fr, 'कमेंट में अपनी समस्या', CX, 800, t - 4.39, 50, 2, -2)
