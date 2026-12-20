"""Bata 999 reel: voice + code SFX (skill step 7: sound only where something enters), no music."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np
import audiokit as A
import render_bata as R
from render_bata import T, DURATION
A.set_duration(DURATION); N = A.N
def mixin(out, s, t, g=1.0):
    if s.ndim == 1: s = np.stack([s, s], 1)
    i = A.sec(max(0, t)); n = min(len(s), len(out) - i)
    if n > 0: out[i:i + n] += s[:n] * g
fx = np.zeros((N, 2)); mus = np.zeros((N, 2))
for a, b, col, fn in R.CUTS:
    if a > 0.05: mixin(fx, A.whoosh(0.3), a - 0.1, 0.14); mixin(fx, A.kick(), a, 0.16)
mixin(fx, A.thump(), 0.13, 0.3); mixin(fx, A.pop(900, 450), 0.4, 0.18)
mixin(fx, A.ding(1568), T('नाइन'), 0.12)
mixin(fx, A.buzz(0.4), T('नहीं'), 0.1); mixin(fx, A.thump(), T('नहीं'), 0.25); mixin(fx, A.pop(800, 400), T('खेल') - 0.2, 0.16)
mixin(fx, A.whoosh(0.4), T('बाटा') - 0.2, 0.12); mixin(fx, A.ding(1318), T('बाटा') + 0.5, 0.1)
for k in range(4): mixin(fx, A.tick(2200), T('लेफ्ट') + k * 0.12, 0.06)
mixin(fx, A.pop(700, 350), T('नौ', 2) - 0.1, 0.16)
mixin(fx, A.boom(1.2, 70, 30), T('हज़ार'), 0.26)
mixin(fx, A.boing(), T('ये', 4), 0.14); mixin(fx, A.thump(), T('चालाक'), 0.2)
mixin(fx, A.click(), T('फ़ील') - 0.1, 0.16); mixin(fx, A.ding(1760), T('सौ', 3), 0.1)
mixin(fx, A.zap(), T('का', 3) - 0.1, 0.12); mixin(fx, A.thump(), T('नौ', 3) - 0.1, 0.28)
mixin(fx, A.click(), T('राउंड') - 0.05, 0.2); mixin(fx, A.ding(2093), T('हज़ार', 2), 0.14)
mixin(fx, A.pop(900, 450), T('भेजो') - 0.1, 0.18); mixin(fx, A.pop(1000, 500), T('तुमने') - 0.1, 0.16); mixin(fx, A.shimmer(1.0), T('कमेंट'), 0.1)
# v2 motion cues: landings, spins, slides
L = 0.6 * 0.364
mixin(fx, A.thump(), T('एक') - 0.1 + L, 0.18); mixin(fx, A.click(), T('एक') - 0.1 + 0.6 * 0.73, 0.08)
mixin(fx, A.thump(), T('ये', 4) - 0.1 + L, 0.3); mixin(fx, A.thump(), T('ये', 4) - 0.1 + 0.6 * 0.73, 0.14)
mixin(fx, A.thump(), T('एक', 2) - 0.1 + 0.15 + L, 0.16)
mixin(fx, A.whoosh(0.6), T('ये', 3) - 0.05, 0.14)
mixin(fx, A.whoosh(0.35), T('टिप') + 0.0, 0.1); mixin(fx, A.whoosh(0.35), T('उस') - 0.1, 0.1)
mixin(fx, A.pop(1200, 600), T('तुमने') + 0.2, 0.12)
print(A.mixdown(os.path.join(HERE, 'work'), mus, fx, os.path.join(HERE, 'work', 'vo.wav'), music_lufs=None))
