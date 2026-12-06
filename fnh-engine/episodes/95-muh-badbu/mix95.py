import sys, json; sys.path.insert(0, '/home/claude/studio/tools'); from sfxmix import mix
S = {x['id']: x['start'] for x in json.load(open('timing.json'))}
C = [('impact', 0.0, -10, 0, False)]
for i, (k, t) in enumerate(S.items()):
    if t > 0: C.append(('whoosh', t - .12, -18, (-.3, .3)[i % 2]))
for k, ts in (('s2', [1.59, 4.6, 4.91]), ('s3', [.1, .4, .7, 1.0, 2.31, 4.79, 9.28]), ('s4', [2.6]), ('s5', [1.24, 1.6, 4.31, 8.13]), ('s6', [1.5, 1.6, 1.7, 1.8, 1.9, 3.2, 5.14, 10.6, 12.92]), ('s7', [1.34, 2.64, 4.25]), ('s8', [1.16, 4.32, 6.18]), ('s9', [1.07, 2.87, 4.18])):
    for j, t in enumerate(ts): C.append(('pop', S[k] + t, -15, (-.4, .4, 0)[j % 3], True, 1 + .06 * (j % 4)))
C.append(('chime', S['s5'] + .11, -15, 0)); C.append(('click3', S['s4'] + 2.6, -12, 0))
mix('vo48_tight.wav', C, 75.5, 'mix.wav')
