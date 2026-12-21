"""Micromax 10-min Hinglish documentary for OopsMyBusiness (16:9).
Scenes are anchored to spoken words (work/align.json from whisper + DP alignment to the script)."""
import sys, os, math, json, time, subprocess, re
import numpy as np
import skia
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from doc_kit import *

WORDS = json.load(open(os.path.join(HERE, 'work', 'align.json')))       # [[token, start, end], ...]
DURATION = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', os.path.join(HERE, 'work', 'vo.wav')], capture_output=True, text=True).stdout) + 1.2
PUNCT = '.,।?!"…:;\'’‘“”-'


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


# ====================================================================== PART 1
@scene('2014')
def s_open(c, t, s):                                        # cold open: the race, then Q4 2014 share
    if t < s.w('research') - 0.2:
        im = clip('4401', t); backdrop(c, im, t, dark=0.45, sat=0.5)
        date_heading(c, '2014', pr(t, 0.0, 0.4))
        text(c, 'INDIA · PHONE MARKET', 70, 160, 'b', 22, GREY, align='l', track=4, a=eo(pr(t, 0.2, 0.4)))
        tp = s.w('पीछे') - 0.3
        sam = 0.78 * eio(pr(t, 0.0, 5.0))
        mic = 0.55 * eio(pr(t, 0.3, 5.0)) + 0.31 * eio(pr(t, tp, 1.2))
        for i, (nm, v, col) in enumerate((('SAMSUNG', sam, WHITE), ('MICROMAX', mic, GREEN))):
            y = 470 + i * 170
            text(c, nm, 200, y + 14, 'xb', 44, col, align='l')
            c.drawPath(rrect(560, y - 30, 1160, 60, 30), P((255, 255, 255), 0.08))
            c.drawPath(rrect(560, y - 30, max(60, 1160 * v), 60, 30), P(col))
        if t > tp + 0.6:
            chip(c, 'EK INDIAN COMPANY NE SAMSUNG KO PEECHE CHHODA', W / 2, 900, pr(t, tp + 0.6, 0.5), YEL, INK, 30)
        return
    backdrop(c, clip('49878', t - s.t0), t, dark=0.55)
    date_heading(c, 'Q4 2014', pr(t, s.t0, 0.5))
    chip(c, 'SOURCE: CANALYS', 70, 160, pr(t, s.t0 + 0.4, 0.4), WHITE, INK, 18, 'b', align='l', pad=14, track=2)
    ta = s.w('quarter') - 0.2
    k1 = pr(t, ta, 0.6); k2 = pr(t, ta + 0.4, 0.6)
    big_number(c, '%d%%' % round(22 * eio(pr(t, ta, s.w('बाईस') - ta))), 640, 600, k1, GREEN, 190, 'MICROMAX')
    big_number(c, '%d%%' % round(20 * eio(pr(t, ta + 0.4, s.w('बीस') - ta - 0.4))), 1280, 600, k2, WHITE, 190, 'SAMSUNG', GREY)
    text(c, 'INDIA SMARTPHONE MARKET SHARE', W / 2, 860, 'b', 22, GREY, a=eo(pr(t, s.t0 + 0.6, 0.6)), track=5)


@scene('साल')
def s_money(c, t, s):
    backdrop(c, clip('47012', t - s.t0), t)
    k = pr(t, s.w('दस') - 0.2, 1.2)
    big_number(c, '₹%s CR+' % f'{int(10000 * eio(k)):,}', W / 2, 470, pr(t, s.t0, 0.4), GREEN, 140, 'REVENUE · FY 2015')
    kv = pr(t, s.w('इक्कीस') - 0.2, 0.6)
    chip(c, 'VALUATION  ~₹21,000 CR  (2015)', W / 2, 760, kv, WHITE, INK, 34)


@scene('फिर')
def s_changed(c, t, s):
    black_slide(c, 'PHIR KUCH BADAL GAYA.', t, s.t0)


