import sys, json; sys.path.insert(0, '/home/claude/studio/tools'); from sfxmix import mix
TL = {x['id']: x['start'] for x in json.load(open('timing.json'))}
C = []
for i, (k, t) in enumerate(TL.items()):
    if t > 0: C.append(('whoosh', t - .12, -18, (-.3, .3)[i % 2]))
S = TL
pops = [('s1b', [.15, .53, .91, 1.29]), ('s2', [0, 1.6, 5.79, 5.94, 6.09, 6.24, 6.39]), ('s3', [.2, 4.07, 5.97]), ('s4', [0, 1.9, 4.12, 8.37]),
        ('s5', [0, 2.25, 5.8, 12.35]), ('s6', [0, 2.2, 6.54]), ('s7', [0, 3.38, 4.98]), ('s8', [1.36, 3.16, 4.89, 6.79])]
for k, ts in pops:
    for j, t in enumerate(ts): C.append(('pop', S[k] + t, -15, (-.4, .4, 0)[j % 3], True, 1 + .06 * (j % 4)))
for k, t in (('s3', 6.47), ('s4', 2.3), ('s4', 9.67), ('s8', 1.66), ('s8', 3.46), ('s8', 5.19), ('s8', 7.09)): C.append(('chime', S[k] + t, -16, 0))
for k, t in (('s4', 5.99), ('s4', 6.79), ('s4', 7.42), ('s2', 7.6), ('s2', 8.1)): C.append(('cardSlide3', S[k] + t, -16, .2))
C.append(('impact', 0.0, -9, 0, False)); C.append(('click3', S['s5'] + 9.46, -12, .3))
C.append(('whoosh', S['s5'] + 9.5, -15, .5))
mix('vo48_tight.wav', C, 82.3, 'mix.wav')
