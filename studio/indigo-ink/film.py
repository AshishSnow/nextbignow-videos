"""ink + watercolour IndiGo film. film.py still out.jpg t.. | range f0 f1 out | nframes"""
import sys,os,json,math,re,subprocess,functools,numpy as np,cv2,skia
from paint import noise,paper,sky,pigment,SKY
from people import person,front
cv2.setNumThreads(1); W,H=1920,1080; CW,CH=2112,1188; K=CW/W; D='/home/claude/studio/projects/indigo-ink/'; PL='/home/claude/studio/projects/plane/'
w1=json.load(open(PL+'work/align1.json')); w2=json.load(open(PL+'work/align2.json')); OFF=128.48; A=lambda i:w1[i][1]; B=lambda i:OFF+w2[i][1]; CUT=json.load(open(PL+'work/cuts.json')); VEND=OFF+142.72; DUR=VEND+3.2
cl=lambda x:min(1.,max(0.,x)); eo=lambda x:1-(1-cl(x))**3; eio=lambda x:cl(x)**2*(3-2*cl(x)); pr=lambda t,a,d:cl((t-a)/d); lerp=lambda a,b,u:a+(b-a)*u; back=lambda x:1+2.2*(cl(x)-1)**3+1.2*(cl(x)-1)**2
INK=(74,44,34); ORG=(204,66,30); GRN=(40,116,66); BLU=(40,80,168); CRM=(253,247,230); PF='/usr/share/fonts/truetype/google-fonts/Poppins-%s.ttf'; TF={n:skia.Typeface.MakeFromFile(PF%n) for n in('Light','Medium','Bold')}; F=lambda n,s:skia.Font(TF[n],s); P=lambda c,a=1:skia.Paint(AntiAlias=True,Color=skia.Color(*c[:3],int(255*cl(a)))); BL=lambda r:skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,r); MIP=skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)
PAP=np.clip(paper(H,W,1),0,255).astype(np.uint8)
y,x=np.mgrid[0:H,0:W].astype(np.float32); _e=np.minimum(np.minimum(x,W-1-x),np.minimum(y,H-1-y))+6*noise(H,W,90,5,3)+2*noise(H,W,9,6,2); _m=np.clip((_e-22)/5,0,1); _rim=np.clip(1-np.abs(_e-32)/12,0,1)*.13; EDG=np.clip(255*(1-_rim[...,None]*np.float32([.9,.8,.5])),0,255).astype(np.uint8); EM=_m; EM1=1-_m; WHT=np.full((H,W,3),255,np.uint8)
yy,xx=np.mgrid[0:CH,0:CW].astype(np.float32); FL=(noise(CH,CW,150,11,4)*.16+noise(CH,CW,22,12,3)*.05).astype(np.float32); CWH=np.full((CH,CW,3),255,np.uint8)
_L={}
class Lay: pass
def lay(n):
    if n in _L: return _L[n]
    z=np.load(D+f'l/{n}.npz'); o=Lay(); o.img=z['img']; o.al=z['al']; o.z=z['z']; o.ix=z['ix']; o.sky=z['sky'] if z['sky'].ndim==3 else None; ink=z['ink']; o.P=[];o.T=[];o.S=[]
    a=o.al.astype(np.float32)/255; IC=np.full((CH,CW,3),(62,38,30),np.uint8)
    if o.sky is None: a=np.ones_like(a); o.img=np.where(o.al[...,None]>127,o.img,255).astype(np.uint8)
    for k in ink:
        L=k.astype(np.float32)/255*.92; q=a*(1-L); p=cv2.blendLinear(o.img,IC,q,L); o.P.append(p); o.T.append(cv2.merge([np.clip((1-a)*(1-L)*255,0,255).astype(np.uint8)]*3) if o.sky is not None else None); o.S.append(cv2.blendLinear(np.full((CH,CW,3),(120,104,100),np.uint8),CWH,L*.75,1-L*.75))
    o.L=ink; o.j={k:[(q[0]*K,q[1]*K,q[2]) for q in v] for k,v in json.load(open(D+f'p/{n}.json')).items()}
    while len(_L)>5: _L.pop(next(iter(_L)))
    _L[n]=o; return o
V=lambda t:int(t*7)%3; T0=[0.]
def base(n,t,sk=None,drift=5):
    o=lay(n); v=V(t)
    if o.sky is None: return o.P[v].copy()
    S=o.sky if sk is None else sk; d=int(min(S.shape[1]-CW,max(0,24+drift*(t-T0[0])))); return cv2.add(o.P[v],cv2.multiply(S[:,d:d+CW].copy(),o.T[v],scale=1/255))
