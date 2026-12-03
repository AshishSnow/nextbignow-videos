# Hand-inked cel kit (inked-cartoon-shorts skill): every line is a filled variable-width polygon (never SVG stroke),
# Catmull-Rom smoothing, pressure swell, tapered ends, seeded wobble. Fills get jittered "hand-cut" edges.
import math, random, subprocess, os
import numpy as np
INK = '#170b08'; FINE = '#4d140a'
# locked palette (5): cobalt, salmon skin, cream, gold, toxic green  (+ skin shade/light tones derived)
COB = '#2f4fb5'; COB_D = '#22378a'; COB_L = '#5a78d6'
SKIN = '#f08a72'; SKIN_D = '#c9654f'; SKIN_L = '#ffb39b'
CREAM = '#f4e7c9'; CREAM_D = '#d9c49a'
GOLD = '#e8b33a'; GOLD_D = '#b9841e'
GREEN = '#86c23c'; GREEN_D = '#5d8f22'
LILAC = '#ddcdf0'; MOUTH = '#3b0d0a'; TONGUE = '#e2626a'; HAIR = '#22140e'

def cr(pts, closed=False, n=10):
    """Catmull-Rom sample a point list."""
    P = list(pts)
    if len(P) < 3: return P
    if closed: P = [P[-1]] + P + [P[0], P[1]]
    else: P = [P[0]] + P + [P[-1]]
    out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        for k in range(n):
            t = k / n; t2, t3 = t * t, t * t * t
            out.append((0.5 * ((2 * p1[0]) + (-p0[0] + p2[0]) * t + (2 * p0[0] - 5 * p1[0] + 4 * p2[0] - p3[0]) * t2 + (-p0[0] + 3 * p1[0] - 3 * p2[0] + p3[0]) * t3),
                        0.5 * ((2 * p1[1]) + (-p0[1] + p2[1]) * t + (2 * p0[1] - 5 * p1[1] + 4 * p2[1] - p3[1]) * t2 + (-p0[1] + 3 * p1[1] - 3 * p2[1] + p3[1]) * t3)))
    if not closed: out.append(P[-2])
    return out
def jit(pts, amt, seed):
    r = random.Random(seed); return [(x + r.uniform(-amt, amt), y + r.uniform(-amt, amt)) for x, y in pts]
def d_of(pts, closed=True):
    s = 'M%.1f %.1f ' % pts[0] + ' '.join('L%.1f %.1f' % p for p in pts[1:]); return s + (' Z' if closed else '')
def fill(pts, col, seed=1, j=1.4, n=8, op=1.0, extra=''):
    q = cr(jit(pts, j, seed), True, n) if n > 1 else jit(pts, j, seed); return f'<path d="{d_of(q)}" fill="{col}" fill-opacity="{op}" {extra}/>'
def ink(pts, w=4.0, seed=1, col=INK, op=1.0, taper=(.15, .25), wob=.7, n=8, closed=False):
    """variable-width ink stroke as a filled polygon."""
    r = random.Random(seed); q = cr(jit(pts, wob, seed), closed, n) if n > 1 else _dense(jit(pts, wob, seed))
    if len(q) < 2: return ''
    L = len(q); left, right = [], []
    for i in range(L):
        a = q[max(0, i - 1)]; b = q[min(L - 1, i + 1)]; dx, dy = b[0] - a[0], b[1] - a[1]; m = math.hypot(dx, dy) or 1; nx, ny = -dy / m, dx / m
        t = i / (L - 1)
        if closed: prof = 1.0
        else:
            prof = min(1.0, t / taper[0] if taper[0] else 1, (1 - t) / taper[1] if taper[1] else 1); prof = max(.08, prof) ** .7
        hw = w * .5 * prof * (0.85 + .3 * math.sin(t * 7 + seed) * .5 + .15 * r.random())
        left.append((q[i][0] + nx * hw, q[i][1] + ny * hw)); right.append((q[i][0] - nx * hw, q[i][1] - ny * hw))
    poly = left + right[::-1]
    return f'<path d="{d_of(poly)}" fill="{col}" fill-opacity="{op}"/>'
def _dense(p, step=12):
    out = []
    for a, b in zip(p[:-1], p[1:]):
        k = max(1, int(math.hypot(b[0] - a[0], b[1] - a[1]) / step))
        out += [(a[0] + (b[0] - a[0]) * i / k, a[1] + (b[1] - a[1]) * i / k) for i in range(k)]
    return out + [p[-1]]
def outline(pts, w=4.0, seed=1, col=INK, n=8):
    return ink(pts + pts[:1], w, seed, col, taper=(0, 0), closed=False, n=n)
def ticks(cx, cy, rx, ry, n, seed, w=2.2, ln=9, ang=None, col=INK, op=.9):
    r = random.Random(seed); s = ''
    for k in range(n):
        x = cx + r.uniform(-rx, rx); y = cy + r.uniform(-ry, ry); a = (ang if ang is not None else r.uniform(0, math.pi)) + r.uniform(-.3, .3)
        s += ink([(x, y), (x + ln * math.cos(a), y + ln * math.sin(a))], w, seed * 31 + k, col, op, (.3, .4), .2, 3)
    return s
def dots(cx, cy, rx, ry, n, seed, rad=1.6, col=INK, op=.8):
    r = random.Random(seed); return ''.join(f'<circle cx="{cx + r.uniform(-rx, rx):.1f}" cy="{cy + r.uniform(-ry, ry):.1f}" r="{rad * r.uniform(.6, 1.2):.1f}" fill="{col}" fill-opacity="{op}"/>' for _ in range(n))
def ellipse_pts(cx, cy, rx, ry, n=24, lump=0.0, seed=0, a0=0.0):
    r = random.Random(seed); ph = r.uniform(0, 6)
    return [(cx + rx * (1 + lump * math.sin(3 * t + ph)) * math.cos(t + a0), cy + ry * (1 + lump * math.sin(5 * t + ph * 2)) * math.sin(t + a0)) for t in [2 * math.pi * k / n for k in range(n)]]
def svg(w, h, body, defs=''):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><defs>{defs}</defs>{body}</svg>'
def raster(svgtxt, path, scale=1.0):
    tmp = path + '.svg'; open(tmp, 'w').write(svgtxt)
    subprocess.run(['rsvg-convert', '-z', str(scale), '-o', path, tmp], check=True); os.remove(tmp)
def clip(cid, pts, inner):
    """clip inner svg to a smooth polygon."""
    return f'<clipPath id="{cid}"><path d="{d_of(cr(pts, True, 8))}"/></clipPath><g clip-path="url(#{cid})">{inner}</g>'
