
# ---------- d03 B12: month-by-month changes, dost character, white Dietocare theme
def month_badge(c, x, y, s, T, n, seed=5101):
    if s <= .01: return
    calendar(c, x, y, s, T, str(n))

def tingle(c, x, y, T, k):
    if k <= 0: return
    for j in range(6):
        a = j * 1.05 + T * 3; r = 150 + 20 * math.sin(T * 9 + j)
        x0, y0 = x + r * math.cos(a), y + r * math.sin(a) * .6
        c.move_to(x0, y0); c.line_to(x0 + 18, y0 - 14); c.line_to(x0 + 6, y0 - 2); c.line_to(x0 + 24, y0 - 18)
    c.set_source_rgba(.85, .1, .1, .9 * k); c.set_line_width(6); c.stroke()

def falling_hair(c, x, y, T, k):
    for j in range(5):
        ph = (T * .4 + j / 5) % 1; px = x + (j - 2) * 70 + 20 * math.sin(T * 2 + j); py = y + 260 * ph
        c.move_to(px, py); c.curve_to(px + 15, py + 20, px - 15, py + 40, px, py + 60)
        c.set_source_rgba(.15, .1, .07, .8 * k * (1 - ph)); c.set_line_width(4); c.stroke()

# ---------- scenes
def scene_s1(fr, t, T):   # cover (0-5.5)
    fr[:] = bg('fff'); s, c = layer()
    dost(c, CX, 1420, .8, T, 'worried', arm='chin')
    for j, n in enumerate((1, 2, 3)):
        month_badge(c, 230 + j * 310, 730, .32, T, n, 5101 + j)
    comp(fr, s)
    title(fr, 'बी12 की कमी पूरी करो', t + 2, 0, 100); title2(fr, '3 महीने में ये बदलाव!', t + 2, 3, 100)

def scene_s2(fr, t, T):   # month 1 (0-9.2)
    fr[:] = bg('fff'); s, c = layer()
    k = clamp((t - 7.2) / 1.2)
    dost(c, 330, 1420, .78, T, 'sad' if k < .5 else 'happy', arm='head' if k < .5 else 'up', wave=k)
    if k < .5: zzz(c, 470, 820, T)
    month_badge(c, 800, 1000, .55 * back(clamp(t / .3)) + .01, T, 1)
    comp(fr, s); title(fr, 'पहला महीना', t + .2, 0, 112)
    for i, (txt, ts) in enumerate((('थकान कम', 1.15), ('नींद', 2.86), ('चिड़चिड़ापन', 3.9), ('मूड', 5.25))):
        if t > ts: pcard(fr, txt, (250, 810, 250, 810)[i], (700, 700, 800, 800)[i], t - ts, 50, 2 if i == 0 else 0, (-2, 2, 1, -1)[i])
    if t > 7.2: pcard(fr, 'धीरे-धीरे ठीक', 800, 1250, t - 7.2, 54, 2, 2)

def scene_s3(fr, t, T):   # month 2 (0-9.4)
    fr[:] = bg('fff'); s, c = layer()
    g = 1 - .6 * clamp((t - 6.5) / 2.5)
    dost(c, 330, 1420, .78, T, 'worried' if t < 6.5 else 'smile', grey=g * clamp(t / .5), arm='head')
    falling_hair(c, 330, 800, T, 1 - clamp((t - 2.0) / 2.5))
    month_badge(c, 800, 1000, .55 * back(clamp(t / .3)) + .01, T, 2)
    comp(fr, s); title(fr, 'दूसरा महीना', t + .2, 0, 112)
    if t > 1.42: pcard(fr, 'बाल झड़ना कम', CX, 700, t - 1.42, 56, 2, -2)
    if t > 6.52: pcard(fr, 'कुछ में रंग लौट सकता है', CX, 810, t - 6.52, 48, 0, 1)

def scene_s4(fr, t, T):   # month 3 (0-7.9)
    fr[:] = bg('fff'); s, c = layer()
    k = 1 - clamp((t - 3.0) / 1.8)
    legs2(c, 360, 1000, 1.1, T, shake=k); tingle(c, 360, 1180, T, k)
    month_badge(c, 820, 1000, .55 * back(clamp(t / .3)) + .01, T, 3)
    comp(fr, s); title(fr, 'तीसरा महीना', t + .2, 0, 112)
    if t > 1.19: pcard(fr, 'झनझनाहट कम', 300, 700, t - 1.19, 50, 2, -2)
    if t > 2.6: pcard(fr, 'सुन्नपन कम', 800, 700, t - 2.6, 50, 2, 2)
    if t > 4.68: pcard(fr, 'नसों की परत ठीक', CX, 830, t - 4.68, 52, 0, 0)

def scene_s5(fr, t, T):   # foods (0-8.55)
    fr[:] = bg('fff'); s, c = layer()
    foods = [('doodh', 1.83), ('dahi', 2.43), ('paneer', 3.07), ('chhachh', 3.73), ('anda', 4.35)]
    xs = [180, 360, 540, 720, 900]
    for i, (kind, ts) in enumerate(foods):
        k = back(clamp((t - ts) / .3))
        if kind == 'chhachh':
            if k > .01: glass(c, xs[i], 1060, .55 * k, T, 'happy', steam_k=0)
        else: food(c, kind, xs[i], 1060, .85 * k, T, 4100 + 7 * i)
    comp(fr, s); title(fr, 'बी12 कहाँ से मिले?', t + .2, 0, 104)
    for i, (kind, ts) in enumerate(foods):
        if t > ts: pcard(fr, dict(doodh='दूध', dahi='दही', paneer='पनीर', chhachh='छाछ', anda='अंडा')[kind], xs[i], 1260, t - ts, 44, 0, 0)
    if t > 5.21: pcard(fr, 'रोज़ 2 बार डेयरी', CX, 720, t - 5.21, 58, 2, -2)

def scene_s6(fr, t, T):   # safety (0-5.8)
    fr[:] = bg('fff'); s, c = layer()
    dost(c, 330, 1420, .78, T, 'worried' if t < 4.6 else 'smile', arm='chin')
    if t > 2.9: test_tube(c, 790, 1080, 1.1 * back(clamp((t - 2.9) / .3)) + .01, T)
    comp(fr, s); title(fr, 'बस एक बात', t + .2, 0, 116)
    if t > 1.26: title2(fr, 'टेस्ट में कमी, तभी गोली', t - 1.26, 3, 92)
    if t > 4.89: pcard(fr, 'खुद से नहीं', CX, 820, t - 4.89, 58, 2, -2)

def scene_s7(fr, t, T):   # recap
    fr[:] = bg('fff'); s, c = layer()
    dost(c, CX, 1450, .72, T, 'happy', arm='up', wave=1.0, hop_=.4 * hop(T, .7))
    comp(fr, s); title(fr, 'याद रखो', t + .2, 3, 120)
    for i, (txt, ts) in enumerate((('थकान', 1.37), ('बाल', 2.04), ('नसें', 2.6))):
        if t > ts: pcard(fr, txt, (260, CX, 820)[i], 680, t - ts, 56, 0, (-2, 0, 2)[i])
    if t > 3.52: pcard(fr, 'एक जवाब: बी12', CX, 810, t - 3.52, 64, 2, -1)