@functools.lru_cache(maxsize=8)
def skyl(mode,hz,seed): return np.clip(pigment(sky(CH,CW+240,CH*hz,seed,((.10,.30,.30),(.44,.22,.28),(.80,.36,.34),(.28,.66,.26),(.62,.74,.30),(.95,.80,.26),(.02,.92,.24)),mode).astype(np.float32),7),0,255).astype(np.uint8)
def blend(out,rgb,al,x,y,z=None,Z=None,eps=.25,op=1.,mul=False):
    x,y=int(round(x)),int(round(y)); h,w=al.shape[:2]; y0,x0,y1,x1=max(0,-y),max(0,-x),min(h,CH-y),min(w,CW-x)
    if y1<=y0 or x1<=x0: return
    a=al[y0:y1,x0:x1].astype(np.float32)/255*op; s=(slice(y+y0,y+y1),slice(x+x0,x+x1))
    if z is not None: a=a*(Z[s]>z-eps)
    r=rgb[y0:y1,x0:x1] if isinstance(rgb,np.ndarray) else None; d=out[s]
    if mul: out[s]=np.clip(d*(1-a[...,None]*(1-np.float32(rgb)/255)),0,255).astype(np.uint8)
    else: out[s]=cv2.blendLinear(r.copy(),d.copy(),a,1-a)
