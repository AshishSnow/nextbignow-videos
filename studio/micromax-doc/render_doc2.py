"""Micromax doc v2: no photos; drawn hero objects (glossy phones, feature phone, batteries, coins, conveyor,
truck, boxes, notes, shop, flag, donuts) on blurred-footage / bokeh backgrounds, slow camera push, subtle 3D tilt.
Scenes are anchored to spoken words (work/align.json)."""
import sys, os, math, json, time, subprocess
import numpy as np
import skia
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from doc_kit import *
from objects import *

WORDS = json.load(open(os.path.join(HERE, 'work', 'align.json')))
DURATION = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', os.path.join(HERE, 'work', 'vo.wav')], capture_output=True, text=True).stdout) + 1.2
PUNCT = '.,।?!"…:;\'’‘“”-'
ORG = hx('#FF7A1A'); PURP = hx('#8B5CF6'); TEAL = hx('#14B8A6')


def norm(s): return s.strip(PUNCT).lower()


def find(tok, start_idx=0, n=1):
    tok = tok.lower(); c = 0
    for i in range(start_idx, len(WORDS)):
        if norm(WORDS[i][0]).startswith(tok):
            c += 1
            if c == n: return i
    raise KeyError(f'{tok} after {start_idx}')


class Sc:
    def __init__(self, idx): self.idx = idx; self.t0 = WORDS[idx][1] - 0.15
    def w(self, tok, n=1): return WORDS[find(tok, self.idx, n)][1]


SCENES = []


def scene(anchor, n=1):
    def deco(fn): SCENES.append((anchor, n, fn)); return fn
    return deco


def bg(c, t, clipname=None, glow=(40, 60, 110), bok=(255, 200, 120), dark=0.66):
    if clipname: backdrop(c, clip(clipname, t), t, dark=dark, sat=0.3)
    else: dark_bg(c, t, glow)
    bokeh(c, t, bok, 0.8)


def phone_scr(lines, bgc=(12, 14, 20)): return screen_text(lines, bgc)


# ====================================================================== PART 1
@scene('2014')
def s_open(c, t, s):
    bg(c, t, '4401', bok=(120, 200, 255))
    tp = s.w('पीछे') - 0.3
    if t < s.w('research') - 0.2:
        # two phones on podiums; Micromax rises past Samsung
        hs = 560 + 40 * eio(pr(t, 0, 4)); hm = 440 + 200 * eio(pr(t, tp, 1.2)) + 40 * eio(pr(t, 0, 4))
        for (x, h, nm, col, scrc) in ((620, hs, 'SAMSUNG', WHITE, (20, 40, 110)), (1300, hm, 'MICROMAX', GREEN, (10, 60, 40))):
            base = 900
            c.drawPath(rrect(x - 170, base, 340, 40, 12), P((40, 40, 48)))
            smartphone(c, x, base - h / 2 - 10, h, t, phone_scr([(nm, 0.07, col, 'xb')], scrc), tilt_deg=8 if x < 960 else -8, glow=GREEN if (nm == 'MICROMAX' and t > tp) else None)
        if t > tp + 0.4:
            trophy(c, 1560, 520, 1.3, eo(pr(t, tp + 0.4, 0.5)))
        date_heading(c, '2014 · INDIA', pr(t, 0, 0.4))
        return
    ta = s.w('quarter') - 0.2
    date_heading(c, 'Q4 2014', pr(t, ta - 0.6, 0.4))
    chip(c, 'SOURCE: CANALYS', 70, 160, pr(t, ta, 0.4), WHITE, INK, 18, 'b', align='l', pad=14, track=2)
    for i, (x, v, tok, nm, col) in enumerate(((640, 22, 'बाईस', 'MICROMAX', GREEN), (1280, 20, 'बीस', 'SAMSUNG', WHITE))):
        k = pr(t, ta + i * 0.3, 0.6)
        val = round(v * eio(pr(t, ta + i * 0.3, s.w(tok) - ta - i * 0.3)))
        donut(c, x, 560, 190, val / 100 * eio(k) * 3.4, col, label='%d%%' % val, sub=nm)
    text(c, 'HAR 100 SMARTPHONES MEIN SE', W / 2, 900, 'b', 24, GREY, a=eo(pr(t, ta + 0.6, 0.5)), track=4)


@scene('साल')
def s_money(c, t, s):
    bg(c, t, None, (90, 70, 20))
    k = pr(t, s.w('दस') - 0.4, 1.6)
    n = int(28 * eio(k))
    for j, x in enumerate((760, 900, 1040, 1180)):
        coin_stack(c, x, 900, max(0, n - j * 4), 62)
    big_number(c, '₹%s CR+' % f'{int(10000 * eio(k)):,}', W / 2, 330, pr(t, s.t0, 0.4), YEL, 120, 'REVENUE · FY 2015')
    chip(c, 'VALUATION ~₹21,000 CR', W / 2, 1000, pr(t, s.w('इक्कीस') - 0.2, 0.5), WHITE, INK, 30)


@scene('फिर')
def s_changed(c, t, s):
    black_slide(c, 'PHIR KUCH BADAL GAYA.', t, s.t0)


@scene('सिर्फ़')
def s_ratio(c, t, s):
    bg(c, t, None, (110, 25, 25), bok=(255, 90, 90))
    k = pr(t, s.t0 + 0.3, s.w('एक') - s.t0)
    frac = lerp(0.16, 0.01, eio(k))
    battery(c, W / 2, 470, 820, frac / 0.16 * 0.95, GREEN if frac > 0.06 else RED, '%d%%' % max(1, round(frac * 100)), t)
    text(c, 'MICROMAX MARKET SHARE · SIRF 4 SAAL', W / 2, 720, 'b', 26, WHITE, a=eo(pr(t, s.t0, 0.5)), track=4)
    kc = pr(t, s.w('तिरानवे') - 0.3, 0.5)
    if kc > 0:
        coin_stack(c, 760, 1000, 14 * (1 - 0.93 * eio(kc)), 50)
        delta_tag(c, 'COMPANY VALUE −93%', 1180, 900, kc)


@scene('आज')
def s_teaser(c, t, s):
    bg(c, t, '14785', bok=(255, 120, 90))
    text(c, 'AAJ: MICROMAX SE JUDI FACTORY', W / 2, 150, 'b', 26, GREY, a=eo(pr(t, s.t0, 0.4)), track=4)
    cur = 0 if t < s.w('chinese') else 1
    conveyor(c, t, 560, ['MICROMAX', 'OPPO · VIVO'], cur=cur, colour=GREEN if cur == 0 else RED)
    chip(c, 'UNHI CHINESE BRANDS KE PHONE', W / 2, 940, pr(t, s.w('chinese') + 0.3, 0.4), RED, WHITE, 32)


