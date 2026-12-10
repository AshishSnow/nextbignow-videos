import sys, json; sys.path.insert(0, '/home/claude/studio/tools'); from sfxmix import mix
S = {x['id']: x['start'] for x in json.load(open('timing.json'))}
C = [('impact', 0.0, -10, 0, False)]
for i, (k, t) in enumerate(S.items()):
    if t > 0: C.append(('whoosh', t - .12, -18, (-.3, .3)[i % 2]))
for k, ts in (('s2', [.83, 1.85, 4.01, 6.25]), ('s3', [.99, 2.35, 4.61]), ('s4', [.94, 2.14]), ('s5', [1.02, 4.38, 7.13]), ('s6', [.9, 2.09, 3.88, 9.09]), ('s7', [.89, 2.07, 5.09]), ('s8', [4.59]), ('s9', [1.32, 1.94, 2.68, 3.3, 3.92, 4.4])):
    for j, t in enumerate(ts): C.append(('pop', S[k] + t, -15, (-.4, .4, 0)[j % 3], True, 1 + .06 * (j % 4)))
C.append(('click3', S['s5'] + 2.18 + 2.6, -12, 0, False)); C.append(('impact', S['s6'] + 6.44, -12, 0, False)); C.append(('impact', S['s8'] + 2.6, -12, 0, False)); C.append(('chime', S['s9'] + 4.4, -14, 0, True))
mix('vo48_tight.wav', C, 70.5, 'mix.wav')