_tex=noise(400,400,34,77,4)*.075+noise(400,400,3.2,78,2)*.045
def wash(f):
    h,w=f.shape[:2]; tx=np.tile(_tex,(h//400+1,w//400+1))[:h,:w,None]; rgb=np.clip(255*(1-(1-f[...,:3]/255)*(1+tx)),0,255).astype(np.uint8); return rgb,np.clip(f[...,3],0,255).astype(np.uint8)
@functools.lru_cache(maxsize=1400)
def ps(h,kind,ph,face,bag,pose,item): f,ox,oy=person(h,kind,ph,face,bag,1.5,pose,item); return (*wash(f),ox,oy)
@functools.lru_cache(maxsize=1400)
def shd(h,kind,ph,face,bag,pose,item):
    f,ox,oy=person(h,kind,ph,face,bag,1.5,pose,item); w=int(h*1.7); q=int(h*.36); M=cv2.getAffineTransform(np.float32([[ox,oy],[ox,oy-h*.8],[ox+30,oy]]),np.float32([[h*.7,q*.8],[h*.7+h*.62,q*.8-h*.13],[h*.7+30,q*.8+3]])); m=cv2.GaussianBlur(cv2.warpAffine(np.float32(f[...,3]),M,(w,q)),(0,0),1.4); return np.clip(m*.62,0,255).astype(np.uint8),h*.7,q*.8
def man(out,o,p,kind=0,ph=0.,face=1,bag=False,pose='stand',item=None,sh=True,sc=1.,eps=.25,z=None):
    """p = (foot mark, head mark) or key"""
    if isinstance(p,str): p=o.j[p]
    (x,y,zz),(x2,y2,_)=p; h=max(24,int(round((y-y2)*1.02*sc/3))*3); ph=round((ph%1)*8)/8; zz=zz if z is None else z
    if sh: m,ox,oy=shd(h,kind,ph,face,bag,pose,item); blend(out,(168,160,214),m,x-ox,y-oy,zz*1.06,o.z,zz*.05+.6,1,True)
    r,a,ox,oy=ps(h,kind,ph,face,bag,pose,item); blend(out,r,a,x-ox,y-oy,zz,o.z,eps)
@functools.lru_cache(maxsize=200)
def fr_(h,kind,mood,look,item,bk): f,ox,oy=front(h,kind,mood,look,item,bk); return (*wash(f),ox,oy)
def bust(out,o,p,kind,mood=0,look=0,item=None,t=0,sc=1.):
    if isinstance(p,str): p=o.j[p]
    (x,y,z),(x2,y2,_)=p; h=int((y-y2)*sc/2)*2; r,a,ox,oy=fr_(h,kind,mood,look,item,(t*1.0+kind*.7)%3.1<.12); blend(out,r,a,x-ox,y-oy+2*math.sin(t*1.6+kind),z,o.z,.6)
mix=lambda a,b,u:tuple(lerp(p,q,u) for p,q in zip(a,b))
def along(o,keys,u):
    """walk through marks. returns (foot,head)"""
    n=len(keys)-1; f=cl(u)*n; i=min(n-1,int(f)); a,b=o.j[keys[i]],o.j[keys[i+1]]; return mix(a[0],b[0],f-i),mix(a[1],b[1],f-i)
def ramped(out,o,t,n=7,sp=.055,tag='',down=False,first=0,sh=False):
    """people on the two flights of a ramp"""
    k1=[f'{tag}r1_{i}' for i in range(21)]; k0=[f'{tag}r0_{i}' for i in range(21)]
    for i in range(n):
        u=(t*sp+i/n+first)%1; u=1-u if down else u; f1=u<.5; k=k1 if f1 else k0; v=(u*2)%1; p=along(o,k,v); a,b=o.j[k[0]][0][0],o.j[k[-1]][0][0]; fc=(1 if b>a else -1)*(-1 if down else 1); man(out,o,p,(i*3+1)%7,t*1.15+i*.3,fc,i%4!=2,'walk',None,False)
def spr(n):
    """whole object as a cut-out"""
    o=lay(n)
    if not hasattr(o,'cut'):
        o.cut=[]
        z=np.load(D+f'l/{n}.npz'); im,al=z['img'],z['al']; m=np.maximum(al,z['ink'][0]); ys,xs=np.where(m>12); o.bb=(ys.min(),ys.max()+1,xs.min(),xs.max()+1); a,b,c,d=o.bb
        for k in z['ink']:
            L=k.astype(np.float32)/255*.92; rgb=im*(1-L[...,None])+np.float32([62,38,30])*L[...,None]; o.cut.append((rgb[a:b,c:d].astype(np.uint8),np.maximum(al,np.clip(k*1.0,0,255).astype(np.uint8))[a:b,c:d]))
    return o
def fly(out,n,cx,cy,s,t,rot=0.,op=1.,flip=False,tint=None):
    o=spr(n); r,a=o.cut[V(t)]; h,w=a.shape; R=int(math.hypot(h,w)*s)+6; M=cv2.getRotationMatrix2D((w/2,h/2),rot,s); 
    if flip: r,a=r[:,::-1].copy(),a[:,::-1].copy()
    M[0,2]+=R/2-w/2+(cx%1); M[1,2]+=R/2-h/2+(cy%1); fl=cv2.INTER_AREA if s<.4 else cv2.INTER_LINEAR
    if s<.5: r=cv2.resize(r,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA); a=cv2.resize(a,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA); M=M@np.float64([[2,0,.5],[0,2,.5],[0,0,1]])
    q=cv2.warpAffine(r,M,(R,R),flags=cv2.INTER_LINEAR,borderValue=(150,140,140)); m=cv2.warpAffine(a,M,(R,R),flags=cv2.INTER_LINEAR); 
    if tint: q=np.clip(q*np.float32(tint),0,255).astype(np.uint8)
    blend(out,q,m,int(cx)-R/2,int(cy)-R/2,op=op)
# ------------------------------------------------- drawing with skia on canvas or screen
def sk(im):
    a=cv2.cvtColor(im,cv2.COLOR_RGB2RGBA); s=skia.Surface(a); return a,s,s.getCanvas()
def unsk(a,s): s.flushAndSubmit(); return cv2.cvtColor(a,cv2.COLOR_RGBA2RGB)
@functools.lru_cache(maxsize=300)
def card(w,h,lines,bg=None):
    """transparent text card. lines=((text,size,y,colour,font[,align x]),...)"""
    a=np.zeros((h,w,4),np.uint8); s=skia.Surface(a); c=s.getCanvas(); c.clear(skia.Color(0,0,0,0)); bg and c.drawRect(skia.Rect.MakeWH(w,h),P(bg))
    for l in lines:
        t,z,y,col,f=l[:5]; q=F(f,z); m=q.measureText(t); al=l[5] if len(l)>5 else 'c'; mw=(l[6] if len(l)>6 else .94)*w; m>mw and q.setSize(z*mw/m); m=q.measureText(t); X=w/2-m/2 if al=='c' else al if al>=0 else w+al-m; c.drawString(t,X,y,q,P(col))
        if len(l)>7 and l[7]: c.drawLine(X-8,y-z*.30,X+m+8,y-z*.42,skia.Paint(AntiAlias=True,Color=skia.Color(*ORG),StrokeWidth=z*.12,StrokeCap=skia.Paint.kRound_Cap))
    s.flushAndSubmit(); al_=a[...,3].astype(np.float32); rgb=np.where(al_[...,None]>0,a[...,:3]*255./np.maximum(al_[...,None],1),255).clip(0,255).astype(np.uint8); return rgb,a[...,3]
def onq(out,o,n,w,h,lines,bg=None,op=1.):
    """put a text card on a board in the scene"""
    r,a=card(w,h,lines,bg); D_=np.float32([p[:2] for p in o.j['q_'+n]]); x0,y0=np.floor(D_.min(0)).astype(int)-2; x1,y1=np.ceil(D_.max(0)).astype(int)+2; M=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),D_-np.float32([x0,y0])); q=cv2.warpPerspective(r,M,(int(x1-x0),int(y1-y0)),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE); m=cv2.warpPerspective(a,M,(int(x1-x0),int(y1-y0)),flags=cv2.INTER_AREA); blend(out,q,m,x0,y0,op=op)
