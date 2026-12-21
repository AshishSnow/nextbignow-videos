"""Two 9:16 reels cut from the Micromax documentary voice. Same look as the long video, laid out vertically.
usage: render_reel.py A|B audio | still t.. | range f0 f1 out | nframes"""
import sys, os, math, json, time, subprocess
import numpy as np
import skia
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import doc_kit as K
K.W, K.H = 1080, 1920
from doc_kit import *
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
    im = clip('14785', 3.0); backdrop(c, im, 0.0, dark=0.45, sat=0.7)
    card_image(c, im, 90, 620, 900, 620, 1.0, 0.0)
    title_block(c, 1.0, 400)
    chip(c, 'MICROMAX', W / 2, 1330, 1.0, GREEN, INK, 40)
    brand_reel(c)


def brand_reel(c):
    text(c, 'OOPS', W / 2, 1520, 'xb', 26, WHITE, a=0.9, track=4)
    text(c, 'MY BUSINESS', W / 2, 1552, 'b', 18, WHITE, a=0.7, track=4)


def bars(c, items, x, y, w, h, t, title):
    bar_chart(c, items, x, y, w, h, 1.0, t, title=title, vmax=max(v for _, v, _, _, _ in items) * 1.15)


def scene_A(c, t, k, lt):
    if k == 0:
        backdrop(c, clip('4401', lt), t, dark=0.45, sat=0.5)
        title_block(c, pr(t, 0, 0.3))
        tp = T('पीछे', 0) - 0.3
        sam = 0.75 * eio(pr(t, 0.0, 4.0)); mic = 0.5 * eio(pr(t, 0.2, 4.0)) + 0.33 * eio(pr(t, tp, 1.0))
        for i, (nm, v, col) in enumerate((('SAMSUNG', sam, WHITE), ('MICROMAX', mic, GREEN))):
            yy = 760 + i * 190
            text(c, nm, 120, yy - 40, 'xb', 40, col, align='l')
            c.drawPath(rrect(120, yy - 10, 840, 56, 28), P(WHITE, 0.08)); c.drawPath(rrect(120, yy - 10, max(56, 840 * v), 56, 28), P(col))
        chip(c, '2014 · INDIA', W / 2, 1200, pr(t, 0.3, 0.4), WHITE, INK, 30)
    elif k == 1:
        backdrop(c, clip('9607', lt), t, dark=0.7)
        text(c, '16%', W / 2, 760, 'xb', 190, GREEN, a=eo(pr(lt, 0, 0.5)), glow=GREEN)
        c.drawLine(W / 2, 800, W / 2, lerp(800, 960, eo(pr(lt, 0.4, 0.6))), S(WHITE, 5))
        text(c, '1%', W / 2, 1150, 'xb', 190, RED, a=eo(pr(t, T('एक', 1) - 0.2, 0.5)), glow=RED)
        chip(c, 'SIRF 4 SAAL MEIN', W / 2, 1300, pr(lt, 0.8, 0.4), WHITE, INK, 34)
    elif k == 2:
        im = clip('14785', lt); backdrop(c, im, t)
        text(c, 'AUR AAJ?', W / 2, 400, 'xb', 80, YEL, a=eo(pr(lt, 0, 0.4)), glow=YEL)
        card_image(c, im, 90, 520, 900, 600, pr(lt, 0.2, 0.5), lt, label='MICROMAX SE JUDI FACTORY')
        for i, b in enumerate(('CHINESE BRANDS KE PHONE',)):
            chip(c, b, W / 2, 1300, pr(t, T('chinese', 2) - 0.1, 0.4), RED, WHITE, 36)
    elif k == 3:
        im = clip('47258', lt); backdrop(c, im, t)
        card_image(c, im, 90, 420, 900, 600, pr(lt, 0, 0.5), lt, label='AAJ YE FACTORY BANATI HAI')
        for i, b in enumerate(('OPPO', 'VIVO', 'LENOVO')):
            chip(c, b, W / 2, 1180 + i * 100, pr(t, T(b.lower(), 3) - 0.1, 0.4), WHITE, INK, 44)
    else:
        dark_bg(c, t, (90, 40, 140))
        text(c, 'AAPKA PEHLA PHONE', W / 2, 820, 'xb', 76, WHITE, a=eo(pr(lt, 0, 0.4)))
        text(c, 'KAUNSA THA?', W / 2, 920, 'xb', 76, YEL, a=eo(pr(lt, 0.3, 0.4)), glow=YEL)
        chip(c, 'COMMENT KARO', W / 2, 1100, pr(lt, 0.6, 0.4), RED, WHITE, 40)


