import sys, json; sys.path.insert(0, '/home/claude/studio/tools'); from sfxmix import mix
S = {x['id']: x['start'] for x in json.load(open('timing.json'))}
C = [('chime', 0.05, -16, 0)]
for i, (k, t) in enumerate(S.items()):
    if t > 0: C.append(('whoosh', t - .12, -19, (-.3, .3)[i % 2]))
for k, ts in (('s1', [3.53]), ('s2', [.16, .89, 3.91]), ('s3', [.12, .24, .36, 1.08, 4.16]), ('s4', [1.1, 2.75]), ('s5', [.86, 1.98, 3.41, 6.38, 7.14]), ('s6', [1.25, 3.1]), ('s7', [1.25, 2.03, 2.74, 3.63, 4.76])):
    for j, t in enumerate(ts): C.append(('pop', S[k] + t, -15, (-.4, .4, 0)[j % 3], True, 1 + .06 * (j % 4)))
mix('vo48_tight.wav', C, 45.6, 'mix.wav')
