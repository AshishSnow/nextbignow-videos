import sys, json; sys.path.insert(0, '/home/claude/studio/tools'); from sfxmix import mix
S = {x['id']: x['start'] for x in json.load(open('timing.json'))}
C = [('impact', 0.0, -10, 0, False)]
for i, (k, t) in enumerate(S.items()):
    if t > 0: C.append(('whoosh', t - .12, -18, (-.3, .3)[i % 2]))
for k, ts in (('s1b', [.3, .7, 1.1]), ('s2', [.3, .55, .8, 1.68, 5.86, 7.66, 9.84]), ('s3', [1.5, 1.8, 3.34]), ('s4', [0, 3.62, 5.48, 12.22, 15.11, 17.07, 19.22]), ('s5', [.3, 3.79]), ('s6', [1.36, 2.66, 4.36, 5.16])):
    for j, t in enumerate(ts): C.append(('pop', S[k] + t, -15, (-.4, .4, 0)[j % 3], True, 1 + .06 * (j % 4)))
for k, t in (('s3', 5.1), ('s4', 3.9), ('s5', 1.2), ('s5', 5.19)): C.append(('chime', S[k] + t, -16, 0))
mix('vo48_tight.wav', C, 72.9, 'mix.wav')