def scene_B(c, t, k, lt):
    if k == 0:
        c.drawRect(skia.Rect.MakeXYWH(0, 0, W, H), P(BLACK))
        title_block(c, 1.0)
        text(c, '2016', W / 2, 900, 'xb', 200, WHITE, a=eo(pr(lt, 0.2, 0.6)), glow=WHITE)
        chip(c, 'DO JHATKE', W / 2, 1060, pr(t, T('झटके', 0) - 0.1, 0.4), RED, WHITE, 44)
    elif k == 1:
        im = clip('14669', lt); backdrop(c, im, t)
        chip(c, 'JHATKA #1: JIO', W / 2, 330, pr(lt, 0, 0.4), RED, WHITE, 40)
        text(c, 'SEPTEMBER 2016', W / 2, 430, 'xb', 50, WHITE, a=eo(pr(lt, 0.1, 0.4)))
        card_image(c, im, 140, 500, 800, 450, pr(lt, 0.2, 0.5), lt, label='FREE 4G DATA · FREE CALLS')
        kg = pr(t, T('चालीस', 1) - 0.2, 1.0)
        if kg > 0:
            for i in range(40):
                ki = pr(kg, i / 40 * 0.6, 0.3); x = 150 + (i % 10) * 80; y = 1080 + (i // 10) * 70
                c.drawPath(rrect(x, y, 50, 58, 6), P(DIM, eo(ki)))
            chip(c, '~40 MODELS · ZYADATAR 2G/3G', W / 2, 1420, pr(t, T('2g', 1) - 0.2, 0.4), RED, WHITE, 32)
    elif k == 2:
        im = clip('21946', lt); backdrop(c, im, t)
        text(c, 'GODAAM BHARE', W / 2, 400, 'xb', 76, WHITE, a=eo(pr(lt, 0, 0.4)))
        card_image(c, im, 90, 500, 900, 640, pr(lt, 0.2, 0.5), lt, label='3G PHONES · KOI LENA NAHI CHAHTA')
        chip(c, 'NAYE PHONE KA PAISA = PURANE KI BIKRI', W / 2, 1320, pr(t, T('पैसा', 2) - 0.2, 0.4), YEL, INK, 30)
    elif k == 3:
        im = clip('15914', lt); backdrop(c, im, t)
        chip(c, 'JHATKA #2: NOTEBANDI', W / 2, 330, pr(lt, 0, 0.4), RED, WHITE, 40)
        text(c, 'NOVEMBER 2016', W / 2, 430, 'xb', 50, WHITE, a=eo(pr(lt, 0.1, 0.4)))
        card_image(c, im, 90, 500, 900, 640, pr(lt, 0.2, 0.5), lt, label='SASTE PHONE · CASH MEIN BIKTE THE')
        chip(c, 'CASH GAYAB = CUSTOMER GAYAB', W / 2, 1320, pr(t, T('cash', 3) - 0.1, 0.4), YEL, INK, 34)
    else:
        dark_bg(c, t, (110, 30, 30))
        o = SEGS[4][2]
        bar_chart(c, [('2015', 16.2, GREEN, '16.2%', T('सोलह', 4) - 0.3), ('KUCH SAAL BAAD', 1.0, RED, '~1%', T('idc', 5) - 0.2)],
                  160, 560, 760, 700, 1.0, t, title='MICROMAX · MARKET SHARE', vmax=19)
        chip(c, 'SOURCE: IDC', W / 2, 1420, pr(t, T('idc', 5), 0.4), WHITE, INK, 26)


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
