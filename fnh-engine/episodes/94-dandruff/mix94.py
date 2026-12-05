import sys, json; sys.path.insert(0, '/home/claude/studio/tools'); from sfxmix import mix
S = {x['id']: x['start'] for x in json.load(open('timing.json'))}
C = [('impact', 0.0, -10, 0, False)]
for i, (k, t) in enumerate(S.items()):
    if t > 0: C.append(('whoosh', t - .12, -18, (-.3, .3)[i % 2]))
for k, ts in (('s2', [2.1, 2.25, 2.4, 2.55, 4.15, 5.78]), ('s3', [3.03, 4.94]), ('s4', [1.0, 1.65, 4.99, 6.88]), ('s5', [.0, 1.7, 2.9]), ('s6', [1.65, 4.56, 8.46, 10.14, 11.63]), ('s7', [1.34, 1.49, 1.64, 4.28]), ('s8', [1.23, 2.63, 4.23])):
    for j, t in enumerate(ts): C.append(('pop', S[k] + t, -15, (-.4, .4, 0)[j % 3], True, 1 + .06 * (j % 4)))
C.append(('chime', S['s4'] + 5.5, -15, 0)); C.append(('impact', S['s6'] + 4.56, -13, 0, False))
mix('vo48_tight.wav', C, 73.1, 'mix.wav')
