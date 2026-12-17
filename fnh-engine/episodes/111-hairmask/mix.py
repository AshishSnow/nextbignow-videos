import sys; sys.path.insert(0, '/home/claude/studio/tools'); from sfxmix import mix
C = [('whoosh', 9.6, -24, -.3), ('pop', 13.3, -20, -.3, True), ('pop', 17.9, -20, 0, True), ('pop', 25.3, -20, .3, True),
     ('whoosh', 37.75, -24, .3), ('whoosh', 42.8, -24, -.3), ('chime', 54.6, -22, 0, True)]
mix('vo48_tight.wav', C, 58.5, 'mix.wav')