@scene('तो')
def s_question(c, t, s):
    bg(c, t, None, (60, 50, 120))
    smartphone(c, W / 2, 560, 640, t, phone_scr([('MADE IN', 0.05, GREY, 'b'), ('INDIA', 0.1, ORG, 'xb')]), tilt_deg=10 * math.sin(t * 0.5))
    kc = pr(t, s.w('हार') - 0.2, 0.6)
    if kc > 0: crack(c, W / 2 + 40, 520, 260, kc)
    text(c, 'SAMSUNG KO HARANE WALI COMPANY', W / 2, 140, 'xb', 50, WHITE, a=eo(pr(t, s.t0, 0.5)))
    text(c, 'APNE HI GHAR MEIN KAISE HAARI?', W / 2, 1000, 'xb', 54, YEL, a=eo(pr(t, s.t0 + 0.8, 0.5)), glow=YEL)


@scene('micromax', 1)
def s_origin(c, t, s):
    bg(c, t, None, (40, 70, 120))
    date_heading(c, '2000', pr(t, s.w('2000') - 0.2, 0.5))
    if t < s.w('airtel') - 0.2:
        k = pr(t, s.t0, 0.6)
        c.save(); c.translate(0, (1 - eo(k)) * 40)
        c.drawPath(rrect(560, 320, 800, 460, 24), P((30, 34, 44))); c.drawPath(rrect(600, 360, 720, 300, 12), P((14, 40, 70)))
        text(c, 'MICROMAX', W / 2, 500, 'xb', 80, WHITE, glow=BLUE); text(c, 'INFORMATICS', W / 2, 570, 'b', 34, GREY, track=8)
        c.drawPath(rrect(860, 780, 200, 30, 8), P((50, 54, 64)))
        c.restore()
        text(c, 'EK CHHOTI IT COMPANY', W / 2, 900, 'b', 28, WHITE, a=eo(pr(t, s.t0 + 0.6, 0.5)), track=4)
        return
    # PCO booth with a yellow STD ISD PCO board
    t1 = s.w('airtel') - 0.2; k = pr(t, t1, 0.6)
    c.save(); c.translate(0, (1 - eo(k)) * 40)
    c.drawPath(rrect(380, 230, 560, 110, 10), P(YEL)); text(c, 'STD · ISD · PCO', 660, 305, 'xb', 54, INK)
    c.drawPath(rrect(420, 360, 480, 520, 16), P((40, 44, 54)))
    c.drawPath(rrect(470, 420, 380, 260, 20), P((210, 60, 50)))                    # payphone body
    c.drawPath(rrect(510, 450, 300, 70, 10), P((20, 60, 40))); text(c, '0:42  ₹1', 660, 500, 'xb', 36, GREEN)
    for r_ in range(3):
        for c_ in range(3): c.drawPath(rrect(540 + c_ * 90, 545 + r_ * 42, 70, 32, 6), P((240, 230, 220)))
    c.restore()
    chip(c, 'AIRTEL KE LIYE PAYPHONE TERMINALS', 1400, 360, pr(t, t1 + 0.2, 0.4), WHITE, INK, 26)
    kn = pr(t, s.w('2007') - 0.2, 1.2)
    big_number(c, f'{int(250000 * eio(kn)):,}'.replace(',', ','), 1400, 600, pr(t, s.w('2007') - 0.2, 0.5), GREEN, 110)
    text(c, 'DEVICES / SAAL · 2007', 1400, 680, 'b', 22, WHITE, a=eo(kn), track=3)


@scene('फिर')
def s_village(c, t, s):
    # night village: no electricity, a truck carries a battery between villages
    c.drawRect(skia.Rect.MakeXYWH(0, 0, W, H), grad_paint(0, 0, 0, H, [(10, 14, 40), (30, 30, 60), (60, 40, 50)]))
    for i in range(70):
        x = (i * 397) % W; y = (i * 211) % 520
        c.drawCircle(x, y, 1.5 + (i % 3), P(WHITE, 0.3 + 0.3 * math.sin(t * 2 + i)))
    c.drawCircle(1650, 160, 60, P((250, 240, 210)))
    c.drawRect(skia.Rect.MakeXYWH(0, 820, W, 260), P((25, 30, 25)))
    c.drawRect(skia.Rect.MakeXYWH(0, 860, W, 40), P((70, 60, 50)))
    lit = t > s.w('truck') + 0.6
    hut(c, 260, 830, 1.3, lit=False); hut(c, 1640, 830, 1.3, lit=lit)
    text(c, 'GAON · BIJLI NAHI', 260, 640, 'b', 22, WHITE, track=3, a=eo(pr(t, s.w('बिजली') - 0.2, 0.5)))
    c.drawPath(rrect(1560, 700, 160, 60, 8), P(YEL, 0.95 if lit else 0.4)); text(c, 'PCO', 1640, 742, 'xb', 34, INK)
    ph = (t - s.w('हर')) / 4.0
    if t > s.w('हर'):
        x = 400 + (ph % 2.0 if ph % 2.0 < 1 else 2.0 - ph % 2.0) * 1000
        truck(c, x, 880, 1.2, t)
        chip(c, ['RAAT: DOOSRE GAON MEIN CHARGE', 'SUBAH: WAPAS PCO PAR'][0 if t < s.w('सुबह') else 1], W / 2, 140, 1.0, YEL, INK, 30)
    else:
        truck(c, 1420, 880, 1.2, t)
        chip(c, 'PHONE CHAL RAHA THA... TRUCK KI BATTERY SE', W / 2, 140, pr(t, s.w('truck') - 0.1, 0.4), YEL, INK, 30)
    date_heading(c, 'WEST BENGAL', pr(t, s.w('bengal') - 0.2, 0.5), x=70, y=240, sz=40)


