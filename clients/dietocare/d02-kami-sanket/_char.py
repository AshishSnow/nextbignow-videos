
# ---------- Dietocare character "dost": chibi person, yellow kurta, expressive face
def _fill(c, P, col, lw=7, closed=True):
    path(c, P) if closed else None
    c.set_source_rgb(*hx(col)); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()
def hx(h): h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
def _rr(c, x, y, w, h, r):
    c.new_sub_path(); c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); c.close_path()
def dface(c, mood, T, seed=0, blink=False):
    # eyes
    by = -10; ex = 52
    bl = blink or ((int(T * 9) + seed) % 47 == 0)
    for sx in (-1, 1):
        if bl or mood == 'smile':
            c.arc(sx * ex, by + 6, 20, math.pi * 1.1, math.pi * 1.9) if mood == 'smile' else (c.move_to(sx * ex - 20, by), c.line_to(sx * ex + 20, by))
            c.set_source_rgb(*INK); c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
        else:
            c.save(); c.translate(sx * ex, by); c.scale(1, 1.25); c.arc(0, 0, 19, 0, 6.29); c.restore(); c.set_source_rgb(.12, .09, .08); c.fill()
            c.arc(sx * ex + 6, by - 9, 7, 0, 6.29); c.set_source_rgb(1, 1, 1); c.fill()
            c.arc(sx * ex - 6, by + 9, 3.5, 0, 6.29); c.fill()
        # brows
        tilt = {'sad': -.35, 'worried': -.45, 'angry': .4}.get(mood, 0)
        c.move_to(sx * (ex - 22), by - 42 - sx * 0 + (12 * tilt if sx > 0 else 12 * tilt)); c.line_to(sx * (ex + 18), by - 44 - 12 * tilt)
        c.set_source_rgb(.18, .12, .08); c.set_line_width(8); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    # blush
    for sx in (-1, 1):
        c.save(); c.translate(sx * 82, by + 42); c.scale(1.5, 1); c.arc(0, 0, 14, 0, 6.29); c.restore(); c.set_source_rgba(1, .45, .45, .45); c.fill()
    # nose
    c.move_to(-4, by + 24); c.curve_to(4, by + 34, 10, by + 38, -2, by + 42); c.set_source_rgba(.55, .3, .2, .7); c.set_line_width(5); c.stroke()
    # mouth
    my = by + 70
    if mood in ('happy', 'smile'):
        c.move_to(-34, my - 6); c.curve_to(-20, my + 30, 20, my + 30, 34, my - 6); c.close_path(); c.set_source_rgb(.55, .1, .12); c.fill_preserve()
        c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
        c.move_to(-16, my + 14); c.curve_to(-6, my + 6, 6, my + 6, 16, my + 14); c.set_source_rgb(.95, .45, .5); c.set_line_width(8); c.stroke()
    elif mood in ('sad', 'worried'):
        c.move_to(-26, my + 14); c.curve_to(-12, my - 4, 12, my - 4, 26, my + 14); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
        if mood == 'sad':
            c.move_to(ex + 14, by + 22); c.curve_to(ex + 26, by + 44, ex + 4, by + 52, ex + 8, by + 34); c.set_source_rgba(.4, .7, 1, .9); c.fill()
    else:
        c.move_to(-20, my + 4); c.line_to(20, my + 4); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()

