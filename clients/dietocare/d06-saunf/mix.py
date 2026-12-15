import sys, json; sys.path.insert(0, '/home/claude/studio/tools'); from sfxmix import mix
S = {x['id']: x['start'] for x in json.load(open('timing.json'))}
C = [('chime', 0.05, -16, 0)]
for i, (k, t) in enumerate(S.items()):
    if t > 0: C.append(('whoosh', t - .12, -19, (-.3, .3)[i % 2]))
C += [('pop', S['s2'] + 4.04, -15, -.3, True), ('pop', S['s2'] + 4.7, -15, .3, True), ('pop', S['s3'] + 2.64, -15, 0, True),
      ('pop', S['s4'] + 3.0, -15, 0, True), ('click3', S['s4'] + 4.2, -13, 0, False), ('pop', S['s4'] + 6.0, -15, 0, True),
      ('impact', S['s5'] + .6, -14, 0, False), ('chime', S['s5'] + 1.44, -15, 0, True), ('pop', S['s7'] + 1.0, -15, 0, True)]
mix('vo48_tight.wav', C, 31.2, 'mix.wav')
