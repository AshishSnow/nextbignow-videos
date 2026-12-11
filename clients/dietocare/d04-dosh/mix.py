import sys, json; sys.path.insert(0, '/home/claude/studio/tools'); from sfxmix import mix
S = {x['id']: x['start'] for x in json.load(open('timing.json'))}
C = [('chime', 0.05, -16, 0)]
for i, (k, t) in enumerate(S.items()):
    if t > 0: C.append(('whoosh', t - .12, -19, (-.3, .3)[i % 2]))
for k, ts in (('s2', [3.85, 4.4, 4.95]), ('s3', [.14, .9, 1.87, 2.87, 4.0, 5.11, 6.0, 7.2, 8.83, 8.73, 9.6, 10.6, 12.47]), ('s4', [1.71, 4.06]), ('s5', [1.26, 3.0]), ('s6', [1.15, 2.84]), ('s7', [1.18, 3.3])):
    for j, t in enumerate(ts): C.append(('pop', S[k] + t, -15, (-.4, .4, 0)[j % 3], True, 1 + .06 * (j % 4)))
C.append(('chime', S['s4'] + 8.47, -15, 0, True))
mix('vo48_tight.wav', C, 55.0, 'mix.wav')
