"""Two 9:16 reels cut from the Micromax documentary voice. Same look as the long video, laid out vertically.
usage: render_reel.py A|B audio | still t.. | range f0 f1 out | nframes"""
import sys, os, math, json, time, subprocess
import numpy as np
import skia
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import doc_kit as K
K.W, K.H = 1080, 1920
from doc_kit import *
from objects import *
W, H = 1080, 1920
WORDS = json.load(open(os.path.join(HERE, 'work', 'align.json')))
PUNCT = '.,।?!"…:;\'’‘“”-'


def norm(s): return s.strip(PUNCT).lower()


def idx(tok, after=0):
    for i in range(after, len(WORDS)):
        if norm(WORDS[i][0]).startswith(tok.lower()): return i
    raise KeyError(tok)


def span(a_tok, b_tok, after=0):
    """word index range from the first a_tok (after `after`) to the first b_tok after it (inclusive)"""
    i = idx(a_tok, after); j = idx(b_tok, i); return i, j


REEL = sys.argv[1]
if REEL == 'A':
    TITLE = ('SAMSUNG KO HARAYA,', 'AB OPPO KE PHONE BANATA HAI')
    SPANS = [span('2014', 'दिया'), span('सिर्फ़', 'गया'), (idx('अजीब') - 4, idx('था', idx('अजीब'))), span('और', 'smartphones', idx('उनचास')), span('comment', 'था', idx('subscribe'))]
else:
    TITLE = ('JIO NE MICROMAX KO', 'KAISE KHATAM KIYA?')
    s0 = idx('2016', idx('इक्यावन'))
    SPANS = [(s0 - 2, idx('लगे', s0)), (idx('पहला', s0), idx('थे', idx('2g', s0))), (idx('गोदाम', s0), idx('था', idx('बिक्री', s0))), span('दूसरा', 'गया', s0), span('2015', 'था', s0), span('कुछ', 'बचा', idx('पौने', s0))]

GAP = 0.12
SEGS = []; tt = 0.0
for (i, j) in SPANS:
    a = WORDS[i][1] - 0.08; b = WORDS[j][2] + 0.18
    SEGS.append((a, b, tt)); tt += (b - a) + GAP
DURATION = tt + 0.6


def T(tok, k):
    """reel-time of the first tok inside segment k"""
    i, j = SPANS[k]
    for x in range(i, j + 1):
        if norm(WORDS[x][0]).startswith(tok.lower()):
            a, b, o = SEGS[k]; return WORDS[x][1] - a + o
    raise KeyError(tok)


def seg_of(t):
    k = 0
    for n, (a, b, o) in enumerate(SEGS):
        if t >= o: k = n
    return k


def title_block(c, k, y=330):
    text(c, TITLE[0], W / 2, y, 'xb', 64, WHITE, a=eo(k), maxw=940)
    text(c, TITLE[1], W / 2, y + 84, 'xb', 64, YEL, a=eo(k), maxw=940, glow=YEL)


def cover(c):
    dark_bg(c, 0.0, (40, 90, 60)); bokeh(c, 0.0, (120, 255, 170), 0.9)
    title_block(c, 1.0, 400)
    smartphone(c, W / 2, 950, 620, 0.0, screen_text([('MICROMAX', 0.07, GREEN, 'xb'), ('2014: #1', 0.06, WHITE, 'xb')] if REEL == 'A' else [('4G', 0.14, YEL, 'xb'), ('FREE DATA', 0.06, WHITE, 'xb')], (10, 40, 30) if REEL == 'A' else (14, 30, 90)), glow=GREEN if REEL == 'A' else BLUE)
    brand_reel(c)


def brand_reel(c):
    text(c, 'OOPS', W / 2, 1480, 'xb', 26, WHITE, a=0.9, track=4)
    text(c, 'MY BUSINESS', W / 2, 1512, 'b', 18, WHITE, a=0.7, track=4)


