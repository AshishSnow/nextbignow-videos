"""Audio for the Crocs Short: NO background music. Voice + light comic SFX (same mix for both platform cuts)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np
import audiokit as A
from audiokit import rng
import render_sc as RH
from render_sc import ph, END, DURATION

A.set_duration(DURATION)
N = A.N


def mixin(out, s, t, g=1.0):
    if s.ndim == 1: s = np.stack([s, s], 1)
    i = A.sec(t)
    if i < 0: s = s[-i:]; i = 0
    n = min(len(s), len(out) - i)
    if n > 0: out[i:i + n] += s[:n] * g
    return out


def swish(g=1.0):
    t = A.tt(0.28)
    return A.bp(rng.standard_normal(len(t)), 1500, 7000) * np.sin(np.pi * t / 0.28) ** 2 * 0.12 * g


def sub(g=1.0):
    t = A.tt(0.9)
    return np.sin(2 * np.pi * (55 + 30 * np.exp(-t / 0.05)) * t) * np.exp(-t / 0.35) * 0.6 * g


T = {S['k']: S['t0'] for S in RH.SCENES}
mus = np.zeros((N, 2)); fx = np.zeros((N, 2))
for k_ in ('opt1', 'quote', 'runway'): mixin(fx, swish(0.8), T[k_] + 0.1)
for k_ in ('opt2', 'trap', 'end'): mixin(fx, A.whoosh(0.5), T[k_] - 0.1, 0.35)
mixin(fx, A.ding(1568), ph('really costs'), 0.14)
mixin(fx, A.pop(900, 450), ph('10'), 0.24)
mixin(fx, A.pop(820, 420), ph('label slapped'), 0.2)
mixin(fx, A.thump(0.8), ph('control'), 0.3)
mixin(fx, A.pop(900, 450), ph('35'), 0.24)
mixin(fx, A.pop(950, 470), ph('6 a bottle'), 0.2)
mixin(fx, A.pop(1000, 500), ph('minimum order'), 0.2)
mixin(fx, A.boom(1.0, 60, 30), ph("that's 30"), 0.26)
for p_ in ('labels', 'testing', 'website', 'single ad'): mixin(fx, A.pop(850, 420), ph(p_), 0.18)
mixin(fx, sub(0.7), ph('second one'))
mixin(fx, A.thump(0.9), ph('reorder'), 0.3)
for i in range(6): mixin(fx, A.pop(700 + 40 * i, 350), ph('stuck in boxes') - 0.6 + i * 0.12, 0.14)
for p_ in ('ads', 'influencers', 'amazon', 'reorders'): mixin(fx, A.pop(900, 450), ph(p_), 0.18)
mixin(fx, A.boom(1.0, 55, 30), ph('100'), 0.28)
mixin(fx, A.ding(1760), ph('keep going'), 0.14)
mixin(fx, sub(0.8), END + 0.6)
out = A.mixdown(RH.D, mus, fx, os.path.join(RH.D, 'vo.wav'), music_lufs=None)
print('mix ->', out)
