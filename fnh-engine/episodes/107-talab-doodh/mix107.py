import sys, json; sys.path.insert(0, '/home/claude/studio/tools'); from sfxmix import mix
S = {x['id']: x['start'] for x in json.load(open('timing.json'))}
C = [('impact', 0.0, -10, 0, False)]
for i, (k, t) in enumerate(S.items()):
    if t > 0: C.append(('whoosh', t - .12, -18, (-.3, .3)[i % 2]))
C += [('pop', S['s2'] + 1.7, -15, -.3, True), ('pop', S['s2'] + 3.4, -15, .3, True), ('pop', S['s2'] + 5.4, -15, 0, True), ('pop', S['s2'] + 7.9, -15, .3, True),
      ('click3', S['s3'] + .9, -13, 0, False), ('pop', S['s3'] + 3.85, -15, .3, True), ('chime', S['s3'] + 6.6, -15, 0, True),
      ('impact', S['s5'] + 2.05, -12, 0, False), ('chime', S['s5'] + 3.4, -14, 0, True), ('pop', S['s6'] + 3.87, -15, 0, True), ('pop', S['s6'] + 5.93, -15, 0, True), ('chime', S['s7'] + .2, -15, 0, True)]
mix('vo48_tight.wav', C, 46.8, 'mix.wav')
