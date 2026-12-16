import sys; sys.path.insert(0, '/home/claude/studio/tools'); from sfxmix import mix
C = [('whoosh', 3.63, -24, -.3), ('whoosh', 11.98, -24, .3), ('whoosh', 29.58, -24, -.3), ('whoosh', 42.78, -24, .3), ('chime', 49.25, -22, 0, True)]
mix('vo48_tight.wav', C, 53.4, 'mix.wav')