@scene('सिर्फ़')
def s_ratio(c, t, s):
    backdrop(c, clip('9607', t - s.t0), t, dark=0.7)
    k = pr(t, s.t0, 0.5)
    text(c, '16%', 640, 560, 'xb', 150, GREEN, a=eo(k), glow=GREEN)
    arrow_line(c, 800, 1110, 515, pr(t, s.t0 + 0.4, 0.8))
    text(c, '1%', 1290, 560, 'xb', 150, RED, a=eo(pr(t, s.w('एक') - 0.2, 0.5)), glow=RED)
    c.drawLine(760, 640, lerp(760, 1160, eo(pr(t, s.t0 + 0.9, 0.6))), 640, S(DIM, 2))
    text(c, '4 SAAL', W / 2, 690, 'b', 24, WHITE, a=eo(pr(t, s.t0 + 1.1, 0.5)), track=5)
    delta_tag(c, 'VALUE −93%', W / 2, 820, pr(t, s.w('तिरानवे') - 0.2, 0.4))


@scene('आज')
def s_teaser(c, t, s):
    im = clip('14785', t - s.t0)
    backdrop(c, im, t)
    card_image(c, im, 460, 170, 1000, 560, pr(t, s.t0, 0.6), t - s.t0, label='AAJ: MICROMAX SE JUDI FACTORY')
    kc = pr(t, s.w('chinese') - 0.1, 0.4)
    for i, b in enumerate(('OPPO', 'VIVO', 'LENOVO')):
        chip(c, b, 700 + i * 260, 900, pr(t, s.w('chinese') + i * 0.18, 0.4), WHITE, INK, 30)


@scene('तो')
def s_question(c, t, s):
    backdrop(c, clip('3874', t - s.t0), t, dark=0.55, sat=0.6)
    k = pr(t, s.t0, 0.6)
    text(c, 'SAMSUNG KO HARANE WALI COMPANY', W / 2, 470, 'xb', 64, WHITE, a=eo(k))
    text(c, 'APNE HI GHAR MEIN KAISE HAARI?', W / 2, 560, 'xb', 64, YEL, a=eo(pr(t, s.t0 + 0.5, 0.6)), glow=YEL)


@scene('micromax', 1)
def s_origin(c, t, s):
    im = clip('23116', t - s.t0)
    backdrop(c, im, t)
    date_heading(c, '2000', pr(t, s.w('2000') - 0.2, 0.5))
    card_image(c, im, 300, 200, 820, 470, pr(t, s.t0, 0.6), t - s.t0, label='MICROMAX INFORMATICS', sub='EK CHHOTI IT COMPANY')
    chip(c, 'AIRTEL · PAYPHONE TERMINALS', 1440, 360, pr(t, s.w('airtel') - 0.1, 0.4), WHITE, INK, 26)
    k = pr(t, s.w('2007') - 0.2, 0.6)
    big_number(c, '2,50,000', 1440, 560, k, GREEN, 96)
    text(c, 'DEVICES / SAAL · 2007', 1440, 630, 'b', 22, WHITE, a=eo(k), track=3)


@scene('फिर')
def s_village(c, t, s):
    dark_bg(c, t)
    india_map(c, 560, 560, 26, pr(t, s.t0, 1.2), t, pin=(88.0, 23.5), pin_k=pr(t, s.w('bengal') - 0.2, 0.5), pin_label='WEST BENGAL')
    im = clip('32466', t - s.t0)
    kc = pr(t, s.w('बिजली') - 0.2, 0.6)
    card_image(c, im, 1000, 230, 760, 430, kc, t - s.t0, label='GAON · BIJLI NAHI')
    steps = [('TRUCK KI BATTERY', 'truck'), ('RAAT: DOOSRE GAON MEIN CHARGE', 'हर'), ('SUBAH: WAPAS PCO PAR', 'सुबह')]
    for i, (lab, tok) in enumerate(steps):
        chip(c, '%d  %s' % (i + 1, lab), 1000, 800 + i * 70, pr(t, s.w(tok) - 0.1, 0.4), WHITE if i else YEL, INK, 24, align='l')


@scene('यहीं')
def s_idea(c, t, s):
    dark_bg(c, t, (30, 90, 60))
    date_heading(c, '2008', pr(t, s.w('2008') - 0.2, 0.5))
    k = pr(t, s.t0, 0.6)
    x, y, w, h = 610, 360, 620, 240                       # battery icon filling to "30 din"
    e = eo(k)
    c.drawPath(rrect(x, y, w, h, 30), S(WHITE, 10, e)); c.drawPath(rrect(x + w + 10, y + 80, 30, 80, 8), P(WHITE, e))
    fill = eio(pr(t, s.t0 + 0.6, 3.0))
    c.drawPath(rrect(x + 22, y + 22, (w - 44) * fill, h - 44, 16), P(GREEN, e))
    text(c, '%d DIN' % max(1, round(30 * fill)), x + w / 2, y + h / 2 + 30, 'xb', 90, INK if fill > 0.55 else WHITE, a=e)
    chip(c, 'MICROMAX X1i · 30 DIN KI BATTERY', W / 2, 720, pr(t, s.w('x1i') - 0.1, 0.4), WHITE, INK, 30)
    text(c, 'GAON · CHHOTE SHEHAR · HIT', W / 2, 820, 'b', 24, GREY, a=eo(pr(t, s.w('hit') - 0.3, 0.5)), track=5)


