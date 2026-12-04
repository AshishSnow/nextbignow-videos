import sys, json; sys.path.insert(0, '/home/claude/studio/tools'); from sfxmix import mix
S = {x['id']: x['start'] for x in json.load(open('timing.json'))}
C = [('impact', 0.0, -10, 0, False)]
for i, (k, t) in enumerate(S.items()):
    if t > 0: C.append(('whoosh', t - .12, -18, (-.3, .3)[i % 2]))
for k, ts in (('s2', [.3, 1.74]), ('s3', [1.0, 1.18, 3.84, 4.2, 4.55, 7.48, 9.48]), ('s4', [0, 2.06]), ('s5', [.7, 2.52, 4.22, 4.37, 4.52, 4.67, 4.82, 4.97, 5.12, 5.27]), ('s6', [2.1]), ('s7', [1.0, 3.92, 6.52, 6.82, 7.12]), ('s8', [.76, 4.64, 6.14]), ('s9', [.98, 3.3, 4.36])):
    for j, t in enumerate(ts): C.append(('pop', S[k] + t, -15, (-.4, .4, 0)[j % 3], True, 1 + .06 * (j % 4)))
for k, t in (('s7', 7.92), ('s7', 8.12), ('s7', 8.32), ('s9', 5.88)): C.append(('click3', S[k] + t, -13, 0))
C.append(('impact', S['s8'] + .8, -12, 0, False)); C.append(('chime', S['s4'] + 2.06, -15, 0))
mix('vo48_tight.wav', C, 65.1, 'mix.wav')
