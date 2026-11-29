"""77 full video: mixed documentary style, emerald + gold, text-behind-object titles. 1920x1080 30fps.
usage: python3 full.py <f0> <f1> <out.mp4>   |  python3 full.py stills t1,t2,..."""
import sys
_argv = sys.argv; sys.argv = ['x']
exec(open('/home/claude/studio/projects/77-seeds/r77.py').read().split("STY = {")[0])
sys.argv = _argv
FONT['nsd6'] = F + 'nsd-600.ttf'
EM = (18, 96, 76); EMD = (8, 40, 33); GOLD = (222, 184, 112); CREAM = (244, 238, 226)
TOTAL = 92.0

# ---------------- type
@functools.lru_cache(None)
def glow(txt, key, size, col=CREAM, g=.55):
    t = np.pad(text_rgba(txt, key, size, col), ((90, 90), (90, 90), (0, 0))); a = t[:, :, 3].astype(np.float32)
    gl = cv2.GaussianBlur(a, (0, 0), size * .2); halo = np.zeros(t.shape, np.float32); halo[:, :, :3] = col; halo[:, :, 3] = gl * g
    b = Image.fromarray(np.clip(halo, 0, 255).astype(np.uint8)); b.alpha_composite(Image.fromarray(t)); return np.array(b)
def gput(fr, txt, key, size, x, y, a, col=CREAM, anchor='c', rise=0.0, g=.55):
    if a <= 0: return
    put(fr, glow(txt, key, size, col, g), x, y + (1 - ease(a)) * rise, a, anchor)
