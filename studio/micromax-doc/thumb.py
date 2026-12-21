import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from doc_kit import *
surf = skia.Surface(W, H); c = surf.getCanvas()
im = clip('14785', 6.0)
backdrop(c, im, 0, dark=0.45, sat=0.6)
card_image(c, im, 1000, 150, 840, 780, 1.0, 0.0, r=24)
# glowing crash line over the card
pts = [(1060, 260), (1250, 330), (1330, 300), (1480, 520), (1560, 470), (1760, 860)]
pth = skia.Path(); pth.moveTo(*pts[0])
for p in pts[1:]: pth.lineTo(*p)
g = S(RED, 26, 0.6); g.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 14)); c.drawPath(pth, g)
c.drawPath(pth, S(RED, 12))
c.drawPath(skia.Path.Polygon([skia.Point(1800, 920), skia.Point(1730, 880), skia.Point(1790, 830)], True), P(RED))
text(c, 'MICROMAX', 90, 380, 'xb', 150, WHITE, align='l', maxw=880)
text(c, 'SAMSUNG KO HARAYA', 90, 500, 'xb', 66, GREEN, align='l', glow=GREEN, maxw=880)
text(c, 'PHIR KAHAN GAYAB?', 90, 600, 'xb', 66, YEL, align='l', glow=YEL, maxw=880)
chip(c, '16%  →  1%', 300, 760, 1.0, RED, WHITE, 64)
surf.makeImageSnapshot().save('final/thumb_full.png', skia.kPNG)
