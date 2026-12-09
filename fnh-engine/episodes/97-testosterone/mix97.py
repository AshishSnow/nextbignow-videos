import sys, json; sys.path.insert(0, '/home/claude/studio/tools'); from sfxmix import mix
S = {x['id']: x['start'] for x in json.load(open('timing.json'))}
C = [('impact', 0.0, -10, 0, False)]
for i, (k, t) in enumerate(S.items()):
    if t > 0: C.append(('whoosh', t - .12, -18, (-.3, .3)[i % 2]))
for k, ts in (('s2', [.1, 1.81, 2.97, 4.89, 8.19]), ('s3', [.3, .6, .9, 1.2, 4.72, 7.05]), ('s4', [1.77, 3.63]), ('s5', [3.38, 6.08]), ('s6', [2.36]), ('s7', [1.5, 2.97, 7.49, 11.26]), ('s8', [1.31, 1.61, 1.91, 4.59, 5.95]), ('s9', [1.19, 2.07, 3.14, 4.11, 5.02])):
    for j, t in enumerate(ts): C.append(('pop', S[k] + t, -15, (-.4, .4, 0)[j % 3], True, 1 + .06 * (j % 4)))
C.append(('click3', S['s5'] + .87, -12, 0, False)); C.append(('chime', S['s5'] + 6.08, -14, 0, True))
C.append(('impact', S['s7'] + .1, -10, 0, False)); C.append(('impact', S['s8'] + 7.95, -12, 0, False)); C.append(('chime', S['s9'] + 5.02, -14, 0, True))
mix('vo48_tight.wav', C, 78.6, 'mix.wav')