@scene('यहीं')
def s_idea(c, t, s):
    bg(c, t, None, (30, 90, 60), bok=(120, 255, 170))
    date_heading(c, '2008', pr(t, s.w('2008') - 0.2, 0.5))
    k = pr(t, s.t0, 0.6)
    fill = eio(pr(t, s.t0 + 0.8, 3.0))
    if t < s.w('2008') - 0.3:
        # the question: power cuts -> a month of battery
        c.save(); c.translate(0, (1 - eo(k)) * 30)
        text(c, 'POWER CUT?', 620, 420, 'xb', 90, RED, glow=RED)
        battery(c, 1300, 420, 520, fill, GREEN, '%d DIN' % max(1, round(30 * fill)), t)
        text(c, 'TO PHONE KI BATTERY EK MAHINA KYUN NAHI?', W / 2, 760, 'b', 32, WHITE, a=eo(pr(t, s.t0 + 1.0, 0.5)), track=2)
        c.restore(); return
    t1 = s.w('2008') - 0.3
    feature_phone(c, 700, 560, 680, t, battery=eio(pr(t, t1, 2.0)), label='X1i', tilt_deg=12 * math.sin(t * 0.4))
    big_number(c, '30 DIN', 1340, 500, pr(t, s.w('तीस') - 0.2, 0.5), GREEN, 150, 'BATTERY BACKUP')
    chip(c, 'GAON · CHHOTE SHEHAR · HIT', 1340, 780, pr(t, s.w('hit') - 0.3, 0.4), YEL, INK, 30)


@scene('उस')
def s_nokia(c, t, s):
    bg(c, t, None, (40, 60, 110))
    ka = pr(t, s.w('nokia') - 0.1, 0.5); kb = pr(t, s.w('उल्टा') - 0.1, 0.5)
    feature_phone(c, 520, 520, 560, t, 0.6, 'GLOBAL', body=(60, 60, 66), accent=GREY, a=eo(ka) * (0.55 if kb > 0 else 1))
    text(c, 'DUNIYA KE LIYE', 520, 880, 'xb', 36, GREY, a=eo(ka))
    feature_phone(c, 1000, 520, 620, t, 1.0, 'MICROMAX', a=eo(kb), tilt_deg=-8)
    text(c, 'INDIA KE LIYE', 1000, 900, 'xb', 40, YEL, a=eo(kb), glow=YEL)
    feats = [('LAMBI BATTERY', 'लंबी'), ('DUAL SIM', 'dual'), ('QWERTY KEYPAD', 'qwerty'), ('KAM PRICE', 'कम')]
    for i, (f, tok) in enumerate(feats):
        kf = pr(t, s.w(tok) - 0.1, 0.4)
        if kf <= 0: continue
        y = 360 + i * 120; e = eo(kf)
        c.save(); c.translate((1 - e) * 60, 0)
        c.drawPath(rrect(1320, y - 50, 520, 84, 18), P((255, 255, 255), 0.08 * e))
        c.drawCircle(1370, y - 8, 24, P(GREEN, e))
        pth = skia.Path(); pth.moveTo(1358, y - 8); pth.lineTo(1367, y + 2); pth.lineTo(1384, y - 20); c.drawPath(pth, S(INK, 5, e))
        text(c, f, 1415, y + 4, 'b', 34, WHITE, a=e, align='l')
        c.restore()
    if t > s.w('dual') - 0.1 and t < s.w('qwerty'):
        for j in range(2):
            kk = pr(t, s.w('dual') + j * 0.25, 0.4)
            c.drawPath(rrect(940 + j * 70, 160 - (1 - eo(kk)) * 60, 52, 72, 6), P(YEL if j else ORG, eo(kk)))


@scene('factory')
def s_model(c, t, s):
    bg(c, t, '14631', bok=(255, 180, 90))
    if t < s.w('दुकानदारों') - 0.3:
        cur = 1 if t > s.w('design') else 0
        conveyor(c, t, 520, ['', 'MICROMAX'], cur=cur, colour=YEL)
        chip(c, 'CHINA KI FACTORY', 330, 150, pr(t, s.w('china') - 0.2, 0.4), WHITE, INK, 28)
        chip(c, 'MICROMAX: DESIGN + SPECS + NAAM', 1400, 150, pr(t, s.w('design') - 0.2, 0.4), YEL, INK, 28)
        return
    t1 = s.w('दुकानदारों') - 0.3
    truck(c, lerp(-200, 560, eo(pr(t, t1, 1.4))), 860, 1.3, t, battery_on=False)
    shop(c, 1360, 900, 620, t, 'MOBILE SHOP')
    chip(c, 'POORE INDIA KI DUKAANEIN', 560, 560, pr(t, t1 + 0.3, 0.4), WHITE, INK, 28)
    chip(c, 'NAYA FEATURE → KUCH HAFTON MEIN SASTA VERSION', W / 2, 150, pr(t, s.w('feature') - 0.2, 0.5), INK, WHITE, 28)
    chip(c, 'YAAD RAKHNA', W / 2, 1010, pr(t, s.w('याद') - 0.1, 0.4), HL, INK, 36)


@scene('2013')
def s_jackman(c, t, s):
    c.drawRect(skia.Rect.MakeXYWH(0, 0, W, H), P((8, 8, 14)))
    for i, x in enumerate((400, 1520)):                                  # spotlight beams
        a = math.radians(-20 + 40 * i + 8 * math.sin(t * 0.7 + i))
        p = grad_paint(x, H, x, 0, [(255, 230, 160, 90), (255, 230, 160, 0)])
        pth = skia.Path(); pth.moveTo(x, H); pth.lineTo(x + 900 * math.sin(a) - 140, 0); pth.lineTo(x + 900 * math.sin(a) + 140, 0); pth.close(); c.drawPath(pth, p)
    bokeh(c, t, (255, 220, 150), 1.0)
    date_heading(c, '2013', pr(t, s.t0, 0.5))
    k = pr(t, s.w('hugh') - 0.2, 0.6)
    text(c, 'HOLLYWOOD STAR', W / 2, 330, 'b', 30, GREY, a=eo(pr(t, s.t0 + 0.6, 0.5)), track=8)
    text(c, 'HUGH JACKMAN', W / 2, 480, 'xb', 150, WHITE, a=eo(k), glow=YEL)
    chip(c, 'MICROMAX BRAND AMBASSADOR · CANVAS TURBO AD', W / 2, 600, pr(t, s.w('hugh') + 0.5, 0.4), YEL, INK, 28)
    smartphone(c, W / 2, 900, 360, t, phone_scr([('CANVAS', 0.07, WHITE, 'xb'), ('TURBO', 0.07, YEL, 'xb')]), tilt_deg=0, a=eo(pr(t, s.w('देसी') - 0.2, 0.5)))
    text(c, '"HUM SIRF SASTE PHONE WALE NAHI HAIN"', W / 2, 1040, 'b', 28, WHITE, a=eo(pr(t, s.w('message') - 0.1, 0.5)), track=2)


