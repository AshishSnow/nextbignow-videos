exec(open('/home/claude/dragon/ds.py').read())
T = 1.0
im = abyss(T, .8); im = snow(im, T)
src = grade(cover(clip('3786', T), 840, 840, 1.3), (.22, .55, .62), .7, 1.35); lens(im, src, CX, 1080, 420, T=T)
put(im, worm(T, 900, 420), CX, 1150, 1.0, 1.0)
glow_add(im, CX + 60, 1000, 260, MAG, 1.0); put(im, dragonball(T, 300, cut=1.0, layers=20, nb=70), CX + 60, 1000, 1.0, .62)
put_text(im, 'THIS WORM HAS', CX, 440, 84, WHITE, track=1)
put_text(im, 'DRAGON BALLS', CX, 570, 116, TEAL, glow=1.2, track=1)
logo(im); Image.fromarray(finish(im)).save(D + '/out/thumb.jpg', quality=94)
