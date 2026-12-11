import sys, json; sys.path.insert(0, '/home/claude/studio/tools'); from sfxmix import mix
S = {x['id']: x['start'] for x in json.load(open('timing.json'))}
C = [('impact', 0.0, -10, 0, False)]
for i, (k, t) in enumerate(S.items()):
    if t > 0: C.append(('whoosh', t - .12, -18, (-.3, .3)[i % 2]))
for k, ta, tf, n in (('s2', 1.87, 3.7, 2), ('s3', 1.83, 3.19, 3), ('s4', 2.1, 3.29, 4), ('s5', 1.99, 3.22, 2), ('s6', 2.45, 3.95, 2), ('s7', 2.3, 3.82, 3)):
    C.append(('chime', S[k] + ta, -16, 0, True))
    for j in range(n): C.append(('pop', S[k] + tf + .35 * j, -15, (-.4, .4, 0)[j % 3], True, 1 + .06 * (j % 4)))
for j in range(6): C.append(('pop', S['s8'] + .3 + .15 * j, -16, (-.3, .3)[j % 2], True, 1 + .05 * j))
C.append(('pop', S['s8'] + 4.39, -14, 0, True))
mix('vo48_tight.wav', C, 47.0, 'mix.wav')