@scene('उस')
def s_nokia(c, t, s):
    dark_bg(c, t)
    k = pr(t, s.t0, 0.5)
    for i, (nm, sub, col, tok) in enumerate((('NOKIA', 'DUNIYA KE LIYE', GREY, 'nokia'), ('MICROMAX', 'INDIA KE LIYE', YEL, 'उल्टा'))):
        kk = pr(t, s.w(tok) - 0.1, 0.5); x = 560 + i * 800
        text(c, nm, x, 330, 'xb', 80, col, a=eo(kk))
        text(c, sub, x, 390, 'b', 24, WHITE, a=eo(kk), track=4)
    feats = [('LAMBI BATTERY', 'लंबी'), ('DUAL SIM', 'dual'), ('QWERTY KEYPAD', 'qwerty'), ('KAM PRICE', 'कम')]
    for i, (f, tok) in enumerate(feats):
        kf = pr(t, s.w(tok) - 0.1, 0.4)
        if kf <= 0: continue
        y = 520 + i * 95; e = eo(kf)
        c.drawCircle(1100, y - 12, 22 * e, P(GREEN))
        pth = skia.Path(); pth.moveTo(1089, y - 12); pth.lineTo(1097, y - 3); pth.lineTo(1112, y - 22)
        c.drawPath(pth, S(INK, 5, e))
        text(c, f, 1145, y, 'b', 36, WHITE, a=e, align='l')


@scene('factory')
def s_model(c, t, s):
    im = clip('14631', t - s.t0)
    backdrop(c, im, t)
    nodes = [('CHINA KI FACTORY', 'china'), ('MICROMAX KA NAAM + SPECS', 'design'), ('INDIA KI DUKAANEIN', 'दुकानदारों')]
    xs = [330, 960, 1590]
    ws = [tw(lab, 'xb', 30, 1.0) + 44 for lab, _ in nodes]
    for i, (lab, tok) in enumerate(nodes):
        kk = pr(t, s.w(tok) - 0.2, 0.5)
        chip(c, lab, xs[i], 430, kk, YEL if i == 1 else WHITE, INK, 30)
        if i and kk > 0:
            arrow_line(c, xs[i - 1] + ws[i - 1] / 2 + 18, xs[i] - ws[i] / 2 - 18, 430, pr(t, s.w(tok) - 0.1, 0.6))
    kf = pr(t, s.w('feature') - 0.2, 0.5)
    chip(c, 'NAYA FEATURE  →  KUCH HAFTON MEIN SASTA VERSION', W / 2, 620, kf, INK, WHITE, 28)
    chip(c, 'YAAD RAKHNA', W / 2, 760, pr(t, s.w('याद') - 0.1, 0.4), HL, INK, 34)


@scene('2013')
def s_jackman(c, t, s):
    im = clip('41161', t - s.t0)
    backdrop(c, im, t, dark=0.5)
    date_heading(c, '2013', pr(t, s.t0, 0.5))
    card_image(c, im, 360, 230, 760, 430, pr(t, s.t0 + 0.2, 0.6), t - s.t0, label='HOLLYWOOD STAR · BRAND AMBASSADOR')
    k = pr(t, s.w('hugh') - 0.2, 0.5)
    text(c, 'HUGH', 1460, 420, 'xb', 96, WHITE, a=eo(k))
    text(c, 'JACKMAN', 1460, 520, 'xb', 96, YEL, a=eo(k), glow=YEL)
    chip(c, 'CANVAS TURBO AD', 1460, 610, pr(t, s.w('hugh') + 0.4, 0.4), WHITE, INK, 24)
    text(c, '"HUM SIRF SASTE PHONE WALE NAHI HAIN"', W / 2, 900, 'b', 30, WHITE, a=eo(pr(t, s.w('message') - 0.1, 0.5)), track=2)


