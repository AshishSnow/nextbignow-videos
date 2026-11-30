import sys, json; sys.path.insert(0, '/home/claude/studio/tools'); from sfxmix import mix
S = {x['id']: x['start'] for x in json.load(open('timing.json'))}
C = [('impact', 0.0, -10, 0, False)]
for i, (k, t) in enumerate(S.items()):
    if t > 0: C.append(('whoosh', t - .12, -18, (-.3, .3)[i % 2]))
for k, ts in (('s1', [2.0, 4.3]), ('s2', [.4, .65, .9, 4.0, 6.0]), ('s3', [1.81, 4.75, 7.4, 10.0, 10.6, 11.2]), ('s4', [1.62, 2.51, 3.41, 4.0, 4.6, 6.65, 12.03]), ('s5', [1.6, 7.62]), ('s6', [1.42, 2.43, 3.53, 5.13, 7.13])):
    for j, t in enumerate(ts): C.append(('pop', S[k] + t, -15, (-.4, .4, 0)[j % 3], True, 1 + .06 * (j % 4)))
for k, t in (('s3', 5.75), ('s3', 10.2), ('s3', 10.8), ('s3', 11.4)): C.append(('click3', S[k] + t, -14, 0))
C.append(('whoosh', S['s4'] + 9.1, -15, 0))
for k, t in (('s2', 7.6), ('s6', 7.6)): C.append(('chime', S[k] + t, -16, 0))
mix('vo48_tight.wav', C, 71.4, 'mix.wav')
