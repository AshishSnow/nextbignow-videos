"""Cover: same price, packet cut short"""
from pk_kit import *
s=skia.Surface(W,H); c=s.getCanvas(); p=skia.Paint(); p.setShader(skia.GradientShader.MakeRadial(skia.Point(1250,520),1300,[skia.Color(60,210,255),skia.Color(10,60,190)])); c.drawPaint(p)
c.save(); c.translate(1250,520)
for i in range(24): c.rotate(15); c.drawPath(skia.Path.Polygon([skia.Point(0,0),skia.Point(1700,-110),skia.Point(1700,110)],True),P(WHITE,.07))
c.restore()
# old length ghost + today's packet, torn end with biscuits falling out
c.save(); c.translate(1130,610); c.rotate(-7)
z=S(WHITE,9,.95); z.setPathEffect(skia.DashPathEffect.Make([34,22],0)); c.drawPath(rrect(-760,-190,1520,380,26),z)
c.save(); t=skia.Path(); t.moveTo(-800,-240); t.lineTo(120,-240)
for i in range(9): t.lineTo(120+(70 if i%2==0 else 0),-240+(i+1)*53)
t.lineTo(-800,240); t.close(); c.clipPath(t,True); pack(c,0,0,1520,'',h=380,name=' ',hue=(214,24,40)); text(c,'PARLE-G',-318,64,'xb',182,WHITE); c.restore()
for x,y,w,r in ((330,-40,250,18),(520,90,230,-24),(640,-90,190,40)): bis(c,x,y,w,r)
c.restore()
fat(c,'₹5 WAHI.',70,235,215,WHITE,30); fat(c,'BISCUIT AADHE!',70,1015,172,GOLD,28)
coin(c,1690,215,165,'₹5'); 
c.drawPath(rrect(74,300,290,88,16),P((12,8,20))); text(c,'OOPS',219,342,'xb',34,YEL,track=3); text(c,'MY BUSINESS',219,372,'xb',22,WHITE,track=2)
s.makeImageSnapshot().save('final/ParleG-Cover.png',skia.kPNG)
