"""Bata 999 v3 audio: voice + a few quiet SFX only where something changes (no music)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np
import audiokit as A
import render_v3 as R
from render_bata import T
A.set_duration(R.DURATION); N = A.N
def mixin(out, s, t, g=1.0):
    if s.ndim == 1: s = np.stack([s, s], 1)
    i = A.sec(max(0, t)); n = min(len(s), len(out) - i)
    if n > 0: out[i:i + n] += s[:n] * g
fx = np.zeros((N, 2)); mus = np.zeros((N, 2))
for s0, _, _ in R.CUTS[1:]: mixin(fx, A.whoosh(0.28), s0 - 0.12, 0.07)
mixin(fx, A.thump(), 0.12, 0.18)
mixin(fx, A.click(), T('नाइन') - 0.05, 0.12)
mixin(fx, A.whoosh(0.3), T('बाटा') - 0.2, 0.06); mixin(fx, A.click(), T('बाटा') + 0.1, 0.08)
mixin(fx, A.pop(700, 350), T('नौ', 2) - 0.1, 0.08)
for k in range(4): mixin(fx, A.tick(1800), T('हज़ार') - 0.45 + k * 0.12, 0.05)
mixin(fx, A.boom(1.0, 60, 30), T('हज़ार'), 0.14)
mixin(fx, A.thump(), T('ये', 4), 0.12)
mixin(fx, A.click(), T('का', 3) - 0.1, 0.1); mixin(fx, A.pop(800, 400), T('नौ', 3) - 0.1, 0.1)
for k in range(4): mixin(fx, A.tick(1800), T('हज़ार', 2) - 0.45 + k * 0.12, 0.05)
mixin(fx, A.ding(1760), T('हज़ार', 2), 0.08)
mixin(fx, A.pop(900, 450), T('भेजो') - 0.05, 0.08); mixin(fx, A.pop(1000, 500), T('तुमने'), 0.08)
print(A.mixdown(os.path.join(HERE, 'work'), mus, fx, os.path.join(HERE, 'work', 'vo.wav'), music_lufs=None))
