import sys, json; sys.path.insert(0, '/home/claude/studio/tools'); from sfxmix import mix
S = {x['id']: x['start'] for x in json.load(open('timing.json'))}
C = [('impact', 0.0, -10, 0, False)]
for i, (k, t) in enumerate(S.items()):
    if t > 0: C.append(('whoosh', t - .12, -18, (-.3, .3)[i % 2]))
for k, ts in (('s2', [10.53]), ('s3', [3.45, 5.65]), ('s4', [6.15, 7.6]), ('s5', [6.37])):
    for j, t in enumerate(ts): C.append(('pop', S[k] + t, -15, (-.4, .4, 0)[j % 3], True, 1 + .06 * (j % 4)))
C += [('click3', S['s2'] + 1.1, -14, 0, False), ('click3', S['s3'] + 1.3, -13, 0, False), ('impact', S['s4'] + 12.08, -8, 0, False), ('impact', S['s5'] + .9, -12, 0, False), ('chime', S['s5'] + 3.73, -14, 0, True), ('chime', S['s6'] + .2, -14, 0, True)]
mix('vo48_tight.wav', C, 57.1, 'mix.wav')