def dost(c, x, y, s, T, mood='happy', grey=0.0, dry=0.0, arm='down', seed=5001, hop_=0.0, flakes=0.0, wave=0.0):
    """y = feet line. total height ~ 640*s"""
    y -= 30 * hop_ * s
    shadow(c, x, y + 8 * s, 150 * s)
    c.save(); c.translate(x, y); c.scale(max(s, 1e-3), max(s, 1e-3))
    sw = math.sin(T * 2.2 + seed) * 4
    # legs + shoes
    for sx in (-1, 1):
        c.save(); _rr(c, sx * 48 - 30, -200, 60, 175, 26); c.set_source_rgb(*hx('34495E')); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke(); c.restore()
        c.save(); _rr(c, sx * 48 - 40 + sx * 10, -40, 80, 44, 20); c.set_source_rgb(*hx('8B4A2B')); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke(); c.restore()
    # kurta body
    B = [(-120, -430), (120, -430), (150, -170), (-150, -170)]
    c.move_to(-110, -430); c.curve_to(-160, -380, -165, -230, -150, -170); c.line_to(150, -170); c.curve_to(165, -230, 160, -380, 110, -430); c.close_path()
    c.set_source_rgb(*hx('F2B400')); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    c.move_to(-60, -430); c.line_to(0, -380); c.line_to(60, -430); c.set_source_rgb(*hx('2E8B3E')); c.set_line_width(14); c.stroke()
    for j in range(3): c.arc(0, -350 + j * 40, 7, 0, 6.29); c.set_source_rgb(*hx('C0392B')); c.fill()
    # arms
    for sx in (-1, 1):
        c.save(); c.translate(sx * 125, -400)
        if arm == 'up' and sx > 0: ang = -2.3 + .25 * math.sin(T * 6) * wave
        elif arm == 'chin' and sx > 0: ang = 2.55
        elif arm == 'head' and sx < 0: ang = -2.75
        elif arm == 'open': ang = sx * .9
        else: ang = sx * .18 + math.sin(T * 2 + sx) * .04
        c.rotate(ang)
        _rr(c, -26, 0, 52, 175, 24); c.set_source_rgb(*hx('F2B400')); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
        c.arc(0, 195, 30, 0, 6.29); c.set_source_rgb(*hx('F2C9A8')); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
        c.restore()
    # neck + head
    c.save(); _rr(c, -30, -470, 60, 50, 14); c.set_source_rgb(*hx('E8B894')); c.fill(); c.restore()
    hy = -610 + sw * .5
    c.save(); c.translate(0, hy)
    for sx in (-1, 1):
        c.arc(sx * 140, 10, 26, 0, 6.29); c.set_source_rgb(*hx('F2C9A8')); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    c.save(); c.scale(1, 1.02); c.arc(0, 0, 145, 0, 6.29); c.restore()
    c.set_source_rgb(*hx('F6D3B3')); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    # shading
    rg = cairo.RadialGradient(-50, -60, 20, 0, 0, 160); rg.add_color_stop_rgba(0, 1, 1, 1, .25); rg.add_color_stop_rgba(1, .7, .4, .3, .12)
    c.arc(0, 0, 141, 0, 6.29); c.set_source(rg); c.fill()
    # hair
    hc = tuple(lerp(a, b, clamp(grey)) for a, b in zip(hx('2B1B14'), hx('C9CCD2')))
    c.move_to(-150, 10); c.curve_to(-165, -150, -40, -200, 20, -175); c.curve_to(120, -185, 175, -100, 150, 10)
    c.curve_to(130, -60, 80, -85, 40, -80); c.curve_to(10, -60, -30, -95, -70, -70); c.curve_to(-110, -60, -135, -30, -150, 10); c.close_path()
    c.set_source_rgb(*hc); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    c.move_to(-60, -150); c.curve_to(-30, -165, 10, -170, 40, -160); c.set_source_rgba(1, 1, 1, .25 + .25 * grey); c.set_line_width(6); c.stroke()
    if flakes > 0:
        for j in range(int(16 * flakes)):
            fx = -120 + (j * 37) % 240; fy = -150 + (j * 23) % 80
            c.arc(fx, fy, 6, 0, 6.29); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgba(.5, .5, .6, .8); c.set_line_width(1.5); c.stroke()
    dface(c, mood, T, seed)
    if dry > 0:
        for (px, py) in ((-95, 20), (90, 35), (-60, 70)):
            for k in range(3):
                c.move_to(px - 14 + k * 9, py - 10); c.line_to(px - 8 + k * 9, py); c.line_to(px - 14 + k * 9, py + 10)
            c.set_source_rgba(.75, .45, .35, dry); c.set_line_width(3); c.stroke()
            c.arc(px + 8, py - 14, 6, 0, 6.29); c.set_source_rgba(1, 1, 1, dry); c.fill()
    c.restore(); c.restore()
