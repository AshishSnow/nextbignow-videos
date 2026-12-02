import sys, json; sys.path.insert(0, '/home/claude/studio/tools'); from sfxmix import mix
S = {x['id']: x['start'] for x in json.load(open('timing.json'))}
C = [('impact', 0.0, -10, 0, False)]
for i, (k, t) in enumerate(S.items()):
    if t > 0: C.append(('whoosh', t - .12, -18, (-.3, .3)[i % 2]))
for k, ts in (('s1', [2.78, 7.46]), ('s2', [3.3, 3.45, 3.6, 3.75, 3.9]), ('s4', [3.07, 6.13]), ('s5', [0]), ('s6', [2.72]), ('s8', [.4, .8, 3.32, 5.1, 6.85]), ('s9', [.6, .95, 1.3, 1.65, 2.0])):
    for j, t in enumerate(ts): C.append(('pop', S[k] + t, -15, (-.4, .4, 0)[j % 3], True, 1 + .06 * (j % 4)))
for k, t in (('s4', 4.9), ('s5', 2.54)): C.append(('click3', S[k] + t, -13, 0))
mix('vo48_tight.wav', C, 67.7, 'mix.wav')
