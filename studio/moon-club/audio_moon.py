"""Moon club reel: voice + code-made SFX, soft drum hit on every cut, no music."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np
import audiokit as A
import render_moon as R
from render_moon import ph, END, DURATION
A.set_duration(DURATION); N = A.N
def mixin(out, s, t, g=1.0):
    if s.ndim == 1: s = np.stack([s, s], 1)
    i = A.sec(max(0, t)); n = min(len(s), len(out) - i)
    if n > 0: out[i:i + n] += s[:n] * g
fx = np.zeros((N, 2)); mus = np.zeros((N, 2))
for k, (a, b, fn, key) in enumerate(R.CUTS):          # soft drum hit on every cut
    if a > 0.05: mixin(fx, A.kick(), a, 0.22); mixin(fx, A.whoosh(0.35), a - 0.12, 0.12)
mixin(fx, A.shimmer(1.2), 0.1, 0.10)
for k in range(5): mixin(fx, A.tick(1800), ph('walks') + k * 0.3, 0.05)       # footsteps
mixin(fx, A.pop(900, 450), ph('ticket') - 0.1, 0.2); mixin(fx, A.boing(), ph('moon'), 0.12)
mixin(fx, A.thump(), ph('yes'), 0.35)
mixin(fx, A.roar(2.0), ph('that airline'), 0.07)
for k in range(4): mixin(fx, A.click(), ph('four years') + k * 0.25, 0.12)     # calendar flips
mixin(fx, A.pop(800, 400), ph('first moon') - 0.15, 0.2)
mixin(fx, A.whoosh(0.4), ph('sign up'), 0.2); mixin(fx, A.ding(1568), ph('card'), 0.12)
mixin(fx, A.thump(), ph('free'), 0.35); mixin(fx, A.ding(2093), ph('free') + 0.05, 0.1)
mixin(fx, A.riser(1.4), ph('first flight'), 0.08)
for k in range(10): mixin(fx, A.tick(2400 + 40 * k), ph('93,000') + k * 0.11, 0.05)
mixin(fx, A.pop(820, 420), ph('ronald') - 0.15, 0.2); mixin(fx, A.pop(860, 430), ph('walter') - 0.15, 0.2)
mixin(fx, A.womp(), ph('single rocket'), 0.18)
mixin(fx, A.pop(700, 350), ph('every card') - 0.1, 0.18); mixin(fx, A.ding(1760), ph('tiny ad'), 0.12)
for k in range(3): mixin(fx, A.whoosh(0.3), ph('every news') + k * 0.45 - 0.2, 0.14)
mixin(fx, A.zap(), ph('it was selling') - 0.1, 0.1); mixin(fx, A.shimmer(1.0), ph('the future'), 0.12)
mixin(fx, A.wind(3.5), ph('then in'), 0.06); mixin(fx, A.boom(1.6, 80, 30), ph('1991'), 0.3); mixin(fx, A.thump(), ph('bankrupt'), 0.3)
mixin(fx, A.fall_whistle(1.0), ph('nobody'), 0.08)
mixin(fx, A.ding(1318), ph('smithsonian'), 0.12)
mixin(fx, A.thump(), ph('had no') , 0.25); mixin(fx, A.shimmer(1.4), ph('product'), 0.1)
print(A.mixdown(os.path.join(HERE, 'work'), mus, fx, os.path.join(HERE, 'work', 'vo.wav'), music_lufs=None))
