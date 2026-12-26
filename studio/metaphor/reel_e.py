"""No-cost EMI reel. python3 reel_e.py still out t1 t2.. | range f0 f1 out | audio out | nframes"""
import sys,os,json,math,subprocess,functools,numpy as np,cv2,skia
W,H=1080,1920; Q='/home/claude/studio/projects/metaphor/q/'; WD=json.load(open('work/align1.json')); w=lambda i:WD[i][1]; END=WD[-1][2]; DUR=END+2.0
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
def off(n0,pl):
    if n0 not in OFF:
        a=raw(n0)[...,:3]; b=raw(pl)[...,:3]; x0,y0={'tug00':(20,560),'free00':(20,420),'split00':(270,640)}[n0]; best=None
        for dy in range(-2,3):
            for dx in range(-2,3):
                q=b[y0+dy:y0+dy+a.shape[0],x0+dx:x0+dx+a.shape[1]]; q_=q[:,-160:].astype(int); e=np.abs(q_-a[:q.shape[0],-160:]).mean(); best=min(best or (9e9,),(e,x0+dx,y0+dy))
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
CUT=[0,w(10)-.17,w(25)-.14,w(71)-.12,w(80)-.10,w(93)-.10,w(110)-.12]
R=json.load(open(Q+'road.json')) if os.path.exists(Q+'road.json') else None
def s1(c,t):
    f=int(t*30); f=f if f<56 else 6+(f-56)%50; c.save(); sn=t-37/30; sh=9*(1-pr(t,37/30,.35)) if sn>0 else 0; u=eio(t/3.75); cam(c,lerp(1.012,1.07,u),lerp(540,470,u),lerp(1000,1080,u),540,lerp(980,1040,u),t,sh); full(c,plate('hook')); x,y=off('tug00','hook'); c.drawImage(patch('tug%02d'%f),x,y); c.restore(); o=w(7)-.2
    k=0 if t>.01 else 0; T(c,'No-cost EMI ka bhi',360,t+.4,0,76,PEACH,'Light',o); T(c,'cost hota hai.',470,t+.4,0,104,CREAM,'Bold',o); T(c,'Bas',360,t,o+.05,76,PEACH,'Light'); T(c,'dikhta nahi.',470,t,w(8)-.2,104)
def linkk(t): return pr(t,w(14)-.1,w(19)+.45-w(14))*24
def s2(c,t):
    a=w(14)-.1; n=linkk(t); b=w(20)-.15; i=min(23,int(n)); L=[R['l%d'%k] for k in range(24)]; hx,hy=(lerp(L[i][0],L[min(23,i+1)][0],n-i),lerp(L[i][1],L[min(23,i+1)][1],n-i)); u0=eio(pr(t,a-.25,.7)); u1=eio(pr(t,b-.1,.6)); z=lerp(lerp(1.75,1.55,u0),1.02,u1); fx,fy=lerp(540,lerp(540,hx,.55),u0),lerp(640,hy,u0); fx,fy=lerp(fx,540,u1),lerp(fy,960,u1); SY=lerp(lerp(960,1180,u0),1010,u1); bl=pr(t,b-.1,.16); sh=12*(1-pr(t,b+.05,.35)) if t>b+.05 else 0
    c.save(); m=cam(c,z+.02*math.sin(t*1.3),fx,fy,540,SY,t,sh); full(c,plate('road0')); p=skia.Path()
    for k in range(24):
        q=pr(n,k,1.0)
        if q>0: p.addCircle(L[k][0],L[k][1],46*eo(q))
    if n>0: c.save(); c.clipPath(p,True); full(c,plate('road1')); c.restore()
    if bl>0: q=skia.Path(); bx,by=R['ball']; q.addOval(skia.Rect.MakeXYWH(bx-140,by-150,420*eo(bl),420*eo(bl))); c.save(); c.clipPath(q,True); full(c,plate('road1')); c.restore()
    c.restore()
    for k in range(12):
        q=eo(pr(n,k*2+1,1.6))
        if q>0:
            x,y=m(*L[k*2+1]); r=24*max(1.05,z*.92)*(q+.5*math.sin(math.pi*q)); c.drawCircle(x+2,y+4,r,P((20,20,14),.3)); c.drawCircle(x,y,r,P(GD)); f=F('Bold',r*1.12); s=str(k+1); c.drawString(s,x-f.measureText(s)/2,y+r*.40,f,P((30,28,20)))
    gh=lerp(760,590,u1); c.drawRect(skia.Rect.MakeWH(W,gh),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,0),(0,gh)],[skia.Color(44,48,38,250),skia.Color(50,55,43,245),skia.Color(60,66,52,0)],[0,lerp(.64,.80,u1),1])))
    T(c,'Phone',360,t,CUT[1]+.05,76,(238,242,228),'Light',a); T(c,'₹60,000 ka.',475,t,w(11)-.2,108,(255,255,250),'Bold',a); T(c,'12 mahine.',360,t,a+.05,84,(238,242,228),'Light',b); T(c,'Har mahine ₹5,000.',475,t,w(16)-.2,96,(255,255,250),'Bold',b); T(c,'12 × ₹5,000 = ₹60,000',360,t,b+.05,66,(238,242,228),'Medium'); T(c,'Hisaab barabar?',470,t,w(21)-.2,100,(255,255,250))