@scene('2014')
def s_2014(c, t, s):
    dark_bg(c, t)
    text(c, '2014', W / 2, 260, 'xb', 110, WHITE, a=eo(pr(t, s.t0, 0.5)))
    c.drawLine(260, 560, lerp(260, 1660, eo(pr(t, s.t0 + 0.3, 1.0))), 560, S(DIM, 3))
    evs = [('RUSSIA', 'PHONES BECHNE LAGE', 'russia'), ('YU + CYANOGEN', 'ONLINE BRAND', 'yu'), ('ONEPLUS', 'COURT NE INDIA MEIN ROKA', 'oneplus'), ('Q4 · #1', 'CANALYS DATA', 'quarter')]
    for i, (a_, b_, tok) in enumerate(evs):
        kk = pr(t, s.w(tok) - 0.15, 0.5); x = 360 + i * 400
        if kk <= 0: continue
        c.drawCircle(x, 560, 12 * eo(kk), P(YEL if i == 3 else WHITE))
        chip(c, a_, x, 470, kk, YEL if i == 3 else WHITE, INK, 26)
        text(c, b_, x, 640, 'b', 18, GREY, a=eo(kk), track=2)


@scene('canalys')
def s_bars14(c, t, s):
    dark_bg(c, t)
    date_heading(c, 'Q4 2014 · SMARTPHONES', pr(t, s.t0, 0.5), sz=44)
    bar_chart(c, [('MICROMAX', 22, GREEN, '22%', s.t0 + 0.3), ('SAMSUNG', 20, WHITE, '20%', s.t0 + 0.6)], 560, 300, 800, 480, pr(t, s.t0, 0.5), t, vmax=26)
    chip(c, 'SAMSUNG: "GfK DATA MEIN HUM AAGE"', W / 2, 960, pr(t, s.w('samsung') - 0.1, 0.4), INK, WHITE, 24)


@scene('financial')
def s_fy15(c, t, s):
    im = clip('23116', t - s.t0 + 4)
    backdrop(c, im, t)
    k = pr(t, s.w('दस') - 0.3, 1.4)
    big_number(c, '₹%s CR' % f'{int(10450 * eio(k)):,}', W / 2, 470, pr(t, s.t0, 0.4), GREEN, 140, 'REVENUE · FY 2015')
    delta_tag(c, '+47%', W / 2 + 470, 360, pr(t, s.w('सैंतालीस') - 0.1, 0.4), GREEN)
    chip(c, 'IPO PLAN: $500 MILLION (REPORT)', W / 2, 760, pr(t, s.w('ipo') - 0.1, 0.4), WHITE, INK, 30)
    text(c, 'SAB KUCH PERFECT... ?', W / 2, 900, 'b', 28, YEL, a=eo(pr(t, s.w('कमज़ोरी') - 0.6, 0.5)), track=3)


# ====================================================================== PART 2
@scene('problem')
def s_problem(c, t, s):
    black_slide(c, 'LEKIN EK PROBLEM THI.', t, s.t0 - 0.2)


@scene('मतलब')
def s_factory2(c, t, s):
    im = clip('47258', t - s.t0)
    backdrop(c, im, t)
    card_image(c, im, 160, 260, 760, 430, pr(t, s.t0, 0.6), t - s.t0, label='CHINA KI FACTORIES')
    arrow_line(c, 960, 1180, 380, pr(t, s.t0 + 0.6, 0.6))
    chip(c, 'MICROMAX', 1360, 380, pr(t, s.t0 + 0.8, 0.4), YEL, INK, 30)
    ko = pr(t, s.w('किसी') - 0.1, 0.5)
    arrow_line(c, 960, 1180, 560, ko)
    chip(c, '? ? ?', 1360, 560, ko, WHITE, INK, 30)
    for i, b in enumerate(('XIAOMI', 'OPPO', 'VIVO')):
        chip(c, b, 1220 + i * 170, 740, pr(t, s.w('chinese') + i * 0.15, 0.4), RED, WHITE, 24)


