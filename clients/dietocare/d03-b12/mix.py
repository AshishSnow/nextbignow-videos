import sys, json; sys.path.insert(0, '/home/claude/studio/tools'); from sfxmix import mix
S = {x['id']: x['start'] for x in json.load(open('timing.json'))}
C = [('chime', 0.05, -16, 0)]
for i, (k, t) in enumerate(S.items()):
    if t > 0: C.append(('whoosh', t - .12, -19, (-.3, .3)[i % 2]))
for k, ts in (('s2', [1.15, 2.86, 3.9, 5.25, 7.2]), ('s3', [1.42, 6.52]), ('s4', [1.19, 2.6, 4.68]), ('s5', [1.83, 2.43, 3.07, 3.73, 4.35, 5.21]), ('s6', [1.26, 2.9, 4.89]), ('s7', [1.37, 2.04, 2.6, 3.52])):
    for j, t in enumerate(ts): C.append(('pop', S[k] + t, -15, (-.4, .4, 0)[j % 3], True, 1 + .06 * (j % 4)))
C.append(('chime', S['s7'] + 3.52, -14, 0, True))
mix('vo48_tight.wav', C, 56.0, 'mix.wav')