def scene_A(c, t, k, lt):
    if k == 0:
        dark_bg(c, t, (40, 60, 110)); bokeh(c, t, (120, 200, 255), 0.8)
        title_block(c, pr(t, 0, 0.3))
        tp = T('पीछे', 0) - 0.3
        hs = 520; hm = 400 + 240 * eio(pr(t, tp, 1.2))
        for (x, h, nm, col, scrc) in ((330, hs, 'SAMSUNG', WHITE, (20, 40, 110)), (750, hm, 'MICROMAX', GREEN, (10, 60, 40))):
            smartphone(c, x, 1180 - h / 2, h, t, screen_text([(nm, 0.06, col, 'xb')], scrc), glow=GREEN if (nm == 'MICROMAX' and t > tp) else None)
        if t > tp + 0.4: trophy(c, 525, 640, 0.8, eo(pr(t, tp + 0.4, 0.5)))
        chip(c, '2014 · INDIA', W / 2, 1300, pr(t, 0.3, 0.4), WHITE, INK, 30)
    elif k == 1:
        dark_bg(c, t, (110, 25, 25)); bokeh(c, t, (255, 90, 90), 0.8)
        kk = pr(lt, 0.2, SEGS[1][1] - SEGS[1][0] - 0.8); frac = lerp(0.16, 0.01, eio(kk))
        text(c, 'MARKET SHARE', W / 2, 520, 'b', 32, GREY, track=6)
        battery(c, W / 2, 860, 760, frac / 0.16 * 0.95, GREEN if frac > 0.06 else RED, '%d%%' % max(1, round(frac * 100)), t)
        chip(c, 'SIRF 4 SAAL MEIN', W / 2, 1160, pr(lt, 0.6, 0.4), WHITE, INK, 36)
    elif k == 2:
        dark_bg(c, t, (110, 40, 30)); bokeh(c, t, (255, 120, 90), 0.8)
        text(c, 'AUR AAJ?', W / 2, 460, 'xb', 90, YEL, a=eo(pr(lt, 0, 0.4)), glow=YEL)
        cur = 0 if t < T('chinese', 2) else 1
        conveyor(c, t, 880, ['MICROMAX', 'OPPO·VIVO'], cur=cur, colour=GREEN if cur == 0 else RED)
        chip(c, 'UNHI CHINESE BRANDS KE PHONE', W / 2, 1220, pr(t, T('chinese', 2) + 0.2, 0.4), RED, WHITE, 34)
    elif k == 3:
        dark_bg(c, t, (60, 40, 120)); bokeh(c, t, (200, 160, 255), 0.8)
        text(c, 'AAJ YE FACTORY', W / 2, 420, 'xb', 76, WHITE, a=eo(pr(lt, 0, 0.4)))
        text(c, 'BANATI HAI', W / 2, 510, 'xb', 76, YEL, a=eo(pr(lt, 0.2, 0.4)), glow=YEL)
        cur = 0 if t < T('vivo', 3) else (1 if t < T('lenovo', 3) else 2)
        conveyor(c, t, 900, ['OPPO', 'VIVO', 'LENOVO'], cur=cur, colour=[GREEN, BLUE, RED][cur])
    else:
        dark_bg(c, t, (90, 40, 140)); bokeh(c, t, (200, 160, 255), 0.8)
        text(c, 'AAPKA PEHLA PHONE', W / 2, 520, 'xb', 76, WHITE, a=eo(pr(lt, 0, 0.4)))
        text(c, 'KAUNSA THA?', W / 2, 620, 'xb', 76, YEL, a=eo(pr(lt, 0.3, 0.4)), glow=YEL)
        for i, (lab, col) in enumerate((('NOKIA?', GREY), ('MICROMAX?', GREEN), ('SAMSUNG?', BLUE))):
            smartphone(c, 250 + i * 290, 980, 400, t, screen_text([(lab, 0.06, col, 'xb')]), a=eo(pr(lt, 0.3 + i * 0.2, 0.4)), tilt_deg=(i - 1) * 10)
        chip(c, 'COMMENT KARO', W / 2, 1300, pr(lt, 0.9, 0.4), RED, WHITE, 40)


