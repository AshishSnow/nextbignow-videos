import sys, json; sys.path.insert(0, '/home/claude/studio/tools'); from sfxmix import mix
S = {x['id']: x['start'] for x in json.load(open('timing.json'))}
C = [('impact', 0.0, -10, 0, False)]
for i, (k, t) in enumerate(S.items()):
    if t > 0: C.append(('whoosh', t - .12, -18, (-.3, .3)[i % 2]))
for k, ts in (('s2', [3.3]), ('s3', [.4, .8, 1.2, 3.25]), ('s4', [0, 3.86]), ('s5', [0, .4]), ('s6', [0, 4.39, 5.8, 10.38]), ('s7', [3.39]), ('s8', [1.9, 3.5]), ('s9', [0, 5.07, 5.99, 7.19, 7.99, 9.49])):
    for j, t in enumerate(ts): C.append(('pop', S[k] + t, -15, (-.4, .4, 0)[j % 3], True, 1 + .06 * (j % 4)))
for k, t in (('s4', 2.96), ('s8', 2.6), ('s9', .6), ('s6', 6.79)): C.append(('click3', S[k] + t, -13, 0))
mix('vo48_tight.wav', C, 74.5, 'mix.wav')
