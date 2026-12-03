import sys, json; sys.path.insert(0, '/home/claude/studio/tools'); from sfxmix import mix
S = {x['id']: x['start'] for x in json.load(open('timing.json'))}
C = [('impact', 0.0, -10, 0, False)]
for i, (k, t) in enumerate(S.items()):
    if t > 0: C.append(('whoosh', t - .12, -18, (-.3, .3)[i % 2]))
for k, ts in (('s2', [3.47, 4.9, 5.05, 5.2]), ('s3', [0, 1.62, 2.42, 5.37]), ('s4', [1.0]), ('s5', [.4, .58, .76, 2.27, 4.37]), ('s6', [.2, .5, .8, 2.26, 3.83, 5.89]), ('s7', [2.79, 5.63, 5.93]), ('s8', [1.3, 2.3, 4.5])):
    for j, t in enumerate(ts): C.append(('pop', S[k] + t, -15, (-.4, .4, 0)[j % 3], True, 1 + .06 * (j % 4)))
for k, t in (('s6', 7.6), ('s6', 7.8), ('s8', 6.16)): C.append(('click3', S[k] + t, -13, 0))
C.append(('chime', S['s5'] + 5.69, -15, 0))
mix('vo48_tight.wav', C, 60.4, 'mix.wav')
