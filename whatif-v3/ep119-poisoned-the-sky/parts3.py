from cast import *
P = '/home/claude/midgley/parts/'
def sleeve(col, dcol, seed, stripes=False):
    sl = [(40, 30), (140, 30), (150, 420), (130, 500), (50, 500), (30, 420)]
    s = fill(sl, col, seed) + clip(f'sl{seed}', sl, fill([(95, 0), (200, 0), (200, 520), (95, 520)], dcol, seed + 1, 0, 1) + (''.join(fill([(30 + k * 30, 0), (44 + k * 30, 0), (44 + k * 30, 520), (30 + k * 30, 520)], COB_L, seed + 2 + k, 0, 1, op=.8) for k in range(5)) if stripes else ''))
    s += outline(sl, 4, seed + 10) + ink([(52, 470), (128, 470)], 3, seed + 11)
    return svg(180, 520, s)
raster(sleeve(COB, COB_D, 3001), P + 'sleeve.png'); raster(sleeve(CREAM, CREAM_D, 3101, True), P + 'sleeve_pj.png')
raster(svg(240, 240, hand(120, 150, 1.3, True, 0, 3201, True)), P + 'hand_lit.png'); raster(svg(240, 240, hand(120, 150, 1.3, False, 0, 3231)), P + 'hand_sh.png')
print('ok')
def beaker():
    b = [(40, 20), (180, 20), (180, 60), (210, 240), (10, 240), (40, 60)]; liq = [(22, 120), (198, 120), (210, 240), (10, 240)]
    s = fill(b, '#e9f1ff', 3301, 1, op=.75) + fill(liq, GREEN, 3302, .8) + outline(b, 4, 3303) + fill([(50, 80), (64, 66), (76, 80), (64, 94)], '#ffffff', 3304, 0)
    s += '<text x="62" y="200" font-family="Inter" font-weight="900" font-size="40" fill="#170b08" fill-opacity=".8">TEL</text>'
    return svg(220, 260, s)
def helmet(seed):
    h = [(10, 120), (30, 50), (90, 20), (150, 50), (170, 120)]; s = fill(h, CREAM_D, seed) + fill([(0, 116), (180, 116), (184, 136), (-4, 136)], CREAM, seed + 1, 1, 1) + outline(h, 4, seed + 2) + outline([(0, 116), (180, 116), (184, 136), (-4, 136)], 3, seed + 3, n=1)
    return svg(190, 150, s)
def road_day():
    SW, SH = 1400, 2200; s = f'<rect width="{SW}" height="{SH}" fill="#b9d3f2"/>'
    for k, (x, y) in enumerate(((200, 300), (900, 220), (1200, 420))):
        c = ellipse_pts(x, y, 160, 50, 20, .1, k); s += fill(c, CREAM, 3400 + k, 3) + outline(c, 3, 3410 + k, FINE)
    for k in range(6):
        x = k * 260 - 60; b = [(x, 1200 - (k % 3) * 120 - 300), (x + 220, 1200 - (k % 3) * 120 - 300), (x + 220, 1300), (x, 1300)]
        s += fill(b, SKIN_L, 3420 + k, 1, 1) + clip(f'bd{k}', b, fill([(x + 140, 0), (x + 300, 0), (x + 300, 1400), (x + 160, 1400)], '#8a86c8', 3430 + k, 0, 1)) + outline(b, 4, 3440 + k, n=1)
        for r in range(4): s += fill([(x + 30, b[0][1] + 40 + r * 90), (x + 80, b[0][1] + 40 + r * 90), (x + 80, b[0][1] + 90 + r * 90), (x + 30, b[0][1] + 90 + r * 90)], COB_D, 3450 + k * 10 + r, 1, 1, op=.7)
    s += fill([(0, 1300), (SW, 1300), (SW, SH), (0, SH)], '#d9b48a', 3500, 0, 1) + fill([(0, 1560), (SW, 1560), (SW, 1880), (0, 1880)], '#4a4458', 3501, 0, 1)
    for k in range(8): s += fill([(k * 200, 1710), (k * 200 + 110, 1710), (k * 200 + 110, 1728), (k * 200, 1728)], CREAM, 3510 + k, 1, 1)
    s += fill([(0, 1880), (SW, 1880), (SW, 2200), (0, 2200)], '#8a86c8', 3520, 0, 1)
    return svg(SW, SH, s)
raster(beaker(), P + 'beaker.png')
for k in range(5): raster(helmet(3600 + k * 10), P + f'helmet{k}.png')
raster(road_day(), P + 'road.png', .5)
print('ok2')