def scene_B(c, t, k, lt):
    if k == 0:
        c.drawRect(skia.Rect.MakeXYWH(0, 0, W, H), P(BLACK)); bokeh(c, t, (255, 90, 90), 0.5)
        title_block(c, 1.0)
        text(c, '2016', W / 2, 900, 'xb', 220, WHITE, a=eo(pr(lt, 0.2, 0.6)), glow=WHITE)
        chip(c, 'DO JHATKE', W / 2, 1060, pr(t, T('झटके', 0) - 0.1, 0.4), RED, WHITE, 48)
    elif k == 1:
        dark_bg(c, t, (30, 60, 160)); bokeh(c, t, (120, 170, 255), 0.8)
        chip(c, 'JHATKA #1: JIO · SEPT 2016', W / 2, 330, pr(lt, 0, 0.4), RED, WHITE, 36)
        if t < T('problem', 1) - 0.2:
            def scr(cc, sx, sy, sw, sh):
                cc.drawRect(skia.Rect.MakeXYWH(sx, sy, sw, sh), P((14, 30, 90)))
                signal(cc, sx + sw * 0.25, sy + sh * 0.35, sw * 0.22, min(4, int(lt * 2)), WHITE, '4G', YEL)
                text(cc, 'FREE DATA', sx + sw / 2, sy + sh * 0.58, 'xb', sw * 0.13, WHITE)
                text(cc, 'FREE CALLS', sx + sw / 2, sy + sh * 0.7, 'xb', sw * 0.11, YEL)
            smartphone(c, W / 2, 850, 760, t, scr, glow=BLUE)
            text(c, 'POORA DESH 4G DHOONDHNE LAGA', W / 2, 1340, 'xb', 44, YEL, a=eo(pr(t, T('पूरा', 1) - 0.2, 0.5)), glow=YEL)
        else:
            t1 = T('problem', 1) - 0.2
            text(c, 'MICROMAX: ~40 MODELS', W / 2, 470, 'xb', 54, WHITE, a=eo(pr(t, t1, 0.5)))
            flip = pr(t, T('2g', 1) - 0.2, 1.0)
            for i in range(40):
                ki = pr(t, t1 + 0.2 + i * 0.03, 0.3)
                if ki <= 0: continue
                x = 150 + (i % 8) * 112; y = 600 + (i // 8) * 140; red = flip > i / 40
                def sc2(cc, sx, sy, sw, sh, red=red):
                    cc.drawRect(skia.Rect.MakeXYWH(sx, sy, sw, sh), P((60, 14, 14) if red else (20, 24, 30)))
                    if red: text(cc, '3G', sx + sw / 2, sy + sh * 0.6, 'xb', sw * 0.38, RED)
                smartphone(c, x, y + 50, 120, t, sc2, a=eo(ki))
            chip(c, 'ZYADATAR SIRF 2G / 3G', W / 2, 1380, pr(t, T('2g', 1) + 0.3, 0.4), RED, WHITE, 34)
    elif k == 2:
        dark_bg(c, t, (90, 70, 20)); bokeh(c, t, (255, 200, 120), 0.8)
        text(c, 'GODAAM BHARE', W / 2, 420, 'xb', 80, WHITE, a=eo(pr(lt, 0, 0.4)))
        stack_boxes(c, t, SEGS[2][2], W / 2, 1200, cols=5, rows=5, w=170)
        ku = pr(t, T('चाहता', 2) - 0.3, 0.3)
        if ku > 0:
            c.save(); c.translate(W / 2, 820); c.rotate(-12); sc_ = lerp(2.2, 1.0, eo(ku)); c.scale(sc_, sc_)
            c.drawPath(rrect(-250, -70, 500, 140, 14), S(RED, 12)); text(c, 'UNSOLD', 0, 40, 'xb', 104, RED); c.restore()
        chip(c, 'NAYE PHONE KA PAISA = PURANE KI BIKRI', W / 2, 1360, pr(t, T('पैसा', 2) - 0.2, 0.4), YEL, INK, 30)
    elif k == 3:
        dark_bg(c, t, (90, 30, 30)); bokeh(c, t, (255, 120, 90), 0.8)
        kn = pr(t, T('नोटबंदी', 3) - 0.2, 0.5)
        chip(c, 'JHATKA #2: NOTEBANDI · NOV 2016', W / 2, 330, kn, RED, WHITE, 34)
        for i, (val, x, y, r) in enumerate((('500', 380, 760, -8), ('1000', 640, 860, 6), ('500', 520, 1000, -4))):
            fall = pr(t, T('cash', 3) + 1.5 + i * 0.15, 1.2)
            note(c, x, y + 700 * eio(fall) ** 2, 420, val, r + 40 * fall, (150, 170, 130) if val == '500' else (190, 150, 170), a=max(0.2, eo(kn)))
        if kn >= 1:
            c.drawLine(180, 640, 900, 1140, S(RED, 18)); c.drawLine(900, 640, 180, 1140, S(RED, 18))
        chip(c, 'CASH GAYAB = CUSTOMER GAYAB', W / 2, 1360, pr(t, T('cash', 3) + 1.4, 0.4), YEL, INK, 34)
    else:
        dark_bg(c, t, (110, 25, 25)); bokeh(c, t, (255, 90, 90), 0.8)
        text(c, 'MICROMAX · MARKET SHARE', W / 2, 420, 'b', 30, GREY, track=5)
        k1 = pr(t, T('सोलह', 4) - 0.3, 0.8)
        battery(c, W / 2, 680, 640, 0.95 * eio(k1), GREEN, '16.2%', t)
        text(c, '2015', W / 2, 860, 'b', 28, GREY, track=4, a=eo(k1))
        if k >= 5:
            k2 = pr(t, T('idc', 5) - 0.2, 0.8)
            battery(c, W / 2, 1100, 640, 0.06 * eio(k2), RED, '~1%', t)
            text(c, 'KUCH SAAL BAAD · IDC', W / 2, 1280, 'b', 28, GREY, track=4, a=eo(k2))


def frame(t):
    surf = skia.Surface(W, H); c = surf.getCanvas()
    if t < 0.08:
        cover(c); return surf.makeImageSnapshot()
    k = seg_of(t); a, b, o = SEGS[k]; lt = t - o
    (scene_A if REEL == 'A' else scene_B)(c, t, k, lt)
    if lt < 0.2 and k > 0: c.drawRect(skia.Rect.MakeXYWH(0, 0, W, H), P(BLACK, 0.8 * (1 - lt / 0.2)))
    grain(c); brand_reel(c)
    return surf.makeImageSnapshot()


def audio(out):
    import soundfile as sf
    x, sr = sf.read(os.path.join(HERE, 'work', 'mix.wav'))
    parts = []
    for n, (a, b, o) in enumerate(SEGS):
        seg = x[int(max(0, a) * sr):int(b * sr)].copy()
        if a < 0: seg = np.concatenate([np.zeros((int(-a * sr),) + seg.shape[1:]), seg])
        f = int(0.03 * sr); seg[:f] *= np.linspace(0, 1, f)[:, None] if seg.ndim > 1 else np.linspace(0, 1, f); seg[-f:] *= np.linspace(1, 0, f)[:, None] if seg.ndim > 1 else np.linspace(1, 0, f)
        parts.append(seg); parts.append(np.zeros((int(GAP * sr),) + seg.shape[1:]))
    parts.append(np.zeros((int(0.6 * sr),) + x.shape[1:]))
    sf.write(out, np.concatenate(parts), sr)


def main(argv):
    mode = argv[2]
    if mode == 'nframes': print(int(DURATION * FPS)); return
    if mode == 'audio': audio(argv[3]); print(DURATION); return
    if mode == 'still':
        from PIL import Image
        ims = []
        for v in argv[3:]:
            frame(float(v)).save('/tmp/_r.png', skia.kPNG); ims.append(Image.open('/tmp/_r.png').convert('RGB').resize((270, 480)))
        sh = Image.new('RGB', (270 * len(ims), 480))
        for i, im in enumerate(ims): sh.paste(im, (i * 270, 0))
        sh.save(os.path.join(HERE, 'stills', 'reel_%s.png' % REEL)); return
    f0, f1, out = int(argv[3]), int(argv[4]), argv[5]
    cmd = ['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-',
           '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-threads', '1', out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for f in range(f0, f1): p.stdin.write(frame(f / FPS).toarray().tobytes())
    p.stdin.close(); p.wait(); print('done', out)


if __name__ == '__main__':
    main(sys.argv)
