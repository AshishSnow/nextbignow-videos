import sys; sys.argv=['x']; exec(open('r77.py').read().split("STY = {")[0])
FONT['nsd6'] = F + 'nsd-600.ttf'
def glow_text(txt, key, size, col=(240, 236, 228)):
    t = np.pad(text_rgba(txt, key, size, col), ((80, 80), (80, 80), (0, 0))); a = t[:, :, 3].astype(np.float32)
    g = cv2.GaussianBlur(a, (0, 0), size * .18); out = t.astype(np.float32)
    halo = np.zeros_like(out); halo[:, :, :3] = col; halo[:, :, 3] = g * .55
    base = Image.fromarray(np.clip(halo, 0, 255).astype(np.uint8)); base.alpha_composite(Image.fromarray(t)); return np.array(base)
# A: jar in front of title
bg = kb(img('flaxjar.jpg'), 1.3, .5, .5); bg = blur(bg, 22); fr = grade(bg, 'night', 0, grain=4, vig=.8); fr = (fr * .5).astype(np.uint8)
# emerald/gold tint
fr = np.clip(fr * np.array([.85, 1.0, .92]), 0, 255).astype(np.uint8)
put(fr, glow_text('रोज़ पाँच बीज', 'nsd6', 230), W / 2, H * .40, 1, 'c')
jar = cutout('jar_cut.png'); jar = cv2.resize(jar, None, fx=1.35, fy=1.35); put(fr, jar, W / 2, H * .72, 1, 'c')
put(fr, glow_text('बाल मज़बूत और घने', 'serif4', 44, (215, 190, 130)), W / 2, H * .14, 1, 'c')
cv2.imwrite('/tmp/demoA.jpg', cv2.cvtColor(fr, cv2.COLOR_RGB2BGR))
# B: giant pumpkin seed in front of the word
bg = kb(img('pumpkin.jpg'), 1.2, .5, .5); bg = blur(bg, 26); fr = grade(bg, 'warm', 1, grain=4, vig=.85); fr = (fr * .42).astype(np.uint8)
put(fr, glow_text('कद्दू के बीज', 'nsd6', 230), W / 2, H * .42, 1, 'c')
seed = cutout('pumpkin_cut.png'); seed = cv2.resize(seed, None, fx=1.5, fy=1.5)
M = cv2.getRotationMatrix2D((seed.shape[1] / 2, seed.shape[0] / 2), -12, 1); seed = cv2.warpAffine(seed, M, (seed.shape[1], seed.shape[0]))
put(fr, seed, W * .5, H * .66, 1, 'c')
put(fr, glow_text('ZINC  ·  1 SPOON A DAY', 'inter4', 30, (215, 190, 130)), W / 2, H * .92, 1, 'c')
cv2.imwrite('/tmp/demoB.jpg', cv2.cvtColor(fr, cv2.COLOR_RGB2BGR))
a=[cv2.resize(cv2.imread(f),(960,540)) for f in ['/tmp/demoA.jpg','/tmp/demoB.jpg']]; cv2.imwrite('/tmp/demoAB.jpg', np.hstack(a))
