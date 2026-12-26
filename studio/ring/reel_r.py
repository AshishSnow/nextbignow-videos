"""Gold ring resale reel. python3 reel_r.py still out t1 t2.. | range f0 f1 out | audio out | nframes"""
import sys,os,json,math,subprocess,functools,numpy as np,cv2,skia
W,H=1080,1920; Q='/home/claude/studio/projects/ring/q/'; WD=json.load(open('work/align1.json')); w=lambda i:WD[i][1]; END=WD[-1][2]; DUR=END+2.0
PF='/usr/share/fonts/truetype/google-fonts/Poppins-%s.ttf'; TF={n:skia.Typeface.MakeFromFile(PF%n) for n in('Light','Medium','Bold')}; F=lambda n,s:skia.Font(TF[n],s)
cl=lambda x:min(1,max(0,x)); eo=lambda x:1-(1-cl(x))**3; eio=lambda x:cl(x)**2*(3-2*cl(x)); pr=lambda t,a,d:cl((t-a)/d); lerp=lambda a,b,u:a+(b-a)*u
MIP=skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear); CUB=skia.SamplingOptions(skia.CubicResampler.CatmullRom())
P=lambda c,a=1:skia.Paint(AntiAlias=True,Color=skia.Color(*c[:3],int(255*cl(a))))
CREAM=(255,240,220); PEACH=(255,226,196); DK=(48,32,18); RED=(158,16,20); GRN=(22,92,48); GD=(248,196,60)
def raw(n): 
    for k in range(3):
        i=cv2.imread(Q+n+'.png',-1)
        if i is not None: return i
    raise FileNotFoundError(n)
def sk(bgra): return skia.Image.fromarray(np.ascontiguousarray(cv2.cvtColor(bgra,cv2.COLOR_BGRA2RGBA if bgra.shape[2]==4 else cv2.COLOR_BGR2RGBA)),skia.kRGBA_8888_ColorType)
def green(i):
    """the red interest layer turns green (covered by the shop's discount)"""
    f=i[...,:3].astype(np.float32); b,g,r=f[...,0],f[...,1],f[...,2]; m=np.clip((r/(g+6)-1.75)/.6,0,1)*np.clip((r-22)/30,0,1); m=cv2.GaussianBlur(m,(0,0),.8)[...,None]; l=(.25*g+.75*r)[...,None]; o=i.copy(); o[...,:3]=np.clip(f*(1-m)+l*np.array([.36,.66,.33],np.float32)*m,0,255); return o
def tint(i,c): f=i[...,:3].astype(np.float32).mean(2,keepdims=True)/255; f=np.clip(f*1.25,0,1); hi=np.array(c[::-1],np.float32); return np.clip(hi*f**.9+ (255-hi)*np.clip(f-.72,0,1)*.6,0,255).astype(np.uint8)
@functools.lru_cache(12)
def plate(n):
    if n=='sage': return sk(tint(raw('set_t'),(186,196,172)))
    if n=='ballgg': return sk(green(raw('ballo')))
    return sk(raw(n)[...,:3])
OFF={}
REG={'spin00':(90,560,'spin02'),'split00':(560,640,None),'scale39':(30,540,None),'melt04':(330,1010,None),'stack25':(560,300,None)}
def off(n0,pl):
    if n0 not in OFF:
        a=raw(n0)[...,:3].astype(int); b=raw(pl)[...,:3].astype(int); x0,y0,_=REG[n0]; best=(9e9,x0,y0); h_,w_=a.shape[:2]
        for dy in range(-2,3):
            for dx in range(-2,3):
                q=b[y0+dy:y0+dy+h_,x0+dx:x0+dx+w_]; k=(slice(0,h_,1),slice(0,14)); e=np.abs(q[:, :14]-a[:, :14]).mean()+np.abs(q[-14:]-a[-14:]).mean()+np.abs(q[:14]-a[:14]).mean()+np.abs(q[:,-14:]-a[:,-14:]).mean(); best=min(best,(e,x0+dx,y0+dy))
        OFF[n0]=best[1:]
    return OFF[n0]