def s3(c,t):
    o1=w(28)-.05; dc=w(39)-.15; cz=w(43)-.05; ro=w(51)-.05; g2=w(55)-.1; fe=w(62)-.05
    if t<cz: f=pr(t,o1,.75)*21
    elif t<ro: f=21-pr(t,cz+.1,.6)*21
    else: f=pr(t,ro,.55)*21
    wipe=pr(t,dc,.55); f=int(round(f)); z=1.06; z=lerp(z,1.20,eio(pr(t,o1,1.2))); z+=.10*eio(pr(t,o1+.9,2.6)); z=lerp(z,1.05,eio(pr(t,cz,.6))); z=lerp(z,1.36,eio(pr(t,ro+.2,1.6))); z=lerp(z,1.40,eio(pr(t,fe-.2,1.2))); sh=8*(1-pr(t,o1,.3)) if o1<t<o1+.3 else 7*(1-pr(t,ro,.25)) if ro<t<ro+.25 else 6*(1-pr(t,cz+.68,.25)) if cz+.68<t<cz+.93 else 0; sh=max(sh,2.2*pr(t,w(27)-.1,.3) if t<o1 else 0); ccy=lerp(1000,1000,0)
    c.save(); m=cam(c,z+.012*math.sin(t*1.7),540+10*math.sin(t*1.1),1010,540,lerp(1000,1035,eio(pr(t,ro+.2,1.6))),t,sh); x,y=off('split00','ballo')
    def lay(g):
        if f>=21: full(c,plate('ballgg' if g else 'ballo'))
        else: full(c,plate('ballc')); c.drawImage(patch('split%02d'%f,g),x,y)
    if wipe<1: lay(False)
    if wipe>0:
        c.save()
        if wipe<1: c.clipRect(skia.Rect.MakeXYWH(0,0,W,lerp(700,1330,eio(wipe))),skia.ClipOp.kIntersect,True)
        lay(True); c.restore()
        if wipe<1: yy=lerp(700,1330,eio(wipe)); c.save(); q=skia.Path(); q.addCircle(540,980,270); c.clipPath(q,True); c.drawRect(skia.Rect.MakeXYWH(200,yy-7,680,14),P((255,250,225),.9)); c.restore()
    c.restore(); by=m(395,985); gs=m(626,999); fr=m(540,1016)
    T(c,'Ab ye gola',360,t,CUT[2]+.05,80,DK,'Light',w(29)-.25); T(c,'kholo.',470,t,w(28)-.25,108,RED,'Bold',w(29)-.25)
    T(c,'Andar chhupa hai',360,t,w(29)-.2,76,DK,'Light',w(36)-.2); T(c,'BYAJ.',475,t,w(30)-.2,116,RED,'Bold',w(36)-.2); lab(c,(80,1405),by,'BYAJ ₹{:,}'.format(int(round(4603*eo(pr(t,w(32)-.1,1.1))))),'example: 15% rate, 12 mahine',t,w(32)-.15,out=dc-.1)
    T(c,'Dukaan ne utna hi',360,t,w(36)-.15,76,DK,'Light',cz); T(c,'DISCOUNT de diya.',475,t,dc,100,GRN,'Bold',cz); lab(c,(80,1405),by,'BYAJ ₹4,603  −  DISCOUNT ₹4,603','= tumhe dikhta hai zero',t,dc+.35,col=GRN,out=cz)
    T(c,'Isliye lagta hai',360,t,cz+.05,76,DK,'Light',ro); T(c,'byaj hai hi nahi.',475,t,w(47)-.2,104,DK,'Bold',ro)
    T(c,'Par us byaj par',345,t,ro+.05,72,DK,'Light',fe); T(c,'18% GST lagta hai.',450,t,g2,96,RED,'Bold',fe); lab(c,(1000,1415),gs,'GST ₹829','₹4,603 ka 18%',t,g2+.25,al='r'); pill(c,'TUM BHAROGE',800,1325,pr(t,w(59)-.1,.2),RED,sz=50)
    T(c,'Kai bank',345,t,fe+.05,72,DK,'Light'); T(c,'fee bhi lete hain.',450,t,w(64)-.2,96,RED); lab(c,(80,1415),fr,'BANK FEE ₹235','₹199 + GST',t,w(64),al='l'); pill(c,'YE BHI TUM',270,1325,pr(t,w(70)-.15,.2),RED,sz=50)
