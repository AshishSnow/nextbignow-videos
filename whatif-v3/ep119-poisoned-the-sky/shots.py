# ep119 shots: each phrase gets acted shots; camera never still; whip into every location change.
import sys; sys.path.insert(0, '/home/claude/midgley')
from comp import *
from finish import finish
L = json.load(open(D + '/lines.json')); WD = json.load(open(D + '/words.json'))
S = [l['start'] for l in L] + [L[-1]['start'] + L[-1]['dur']]; END = S[-1] + .4; TOTAL = END + 1.6
def wf(i, w):
    w0 = w.lower()
    for (x, a, b) in WD:
        if S[i] - .3 <= a < S[i + 1] + .2 and w0 in x.lower().strip('.,?!"'): return a
    tx = L[i]['text'].lower(); return S[i] + L[i]['dur'] * max(0, tx.find(w0)) / len(tx)
def plate(fr, name, cam, depth=.55, s=1.75, y=960, tint=None, blur=0):
    if blur or tint is not None:
        lay = np.zeros((H, W, 3), np.float32); place(lay, name, 540, y, s, 0, 1, None, cam, depth)
        if blur: lay = cv2.GaussianBlur(lay, (0, 0), blur)
        if tint is not None: lay *= np.array(tint, np.float32)
        fr[:] = lay
    else: place(fr, name, 540, y, s, 0, 1, None, cam, depth)
def shake(cam, T, t, amp=14, dur=.35):
    if 0 <= T - t < dur: k = 1 - (T - t) / dur; cam.sx += amp * k * math.sin(T * 95); cam.sy += amp * k * math.cos(T * 83)
def fumes(fr, cam, x0, y0, x1, y1, T, col=(134, 194, 60), n=4):
    for k in range(n):
        pts = []
        for j in range(14):
            u = j / 13; x = x0 + (x1 - x0) * u + 26 * math.sin(T * 3 + k * 1.7 + u * 7); y = y0 + (y1 - y0) * u + 10 * math.cos(T * 2 + k + u * 5)
            pts.append(world_pt(cam, x + k * 14, y))
        cv2.polylines(fr, [np.array(pts, np.int32)], False, tuple(float(c) for c in col), 9, cv2.LINE_AA)
        cv2.polylines(fr, [np.array(pts, np.int32)], False, (23, 11, 8), 2, cv2.LINE_AA)
def bg_life(fr, cam, T, kind='dust'):
    rs = np.random.RandomState(7)
    for k in range(26):
        x = (rs.rand() * W + T * (12 + 20 * rs.rand())) % W; y = (rs.rand() * H - T * (8 + 14 * rs.rand())) % H
        cv2.circle(fr, (int(x), int(y)), int(2 + 2 * rs.rand()), (255, 220, 190) if kind == 'dust' else (220, 220, 230), -1, cv2.LINE_AA)
# ---------- shots
def sh_pour(T, t0, fr):
    k = T - t0; cam = Cam(1.0 + .1 * eout(k / 3), 540, 980 - 40 * eout(k / 3)); plate(fr, 'press_back', cam)
    tp = wf(0, 'pours'); ts = S[1]
    expr = 'smug' if T > ts - .1 else ('neutral' if T < tp else 'neutral')
    tilt = 70 * eout((T - tp) / .4) if T > tp else 0
    midgley(fr, cam, 560, 1290, .85, expr, T, -6 * spring(T - ts) if T > ts else 0, 0, 38 if T > tp else 18, 30 if T > tp else 12)
    bx, by = 560 - 165 * .85 - math.sin(math.radians(38 if T > tp else 18)) * 460 * .85, 1290 - 300 * .85 + 460 * .85 * math.cos(math.radians(38 if T > tp else 18)) - 60
    place(fr, 'beaker', bx, by, .9, -tilt * .6, 1, None, cam)
    if T > tp + .2:  # green pour onto the other hand
        hx, hy = 560 + 165 * .85 + math.sin(math.radians(30)) * 460 * .85, 1290 - 300 * .85 + 460 * .85 * math.cos(math.radians(30))
        p0 = world_pt(cam, bx - 60, by - 40); p1 = world_pt(cam, hx - 30, hy - 60)
        pts = [(p0[0] + (p1[0] - p0[0]) * u + 14 * math.sin(T * 9 + u * 8), p0[1] + (p1[1] - p0[1]) * u) for u in np.linspace(0, 1, 14)]
        cv2.polylines(fr, [np.array(pts, np.int32)], False, (134, 194, 60), 16, cv2.LINE_AA); cv2.polylines(fr, [np.array(pts, np.int32)], False, (23, 11, 8), 3, cv2.LINE_AA)
    for k2, (x, sc, e) in enumerate(((170, 1.05, 'rep_s' if T > tp + .3 else 'rep_n'), (930, 1.15, 'rep_s' if T > tp + .5 else 'rep_n'))):
        place(fr, e, x, 1800 + 6 * math.sin(T * 2 + k2), sc, 0, 1, None, cam, 1.25)
    bg_life(fr, cam, T)
