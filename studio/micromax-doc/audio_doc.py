"""Micromax doc audio: voice + quiet SFX on cuts and number reveals. No music."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np
import audiokit as A
import render_doc as R
A.set_duration(R.DURATION); N = A.N
def mixin(out, s, t, g=1.0):
    if s.ndim == 1: s = np.stack([s, s], 1)
    i = A.sec(max(0, t)); n = min(len(s), len(out) - i)
    if n > 0: out[i:i + n] += s[:n] * g
fx = np.zeros((N, 2)); mus = np.zeros((N, 2))
slides = {'s_changed', 's_problem', 's_2016', 's_twist'}
for t0, idx, fn, t1 in R.CUTS[1:]:
    if fn.__name__ in slides: mixin(fx, A.boom(1.2, 55, 28), t0, 0.10)
    else: mixin(fx, A.whoosh(0.35), t0 - 0.12, 0.045)
def W(tok, after=0.0):
    for w, a, b in R.WORDS:
        if a >= after and R.norm(w).startswith(tok.lower()): return a
    return None
for tok, g in (('बाईस', .06), ('तिरानवे', .07), ('सैंतालीस', .05), ('इक्यावन', .06), ('पौने', .06), ('चौथाई', .06), ('तेरह', .06), ('उनचास', .05), ('गुना', .06)):
    t = W(tok)
    if t: mixin(fx, A.pop(800, 400), t - 0.05, g)
print(A.mixdown(os.path.join(HERE, 'work'), mus, fx, os.path.join(HERE, 'work', 'vo.wav'), music_lufs=None))
