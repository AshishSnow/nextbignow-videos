# Old-cartoon finish pass on a composed frame (float RGB 0-255): soften ink ~1px, unsharp (r5, 60%) pale rim,
# slow mottling of fills, chroma blurred more than luma + 2px off-register, bloom, warm tone, lifted blacks, vignette, luma grain.
import numpy as np, cv2
_G = {}
def finish(img, T=0.0):
    H, W = img.shape[:2]; x = cv2.GaussianBlur(img, (0, 0), .8)
    bl = cv2.GaussianBlur(x, (0, 0), 5); x = x + .6 * (x - bl)
    if (H, W) not in _G:
        rs = np.random.RandomState(3); m = cv2.resize(rs.rand(H // 60 + 2, W // 60 + 2).astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC)
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); v = 1 - .28 * np.clip(((xx / W - .5) ** 2 + (yy / H - .5) ** 2) * 2.2, 0, 1)
        _G[(H, W)] = (m, v, [rs.normal(0, 1, (H, W)).astype(np.float32) for _ in range(3)])
    m, v, gr = _G[(H, W)]
    mot = 1 + .035 * (np.roll(m, int(T * 6), 1) - .5); x = x * mot[..., None]
    ycc = cv2.cvtColor(np.clip(x, 0, 255).astype(np.uint8), cv2.COLOR_RGB2YCrCb).astype(np.float32)
    for c in (1, 2): ycc[..., c] = cv2.GaussianBlur(ycc[..., c], (0, 0), 2.2)
    ycc[..., 1] = np.roll(ycc[..., 1], 2, 1); ycc[..., 2] = np.roll(ycc[..., 2], -1, 0)
    ycc[..., 0] += gr[int(T * 24) % 3] * 3.2
    x = cv2.cvtColor(np.clip(ycc, 0, 255).astype(np.uint8), cv2.COLOR_YCrCb2RGB).astype(np.float32)
    bloom = cv2.GaussianBlur(np.clip(x - 170, 0, 255), (0, 0), 18); x = x + bloom * .35
    x = x * np.array((1.03, 1.0, .94), np.float32); x = 26 + x * (229 / 255.)  # warm + lift blacks
    x = x * np.array((1.0, .93, .88), np.float32) ** (1 - x / 255.)            # deep-brown shadows
    return np.clip(x * v[..., None], 0, 255)