def sh_smile(T, t0, fr):
    k = T - t0; cam = Cam(1.0 + .05 * k, 540, 960); plate(fr, 'press_back', cam, .4, blur=9)
    place(fr, 'body', 540, 1700, 1.5, 0, 1, (380, 450), cam)
    r = -7 * spring(k); dy = -10 * spring(k) + 4 * math.sin(T * 9) * (k > .3)
    place(fr, 'neck', 540, 1130, 1.5, 0, 1, (380, 30), cam); place(fr, 'h_smug', 540, 1130 + dy, 1.5, r, 1, (300, 650), cam)
def sh_name(T, t0, fr):
    tl = wf(2, 'lead'); k = T - t0
    if T < tl - .05:
        cam = Cam(1.05, 540 - 30 * k, 950); plate(fr, 'press_back', cam, .5)
        midgley(fr, cam, 540, 1250, .8, 'neutral' if k < .6 else 'smug', T, 0, 0, 12, 12)
        u = eout((k - .2) / .4)
        if u > 0:
            card = np.zeros((150, 760, 4), np.float32); card[..., :3] = (244, 231, 201); card[..., 3] = 255; card[:6] = card[-6:] = (23, 11, 8, 255); card[:, :6] = card[:, -6:] = (23, 11, 8, 255)
            im = Image.fromarray(card.astype(np.uint8)); d = ImageDraw.Draw(im); f = ImageFont.truetype('/home/claude/fonts/PlayfairDisplay.ttf', 64)
            d.text((34, 14), 'Thomas Midgley', font=f, fill=(23, 11, 8)); d.text((36, 96), 'CHEMIST  ·  GENERAL MOTORS  ·  1924', font=ImageFont.truetype('/home/claude/fonts/IBMPlexMono-Medium.ttf', 28), fill=(77, 20, 10))
            a = np.array(im).astype(np.float32); a[..., :3] *= a[..., 3:] / 255
            place(fr, a, 540, 420, 1.0, -2 + 3 * (1 - u), u)
    else:
        k = T - tl; cam = Cam(1.0 + .06 * k, 540, 960); plate(fr, 'road', cam, .5)
        shake(cam, T, tl + .25, 10, .5); shake(cam, T, tl + .9, 10, .5)
        place(fr, 'car_b', 520 + 40 * math.sin(T * 30) * (k < 1.4), 1300, 1.25, 2 * math.sin(T * 40) * (k < 1.4), 1, None, cam)
        if T > wf(2, 'knocking') - .2:
            f = ImageFont.truetype('/home/claude/fonts/Fredoka.ttf', 110); f.set_variation_by_name('Bold')
            for j, (x, y, r) in enumerate(((300, 1020, -10), (760, 960, 8))):
                if k > .3 + j * .35:
                    im = Image.new('RGBA', (520, 180)); d = ImageDraw.Draw(im); d.text((10, 20), 'KNOCK!', font=f, fill=(232, 179, 58), stroke_width=8, stroke_fill=(23, 11, 8))
                    a = np.array(im).astype(np.float32); a[..., :3] *= a[..., 3:] / 255; place(fr, a, x, y, .8 + .15 * spring(k - .3 - j * .35), r, 1, None, cam)
        place(fr, 'gas_pump', 900, 1350, .9 * eout(k / .4) + .01, 0, 1, None, cam)