@scene('2014')
def s_2014(c, t, s):
    bg(c, t, None, (40, 60, 110))
    text(c, '2014', W / 2, 220, 'xb', 110, WHITE, a=eo(pr(t, s.t0, 0.5)), glow=BLUE)
    c.drawLine(220, 560, lerp(220, 1700, eo(pr(t, s.t0 + 0.3, 1.0))), 560, S(DIM, 3))
    evs = [('RUSSIA', 'PHONES BECHNE LAGE', 'russia'), ('YU + CYANOGEN', 'ONLINE BRAND', 'yu'), ('ONEPLUS', 'COURT NE INDIA MEIN ROKA', 'oneplus'), ('Q4 · #1', 'CANALYS DATA', 'quarter')]
    for i, (a_, b_, tok) in enumerate(evs):
        kk = pr(t, s.w(tok) - 0.15, 0.5); x = 330 + i * 420
        if kk <= 0: continue
        e = eo(kk)
        c.drawCircle(x, 560, 14 * e, P(YEL if i == 3 else WHITE))
        if i == 0: c.drawCircle(x, 420, 60 * e, S(BLUE, 6)); c.drawLine(x - 60 * e, 420, x + 60 * e, 420, S(BLUE, 4)); c.drawOval(skia.Rect.MakeXYWH(x - 26 * e, 360, 52 * e, 120), S(BLUE, 4))
        elif i == 1: smartphone(c, x, 410, 180, t, phone_scr([('YU', 0.16, YEL, 'xb')]), a=e)
        elif i == 2:
            c.save(); c.translate(x, 420); c.rotate(-30 + 20 * math.sin(min(1, kk) * 6)); c.drawPath(rrect(-70, -22, 140, 44, 10), P((160, 110, 60), e)); c.drawRect(skia.Rect.MakeXYWH(-8, 20, 16, 80), P((120, 80, 40), e)); c.restore()
        else: trophy(c, x, 470, 1.0, e)
        chip(c, a_, x, 640, kk, YEL if i == 3 else WHITE, INK, 26)
        text(c, b_, x, 720, 'b', 18, GREY, a=e, track=2)


@scene('canalys')
def s_bars14(c, t, s):
    bg(c, t, None, (30, 90, 60), bok=(120, 255, 170))
    date_heading(c, 'Q4 2014 · INDIA SMARTPHONES', pr(t, s.t0, 0.5), sz=44)
    for i, (x, v, nm, col) in enumerate(((760, 22, 'MICROMAX', GREEN), (1160, 20, 'SAMSUNG', WHITE))):
        k = pr(t, s.t0 + 0.3 + i * 0.3, 1.0); h = 400 * v / 24 * eio(k)
        c.drawPath(rrect(x - 90, 900 - h, 180, h, 14), grad_paint(x, 900 - h, x, 900, [col, tuple(int(q * 0.55) for q in col)]))
        smartphone(c, x, 900 - h - 110, 190, t, phone_scr([(nm[:4], 0.09, col, 'xb')]), a=eo(k))
        text(c, '%d%%' % round(v * eio(k)), x, 960, 'xb', 50, col)
    if t > s.t0 + 1.5: trophy(c, 520, 560, 1.0, eo(pr(t, s.t0 + 1.5, 0.5)))
    chip(c, 'SAMSUNG: "GfK DATA MEIN HUM AAGE"', 1500, 400, pr(t, s.w('samsung') - 0.1, 0.4), INK, WHITE, 24)
    chip(c, 'PAR: INDIAN COMPANY = SAMSUNG KE BARABAR', 1500, 480, pr(t, s.w('agree') - 0.3, 0.4), YEL, INK, 22)


@scene('financial')
def s_fy15(c, t, s):
    bg(c, t, None, (90, 70, 20))
    k = pr(t, s.w('दस') - 0.4, 1.4)
    for j, x in enumerate((1240, 1380, 1520, 1660)):
        coin_stack(c, x, 960, max(0, int(30 * eio(k)) - j * 3), 58)
    big_number(c, '₹%s CR' % f'{int(10450 * eio(k)):,}', 620, 450, pr(t, s.t0, 0.4), YEL, 120, 'REVENUE · FY 2015')
    delta_tag(c, '+47%', 620, 640, pr(t, s.w('सैंतालीस') - 0.1, 0.4), GREEN)
    ki = pr(t, s.w('ipo') - 0.2, 0.5)
    if ki > 0:
        c.drawPath(rrect(240, 760, 760, 120, 16), P((12, 14, 20), eo(ki))); c.drawPath(rrect(240, 760, 760, 120, 16), S(GREEN, 3, eo(ki)))
        text(c, 'IPO?  $500 MILLION  (REPORT)', 620, 838, 'xb', 40, GREEN, a=eo(ki))
    text(c, 'LEKIN...', W / 2, 160, 'xb', 60, YEL, a=eo(pr(t, s.w('कमज़ोरी') - 1.2, 0.5)), glow=YEL)


# ====================================================================== PART 2
@scene('problem')
def s_problem(c, t, s):
    black_slide(c, 'LEKIN EK PROBLEM THI.', t, s.t0 - 0.2)


@scene('मतलब')
def s_factory2(c, t, s):
    bg(c, t, '47258', bok=(255, 120, 90))
    cur = 0 if t < s.w('chinese') - 0.2 else 1
    conveyor(c, t, 520, ['MICROMAX', 'XIAOMI · OPPO · VIVO'], cur=cur, colour=YEL if cur == 0 else RED)
    text(c, 'WAHI FACTORIES, KISI AUR KE LIYE BHI', W / 2, 160, 'xb', 46, WHITE, a=eo(pr(t, s.w('किसी') - 0.3, 0.5)))
    chip(c, 'AB CHINESE BRANDS KHUD INDIA AA RAHE THE', W / 2, 960, pr(t, s.w('chinese') - 0.1, 0.4), RED, WHITE, 30)


