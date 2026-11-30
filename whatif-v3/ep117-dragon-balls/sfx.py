# no music (owner: no background music). Free Mixkit SFX on key moments only, ducked under the voice.
import subprocess, numpy as np, soundfile as sf, json, math
exec(open('/home/claude/dragon/scenes.py').read().split('# ---------- pieces')[0])
M = '/home/claude/nextbignow-videos/sfx-library/mixkit/mk_%s.mp3'; SR = 48000; C = {}
def snd(i):
    if i not in C:
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', M % i, '-ac', '1', '-ar', str(SR), '/tmp/s.wav'], check=True); C[i] = sf.read('/tmp/s.wav', dtype='float32')[0]
    return C[i]
EV = [(0.0, '1177', .35, 3.5), (wfind(0, 'dragon'), '2357', .5, 1), (wfind(0, 'dragon') + .12, '2357', .4, 1), (wfind(0, 'dragon') + .24, '2357', .4, 1)]
EV += [(S[i] - .1, '2604', .35, 1.2) for i in range(1, 9)]
EV += [(wfind(1, 'about'), '1143', .4, 2.5), (wfind(1, 'about'), '1321', .25, 4), (wfind(2, 'toxic'), '788', .35, 2.5), (wfind(2, 'sunlight'), '1321', .2, 5),
       (wfind(3, 'farms'), '1143', .45, 2), (wfind(4, 'hair'), '2627', .35, 1), (wfind(4, 'wrapped'), '3005', .35, 1), (wfind(5, 'thousand'), '2925', .4, 1.2),
       (wfind(5, 'food'), '2068', .3, 2), (wfind(6, 'opens'), '2358', .5, 1), (wfind(6, 'eats'), '1143', .4, 2)]
EV += [(wfind(7, 'other') + .25 + k * .22, '2364', .4, 1) for k in range(3)] + [(wfind(7, 'anything') + .3, '1936', .35, 2), (END, '1471', .3, 2)]
N = int((TOTAL + .5) * SR); fx = np.zeros(N, np.float32)
for t, i, g, mx in EV:
    a = snd(i)[:int(mx * SR)].copy(); s0 = int(max(0, t) * SR); n = min(len(a), N - s0); fo = int(.2 * SR)
    if len(a) > fo: a[-fo:] *= np.linspace(1, 0, fo)
    fx[s0:s0 + n] += a[:n] * g
vo = sf.read(D + '/vo.wav', dtype='float32')[0]
if vo.ndim > 1: vo = vo.mean(1)
v = np.zeros(N, np.float32); v[:len(vo)] = vo[:N]
env = np.convolve(np.abs(v), np.ones(2400) / 2400, 'same'); duck = 1 - .6 * np.clip(env / (env.max() * .25), 0, 1)
mix = v + fx * .55 * duck; sf.write('/tmp/dmix.wav', np.stack([mix, mix], 1), SR, subtype='FLOAT')
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', '/tmp/dmix.wav', '-af', 'alimiter=limit=0.89,loudnorm=I=-14:TP=-1.5:LRA=9', '-ar', '48000', D + '/mix.wav'], check=True); print('ok', len(EV))