class Cam:
    def __init__(s,x,y,z): s.x,s.y,s.z=min(max(x,.5/z),1-.5/z),min(max(y,.5/z),1-.5/z),z
    def at(s,p): return W/2+(p[0]/CW-s.x)*W*s.z,H/2+(p[1]/CH-s.y)*H*s.z
def cam(t,*q):
    a=q[0]
    for b in q[1:]:
        if t<b[0]: u=(t-a[0])/(b[0]-a[0]); u=cl(u); return Cam(lerp(a[1],b[1],u),lerp(a[2],b[2],u),lerp(a[3],b[3],u))
        a=b
    return Cam(*a[1:])
def hand(c,s,x,y,t,a,sz=54,col=ORG,rot=-2,out=9e9,f='Bold',sub=None,mw=9e9):
    """paper tag with ink outline"""
    k=pr(t,a,.26)*(1-pr(t,out,.16))
    if k<=0: return
    q=F(f,sz); m=q.measureText(s); m>mw and q.setSize(sz*mw/m); m=q.measureText(s); g=F('Medium',sz*.57); m2=g.measureText(sub) if sub else 0; w=max(m,m2)+sz*.9; h=sz*1.42+(sz*.62 if sub else 0); z=back(k) if t<out else k; c.save(); c.translate(x,y); c.rotate(rot+.5*math.sin(int(t*7)*2.1)); c.scale(z,z); r=skia.Rect.MakeXYWH(-w/2,-h/2,w,h); c.drawRect(r.makeOffset(5,8),skia.Paint(AntiAlias=True,Color=skia.Color(70,50,90,95),MaskFilter=BL(5))); c.drawRect(r,P(CRM)); c.drawRect(r,skia.Paint(AntiAlias=True,Color=skia.Color(*INK),Style=skia.Paint.kStroke_Style,StrokeWidth=3)); y0=-h/2+(sz*.72 if sub else 0); sub and c.drawString(sub,-m2/2,-h/2+sz*.60,g,P(INK)); c.drawString(s,-m/2,y0+sz*1.06-(sz*.06 if sub else 0),q,P(col)); c.restore()
def label(c,s,t,a,out=9e9):
    k=eo(pr(t,a+.35,.35))*(1-pr(t,out,.2))
    if k<=0: return
    f=F('Medium',27); w=f.measureText(s)+44; c.save(); c.translate(W-84-w+(1-k)*60,84); c.rotate(1.6); r=skia.Rect.MakeXYWH(0,0,w,52); q=lambda col:skia.Paint(AntiAlias=True,Color=skia.Color(*col,int(255*k))); c.drawRect(r.makeOffset(4,6),skia.Paint(AntiAlias=True,Color=skia.Color(70,50,90,int(90*k)),MaskFilter=BL(4))); c.drawRect(r,q(CRM)); p=q(INK); p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(2.4); c.drawRect(r,p); c.drawString(s,22,36,f,q(INK)); c.restore()
_t={}
def tt(c,n,x,y,h,col,k=1):
    if n not in _t: i=cv2.imread(PL+f'o/tt_{n}.png',-1)[...,3]; _t[n]=skia.Image.fromarray(np.dstack([np.zeros(i.shape+(3,),np.uint8),i]).copy(),skia.kRGBA_8888_ColorType,skia.kUnpremul_AlphaType).withDefaultMipmaps()
    q=_t[n]; z=h/160; c.drawImageRect(q,skia.Rect.MakeXYWH(x-q.width()*z/2,y-206*z,q.width()*z,300*z),MIP,skia.Paint(Alphaf=k,ColorFilter=skia.ColorFilters.Blend(skia.Color(*col),skia.BlendMode.kSrcIn)))
