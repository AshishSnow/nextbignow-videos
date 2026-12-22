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
B=skia.Image.MakeFromEncoded(skia.Data.MakeFromFileName('img/bottles_cut.png')); HQ=skia.SamplingOptions(skia.CubicResampler.Mitchell())
def bottles(c,cx,cy,h):
    w=h*B.width()/B.height(); p=skia.Paint(); p.setImageFilter(skia.ImageFilters.DropShadow(0,24,26,26,skia.Color(0,0,0,150))); c.drawImageRect(B,skia.Rect.MakeXYWH(cx-w/2,cy-h/2,w,h),HQ,p)
def ph(c,n,cx,cy,w,r):
    im=still(f'img/{n}_up.png'); h=w*im.height()/im.width(); c.save(); c.translate(cx,cy); c.rotate(r); p=rrect(-w/2-16,-h/2-16,w+32,h+32,10); shadow(c,p,34,28,.6); c.drawPath(p,P(WHITE)); c.drawImageRect(im,skia.Rect.MakeXYWH(-w/2,-h/2,w,h),HQ); c.restore()
s=skia.Surface(W,H); c=s.getCanvas(); stage(c,1,(214,24,60)); bottles(c,560,540,940); text(c,'₹10,000',1420,440,'xb',210,WHITE); c.drawLine(1040,372,1800,372,S(YEL,16)); text(c,'₹33',1420,800,'xb',330,YEL,glow=SAF); done(s)
s,c=base(40957,4,.3); ph(c,'duo',960,470,1180,-2); chip(c,'PEHLE DUSHMAN, PHIR PARTNER',960,930,1,YEL,INK,60); done(s)
s,c=base(49350,3,.12,'l'); text(c,'EK AADMI KO',110,360,'xb',90,WHITE,align='l'); text(c,'SIRF 3',110,620,'xb',270,YEL,align='l',glow=SAF); text(c,'BOTTLE',110,760,'xb',120,WHITE,align='l'); done(s)
s,c=base(4262,3,.3); text(c,'ARSENAL',960,330,'xb',130,WHITE); text(c,'BARCELONA',960,480,'xb',130,WHITE); text(c,'BAYERN MUNICH',960,630,'xb',130,WHITE); chip(c,'SAB KE SAATH PRIME',960,840,1,YEL,INK,60); done(s)
s=skia.Surface(W,H); c=s.getCanvas(); stage(c,1,(236,50,140)); ph(c,'can',560,540,860,-3); text(c,'KAI SCHOOLS',1450,400,'xb',110,WHITE); text(c,'NE ROK',1450,560,'xb',150,YEL); text(c,'LAGA DI',1450,710,'xb',150,YEL); done(s)
s,c=base(14991,3,.45); text(c,'UK MEIN KAMAI',960,240,'xb',74,WHITE)
for x,hh,v,l,col in ((640,560,'£112M','2023',GRN),(1280,560*32.8/112.2,'£33M','2024',RED)): c.drawRect(skia.Rect.MakeXYWH(x-150,930-hh,300,hh),P(col)); text(c,v,x,930-hh-26,'xb',80,WHITE); text(c,l,x,1000,'b',44,WHITE)
text(c,'−71%',1280,560,'xb',150,YEL,glow=RED); done(s)
sh=skia.Surface(1920,1640); d=sh.getCanvas(); d.clear(skia.Color(14,16,28))
for i,im in enumerate(O): d.drawImageRect(im,skia.Rect.MakeXYWH(10+(i%2)*955,10+(i//2)*543,945,532),HQ)
sh.makeImageSnapshot().save('final/prime-style-frames.png',skia.kPNG)