def sh_plant(T, t0, fr):
    k = T - t0; cam = Cam(1.08, 540 + 40 * k, 980); plate(fr, 'plant', cam, .5)
    td = wf(3, 'dead')
    for j in range(5):
        u = spring(T - td - j * .12) if T > td else 0
        if u > 0: place(fr, f'helmet{j}', 220 + j * 160, 1520, .9 * u, -8 + j * 4, 1, None, cam)
    pulse = .5 + .5 * math.sin(T * 9); fr *= (1 + .14 * pulse * np.array((1, -.3, -.3), np.float32))
    bg_life(fr, cam, T, 'smoke')
def sh_loony(T, t0, fr):
    k = T - t0; tl = wf(4, 'loony'); cam = Cam(1.0 + .04 * k, 540, 960, 3 * math.sin(T * 1.6)); plate(fr, 'plant', cam, .3, blur=10, tint=(.7, 1.0, .6))
    place(fr, 'worker_sick', 540 + 20 * math.sin(T * 2.3), 1100, 1.25, 4 * math.sin(T * 2.7), 1, None, cam)
    if T > tl - .05:
        u = spring(T - tl + .05); place(fr, 'newspaper', 540, 760, 1.05 * (1.6 - .6 * u) if u < 1 else 1.05, -4 * u, 1, None, cam); shake(cam, T, tl, 16, .3)
def sh_inhale(T, t0, fr):
    k = T - t0; cam = Cam(1.25 + .12 * eout(k / 2.5), 560, 860); plate(fr, 'press_back', cam, .5)
    tm = wf(5, 'minute')
    midgley(fr, cam, 560, 1290, .85, 'blink' if (k % 1.4) < .7 else 'neutral', T, 8, 10, 14, 14, lean=-6)
    place(fr, 'beaker', 520, 1060, .9, 0, 1, None, cam); fumes(fr, cam, 520, 1000, 560, 760, T)
    if T > tm - .3:
        u = eout((T - tm + .3) / .3); place(fr, 'stopwatch', 850, 520, .55 * u, 0, 1, None, None)
        ang = 6.283 * clamp((T - tm) / 1.8); c = (850, 520); r = 62
        cv2.line(fr, c, (int(c[0] + r * math.sin(ang)), int(c[1] - r * math.cos(ang))), (77, 20, 10), 6, cv2.LINE_AA)
    place(fr, 'rep_s', 960, 1760, 1.1, 0, 1, None, cam, 1.3)
def sh_everyday(T, t0, fr):
    k = T - t0; cam = Cam(1.0 + .04 * k, 540, 960); plate(fr, 'press_back', cam, .4, blur=9)
    place(fr, 'body', 540, 1700, 1.5, 0, 1, (380, 450), cam); place(fr, 'neck', 540, 1130, 1.5, 0, 1, (380, 30), cam)
    e = 'smug' if (k % .9) < .7 else 'blink'; place(fr, 'h_' + e, 540, 1130 - 12 * spring(k) + 6 * math.sin(T * 10), 1.5, -8 * spring(k), 1, (300, 650), cam)
    place(fr, 'hand_lit', 260, 1240, 1.1, -15 + 10 * math.sin(T * 6), 1, None, cam)
def sh_letter(T, t0, fr):
    k = T - t0; cam = Cam(1.0 + .08 * k, 540, 960, -2 + .8 * k); plate(fr, 'press_back', cam, .5, blur=12, tint=(.55, .6, .95))
    place(fr, 'letter', 560, 860, 1.25, -3 + .8 * k, 1, None, cam)
    place(fr, 'h_fear', 270, 1300, .62, 6 * math.sin(T * 3), 1, None, cam, 1.2)
def sh_cars(T, t0, fr):
    k = T - t0; cam = Cam(1.0, 540 + 20 * k, 960); plate(fr, 'road', cam, .45)
    for j, nm in enumerate(('car_g', 'car_b', 'car_g')):
        x = 1400 - ((k * 520 + j * 520) % 2000); place(fr, nm, x, 1300 + j * 12, 1.0, 0, 1, None, cam)
    place(fr, 'gas_pump', 170, 1240, .9, 0, 1, None, cam, 1.15)
    yr = int(1923 + (2021 - 1923) * eout(k / max(.8, S[9] - t0 - .3)))
    im = Image.new('RGBA', (700, 220)); d = ImageDraw.Draw(im); f = ImageFont.truetype('/home/claude/fonts/PlayfairDisplay.ttf', 190)
    d.text((40, -10), str(yr), font=f, fill=(244, 231, 201), stroke_width=7, stroke_fill=(23, 11, 8))
    a = np.array(im).astype(np.float32); a[..., :3] *= a[..., 3:] / 255; place(fr, a, 560, 560, 1.0)
