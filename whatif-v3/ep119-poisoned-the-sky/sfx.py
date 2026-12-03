# one effect per event, peaks on the impact frame, all under the voice; no music. Free Mixkit library.
import sys, subprocess, numpy as np, soundfile as sf, json
sys.path.insert(0, '/home/claude/midgley')
D = '/home/claude/midgley'; L = json.load(open(D + '/lines.json')); WD = json.load(open(D + '/words.json'))
S = [l['start'] for l in L] + [L[-1]['start'] + L[-1]['dur']]; END = S[-1] + .4; TOTAL = END + 1.6
def wf(i, w):
    for (x, a, b) in WD:
        if S[i] - .3 <= a < S[i + 1] + .2 and w.lower() in x.lower().strip('.,?!"'): return a
    tx = L[i]['text'].lower(); return S[i] + L[i]['dur'] * max(0, tx.find(w.lower())) / len(tx)
M = '/home/claude/nextbignow-videos/sfx-library/mixkit/mk_%s.mp3'; SR = 48000; C = {}
def snd(i):
    if i not in C:
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', M % i, '-ac', '1', '-ar', str(SR), '/tmp/m.wav'], check=True); C[i] = sf.read('/tmp/m.wav', dtype='float32')[0]
    return C[i]
EV = [(0.0, '1177', .25, 3), (wf(0, 'pours'), '1321', .35, 2.5), (S[1], '2068', .3, 1.5)]
EV += [(S[i] - .1, '1461', .35, 1) for i in (2, 3, 4, 5, 7, 8, 9, 11, 12, 13, 14, 16)]
EV += [(wf(2, 'knocking'), '2364', .5, 1), (wf(2, 'knocking') + .35, '2364', .5, 1), (wf(3, 'dead'), '788', .35, 2.5), (wf(4, 'loony'), '1143', .45, 2),
       (wf(5, 'minute'), '1133', .4, 1), (S[6], '1936', .25, 1.5), (wf(8, 'cars'), '1538', .35, 2.5), (wf(9, 'fridges'), '2357', .45, 1), (wf(9, 'freon'), '2357', .45, 1),
       (wf(10, 'blows'), '1167', .35, 1.5), (wf(11, 'hole'), '788', .4, 2.5), (wf(13, 'ropes'), '2694', .3, 1.5), (S[14], '494', .25, 3), (S[15], '1143', .4, 2), (END, '1471', .3, 2)]
N = int((TOTAL + .5) * SR); fx = np.zeros(N, np.float32)
for t, i, g, mx in EV:
    a = snd(i)[:int(mx * SR)].copy(); s0 = int(max(0, t) * SR); n = min(len(a), N - s0); fo = int(.2 * SR)
    if len(a) > fo: a[-fo:] *= np.linspace(1, 0, fo)
    fx[s0:s0 + n] += a[:n] * g
vo = sf.read(D + '/vo.wav', dtype='float32')[0]
if vo.ndim > 1: vo = vo.mean(1)
v = np.zeros(N, np.float32); v[:len(vo)] = vo[:N]
env = np.convolve(np.abs(v), np.ones(2400) / 2400, 'same'); duck = 1 - .6 * np.clip(env / (env.max() * .25), 0, 1)
mix = v + fx * .55 * duck; sf.write('/tmp/mmix.wav', np.stack([mix, mix], 1), SR, subtype='FLOAT')
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', '/tmp/mmix.wav', '-af', 'alimiter=limit=0.89,loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '48000', D + '/mix.wav'], check=True); print('ok', len(EV))
