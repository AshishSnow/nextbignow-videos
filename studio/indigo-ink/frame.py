import sys,json,numpy as np,cv2,skia
from paint import *; from people import person
W,H=1920,1080; d=load('p/gate.exr',W,H); P=json.load(open('p/gate.json')); ppl=[]
def add(k,kind,ph,face,bag=True,sh=1,sc=1.0,eps=.25):
    (x,y,z),(x2,y2,_)=P[k]; h=(y-y2)*1.02*sc; ppl.append(dict(img=person(h,kind,ph,face,bag),x=x,y=y,z=z,sh=sh,eps=eps))
for k,kind,ph,f in(('r1_2',0,.2,-1),('r1_5',1,.3,-1),('r1_8',4,.15,-1),('r0_1',2,.22,1),('r0_4',5,.3,1),('r0_7',6,.18,1)): add(k,kind,ph,f,sh=0)
add('r0_9',3,.1,1,False,0)
add('g4',2,.2,-1); add('g0',5,.32,-1); add('g1',3,.15,-1,False); add('g6',1,.2,1); add('g7',6,.28,-1)
cl=((.575,.47,.62),(.10,.34,.24),(.93,.62,.20),(.74,.86,.18))
im,L=paint(d,sky(H,W,H*.60,3,cl),people=ppl)
# rough painted border: the wash stops before the paper does
y,x=np.mgrid[0:H,0:W].astype(np.float32); e=np.minimum(np.minimum(x,W-1-x),np.minimum(y,H-1-y))+6*noise(H,W,90,5,3)+2*noise(H,W,9,6,2); m=np.clip((e-26)/5,0,1); rim=np.clip(1-np.abs(e-36)/12,0,1)*.13; im=im*(1-rim[...,None]*np.float32([.9,.8,.5])); im=im*m[...,None]+paper(H,W,1)*(1-m[...,None])
a=np.ascontiguousarray(np.dstack([np.clip(im,0,255).astype(np.uint8),np.full((H,W),255,np.uint8)])); s=skia.Surface(a); c=s.getCanvas()
PF='/usr/share/fonts/truetype/google-fonts/Poppins-%s.ttf'; F=lambda n,z:skia.Font(skia.Typeface.MakeFromFile(PF%n),z)
def tt(n,x,y,h,col):
    i=cv2.imread(f'o/tt_{n}.png',-1)[...,3]; q=skia.Image.fromarray(np.dstack([np.zeros(i.shape+(3,),np.uint8),i]).copy(),skia.kRGBA_8888_ColorType,skia.kUnpremul_AlphaType); z=h/160; c.drawImageRect(q,skia.Rect.MakeXYWH(x-i.shape[1]*z/2,y-206*z,i.shape[1]*z,300*z),skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear),skia.Paint(ColorFilter=skia.ColorFilters.Blend(skia.Color(*col),skia.BlendMode.kSrcIn)))
tt('1a',1104,158,58,(74,44,34)); tt('1b',1104,256,86,(204,66,30))
def label(t,x,y,rot):
    c.save(); c.translate(x,y); c.rotate(rot); f=F('Medium',27); w=f.measureText(t)+44; r=skia.Rect.MakeXYWH(0,0,w,52); c.drawRect(r.makeOffset(4,6),skia.Paint(AntiAlias=True,Color=skia.Color(70,50,90,90),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,4))); c.drawRect(r,skia.Paint(AntiAlias=True,Color=skia.Color(253,247,230))); c.drawRect(r,skia.Paint(AntiAlias=True,Color=skia.Color(74,44,34),Style=skia.Paint.kStroke_Style,StrokeWidth=2.4)); c.drawString(t,22,36,f,skia.Paint(AntiAlias=True,Color=skia.Color(74,44,34))); c.restore()
label('Delhi Airport, 2026',1536,84,2)
f=F('Bold',25); w=f.measureText('OOPS MY BUSINESS'); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(76,964,w+44,48),24,24),skia.Paint(AntiAlias=True,Color=skia.Color(74,44,34))); c.drawString('OOPS MY BUSINESS',98,997,f,skia.Paint(AntiAlias=True,Color=skia.Color(253,245,226)))
s.flushAndSubmit(); cv2.imwrite('IndiGo-Watercolour-Style-Frame.jpg',a[...,2::-1],[1,95])
