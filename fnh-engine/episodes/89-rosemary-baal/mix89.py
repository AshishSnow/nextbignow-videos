import sys, json; sys.path.insert(0, '/home/claude/studio/tools'); from sfxmix import mix
S = {x['id']: x['start'] for x in json.load(open('timing.json'))}
C = [('impact', 0.0, -10, 0, False)]
for i, (k, t) in enumerate(S.items()):
    if t > 0: C.append(('whoosh', t - .12, -18, (-.3, .3)[i % 2]))
for k, ts in (('s2', [4.46]), ('s3', [0, 1.6, 6.4, 10.95]), ('s4', [0, 1.6, 3.4]), ('s5', [0, 2.51, 5.5, 8.2]), ('s6', [.1, .22, .34, 1.45, 6.88]), ('s7', [1.32, 2.25, 4.15, 5.05, 6.45])):
    for j, t in enumerate(ts): C.append(('pop', S[k] + t, -15, (-.4, .4, 0)[j % 3], True, 1 + .06 * (j % 4)))
for k, t in (('s4', 3.9), ('s5', 6.0), ('s6', 7.18)): C.append(('click3', S[k] + t, -13, 0))
C.append(('chime', S['s4'] + 1.6, -15, 0))
mix('vo48_tight.wav', C, 70.9, 'mix.wav')