def drop(t,a,y0,y1):
    u=t-a
    if u<0: return None,1
    d=.34
    if u<d: return lerp(y0,y1,(u/d)**2),1
    v=u-d; b=abs(math.sin(v*math.pi/.26))*math.exp(-v*6)*120 if v<1.2 else 0; return y1-b,1-.10*math.exp(-v*14)
def ballsp(c,n,x,yb,wd,t,a):
    y,sq=drop(t,a,-300,yb)
    if y is None: return
    h=cl(1-(yb-y)/700); c.drawOval(skia.Rect.MakeXYWH(x-wd*.40+30,yb+wd*.40,wd*.92,wd*.17),skia.Paint(AntiAlias=True,Color=skia.Color(40,10,4,int(130*h)),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,22))); sprite(c,n,x,y,wd,3*math.sin(t*1.4+x),None,sy=sq)
def s4(c,t):
    a1=CUT[3]-.12; a2=w(74)-.25; e=w(77)-.2; sh=sum(9*(1-pr(t,a+.34,.28)) for a in(a1,a2,e-.34) if a+.34<t<a+.62); c.save(); cam(c,1.03+.05*eio(pr(t,CUT[3],3.6)),540,1000,540,1000,t,sh); full(c,plate('set_r')); ballsp(c,'b_gst',330,1000,470,t,a1); ballsp(c,'b_fee',745,1020,400,t,a2); 
    k=eo(pr(t,a2+.35,.25)); f=F('Bold',120); c.drawString('+',548-f.measureText('+')/2,1050,f,P(CREAM,k)); c.restore()
    T(c,'Is “no cost” phone par',360,t,CUT[3]+.05,72,PEACH,'Light'); T(c,'kareeb ₹1,000 extra.',470,t,w(76)-.2,98); pill(c,'= ₹1,064',540,1380,pr(t,e,.2),(255,240,214),(120,20,14),92,-3)
def hang(c,n,x,y,wd,t,a,ph,amp=5,cut=None,col=(60,58,46)):
    """tag on a string; y = hole height; string from above"""
    k=pr(t,a,.55)
    if k<=0: return
    e=1-(1-k)**3; oy=(1-e)*-900+26*math.sin(k*math.pi)*(k<1); u=t-a; r=amp*math.cos(u*3.1+ph)*math.exp(-u*.18)+2.0*math.sin(u*1.7+ph); fy=0; fr=0
    if cut and t>cut: v=t-cut; fy=5200*v*v; fr=v*150
    L=1500; ra=math.radians(r); hx=x-math.sin(ra)*-L*0-L*math.sin(ra)*-.10; 
    if cut and t>cut: v=t-cut; yb=max(500,y-140*eo(v/.3)); c.drawLine(x,500,x+30*math.sin(v*14)*math.exp(-v*3),yb,skia.Paint(AntiAlias=True,Color=skia.Color(*col),StrokeWidth=5))
    else: c.drawLine(x+34,500,hx+34,y+oy+40,skia.Paint(AntiAlias=True,Color=skia.Color(30,30,20,60),StrokeWidth=7,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,5))); c.drawLine(x,500,hx,max(500,y+oy),skia.Paint(AntiAlias=True,Color=skia.Color(*col),StrokeWidth=5))
    sprite(c,n,hx,y+oy+fy,wd,-r+fr,(40,50,26,.40),.5,.14)
