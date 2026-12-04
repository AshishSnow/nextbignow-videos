import sys, json; sys.path.insert(0, '/home/claude/studio/tools'); from sfxmix import mix
S = {x['id']: x['start'] for x in json.load(open('timing.json'))}
C = [('impact', 0.0, -10, 0, False)]
for i, (k, t) in enumerate(S.items()):
    if t > 0: C.append(('whoosh', t - .12, -18, (-.3, .3)[i % 2]))
for k, ts in (('s2', [.3, 2.83, 3.5]), ('s3', [3.58]), ('s4', [.9, 1.14, 2.6, 4.48, 6.21, 8.07, 9.91, 11.18, 13.7, 15.12, 16.39]), ('s5', [.13, 2.43, 3.83, 4.6, 7.1, 8.76]), ('s6', [.92, 2.73, 2.93, 3.13, 5.21, 6.93]), ('s7', [1.3, 3.37]), ('s8', [1.17, 3.0, 4.26])):
    for j, t in enumerate(ts): C.append(('pop', S[k] + t, -15, (-.4, .4, 0)[j % 3], True, 1 + .06 * (j % 4)))
C.append(('chime', S['s3'] + 3.58, -15, 0)); C.append(('impact', S['s7'] + 1.3, -12, 0, False))
mix('vo48_tight.wav', C, 71.3, 'mix.wav')