def sh_stage(T, t0, fr):
    k = T - t0; tf = wf(9, 'freon'); tfr = wf(9, 'fridges'); cam = Cam(1.02 + .05 * k, 540, 1000); plate(fr, 'stage', cam, .5)
    midgley(fr, cam, 560, 1280, .78, 'smug' if k > .4 else 'neutral', T, 0, 0, 20, 95 if T > tf else 20)
    if T > tfr - .1: place(fr, 'fridge', 220, 1280, .8 * spring(T - tfr + .1), 0, 1, None, cam)
    if T > tf - .05: place(fr, 'canister', 860, 940, .55 * spring(T - tf + .05), 10, 1, None, cam)
    bg_life(fr, cam, T)
def sh_candle(T, t0, fr):
    k = T - t0; tb = wf(10, 'blows'); ts = wf(10, 'safe'); cam = Cam(1.3, 600 - 20 * k, 900); plate(fr, 'stage', cam, .4, blur=8)
    e = 'smug' if T > ts - .2 else ('shock' if tb < T < tb + .5 else 'neutral')
    midgley(fr, cam, 460, 1330, .85, e, T, 0, 0, 20, 20)
    fumes(fr, cam, 820, 860, 560, 760, T, (190, 210, 255), 2)
    place(fr, 'candle', 820, 1180, .9, 0, 1, None, cam)
    if T < tb + .25:
        fl = 1 - clamp((T - tb) / .25); place(fr, 'flame', 820 + 8 * math.sin(T * 13), 905, .9 * (.4 + .6 * fl), 6 * math.sin(T * 17) - 25 * (1 - fl), fl, (50, 150), cam)
    else:
        sm = [];
        for j in range(16): u = j / 15; sm.append(world_pt(cam, 820 + 30 * math.sin(T * 2 + u * 6) * u, 900 - u * 300 * clamp((T - tb) / 1.2)))
        cv2.polylines(fr, [np.array(sm, np.int32)], False, (200, 200, 210), 6, cv2.LINE_AA)
def sh_ozone(T, t0, fr):
    k = T - t0; th = wf(11, 'hole'); cam = Cam(1.0 + .06 * k, 540, 960, .5 * k); plate(fr, 'space', cam, .3)
    h = int(clamp((T - th + .2) / 1.0) * 5) if T > th - .2 else 0
    place(fr, f'earth{h}', 540, 1040, 1.05, -10 + 3 * k, 1, None, cam); shake(cam, T, th, 14, .4)
def sh_polio(T, t0, fr):
    k = T - t0; cam = Cam(1.05 + .05 * k, 540, 1080); plate(fr, 'bedroom', cam, .5)
    midgley(fr, cam, 560, 1350, .7, 'fear' if k > .4 else 'neutral', T, -10, 20, 10, 10, body='pj_body', handL=False, handR=False)
    bl = np.zeros((H, W, 3), np.float32); place(fr, 'wheelchair', 900, 1500, .85 * spring(k - .5) if k > .5 else .01, 0, 1, None, cam)
    q = [(160, 1420), (980, 1410), (1000, 1700), (140, 1700)]; pts = np.array([world_pt(cam, *p, .5) for p in q], np.int32); cv2.fillPoly(fr, [pts], (217, 196, 154), cv2.LINE_AA); cv2.polylines(fr, [pts], True, (23, 11, 8), 5, cv2.LINE_AA)
def ropes(fr, cam, T, targets, sway=0.0, wheel_rot=0.0):
    for j, (px, tx, ty) in enumerate(targets):
        place(fr, 'pulley', px, 240, .55, wheel_rot * (1 if j % 2 else -1), 1, None, cam)
        a = world_pt(cam, px + 60, 260); b = world_pt(cam, tx + sway * 40 * math.sin(T * 1.5 + j), ty)
        cv2.line(fr, (int(a[0]), int(a[1])), (int(b[0]), int(b[1])), (217, 196, 154), 7, cv2.LINE_AA); cv2.line(fr, (int(a[0]) + 3, int(a[1])), (int(b[0]) + 3, int(b[1])), (77, 20, 10), 2, cv2.LINE_AA)
