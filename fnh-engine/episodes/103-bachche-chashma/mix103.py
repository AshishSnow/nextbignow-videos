import sys, json; sys.path.insert(0, '/home/claude/studio/tools'); from sfxmix import mix
S = {x['id']: x['start'] for x in json.load(open('timing.json'))}
C = [('impact', 0.0, -10, 0, False)]
for i, (k, t) in enumerate(S.items()):
    if t > 0: C.append(('whoosh', t - .12, -18, (-.3, .3)[i % 2]))
C += [('impact', S['s1'] + 3.3, -11, 0, False), ('pop', S['s1'] + 3.3, -15, 0, True), ('impact', S['s2'] + 1.3, -12, 0, False), ('pop', S['s2'] + 3.9, -15, 0, True),
      ('chime', S['s3'] + 3.2, -15, 0, True), ('pop', S['s4'] + 2.2, -15, -.3, True), ('pop', S['s4'] + 2.8, -15, .3, True), ('pop', S['s4'] + 10.3, -15, 0, True),
      ('pop', S['s5'] + 1.3, -15, 0, True), ('pop', S['s6'] + 2.6, -15, 0, True), ('pop', S['s7'] + 1.3, -15, 0, True), ('chime', S['s8'] + 1.43, -15, 0, True), ('pop', S['s8'] + 3.95, -15, 0, True), ('chime', S['s9'] + .2, -14, 0, True)]
mix('vo48_tight.wav', C, 58.6, 'mix.wav')
