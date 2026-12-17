"""Chik Hindi reel: voice + code-made SFX, soft hit on every cut, no music."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np
import audiokit as A
import render_chik as R
from render_chik import T, END, DURATION
A.set_duration(DURATION); N = A.N
def mixin(out, s, t, g=1.0):
    if s.ndim == 1: s = np.stack([s, s], 1)
    i = A.sec(max(0, t)); n = min(len(s), len(out) - i)
    if n > 0: out[i:i + n] += s[:n] * g
fx = np.zeros((N, 2)); mus = np.zeros((N, 2))
for a, b, fn in R.CUTS:
    if a > 0.05: mixin(fx, A.kick(), a, 0.2); mixin(fx, A.whoosh(0.35), a - 0.12, 0.1)
mixin(fx, A.thump(), T('1983'), 0.25); mixin(fx, A.bubbles(2.5), 0.3, 0.12); mixin(fx, A.bubbles(2.0), T('लोग'), 0.12)
mixin(fx, A.shimmer(1.2), T('शैम्पू'), 0.12)
mixin(fx, A.pop(800, 400), T('पंद्रह'), 0.18)
mixin(fx, A.thump(), T('चालीस'), 0.3)
mixin(fx, A.ding(1568), T('क्यों'), 0.1)
for k in range(5): mixin(fx, A.bubbles(0.3), T('शैम्पू', 2) + 0.6 + k * 0.15, 0.06)
mixin(fx, A.ding(2093), T('पचास'), 0.14); mixin(fx, A.thump(), T('पचास'), 0.3)
mixin(fx, A.pop(900, 450), T('चिक') - 0.1, 0.22)
mixin(fx, A.click(), T('चाल'), 0.2); mixin(fx, A.thump(), T('चाल') + 0.45, 0.25)
for k in range(5): mixin(fx, A.pop(700 + 40 * k, 350), T('पाँच') + k * 0.18, 0.14)
mixin(fx, A.thump(), T('फ्री'), 0.35); mixin(fx, A.ding(1760), T('फ्री') + 0.05, 0.12)
for k in range(6): mixin(fx, A.whoosh(0.25), T('अब') + k * 0.4, 0.06)
mixin(fx, A.chatter(2.0), T('दुकानदार'), 0.05)
for k in range(12): mixin(fx, A.tick(2400 + 30 * k), T('करीब') + k * 0.1, 0.05)
mixin(fx, A.boom(1.4, 80, 30), T('दस'), 0.25)
mixin(fx, A.womp(), T('छोटे', 2), 0.12)
mixin(fx, A.shimmer(1.2), T('साइज़'), 0.14); mixin(fx, A.thump(), T('साइज़'), 0.25)
mixin(fx, A.chatter(2.0), T('ग्राहक'), 0.05)
print(A.mixdown(os.path.join(HERE, 'work'), mus, fx, os.path.join(HERE, 'work', 'vo.wav'), music_lufs=None))
