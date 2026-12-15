import sys, json; sys.path.insert(0, '/home/claude/studio/tools'); from sfxmix import mix
S = {x['id']: x['start'] for x in json.load(open('timing.json'))}
C = [('impact', 0.0, -10, 0, False)]
for i, (k, t) in enumerate(S.items()):
    if t > 0: C.append(('whoosh', t - .12, -18, (-.3, .3)[i % 2]))
for k, tn, sw, th in (('s5', .9, 5.75, 6.1), ('s6', 1.2, 4.5, 5.48), ('s7', 1.1, 4.9, 6.55), ('s8', 1.5, 5.9, 6.3), ('s9', 1.2, 6.0, 6.4), ('s10', 1.2, 8.6, 9.8)):
    C += [('pop', S[k] + tn, -15, -.3, True), ('impact', S[k] + sw, -13, 0, False), ('chime', S[k] + th, -15, .3, True)]
C += [('pop', S['s2'] + 3.1, -15, 0, True), ('click3', S['s3'] + 1.8, -13, 0, False), ('pop', S['s3'] + 3.4, -15, .3, True),
      ('pop', S['s4'] + 2.1, -15, 0, True), ('click3', S['s11'] + 1.3, -13, 0, False), ('chime', S['s11'] + 5.1, -14, 0, True)]
mix('vo48_tight.wav', C, 78.0, 'mix.wav')
