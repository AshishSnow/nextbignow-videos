import sys, json; sys.path.insert(0, '/home/claude/studio/tools'); from sfxmix import mix
S = {x['id']: x['start'] for x in json.load(open('timing.json'))}
C = [('impact', 0.0, -10, 0, False)]
for i, (k, t) in enumerate(S.items()):
    if t > 0: C.append(('whoosh', t - .12, -18, (-.3, .3)[i % 2]))
for k, ts in (('s2', [.6, .9, 1.2, 1.94, 3.63, 4.13, 4.63, 9.18]), ('s3', [.87, 2.5]), ('s4', [1.9, 2.06]), ('s5', [.89, 3.81]), ('s6', [2.19, 2.96, 3.8, 5.0, 7.9, 10.57]), ('s7', [.7, 1.4, 1.9]), ('s8', [2.04, 5.5]), ('s9', [1.19, 3.38, 5.57])):
    for j, t in enumerate(ts): C.append(('pop', S[k] + t, -15, (-.4, .4, 0)[j % 3], True, 1 + .06 * (j % 4)))
C.append(('impact', S['s5'] + 6.3, -12, 0, False)); C.append(('impact', S['s8'] + 5.5, -12, 0, False))
mix('vo48_tight.wav', C, 70.4, 'mix.wav')
