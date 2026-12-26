"""3D sprite layer: replaces the flat biscuit/coin/packet/sack/scale/chai/factory drawings of pk_kit with Blender renders."""
from f251 import PCOL
import pk_kit as Q, style as Y, doc_kit as K, cv2, os, math, numpy as np, skia
from pk_kit import *
S3=os.path.join(os.path.dirname(os.path.abspath(__file__)),'t3d','s'); _I={}
AN='/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'; _AT=skia.Typeface.MakeFromFile(AN)
def raw(n):
    i=cv2.imread(f'{S3}/{n}.png',-1)
    if i is None and os.environ.get('DRAFT'):
        import glob,re; b=re.match(r'(tum|coin[^_]+_|snap)',n).group(1); i=cv2.imread(sorted(glob.glob(f'{S3}/{b}*.png'))[0],-1)
    return i
def prem(i,con=1.05,sat=1.10):
    i=i.astype(np.float32); a=i[...,3:]/255; g=i[...,:3]; m=g.mean(2,keepdims=True); g=np.clip((m+(g-m)*sat-128)*con+128,0,255); return np.dstack([g*a,i[...,3]]).clip(0,255).astype(np.uint8).copy()
def sk(a): i=skia.Image.fromarray(a,skia.kBGRA_8888_ColorType,skia.kPremul_AlphaType); return i.withDefaultMipmaps() or i
def im(n,**k):
    if n not in _I: _I[n]=sk(prem(raw(n),**k))
    return _I[n]
def im_sh(n,dx,dy,bl,al):
    """sprite with baked soft drop shadow, padded"""
    key=(n,'sh')
    if key not in _I:
        a=prem(raw(n)); p=int(bl*3+dy); a=cv2.copyMakeBorder(a,p,p,p,p,cv2.BORDER_CONSTANT,value=(0,0,0,0)); m=a[...,3].astype(np.float32)/255; s=cv2.GaussianBlur(np.roll(np.roll(m,dy,0),dx,1),(0,0),bl)*al; o=a.astype(np.float32); o[...,3]+=s*255*(1-m); o[...,:3]+=np.array([26,8,20])*(s*(1-m))[...,None]; _I[key]=(sk(o.clip(0,255).astype(np.uint8)),p)
    return _I[key]
PLAIN=[False]
def bis(c,x,y,w,rot=0,a=1):
    if a<=0 or w<1: return
    i,p=im_sh('plain' if PLAIN[0] else 'bis',8,26,18,.42); z=w/818.; put(c,i,x,y,(900+2*p)*z,(620+2*p)*z,rot,a)
def tumble(c,x,y,w,ph,a=1,soft_=False):
    n='tum%02d'%(int(ph)%48)
    if soft_:
        if n+'s' not in _I: _I[n+'s']=sk(cv2.GaussianBlur(cv2.resize(prem(raw(n)),(210,210),interpolation=cv2.INTER_AREA),(0,0),2.6))
        put(c,_I[n+'s'],x,y,w*1.25,w*1.25,0,a); return
    put(c,im(n),x,y,w*1.25,w*1.25,0,a)
def lay(c,x,y,w,k=0,rot=0,a=1):
    z=w/800.; i=im('lay%d'%(k%3)); put(c,i,x,y,900*z,480*z,rot,a)
