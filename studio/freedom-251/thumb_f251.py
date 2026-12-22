from f251 import *
s=skia.Surface(W,H); c=s.getCanvas(); stage(c,1,(190,24,40)); 
c.save(); c.rotate(7,1420,560); dissolve(c,1400,560,960,.27,1.0); c.restore()
text(c,'₹251 KA',70,330,'xb',210,YEL,align='l',glow=(120,0,0)); text(c,'PHONE',70,540,'xb',230,WHITE,align='l'); chip(c,'KAHAN GAYAB?',70,730,1,WHITE,hx('#B0121F'),94,align='l')
text(c,'7 CRORE LOGON NE NAAM LIKHAYA',74,900,'xb',46,WHITE,align='l'); 
s.makeImageSnapshot().save('final/thumb.png',skia.kPNG)
