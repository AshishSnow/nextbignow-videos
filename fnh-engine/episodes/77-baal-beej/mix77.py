"""SFX bed for the 8-style preview (no VO). cue = (name, t, dB, pan[, rate, dur])"""
import sys, numpy as np, soundfile as sf, subprocess
sys.path.insert(0, '/home/claude/studio/tools')
from sfxmix import snd, SR, drone, lp, rng
CUES = {
 1: [('drone', 0, -30, 0), ('whoosh', 3.75, -16, .3), ('impact', 4.0, -14, 0), ('cardSlide1', 6.2, -12, -.4)],
 2: [('drone', 0, -26, 0), ('heartbeat', .4, -18, 0), ('click1', 1.6, -8, -.5), ('click3', 2.6, -8, .5), ('click2', 3.6, -8, .4),
     ('impact', 5.2, -14, 0), ('cardSlide2', .2, -14, -.6), ('tick', 6.0, -22, 0), ('tick', 7.0, -22, 0), ('tick', 8.0, -22, 0)],
 3: [('drone', 0, -28, 0), ('bookOpen', .3, -12, 0), ('bookFlip1', 4.3, -12, .2), ('riser', 5.4, -18, 0, 1.0, 1.2), ('impact', 6.7, -12, 0), ('chime', 7.6, -18, 0)],
 4: [('drone', 0, -32, 0), ('pop', 2.2, -18, -.3), ('pop', 3.6, -18, .3), ('whoosh', 5.3, -16, 0), ('chime', 5.5, -16, 0), ('click4', 6.9, -12, .4)],
 5: [('drone', 0, -30, 0), ('click1', .1, -12, 0), ('cardPlace1', 1.2, -14, .4), ('whoosh', 4.8, -20, 0), ('click2', 5.1, -12, 0), ('cardPlace2', 6.2, -14, .4)],
 6: [('drone', 0, -28, 0), ('riser', .2, -24, 0, 1.0, 2.5), ('whoosh', 6.2, -18, 0), ('chime', 6.5, -18, 0)],
 7: [('drone', 0, -34, 0), ('cloth1', .5, -20, -.3), ('whoosh', 3.4, -22, .2), ('cardSlide3', 4.1, -16, -.4), ('whoosh', 6.6, -22, -.2), ('cardSlide4', 7.3, -16, -.4)],
 8: [('impact', .3, -12, 0), ('whoosh', 3.1, -16, 0), ('cardSlide1', 3.2, -12, 0)] + [('pop', 3.7 + i * 1.15, -14, (-1) ** i * .4) for i in range(5)]
       + [('click2', 3.95 + i * 1.15, -14, (-1) ** i * .4) for i in range(5)],
}
def room(d):   # soft room tone so silence never feels dead
    n = int(d * SR); x = lp(rng.standard_normal(n), 900) * .02; return np.stack([x, x * .9], 1)
if __name__ == '__main__':
    order = [int(x) for x in sys.argv[1].split(',')]; out = sys.argv[2]
    N = int(10 * len(order) * SR); bed = np.zeros((N, 2)); bed += room(10 * len(order))
    for j, n in enumerate(order):
        for c in CUES[n]:
            name, t0, g, pan = c[:4]; rate = c[4] if len(c) > 4 else 1.0; dur = c[5] if len(c) > 5 else None
            x = drone(10.0) if name == 'drone' else snd(name, rate)
            x = x / (np.abs(x).max() + 1e-9) * 10 ** (g / 20)
            if dur: x = x[:int(dur * SR)]
            i = int((j * 10 + t0) * SR); x = x[:max(0, N - i)]
            L, R = np.sqrt((1 - pan) / 2), np.sqrt((1 + pan) / 2); bed[i:i + len(x), 0] += x * L; bed[i:i + len(x), 1] += x * R
    bed = np.tanh(bed * 1.2) / 1.2
    sf.write(out, bed, SR)
