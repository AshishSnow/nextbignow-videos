import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from doc_kit import *
from objects import *
surf = skia.Surface(W, H); c = surf.getCanvas()
dark_bg(c, 1.0, (110, 25, 25)); bokeh(c, 3.0, (255, 90, 90), 1.0)
smartphone(c, 1420, 560, 900, 0.3, screen_text([('MICROMAX', 0.07, GREEN, 'xb'), ('#1', 0.16, WHITE, 'xb')], (10, 40, 30)), tilt_deg=-12, glow=RED)
crack(c, 1450, 470, 420, 1.0)
battery(c, 1420, 880, 380, 0.04, RED, '1%', 0.0)
text(c, 'MICROMAX', 90, 360, 'xb', 150, WHITE, align='l', maxw=980)
text(c, 'SAMSUNG KO HARAYA', 90, 480, 'xb', 66, GREEN, align='l', glow=GREEN, maxw=980)
text(c, 'PHIR KAHAN GAYAB?', 90, 580, 'xb', 66, YEL, align='l', glow=YEL, maxw=980)
chip(c, '16%  →  1%', 300, 740, 1.0, RED, WHITE, 64)
surf.makeImageSnapshot().save('final/thumb2_full.png', skia.kPNG)
