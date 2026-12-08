import sys, json; sys.path.insert(0, '/home/claude/studio/tools'); from sfxmix import mix
S = {x['id']: x['start'] for x in json.load(open('timing.json'))}
C = [('chime', 0.05, -16, 0)]
for i, (k, t) in enumerate(S.items()):
    if t > 0: C.append(('whoosh', t - .12, -19, (-.3, .3)[i % 2]))
for k, (tk, tn, tf, fs) in (('s2', (3.33, 3.95, 6.8, [7.47, 8.0, 8.6, 9.3])), ('s3', (2.23, 2.86, 6.09, [6.74, 7.2, 7.9])), ('s4', (2.72, 3.35, 6.13, [6.77, 7.3, 7.95])), ('s5', (3.62, 4.24, 7.23, [7.87, 8.4, 9.3])), ('s6', (2.69, 3.3, 6.09, [6.74, 7.25, 7.95, 8.4]))):
    for j, t in enumerate([tk, tn, tn + .45, tn + .9, tf] + fs): C.append(('pop', S[k] + t, -15, (-.4, .4, 0)[j % 3], True, 1 + .06 * (j % 4)))
for k, ts in (('s7', [1.28, 3.83, 5.6]), ('s8', [1.28, 3.53, 4.95])):
    for j, t in enumerate(ts): C.append(('pop', S[k] + t, -15, (-.4, .4, 0)[j % 3], True, 1.0))
mix('vo48_tight.wav', C, 70.0, 'mix.wav')