def chap(c,k,t,a,out):
    """chapter question on a paper strip"""
    q=eo(pr(t,a+.12,.4))*(1-pr(t,out,.2))
    if q<=0: return
    c.save(); c.translate(960,150-(1-q)*60); c.rotate(-.6); r=skia.Rect.MakeXYWH(-520,-92,1040,196); c.drawRect(r.makeOffset(6,10),skia.Paint(AntiAlias=True,Color=skia.Color(70,50,90,int(95*q)),MaskFilter=BL(6))); c.drawRect(r,P(CRM,q)); p=P(INK,q); p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(3); c.drawRect(r,p); tt(c,k+'a',0,-22,50,INK,q); tt(c,k+'b',0,68,74,ORG,q); c.restore()
def tick(c,ok,x,y,t,a,r=30,out=9e9):
    k=pr(t,a,.2)*(1-pr(t,out,.15))
    if k<=0: return
    p=skia.Paint(AntiAlias=True,Color=skia.Color(*(GRN if ok else ORG)),Style=skia.Paint.kStroke_Style,StrokeWidth=r*.34,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join); q=skia.Path(); u=eo(k)
    if ok: q.moveTo(x-r*.7,y); q.lineTo(x-r*.7+r*.55*min(1,u*2),y+r*.55*min(1,u*2)); u>.5 and q.lineTo(x-r*.15+r*1.05*(u*2-1),y+r*.55-r*1.25*(u*2-1))
    else: q.moveTo(x-r*.6,y-r*.6); q.lineTo(x-r*.6+r*1.2*min(1,u*2),y-r*.6+r*1.2*min(1,u*2)); u>.5 and (q.moveTo(x+r*.6,y-r*.6),q.lineTo(x+r*.6-r*1.2*(u*2-1),y-r*.6+r*1.2*(u*2-1)))
    c.drawPath(q,p)
def birds(c,t,n=5,y0=230,x0=-100,sp=70,seed=0):
    for i in range(n):
        x=(x0+t*sp+i*64+((i*37)%50))%(W+260)-130; y=y0+((i*53)%70)+14*math.sin(t*.8+i); f=math.sin(t*9+i*1.7)*9; s=.9+.25*((i*7)%3); p=skia.Path(); p.moveTo(x-15*s,y-f*s); p.quadTo(x-6*s,y-7*s,x,y); p.quadTo(x+6*s,y-7*s,x+15*s,y-f*s); c.drawPath(p,skia.Paint(AntiAlias=True,Color=skia.Color(*INK),Style=skia.Paint.kStroke_Style,StrokeWidth=3,StrokeCap=skia.Paint.kRound_Cap))
def puffs(out,x,y,t,n=6,vx=60,vy=-30,s=1.,col=(226,222,226),op=.55):
    for i in range(n):
        u=(t*.45+i/n)%1; r=int((14+52*u)*s); q=np.zeros((2*r+8,2*r+8),np.uint8); cv2.circle(q,(r+4,r+4),r,int(255*(1-u)*op),-1,cv2.LINE_AA); q=cv2.GaussianBlur(q,(0,0),2+r*.10); blend(out,np.full(q.shape+(3,),col,np.uint8),q,x+vx*u*3*s-r+9*math.sin(i*3),y+vy*u*3*s-r+7*math.cos(i*5))
def rainf(c,t,n=150,a=.5):
    r=np.random.default_rng(int(t*15)%9); p=skia.Paint(AntiAlias=True,Color=skia.Color(70,84,120,int(255*a)),StrokeWidth=2.2,StrokeCap=skia.Paint.kRound_Cap)
    for i in range(n): x=r.uniform(20,W-10); y=r.uniform(20,H-60); l=r.uniform(20,46); c.drawLine(x,y,x-l*.28,y+l,p)
def splash(c,t,n=26):
    r=np.random.default_rng(int(t*8)%7); p=skia.Paint(AntiAlias=True,Color=skia.Color(96,110,150,150),Style=skia.Paint.kStroke_Style,StrokeWidth=2)
    for i in range(n): x=r.uniform(40,W-40); y=r.uniform(760,1030); c.drawOval(skia.Rect.MakeXYWH(x-12,y-3,24,7),p)