def sh_pulley(T, t0, fr):
    k = T - t0; tilt = eout(k / 2.5); cam = Cam(1.0, 540, 1200 - 420 * tilt); plate(fr, 'bedroom', cam, .5)
    lift = 60 * eout((k - 1.5) / 1.5) if k > 1.5 else 0
    midgley(fr, cam, 560, 1350 - lift, .7, 'smug' if k > 1.2 else 'neutral', T, 0, 0, 150, 150, body='pj_body')
    ropes(fr, cam, T, ((300, 420, 1200 - lift), (760, 700, 1200 - lift)), 0, k * 120)
def sh_found(T, t0, fr):
    k = T - t0; cam = Cam(1.05 + .05 * k, 560, 1000); plate(fr, 'bedroom', cam, .5, tint=(.45, .5, .75))
    ropes(fr, cam, T, ((300, 480, 900), (760, 640, 900)), 1.0, 0)
    place(fr, 'harness', 560 + 30 * math.sin(T * 1.5), 1000, 1.0, 6 * math.sin(T * 1.5), 1, (160, 0), cam)
    q = [(160, 1420), (980, 1410), (1000, 1700), (140, 1700)]; pts = np.array([world_pt(cam, *p, .5) for p in q], np.int32); cv2.fillPoly(fr, [pts], (150, 140, 120), cv2.LINE_AA); cv2.polylines(fr, [pts], True, (23, 11, 8), 5, cv2.LINE_AA)
def sh_killed(T, t0, fr):
    k = T - t0; cam = Cam(2.0 + .3 * eout(k / 1.2), 300, 360); plate(fr, 'bedroom', cam, .6, tint=(.4, .45, .7))
    ropes(fr, cam, T, ((300, 480, 900),), .4, 30 * math.exp(-k * 2) * math.sin(k * 8))
def sh_sky(T, t0, fr):
    k = T - t0; cam = Cam(1.25 - .25 * eout(k / 2.5), 540, 1000); plate(fr, 'space', cam, .3)
    place(fr, 'earth5', 540, 1040, 1.05, -6 + 2 * k, 1, None, cam)
    for j in range(5):
        u = (k * .3 + j / 5) % 1; x, y = world_pt(cam, 250 + j * 140, 640 - 200 * u)
        cv2.circle(fr, (int(x), int(y)), int(30 + 40 * u), (90, 100, 80), -1, cv2.LINE_AA)
SHOTS = [(0, sh_pour), (1, sh_smile), (2, sh_name), (3, sh_plant), (4, sh_loony), (5, sh_inhale), (6, sh_everyday), (7, sh_letter), (8, sh_cars), (9, sh_stage),
         (10, sh_candle), (11, sh_ozone), (12, sh_polio), (13, sh_pulley), (14, sh_found), (15, sh_killed), (16, sh_sky)]
CHUNKS = []
for i in range(len(L)):
    ws = [w for w in WD if S[i] - .3 <= w[1] < S[i + 1] - .02]; cur = []
    for w in ws:
        cur.append(w)
        if len(cur) == 3 or w[0].endswith(('.', ',', '?')): CHUNKS.append(cur); cur = []
    if cur: CHUNKS.append(cur)
def frame(T):
    j = max(k for k in range(len(SHOTS)) if T >= (S[SHOTS[k][0]] - .1 if k else 0)); i0, fn = SHOTS[j]; t0 = S[i0] - .1 if j else 0
    fr = np.zeros((H, W, 3), np.float32); fn(T, t0, fr)
    if j and T - t0 < 5 / 30: fr = blur_whip(fr, (T - t0) / (5 / 30))
    fr = finish(fr, T)
    out = np.clip(fr, 0, 255).astype(np.uint8)
    ch = next((c for c in CHUNKS if c[0][1] - .03 <= T <= (c[-1][2] + .15)), None)
    if ch: out = caption(out, [w[0].strip('.,?!"') for w in ch], int((T - ch[0][1]) * 30))
    return out
