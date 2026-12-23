"""YouTube cover v2: bottle breaking into pieces + price crash"""
from prime_kit import *
import cv2, sys
rng=np.random.default_rng(5)
def bottle_layer(i,h,rot,cx,cy):
    s=skia.Surface(W,H); q=s.getCanvas(); g=im(f'b{i}'); w=h*g.width()/g.height(); q.translate(cx,cy); q.rotate(rot); q.drawImageRect(g,skia.Rect.MakeXYWH(-w/2,-h/2,w,h),MIP,skia.Paint()); return s
def shatter(c,i,h,rot,cx,cy,y0,y1,drift=(620,-300),cell=20):
    """solid below y1, gone above y0; loose squares fly up and right"""
    src=bottle_layer(i,h,rot,cx,cy).makeImageSnapshot(); a=src.toarray(); al=a[...,3]
    for y in range(0,H,cell):
        for x in range(0,W,cell):
            if al[y:y+cell,x:x+cell].max()<30: continue
            u=1+((cx+45)-(x-.16*(cy-y))-.10*(y-cy))/210+rng.normal(0,.16)      # diagonal break line
            r=skia.Rect.MakeXYWH(x,y,cell,cell)
            if u>=1: c.drawImageRect(src,r,skia.Rect.MakeXYWH(x,y,cell+.6,cell+.6),skia.SamplingOptions()); continue
            d=(1-max(u,-.35)); 
            if rng.random()<.22*d: continue
            k=d**1.7; z=cell*(1-.35*d)*rng.uniform(.8,1.5); c.save(); c.translate(x+cell/2+drift[0]*k*rng.uniform(.35,1.1),y+cell/2+drift[1]*k*rng.uniform(.2,1.1)); c.rotate(rng.uniform(-60,60)*d); c.drawImageRect(src,r,skia.Rect.MakeXYWH(-z/2,-z/2,z,z),skia.SamplingOptions(skia.FilterMode.kLinear)); c.restore()
def fat(c,s,x,y,sz,col,rot=0,ow=26,out=(12,8,20)):
    """extra-bold word with a thick outline and hard drop shadow"""
    f=font('xb',sz) if 'font' in globals() else K.font('xb',sz); b=skia.TextBlob.MakeFromString(s,f); c.save(); c.translate(x,y); c.rotate(rot)
    for dx,dy in ((9,13),(0,0)):
        p=P(out); p.setStyle(skia.Paint.kStrokeAndFill_Style); p.setStrokeWidth(ow); p.setStrokeJoin(skia.Paint.kRound_Join); c.drawTextBlob(b,dx,dy,p)
    c.drawTextBlob(b,0,0,P(col)); c.restore(); return f.measureText(s)
s=skia.Surface(W,H); c=s.getCanvas()
bg=cv2.GaussianBlur(cv2.imread('work/bgA.png'),(0,0),16); g=cv2.cvtColor(bg,cv2.COLOR_BGR2GRAY).astype(np.float32)/255
yy,xx=np.mgrid[0:H,0:W]; d=np.hypot((xx-1330)/1250,(yy-520)/820); m=np.clip(1.15-d,0,1)[...,None]
dark=np.array([20,4,96],np.float32); hot=np.array([40,70,255],np.float32); col=(dark+(hot-dark)*m)*(.72+.55*g[...,None])
im_=np.dstack([np.clip(col,0,255).astype(np.uint8),np.full((H,W),255,np.uint8)]); c.drawImage(skia.Image.fromarray(im_.copy(),skia.kBGRA_8888_ColorType),0,0)
q=P((255,225,120),.75); q.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,110)); c.drawOval(skia.Rect.MakeXYWH(1080,120,560,860),q)
shatter(c,0,1080,9,1330,556,60,520,cell=18)
fat(c,'PRIME',70,285,290,WHITE); fat(c,'GAYAB?',74,490,206,(255,222,40))
wd=fat(c,'₹10,000',84,665,150,WHITE,ow=20); 
for w_,co in ((28,(12,8,20)),(14,(255,40,50))): c.drawLine(60,632,84+wd+26,592,S(co,w_))
c.save(); c.translate(420,885); c.rotate(-4); p=rrect(-345,-128,690,256,30); shadow(c,p,30,22,.6); c.drawPath(p,P((255,222,40))); c.drawPath(p,S((12,8,20),12)); c.restore()
f=K.font('xb',270) if hasattr(K,'font') else font('xb',270); w3=f.measureText('₹33'); c.save(); c.translate(420,885); c.rotate(-4); c.drawTextBlob(skia.TextBlob.MakeFromString('₹33',f),-w3/2,95,P((214,10,34))); c.restore()
c.drawPath(rrect(1610,30,280,84,16),P((12,8,20))); text(c,'OOPS',1750,70,'xb',34,YEL,track=3); text(c,'MY BUSINESS',1750,100,'xb',22,WHITE,track=2)
s.makeImageSnapshot().save('final/Prime-Cover.png',skia.kPNG)
