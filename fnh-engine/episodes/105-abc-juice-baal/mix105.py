import sys, json; sys.path.insert(0, '/home/claude/studio/tools'); from sfxmix import mix
S = {x['id']: x['start'] for x in json.load(open('timing.json'))}
C = [('impact', 0.0, -10, 0, False)]
for i, (k, t) in enumerate(S.items()):
    if t > 0: C.append(('whoosh', t - .12, -18, (-.3, .3)[i % 2]))
for j, t in enumerate((2.77, 3.44, 4.07, 4.74, 5.38)): C.append(('pop', S['s2'] + t, -15, (-.4, .4, 0)[j % 3], True, 1 + .06 * j))
C += [('pop', S['s3'] + 2.3, -15, .3, True), ('chime', S['s3'] + 4.77, -15, 0, True), ('pop', S['s4'] + 2.89, -15, 0, True), ('pop', S['s5'] + 2.05, -15, 0, True), ('pop', S['s6'] + 2.22, -15, 0, True),
      ('click3', S['s7'] + 2.9, -14, 0, False), ('impact', S['s7'] + 4.3, -13, 0, False), ('pop', S['s7'] + 5.46, -15, .3, True), ('impact', S['s7'] + 7.5, -13, 0, False),
      ('pop', S['s8'] + 2.15, -15, 0, True), ('impact', S['s9'] + 2.0, -12, 0, False), ('chime', S['s9'] + 7.19, -14, 0, True), ('chime', S['s10'] + .2, -15, 0, True)]
mix('vo48_tight.wav', C, 55.8, 'mix.wav')
