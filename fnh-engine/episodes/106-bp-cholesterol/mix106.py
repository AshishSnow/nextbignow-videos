import sys, json; sys.path.insert(0, '/home/claude/studio/tools'); from sfxmix import mix
S = {x['id']: x['start'] for x in json.load(open('timing.json'))}
C = [('impact', 0.0, -10, 0, False)]
for i, (k, t) in enumerate(S.items()):
    if t > 0: C.append(('whoosh', t - .12, -18, (-.3, .3)[i % 2]))
C += [('pop', S['s2'] + 2.4, -15, 0, True), ('click3', S['s2'] + 3.83, -13, 0, False), ('pop', S['s2'] + 4.95, -15, .3, True),
      ('pop', S['s3'] + 2.5, -15, .3, True), ('chime', S['s3'] + 7.54, -15, 0, True)]
for j in range(3): C.append(('pop', S['s4'] + 1.1 + .6 * j, -15, (-.4, 0, .4)[j], True, 1 + .06 * j))
C += [('whoosh', S['s4'] + 4.66, -17, .4), ('chime', S['s5'] + 2.76, -14, 0, True), ('pop', S['s5'] + 5.45, -15, 0, True), ('pop', S['s5'] + 10.6, -15, .3, True), ('pop', S['s5'] + 12.7, -15, 0, True),
      ('impact', S['s6'] + 1.2, -12, 0, False), ('pop', S['s6'] + 4.9, -15, 0, True), ('click3', S['s6'] + 6.6, -13, 0, False)]
for j, t in enumerate((1.3, 1.99, 2.52)): C.append(('pop', S['s7'] + t, -15, (-.4, 0, .4)[j], True, 1 + .06 * j))
mix('vo48_tight.wav', C, 65.9, 'mix.wav')
