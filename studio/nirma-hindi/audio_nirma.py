"""Nirma Hindi reel: voice + code-made SFX (TV static, cart, crowd), no music."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np
import audiokit as A
import render_nirma as R
from render_nirma import T, DURATION
A.set_duration(DURATION); N = A.N
def mixin(out, s, t, g=1.0):
    if s.ndim == 1: s = np.stack([s, s], 1)
    i = A.sec(max(0, t)); n = min(len(s), len(out) - i)
    if n > 0: out[i:i + n] += s[:n] * g
rng = np.random.default_rng(4)
def hiss(d): return A.hp(rng.standard_normal(A.sec(d)), 1500) * np.linspace(1, 0, A.sec(d)) ** 1.5
fx = np.zeros((N, 2)); mus = np.zeros((N, 2))
for i, (a, b, fn) in enumerate(R.CUTS):
    if a > 0.05:
        mixin(fx, A.kick(), a, 0.18)
        if i % 2 == 0: mixin(fx, hiss(0.3), a, 0.05)
        else: mixin(fx, A.whoosh(0.3), a - 0.1, 0.1)
mixin(fx, A.ding(1318), 0.2, 0.08)                       # shop bell
mixin(fx, A.pop(800, 400), T('भैया') - 0.1, 0.16); mixin(fx, A.thump(), T('खत्म'), 0.3)
mixin(fx, A.boom(1.2, 80, 30), T('जानबूझकर'), 0.22)
mixin(fx, A.thump(), T('1969'), 0.25); mixin(fx, A.bubbles(2.0), T('वाशिंग'), 0.08)
for k in range(8): mixin(fx, A.tick(1900), T('साइकिल') + k * 0.25, 0.04)
mixin(fx, A.ding(1760), T('साइकिल') + 0.6, 0.1)
mixin(fx, A.pop(700, 350), T('साढ़े') - 0.1, 0.18); mixin(fx, A.thump(), T('तेरह'), 0.28)
mixin(fx, A.shimmer(1.0), T('लोगों'), 0.1)
for k in range(14): mixin(fx, A.tick(2600 + 20 * k), T('दुकानदार', 2) + k * 0.33, 0.04)
mixin(fx, A.click(), T('चाल') - 0.2, 0.2); mixin(fx, hiss(0.5), T('चाल') - 0.2, 0.06)
mixin(fx, A.ding(1568), T('टीवी'), 0.1)
mixin(fx, A.whoosh(0.6), T('वापस'), 0.14); mixin(fx, A.thump(), T('नब्बे'), 0.28)
mixin(fx, A.chatter(2.5), T('लोग', 2), 0.05); mixin(fx, A.womp(), T('खाली'), 0.12)
for k in range(10): mixin(fx, A.click(), T('करीब') + k * 0.16, 0.08)
mixin(fx, A.chatter(2.5), T('फिर'), 0.06); mixin(fx, A.pop(900, 450), T('माल', 3) - 0.1, 0.18)
mixin(fx, A.boom(1.2, 70, 30), T('नहीं'), 0.2); mixin(fx, A.shimmer(1.2), T('रखता'), 0.1)
print(A.mixdown(os.path.join(HERE, 'work'), mus, fx, os.path.join(HERE, 'work', 'vo.wav'), music_lufs=None))