_f={}
def patch(n,g=False):
    if (n,g) not in _f:
        i=raw(n); i=green(i) if g else i; h,wd=i.shape[:2]; a=np.ones((h,wd),np.float32); m=26; r=np.linspace(0,1,m,dtype=np.float32); a[:m]*=r[:,None]; a[-m:]*=r[::-1][:,None]; a[:,:m]*=r; a[:,-m:]*=r[::-1]; o=np.dstack([(i[...,:3]*a[...,None]).astype(np.uint8),(a*255).astype(np.uint8)])
        if len(_f)>40: _f.clear()
        _f[(n,g)]=skia.Image.fromarray(cv2.cvtColor(o,cv2.COLOR_BGRA2RGBA),skia.kRGBA_8888_ColorType,skia.kPremul_AlphaType) if 0 else skia.Image.frombytes(cv2.cvtColor(o,cv2.COLOR_BGRA2RGBA).tobytes(),(wd,h),skia.kRGBA_8888_ColorType,skia.kPremul_AlphaType)
    return _f[(n,g)]
def cam(c,z,cx,cy,sx=W/2,sy=H/2,t=0,sh=0):
    """zoom z on point (cx,cy), placed at (sx,sy), never past the edges"""
    z=max(z*1.03,1.045)+(.02 if sh>0 else 0)*min(1,sh/6); sx=min(max(sx-(cx*z),W-W*z),0); sy=min(max(sy-(cy*z),H-H*z),0); 
    if sh>0: sx+=sh*math.sin(t*95); sy+=sh*.8*math.cos(t*83)
    sx=min(max(sx,W-W*z),0); sy=min(max(sy,H-H*z),0)
    sx+=0; g=1.016; ro=.42*math.sin(t*1.15+.4); c.translate(540,960); c.rotate(ro); c.scale(g,g); c.translate(-540,-960)
    sx=min(max(sx+11*math.sin(t*1.9),W-W*z),0); sy=min(max(sy+9*math.sin(t*2.3+1),H-H*z),0)
    c.translate(sx,sy); c.scale(z,z); return lambda x,y,A=math.radians(ro):(540+g*((sx+x*z-540)*math.cos(A)-(sy+y*z-960)*math.sin(A)),960+g*((sx+x*z-540)*math.sin(A)+(sy+y*z-960)*math.cos(A)))
def full(c,im): c.drawImageRect(im,skia.Rect.MakeWH(W,H),CUB,None)
def T(c,s,y,t,a,sz,col=CREAM,f='Bold',out=9e9,mw=900,x=540,al='c'):
    k=pr(t,a+.08,.26); q=pr(t,out,.12)
    if k<=0 or q>=1: return
    fo=F(f,sz); wd=fo.measureText(s)
    if wd>mw: fo.setSize(sz*mw/wd); wd=fo.measureText(s)
    X=x-(wd/2 if al=='c' else wd if al=='r' else 0); al_=eo(k)*(1-q); c.save(); c.clipRect(skia.Rect.MakeXYWH(-50,y-sz*1.15,W+100,sz*1.6)); c.drawString(s,X,y+(1-eo(k))*sz*.9-q*sz*.4,fo,P(col,al_)); c.restore()
def lab(c,p,q,s1,s2,t,a,col=DK,al='l',out=9e9,c2=None):
    k=pr(t,a,.35)*(1-pr(t,out,.15))
    if k<=0: return
    x,y=p; f1,f2=F('Bold',44),F('Medium',36); yy=y+70 if q[1]>y else y-60; xs=x+(70 if al=='l' else -70 if al=='r' else 0); u=eo(k); e=(lerp(xs,q[0],u),lerp(yy,q[1],u)); st=skia.Paint(AntiAlias=True,Color=skia.Color(*col),Style=skia.Paint.kStroke_Style,StrokeWidth=3.5); c.drawLine(xs,yy,*e,st); c.drawCircle(*e,9,P(col))
    for s,f,dy,cc in((s1,f1,0,col),(s2,f2,48,c2 or col)): wd=f.measureText(s); c.drawString(s,x-(wd/2 if al=='c' else wd if al=='r' else 0),y+dy,f,P(cc,k))
