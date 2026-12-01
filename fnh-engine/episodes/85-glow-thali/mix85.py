import sys, json; sys.path.insert(0, '/home/claude/studio/tools'); from sfxmix import mix
S = {x['id']: x['start'] for x in json.load(open('timing.json'))}
C = [('impact', 0.0, -10, 0, False)]
for i, (k, t) in enumerate(S.items()):
    if t > 0: C.append(('whoosh', t - .12, -18, (-.3, .3)[i % 2]))
for k, ts in (('s1', [4.9]), ('s2', [0, .61, 1.01, 1.81, 2.41]), ('s3', [0, 6.39, 10.27]), ('s4', [1.88, 2.29, 3.09]), ('s5', [1.2, 2.0]), ('s6', [0]), ('s7', [1.9, 2.0, 2.1]), ('s8', [1.24, 2.01, 2.81, 4.31, 5.61])):
    for j, t in enumerate(ts): C.append(('pop', S[k] + t, -15, (-.4, .4, 0)[j % 3], True, 1 + .06 * (j % 4)))
for j in range(3): C.append(('click3', S['s1'] + 3.0 + .15 * j, -13, (-.3, .3, 0)[j]))
C.append(('chime', S['s8'] + 5.6, -15, 0))
mix('vo48_tight.wav', C, 63.4, 'mix.wav')