def pack(c,x,y,w,price='₹5',rot=0,a=1,h=None,hue=None,name=None):
    if a<=0 or w<1: return
    h=h or w*.33; r=w/h; rs=(1.7,2.2,2.8,3.5,4.4); q=min(rs,key=lambda v:abs(math.log(v/r))); name=name or 'PARLE-G'; hue=hue or (214,24,40); key=('p3',q,round(r,1),price,name,hue)
    if key not in _I:
        g=raw('pack%.1f'%q); a_=g[...,3]; ys,xs=np.where(a_>8); g=g[ys.min():ys.max()+1,xs.min():xs.max()+1]; W0=1100; H0=int(W0/r); g=cv2.resize(g,(W0,H0),interpolation=cv2.INTER_AREA)
        s=skia.Surface(W0,H0); d=s.getCanvas(); d.drawPaint(P((255,196,22)))
        for i in range(-20,60): d.drawPath(skia.Path.Polygon([skia.Point(i*58,0),skia.Point(i*58+26,0),skia.Point(i*58+26-H0*.35,H0),skia.Point(i*58-H0*.35,H0)],True),P((255,232,130),.75))
        d.drawRect(skia.Rect.MakeXYWH(0,H0*.20,W0,H0*.60),P(WHITE)); d.drawRect(skia.Rect.MakeXYWH(0,H0*.225,W0,H0*.55),P(hue)); f=skia.Font(_AT,min(H0*.44,(W0*.86-(H0*.62 if price else 0))/(_mw(name,100)/100))); wd=f.measureText(name); cx=W0*.5-(H0*.27 if price else 0); 
        d.drawString(name,cx-wd/2+3,H0*.5+f.getSize()*.40+4,f,P((90,0,10),.6)); d.drawString(name,cx-wd/2,H0*.5+f.getSize()*.40,f,P(WHITE))
        if price: R_=H0*.235; X=W0-W0*.045-R_*1.25; d.drawCircle(X,H0*.5,R_,P((255,226,20))); d.drawCircle(X,H0*.5,R_,S(INK,H0*.012)); f=skia.Font(_AT,min(R_*1.05,R_*1.5/(_mw(price,100)/100))); d.drawString(price,X-f.measureText(price)/2,H0*.5+f.getSize()*.40,f,P(INK))
        art=s.toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3].astype(np.float32); sh=g[...,:3].astype(np.float32).mean(2); md=np.median(sh[g[...,3]>200]); rel=sh/md; o=art*np.clip(rel,0,1.12)[...,None]**1.25; hi=np.clip((rel-1.06)*1.9,0,.85)[...,None]; o=o*(1-hi)+255*hi
        A=g[...,3:].astype(np.float32)/255; pd=70; o=np.dstack([o*A,g[...,3]]).clip(0,255).astype(np.uint8); o=cv2.copyMakeBorder(o,pd,pd,pd,pd,cv2.BORDER_CONSTANT,value=(0,0,0,0)).astype(np.float32); m=o[...,3]/255; s_=cv2.GaussianBlur(np.roll(m,26,0),(0,0),20)*.45; o[...,3]+=s_*255*(1-m); o[...,:3]+=np.array([26,8,20])*(s_*(1-m))[...,None]; _I[key]=(sk(o.clip(0,255).astype(np.uint8)),W0,H0,pd)
    i,W0,H0,pd=_I[key]; z=w/W0; put(c,i,x,y,(W0+2*pd)*z,(h/H0/z if 0 else 1)*(H0+2*pd)*z,rot,a)
def _mw(s,z): return skia.Font(_AT,z).measureText(s)
def coin(c,x,y,r,l,k=1,silver=False,spin=0):
    if k<=0: return
    e=eo(k); n='50p' if l.startswith('50') else ('6' if '6' in l else '5'); t=Q.TM[0]
    an=spin*180/math.pi if spin else 16*math.sin(t*1.7)+(1-e)*(24 if silver else 200)
    i=int(round(an/10))%36; u=an/10-math.floor(an/10); z=r*2/ (560*3.0/3.3)*560*e
    soft(c,x,y+r*1.10*e,r*.62*e*max(.25,abs(math.cos(math.radians(an)))),r*.09,.40)
    if spin or e<1: put(c,im(f'coin{n}_{i:02d}',sat=1.15,con=1.10),x,y,z,z)
    else:                                                      # smooth sway: blend neighbours
        i0=int(math.floor(an/10))%36; put(c,im(f'coin{n}_{i0:02d}',sat=1.15,con=1.10),x,y,z,z); put(c,im(f'coin{n}_{(i0+1)%36:02d}',sat=1.15,con=1.10),x,y,z,z,0,u)
def stack(c,cx,base,n,w,k,step=.17,cols=1):
    d_=.098*w; m=int(round(n*step*w/d_)); tot=m*k; soft(c,cx,base-w*.02,w*.60*cols,20,.5); top=base
    for i in range(int(math.ceil(tot))):
        d=cl(tot-i); y=base-w*.10-i*d_-(1-d)*150
        for j in range(cols): lay(c,cx+(j-(cols-1)/2)*w*1.06+w*.018*math.sin(i*2.1+j),y,w,i+j,.7*math.sin(i*1.7+j),min(1,d*2))
        top=y-w*.13
    return top
def falltower(c,cx,base,n,w,step,t,b,keep=.6):
    """tower of n; at time b the top (1-keep) slides off and tumbles away"""
    d_=.098*w; m=int(round(n*step*w/d_)); kp=int(round(m*keep))
    for i in range(m):
        y=base-w*.10-i*d_; x=cx+w*.018*math.sin(i*2.1)
        if i<kp: lay(c,x,y,w,i,.7*math.sin(i*1.7)); continue
        q=max(0,t-b-(m-1-i)*.045)
        if q<=0: lay(c,x,y,w,i,.7*math.sin(i*1.7))
        elif q<1.2: tumble(c,x+(150+(i*67)%210)*q*1.5,y-190*q+1150*q*q,w,q*50+i*5) if q>.10 else lay(c,x+q*300,y-q*120,w,i,q*160)
