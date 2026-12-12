"""MIND TRICKS N° 10 — Customers only pay for 3 things. PAPER look v2: a new paper colour per beat, photo stickers, drawn icons, animated graphs."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, '/home/claude/studio'); sys.path.insert(0, HERE)
from icons_tt import *

ASSETS = {'rider': ('rider.bin',), 'burger': ('burger.bin',), 'boxes': ('boxes.bin',), 'crowd': ('crowd.bin',), 'vegas': ('vegas.bin',), 'dine': ('dine.bin',), 'coffee': ('coffee.bin',)}
RED = (232, 70, 60); GOLD = (255, 214, 64); DCAP = (40, 20, 60)
B_RED = (120, 22, 36); B_YEL = (255, 204, 60); B_TEAL = (10, 70, 76); B_NAVY = (18, 32, 84); B_ORG = (224, 100, 34)


def ic(fn, x, y, at, rot=0, s=230): return (fn, x, y, s, s, rot, at)


def scenes(S):
    P, D, H = S.PAPER, S.DARK, S.HERO
    return [
        dict(at=0.0, bg=P, words=[('CUSTOMERS ONLY', 540, 560, 104, CREAM, 0.0), ('PAY FOR', 540, 690, 104, CREAM, 0.0), ('3 THINGS.', 540, 880, 190, H, 0.0)],
             props=[ic(I_pill(), 270, 1210, 'three things', -6), ic(I_clock(''), 540, 1190, 'nothing', 3), ic(I_heart(), 810, 1210, 'else', -3)], shake='nothing else'),
        dict(at='number one', bg=B_RED, words=[('1. MAKE PAIN', 540, 560, 120, CREAM, None), ('GO AWAY.', 540, 690, 120, H, 'go away')],
             props=[ic(I_tooth(), 300, 880, 'toothache', -5, 240), ic(I_back(), 780, 880, 'a back', 4, 240), ic(I_doc('TAX'), 300, 1240, 'tax notice', 3, 240), ic(I_grade(), 780, 1240, 'kid failing', -4, 240)],
             labels=[('TOOTHACHE', 300, 1050, 50, -3, 'toothache', GOLD), ('BACK PAIN', 780, 1050, 50, 3, 'a back', (250, 246, 236)),
                     ('TAX NOTICE', 300, 1410, 50, 2, 'tax notice', RED, (255, 250, 240)), ('FAILING MATH', 780, 1410, 50, -2, 'kid failing', GOLD)], shake='toothache'),
        dict(at='bigger pain', bg=B_YEL, words=[('BIGGER PAIN =', 540, 560, 120, INK, None), ('BIGGER BILL.', 540, 700, 150, RED, 'bigger bill')],
             anim=[(G_pain_price, 540, 1110, None)], shake='bigger bill'),
        dict(at='number two', bg=PAPER_C, words=[('2. COMFORT', 540, 560, 140, INK, None)],
             photos=[('rider', 320, 880, 500, -4, 'groceries'), ('burger', 760, 1130, 440, 4, 'dinner'), ('boxes', 330, 1270, 380, -2, 'everything')],
             props=[ic(I_clock(), 790, 820, 'minutes', 4, 250)]),
        dict(at="people aren't", bg=B_TEAL, words=[("NOT PAYING TO", 540, 560, 100, CREAM, None), ('SKIP THE WORK.', 540, 690, 110, CREAM, 'skip the work'),
                                                    ('PAYING TO SKIP', 540, 880, 100, CREAM, "they're paying"), ('THE THINKING.', 540, 1020, 150, H, 'thinking')],
             props=[ic(I_bulb(), 540, 1280, 'thinking', -4, 260)], shake='thinking'),
        dict(at='number three', bg=P, words=[('3. A FEELING', 540, 560, 140, H, 'a feeling')],
             photos=[('crowd', 540, 850, 700, -3, 'a feeling')],
             props=[ic(I_heart(), 250, 1250, 'respect', -5), ic(I_crown(), 540, 1280, 'status', 3), ic(I_camera(), 830, 1250, 'a memory', -3)],
             labels=[('RESPECT', 250, 1410, 50, -3, 'respect', GOLD), ('STATUS', 540, 1440, 50, 2, 'status', (250, 246, 236)), ('MEMORIES', 830, 1410, 50, -2, 'a memory', RED, (255, 250, 240))]),
        dict(at="that's why", bg=PAPER_C, words=[('SAME GUY.', 540, 560, 150, INK, None)],
             anim=[(G_cents_vs_wedding, 540, 1080, '50 cents')], photos=[('dine', 820, 760, 300, 6, 'wedding')], shake='without blinking'),
        dict(at='so look', bg=B_NAVY, words=[('WHICH ONE', 540, 560, 130, CREAM, None), ('ARE YOU SELLING?', 540, 700, 110, H, 'selling')],
             props=[ic(I_pill(), 250, 1010, 'killing', -5), ic(I_clock(''), 540, 1050, 'saving time', 3), ic(I_heart(), 830, 1010, 'giving someone', -3)],
             labels=[('KILL A PAIN', 250, 1230, 52, -3, 'killing', GOLD), ('SAVE TIME', 540, 1270, 52, 2, 'saving time', (250, 246, 236)), ('A FEELING', 830, 1230, 52, -2, 'giving someone', RED, (255, 250, 240))]),
        dict(at="you don't have", bg=B_ORG, words=[("THAT'S NOT A BUSINESS.", 540, 600, 92, CREAM, None), ("IT'S A", 540, 760, 120, CREAM, 'you have'), ('HOBBY.', 540, 950, 220, (255, 240, 200), 'hobby')],
             props=[ic(I_palette(), 540, 1250, 'hobby', -5, 280)], shake='hobby'),
        dict(at='fix that', bg=PAPER_C, words=[('FIX THAT FIRST.', 540, 600, 130, INK, None)],
             props=[ic(I_pill(), 290, 860, None, -5, 200), ic(I_clock(''), 540, 880, None, 3, 200), ic(I_heart(), 790, 860, None, -3, 200)],
             cap=(1140, 50, DCAP, None)),
    ]


class Story2(Story):
    def frame(self, t):
        if t < 0.1: t = self.cover_at(self)   # frame 1 = title cover (no separate thumbnail needed)
        return super().frame(t)

    def scene(self, c, t, i):
        super().scene(c, t, i)
        t0 = self.starts[i]
        for (gen, x, y, at) in self.SC[i].get('anim', []):
            ta = self.res(at, t0)
            if t >= ta: c.save(); c.translate(x, y); gen(t - ta)(c); c.restore()


S = Story2(HERE, 'MIND TRICKS', 'N° 10', scenes, ASSETS, cover_at=lambda S: S.ph('else') + 0.5)
SCENES, DUR, END, ph = S.SCENES, S.DUR, S.END, S.ph
if __name__ == '__main__': S.run()
