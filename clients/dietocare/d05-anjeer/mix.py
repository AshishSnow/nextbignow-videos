import sys, json; sys.path.insert(0, '/home/claude/studio/tools'); from sfxmix import mix
S = {x['id']: x['start'] for x in json.load(open('timing.json'))}
C = [('chime', 0.05, -16, 0)]
for i, (k, t) in enumerate(S.items()):
    if t > 0: C.append(('whoosh', t - .12, -19, (-.3, .3)[i % 2]))
C += [('pop', S['s2'] + 3.64, -15, 0, True), ('pop', S['s3'] + 2.82, -15, 0, True), ('chime', S['s4'] + 1.91, -15, 0, True), ('pop', S['s4'] + 3.64, -15, 0, True),
      ('pop', S['s5'] + .9, -15, -.3, True), ('pop', S['s5'] + 2.87, -15, .3, True), ('pop', S['s5'] + 6.67, -15, 0, True), ('click3', S['s6'] + 1.3, -13, 0, False), ('pop', S['s6'] + 3.4, -15, 0, True)]
for j, t in enumerate((1.33, 2.91, 4.17)): C.append(('pop', S['s7'] + t, -15, (-.3, .3, 0)[j], True, 1 + .06 * j))
mix('vo48_tight.wav', C, 45.7, 'mix.wav')
