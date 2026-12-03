# Compositor: camera matrix x per-layer affine, one warp per layer straight to 1080x1920; cut-out rig for Midgley.
import math, json, functools, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
W, H = 1080, 1920; D = '/home/claude/midgley'; PD = D + '/parts/'
@functools.lru_cache(maxsize=128)
def img(name):
    a = np.array(Image.open(PD + name + '.png').convert('RGBA')).astype(np.float32); a[..., :3] *= a[..., 3:] / 255; return a  # premultiplied
class Cam:
    def __init__(s, z=1.0, cx=540, cy=960, rot=0.0, sx=0, sy=0): s.z, s.cx, s.cy, s.rot, s.sx, s.sy = z, cx, cy, rot, sx, sy
    def M(s, depth=1.0):
        z = 1 + (s.z - 1) * depth; cx = 540 + (s.cx - 540) * depth; cy = 960 + (s.cy - 960) * depth
        c, n = math.cos(math.radians(s.rot * depth)), math.sin(math.radians(s.rot * depth))
        A = np.array([[z * c, -z * n, 0], [z * n, z * c, 0], [0, 0, 1]], np.float64)
        T0 = np.array([[1, 0, -cx], [0, 1, -cy], [0, 0, 1]]); T1 = np.array([[1, 0, 540 + s.sx], [0, 1, 960 + s.sy], [0, 0, 1]])
        return T1 @ A @ T0
def place(fr, name, x, y, s=1.0, rot=0.0, a=1.0, piv=None, cam=None, depth=1.0, flip=False):
    src = img(name) if isinstance(name, str) else name; h, w = src.shape[:2]
    px, py = piv if piv else (w / 2, h / 2)
    c, n = math.cos(math.radians(rot)), math.sin(math.radians(rot)); fx = -1 if flip else 1
    L = np.array([[s * c * fx, -s * n, x], [s * n * fx, s * c, y], [0, 0, 1]]) @ np.array([[1, 0, -px], [0, 1, -py], [0, 0, 1]])
    M = (cam.M(depth) if cam else np.eye(3)) @ L
    corners = M @ np.array([[0, w, w, 0], [0, 0, h, h], [1, 1, 1, 1]])
    x0, y0 = int(max(0, math.floor(corners[0].min()))), int(max(0, math.floor(corners[1].min()))); x1, y1 = int(min(W, math.ceil(corners[0].max()))), int(min(H, math.ceil(corners[1].max())))
    if x1 <= x0 or y1 <= y0 or a <= 0: return
    Mo = np.array([[1, 0, -x0], [0, 1, -y0], [0, 0, 1]]) @ M
    out = cv2.warpAffine(src, Mo[:2], (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=0)
    al = out[..., 3:] / 255 * a; reg = fr[y0:y1, x0:x1]; reg[:] = reg * (1 - al) + out[..., :3] * a
def world_pt(cam, x, y, depth=1.0):
    p = cam.M(depth) @ np.array([x, y, 1.0]); return p[0], p[1]
def eout(u): u = max(0., min(1., u)); return 1 - (1 - u) ** 3
def spring(u, k=7.0, damp=4.0):
    """snap with overshoot: 0 -> 1."""
    if u <= 0: return 0.0
    return 1 - math.exp(-damp * u) * math.cos(k * u)
def clamp(x, a=0., b=1.): return max(a, min(b, x))
# ---------- Midgley rig
def midgley(fr, cam, x, y, s=1.0, expr='neutral', T=0.0, head_rot=0.0, head_dy=0.0, armL=10, armR=-10, body='body', handL=True, handR=True, blink=True, depth=1.0, a=1.0, lean=0.0):
    """x,y = torso centre (world). Arms angles in degrees from straight down (positive = out to the side/up)."""
    br = math.sin(T * 2.1) * 3 * s
    if blink and expr in ('neutral', 'smug') and (T % 2.7) < .12: expr = 'blink'
    slv = 'sleeve_pj' if body == 'pj_body' else 'sleeve'
    sh = ((x - 165 * s, y - 300 * s), (x + 165 * s, y - 300 * s))
    for k, (ang, side) in enumerate(((armL, -1), (armR, 1))):
        sx, sy = sh[k]; rot = -side * ang
        place(fr, slv, sx, sy + br, s * 1.0, rot + lean, a, (90, 40), cam, depth)
        if (handL if side < 0 else handR):
            r = math.radians(rot + lean); hx = sx - math.sin(r) * 460 * s; hy = sy + br + math.cos(r) * 460 * s
            place(fr, 'hand_lit' if side < 0 else 'hand_sh', hx, hy, s * .72, rot + lean + 180, a, (120, 110), cam, depth)
    place(fr, body, x, y + br, s, lean, a, (380, 450), cam, depth)
    nx, ny = x + math.sin(math.radians(lean)) * 380 * s, y - 380 * s + br * 1.3
    place(fr, 'neck', nx, ny - 10 * s, s, lean, a, (380, 30), cam, depth)
    place(fr, 'h_' + expr, nx, ny + head_dy * s - 20 * s, s * .95, head_rot + lean, a, (300, 650), cam, depth)
def blur_whip(fr, u):
    if u >= 1: return fr
    k = int(4 + 70 * (1 - u)); ker = np.zeros((1, k), np.float32); ker[0] = 1. / k
    out = cv2.filter2D(fr, -1, ker); return np.roll(out, int(-160 * (1 - u)), 1)
# ---------- captions: bold rounded yellow, dark outline, 1-3 words, dim 3 frames then full
_CF = ImageFont.truetype('/home/claude/fonts/Fredoka.ttf', 92); _CF.set_variation_by_name('Bold')
def caption(fr8, words, k_since):
    if not words: return fr8
    im = Image.fromarray(fr8); d = ImageDraw.Draw(im); txt = ' '.join(words).upper()
    f = _CF; tw = d.textlength(txt, font=f)
    if tw > 900: f = ImageFont.truetype('/home/claude/fonts/Fredoka.ttf', int(92 * 900 / tw)); f.set_variation_by_name('Bold'); tw = d.textlength(txt, font=f)
    col = (255, 226, 26) if k_since >= 3 else (150, 132, 30)
    d.text((540 - tw / 2, 1330), txt, font=f, fill=col, stroke_width=8, stroke_fill=(23, 11, 8))
    return np.array(im)