@functools.lru_cache(None)
def epill(txt, size=38):
    f = font('nsd6', size); x0, y0, x1, y1 = f.getbbox(txt); tw, th = x1 - x0, y1 - y0
    pw, ph = tw + 96, th + 46
    im = Image.new('RGBA', (pw + 40, ph + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((20, 26, 20 + pw, 26 + ph), ph // 2, fill=(0, 0, 0, 120))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8))); d = ImageDraw.Draw(im)
    d.rounded_rectangle((20, 20, 20 + pw, 20 + ph), ph // 2, fill=EMD + (225,), outline=GOLD + (200,), width=2)
    d.ellipse((44, 20 + ph // 2 - 8, 60, 20 + ph // 2 + 8), fill=GOLD + (255,))
    d.text((74 - x0, 20 + 23 - y0), txt, font=f, fill=CREAM + (255,)); return np.array(im)
def numtag(fr, n, a, x=W / 2, y=150):
    if a <= 0: return
    put(fr, text_rgba(f'0{n}', 'pfi', 70, GOLD), x - 40, y, a, 'c')
    put(fr, text_rgba('/ 05', 'inter4', 24, (200, 190, 170), track=3), x + 46, y + 14, a * .9, 'c')
def nutrient(fr, big, small, a, x=150, y=760):
    if a <= 0: return
    k = eout(a); g_ = glow(big, 'nsd6', 74, CREAM, .4)
    put(fr, g_, x - 90, y - g_.shape[0] + 70, a)
    cv2.line(fr, (x, y), (int(x + 160 * k), y), GOLD, 2, cv2.LINE_AA)
    put(fr, text_rgba(small, 'osw', 26, GOLD, track=6), x - 30, y - 14, a)

# ---------------- plates
@functools.lru_cache(None)
def dish(name, d=1100, cx=.5, cy=.5, z=1.0):
    im = img(name); ph = kb(im, z, cx, cy, out=(d, d)); D = d + 80; c = D // 2
    out = np.zeros((D, D, 4), np.uint8); mk = np.zeros((D, D), np.uint8); cv2.circle(mk, (c, c), d // 2, 255, -1, cv2.LINE_AA)
    out[40:40 + d, 40:40 + d, :3] = ph; out[:, :, 3] = mk
    rim = np.zeros((D, D, 4), np.uint8); cv2.circle(rim, (c, c), d // 2 + 14, (232, 236, 240, 150), 22, cv2.LINE_AA)
    cv2.ellipse(rim, (c, c), (d // 2 + 4, d // 2 + 4), 0, 200, 290, (255, 255, 255, 110), 6, cv2.LINE_AA)
    a = rim[:, :, 3:4] / 255.; out[:, :, :3] = (out[:, :, :3] * (1 - a) + rim[:, :, :3] * a).astype(np.uint8); out[:, :, 3] = np.maximum(out[:, :, 3], rim[:, :, 3])
    return cv2.resize(out, (540, 540), interpolation=cv2.INTER_AREA)
@functools.lru_cache(None)
def dark_bg(name, cx=.5, cy=.5, tint=(1.0, 1.0, 1.0), k=.42, b=24):
    f_ = blur(kb(img(name), 1.25, cx, cy), b); f_ = grade(f_, 'warm', 0, grain=0, vig=.85)
    return np.clip(f_ * k * np.array(tint), 0, 255).astype(np.uint8)
def shadow_floor(fr, x, y, rx, a=.6):
    sh = np.zeros((H // 4, W // 4), np.float32); cv2.ellipse(sh, (int(x / 4), int(y / 4)), (int(rx / 4), int(rx / 22)), 0, 0, 360, 1, -1)
    sh = cv2.resize(cv2.GaussianBlur(sh, (0, 0), 6), (W, H)); return (fr * (1 - a * sh[:, :, None])).astype(np.uint8)
def leak(fr, t, strength=1.0):
    y, x = np.mgrid[0:H:6, 0:W:6]; cx = W * (1.1 - .15 * math.sin(t * .3)); lk = np.clip(1 - ((x - cx) ** 2 / (W * .55) ** 2 + (y - H * .2) ** 2 / (H * .8) ** 2), 0, 1)
    lk = cv2.resize(lk.astype(np.float32), (W, H)); return np.clip(fr + lk[:, :, None] * np.array([46, 34, 14]) * strength, 0, 255).astype(np.uint8)

# ---------------- germination frames (loaded once per process)
GERM = None
def germ_frame(u, dur):
    global GERM
    if GERM is None:
        p = subprocess.run(['ffmpeg', '-v', 'error', '-i', A + 'germ.webm', '-vf', f'fps=30,scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}',
                            '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
        GERM = np.frombuffer(p, np.uint8).reshape(-1, H, W, 3)
    i = int(clamp(u / dur) * (len(GERM) - 1)); return GERM[i].copy()

# ================= SCENES: (start, end, fn)
def hook(t, fi):
    if t < 1.65:   # comb, question
        fr = kb(img('comb.jpg'), lerp(1.35, 1.2, ease(t / 1.65)), .55, .5); fr = grade(fr, 'night', fi, grain=5, vig=.85)
        fr = np.clip(fr * np.array([.8, .95, .92]), 0, 255).astype(np.uint8)
        gput(fr, 'बाल झड़ रहे हैं?', 'nsd6', 170, W / 2, H * .45, clamp((t - .1) / .35), rise=30)
    elif t < 4.55:   # seeds wake up
        u = t - 1.65; fr = germ_frame(u, 2.9); fr = kb(fr, lerp(1.35, 1.48, u / 2.9), .5, .55); fr = grade(fr, 'clean', fi, grain=4, vig=.6)
        fr = np.clip(fr * np.array([.92, 1.02, .96]), 0, 255).astype(np.uint8)
        gput(fr, 'रसोई के पाँच बीज', 'nsd6', 150, W / 2, H * .3, clamp((u - .25) / .45), rise=30)
        if u < .12: fr = np.clip(fr.astype(np.int16) + int(120 * (1 - u / .12)), 0, 255).astype(np.uint8)
    else:   # title behind jar
        u = t - 4.55; fr = dark_bg('flaxjar.jpg', tint=(.86, 1.0, .92)).copy(); fr = leak(fr, t, .8)
        gput(fr, 'रोज़ पाँच बीज', 'nsd6', 230, W / 2, H * .40, clamp(u / .4), rise=40)
        jar = cutout('jar_cut.png'); put(fr, jar, W / 2, H * .74 - 30 * ease(u / 2.2), clamp(u / .3), 'c', 1.35)
        gput(fr, 'बाल मज़बूत और घने', 'serif4', 46, W / 2, H * .13, clamp((u - .3) / .4), GOLD)
        fr = grade(fr, 'clean', fi, grain=4, vig=0)
    return fr

def seed_scene(n, name, eng, nut, nut_en, hero, bgname, macro, how, t_how, d, t, fi, macro2=None, t2=None, how2=None, cx=.5):
    """hero part then macro part."""
    split = d * .42
    if t < split:
        fr = dark_bg(bgname, tint=(.88, 1.0, .94)).copy(); fr = leak(fr, t, .7)
        numtag(fr, n, clamp((t - .1) / .4))
        gput(fr, name, 'nsd6', 220, W / 2, H * .43, clamp((t - .15) / .45), rise=40)
        put(fr, text_rgba(eng, 'inter4', 26, GOLD, track=10), W / 2, H * .43 - 135, clamp((t - .5) / .4), 'c')
        hx, hy = W / 2, H * .765 if hero.shape[0] > 500 else H * .74
        fr = shadow_floor(fr, hx, H * .93, 330, .55 * clamp(t / .4))
        ang = -10 + 6 * math.sin(t * .8); sc = lerp(.85, 1.0, eout(t / .6)) * (1 + .02 * math.sin(t * 1.3))
        M = cv2.getRotationMatrix2D((hero.shape[1] / 2, hero.shape[0] / 2), ang, sc); rh = cv2.warpAffine(hero, M, (hero.shape[1], hero.shape[0]))
        put(fr, rh, hx, hy + 10 * math.sin(t * 1.1) + (1 - eout(t / .6)) * 200, clamp(t / .3), 'c')
        fr = grade(fr, 'clean', fi, grain=4, vig=0)
    else:
        u = t - split; L = d - split
        src = macro2 if (macro2 and t >= t2) else macro
        if macro2 and t >= t2: u2 = t - t2; L2 = d - t2
        else: u2 = u; L2 = (t2 - split) if macro2 else L
        fr = kb(img(src), lerp(1.35, 1.12, ease(u2 / max(L2, 1))), cx + .04 * (u2 / max(L2, 1)), .5); fr = grade(fr, 'warm', fi, grain=4, vig=.65)
        fr = np.clip(fr * np.array([.95, 1.0, .95]), 0, 255).astype(np.uint8)
        # left scrim for type
        sc_ = np.linspace(1, 0, W // 2) ** 1.6; scr = np.zeros(W, np.float32); scr[:W // 2] = sc_; fr = (fr * (1 - .62 * scr[None, :, None])).astype(np.uint8)
        nutrient(fr, nut, nut_en, clamp((u - .2) / .5))
        if t >= t_how and not (macro2 and t >= t2):
            put(fr, epill(how), 110, H - 270, clamp((t - t_how) / .35))
        if how2 and t >= t2:
            put(fr, epill(how2), 110, H - 270, clamp((t - t2) / .35))
        if u < .12: fr = np.clip(fr.astype(np.int16) + int(70 * (1 - u / .12)), 0, 255).astype(np.uint8)
    return fr

def pumpkin(t, fi): return seed_scene(1, 'कद्दू के बीज', 'PUMPKIN SEEDS', 'ज़िंक', 'ZINC', cutout('pumpkin_cut.png'), 'pumpkin.jpg', 'pumpkin2.jpg', 'रोज़ 1 चम्मच · हल्का भूनकर', 6.65, 9.35, t, fi)
def sesame(t, fi):
    d = 9.8; split = d * .42
    if t < split: return seed_scene(2, 'काले तिल', 'BLACK SESAME', 'आयरन', 'IRON', dish('sesame.jpg'), 'sesame.jpg', 'sesame.jpg', '', 99, d, t, fi)
    u = t - split; L = d - split   # macro pull-back
    fr = kb(img('sesame.jpg'), lerp(4.2, 1.1, ease(u / L)), .52, .48, rot=lerp(6, 0, ease(u / L))); fr = blur(fr, lerp(6, 0, ease(u / 1.6)))
    fr = grade(fr, 'warm', fi, grain=4, vig=.75); fr = leak(fr, t, .6)
    sc_ = np.linspace(1, 0, W // 2) ** 1.6; scr = np.zeros(W, np.float32); scr[:W // 2] = sc_; fr = (fr * (1 - .62 * scr[None, :, None])).astype(np.uint8)
    nutrient(fr, 'आयरन', 'IRON', clamp((u - .2) / .5))
    if t >= 6.9: put(fr, epill('रोज़ 1 चम्मच · भूनकर या चटनी में'), 110, H - 270, clamp((t - 6.9) / .35))
    return fr
def sunflower(t, fi): return seed_scene(3, 'सूरजमुखी के बीज', 'SUNFLOWER SEEDS', 'विटामिन ई', 'VITAMIN E', dish('sunseed.jpg'), 'sunseed.jpg', 'sunseed.jpg', 'रोज़ 1 चम्मच · बिना नमक', 7.3, 9.4, t, fi)
def flax(t, fi): return seed_scene(4, 'अलसी', 'FLAXSEED', 'ओमेगा-3', 'OMEGA-3', dish('flax.jpg'), 'flax.jpg', 'flax.jpg', 'हमेशा पीसकर', 7.0, 12.75, t, fi,
                                   macro2='flaxjar.jpg', t2=9.3, how2='साबुत अलसी पचती नहीं · रोज़ 1 चम्मच')
def methi(t, fi): return seed_scene(5, 'मेथी दाना', 'FENUGREEK', 'प्रोटीन + आयरन', 'PROTEIN · IRON', dish('methi.jpg', z=2.3, cy=.58), 'methi.jpg', 'methi.jpg', '', 99, 10.95, t, fi,
                                    macro2='methi2.jpg', t2=7.45, how2='रात को भिगोइए · सुबह खाइए')

SEEDS = [('pumpkin.jpg', 'कद्दू'), ('sesame.jpg', 'तिल'), ('sunseed.jpg', 'सूरजमुखी'), ('flax.jpg', 'अलसी')]
def recipe(t, fi):   # local t: 0 = 59.87
    fr = dark_bg('flaxjar.jpg', tint=(.86, 1.0, .92)).copy(); fr = leak(fr, t, .8)
    gput(fr, 'सबसे आसान तरीका', 'nsd6', 120, W / 2, 150, clamp(t / .4), rise=30)
    jx, jy = W / 2, H * .62; jar = cutout('jar_cut.png')
    fr = shadow_floor(fr, jx, H * .95, 280, .5)
    pos = [(360, 420), (520, 800), (W - 360, 420), (W - 520, 800)]
    starts = [2.5, 3.5, 4.5, 6.15]; merge = 8.2
    for i, ((nm, lab), (px, py)) in enumerate(zip(SEEDS, pos)):
        v = t - starts[i]
        if v < 0: continue
        m = eout((t - merge) / .7) if t > merge else 0
        x = lerp(px, jx, m); y = lerp(py - (1 - eout(v / .4)) * 240, jy - 60, m); s = lerp(lerp(.4, 1, back(v / .4)), .2, m)
        put(fr, chip(nm, 210), x, y, min(1, v * 6) * (1 - m * .9), 'c', s)
        if v > .25 and m < .3:
            lb = epill(lab, 34); put(fr, lb, px, py + 150, clamp((v - .25) / .2) * (1 - m / .3), 'c')
        if i == 3 and 0 < t - 6.4 < 1.7 and m == 0:
            put(fr, epill('भूनकर पीसिए', 30), px, py - 160, clamp((t - 6.4) / .3) * clamp((8.0 - t) / .3), 'c')
    put(fr, jar, jx, jy, 1, 'c', 1.0 + .05 * eout((t - merge - .5) / .5) - .05 * eout((t - merge - 1.0) / .4))
    if t > 10.95:
        gput(fr, 'रोज़ सुबह 2 चम्मच', 'nsd6', 96, W / 2, H * .3, clamp((t - 10.95) / .4), GOLD, rise=20)
        put(fr, text_rgba('दही में या ऐसे ही', 'serif4', 44, CREAM), W / 2, H * .3 + 90, clamp((t - 11.5) / .4), 'c')
    if t > 14.55:
        put(fr, chip('methi2.jpg', 200), W - 330, H * .66, clamp((t - 14.55) / .3), 'c', lerp(.5, 1, back((t - 14.55) / .4)))
        put(fr, epill('मेथी · भिगोकर अलग से', 32), W - 330, H * .66 + 150, clamp((t - 14.8) / .3), 'c')
    return grade(fr, 'clean', fi, grain=4, vig=0)

def months(t, fi):   # local 0 = 76.0
    fr = dark_bg('pumpkin.jpg', tint=(.8, .95, .9), k=.32).copy()
    # framed diagram card with slight 3D tilt
    cw, ch = 1000, 560; c_ = card('follicle.png', cw, ch, 8, .27, .55, 1.5, 'clean')
    hh, ww = c_.shape[:2]; tilt = 1 - .1 * (1 - ease(t / 1.2))
    src = np.float32([[0, 0], [ww, 0], [ww, hh], [0, hh]]); dst = np.float32([[0, hh * (1 - tilt) / 2], [ww, 0], [ww, hh], [0, hh - hh * (1 - tilt) / 2]])
    c2 = cv2.warpPerspective(c_, cv2.getPerspectiveTransform(src, dst), (ww, hh))
    put(fr, c2, W * .68, H * .47, clamp(t / .4), 'c', lerp(.92, 1, eout(t / .8)))
    gput(fr, 'रोज़ खाइए', 'nsd6', 110, 430, 330, clamp((t - .1) / .4))
    if t > 1.5:
        put(fr, text_rgba('कम से कम', 'serif4', 44, CREAM), 430, 470, clamp((t - 1.5) / .3), 'c')
        gput(fr, '3 महीने', 'nsd6', 160, 430, 610, clamp((t - 1.7) / .4), GOLD)
    if t > 4.25:
        put(fr, epill('बाल लगभग 1 सेमी / महीना बढ़ते हैं'), 120, H - 250, clamp((t - 4.25) / .35))
    return grade(fr, 'clean', fi, grain=4, vig=.4)

def outro(t, fi):   # local 0 = 83.98
    fr = dark_bg('flaxjar.jpg', tint=(.86, 1.0, .92), k=.36).copy(); fr = leak(fr, t, .9)
    put(fr, text_rgba('NEXT EPISODE', 'osw', 30, GOLD, track=10), W / 2, H * .17, clamp(t / .4), 'c')
    gput(fr, 'बालों में तेल', 'nsd6', 200, W / 2, H * .38, clamp((t - .2) / .45), rise=40)
    put(fr, text_rgba('कब और कैसे लगाएँ', 'serif4', 52, CREAM), W / 2, H * .38 + 150, clamp((t - .8) / .4), 'c')
    jar = cutout('jar_cut.png'); put(fr, jar, W / 2, H * .9, clamp(t / .4), 'c', 1.1)
    if t > 4.25:
        put(fr, epill('कमेंट करें: आप कौन सा बीज खाते हैं?', 36), W / 2, H * .66, clamp((t - 4.25) / .35), 'c')
    return grade(fr, 'clean', fi, grain=4, vig=0)

SCENES = [(0.0, 6.85, hook), (6.85, 16.2, pumpkin), (16.2, 26.0, sesame), (26.0, 35.4, sunflower), (35.4, 48.15, flax),
          (48.15, 59.1, methi), (59.1, 75.9, recipe), (75.9, 83.7, months), (83.7, TOTAL, outro)]

# ---------------- subtitles (small, soft)
SUBS = [(0.2, 1.3, 'बाल झड़ रहे हैं?'), (1.8, 4.35, 'तो रसोई के ये पाँच बीज रोज़ खाइए'), (4.75, 6.6, 'बाल मज़बूत और घने होंगे'),
        (7.3, 9.0, 'पहला — कद्दू के बीज'), (9.0, 11.2, 'ये बालों का झड़ना कम करते हैं'), (11.5, 13.0, 'क्योंकि इनमें ज़िंक होता है'), (13.5, 16.1, 'रोज़ एक चम्मच, हल्का भूनकर खाइए'),
        (16.65, 18.2, 'दूसरा — काले तिल'), (18.7, 20.7, 'ये कमज़ोर बालों को ताकत देते हैं'), (21.0, 22.55, 'क्योंकि इनमें आयरन होता है'), (23.1, 25.9, 'रोज़ एक चम्मच, भूनकर या चटनी में'),
        (26.4, 28.4, 'तीसरा — सूरजमुखी के बीज'), (28.85, 30.65, 'ये बालों की जड़ों को बचाते हैं'), (31.0, 32.8, 'क्योंकि इनमें विटामिन ई होता है'), (33.3, 35.5, 'रोज़ एक चम्मच, बिना नमक वाले'),
        (36.1, 37.3, 'चौथा — अलसी'), (37.8, 39.65, 'ये रूखे बालों में चमक लाती है'), (40.0, 41.9, 'क्योंकि इसमें ओमेगा-थ्री होता है'), (42.4, 44.1, 'इसे हमेशा पीसकर खाइए'),
        (44.7, 47.1, 'साबुत अलसी पेट से वैसी ही निकल जाती है'), (47.6, 48.8, 'रोज़ एक चम्मच'),
        (49.2, 50.7, 'पाँचवाँ — मेथी दाना'), (51.2, 53.5, 'ये बालों को बनाने वाला प्रोटीन देता है'), (53.95, 55.1, 'साथ में आयरन भी'), (55.6, 59.5, 'रात को एक चम्मच भिगोइए, सुबह खा लीजिए'),
        (59.85, 61.1, 'अब सबसे आसान तरीका'), (61.6, 64.7, 'कद्दू, तिल और सूरजमुखी हल्का भून लीजिए'), (65.25, 66.75, 'अलसी भूनकर पीस लीजिए'),
        (67.3, 69.55, 'चारों को मिलाकर एक जार में भर लीजिए'), (70.05, 73.1, 'रोज़ सुबह दो चम्मच — दही में या ऐसे ही'), (73.65, 75.55, 'और मेथी, भिगोकर अलग से'),
        (76.1, 77.0, 'बस एक बात — रोज़ खाइए'), (77.4, 79.7, 'कम से कम तीन महीने'), (80.15, 81.4, 'बाल धीरे बढ़ते हैं'), (81.9, 83.4, 'फर्क भी धीरे दिखता है'),
        (84.0, 87.4, 'अगले वीडियो में — बालों में तेल कब और कैसे लगाएँ'), (87.95, 91.6, 'कमेंट में बताइए, आप कौन सा बीज पहले से खाते हैं')]
SCRIM = (np.clip((np.arange(H) - (H - 190)) / 190, 0, 1) ** 1.5 * .7).astype(np.float32)[:, None, None]
def subtitle(fr, T):
    fr[:] = (fr * (1 - SCRIM)).astype(np.uint8)
    for s, e, txt in SUBS:
        if s - .05 <= T <= e + .25:
            a = clamp((T - s + .05) / .18) * clamp((e + .25 - T) / .2)
            im = text_rgba(txt, 'nsd6', 34, (250, 247, 240), shadow=6)
            put(fr, im, W / 2, H - 62, a, 'c')

LOGO = None
def logo(fr):
    global LOGO
    if LOGO is None:
        l = cv2.imread('/home/claude/studio/fnh_logoB_2048.png', cv2.IMREAD_UNCHANGED); l = cv2.cvtColor(l, cv2.COLOR_BGRA2RGBA)
        LOGO = cv2.resize(l, (84, int(l.shape[0] * 84 / l.shape[1])), interpolation=cv2.INTER_AREA)
    put(fr, LOGO, W - 130, 40, .85)

def frame(T, fi):
    for i, (s, e, fn) in enumerate(SCENES):
        if s <= T < e or (i == len(SCENES) - 1 and T >= s):
            fr = fn(T - s, fi)
            # soft dissolve from previous scene
            if i > 0 and T - s < .35:
                ps, pe, pfn = SCENES[i - 1]; pv = pfn(pe - ps - .001, fi); k = ease((T - s) / .35)
                fr = (blur(pv, 8 * k) * (1 - k) + fr * k).astype(np.uint8)
            break
    subtitle(fr, T); logo(fr)
    return fr

if __name__ == '__main__':
    if sys.argv[1] == 'stills':
        for x in sys.argv[2].split(','):
            T = float(x); fr = frame(T, 0); cv2.imwrite(f'/tmp/f77_{T:.1f}.jpg', cv2.cvtColor(fr, cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 90])
        sys.exit()
    f0, f1, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    tmp = out.replace('.mp4', '.tmp.mp4')
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
    for k in range(f0, f1):
        p.stdin.write(frame(k / FPS, k).tobytes())
    p.stdin.close(); p.wait()
    if p.returncode == 0: os.replace(tmp, out)
