"""VoxCPM1.5 clone (Bella ref), one phrase per process; acting = per-tag tempo/pitch/gain + designed pauses (owner: communicating, pauses, expression changes)."""
import json, subprocess, numpy as np, soundfile as sf, os
D = '/home/claude/crack'; src = open(D + '/vo.py').read(); ns = {}
exec(src[src.index('L=['):src.index('SR=48000')], ns); L = ns['L']
# tag: tempo, semitones, gain dB, pause after (s)
TAG = {'hype': (1.04, .6, 1.5, .32), 'friend': (1.0, .3, 0, .28), 'story': (1.0, 0, 0, .22), 'tease': (.95, -.3, -1, .45), 'serious': (.96, -.6, 0, .18),
       'excited': (1.06, .8, 1.5, .25), 'punch': (.94, -.2, 2, .5), 'fast': (1.1, .4, 1, .4), 'aside': (1.05, -.2, -2.5, .3), 'whisper': (.92, -.8, -4, .55)}
SR = 48000; parts = []; lines = []; t = 0.0
CHAIN = "highpass=f=80,lowpass=f=14000,equalizer=f=3000:t=q:w=1.5:g=1.0,deesser=i=0.35,acompressor=threshold=-18dB:ratio=2.2:attack=8:release=120"
for i, (tag, text, extra) in enumerate(L):
    f = f'/home/claude/vx/crk_s{i}.wav'
    if not os.path.exists(f): subprocess.run(['/home/claude/vxenv/bin/python', '/home/claude/vx/g2.py', str(i), f], check=True, env=dict(os.environ, VOD=D))
    a, sr = sf.read(f, dtype='float32'); idx = np.where(np.abs(a) > .01)[0]; a = a[max(0, idx[0] - 220):idx[-1] + 2200]
    sf.write('/tmp/cx.wav', a, sr); tp, st, g, pa = TAG[tag]
    af = f'aresample=48000:resampler=soxr,rubberband=tempo={tp}:pitch={2 ** (st / 12):.4f}:formant=preserved,volume={g}dB,' + CHAIN
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', '/tmp/cx.wav', '-af', af, '-ar', '48000', '-ac', '1', '/tmp/cx2.wav'], check=True)
    b = sf.read('/tmp/cx2.wav', dtype='float32')[0]; fo = int(.03 * SR); b[-fo:] *= np.linspace(1, 0, fo)
    lines.append(dict(i=i, tag=tag, text=text, start=round(t, 3), dur=round(len(b) / SR, 3)))
    pa += extra; parts += [b, np.zeros(int(pa * SR), np.float32)]; t += len(b) / SR + pa
sf.write(D + '/vo_raw.wav', np.concatenate(parts), SR)
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', D + '/vo_raw.wav', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '48000', D + '/vo.wav'], check=True)
json.dump(lines, open(D + '/lines.json', 'w'), indent=1); print('dur', round(t, 2))
