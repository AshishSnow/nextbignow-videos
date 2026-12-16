import sys, json; sys.path.insert(0, '/home/claude/studio/tools'); from sfxmix import mix
S = {x['id']: x['start'] for x in json.load(open('timing.json'))}
C = [('chime', 0.05, -16, 0)]
for i, (k, t) in enumerate(S.items()):
    if t > 0: C.append(('whoosh', t - .12, -19, (-.3, .3)[i % 2]))
for j in range(3): C.append(('pop', S['s2'] + .8 + .2 * j, -15, (-.3, 0, .3)[j], True, 1 + .06 * j))
C += [('pop', S['s2'] + 3.9, -15, 0, True), ('pop', S['s3'] + 2.6, -15, -.3, True), ('pop', S['s3'] + 3.9, -15, .3, True),
      ('impact', S['s4'] + 1.5, -14, 0, False), ('click3', S['s5'] + 1.9, -13, 0, False)]
for j in range(4): C.append(('pop', S['s5'] + 3.3 + .2 * j, -15, (-.3, -.1, .1, .3)[j], True, 1 + .05 * j))
C += [('chime', S['s5'] + 5.1, -15, 0, True), ('pop', S['s6'] + 3.0, -15, 0, True), ('pop', S['s7'] + 1.0, -15, 0, True)]
mix('vo48_tight.wav', C, 32.0, 'mix.wav')
