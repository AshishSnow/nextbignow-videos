"""Mars vet reel: voice + free/synth SFX, no music."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np
import audiokit as A
from audiokit import rng
import render_mv as RV
from render_mv import ph, END, DURATION
A.set_duration(DURATION); N = A.N
def mixin(out, s, t, g=1.0):
    if s.ndim == 1: s = np.stack([s, s], 1)
    i = A.sec(t)
    if i < 0: s = s[-i:]; i = 0
    n = min(len(s), len(out) - i)
    if n > 0: out[i:i + n] += s[:n] * g
fx = np.zeros((N, 2)); mus = np.zeros((N, 2))
for k in range(14): mixin(fx, A.pop(1300 + 60 * (k % 5), 700), 0.15 + k * 0.1, 0.06)      # candy rain
mixin(fx, A.pop(800, 400), ph('snickers'), 0.2)
mixin(fx, A.whoosh(0.45), ph("its also") - 0.15, 0.3)
mixin(fx, A.ding(1568), ph('vet'), 0.12)
mixin(fx, A.whoosh(0.45), ph('mars') - 0.15, 0.3); mixin(fx, A.thump(0.8), ph('mars'), 0.3)
mixin(fx, A.pop(900, 450), ph('family'), 0.18); mixin(fx, A.pop(950, 470), ph('no stock'), 0.18); mixin(fx, A.zap(0.6), ph('buy'), 0.12)
mixin(fx, A.whoosh(0.45), ph('in 2017') - 0.15, 0.3)
for k in range(27): mixin(fx, A.thump(0.5), ph('9') - 0.1 + 0.05 + k * 0.056 * 2.0, 0.05)
mixin(fx, A.boom(1.0, 70, 32), ph('billion'), 0.25)
mixin(fx, A.pop(820, 420), ph('vca') - 0.1, 0.22)
mixin(fx, A.whoosh(0.45), ph('they already') - 0.15, 0.3); mixin(fx, A.pop(820, 420), ph('banfield') - 0.1, 0.2)
for k in range(40): mixin(fx, A.tick(2600 + 20 * (k % 6)), ph('over') + k * 0.035, 0.05)
mixin(fx, A.whoosh(0.45), ph('then blue') - 0.15, 0.3); mixin(fx, A.pop(820, 420), ph('blue') - 0.05, 0.2)
mixin(fx, A.buzz(0.7), ph('about'), 0.08)
mixin(fx, A.whoosh(0.45), ph('today') - 0.15, 0.3); mixin(fx, A.riser(1.8), ph('nearly'), 0.12); mixin(fx, A.boom(1.0, 60, 30), ph('3') + 1.5, 0.25)
mixin(fx, A.whoosh(0.45), ph('and heres') - 0.15, 0.3); mixin(fx, A.thump(0.7), ph('loop'), 0.25)
for w in ('pedigree', 'banfield', 'blue pearl'):
    t = ph(w, ph('and heres')); mixin(fx, A.pop(900, 450), t - 0.35, 0.2)
    mixin(fx, A.thump(0.9), ph('mars', t), 0.3)
mixin(fx, A.whoosh(0.45), ph('sales went') - 0.15, 0.3); mixin(fx, A.pop(700, 350), ph('13'), 0.2); mixin(fx, A.riser(1.0), ph('to around'), 0.1); mixin(fx, A.boom(1.0, 60, 30), ph('50'), 0.26)
mixin(fx, A.whoosh(0.45), ph('they didnt') - 0.15, 0.3)
for k in range(6): mixin(fx, A.click(0.8), ph('money') + k * 0.4, 0.08)
mixin(fx, A.ding(1760), ph('checkup'), 0.12)
mixin(fx, A.whoosh(0.45), ph('so next') - 0.15, 0.3); mixin(fx, A.thump(0.9), END + 0.1, 0.3)
print(A.mixdown(os.path.join(HERE, 'work'), mus, fx, os.path.join(HERE, 'work', 'vo.wav'), music_lufs=None))
