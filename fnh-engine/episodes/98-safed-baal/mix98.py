import sys, json; sys.path.insert(0, '/home/claude/studio/tools'); from sfxmix import mix
S = {x['id']: x['start'] for x in json.load(open('timing.json'))}
C = [('impact', 0.0, -10, 0, False)]
for i, (k, t) in enumerate(S.items()):
    if t > 0: C.append(('whoosh', t - .12, -18, (-.3, .3)[i % 2]))
for k, ts in (('s2', [2.48]), ('s3', [1.1, 6.2]), ('s4', [1.0, 2.5]), ('s5', [1.8, 4.2, 6.47]), ('s6', [.9, 1.2, 2.37, 3.5, 4.0, 4.81]), ('s7', [1.0]), ('s8', [2.58, 4.43]), ('s9', [4.18, 12.72]), ('s10', [1.15, 2.04, 2.72, 3.28])):
    for j, t in enumerate(ts): C.append(('pop', S[k] + t, -15, (-.4, .4, 0)[j % 3], True, 1 + .06 * (j % 4)))
C.append(('impact', S['s7'] + 2.86, -12, 0, False)); C.append(('chime', S['s4'] + 1.0, -15, 0, True)); C.append(('impact', S['s9'] + 4.18, -12, 0, False)); C.append(('chime', S['s10'] + 3.28, -14, 0, True))
mix('vo48_tight.wav', C, 79.8, 'mix.wav')