@scene('2014')
def s_rivals(c, t, s):
    date_heading(c, '2014 – 2016', 1)
    if t < s.w('oppo') - 0.15:
        im = clip('4915', t - s.t0); backdrop(c, im, t); date_heading(c, '2014 – 2016', pr(t, s.t0, 0.5))
        card_image(c, im, 460, 200, 1000, 560, pr(t, s.t0, 0.6), t - s.t0, label='XIAOMI · ONLINE FLASH SALES')
        chip(c, 'KAM PRICE · BEHTAR SPECS', W / 2, 960, pr(t, s.w('specs') - 0.2, 0.4), WHITE, INK, 26)
    elif t < s.w('cricket') - 0.15:
        t1 = s.w('oppo') - 0.15; im = clip('992', t - t1); backdrop(c, im, t); date_heading(c, '2014 – 2016', 1)
        card_image(c, im, 460, 200, 1000, 560, pr(t, t1, 0.5), t - t1, label='OPPO · VIVO: HAR SHEHAR KI DUKAAN')
        chip(c, 'DUKANDAARON KO ACCHA MARGIN', W / 2, 960, pr(t, s.w('margin') - 0.3, 0.4), WHITE, INK, 26)
    else:
        t1 = s.w('cricket') - 0.15; im = clip('9585', t - t1); backdrop(c, im, t); date_heading(c, '2014 – 2016', 1)
        card_image(c, im, 460, 200, 1000, 560, pr(t, t1, 0.5), t - t1, label='CRICKET · BOLLYWOOD')
        chip(c, 'VIVO · IPL TITLE SPONSOR', W / 2, 960, pr(t, s.w('ipl') - 0.2, 0.4), YEL, INK, 30)


@scene('एक')
def s_cnshare(c, t, s):
    dark_bg(c, t, (110, 30, 30))
    text(c, 'CHINESE BRANDS KA HISSA · INDIA', W / 2, 200, 'b', 26, GREY, a=eo(pr(t, s.t0, 0.5)), track=5)
    k = pr(t, s.w('इक्कीस') - 0.2, 2.0)
    x0, x1, y0, y1 = 520, 1400, 780, 360
    c.drawLine(x0, y0 + 20, x1, y0 + 20, S(DIM, 2))
    if k > 0:
        xe = lerp(x0, x1, eio(k)); ye = lerp(y0 - 140, y1, eio(k))
        c.drawLine(x0, y0 - 140, xe, ye, S(RED, 8))
        c.drawCircle(x0, y0 - 140, 12, P(RED))
        chip(c, '21%', x0, y0 - 210, k, WHITE, INK, 30)
        text(c, 'MARCH 2016', x0, y0 + 70, 'b', 20, GREY, track=2)
    kb = pr(t, s.w('इक्यावन') - 0.2, 0.5)
    if kb > 0:
        c.drawCircle(x1, y1, 14, P(RED)); chip(c, '51%', x1, y1 - 70, kb, RED, WHITE, 40)
        text(c, 'MARCH 2017', x1, y0 + 70, 'b', 20, GREY, track=2)
    text(c, 'MICROMAX KE PAAS APNI TECHNOLOGY NAHI THI', W / 2, 960, 'b', 28, WHITE, a=eo(pr(t, s.w('technology') - 0.3, 0.5)), track=2)


@scene('2016')
def s_2016(c, t, s):
    black_slide(c, '2016: DO JHATKE', t, s.t0)