def pill(c,s,x,y,k,col=RED,fg=(255,250,240),sz=54,rot=-4):
    if k<=0: return
    e=eo(k); z=1+.7*(1-e); f=F('Bold',sz); wd=f.measureText(s)+sz*.9; c.save(); c.translate(x,y); c.rotate(rot); c.scale(z,z); r=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-wd/2,-sz*.78,wd,sz*1.5),sz*.28,sz*.28); c.drawRRect(r,skia.Paint(AntiAlias=True,Color=skia.Color(30,16,8,int(90*e)),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,14))); c.drawRRect(r,P(col,e)); c.drawString(s,-f.measureText(s)/2,sz*.35,f,P(fg,e)); c.restore()
_sh={}
def sprite(c,n,x,y,wd,rot=0,shd=(38,46,26,.42),px=.5,py=.5,sy=1):
    if n not in _sh:
        i=raw(n); a=i[...,3:].astype(np.float32)/255; p=np.dstack([(i[...,:3]*a).astype(np.uint8),i[...,3]]); im=skia.Image.frombytes(cv2.cvtColor(p,cv2.COLOR_BGRA2RGBA).tobytes(),(i.shape[1],i.shape[0]),skia.kRGBA_8888_ColorType,skia.kPremul_AlphaType); g=cv2.GaussianBlur(cv2.resize(i[...,3],(225,225)),(0,0),6); s=np.dstack([np.zeros((225,225,3),np.uint8),g]); _sh[n]=(im,skia.Image.frombytes(s.tobytes(),(225,225),skia.kRGBA_8888_ColorType,skia.kPremul_AlphaType))
    im,s=_sh[n]; r=skia.Rect.MakeXYWH(-px*wd,-py*wd,wd,wd)
    if shd: c.save(); c.translate(x+shd[0],y+shd[1]); c.rotate(rot); c.drawImageRect(s,r,MIP,skia.Paint(Alphaf=shd[3])); c.restore()
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(1,sy); c.drawImageRect(im,r,MIP,None); c.restore()

CUT=[0,w(20)-.10,w(58)-.12,w(71)-.12,w(86)-.10,w(99)-.10,w(117)-.12]
J=lambda n:json.load(open(Q+n+'.json'))
MINT=(214,238,224); PINK=(240,216,232); SAND=(255,222,196); ICE=(208,230,244); G2=(255,206,92); BR=(140,74,8)
SPN=80 if os.path.exists(Q+'spinh39.png') else 40
def spinp(t):
    if SPN==80: k=int(t*30)%80; return ('spin%02d' if k%2==0 else 'spinh%02d')%(k//2)
    return 'spin%02d'%(int(t*24)%40)
def tagfall(c,n,x,y,wd,t,a,rot=0,amp=1):
    """tag drops, bounces and leans; y = centre at rest"""
    u=t-a
    if u<0: return
    d=.30; yy=lerp(-420,y,(u/d)**2) if u<d else y-70*abs(math.sin((u-d)*12))*math.exp(-(u-d)*7); r=rot+(16*(1-u/d) if u<d else 5*amp*math.sin((u-d)*11)*math.exp(-(u-d)*4))+.7*math.sin(t*1.8+x); h=cl(1-(y-yy)/600)
    c.save(); c.translate(x+wd*.13,y+wd*.43); c.rotate(-4); c.drawOval(skia.Rect.MakeXYWH(-wd*.34,-wd*.05,wd*.80,wd*.12),skia.Paint(AntiAlias=True,Color=skia.Color(6,12,8,int(130*h)),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,18))); c.restore(); sprite(c,n,x,yy,wd,r,(16,14,0,.30))
def flip(c,n1,n2,x,y,wd,t,a,b,rot):
    q=pr(t,b,.34); n=n1 if q<.5 else n2
    if q in(0,1): tagfall(c,n,x,y,wd,t,a,rot); return
    c.save(); c.translate(x,y); c.scale(max(.04,abs(math.cos(math.pi*q))),1); c.translate(-x,-y); sprite(c,n,x,y-40*math.sin(math.pi*q),wd,rot); c.restore()
