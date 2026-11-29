# Editorial "printed paper" look from the owner's 29 Nov references: grey grid paper, big stacked red words,
# vintage TV frame, torn-paper halftone cut-outs, yellow marker circles + scribble arrows, handwritten notes, smoke reveals.
FD = '/home/claude/fonts/'
ANTON = FD + 'Anton.ttf'; CAVEAT = FD + 'Caveat.ttf'; ARCH = FD + 'ArchivoBlack.ttf'
RED = (215, 38, 43); INK = (22, 22, 24); MARK = (245, 211, 10); PAPER = (233, 231, 226)
def F(path, size, var=None):
    f = ImageFont.truetype(path, size)
    if var:
        try: f.set_variation_by_name(var)
        except Exception: pass
    return f
def paper_bg(T=0, grid=True):
    im = np.full((H, W, 3), PAPER, np.float32)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.sqrt(((xx - CX) / W) ** 2 + ((yy - H * .45) / H) ** 2); im *= (1 - .35 * np.clip(r * 1.2, 0, 1) ** 1.6)[..., None]
    if grid:
        g = ((xx % 54 < 1.6) | (yy % 54 < 1.6)) & (np.abs(yy - H * .5) < 700) & (np.abs(xx - CX) < 480)
        im[g] *= .86
    rs = np.random.RandomState(int(T * 12) % 7); im += rs.normal(0, 4, im.shape[:2])[..., None]
    return np.clip(im, 0, 255).astype(np.uint8)