def sack(c,x,base,s,label,col,k=1):
    if k<=0: return
    e=eo(k); z=s*1.10; soft(c,x,base,s*.46,s*.06,.5*e); c.save(); c.translate(x,base+(1-e)*140); 
    if e<1: c.saveLayerAlpha(None,int(255*e))
    put(c,im('sack'),0,-z*.50+s*.02,z*700/800*1.0,z); c.save(); c.rotate(-3); q=rrect(-s*.31,-s*.52,s*.62,s*.25,8); shadow(c,q,8,6,.4); c.drawPath(q,P(col)); f=skia.Font(_AT,s*.18); wd=f.measureText(label); f.setSize(min(s*.18,s*.18*s*.52/wd)); c.drawString(label,-f.measureText(label)/2,-s*.395+f.getSize()*.42,f,P(WHITE)); c.restore()
    if e<1: c.restore()
    c.restore()
def scale(c,cx,base,w,read,sub='GRAM'):
    z=w*1.14*3.3/2.75; soft(c,cx,base+2,w*.52,22,.5); put(c,im('scale'),cx,base-w*.155,z,z*560/900); text(c,read,cx-(w*.05 if sub else 0),base-w*.012,'xb',w*.115,(110,255,150),glow=(20,200,90)); text(c,sub,cx+w*.17,base-w*.012,'b',w*.042,(110,255,150))
def chai(c,x,y,s):
    h=s*1.36; soft(c,x,y,s*.40,s*.07,.5); put(c,im('chai',sat=1.15),x,y-h*.455,h*520/760,h); t=Q.TM[0]
    for k in range(3):
        p=skia.Path(); xx=x+(k-1)*s*.17; w=s*.07*math.sin(t*1.6+k*2); p.moveTo(xx,y-s*1.12); p.cubicTo(xx+s*.12+w,y-s*1.28,xx-s*.12-w,y-s*1.42,xx+w,y-s*1.62); v=S(WHITE,s*.06,.34); v.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,8)); c.drawPath(p,v)
def person(c,x,y,s,col):
    i=PCOL.index(col)%4 if col in PCOL else 0; h=s*1.9; soft(c,x,y+s*.25,s*.42,s*.06,.4); put(c,im('per%d'%i),x,y-s*.62,h*.6,h)
def factory(c,cx,base,w,sign,k=1,t=0,ks=1):
    e=eo(k); z=w*5.2/4.4; hh=z*760/1100; c.save(); c.translate(cx,base+(1-e)*160)
    if e<1: c.saveLayerAlpha(None,int(255*e))
    soft(c,0,2,w*.54,24,.5)
    for i in range(4): q=(t*.35+i/4)%1; c.drawCircle(w*.395+q*70,-w*.72-q*150,20+q*40,P(WHITE,.40*(1-q)))
    put(c,im('fac'),0,-hh*.5+w*.10,z,hh); f=skia.Font(_AT,w*.10); wd=f.measureText(sign); c.drawString(sign,-wd/2,-w*.210,f,P(INK if sign!='?' else RED,eo(ks)))
    if e<1: c.restore()
    c.restore()
def fat(c,s,x,y,sz,col,ow=20,al='l',out=(10,12,24),maxw=None):
    sz*=1.06; f=skia.Font(_AT,sz); wd=f.measureText(s)
    if maxw and wd>maxw: f=skia.Font(_AT,sz*maxw/wd); wd=maxw
    x=x-(wd/2 if al=='c' else 0); b=skia.TextBlob.MakeFromString(s,f)
    p=P((0,0,0),.35); p.setStyle(skia.Paint.kStrokeAndFill_Style); p.setStrokeWidth(ow); p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,10)); c.drawTextBlob(b,x+4,y+18,p)
    for dx,dy in ((4,11),(2,5),(0,0)): p=P(out); p.setStyle(skia.Paint.kStrokeAndFill_Style); p.setStrokeWidth(ow*1.15); p.setStrokeJoin(skia.Paint.kRound_Join); c.drawTextBlob(b,x+dx,y+dy,p)
    c.drawTextBlob(b,x,y,P(col))