@scene('पहला')
def s_jio(c, t, s):
    im = clip('14669', t - s.t0)
    backdrop(c, im, t)
    date_heading(c, 'SEPTEMBER 2016', pr(t, s.t0, 0.5))
    chip(c, 'JHATKA #1: RELIANCE JIO', 70, 190, pr(t, s.w('jio') - 0.1, 0.4), RED, WHITE, 26, align='l')
    card_image(c, im, 160, 300, 760, 430, pr(t, s.w('free') - 0.2, 0.6), t - s.t0, label='FREE 4G DATA · FREE CALLS')
    kg = pr(t, s.w('चालीस') - 0.2, 1.2)
    if kg > 0:
        text(c, '~40 MODELS', 1440, 330, 'xb', 54, WHITE, a=eo(kg))
        for i in range(40):
            ki = pr(kg, i / 40 * 0.6, 0.3)
            if ki <= 0: continue
            x = 1140 + (i % 8) * 76; y = 390 + (i // 8) * 92
            c.drawPath(rrect(x, y, 52, 78, 8), P(DIM, eo(ki)))
            c.drawPath(rrect(x + 5, y + 8, 42, 52, 4), P((30, 30, 34), eo(ki)))
        k3 = pr(t, s.w('2g') - 0.2, 0.5)
        chip(c, 'ZYADATAR SIRF 2G / 3G', 1440, 900, k3, RED, WHITE, 28)


@scene('गोदाम')
def s_godown(c, t, s):
    if t < s.w('rahul') - 0.2:
        im = clip('21946', t - s.t0); backdrop(c, im, t)
        card_image(c, im, 360, 160, 1200, 640, pr(t, s.t0, 0.6), t - s.t0, label='GODAAM BHARE: 3G STOCK')
        chip(c, 'NAYE PHONE KA PAISA = PURANE PHONE KI BIKRI', W / 2, 960, pr(t, s.w('पैसा') - 0.2, 0.4), WHITE, INK, 26)
    else:
        t1 = s.w('rahul') - 0.2; dark_bg(c, t)
        quote_card(c, ['"We were caught in our own web of 2G and 3G', 'while the rivals were completely on 4G."'], 300, 330, 1320,
                   pr(t, t1, 0.6), t, hl=(0, 7, 31), hl_t0=s.w('जाल') - 0.2, source='RAHUL SHARMA · ECONOMIC TIMES', sz=44)


@scene('दूसरा')
def s_noteban(c, t, s):
    im = clip('15914', t - s.t0)
    backdrop(c, im, t)
    date_heading(c, 'NOVEMBER 2016', pr(t, s.t0, 0.5))
    chip(c, 'JHATKA #2: NOTEBANDI', 70, 190, pr(t, s.w('नोटबंदी') - 0.1, 0.4), RED, WHITE, 26, align='l')
    card_image(c, im, 460, 280, 1000, 560, pr(t, s.t0 + 0.3, 0.6), t - s.t0, label='SASTE PHONE · CASH MEIN BIKTE THE')
    chip(c, 'CASH GAYAB = CUSTOMER GAYAB', W / 2, 990, pr(t, s.w('cash', 2) - 0.1, 0.4), YEL, INK, 28)


@scene('अब')
def s_share(c, t, s):
    dark_bg(c, t, (110, 30, 30))
    bar_chart(c, [('2015', 16.2, GREEN, '16.2%', s.w('सोलह') - 0.3), ('Q1 2017', 2.74, RED, '2.7%', s.w('पौने') - 0.3), ('2018 (IDC)', 1.0, RED, '~1%', s.w('idc') - 0.2)],
              460, 260, 1000, 560, pr(t, s.t0, 0.5), t, title='MICROMAX · MARKET SHARE', vmax=19)
    chip(c, 'RANK #9 · TOP 5 SE BAHAR', 1600, 420, pr(t, s.w('नौवें') - 0.2, 0.4), RED, WHITE, 24)


@scene('revenue')
def s_rev(c, t, s):
    dark_bg(c, t, (110, 30, 30))
    bar_chart(c, [('FY 2015', 10451, YEL, '₹10,451 CR', s.t0 + 0.2), ('FY 2019', 2443, YEL, '₹2,443 CR', s.w('2019') - 0.2)],
              560, 260, 800, 560, pr(t, s.t0, 0.5), t, title='MICROMAX · REVENUE', vmax=12000)
    delta_tag(c, '−77%', 1500, 560, pr(t, s.w('चौथाई') - 0.3, 0.4))


@scene('और')
def s_value(c, t, s):
    im = clip('42649', t - s.t0)
    backdrop(c, im, t, dark=0.7)
    k = pr(t, s.t0, 0.5)
    text(c, '₹21,000 CR', 600, 520, 'xb', 110, GREEN, a=eo(k), glow=GREEN)
    arrow_line(c, 930, 1080, 485, pr(t, s.w('गिरकर') - 0.1, 0.6))
    text(c, '₹1,357 CR', 1340, 520, 'xb', 110, RED, a=eo(pr(t, s.w('तेरह') - 0.2, 0.5)), glow=RED)
    text(c, 'COMPANY VALUE · 2015 → 2019', W / 2, 620, 'b', 24, WHITE, a=eo(k), track=4)
    delta_tag(c, '−93%', W / 2, 720, pr(t, s.w('तेरह') + 0.4, 0.4))
    for i, b in enumerate(('TA ASSOCIATES', 'SANDSTONE')):
        chip(c, b + ' · EXIT', 760 + i * 420, 880, pr(t, s.w('ta') + i * 0.3, 0.4), WHITE, INK, 24)


@scene('2020')
def s_in(c, t, s):
    if t < s.w('प्रोडक्ट') - 0.3:
        im = clip('42096', t - s.t0); backdrop(c, im, t, dark=0.5, sat=0.8)
        date_heading(c, 'NOVEMBER 2020', pr(t, s.t0, 0.5))
        card_image(c, im, 460, 220, 1000, 560, pr(t, s.t0 + 0.2, 0.6), t - s.t0, label='INDIA-CHINA TENSION KE BAAD')
        chip(c, 'NAYA BRAND: "IN" = INDIA', W / 2, 920, pr(t, s.w('मतलब') - 0.4, 0.4), YEL, INK, 30)
        chip(c, 'IN NOTE 1 · ₹10,999', W / 2, 1000, pr(t, s.w('factory') - 0.2, 0.4), WHITE, INK, 24)
    else:
        t1 = s.w('प्रोडक्ट') - 0.3; dark_bg(c, t)
        quote_card(c, ['"Product ka jawaab sirf product', 'se hi diya jaa sakta hai."'], 460, 360, 1000, pr(t, t1, 0.6), t,
                   hl=(0, 1, 7), hl_t0=t1 + 0.5, source='RAHUL SHARMA · IN LAUNCH, 2020', sz=52)


@scene('phone')
def s_trust(c, t, s):
    dark_bg(c, t)
    chip(c, 'IN NOTE 1', 640, 420, pr(t, s.t0, 0.4), WHITE, INK, 40)
    text(c, 'PHONE THEEK · PRICE THEEK', 640, 520, 'b', 22, GREY, a=eo(pr(t, s.t0 + 0.4, 0.5)), track=3)
    for i, b in enumerate(('REDMI', 'REALME')):
        chip(c, b, 1200 + i * 240, 420, pr(t, s.w('redmi') + i * 0.2, 0.4), RED, WHITE, 40)
    text(c, 'SAALON KA TRUST', 1320, 520, 'b', 22, YEL, a=eo(pr(t, s.w('trust') - 0.3, 0.5)), track=3)
    text(c, 'SIRF DESI HONA KAAFI NAHI THA', W / 2, 760, 'xb', 52, WHITE, a=eo(pr(t, s.w('देसी') - 0.3, 0.5)))


@scene('कहानी')
def s_twist(c, t, s):
    black_slide(c, 'LEKIN KAHANI YAHIN KHATAM NAHI HOTI.', t, s.t0)


@scene('2024')
def s_jv(c, t, s):
    if t < s.w('oppo') - 0.3:
        dark_bg(c, t)
        date_heading(c, '2024', pr(t, s.t0, 0.5))
        k = pr(t, s.w('bhagwati') - 0.2, 0.5)
        chip(c, 'BHAGWATI PRODUCTS', 640, 420, k, YEL, INK, 34)
        text(c, '(MICROMAX SE JUDI)', 640, 500, 'b', 20, GREY, a=eo(k), track=3)
        text(c, '+', W / 2, 440, 'xb', 80, WHITE, a=eo(pr(t, s.w('huaqin') - 0.3, 0.4)))
        chip(c, 'HUAQIN (CHINA)', 1280, 420, pr(t, s.w('huaqin') - 0.2, 0.4), RED, WHITE, 34)
        kb = pr(t, s.w('उनचास') - 0.2, 0.9)
        if kb > 0:
            c.drawPath(rrect(560, 640, 800, 60, 30), P((40, 40, 46)))
            c.drawPath(rrect(560, 640, 800 * 0.51, 60, 30), P(YEL)); c.drawRect(skia.Rect.MakeXYWH(560 + 800 * 0.51 - 30, 640, 30, 60), P(YEL))
            c.drawPath(rrect(560 + 800 * 0.51, 640, 800 * 0.49 * eio(kb), 60, 30), P(RED))
            text(c, '51%', 560 + 200, 682, 'xb', 30, INK); text(c, '49%', 560 + 800 * 0.51 + 196, 682, 'xb', 30, WHITE, a=eio(kb))
    else:
        t1 = s.w('oppo') - 0.3; im = clip('14785', t - t1 + 8); backdrop(c, im, t)
        card_image(c, im, 460, 180, 1000, 560, pr(t, t1, 0.6), t - t1, label='AAJ YE FACTORY BANATI HAI')
        for i, b in enumerate(('OPPO', 'VIVO', 'LENOVO')):
            chip(c, b, 700 + i * 260, 920, pr(t, s.w(b.lower()) - 0.1, 0.4), WHITE, INK, 34)


@scene('revenue')
def s_bpl(c, t, s):
    dark_bg(c, t, (30, 90, 60))
    bar_chart(c, [('FY 2024', 620, GREEN, '₹620 CR', s.w('छह') - 0.3), ('FY 2025', 6200, GREEN, '₹6,200 CR', s.w('बासठ') - 0.3), ('2026', 17000, GREEN, '₹17,000 CR+', s.w('सत्रह') - 0.3)],
              460, 260, 1000, 560, pr(t, s.t0, 0.5), t, title='BHAGWATI PRODUCTS · REVENUE', vmax=19000)
    chip(c, '10X', 1600, 520, pr(t, s.w('गुना') - 0.2, 0.4), GREEN, INK, 44)
    chip(c, 'IPO KI PLANNING', 1600, 640, pr(t, s.w('ipo') - 0.2, 0.4), WHITE, INK, 24)
    text(c, 'JO CHINESE BRANDS SE HAARA, AAJ UNHI KE PHONE BANATA HAI', W / 2, 990, 'b', 28, YEL, a=eo(pr(t, s.w('हारी') - 0.4, 0.5)), track=2)


@scene('तो')
def s_lesson(c, t, s):
    dark_bg(c, t)
    yrs = [('2008', '30 DIN BATTERY'), ('2014', '#1 IN INDIA'), ('2016', 'JIO + NOTEBANDI'), ('2020', '"IN" COMEBACK'), ('2025', 'FACTORY FOR OPPO/VIVO')]
    k = pr(t, s.t0, 1.5)
    c.drawLine(240, 300, lerp(240, 1680, eo(k)), 300, S(DIM, 3))
    for i, (y_, l_) in enumerate(yrs):
        kk = pr(t, s.t0 + 0.2 + i * 0.25, 0.4); x = 240 + i * 360
        if kk <= 0: continue
        c.drawCircle(x, 300, 10, P(YEL if i in (1, 4) else WHITE))
        text(c, y_, x, 250, 'xb', 36, WHITE, a=eo(kk)); text(c, l_, x, 360, 'b', 18, GREY, a=eo(kk), track=2)
    ka = pr(t, s.w('समझता') - 0.2, 0.5); kb = pr(t, s.w('technology') - 0.2, 0.5)
    chip(c, 'INDIA KO SAMJHA', 660, 620, ka, GREEN, INK, 36)
    chip(c, 'APNI TECHNOLOGY NAHI', 1260, 620, kb, RED, WHITE, 36)
    text(c, 'SASTA PHONE = JEET  ·  4G + BEHTAR PRODUCT = HAAR', W / 2, 820, 'b', 28, WHITE, a=eo(pr(t, s.w('जब') - 0.2, 0.5)), track=2)


@scene('rahul')
def s_quote2(c, t, s):
    dark_bg(c, t)
    quote_card(c, ['"Product ka jawaab sirf product', 'se diya jaa sakta hai."'], 460, 330, 1000, pr(t, s.t0, 0.6), t,
               hl=(0, 1, 7), hl_t0=s.t0 + 0.6, source='RAHUL SHARMA', sz=52)
    text(c, 'BAS MICROMAX KO YE BAAT THODI DER SE SAMAJH AAYI.', W / 2, 860, 'b', 30, YEL, a=eo(pr(t, s.w('बस') - 0.2, 0.6)), track=2)


@scene('ऐसी')
def s_end(c, t, s):
    dark_bg(c, t, (90, 40, 140))
    text(c, 'OOPS MY BUSINESS', W / 2, 420, 'xb', 90, WHITE, a=eo(pr(t, s.t0, 0.6)), track=6)
    chip(c, 'SUBSCRIBE', W / 2, 540, pr(t, s.w('subscribe') - 0.2, 0.4), RED, WHITE, 34)
    text(c, 'AAPKA PEHLA PHONE KAUNSA THA?', W / 2, 720, 'xb', 54, YEL, a=eo(pr(t, s.w('comment') - 0.2, 0.5)), glow=YEL)


# ---------------------------------------------------------------- resolve anchors (sequential)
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
    fn(c, t, sc)
    if t - t0 < 0.25 and j > 0:                                # quick dip from black on every cut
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
