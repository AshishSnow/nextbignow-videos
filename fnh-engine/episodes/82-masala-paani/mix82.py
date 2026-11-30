import sys, json; sys.path.insert(0, '/home/claude/studio/tools'); from sfxmix import mix
S = {x['id']: x['start'] for x in json.load(open('timing.json'))}
C = [('impact', 0.0, -10, 0, False)]
for i, (k, t) in enumerate(S.items()):
    if t > 0: C.append(('whoosh', t - .12, -18, (-.3, .3)[i % 2]))
for k, ts in (('s1', [1.71, 3.87, 6.03, 7.04, 8.1]), ('s2', [0, .15, .3]), ('s2a', [0]), ('s2b', [0]), ('s2c', [0, 2.4]), ('s3', [1.4, 3.79, 5.92, 9.27, 12.12]), ('s4', [0, 3.85, 6.13, 6.38]), ('s5', [3.3, 4.15, 5.65])):
    for j, t in enumerate(ts): C.append(('pop', S[k] + t, -15, (-.4, .4, 0)[j % 3], True, 1 + .06 * (j % 4)))
for k, t in (('s1', 2.61), ('s2c', 2.6), ('s4', 4.73), ('s4', 8.33), ('s5', 3.5), ('s5', 4.35)): C.append(('click3', S[k] + t, -14, 0))
for k, t in (('s2a', 3.3), ('s4', 8.0)): C.append(('chime', S[k] + t, -16, 0))
mix('vo48_tight.wav', C, 62.3, 'mix.wav')