RM={'teal':((0,70,96),(0,150,170),(30,220,215)),'org':((130,20,0),(226,62,10),(255,130,50)),'red':((110,0,24),(214,16,40),(255,78,70)),'vio':((40,8,110),(92,30,214),(160,96,255)),'grn':((0,58,46),(0,140,90),(30,214,136)),'blu':((4,40,140),(0,104,232),(50,190,255)),'pnk':((120,0,66),(222,20,120),(255,100,170)),'yel':((196,96,0),(250,166,0),(255,222,70)),'nig':((6,8,34),(26,34,104),(74,90,200))}
def R(c,n,ty=800):
    W_,H_=K.W,K.H
    def f(q):
        d,m,l=RM[n]; p=skia.Paint(); p.setShader(skia.GradientShader.MakeRadial(skia.Point(W_*.52,H_*.40),max(W_,H_)*.72,[skia.Color(*l),skia.Color(*m),skia.Color(*d)],[0,.5,1])); q.drawPaint(p)
        q.drawRect(skia.Rect.MakeXYWH(0,ty-50,W_,H_-ty+50),_fl(ty,H_,d)); p=P(l,.55 if W_==1920 else 0); p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,70)); q.drawOval(skia.Rect.MakeXYWH(W_*.2,ty+(H_-ty)*.35,W_*.6,(H_-ty)*.4),p)
    p=skia.Paint(); p.setShader(spr(('r3',n,ty,W_),W_,H_,f).makeShader(skia.TileMode.kClamp,skia.TileMode.kClamp,skia.SamplingOptions(skia.FilterMode.kLinear))); c.drawPaint(p)
    for i in range(8):                                         # slow 3D biscuits tumbling in the back of the set
        x=(i*W_/5.6+Q.TM[0]*(46+i%3*26))%(W_+360)-180; y=60+(i*157)%max(200,ty-130)+34*math.sin(Q.TM[0]*1.1+i*1.9); tumble(c,x,y,130+(i*37)%80,Q.TM[0]*(15+i%3*4)+i*11,.60,True)
def _fl(ty,H_,d):
    p=skia.Paint(); p.setShader(skia.GradientShader.MakeLinear([skia.Point(0,ty-50),skia.Point(0,H_)],[skia.Color(*d,0),skia.Color(*d,120),skia.Color(*d,190)],[0,.36,1])); return p
def snap(c,x,y,w,t0,t):
    """whole biscuit until t0, then the 3D break; w = biscuit width"""
    f=int((t-t0)*30*.8); z=w/3.0*5.0
    if f<0: bis(c,x,y,w); return
    if f<30: put(c,im('snap%02d'%f),x,y,z,z*.8)
    else: put(c,im('snap29'),x,y,z,z*.8)
def sc(c,cx,base,w,read,sub='GRAM'): scale(c,cx,base,w,read,sub)
Q.fat=fat; Q.R=R; Q.bis=bis; Q.stack=stack; Q.coin=coin; Q.pack=pack           # pk_kit's own F_/endcard use these

# ---------------------------------------------------------------- life: nothing on screen is ever fully still
EV=[]                                                          # key-word times of the running scene
def kick(t,w=.42):
    """0..1 bump right after each key word"""
    b=0
    for e in EV:
        q=t-e
        if 0<=q<w: b=max(b,math.sin(math.pi*(q/w)**.6))
    return b
def alive(fn,amp=1.0):
    def g(c,x,y,w,*a,**kw):
        t=Q.TM[0]; ph=x*.013+y*.021; big=min(1,w/600.); c.save(); c.translate(x,y+amp*(5+9*big)*math.sin(t*2.1+ph)); c.rotate(amp*(1.0+.8*big)*math.sin(t*1.5+ph*1.7)); z=1+.014*math.sin(t*1.8+ph)+.055*kick(t)*amp; c.scale(z,z); fn(c,0,0,w,*a,**kw); c.restore()
    return g
_pack0,_bis0=pack,bis
def pack(c,x,y,w,*a,**kw): (alive(_pack0) if w>250 else _pack0)(c,x,y,w,*a,**kw)
def bis(c,x,y,w,*a,**kw): alive(_bis0,.7)(c,x,y,w,*a,**kw)
def sweep(c,t,t0,t1):
    """soft studio light travelling across the set"""
    u=((t-t0)*.33)%1.35-.18; x=u*K.W; p=skia.Paint(AntiAlias=True); p.setShader(skia.GradientShader.MakeLinear([skia.Point(x-330,0),skia.Point(x+330,160)],[skia.Color(255,255,255,0),skia.Color(255,255,255,26),skia.Color(255,255,255,0)],[0,.5,1])); c.drawRect(skia.Rect.MakeXYWH(x-420,-60,840,K.H+120),p)
Q.bis=bis; Q.pack=pack