def s5(c,t):
    cut=w(91)-.1; c.save(); cam(c,1.02+.06*eio(pr(t,CUT[4],3.8)),540,950,540,950,t,8*(1-pr(t,cut,.25)) if cut<t<cut+.25 else 0); full(c,plate('sage')); hang(c,'t_disc',540,630,880,t,CUT[4]-.15,0,7,cut); c.restore(); G=(34,42,30); o=cut-.05
    T(c,'Poora paisa dene par',345,t,w(82)-.25,72,(232,238,222),'Light',o); T(c,'alag discount tha?',450,t,w(86)-.2,98,CREAM,'Bold',o); T(c,'Wo bhi',900,t,cut+.2,110,G,'Light'); T(c,'gaya.',1050,t,w(92)-.12,170,RED)
def s6(c,t):
    q=w(102)-.2; c.save(); cam(c,1.02+.05*eio(pr(t,CUT[5],6.4)),540,1000,540,1000,t); full(c,plate('sage')); hang(c,'t_emi',lerp(520,300,eio(pr(t,q-.25,.5))),740,640,t,CUT[5]+.02,.6,4.5); hang(c,'t_cash',730,740,640,t,q-.05,2.4,5); c.restore(); G=(34,42,30)
    T(c,'Agli baar dukaan par',345,t,CUT[5]+.05,72,(232,238,222),'Light',q); T(c,'ek sawaal poochho.',450,t,w(99)-.2,98,CREAM,'Bold',q); T(c,'“Poora paisa abhi doon,',345,t,q+.05,70,(232,238,222),'Light'); T(c,'to kitne ka doge?”',450,t,w(106)-.2,100,GD)
def s7(c,t):
    f=int((t-CUT[6])*30); f=f if f<34 else 34+int((f-34)*.8)%11; c.save(); sh=11*(1-pr(t,CUT[6]+8/30,.35)) if t>CUT[6]+8/30 else 0; cam(c,1.02+.05*eio(pr(t,CUT[6],4)),560,1040,560,1010,t,sh); full(c,plate('hook')); x,y=off('free00','hook'); c.drawImage(patch('free%02d'%f),x,y); c.restore()
    T(c,'Tumhari EMI ki kitni',330,t,CUT[6]+.05,72,PEACH,'Light'); T(c,'kadi baaki hai?',430,t,w(113)-.2,104); pill(c,'COMMENT KARO',540,1420,pr(t,w(117)-.1,.2),(255,240,214),(120,20,14),60,-2)
SC=[s1,s2,s3,s4,s5,s6,s7]
_g=[skia.Image.fromarray(np.dstack([np.full((H,W,3),v,np.uint8),a]),skia.kRGBA_8888_ColorType,skia.kUnpremul_AlphaType) for s in range(3) for v,a in [(0,np.clip(np.random.default_rng(s).normal(0,4,(H,W)),0,40).astype(np.uint8)),(255,np.clip(np.random.default_rng(s+9).normal(0,4,(H,W)),0,40).astype(np.uint8))]]
def frame(t):
    t=min(t,DUR-.001); i=max(k for k,v in enumerate(CUT) if t>=v); s=skia.Surface(W,H); c=s.getCanvas(); q=pr(t,CUT[i],.20)
    if i and q<1:
        SC[i-1](c,CUT[i]-.001+0*(t-CUT[i])); c.saveLayerAlpha(None,int(255*eo(q))); z=1+.10*(1-eo(q)); c.translate(540,960); c.scale(z,z); c.translate(-540,-960); SC[i](c,t); c.restore()
    else: SC[i](c,t)
    n=int(t*30)%3; c.drawImage(_g[n*2],0,0); c.drawImage(_g[n*2+1],0,0)
    f=F('Bold',26); st='OOPS MY BUSINESS'; wd=f.measureText(st); dark=i in(0,3,6); r=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(540-wd/2-22,1512,wd+44,50),25,25); c.drawRRect(r,P((255,240,220) if dark else (40,30,20),.92)); c.drawString(st,540-wd/2,1546,f,P((70,30,12) if dark else (255,244,228)))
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