def shk(t,L,A=8): return max([A*(1-pr(t,a,.26)) for a in L if a<t<a+.26]+[0])
def s1(c,t):
    b=w(17)-.15; c.save(); u=eio(t/7); cam(c,lerp(1.0,1.09,u),lerp(540,560,u),1000,540,1000,t,shk(t,[.05,b+.30])); full(c,plate('green')); x,y=off('spin00','green'); c.drawImage(patch(spinp(t)),x,y); flip(c,'t_bill','t_sell',790,1150,560,t,-.32,b,5); c.restore()
    T(c,'₹1 lakh ki sone ki ring.',350,t+.5,0,72,MINT,'Light',b); T(c,'Bechoge to kitna?',462,t+.5,0,96,CREAM,'Bold',b); T(c,'Haath mein aayega',350,t,b+.02,72,MINT,'Light'); T(c,'kareeb ₹86,000.',468,t,b+.08,104,G2)
def ring2(c,f,z,cx,cy,sx,sy,t,sh):
    m=cam(c,z,cx,cy,sx,sy,t,sh); full(c,plate('plum1' if f>=15 else 'plum0')); 
    if 0<f<15: x,y=off('split00','plum0'); c.drawImage(patch('split%02d'%f),x,y)
    return m
def s2(c,t):
    o=w(31)-.05; b=w(51)-.05; k1=w(38)-.1; k2=w(46)-.1; f=int(round(pr(t,o,.5)*15)) if t<b+.3 else int(round((1-pr(t,b+.3,.45))*15)); z=1.0; cx,cy=540,1000
    a1=eio(pr(t,k1,.8)); a2=eio(pr(t,k2,.7)); a3=eio(pr(t,b,.6)); z=lerp(lerp(lerp(1.0,1.05,eio(pr(t,CUT[1],3))),1.07,a1),1.10,a2); z=lerp(z,1.02,a3); cx=lerp(lerp(lerp(540,600,a1),610,a2),540,a3); cy=lerp(lerp(lerp(1000,1020,a1),1005,a2),1000,a3)
    c.save(); m=ring2(c,f,z,cx,cy,lerp(540,570,a1*(1-a3)),1000,t,max(shk(t,[o,b+.72]),2*pr(t,w(26),.8)*(t<o))); c.restore(); P0=J('split'); g,mk,gs=(m(*P0[k]) for k in 'gmt'); out=b-.02
    T(c,'Baaki ₹13,000',345,t,CUT[1]+.03,80,PINK,'Light',w(26)-.08); T(c,'kahan gaye?',462,t,w(24)-.2,108,CREAM,'Bold',w(26)-.08); T(c,'Ring ko kholo,',345,t,w(26)-.05,76,PINK,'Light',w(32)-.05); T(c,'bill ki tarah.',455,t,w(28)-.2,104,CREAM,'Bold',w(32)-.05)
    T(c,'₹1 lakh mein',340,t,w(32),74,PINK,'Light',out); T(c,'sona kitna tha?',448,t,w(33),96,CREAM,'Bold',out)
    lab(c,(80,1380),g,'SONA ₹{:,}'.format(int(86685*eo(pr(t,w(33)-.1,1.0)))),'asli sona',t,w(33)-.15,G2,'l',out,CREAM); lab(c,(980,580),mk,'MAKING ₹{:,}'.format(int(10402*eo(pr(t,w(42)-.6,1.0)))),'banane ka charge',t,w(39)-.1,CREAM,'r',out); lab(c,(980,1380),gs,'GST ₹2,913','sarkar ka tax',t,w(48)-.1,CREAM,'r',out)
    T(c,'Example: 12% making, 3% GST',1486,t,w(34),32,PINK,'Medium',out)
    T(c,'Kharidte waqt',345,t,b+.02,76,PINK,'Light'); T(c,'teeno ka paisa diya.',455,t,w(53)-.15,92,CREAM); pill(c,'₹1,00,000',540,1370,pr(t,w(56)-.15,.2),CREAM,(110,20,50),84,-3)
