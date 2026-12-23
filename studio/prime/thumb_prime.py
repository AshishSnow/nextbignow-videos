from prime_kit import *
s=skia.Surface(W,H); c=s.getCanvas(); stage(c,1,(20,96,236)); 
bt(c,0,1390,560,980,7,1,WHITE); [bt(c,i,x,760,560,r,.0+.42) for i,x,r in ((1,1080,-9),(2,1740,14))]; bt(c,0,1390,560,980,7)
text(c,'PRIME',70,330,'xb',290,WHITE,align='l'); text(c,'KAHAN GAYI?',74,490,'xb',122,YEL,align='l')
text(c,'₹10,000',74,690,'xb',130,WHITE,align='l'); strike(c,60,630,650,1,RED,18)
p=rrect(66,745,620,260,22); shadow(c,p,24,16,.5); c.drawPath(p,P(YEL)); text(c,'₹33',376,955,'xb',250,(200,16,40))
brand(c); s.makeImageSnapshot().save('final/Prime-Cover.png',skia.kPNG)
