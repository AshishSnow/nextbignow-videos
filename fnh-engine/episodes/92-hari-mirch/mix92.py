import sys, json; sys.path.insert(0, '/home/claude/studio/tools'); from sfxmix import mix
S = {x['id']: x['start'] for x in json.load(open('timing.json'))}
C = [('impact', 0.0, -10, 0, False)]
for i, (k, t) in enumerate(S.items()):
    if t > 0: C.append(('whoosh', t - .12, -18, (-.3, .3)[i % 2]))
for k, ts in (('s2', [3.6]), ('s3', [.9, 1.02, 1.14, 1.26, 1.38, 2.71]), ('s4', [1.53, 5.67]), ('s5', [2.2, 2.3, 2.4, 2.5, 5.17]), ('s6', [1.43]), ('s7', [1.52]), ('s8', [1.6, 3.4]), ('s9', [1.48]), ('s10', [.9, 1.1, 2.7, 3.0, 4.9, 8.5, 9.8]), ('s11', [1.25, 3.9]), ('s12', [1.17, 2.12, 3.19, 4.1])):
    for j, t in enumerate(ts): C.append(('pop', S[k] + t, -15, (-.4, .4, 0)[j % 3], True, 1 + .06 * (j % 4)))
C.append(('click3', S['s2'] + 4.2, -12, 0)); C.append(('chime', S['s9'] + 1.48, -15, 0)); C.append(('impact', S['s11'] + 3.9, -12, 0, False))
mix('vo48_tight.wav', C, 73.4, 'mix.wav')