@scene('2014')
def s_rivals(c, t, s):
    bg(c, t, None, (110, 30, 30), bok=(255, 120, 90))
    date_heading(c, '2014 – 2016', pr(t, s.t0, 0.4))
    if t < s.w('oppo') - 0.15:
        rem = max(0, 10 - int((t - s.t0) * 3))
        smartphone(c, 760, 560, 640, t, phone_scr([('FLASH SALE', 0.05, ORG, 'xb'), ('00:00:%02d' % rem, 0.08, WHITE, 'xb'), ('SOLD OUT' if rem == 0 else 'BUY NOW', 0.05, RED if rem == 0 else GREEN, 'xb')]), tilt_deg=10)
        chip(c, 'XIAOMI · ONLINE', 1350, 420, pr(t, s.t0 + 0.2, 0.4), ORG, WHITE, 36)
        chip(c, 'KAM PRICE · BEHTAR SPECS', 1350, 520, pr(t, s.w('specs') - 0.2, 0.4), WHITE, INK, 28)
    elif t < s.w('cricket') - 0.15:
        t1 = s.w('oppo') - 0.15
        for i, (x, lab, aw) in enumerate(((560, 'OPPO STORE', (40, 160, 90)), (1360, 'VIVO STORE', (60, 110, 230)))):
            kk = pr(t, t1 + i * 0.3, 0.5)
            c.save(); c.translate(0, (1 - eo(kk)) * 60); shop(c, x, 900, 600, t, lab, aw); c.restore()
        chip(c, 'HAR SHEHAR · DUKANDAARON KO ACCHA MARGIN', W / 2, 160, pr(t, s.w('margin') - 0.4, 0.4), WHITE, INK, 28)
    else:
        t1 = s.w('cricket') - 0.15
        c.drawRect(skia.Rect.MakeXYWH(0, 700, W, 380), P((20, 90, 40)))
        for i, x in enumerate((300, 960, 1620)):
            c.drawRect(skia.Rect.MakeXYWH(x - 6, 180, 12, 520), P((80, 80, 90)))
            g = P(WHITE, 0.9); g.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 30)); c.drawRect(skia.Rect.MakeXYWH(x - 70, 150, 140, 60), g)
        bx = lerp(200, 1700, ((t - t1) * 0.45) % 1); by = 640 - 360 * math.sin(math.pi * (((t - t1) * 0.45) % 1))
        c.drawCircle(bx, by, 22, P((200, 30, 30)))
        chip(c, 'CRICKET + BOLLYWOOD PAR KARODON', W / 2, 160, pr(t, t1 + 0.2, 0.4), WHITE, INK, 30)
        chip(c, 'VIVO · IPL TITLE SPONSOR', W / 2, 900, pr(t, s.w('ipl') - 0.2, 0.4), YEL, INK, 40)


@scene('एक')
def s_cnshare(c, t, s):
    bg(c, t, None, (110, 25, 25), bok=(255, 90, 90))
    text(c, 'INDIA PHONE MARKET MEIN CHINESE BRANDS KA HISSA', W / 2, 150, 'b', 26, GREY, a=eo(pr(t, s.t0, 0.5)), track=4)
    k1 = pr(t, s.w('इक्कीस') - 0.3, 0.8); k2 = pr(t, s.w('इक्यावन') - 0.3, 1.2)
    v = 0.21 * eio(k1) + 0.30 * eio(k2)
    donut(c, W / 2, 540, 260, v, RED, label='%d%%' % round(v * 100), sub='MARCH 2016 → MARCH 2017' if k2 > 0 else 'MARCH 2016')
    text(c, 'MICROMAX KE PAAS APNI TECHNOLOGY NAHI THI', W / 2, 960, 'xb', 40, WHITE, a=eo(pr(t, s.w('technology') - 0.3, 0.5)))


@scene('2016')
def s_2016(c, t, s):
    black_slide(c, '2016: DO JHATKE', t, s.t0)


