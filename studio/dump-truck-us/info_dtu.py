"""BUSINESS IDEA N° 06 (US/dollars) — Car vs dump truck: the real math. PAPER v2 look (colour per beat, icons, animated graphs), Liam voice."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, '/home/claude/studio'); sys.path.insert(0, HERE)
from dt_icons import *

ASSETS = {}
RED = (232, 70, 60); GOLD = (255, 214, 64); DCAP = (40, 20, 60); WH = (250, 246, 236)
B_RED = (120, 22, 36); B_YEL = (255, 204, 60); B_TEAL = (10, 70, 76); B_NAVY = (18, 32, 84); B_ORG = (224, 100, 34); B_PUR = (88, 40, 146)


def ic(fn, x, y, at, rot=0, s=240): return (fn, x, y, s, s, rot, at)


def scenes(S):
    P, D, H = S.PAPER, S.DARK, S.HERO
    return [
        dict(at=0.0, bg=P, words=[('A $50,000 CAR', 540, 540, 110, CREAM, 0.0), ('OR A USED', 540, 670, 96, CREAM, 0.0), ('DUMP TRUCK?', 540, 830, 150, H, 0.0)],
             props=[ic(I_car(), 290, 1110, 0.0, -4, 300), ic(I_truck(), 790, 1110, 0.0, 3, 300)],
             labels=[('EATS MONEY', 290, 1310, 56, -3, 'eats', RED, WH), ('MAKES MONEY', 790, 1310, 56, 2, 'other', GOLD)], shake='eats'),
        dict(at='a car starts', bg=B_RED, words=[('A CAR LOSES', 540, 540, 120, CREAM, None), ('VALUE.', 540, 670, 130, H, 'value')],
             anim=[(G_car_value, 540, 980, 'value')],
             labels=[('GAS', 270, 1310, 64, -4, 'gas', GOLD), ('INSURANCE', 540, 1350, 60, 2, 'insurance', WH), ('REPAIRS', 810, 1310, 60, -2, 'repairs', RED, WH)]),
        dict(at='now the dump', bg=B_YEL, words=[('THE DUMP TRUCK', 540, 540, 110, INK, None), ('MATH.', 540, 680, 150, RED, 'math')],
             props=[ic(I_truck(), 540, 1010, 'math', -3, 440)],
             labels=[('STEP 1: BUY USED', 540, 1260, 70, -2, 'step', INK, CREAM), ('~$60,000', 540, 1380, 76, 2, '60', RED, WH)]),
        dict(at='step two', bg=PAPER_C, words=[('STEP 2:', 540, 540, 100, INK, None), ('PUT IT TO WORK.', 540, 670, 120, RED, 'work')],
             props=[ic(I_mine(), 270, 960, 'construction', -4), ic(I_truck(), 540, 1010, 'road', 3), ic(I_clock(''), 810, 960, 'hour', -3)],
             labels=[('CONSTRUCTION', 270, 1120, 46, -2, 'construction', GOLD), ('ROAD CREWS', 540, 1170, 48, 2, 'road', WH), ('LANDSCAPERS', 810, 1120, 46, -2, 'landscapers', GOLD),
                     ('PAID BY THE HOUR', 540, 1340, 70, -2, 'pay', RED, WH)]),
        dict(at='now the numbers', bg=D, words=[('THE NUMBERS.', 540, 540, 130, H, None)],
             anim=[(lambda u: G_revenue_us(u, (1.2, 2.9, 3.8, 4.9)), 540, 1020, 'numbers')]),
        dict(at='now the real', bg=PAPER_C, words=[('THE REAL COSTS.', 540, 500, 110, INK, None), ('TWIST: DRIVE IT YOURSELF', 540, 610, 64, RED, 'drive')],
             anim=[(lambda u: G_waterfall_us(u, (1.2, 3.4, 5.3, 7.5, 9.8, 12.1), 17.4, 20.8), 540, 1090, 'real')], shake='keeping'),
        dict(at='and only', bg=B_NAVY, words=[('ONLY IF THE', 540, 520, 100, CREAM, None), ('WORK KEEPS COMING.', 540, 640, 100, H, 'coming')],
             props=[ic(I_rain(), 270, 920, 'winter', -4), ic(I_stop(), 540, 950, 'jobs', 3), ic(I_hourglass(), 810, 920, 'contractor', -3)],
             labels=[('WINTER', 270, 1080, 48, -2, 'winter', WH), ('JOBS DRY UP', 540, 1120, 42, 2, 'jobs', RED, WH), ('LATE PAYMENT', 810, 1080, 46, -2, 'contractor', GOLD)],
             shake='cost'),
        dict(at='so line', bg=B_ORG, words=[('LINE UP THE', 540, 560, 120, CREAM, None), ('WORK FIRST.', 540, 700, 130, (255, 240, 200), 'work')],
             props=[ic(I_contract(), 540, 1080, 'work', -4, 340)], shake='before'),
        dict(at='lesson', bg=B_TEAL, words=[('THE LESSON.', 540, 540, 130, H, None)],
             anim=[(lambda u: G_inout(u, 2.2), 540, 980, 'asset')]),
        dict(at='next time', bg=B_YEL, words=[('WILL IT', 540, 540, 110, INK, None), ('EARN?', 540, 690, 170, (34, 110, 68), 'earn'), ('OR EAT?', 540, 880, 170, RED, 'eat')],
             props=[ic(I_truck(), 300, 1210, 'earn', -4, 300), ic(I_car(), 780, 1210, 'eat', 3, 300)], shake='eat'),
        dict(at='follow', bg=PAPER_C, words=[('THE REAL MATH', 540, 580, 110, INK, None), ('BEHIND EVERY BUSINESS.', 540, 700, 80, RED, None)],
             props=[ic(I_truck(), 540, 920, None, -3, 300)], cap=(1140, 50, DCAP, None)),
    ]


class Story2(Story):
    def frame(self, t):
        if t < 0.1: t = self.cover_at(self)   # frame 1 = title cover
        return super().frame(t)

    def scene(self, c, t, i):
        super().scene(c, t, i)
        t0 = self.starts[i]
        for (gen, x, y, at) in self.SC[i].get('anim', []):
            ta = self.res(at, t0)
            if t >= ta: c.save(); c.translate(x, y); gen(t - ta)(c); c.restore()


S = Story2(HERE, 'BUSINESS IDEA', 'N° 06', scenes, ASSETS, cover_at=lambda S: S.ph('other') + 0.8)
SCENES, DUR, END, ph = S.SCENES, S.DUR, S.END, S.ph
if __name__ == '__main__': S.run()
