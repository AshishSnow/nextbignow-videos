import sys, json; sys.path.insert(0, '/home/claude/studio/tools'); from sfxmix import mix
S = {x['id']: x['start'] for x in json.load(open('timing.json'))}
C = [('impact', 0.0, -10, 0, False), ('click3', 3.01, -12, .3)]
for i, (k, t) in enumerate(S.items()):
    if t > 0: C.append(('whoosh', t - .12, -18, (-.3, .3)[i % 2]))
for k, ts in (('s2', [.2, .35, .5, .65, .8, 2.1]), ('s3', [2.0, 4.62, 7.42, 7.72, 8.02, 8.32]), ('s5', [1.54, 2.44, 3.14, 4.34]), ('s6', [0, .1, .2, .3, .4, 2.71, 5.01]), ('s7', [0, 5.25]), ('s8', [0, .4, 5.7]), ('s9', [3.17, 4.36, 6.06, 7.66])):
    for j, t in enumerate(ts): C.append(('pop', S[k] + t, -15, (-.4, .4, 0)[j % 3], True, 1 + .06 * (j % 4)))
for k, t in (('s3', 2.6), ('s6', 1.5), ('s7', 7.67)): C.append(('click3', S[k] + t, -13, 0))
for k, t in (('s8', 6.2), ('s6', 2.71)): C.append(('chime', S[k] + t, -16, 0))
mix('vo48_tight.wav', C, 75.8, 'mix.wav')
