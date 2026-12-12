import sys, json; sys.path.insert(0, '/home/claude/studio/tools'); from sfxmix import mix
S = {x['id']: x['start'] for x in json.load(open('timing.json'))}
C = [('impact', 0.0, -10, 0, False)]
for i, (k, t) in enumerate(S.items()):
    if t > 0: C.append(('whoosh', t - .12, -18, (-.3, .3)[i % 2]))
C += [('pop', S['s1'] + 2.0, -15, 0, True), ('click3', S['s2'] + 1.3, -13, 0, False), ('pop', S['s2'] + 3.8, -15, 0, True),
      ('pop', S['s3'] + 1.5, -15, -.3, True), ('pop', S['s3'] + 2.3, -15, .3, True), ('pop', S['s3'] + 4.2, -15, 0, True), ('chime', S['s3'] + 6.38, -15, 0, True),
      ('impact', S['s4'] + 3.3, -12, 0, False), ('chime', S['s4'] + 5.95, -14, 0, True), ('pop', S['s5'] + 2.25, -15, 0, True),
      ('chime', S['s6'] + .3, -16, 0, True), ('pop', S['s6'] + 1.5, -15, -.3, True), ('pop', S['s6'] + 1.8, -15, .3, True), ('pop', S['s6'] + 3.54, -15, 0, True)]
for j, t in enumerate((.94, 1.88, 2.56, 3.16)): C.append(('pop', S['s7'] + t, -15, (-.4, .4)[j % 2], True, 1 + .06 * j))
mix('vo48_tight.wav', C, 51.9, 'mix.wav')
