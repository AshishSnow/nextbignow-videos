import sys, json; sys.path.insert(0, '/home/claude/studio/tools'); from sfxmix import mix
S = {x['id']: x['start'] for x in json.load(open('timing.json'))}
C = [('impact', 0.0, -10, 0, False)]
for i, (k, t) in enumerate(S.items()):
    if t > 0: C.append(('whoosh', t - .12, -18, (-.3, .3)[i % 2]))
C += [('whoosh', S['s2'] + 2.1, -19, .3), ('whoosh', S['s2'] + 4.6, -19, -.3), ('pop', S['s2'] + 4.6, -15, -.3, True),
      ('impact', S['s3'], -11, 0, False), ('chime', S['s3'] + .3, -14, 0, True),
      ('pop', S['s4'] + .3, -15, .3, True), ('whoosh', S['s4'] + 2.5, -19, .3), ('pop', S['s4'] + 5.7, -15, 0, True), ('whoosh', S['s4'] + 6.3, -19, -.3),
      ('pop', S['s5'] + 2.2, -15, 0, True), ('pop', S['s5'] + 3.3, -15, 0, True), ('whoosh', S['s5'] + 5.1, -19, .3),
      ('pop', S['s6'] + 1.4, -15, -.3, True), ('pop', S['s6'] + 2.3, -15, .3, True), ('pop', S['s6'] + 3.6, -15, 0, True),
      ('click3', S['s7'] + .2, -13, 0, False), ('whoosh', S['s7'] + 2.8, -19, .3), ('pop', S['s7'] + 5.6, -15, 0, True), ('chime', S['s8'] + 2.1, -14, 0, True)]
mix('vo48_tight.wav', C, 52.0, 'mix.wav')