@scene('पहला')
def s_jio(c, t, s):
    bg(c, t, None, (30, 60, 160), bok=(120, 170, 255))
    date_heading(c, 'SEPTEMBER 2016', pr(t, s.t0, 0.5))
    chip(c, 'JHATKA #1: RELIANCE JIO', 70, 190, pr(t, s.w('jio') - 0.1, 0.4), RED, WHITE, 26, align='l')
    if t < s.w('problem') - 0.2:
        def scr(cc, sx, sy, sw, sh):
            cc.drawRect(skia.Rect.MakeXYWH(sx, sy, sw, sh), P((14, 30, 90)))
            signal(cc, sx + sw * 0.25, sy + sh * 0.35, sw * 0.22, min(4, int((t - s.t0) * 2)), WHITE, '4G', YEL)
            text(cc, 'FREE DATA', sx + sw / 2, sy + sh * 0.58, 'xb', sw * 0.13, WHITE)
            text(cc, 'FREE CALLS', sx + sw / 2, sy + sh * 0.7, 'xb', sw * 0.11, YEL)
        smartphone(c, 760, 600, 700, t, scr, tilt_deg=10, glow=BLUE)
        text(c, 'POORA DESH RAATON-RAAT', 1380, 520, 'xb', 50, WHITE, a=eo(pr(t, s.w('पूरा') - 0.2, 0.5)))
        text(c, '4G PHONE DHOONDHNE LAGA', 1380, 590, 'xb', 50, YEL, a=eo(pr(t, s.w('पूरा') + 0.3, 0.5)), glow=YEL)
        return
    t1 = s.w('problem') - 0.2
    text(c, 'MICROMAX: ~40 MODELS', W / 2, 330, 'xb', 60, WHITE, a=eo(pr(t, t1, 0.5)))
    flip = pr(t, s.w('2g') - 0.2, 1.0)
    for i in range(40):
        ki = pr(t, t1 + 0.2 + i * 0.03, 0.3)
        if ki <= 0: continue
        x = 420 + (i % 10) * 110; y = 470 + (i // 10) * 130
        red = flip > i / 40
        def sc2(cc, sx, sy, sw, sh, red=red):
            cc.drawRect(skia.Rect.MakeXYWH(sx, sy, sw, sh), P((60, 14, 14) if red else (20, 24, 30)))
            if red: text(cc, '3G', sx + sw / 2, sy + sh * 0.6, 'xb', sw * 0.38, RED)
        smartphone(c, x, y + 50, 110, t, sc2, a=eo(ki))
    chip(c, 'ZYADATAR SIRF 2G / 3G', W / 2, 1010, pr(t, s.w('2g') + 0.4, 0.4), RED, WHITE, 32)


@scene('गोदाम')
def s_godown(c, t, s):
    if t < s.w('rahul') - 0.2:
        bg(c, t, '21946', bok=(255, 200, 120), dark=0.75)
        stack_boxes(c, t, s.t0, W / 2, 960, cols=7, rows=4, w=160)
        ku = pr(t, s.w('चाहता') - 0.3, 0.3)
        if ku > 0:
            c.save(); c.translate(W / 2, 520); c.rotate(-12); sc_ = lerp(2.2, 1.0, eo(ku)); c.scale(sc_, sc_)
            c.drawPath(rrect(-260, -70, 520, 140, 14), S(RED, 12, eo(ku))); text(c, 'UNSOLD', 0, 40, 'xb', 110, RED, a=eo(ku)); c.restore()
        chip(c, 'NAYE PHONE KA PAISA = PURANE PHONE KI BIKRI', W / 2, 150, pr(t, s.w('पैसा') - 0.2, 0.4), WHITE, INK, 28)
    else:
        t1 = s.w('rahul') - 0.2; bg(c, t, None)
        quote_card(c, ['"We were caught in our own web of 2G and 3G', 'while the rivals were completely on 4G."'], 300, 330, 1320,
                   pr(t, t1, 0.6), t, hl=(0, 7, 31), hl_t0=s.w('जाल') - 0.2, source='RAHUL SHARMA · ECONOMIC TIMES', sz=44)


@scene('दूसरा')
def s_noteban(c, t, s):
    bg(c, t, None, (90, 30, 30), bok=(255, 120, 90))
    date_heading(c, 'NOVEMBER 2016', pr(t, s.t0, 0.5))
    kn = pr(t, s.w('नोटबंदी') - 0.2, 0.5)
    chip(c, 'JHATKA #2: NOTEBANDI', 70, 190, kn, RED, WHITE, 26, align='l')
    for i, (val, x, y, r) in enumerate((('500', 700, 520, -8), ('1000', 1000, 600, 6), ('500', 1250, 480, -4))):
        fall = pr(t, s.w('cash', 2) - 0.2 + i * 0.15, 1.2)
        note(c, x, y + 600 * eio(fall) ** 2, 460, val, r + 40 * fall, (150, 170, 130) if val == '500' else (190, 150, 170), a=eo(kn))
    if kn >= 1:
        c.drawLine(560, 380, 1400, 760, S(RED, 18, eo(pr(t, s.w('नोटबंदी'), 0.4)))); c.drawLine(1400, 380, 560, 760, S(RED, 18, eo(pr(t, s.w('नोटबंदी') + 0.15, 0.4))))
    chip(c, 'SASTE PHONE · CASH MEIN BIKTE THE', W / 2, 920, pr(t, s.w('cash') - 0.2, 0.4), WHITE, INK, 28)
    chip(c, 'CASH GAYAB = CUSTOMER GAYAB', W / 2, 1010, pr(t, s.w('cash', 2) - 0.1, 0.4), YEL, INK, 32)


@scene('अब')
def s_share(c, t, s):
    bg(c, t, None, (110, 25, 25), bok=(255, 90, 90))
    text(c, 'MICROMAX · MARKET SHARE', W / 2, 150, 'b', 26, GREY, a=eo(pr(t, s.t0, 0.5)), track=5)
    items = [('2015', 16.2, '16.2%', 'सोलह', GREEN), ('Q1 2017', 2.74, '2.7%', 'पौने', RED), ('BAAD MEIN (IDC)', 1.0, '~1%', 'idc', RED)]
    for i, (lab, v, vt, tok, col) in enumerate(items):
        x = 560 + i * 400; k = pr(t, s.w(tok) - 0.3, 0.8)
        if k <= 0: continue
        battery(c, x, 520, 300, v / 16.2 * 0.95 * eio(k), col, vt, t)
        text(c, lab, x, 680, 'b', 22, GREY, track=3)
    chip(c, 'RANK #9 · TOP 5 SE BAHAR', W / 2, 900, pr(t, s.w('नौवें') - 0.2, 0.4), RED, WHITE, 30)


@scene('revenue')
def s_rev(c, t, s):
    bg(c, t, None, (90, 70, 20))
    for i, (x, v, lab, tt) in enumerate(((660, 10451, 'FY 2015 · ₹10,451 CR', s.t0 + 0.2), (1260, 2443, 'FY 2019 · ₹2,443 CR', s.w('2019') - 0.2))):
        k = pr(t, tt, 1.0)
        coin_stack(c, x, 900, int(40 * v / 10451 * eio(k)), 90)
        text(c, lab, x, 980, 'xb', 32, YEL if i == 0 else RED, a=eo(k))
    text(c, 'MICROMAX · REVENUE', W / 2, 150, 'b', 26, GREY, track=5, a=eo(pr(t, s.t0, 0.4)))
    delta_tag(c, '−77%', 1560, 520, pr(t, s.w('चौथाई') - 0.3, 0.4))


@scene('और')
def s_value(c, t, s):
    bg(c, t, None, (110, 25, 25), bok=(255, 90, 90))
    k = pr(t, s.t0, 0.5); kd = pr(t, s.w('गिरकर') - 0.1, 1.4)
    v = lerp(21000, 1357, eio(kd))
    text(c, 'COMPANY VALUE', W / 2, 260, 'b', 28, GREY, a=eo(k), track=6)
    text(c, '₹%s CR' % f'{int(v):,}', W / 2, 460, 'xb', 170, GREEN if kd < 0.5 else RED, a=eo(k), glow=GREEN if kd < 0.5 else RED)
    c.drawPath(rrect(460, 540, 1000, 40, 20), P((60, 60, 66))); c.drawPath(rrect(460, 540, 1000 * v / 21000, 40, 20), P(GREEN if kd < 0.5 else RED))
    delta_tag(c, '−93%', W / 2, 680, pr(t, s.w('तेरह') + 0.4, 0.4))
    for i, b in enumerate(('TA ASSOCIATES', 'SANDSTONE')):
        kk = pr(t, s.w('ta') + i * 0.3, 0.4)
        chip(c, b + '  →  EXIT', 700 + i * 520, 860 + (eo(pr(t, s.w('निकल') - 0.1, 0.8)) * 260), kk, WHITE, INK, 26)


@scene('2020')
def s_in(c, t, s):
    if t < s.w('प्रोडक्ट') - 0.3:
        bg(c, t, None, (40, 60, 40), bok=(255, 200, 120))
        date_heading(c, 'NOVEMBER 2020', pr(t, s.t0, 0.5))
        flag_wave(c, 200, 300, 560, 360, t, a=eo(pr(t, s.t0 + 0.2, 0.6)))
        text(c, 'INDIA-CHINA TENSION', 480, 760, 'b', 26, WHITE, track=4, a=eo(pr(t, s.w('india') - 0.2, 0.5)))
        ki = pr(t, s.w('मतलब') - 0.4, 0.6)
        smartphone(c, 1300, 560, 660, t, phone_scr([('in', 0.2, ORG, 'xb'), ('IN NOTE 1', 0.05, WHITE, 'xb'), ('₹10,999', 0.05, GREEN, 'xb')]), tilt_deg=-10, a=eo(ki), glow=ORG)
        chip(c, '"IN" = INDIA', 1300, 960, ki, YEL, INK, 30)
    else:
        t1 = s.w('प्रोडक्ट') - 0.3; bg(c, t, None)
        quote_card(c, ['"Product ka jawaab sirf product', 'se hi diya jaa sakta hai."'], 460, 360, 1000, pr(t, t1, 0.6), t,
                   hl=(0, 1, 7), hl_t0=t1 + 0.5, source='RAHUL SHARMA · IN LAUNCH, 2020', sz=52)


@scene('phone')
def s_trust(c, t, s):
    bg(c, t, None, (40, 60, 110))
    k = pr(t, s.t0, 0.5)
    smartphone(c, 560, 540, 520, t, phone_scr([('in', 0.16, ORG, 'xb'), ('THEEK PHONE', 0.05, WHITE, 'xb'), ('THEEK PRICE', 0.05, GREEN, 'xb')]), a=eo(k), tilt_deg=10)
    for i, (b, col) in enumerate((('REDMI', RED), ('REALME', YEL))):
        kk = pr(t, s.w('redmi') + i * 0.25, 0.5)
        smartphone(c, 1200 + i * 330, 540, 520, t, phone_scr([(b, 0.07, col, 'xb'), ('SAALON KA', 0.04, WHITE, 'b'), ('TRUST', 0.07, WHITE, 'xb')]), a=eo(kk), tilt_deg=-10)
    text(c, 'SIRF DESI HONA KAAFI NAHI THA', W / 2, 960, 'xb', 54, YEL, a=eo(pr(t, s.w('देसी') - 0.3, 0.5)), glow=YEL)


@scene('कहानी')
def s_twist(c, t, s):
    black_slide(c, 'LEKIN KAHANI YAHIN KHATAM NAHI HOTI.', t, s.t0)


@scene('2024')
def s_jv(c, t, s):
    if t < s.w('oppo') - 0.3:
        bg(c, t, None, (60, 40, 120), bok=(200, 160, 255))
        date_heading(c, '2024', pr(t, s.t0, 0.5))
        k = pr(t, s.w('bhagwati') - 0.2, 0.5); kh = pr(t, s.w('huaqin') - 0.2, 0.5); kb = pr(t, s.w('उनचास') - 0.2, 1.0)
        rect = skia.Rect.MakeXYWH(W / 2 - 230, 300, 460, 460)
        if k > 0: c.drawArc(rect, -90, 360 * 0.51 * eio(k), False, S(YEL, 70))
        if kh > 0: c.drawArc(rect, -90 + 360 * 0.51, 360 * 0.49 * eio(kb if kb > 0 else 0.0001), False, S(RED, 70))
        text(c, 'JOINT VENTURE', W / 2, 545, 'xb', 40, WHITE, a=eo(k))
        chip(c, 'BHAGWATI PRODUCTS · 51%', 420, 420, k, YEL, INK, 28)
        text(c, '(MICROMAX SE JUDI)', 420, 490, 'b', 20, GREY, a=eo(k), track=3)
        chip(c, 'HUAQIN (CHINA) · 49%', 1500, 420, kh, RED, WHITE, 28)
    else:
        t1 = s.w('oppo') - 0.3; bg(c, t, '14785', bok=(255, 120, 90))
        text(c, 'AAJ YE FACTORY BANATI HAI', W / 2, 160, 'xb', 50, WHITE, a=eo(pr(t, t1, 0.4)))
        stamps = ['OPPO', 'VIVO', 'LENOVO']
        cur = 0 if t < s.w('vivo') else (1 if t < s.w('lenovo') else 2)
        conveyor(c, t, 560, stamps, cur=cur, colour=[GREEN, BLUE, RED][cur])


@scene('revenue')
def s_bpl(c, t, s):
    bg(c, t, None, (30, 90, 60), bok=(120, 255, 170))
    text(c, 'BHAGWATI PRODUCTS · REVENUE', W / 2, 150, 'b', 26, GREY, a=eo(pr(t, s.t0, 0.4)), track=5)
    pts = [(420, 900, '₹620 CR', 'FY24', 'छह'), (960, 760, '₹6,200 CR', 'FY25', 'बासठ'), (1500, 330, '₹17,000 CR+', '2026', 'सत्रह')]
    prev = None
    for (x, y, v, lab, tok) in pts:
        k = pr(t, s.w(tok) - 0.3, 0.8)
        if k <= 0: break
        if prev:
            c.drawLine(prev[0], prev[1], lerp(prev[0], x, eio(k)), lerp(prev[1], y, eio(k)), S(GREEN, 10))
        if k > 0.8:
            c.drawCircle(x, y, 16, P(GREEN)); chip(c, v, x, y - 70, pr(k, 0.8, 0.2), GREEN, INK, 34)
            text(c, lab, x, 980, 'b', 24, GREY, track=3)
        prev = (x, y)
    chip(c, '10X', 700, 600, pr(t, s.w('गुना') - 0.2, 0.4), GREEN, INK, 50)
    chip(c, 'IPO KI PLANNING', 1500, 520, pr(t, s.w('ipo') - 0.2, 0.4), WHITE, INK, 26)
    text(c, 'JO CHINESE BRANDS SE HAARA, AAJ UNHI KE PHONE BANATA HAI', W / 2, 1040, 'b', 28, YEL, a=eo(pr(t, s.w('हारी') - 0.4, 0.5)), track=2)


@scene('तो')
def s_lesson(c, t, s):
    bg(c, t, None, (60, 40, 120), bok=(200, 160, 255))
    if t < s.w('समझता') - 0.3:
        yrs = [('2008', '30 DIN BATTERY', GREEN), ('2014', '#1 IN INDIA', GREEN), ('2016', 'JIO + NOTEBANDI', RED), ('2020', '"IN" COMEBACK', ORG), ('2025', 'OPPO/VIVO KI FACTORY', YEL)]
        k = pr(t, s.t0, 1.5)
        c.drawLine(240, 540, lerp(240, 1680, eo(k)), 540, S(DIM, 3))
        for i, (y_, l_, col) in enumerate(yrs):
            kk = pr(t, s.t0 + 0.2 + i * 0.3, 0.4); x = 240 + i * 360
            if kk <= 0: continue
            c.drawCircle(x, 540, 14, P(col))
            text(c, y_, x, 470, 'xb', 44, WHITE, a=eo(kk)); text(c, l_, x, 610, 'b', 18, GREY, a=eo(kk), track=2)
        text(c, 'TO MICROMAX KYUN GIRA?', W / 2, 220, 'xb', 64, YEL, a=eo(pr(t, s.t0, 0.5)), glow=YEL)
        return
    t1 = s.w('समझता') - 0.3
    ka = pr(t, t1, 0.5); kb = pr(t, s.w('technology') - 0.2, 0.5)
    c.save(); c.translate(0, (1 - eo(ka)) * 40)
    c.drawPath(rrect(220, 300, 680, 420, 28), P(GREEN, 0.12 * eo(ka))); c.drawPath(rrect(220, 300, 680, 420, 28), S(GREEN, 4, eo(ka)))
    text(c, 'INDIA KO SAMJHA', 560, 480, 'xb', 56, GREEN, a=eo(ka)); text(c, 'SASTA PHONE = JEET', 560, 580, 'b', 30, WHITE, a=eo(ka), track=2)
    c.restore()
    c.save(); c.translate(0, (1 - eo(kb)) * 40)
    c.drawPath(rrect(1020, 300, 680, 420, 28), P(RED, 0.12 * eo(kb))); c.drawPath(rrect(1020, 300, 680, 420, 28), S(RED, 4, eo(kb)))
    text(c, 'APNI TECHNOLOGY NAHI', 1360, 480, 'xb', 50, RED, a=eo(kb), maxw=620); text(c, '4G + BEHTAR PRODUCT = HAAR', 1360, 580, 'b', 28, WHITE, a=eo(pr(t, s.w('माँगा') - 0.3, 0.5)), track=2)
    c.restore()


@scene('rahul')
def s_quote2(c, t, s):
    bg(c, t, None)
    quote_card(c, ['"Product ka jawaab sirf product', 'se diya jaa sakta hai."'], 460, 330, 1000, pr(t, s.t0, 0.6), t,
               hl=(0, 1, 7), hl_t0=s.t0 + 0.6, source='RAHUL SHARMA', sz=52)
    text(c, 'BAS MICROMAX KO YE BAAT THODI DER SE SAMAJH AAYI.', W / 2, 860, 'b', 30, YEL, a=eo(pr(t, s.w('बस') - 0.2, 0.6)), track=2)


@scene('ऐसी')
def s_end(c, t, s):
    bg(c, t, None, (90, 40, 140), bok=(200, 160, 255))
    text(c, 'OOPS MY BUSINESS', W / 2, 360, 'xb', 90, WHITE, a=eo(pr(t, s.t0, 0.6)), track=6)
    chip(c, 'SUBSCRIBE', W / 2, 480, pr(t, s.w('subscribe') - 0.2, 0.4), RED, WHITE, 34)
    k = pr(t, s.w('comment') - 0.2, 0.5)
    for i, (lab, col) in enumerate((('NOKIA?', GREY), ('MICROMAX?', GREEN), ('SAMSUNG?', BLUE))):
        smartphone(c, 640 + i * 320, 780, 300, t, phone_scr([(lab, 0.07, col, 'xb')]), a=eo(pr(t, s.w('comment') + i * 0.2, 0.4)), tilt_deg=(i - 1) * 10)
    text(c, 'AAPKA PEHLA PHONE KAUNSA THA?', W / 2, 1010, 'xb', 50, YEL, a=eo(k), glow=YEL)


# ---------------------------------------------------------------- resolve + render
CUTS = []
_i = 0
for anchor, n, fn in SCENES:
    idx = find(anchor, _i, n)
    CUTS.append([WORDS[idx][1] - 0.2 if CUTS else 0.0, idx, fn])
    _i = idx + 1
for j in range(len(CUTS)):
    CUTS[j].append(CUTS[j + 1][0] if j + 1 < len(CUTS) else DURATION)


def frame(t):
    surf = skia.Surface(W, H); c = surf.getCanvas()
    j = max(i for i, cu in enumerate(CUTS) if cu[0] <= t)
    t0, idx, fn, t1 = CUTS[j]
    sc = Sc(idx); sc.t0 = t0 + 0.05
    u = cl((t - t0) / max(1.0, t1 - t0))
    c.save()
    z = 1.0 + 0.045 * eio(u)                                       # slow camera push-in per scene
    c.translate(W / 2 + 10 * math.sin(t * 0.3), H / 2); c.scale(z, z); c.translate(-W / 2, -H / 2)
    fn(c, t, sc)
    c.restore()
    if t - t0 < 0.25 and j > 0:
        c.drawRect(skia.Rect.MakeXYWH(0, 0, W, H), P(BLACK, 0.85 * (1 - (t - t0) / 0.25)))
    grain(c); brand(c)
    return surf.makeImageSnapshot()


def main(argv):
    mode = argv[1]
    if mode == 'list':
        for t0, idx, fn, t1 in CUTS: print('%7.2f %7.2f  %-12s %s' % (t0, t1, fn.__name__, WORDS[idx][0]))
        return
    if mode == 'nframes': print(int(DURATION * FPS)); return
    if mode == 'still':
        from PIL import Image
        os.makedirs(os.path.join(HERE, 'stills'), exist_ok=True); ims = []
        for v in argv[2:]:
            frame(float(v)).save(os.path.join(HERE, 'stills', '_s.png'), skia.kPNG)
            ims.append(Image.open(os.path.join(HERE, 'stills', '_s.png')).convert('RGB').resize((480, 270)))
        cols = 4; sh = Image.new('RGB', (480 * cols, 270 * ((len(ims) + cols - 1) // cols)))
        for i, im in enumerate(ims): sh.paste(im, ((i % cols) * 480, (i // cols) * 270))
        sh.save(os.path.join(HERE, 'stills', 'sheet.png')); return
    f0, f1, out = int(argv[2]), int(argv[3]), argv[4]
    cmd = ['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-',
           '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18',
           '-threads', '1', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', out + '.tmp.mp4']
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE); st = time.time()
    for f in range(f0, f1):
        p.stdin.write(frame(f / FPS).toarray().tobytes())
        if (f - f0) % 300 == 0: print('frame %d/%d %.0fs' % (f - f0, f1 - f0, time.time() - st), flush=True)
    p.stdin.close(); p.wait()
    if p.returncode == 0: os.replace(out + '.tmp.mp4', out)
    print('done', out, time.time() - st, flush=True)


if __name__ == '__main__':
    main(sys.argv)