exec(open(D+'scenes_ink.py').read())
# ------------------------------------------------- subtitles
def subs():
    S=lambda t:[x.strip() for x in re.findall(r'[^।?!.]+[।?!.]*',t) if x.strip(' ।?.')]; ro=open(PL+'IndiGo-Script.md').read(); ro=ro[ro.index('## 1.'):ro.index('---\n\n## Hisaab')]; ro=[l.strip() for l in ro.splitlines() if l.strip() and not l.startswith('#') and l.strip()!='---']; out=[]; k=0
    for q,(al,off) in enumerate(((w1,0),(w2,OFF))):
        L=[l.strip() for l in open(PL+f'vo_part{q+1}.txt') if l.strip()]; i=0
        for l in L:
            for a,b in zip(S(l),S(ro[k])):
                n=len(a.split()); bw=b.split(); m=len(bw); c=max(1,math.ceil(m/8)); ed=[round(m*z/c) for z in range(c+1)]
                for z in range(c): st=al[min(len(al)-1,i+int(ed[z]*n/m))][1]+off; out.append([st,' '.join(bw[ed[z]:ed[z+1]])])
                i+=n
            k+=1
        assert i==len(al),(i,len(al))
    return [(s,(out[j+1][0] if j+1<len(out) else VEND),x) for j,(s,x) in enumerate(out)]
SUB=subs()
def subt(c,t):
    for a,b,s in SUB:
        if a-.04<=t<min(b-.04,a+6):
            k=eo(pr(t,a-.04,.12)); f=F('Medium',38); w=f.measureText(s)+56; r=skia.Rect.MakeXYWH(960-w/2,974,w,62); c.drawRoundRect(r,10,10,P((253,247,230),.92*k)); c.drawString(s,960-w/2+28,1018,f,P(INK,k)); return
def brand(c): f=F('Bold',22); s='OOPS MY BUSINESS'; w=f.measureText(s); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(66,62,w+38,42),21,21),P(INK)); c.drawString(s,85,91,f,P(CRM))
def scene(i,t):
    a,fn,nm,cx,cy=SC[i][:5]; T0[0]=a; r=fn(t); out,cm,ov=r; sp=SC[i][5] if len(SC[i])>5 else 1.1; u=(t-a)/sp
    if u<1.15 and i>0 and nm:
        q=lay(nm).S[V(t)] if nm in LAYS else CWH; d=np.hypot((xx/CW-cx),(yy/CH-cy)*.62)/.95+FL; m=np.clip((u*1.30-.16-d)/.07,0,1).astype(np.float32); out=cv2.blendLinear(out,q,m,1-m)
    M=np.float64([[cm.z*W/CW,0,W/2-cm.x*W*cm.z],[0,cm.z*H/CH,H/2-cm.y*H*cm.z]]); im=cv2.warpAffine(out,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); im=cv2.multiply(im,EDG,scale=1/255); im=cv2.blendLinear(im,WHT,EM,EM1); im=cv2.multiply(im,PAP,scale=1/255); s_,s,c=sk(im); ov(c,cm); return s_,s,c
def frame(t):
    t=min(t,DUR-.001); i=max(k for k,q in enumerate(SC) if t>=q[0]-1e-6); a,s,c=scene(i,t); brand(c); subt(c,t); s.flushAndSubmit(); q=pr(t,SC[i][0],.12)
    if i and q<1: b,s2,c2=scene(i-1,SC[i][0]-.001); brand(c2); s2.flushAndSubmit(); a=cv2.addWeighted(a,q,b,1-q,0)
    a[...,3]=255; return a
if __name__=='__main__':
    m=sys.argv[1]
    if m=='nframes': print(int(DUR*30))
    elif m=='still':
        T=[float(v) for v in sys.argv[3:]]; ims=[cv2.resize(cv2.cvtColor(frame(v),cv2.COLOR_RGBA2BGR),(480,270) if len(T)>1 else (1920,1080),interpolation=cv2.INTER_AREA) for v in T]; n=min(4,len(ims))
        while len(ims)%n: ims.append(ims[0]*0)
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(ims[k:k+n]) for k in range(0,len(ims),n)]),[1,92])
    elif m=='range':
        f0,f1,out=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgba','-s',f'{W}x{H}','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','fast','-crf','19','-threads','1','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',out],stdin=subprocess.PIPE)
        for f in range(f0,f1):
            p.stdin.write(frame(f/30).tobytes())
            if f%200==0: print(f,flush=True)
        p.stdin.close(); p.wait(); print('done',p.returncode)