def s3(c,t):
    a=CUT[2]+.10; f=min(39,max(0,int((t-a)*30))); d1=w(65)-.30; d2=w(68)-.30; z=lerp(1.0,1.06,eio(pr(t,CUT[2],5.5))); c.save(); m=cam(c,z,540,980,540,980,t,shk(t,[a+.3,d1+.3,d2+.3],7)); full(c,plate('cream')); x,y=off('scale39','cream')
    if t<a+1.5: c.drawImage(patch('scale%02d'%f),x,y)
    c.restore(); k=pr(t,a+1.25,.25); X,Y=m(*J('scale')['w']); fo=F('Bold',29*z); s='₹86,685'; c.drawString(s,X-fo.measureText(s)/2,Y+10,fo,P((52,30,10),k))
    tagfall(c,'t_mk',330,1300,330,t,d1,-6); tagfall(c,'t_gst',750,1310,330,t,d2,6)
    T(c,'Bechte waqt dukaandaar',340,t,CUT[2]+.03,66,DK,'Light',d1); T(c,'sirf sona tolta hai.',448,t,w(61)-.2,94,BR,'Bold',d1); T(c,'Design ka zero.',345,t,d1+.03,88,DK,'Bold'); T(c,'GST ka zero.',455,t,d2+.05,88,DK,'Bold'); pill(c,'₹0',335,1352,pr(t,w(67)-.1,.18),RED,sz=80,rot=-8); pill(c,'₹0',745,1362,pr(t,w(70)-.1,.18),RED,sz=80,rot=7)
def s4(c,t):
    f=int((t-CUT[3])*24+4)%20; u=eio(pr(t,CUT[3],4.6)); c.save(); cam(c,lerp(1.0,1.09,u),540,lerp(960,1040,u),540,lerp(960,1010,u),t); full(c,plate('rust')); x,y=off('melt04','rust'); c.drawImage(patch('melt%02d'%f),x,y); c.restore()
    T(c,'Pighlane ke naam par',350,t,CUT[3]+.03,72,SAND,'Light'); T(c,'2% se 5% aur cut.',462,t,w(78)-.2,100,G2); T(c,'Kai dukaanein kaatti hain, sab nahi.',1462,t,w(82)-.1,38,SAND,'Medium')
def s5(c,t):
    a=w(91)-.25; f=int((t-a)*30); u=eio(pr(t,CUT[4],4.4)); c.save(); m=cam(c,lerp(1.02,1.08,u),540,1050,540,1050,t,shk(t,[a+8/30,a+17/30],8)); full(c,plate('navy1' if f>=26 else 'navy0'))
    if 0<=f<26: x,y=off('stack25','navy1'); c.drawImage(patch('stack%02d'%f),x,y)
    K=J('stacks'); q=eo(pr(t,CUT[4]+.35,.6)); ly=K['L'][1]-14; st=skia.Paint(AntiAlias=True,Color=skia.Color(255,240,210,230),Style=skia.Paint.kStroke_Style,StrokeWidth=4); st.setPathEffect(skia.DashPathEffect.Make([18,12],t*30)); c.drawLine(150,ly,lerp(150,930,q),ly,st); c.restore(); L=m(*K['bL']); R=m(*K['bR']); d=pr(t,a+.2,.6); v=int(lerp(86685,100000,d))
    for X,h,s,co in((L[0]-20,L[1]+82,'₹1,00,000',CREAM),(R[0]+20,R[1]+82,('₹1,00,000' if v>=100000 else '₹{:,}'.format(v)),G2)):
        k=eo(pr(t,CUT[4]+.15,.3)); f1=F('Bold',58); f2=F('Medium',36); s2='Tumne diya' if X<540 else ('Aaj milta hai' if d<=0 else 'Ab milega'); c.drawString(s,X-f1.measureText(s)/2,h+52,f1,P(co,k)); c.drawString(s2,X-f2.measureText(s2)/2,h,f2,P(ICE,k))
    b=w(93)-.1; T(c,'Sona kareeb',345,t,CUT[4]+.05,76,ICE,'Light',b); T(c,'15% mehnga hoga,',455,t,w(89)-.2,100,G2,'Bold',b); T(c,'tab jaake tum',345,t,b+.02,76,ICE,'Light'); T(c,'barabar par aaoge.',455,t,w(96)-.25,96,CREAM); tp=m(*K['R2']); pill(c,'+15%',tp[0]+20,tp[1]-95,pr(t,a+.62,.2),(24,112,66),CREAM,62,-4)
