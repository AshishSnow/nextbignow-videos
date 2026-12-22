from f251 import *
import subprocess
def fr(id,ss):
    raw=subprocess.run(['ffmpeg','-nostdin','-v','error','-ss',str(ss),'-i',f'clips/v{id}.mp4','-frames:v','1','-vf','scale=1920:1080:force_original_aspect_ratio=increase:flags=lanczos,crop=1920:1080,eq=saturation=1.25:contrast=1.08','-f','rawvideo','-pix_fmt','bgra','-'],capture_output=True).stdout
    return skia.Image.fromarray(np.frombuffer(raw,np.uint8).reshape(1080,1920,4).copy(),skia.kBGRA_8888_ColorType)
def base(id,ss,dark=.25,side=None):
    s=skia.Surface(W,H); c=s.getCanvas(); c.drawImage(fr(id,ss),0,0); c.drawRect(skia.Rect.MakeXYWH(0,0,W,H),P(BLACK,dark))
    if side:
        p=skia.Paint(); a,b=((0,1150) if side=='l' else (W,770)); p.setShader(skia.GradientShader.MakeLinear([skia.Point(a,0),skia.Point(b,0)],[skia.Color(4,8,24,225),skia.Color(4,8,24,0)])); c.drawPaint(p)
    return s,c
def cab(c,x,y,s,col=(40,150,255),a=1):
    c.save(); c.translate(x,y); c.scale(s,s); c.drawPath(rrect(-60,-24,120,30,10),P(col,a)); p=skia.Path.Polygon([skia.Point(-38,-24),skia.Point(-24,-50),skia.Point(24,-50),skia.Point(42,-24)],True); c.drawPath(p,P(col,a)); c.drawPath(skia.Path.Polygon([skia.Point(-30,-26),skia.Point(-20,-44),skia.Point(-2,-44),skia.Point(-2,-26)],True),P((214,238,255),a)); c.drawPath(skia.Path.Polygon([skia.Point(3,-26),skia.Point(3,-44),skia.Point(20,-44),skia.Point(33,-26)],True),P((214,238,255),a)); c.drawRect(skia.Rect.MakeXYWH(-10,-59,20,9),P(YEL,a))
    for q in (-34,34): c.drawCircle(q,8,13,P((16,18,28),a)); c.drawCircle(q,8,5,P((190,196,210),a))
    c.restore()
O=[]
def done(s): grain(s.getCanvas()); brand(s.getCanvas()); O.append(s.makeImageSnapshot())
s,c=base(42039,6,.12); p=rrect(1130,190,640,250,34); shadow(c,p,34,26,.6); c.drawPath(p,P((246,248,255),.96)); text(c,'DRIVER APP',1180,262,'b',28,(90,100,130),align='l',track=3); text(c,'Return to hub',1180,350,'xb',70,INK,align='l'); text(c,'17 April 2025',1180,402,'b',28,(90,100,130),align='l'); done(s)
s,c=base(47958,8,.38); text(c,'6,400 KA LOAN',960,330,'xb',84,WHITE); text(c,'1,696',960,640,'xb',330,YEL,glow=SAF); text(c,'TAXI KABHI KHAREEDI HI NAHI GAYIN',960,760,'xb',60,WHITE); done(s)
s,c=base(45780,2.2,.1,'r'); text(c,'₹26 LAKH',1780,330,'xb',150,WHITE,align='r'); text(c,'EK GOLF SET',1780,420,'xb',64,YEL,align='r'); text(c,'=',1500,560,'xb',120,WHITE); cab(c,1330,740,2.1); cab(c,1640,740,2.1); text(c,'2 TAXI',1780,890,'xb',90,WHITE,align='r'); done(s)
s,c=base(22255,6,.3,'l')
for i,(l,v,col) in enumerate((('GAADI KA PAISA','₹50 CRORE',BLUE),('USI DIN, TEESRI COMPANY','₹50 CRORE',VIO),('3 DIN BAAD, EK FLAT','₹42.94 CRORE',RED))):
    y=170+i*280; p=rrect(120,y,760,200,22); shadow(c,p,26,20,.5); c.drawPath(p,P(WHITE)); c.drawPath(rrect(120,y,18,200,9),P(col)); text(c,l,180,y+70,'b',34,(90,100,130),align='l'); text(c,v,180,y+155,'xb',74,INK,align='l')
    if i<2: arrow_line(c,480,480.1,y+240,0,WHITE) if False else c.drawLine(500,y+205,500,y+275,S(YEL,10))
text(c,'= 355 TAXI',1010,900,'xb',110,YEL,align='l',glow=SAF); done(s)
s,c=base(23551,5,.18,'l'); text(c,'30,000',110,330,'xb',210,WHITE,align='l'); text(c,'CARS KA ORDER',118,410,'xb',56,YEL,align='l'); text(c,'2-3',110,720,'xb',260,RED,align='l',glow=RED); text(c,'MAZDOOR',118,810,'xb',64,WHITE,align='l'); done(s)
s,c=base(46977,12,.3)
for x,r in ((620,-5),(1300,4)):
    c.save(); c.translate(x,540); c.rotate(r); p=rrect(-270,-350,540,700,6); shadow(c,p,34,26,.6); c.drawPath(p,P((252,249,240))); text(c,'LOAN: REGULAR',0,-240,'sers',44,INK)
    for i in range(7): c.drawRect(skia.Rect.MakeXYWH(-210,-170+i*42,420 if i%3<2 else 260,9),P((190,186,176)))
    c.rotate(-12); c.drawPath(rrect(-235,150,470,104,8),S(RED,9)); text(c,'HUMNE NAHI DI',0,220,'xb',50,RED); c.restore()
done(s)
sh=skia.Surface(1920,1640); d=sh.getCanvas(); d.clear(skia.Color(14,16,28))
for i,im in enumerate(O): d.drawImageRect(im,skia.Rect.MakeXYWH(10+(i%2)*955,10+(i//2)*543,945,532),skia.SamplingOptions(skia.CubicResampler.Mitchell()))
sh.makeImageSnapshot().save('final/blusmart-style-frames.png',skia.kPNG)
