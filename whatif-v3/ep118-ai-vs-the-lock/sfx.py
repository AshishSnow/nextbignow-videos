# no music. Free Mixkit SFX on key moments, ducked under the voice.
import subprocess, numpy as np, soundfile as sf, json
exec(open('/home/claude/crack/scenes.py').read().split('# ---------- sets')[0].replace("exec(open('/home/claude/crack/news.py').read())", "D='/home/claude/crack'\nimport functools\ndef word_L(*a): pass\n"))
M = '/home/claude/nextbignow-videos/sfx-library/mixkit/mk_%s.mp3'; SR = 48000; C = {}
def snd(i):
    if i not in C:
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', M % i, '-ac', '1', '-ar', str(SR), '/tmp/s.wav'], check=True); C[i] = sf.read('/tmp/s.wav', dtype='float32')[0]
    return C[i]
EV = [(0.0, '1177', .3, 3), (.25, '2604', .4, 1.5), (1.55, '1143', .5, 2)]
EV += [(S[i] - .1, '2627', .3, 1) for i in (1, 3, 5, 7, 10, 11, 12, 14)]
EV += [(wfind(2, 'pay'), '3005', .4, 1), (wfind(2, 'bank'), '3005', .4, 1), (wfind(2, 'text'), '3005', .4, 1), (wfind(2, 'locked'), '788', .35, 2.5),
       (wfind(4, 'easy'), '2068', .3, 1.5), (wfind(4, 'impossible') + .2, '1143', .45, 2), (wfind(5, 'two'), '645', .25, 3),
       (wfind(7, 'anthropic') - .1, '2364', .4, 1), (S[8], '2364', .45, 1), (S[8] + 1.0, '2364', .4, 1), (wfind(9, 'ten') + .5, '788', .35, 2.5),
       (wfind(10, 'devin'), '2357', .4, 1), (wfind(10, 'broke'), '2357', .45, 1), (wfind(11, 'thirty'), '1991', .25, 1.5),
       (S[12] + .3, '2358', .3, 1), (S[13], '1177', .25, 2), (wfind(14, 'safe'), '2068', .25, 1.5), (S[15] - .05, '788', .45, 2.5), (END, '1471', .3, 2)]
N = int((TOTAL + .5) * SR); fx = np.zeros(N, np.float32)
for t, i, g, mx in EV:
    a = snd(i)[:int(mx * SR)].copy(); s0 = int(max(0, t) * SR); n = min(len(a), N - s0); fo = int(.2 * SR)
    if len(a) > fo: a[-fo:] *= np.linspace(1, 0, fo)
    fx[s0:s0 + n] += a[:n] * g
vo = sf.read(D + '/vo.wav', dtype='float32')[0]
if vo.ndim > 1: vo = vo.mean(1)
v = np.zeros(N, np.float32); v[:len(vo)] = vo[:N]
env = np.convolve(np.abs(v), np.ones(2400) / 2400, 'same'); duck = 1 - .6 * np.clip(env / (env.max() * .25), 0, 1)
mix = v + fx * .55 * duck; sf.write('/tmp/cmix.wav', np.stack([mix, mix], 1), SR, subtype='FLOAT')
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', '/tmp/cmix.wav', '-af', 'alimiter=limit=0.89,loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '48000', D + '/mix.wav'], check=True); print('ok', len(EV))