def s6(c,t):
    q1=w(107)-.40; q2=w(111)-.35; u=eio(pr(t,CUT[5],7)); c.save(); cam(c,lerp(1.02,1.08,u),540,1000,540,1000,t,shk(t,[q1+.3,q2+.3])); full(c,plate('green')); x,y=off('spin00','green'); c.drawImage(patch(spinp(t)),x,y); tagfall(c,'t_q1',300,1130,560,t,q1,-6); tagfall(c,'t_q2',740,1150,570,t,q2,5); c.restore()
    T(c,'Agli ring se pehle',350,t,CUT[5]+.03,72,MINT,'Light'); T(c,'2 sawaal poochho.',462,t,w(104)-.2,98)
def s7(c,t):
    v=.5-.5*math.cos((t-CUT[6])*3.2); f=int(round(4+11*v)); u=eio(pr(t,CUT[6],2.2)); c.save(); m=cam(c,lerp(1.02,1.15,u),lerp(540,640,u),lerp(1000,960,u),lerp(540,590,u),lerp(1000,965,u),t); full(c,plate('plum0')); x,y=off('split00','plum0'); c.drawImage(patch('split%02d'%f),x,y); c.restore()
    T(c,'Tumhari ring par',345,t,CUT[6]+.03,74,PINK,'Light'); T(c,'making kitna laga?',455,t,w(120)-.2,96); lab(c,(980,580),m(*J('split')['m']),'MAKING  ? %','apna bill dekho',t,w(120),G2,'r',9e9,CREAM); pill(c,'COMMENT KARO',540,1432,pr(t,w(124)-.1,.2),CREAM,(110,20,50),58,-2)
SC=[s1,s2,s3,s4,s5,s6,s7]
_g=[skia.Image.fromarray(np.dstack([np.full((H,W,3),v,np.uint8),a]),skia.kRGBA_8888_ColorType,skia.kUnpremul_AlphaType) for s in range(3) for v,a in [(0,np.clip(np.random.default_rng(s).normal(0,4,(H,W)),0,40).astype(np.uint8)),(255,np.clip(np.random.default_rng(s+9).normal(0,4,(H,W)),0,40).astype(np.uint8))]]
def frame(t):
    t=min(t,DUR-.001); i=max(k for k,v in enumerate(CUT) if t>=v); s=skia.Surface(W,H); c=s.getCanvas(); q=pr(t,CUT[i],.20)
    if i and q<1:
        SC[i-1](c,CUT[i]-.001+0*(t-CUT[i])); c.saveLayerAlpha(None,int(255*eo(q))); z=1+.10*(1-eo(q)); c.translate(540,960); c.scale(z,z); c.translate(-540,-960); SC[i](c,t); c.restore()
    else: SC[i](c,t)
    n=int(t*30)%3; c.drawImage(_g[n*2],0,0); c.drawImage(_g[n*2+1],0,0)
    f=F('Bold',26); st='OOPS MY BUSINESS'; wd=f.measureText(st); dark=i!=2; r=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(540-wd/2-22,1512,wd+44,50),25,25); c.drawRRect(r,P((255,240,220) if dark else (40,30,20),.92)); c.drawString(st,540-wd/2,1546,f,P((44,26,16) if dark else (255,244,228)))
    return s.makeImageSnapshot()
if __name__=='__main__':
    m=sys.argv[1]
    if m=='nframes': print(int(DUR*30))
    elif m=='still':
        ims=[cv2.resize(frame(float(v)).toarray()[...,:3],(324,576),interpolation=cv2.INTER_AREA) for v in sys.argv[3:]]
        while len(ims)%8: ims.append(ims[0]*0)
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(ims[k:k+8]) for k in range(0,len(ims),8)]))
    elif m=='range':
        f0,f1,out=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgra','-s','1080x1920','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','fast','-crf','21','-threads','1','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',out],stdin=subprocess.PIPE)
        for f in range(f0,f1):
            p.stdin.write(frame(f/30).toarray().tobytes())
            if f%100==0: print(f,flush=True)
        p.stdin.close(); p.wait(); print('done',p.returncode)
