import sys; sys.argv=['x']
exec(open('full.py').read().split("if __name__ == '__main__':")[0])
fr = dark_bg('flaxjar.jpg', tint=(.86, 1.0, .92), k=.5).copy(); fr = leak(fr, 1.0, 1.4)
# side dishes
for nm, x, y, s, r in [('pumpkin.jpg', 300, 760, .62, -8), ('sesame.jpg', 1620, 760, .62, 6)]:
    d_ = dish(nm, z=1.4); d_ = cv2.warpAffine(d_, cv2.getRotationMatrix2D((d_.shape[1] / 2, d_.shape[0] / 2), r, s), (d_.shape[1], d_.shape[0]))
    put(fr, d_, x, y, 1, 'c')
put(fr, glow('बाल झड़ रहे हैं?', 'nsd6', 110, GOLD, .5), W / 2, 150, 1, 'c')
put(fr, glow('5 बीज', 'nsd6', 420, CREAM, .6), W / 2, 470, 1, 'c')
fr = shadow_floor(fr, W / 2, H * 1.0, 330, .6)
jar = cutout('jar_cut.png'); put(fr, jar, W / 2, H * .86, 1, 'c', 1.45)
seed = cutout('pumpkin_cut.png'); seed = cv2.warpAffine(seed, cv2.getRotationMatrix2D((seed.shape[1] / 2, seed.shape[0] / 2), -25, .55), (seed.shape[1], seed.shape[0]))
put(fr, seed, 1500, 330, 1, 'c')
put(fr, epill('रोज़ खाइए · बाल होंगे घने', 46), 150, 960, 1, 'lc')
fr = grade(fr, 'clean', 0, grain=3, vig=.35)
fr = np.clip((fr.astype(np.float32) - 128) * 1.08 + 132, 0, 255).astype(np.uint8)
out = cv2.resize(cv2.cvtColor(fr, cv2.COLOR_RGB2BGR), (1280, 720), interpolation=cv2.INTER_AREA)
cv2.imwrite('/home/claude/outputs/77-baal-ke-liye-5-beej_thumb.jpg', out, [cv2.IMWRITE_JPEG_QUALITY, 93])