def halftone(rgb, cell=7, ink=INK, paper=(245, 244, 240)):
    g = cv2.cvtColor(rgb.astype(np.uint8), cv2.COLOR_RGB2GRAY).astype(np.float32) / 255
    h, w = g.shape; out = np.full((h, w, 3), paper, np.uint8)
    small = cv2.resize(g, (w // cell, h // cell), interpolation=cv2.INTER_AREA)
    for j in range(small.shape[0]):
        for i in range(small.shape[1]):
            rad = (1 - small[j, i]) ** .9 * cell * .72
            if rad > .4: cv2.circle(out, (i * cell + cell // 2, j * cell + cell // 2), int(round(rad)), ink, -1, cv2.LINE_AA)
    return out
def torn(img, seed=1, border=16):
    """img uint8 RGB -> RGBA with white torn-paper border and drop shadow."""
    h, w = img.shape[:2]; P = border * 3; H2, W2 = h + 2 * P, w + 2 * P
    rs = np.random.RandomState(seed); pts = []
    for x in np.linspace(0, w, 40): pts.append((P + x, P - border + rs.uniform(-9, 6)))
    for y in np.linspace(0, h, 40): pts.append((P + w + border + rs.uniform(-6, 9), P + y))
    for x in np.linspace(w, 0, 40): pts.append((P + x, P + h + border + rs.uniform(-6, 9)))
    for y in np.linspace(h, 0, 40): pts.append((P - border + rs.uniform(-9, 6), P + y))
    m = np.zeros((H2, W2), np.uint8); cv2.fillPoly(m, [np.array(pts, np.int32)], 255)
    out = np.zeros((H2, W2, 4), np.uint8); out[..., :3] = 250; out[..., 3] = m
    out[P:P + h, P:P + w, :3] = img
    sh = np.zeros_like(out); sh[..., 3] = cv2.GaussianBlur(m, (0, 0), 14) // 2; sh = np.roll(sh, (14, 8), (0, 1))
    o = Image.fromarray(sh); o.alpha_composite(Image.fromarray(out)); return np.array(o)
def tv(img, T=0):
    """vintage TV set (RGBA) with img on the screen."""
    w, h = 900, 690; s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w + 60, h + 80); c = cairo.Context(s); c.translate(30, 20)
    rrect(c, 0, 0, w, h, 34); g = cairo.LinearGradient(0, 0, 0, h); g.add_color_stop_rgb(0, .23, .17, .12); g.add_color_stop_rgb(1, .11, .08, .06); c.set_source(g); c.fill()
    rrect(c, 10, 10, w - 20, h - 20, 28); c.set_source_rgba(1, 1, 1, .06); c.set_line_width(3); c.stroke()
    rrect(c, 34, 40, 640, 520, 60); c.set_source_rgb(.04, .04, .05); c.fill()
    rrect(c, 710, 40, 160, 600, 18); c.set_source_rgb(.08, .08, .09); c.fill()
    c.arc(790, 150, 62, 0, 6.29); c.set_source_rgb(.85, .84, .8); c.fill(); c.arc(790, 150, 54, 0, 6.29); c.set_source_rgb(.1, .1, .1); c.fill()
    for k in range(12):
        a = k / 12 * 6.283; c.move_to(790 + 40 * math.cos(a), 150 + 40 * math.sin(a)); c.line_to(790 + 50 * math.cos(a), 150 + 50 * math.sin(a)); c.set_source_rgb(.9, .9, .9); c.set_line_width(4); c.stroke()
    for k in range(3): c.arc(750 + k * 40, 270, 15, 0, 6.29); c.set_source_rgb(.75, .74, .7); c.fill()
    for k in range(14): c.rectangle(735, 330 + k * 20, 110, 7); c.set_source_rgb(.2, .2, .21); c.fill()
    c.rectangle(34, 600, 640, 50); c.set_source_rgb(.09, .07, .05); c.fill()
    a = np.ndarray((h + 80, w + 60, 4), np.uint8, s.get_data())[..., [2, 1, 0, 3]].copy()
    scr = cv2.resize(img.astype(np.uint8), (600, 480)); m = np.zeros((480, 600), np.uint8); cv2.rectangle(m, (0, 0), (599, 479), 255, -1)
    mm = np.zeros((h + 80, w + 60), np.uint8); sx, sy = 30 + 54, 20 + 60
    rr = Image.new('L', (600, 480), 0); ImageDraw.Draw(rr).rounded_rectangle((0, 0, 599, 479), 70, fill=255); rr = np.array(rr)
    v = np.linspace(-1, 1, 600)[None, :] ** 2 + np.linspace(-1, 1, 480)[:, None] ** 2; scr = (scr * (1 - .35 * np.clip(v / 2, 0, 1))[..., None]).astype(np.uint8)
    reg = a[sy:sy + 480, sx:sx + 600]; al = (rr / 255.)[..., None]; reg[..., :3] = (scr * al + reg[..., :3] * (1 - al)).astype(np.uint8)
    gl = np.zeros_like(reg[..., 0], np.float32); gl[:, :] = np.clip(1 - (np.linspace(0, 1, 600)[None, :] + np.linspace(0, 1, 480)[:, None]) * 1.4, 0, 1) * 40
    reg[..., :3] = np.clip(reg[..., :3] + gl[..., None] * al, 0, 255).astype(np.uint8)
    sh = np.zeros_like(a); sh[..., 3] = cv2.GaussianBlur(a[..., 3], (0, 0), 18) // 2; sh = np.roll(sh, (22, 10), (0, 1))
    o = Image.fromarray(sh); o.alpha_composite(Image.fromarray(a)); return np.array(o)
def stacked(fr, word, y0, n, size=300, col=RED, alpha=1.0, gap=.86):
    im = Image.fromarray(fr); d = ImageDraw.Draw(im, 'RGBA'); f = F(ANTON, size)
    for k in range(n):
        tw = d.textlength(word, font=f); d.text((CX - tw / 2, y0 + k * size * gap), word, font=f, fill=col + (int(255 * alpha),))
    fr[:] = np.array(im)
def rule_logo(fr, y=330):
    cv2.line(fr, (110, y), (400, y), RED, 3, cv2.LINE_AA); cv2.line(fr, (680, y), (970, y), RED, 3, cv2.LINE_AA)
    big = Image.open('/home/claude/nextbignow-videos/NextBigNow_logo_transparent.png').convert('RGBA'); big.thumbnail((130, 130))
    put_rgba(fr, np.array(big), CX, y, 1.0, 1.0, 0)
def pill(fr, text, y, t=1.0, arrow=True):
    im = Image.fromarray(fr); d = ImageDraw.Draw(im); f = _font(IDISP, 70); tw = d.textlength(text, font=f)
    x0 = CX - tw / 2 - 50; x1 = CX + tw / 2 + 50; d.rounded_rectangle((x0, y - 58, x1, y + 58), 58, outline=RED, width=5, fill=(240, 238, 234))
    d.text((CX - tw / 2, y - 44), text, font=f, fill=INK); fr[:] = np.array(im)
    if arrow:
        pts = [(int(x1 - 10), int(y + 10)), (int(x1 + 30), int(y + 40)), (int(x1 + 18), int(y + 95))]; cv2.polylines(fr, [np.array(pts, np.int32)], False, INK, 5, cv2.LINE_AA)
        cv2.line(fr, pts[-1], (pts[-1][0] - 18, pts[-1][1] - 18), INK, 5, cv2.LINE_AA); cv2.line(fr, pts[-1], (pts[-1][0] + 16, pts[-1][1] - 20), INK, 5, cv2.LINE_AA)
def hand(fr, text, x, y, size=80, col=INK, rot=0):
    f = F(CAVEAT, size, 'Bold'); d0 = ImageDraw.Draw(Image.new('RGB', (1, 1))); tw = int(d0.textlength(text, font=f)) + 40
    im = Image.new('RGBA', (tw, int(size * 1.6)), (0, 0, 0, 0)); ImageDraw.Draw(im).text((20, 0), text, font=f, fill=col + (255,))
    im = im.rotate(rot, expand=True, resample=Image.BICUBIC); put_rgba(fr, np.array(im), x, y, 1.0, 1.0, 0)
def marker_circle(fr, cx, cy, rx, ry, p=1.0, col=MARK):
    n = int(80 * p); rs = np.random.RandomState(3)
    pts = [(cx + rx * (1 + .04 * math.sin(k * .7)) * math.cos(-1.9 + k / 70 * 6.6), cy + ry * (1 + .05 * math.cos(k * .5)) * math.sin(-1.9 + k / 70 * 6.6)) for k in range(n)]
    if len(pts) > 1: cv2.polylines(fr, [np.array(pts, np.int32)], False, col, 9, cv2.LINE_AA)
def scribble_arrow(fr, x0, y0, x1, y1, col=MARK, w=8):
    pts = [(x0 + (x1 - x0) * u + 26 * math.sin(u * 9), y0 + (y1 - y0) * u + 14 * math.sin(u * 13)) for u in np.linspace(0, 1, 30)]
    cv2.polylines(fr, [np.array(pts, np.int32)], False, col, w, cv2.LINE_AA)
    a = math.atan2(y1 - pts[-4][1], x1 - pts[-4][0])
    for s in (2.6, -2.6): cv2.line(fr, (int(x1), int(y1)), (int(x1 + 45 * math.cos(a + s)), int(y1 + 45 * math.sin(a + s))), col, w, cv2.LINE_AA)
def clouds(T, seed=5):
    rs = np.random.RandomState(seed); n = np.zeros((H // 8, W // 8), np.float32)
    for o in range(5):
        s = 2 ** o; g = rs.rand(H // 8 // (32 // s) + 2, W // 8 // (32 // s) + 2).astype(np.float32)
        n += cv2.resize(g, (W // 8, H // 8), interpolation=cv2.INTER_CUBIC) / s
    n = cv2.resize(n / n.max(), (W, H), interpolation=cv2.INTER_CUBIC); return np.roll(n, int(T * 20), 1)
