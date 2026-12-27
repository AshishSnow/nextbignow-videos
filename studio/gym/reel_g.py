"""Gym video. Rendered sets, moved like a real camera (depth parallax), people drop in one by one.
reel_g.py <long|A|B> still out t.. | range f0 f1 out | nframes"""
import sys,os,json,math,subprocess,numpy as np,cv2,skia
cv2.setNumThreads(1)
MODE=sys.argv[1] if len(sys.argv)>1 and sys.argv[1] in('long','A','B') else 'long'; V=MODE!='long'; W,H=(1080,1920) if V else (1920,1080); L=lambda h,v:v if V else h; VS='V' if V else 'H'
SD=os.environ.get('SD','s/'); w1=json.load(open('work/align1.json')); A=lambda i:w1[i][1]; VEND=127.80; TAIL=2.3
SEG=dict(long=[(0,VEND)],A=[(0,11.60),(32.86,53.86)],B=[(127.90,130.62),(87.98,110.36)])[MODE]; DUR=sum(b-a for a,b in SEG)+TAIL
PF='/usr/share/fonts/truetype/google-fonts/Poppins-%s.ttf'; TF={n:skia.Typeface.MakeFromFile(PF%n) for n in('Light','Medium','Bold')}; F=lambda n,s:skia.Font(TF[n],s)
cl=lambda x:min(1,max(0,x)); eo=lambda x:1-(1-cl(x))**3; eio=lambda x:cl(x)**2*(3-2*cl(x)); pr=lambda t,a,d:cl((t-a)/d); lerp=lambda a,b,u:a+(b-a)*u; back=lambda x:1+2.2*(cl(x)-1)**3+1.2*(cl(x)-1)**2
MIP=skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear); P=lambda c,a=1:skia.Paint(AntiAlias=True,Color=skia.Color(*c[:3],int(255*cl(a)))); BL=lambda r:skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,r)
CREAM=(255,243,220); GO=(255,208,90); RED=(172,20,20); GRN=(18,104,58); INK=(40,20,8)
def grade(i,seed=1):
    a=i[:,:,:3].astype(np.float32); m=a.mean(2,keepdims=True); a=np.clip(m+(a-m)*1.26,0,255); a=255*(a/255)**1.12*1.04; b=cv2.resize(cv2.GaussianBlur(cv2.resize(np.clip(a-185,0,255),None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA),(0,0),7),(a.shape[1],a.shape[0])); return np.clip(a+b*.5,0,255).astype(np.uint8)
_p={}
def pl(n):
    """plate pack: f full, e empty, z nearness (quarter), v nearest person id, ids -> sprites"""
    if n in _p: return _p[n]
    r=lambda s:cv2.imread(f'{SD}{n}_{VS}_{s}.png',cv2.IMREAD_UNCHANGED); up=lambda i,q=cv2.INTER_CUBIC:i if i.shape[1]==W else cv2.resize(i,(W,H),interpolation=q); rgba=lambda i:cv2.cvtColor(grade(up(i)),cv2.COLOR_BGR2RGBA); d=dict(f=rgba(r('F')),j={k:tuple(v) for k,v in json.load(open(f'{SD}{n}_{VS}.json')).items()})
    if r('Z') is None: _p[n]=d; return d
    z=up(r('Z')); z=z[:,:,0].astype(np.float32); z/=(65535 if z.max()>256 else 255); z=np.where(z<=0,1,z)*45; q=1/cv2.resize(z,(W//4,H//4),interpolation=cv2.INTER_NEAREST); lo,hi=np.percentile(q,1),np.percentile(q,99); q=np.clip((q-lo)/(hi-lo+1e-9),0,1); d['z']=cv2.GaussianBlur(cv2.dilate(q.astype(np.float32),np.ones((5,5))),(0,0),3)
    I=r('I')
    if I is not None:
        d['e']=rgba(r('E')); I=up(I,cv2.INTER_NEAREST); sc=(65535 if I.dtype==np.uint16 else 255); g=np.rint(I[:,:,2]/sc*255).astype(int)+256*np.rint(I[:,:,1]/sc*255).astype(int); g[(I[:,:,0]>sc*.02)|(g>400)]=0; M=g.max(); d['n']=M; d['id']=g.astype(np.int16)
        _,lb=cv2.distanceTransformWithLabels((g==0).astype(np.uint8),cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL); mp=np.zeros(lb.max()+1,np.int32); k=g>0; mp[lb[k]]=g[k]; d['v']=mp[lb].astype(np.int16); d['s']={}
        if n!='hall':
            for i in range(1,M+1):
                ys,xs=np.where(g==i)
                if len(ys)<30: continue
                a,b,c,e=ys.min(),ys.max()+1,xs.min(),xs.max()+1; d['s'][i]=(a,b,c,e,cv2.GaussianBlur((g[a:b,c:e]==i).astype(np.uint8)*255,(3,3),0))
    _p[n]=d; return d
def paste(im,src,al,y,x):
    h,w=al.shape; y0,x0=max(0,-y),max(0,-x); y1,x1=min(h,H-y),min(w,W-x)
    if y1<=y0 or x1<=x0: return
    a=al[y0:y1,x0:x1,None].astype(np.uint16); d=im[y+y0:y+y1,x+x0:x+x1]; d[:]=((src[y0:y1,x0:x1]*a+d*(255-a))//255).astype(np.uint8)
def people(n,t,land,hop=.0):
    """land(i) = arrival of person i. In a packed room they rise from behind the row in front; on the open floor they drop in. hop = share who bob"""
    d=pl(n); N=d['n']; lt=np.zeros(N+1,np.uint8); fly=[]; bob=[]; rise=n in('crowd','ten')
    for i in range(1,N+1):
        u=(t-land(i))/(.26 if rise else .20)
        if u>=1:
            lt[i]=1
            if hop and i in d['s']:
                ph=(t*.9+i*.6180339*7)%7; h=int(12*math.sin(math.pi*ph/.32)) if ph<.32 and (i*37%100)<hop*100 else 0
                if h>1: bob.append((i,h))
        elif u>0: fly.append((i,u))
    m=cv2.compare(lt[d['v']],0,cv2.CMP_GT); im=d['e'].copy(); cv2.copyTo(d['f'],m,im)
    for i,u in reversed(fly):
        if i not in d['s']: continue
        a,b,c,e,al=d['s'][i]
        if rise:
            k=int((b-a)*(1-eo(u)))
            if k<b-a: q=al.copy(); q[:k]=0; q[k:]=np.minimum(q[k:],al[:b-a-k]) ; src=d['f'][a:b,c:e].copy(); src[k:]=d['f'][a:b-k,c:e]; paste(im,src,q,a,c)
        else: paste(im,d['f'][a:b,c:e],al,a-int(260*(1-u*u)),c)
    for i,h in reversed(bob):   # a small stretch upwards, hidden by whoever stands in front
        a,b,c,e,al=d['s'][i]; y=a-h
        if y<0: continue
        own=d['id'][y:b-h,c:e]; q=np.where((own==0)|(own>=i),al,0).astype(np.uint8); paste(im,d['f'][a:b,c:e],q,y,c)
    return im
class Cam:
    """im plate, c=(x,y) plate point in the middle of the screen, z zoom"""
    def __init__(s,n,im,t,c,z,px=16,py=6,warp=None,shake=0):
        d=pl(n); z=max(z,1.045); mx=W/2/z; my=H/2/z; m=20; cx=min(max(c[0],mx+m),W-mx-m) if W-2*mx>2*m else W/2; cy=min(max(c[1],my+m*.6),H-my-m*.6) if H-2*my>m*1.2 else H/2
        cx+=shake*math.sin(t*95); cy+=shake*math.cos(t*83); s.c=(cx,cy); s.z=z; s.p=(px*math.sin(t*.62),py*math.sin(t*.47+1)); s.d=d['z']
        w,h=W//4,H//4; M=np.float32([[1/z,0,(cx-W/2/z)/4],[0,1/z,(cy-H/2/z)/4]]); D=cv2.warpAffine(d['z'],M,(w,h),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)-.5
        X,Y=_grid(w,h); mxx=cx+(X-W/2)/z+s.p[0]*D; myy=cy+(Y-H/2)/z+s.p[1]*D
        if warp is not None: a,b=warp(mxx,myy); mxx=mxx+a; myy=myy+b
        R=lambda q:cv2.warpAffine(q.astype(np.float32),np.float32([[.25,0,-.375],[0,.25,-.375]]),(W,H),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
        s.im=cv2.remap(im,R(mxx),R(myy),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    def at(s,p,near=None):
        D=(near if near is not None else float(s.d[min(H//4-1,max(0,int(p[1]/4))),min(W//4-1,max(0,int(p[0]/4)))]))-.5; return W/2+s.z*(p[0]-s.c[0]-s.p[0]*D),H/2+s.z*(p[1]-s.c[1]-s.p[1]*D)
_gd={}
def _grid(w,h):
    if (w,h) not in _gd: X,Y=np.meshgrid(np.arange(w)*4+1.5,np.arange(h)*4+1.5); _gd[(w,h)]=(X.astype(np.float32),Y.astype(np.float32))
    return _gd[(w,h)]
_s={}
def png(n):
    if n not in _s:
        i=cv2.cvtColor(cv2.imread(n,-1),cv2.COLOR_BGRA2RGBA)
        if 'coin' in n: i[...,3]=np.where(cv2.GaussianBlur(i[...,:3].max(2),(0,0),1.5)<70,0,i[...,3]); i[...,3]=cv2.GaussianBlur(cv2.erode(i[...,3],np.ones((3,3))),(3,3),0)
        _s[n]=skia.Image.fromarray(i.copy(),skia.kRGBA_8888_ColorType,skia.kUnpremul_AlphaType).withDefaultMipmaps()
    return _s[n]
# ---------------------------------------------------------------- type
def T(c,s,x,y,t,a,sz,col=CREAM,f='Bold',out=9e9,al='l',mw=9e9):
    k=pr(t,a+.05,.24); q=pr(t,out,.13)
    if k<=0 or q>=1: return
    fo=F(f,sz); wd=fo.measureText(s)
    if wd>mw: fo.setSize(sz*mw/wd); wd=fo.measureText(s)
    X=x-(wd/2 if al=='c' else wd if al=='r' else 0); e=eo(k); yy=y+(1-e)*sz*.55-q*sz*.4; c.drawString(s,X+2,yy+5,fo,skia.Paint(AntiAlias=True,Color=skia.Color(0,0,0,int(165*e*(1-q))),MaskFilter=BL(sz*.13))); c.drawString(s,X,yy,fo,P(col,e*(1-q)))
def HD(c,l1,l2,t,a,a2=None,out=9e9,x=None,y=None,al=None,s1=None,s2=None,hi=GO,mw=None):
    al=al or L('l','c'); x=x if x is not None else L(110,540); y=y or L(200,350); s1=s1 or L(74,70); s2=s2 or L(100,94); mw=mw or L(W-200,920)
    T(c,l1,x,y,t,a,s1,CREAM,'Light',out,al,mw); T(c,l2,x,y+s2*1.17,t,a2 if a2 is not None else a+.12,s2,hi,'Bold',out,al,mw)
def tt(c,n,x,y,h,t,a,col=CREAM,al='l',mw=9e9,out=9e9):
    k=pr(t,a,.28)*(1-pr(t,out,.14))
    if k<=0: return
    if n not in _s: i=cv2.imread(f'o/tt_{n}.png',-1)[...,3]; _s[n]=skia.Image.fromarray(np.dstack([np.zeros(i.shape+(3,),np.uint8),i]),skia.kRGBA_8888_ColorType,skia.kUnpremul_AlphaType).withDefaultMipmaps()
    im=_s[n]; z=min(h/160,mw/im.width()); X=x-(im.width()*z/2 if al=='c' else 0); e=eo(k); R=skia.Rect.MakeXYWH(X,y-206*z+(1-e)*h*.6,im.width()*z,300*z)
    c.drawImageRect(im,R.makeOffset(2,6),MIP,skia.Paint(Alphaf=.7*e,ColorFilter=skia.ColorFilters.Blend(skia.Color(0,0,0),skia.BlendMode.kSrcIn),ImageFilter=skia.ImageFilters.Blur(h*.10,h*.10))); c.drawImageRect(im,R,MIP,skia.Paint(Alphaf=e,ColorFilter=skia.ColorFilters.Blend(skia.Color(*col),skia.BlendMode.kSrcIn)))
def pill(c,s,x,y,t,a,col=RED,fg=(255,250,240),sz=54,rot=-2.5,out=9e9,strike=None):
    k=pr(t,a,.2)*(1-pr(t,out,.14))
    if k<=0: return
    e=eo(k); z=1+.7*(1-e); f=F('Bold',sz); wd=f.measureText(s)+sz*.9; c.save(); c.translate(x,y); c.rotate(rot+.7*math.sin(t*1.6+x)); c.scale(z,z); r=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-wd/2,-sz*.78,wd,sz*1.5),sz*.28,sz*.28); c.save(); c.translate(8,12); c.drawRRect(r,skia.Paint(AntiAlias=True,Color=skia.Color(0,0,0,int(130*e)),MaskFilter=BL(14))); c.restore(); c.drawRRect(r,P(col,e)); c.drawString(s,-f.measureText(s)/2,sz*.35,f,P(fg,e))
    if strike is not None: q=eo(pr(t,strike,.3)); (q>0) and c.drawLine(-wd*.44,sz*.12,-wd*.44+wd*.88*q,-sz*.16,skia.Paint(AntiAlias=True,Color=skia.Color(*RED),StrokeWidth=sz*.16,StrokeCap=skia.Paint.kRound_Cap))
    c.restore()
def num(c,s,sub,x,y,t,a,sz=130,col=GO,al='c',out=9e9,ssz=None):
    k=pr(t,a,.24)*(1-pr(t,out,.14))
    if k<=0: return
    c.save(); c.translate(x,y); z=1+.5*(1-back(k)); c.scale(z,z); T(c,s,0,0,t,a-.2,sz,col,al=al,out=out); c.restore(); sub and T(c,sub,x,y+(ssz or sz*.34)*1.12+6,t,a+.05,ssz or sz*.34,CREAM,'Medium',al=al,out=out)
def lab(c,p,q,s1,s2,t,a,al='l',out=9e9,sz=46,col=GO):
    k=eo(pr(t,a,.32))*(1-pr(t,out,.14))
    if k<=0: return
    x,y=p; f1=F('Bold',sz); w_=f1.measureText(s1); xs=(x-14 if q[0]<x else x+w_+14) if al=='l' else (x-w_/2-14 if q[0]<x-w_/2 else x+w_/2+14 if q[0]>x+w_/2 else x); ys=y-sz*.3 if xs!=x else y+(sz*1.35 if s2 else 16); e=(lerp(xs,q[0],k),lerp(ys,q[1],k)); c.drawLine(xs+2,ys+4,e[0]+2,e[1]+4,skia.Paint(AntiAlias=True,Color=skia.Color(0,0,0,110),StrokeWidth=5,MaskFilter=BL(4))); c.drawLine(xs,ys,*e,skia.Paint(AntiAlias=True,Color=skia.Color(*CREAM),StrokeWidth=3.5)); c.drawCircle(*e,8,P(CREAM)); T(c,s1,x,y,t,a-.05,sz,col,out=out,al=al); s2 and T(c,s2,x,y+sz*.95,t,a+.05,sz*.8,CREAM,'Medium',out=out,al=al)
def mark(c,ok,x,y,t,a,r=52,out=9e9):
    k=pr(t,a,.22)*(1-pr(t,out,.12))
    if k<=0: return
    z=back(k); c.save(); c.translate(x,y); c.scale(z,z); c.drawCircle(4,8,r,skia.Paint(AntiAlias=True,Color=skia.Color(0,0,0,120),MaskFilter=BL(10))); c.drawCircle(0,0,r,P(GRN if ok else RED)); q=skia.Paint(AntiAlias=True,Color=skia.Color(*CREAM),Style=skia.Paint.kStroke_Style,StrokeWidth=r*.2,StrokeCap=skia.Paint.kRound_Cap); q.setStrokeJoin(skia.Paint.kRound_Join); p=skia.Path()
    if ok: p.moveTo(-r*.42,r*.03); p.lineTo(-r*.10,r*.36); p.lineTo(r*.45,-r*.32)
    else: p.moveTo(-r*.34,-r*.34); p.lineTo(r*.34,r*.34); p.moveTo(r*.34,-r*.34); p.lineTo(-r*.34,r*.34)
    c.drawPath(p,q); c.restore()
def ex(c,x0=430): 
    s='Example hisaab'; f=F('Medium',L(30,30)); wd=f.measureText(s); x,y=L(x0,540-wd/2),L(H-54,1502); c.drawString(s,x+1,y+3,f,skia.Paint(AntiAlias=True,Color=skia.Color(0,0,0,170),MaskFilter=BL(5))); c.drawString(s,x,y,f,P(CREAM))
def shade(c,top=.0,bot=.0,left=.0,h=None):
    c.drawPaint(VG)
    for v,a,b in((top,(0,0),(0,h or L(470,760))),(bot,(0,H),(0,H-L(330,560))),(left,(0,0),(W*.55,0))):
        if v>0: c.drawRect(skia.Rect.MakeWH(W,H),skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(*a),skia.Point(*b)],[skia.Color(8,5,3,int(255*v)),skia.Color(8,5,3,0)])))
def dim(c,rc,k,feather=60):
    """darken everything except one rounded box"""
    if k<=0: return
    c.saveLayer(None,None); c.drawColor(skia.Color(6,8,12,int(170*k))); c.drawRRect(skia.RRect.MakeRectXY(rc,60,60),skia.Paint(BlendMode=skia.BlendMode.kDstOut,MaskFilter=BL(feather),Color=skia.ColorBLACK)); c.restore()
_d=np.random.default_rng(4).random((70,5))
def dust(c,t,k=1):
    for a,b,s,v,p in _d:
        x=((a+t*(.006+.012*v))%1)*W+14*math.sin(t*.7+p*9); y=((b-t*(.008+.016*s))%1)*H; al=k*(.10+.34*v)*(.55+.45*math.sin(t*1.3+p*20)); r=1.6+3.6*s; al>0 and c.drawCircle(x,y,r,skia.Paint(AntiAlias=True,Color=skia.Color(255,226,170,int(255*al)),MaskFilter=BL(r*.55)))
def beam(c,t,x0,y0,x1,y1,w,k=.10):
    """sun shaft that breathes"""
    a=math.atan2(y1-y0,x1-x0); l=math.hypot(x1-x0,y1-y0); c.save(); c.translate(x0,y0); c.rotate(math.degrees(a)); c.drawRect(skia.Rect.MakeXYWH(0,-w/2,l,w),skia.Paint(BlendMode=skia.BlendMode.kPlus,MaskFilter=BL(w*.16),Shader=skia.GradientShader.MakeLinear([skia.Point(0,0),skia.Point(l,0)],[skia.Color(255,190,110,int(255*k*(.8+.2*math.sin(t*.9)))),skia.Color(255,170,90,0)]))); c.restore()
_keep=[]
def surf(cm): cm.im=np.ascontiguousarray(cm.im); _keep.append(cm.im); del _keep[:-6]; s=skia.Surface(cm.im); return s,s.getCanvas()
def coin(c,x,y,w,rot=0,a=1):
    im=png('../hisaab/o/coin.png'); c.save(); c.translate(x,y); c.rotate(rot); c.drawImageRect(im,skia.Rect.MakeXYWH(-w/2,-w/2,w,w),MIP,skia.Paint(Alphaf=cl(a))); c.restore()
def cc(n,*q):
    """camera path: (time,(x,y as share of plate),zoom)"""
    def f(t):
        a=q[0]
        for b in q[1:]:
            if t<b[0]: u=eio((t-a[0])/(b[0]-a[0])); return (lerp(a[1][0],b[1][0],u)*W,lerp(a[1][1],b[1][1],u)*H),lerp(a[2],b[2],u)
            a=b
        return (a[1][0]*W,a[1][1]*H),a[2]
    return f
# ---------------------------------------------------------------- scenes
def g1(t):
    ld=lambda i:-1 if i<=34 else .10+(i-34)*.0265; k=cc('crowd',(0,(.56,.56),1.16),(3.9,(.5,.5),1.045))(t); s,c=surf(q:=Cam('crowd',people('crowd',t,ld,.3),t,*k)); beam(c,t,*L((60,60,1150,1050),(60,500,900,1700)),L(420,420),.13); shade(c,L(.62,.55)); dust(c,t)
    tt(c,'a1',L(960,540),L(150,370),L(92,92),t+.4,0,CREAM,'c',L(1700,900)); tt(c,'a2',L(960,540),L(290,510),L(124,122),t+.4,0,GO,'c',L(1700,920)); return s
def g2(t):
    a=A(12)-.10; k=cc('ten',(a,(.62,.56),1.22),(a+2,(.74,.52),1.5))(t); s,c=surf(Cam('ten',people('ten',t,lambda i:-1,.55),t,*k)); shade(c,.55,h=520); dust(c,t,.7); HD(c,'Darwaza bhi band','nahi hoga.',t,a+.04,A(15)-.1,s1=84,s2=122); return s
def g3(t):
    a=A(17)-.10; b=A(30)-.12; ld=lambda i:-1
    k=cc('crowd',(a,L((.66,.66),(.6,.72)),1.45),(b,L((.60,.62),(.55,.7)),1.32),(b+.5,(.5,.5),1.06),(A(43),(.52,.52),1.13))(t); s,c=surf(Cam('crowd',people('crowd',t,ld,.4),t,*k)); beam(c,t,*L((60,60,1150,1050),(60,500,900,1700)),420,.12); shade(c,L(.72,.62),h=L(560,860)); dust(c,t)
    HD(c,'Ek baar mein fit','30 log',t,A(21)-.1,A(24)-.1,b-.05,s2=L(140,150)); HD(c,'Paise diye','200 logon ne',t,b,A(31)-.1,A(38)-.1,s2=L(140,140)); HD(c,'Aur ye','galti nahi hai.',t,A(38)-.05,A(40)-.1,s2=L(128,120)); return s
def bars(c,q,t,ang,gk,rk):
    """barbell on its pivot; plates slide on. gk rk 0..1"""
    pv=pl('bar')['j']['piv']; x,y=q.at(pv,.8); z=q.z
    for sh in(1,0):
        c.save(); c.translate(x,y)
        if sh: c.translate(L(120,70)*z,L(46,30)*z)
        c.rotate(ang); c.scale(z,z); c.translate(-pv[0],-pv[1])
        for n,k,dx,dy in(('bar',1,0,0),('green',gk,-1,-.55),('red',rk,1,-.55)):
            if k<=0: continue
            e=1-(1-cl(k))**2; im=png(f'{SD}bar_{VS}_{n}.png'); o=(1-e)*L(620,520); w_=skia.Paint(Alphaf=cl(k*4)*(.42 if sh else 1))
            if sh: w_.setColorFilter(skia.ColorFilters.Blend(skia.Color(14,4,34),skia.BlendMode.kSrcIn)); w_.setImageFilter(skia.ImageFilters.Blur(20,20))
            else: w_.setColorFilter(skia.ColorFilters.Matrix([1.45,0,0,0,.035, 0,1.45,0,0,.03, 0,0,1.45,0,.03, 0,0,0,1,0]))
            c.drawImageRect(im,skia.Rect.MakeXYWH(dx*o*.25,dy*o,W,H),MIP,w_)
        c.restore()
def side(q,n,ang):
    """screen point of a barbell end"""
    j=pl('bar')['j']; pv=q.at(j['piv'],.8); p=q.at(j[n],.8); a=math.radians(ang); dx,dy=p[0]-pv[0],p[1]-pv[1]; return pv[0]+dx*math.cos(a)-dy*math.sin(a),pv[1]+dx*math.sin(a)+dy*math.cos(a)
def g4(t):
    a=A(43)-.12; an=5*math.sin((t-a)*2.6)*math.exp(-(t-a)*.35); k=cc('bar',(a,(.5,.6),1.06),(a+3.2,(.5,.58),1.18))(t); s,c=surf(q:=Cam('bar',pl('bar')['f'],t,*k,shake=5*(1-pr(t,a+.1,.25)))); beam(c,t,100,0,1300,1000,460,.12); bars(c,q,t,an,1,1); shade(c,.55); dust(c,t); HD(c,'Gym ka poora hisaab','isi par tika hai.',t,a+.02,A(47)-.1,s2=112,x=960,al='c',y=150); return s
def g5(t):
    a=A(51)-.12; j=pl('cost')['j']; P0=[(.36,.48),(.5,.48),(.64,.48)]; k=cc('cost',(a,(.5,.5),1.05),(A(57)-.45,(.5,.5),1.08),(A(57)+.1,P0[0],1.17),(A(60)-.4,P0[0],1.21),(A(60)+.1,P0[1],1.17),(A(63)-.4,P0[1],1.21),(A(63)+.1,P0[2],1.17),(A(69)-.35,P0[2],1.21),(A(69)+.25,(.5,.5),1.05),(A(74),(.5,.52),1.09))(t); s,c=surf(q:=Cam('cost',pl('cost')['f'],t,*k)); beam(c,t,200,0,1250,1050,430,.10); shade(c,.55); dust(c,t)
    HD(c,'Chhote sheher ka','ek gym lo',t,a+.02,A(55)-.1,A(57)-.45,x=960,al='c',y=150); e=A(69)-.35; big=t>=e
    for i,(w,am,n,v) in enumerate((('Kiraya',57,'72,000',58),('Staff',60,'80,000',61),('Bijli, marammat, ads',63,'48,000',67))):
        x,y=q.at(j['t%d'%i]); z=lerp(1,.62,eio(pr(t,e,.5))); o=[A(60)-.42,A(63)-.42,9e9][i]
        if t<e: num(c,'₹'+n,w,min(max(x,430),W-360),y-L(70,60)-60,t,A(am)-.05,150,GO,out=o,ssz=56)
        else: num(c,'₹'+n,w,min(x,W-250),y-84,t,e-1+i*.01,82,CREAM,ssz=44)
    if big: (T(c,'Mahine ke',560,150,t,A(69)-.05,84,CREAM,'Light'),num(c,'₹2,00,000',None,1000,150,t,A(72)-.12,140,GO,al='l'))
    ex(c); return s
def g6(t):
    a=A(74)-.10; b=A(79)-.15; e=A(88)-.12; N=pl('crowd')['n']; ld=lambda i:b+(i-1)*(A(84)-b+.4)/N; k=cc('crowd',(a,(.55,.6),1.28),(b,(.55,.58),1.22),(e,(.5,.5),1.05),(A(94),(.5,.52),1.10))(t); s,c=surf(Cam('crowd',people('crowd',t,ld,.25),t,*k)); beam(c,t,60,60,1150,1050,420,.13); shade(c,.66,h=560); dust(c,t)
    HD(c,'Ek aadmi ki fees','₹1,000',t,a+.02,A(76)-.1,b-.02,s2=160); n=int(200*eio(pr(t,b,A(84)-b+.4)))
    if b<=t<e: num(c,str(n),None,110+F('Bold',230).measureText('200'),310,t,b-.3,230,GO,al='r'); T(c,'log chahiye',110+F('Bold',230).measureText('200')+40,230,t,A(82)-.1,72,CREAM,'Light'); T(c,'sirf kharcha nikaalne ke liye',110+F('Bold',230).measureText('200')+40,310,t,A(83)-.1,60,CREAM,'Medium')
    HD(c,'Kamai abhi','shuru bhi nahi hui.',t,e+.02,A(90)-.1,s2=118); ex(c); return s
def g7(t):
    a=A(94)-.12; j=pl('top')['j']; a30=A(103)-.05; a60=A(123); a140=A(132)-.15
    ld=lambda i:a30+(i-1)*.052 if i<=30 else a60+(i-31)*.05 if i<=60 else a140+(i-61)*.0098
    k=cc('top',(a,L((.28,.5),(.5,.42)),L(1.62,1.42)),(a30-.3,L((.27,.5),(.5,.42)),L(1.42,1.34)),(A(117),L((.27,.5),(.5,.42)),L(1.36,1.30)),(a60-.2,L((.28,.5),(.5,.42)),L(1.36,1.30)),(a140-.35,L((.28,.5),(.5,.43)),L(1.30,1.26)),(a140+.35,(.5,.5),1.045),(A(141)-.2,(.5,.5),1.06),(A(141)+.5,L((.68,.5),(.5,.50)),L(1.28,1.08)),(A(148),L((.70,.5),(.5,.50)),L(1.34,1.13)))(t)
    s,c=surf(q:=Cam('top',people('top',t,ld,.35 if t>a30+2 else 0),t,*k,px=20,py=8)); u=eio(pr(t,A(141)-.15,.5))
    I=pl('top'); 
    if u>0:
        ys,xs=np.where(I['id'][::8,::8]>60); x0,y0=q.at((xs.min()*8,ys.min()*8)); x1,y1=q.at((xs.max()*8,ys.max()*8)); dim(c,skia.Rect.MakeLTRB(x0-30,y0-30,x1+30,y1+40),u)
    shade(c,L(.70,.72),L(.55,0),h=L(300,720)); dust(c,t,.6); y=L(112,350); o=L(1,0)
    def one(s1,s2,a_,b_,out):   # one line on wide, two on tall
        if V: HD(c,s1,s2,t,a_,b_,out)
        else:
            f1=F('Light',72); f2=F('Bold',84); w_=f1.measureText(s1)+22+f2.measureText(s2); x=960-w_/2; T(c,s1,x,y,t,a_,72,CREAM,'Light',out); T(c,s2,x+f1.measureText(s1)+22,y,t,b_,84,GO,'Bold',out)
    one('Gym ka','floor dekho',a+.02,A(95)-.1,A(97)-.2); one('Machine hatao,','raasta chhodo',A(97)-.12,A(99)-.1,a30-.05); one('Ek baar mein','kareeb 30 log',a30+.02,A(107)-.1,A(110)-.15); one('Shaam 7 se 9','sabse zyada bheed',A(110)-.08,A(114)-.1,A(117)-.1); one('Ek aadmi','1 ghanta',A(117)-.05,A(119)-.1,a60-.05); one('Rush mein','60 log aa sakte hain',a60+.02,A(127)-.1,a140-.1); one('Paise diye','200 ne',a140+.05,A(134)-.1,A(137)-.12); one('Jagah hai','60 ki',A(137)-.05,A(139)-.1,A(141)-.12); one('Baaki 140','kahan hain?',A(141)-.02,A(146)-.1,9e9)
    if A(110)-.1<t<a60:   # wall clock of the rush hours
        x,y_=L((1640,330),(540,1330)); r=L(150,130); z=back(pr(t,A(110)-.1,.25))*(1-pr(t,a60-.2,.2)); c.save(); c.translate(x,y_); c.scale(z,z); c.drawCircle(8,14,r,skia.Paint(AntiAlias=True,Color=skia.Color(0,0,0,130),MaskFilter=BL(16))); c.drawCircle(0,0,r,P(CREAM)); c.drawCircle(0,0,r,skia.Paint(AntiAlias=True,Color=skia.Color(*RED),Style=skia.Paint.kStroke_Style,StrokeWidth=r*.10)); h=7+2*eio(pr(t,A(111),A(114)-A(111)+.3)); R_=skia.Rect.MakeLTRB(-r*.8,-r*.8,r*.8,r*.8); p=skia.Path(); p.moveTo(0,0); p.arcTo(R_,120,60*(h-7)/2+.1,False); p.close(); c.drawPath(p,P(GO))
        for m in range(12): c.save(); c.rotate(m*30); c.drawRect(skia.Rect.MakeXYWH(-2.5,-r*.86,5,r*.12),P(INK)); c.restore()
        for an_,l_,w_ in((h*30,.5,9),((h%1)*360,.74,6)): c.save(); c.rotate(an_); c.drawLine(0,r*.1,0,-r*l_,skia.Paint(AntiAlias=True,Color=skia.Color(*INK),StrokeWidth=w_,StrokeCap=skia.Paint.kRound_Cap)); c.restore()
        c.restore()
    if t>a140 and not V:
        x,_=q.at(j['A']); x2,_=q.at(j['B']); xc,_=q.at(j['C']); num(c,'60','andar',(x+x2)/2,H-100,t,A(137),L(110,90),CREAM,out=A(141)-.1); num(c,'140','bahar',xc,H-100,t,A(139),L(110,90),GO,out=A(141)-.1)
    elif t<a140 and t>a30: n=min(30,max(0,int((t-a30-.1)/.052))) if t<a60 else 30+min(30,max(0,int((t-a60-.1)/.05))); num(c,str(n),None,*L((1700,900),(540,1370)),t,a30,L(210,200),GO,out=A(110)-.15 if t<A(116) else 9e9) if (t<A(110) or t>a60) else None
    ex(c,1640); return s
def bedw(t,ring,br=1):
    """alarm shakes, blanket breathes"""
    j=pl('bedroom')['j']; cx,cy=j['clk']; r=L(105,62)
    bx,by,bw,bh=L((1050,560,400,170),(560,1085,250,110)); am=L(7,5)
    def f(X,Y):
        g=np.exp(-(((X-cx)/r)**2+((Y-cy)/r)**2)**3); b=np.exp(-(((X-bx)/bw)**2+((Y-by)/bh)**2)); return g*ring*4.5*math.sin(t*76),g*ring*2*math.cos(t*61)+b*br*am*math.sin(t*2.1)
    return f
def zz(c,x,y,t,sz=70,up=230):
    for i in range(3): u=((t*.42+i/3)%1); T(c,'z',x+90*u+16*math.sin(t*2+i*2),y-230*u,9,0,sz*(.5+.7*u),CREAM) if 0 else c.drawString('z',x+90*u+16*math.sin(t*2+i*2),y-up*u,F('Bold',sz*(.5+.7*u)),P(CREAM,.9*math.sin(math.pi*u)))
def g8(t):
    a=A(148)-.10; b=A(153)-.12; j=pl('bedroom')['j']; ring=1 if (t-a)%1.1<.62 and t<b+.2 else 0; k=cc('bedroom',(a,L((.60,.52),(.5,.55)),L(1.30,1.34)),(b-.2,L((.52,.5),(.5,.55)),L(1.10,1.22)),(b+.4,(.5,.6),1.3))(t); s,c=surf(q:=Cam('bedroom',pl('bedroom')['f'],t,*k,warp=bedw(t,ring))); beam(c,t,*L((180,40,1200,1000),(60,700,700,1300)),L(380,300),.12); shade(c,L(.5,.55)); dust(c,t)
    x,y=q.at(j['clk'])
    if ring:
        for m in(-1,1):
            for r in(1.25,1.55): R=L(105,70)*q.z*r; c.drawArc(skia.Rect.MakeLTRB(x-R,y-R,x+R,y+R),-90+m*48-16,32,False,skia.Paint(AntiAlias=True,Color=skia.Color(*GO),Style=skia.Paint.kStroke_Style,StrokeWidth=7,StrokeCap=skia.Paint.kRound_Cap))
    hx,hy=q.at(L((1500,450),(960,1130))); zz(c,min(hx,W-L(150,240)),hy,t,L(84,70))
    HD(c,'Ghar par.','So rahe hain.',t,a+.02,A(150)-.1,b-.1,x=L(960,540),al='c',y=L(140,370),s2=L(112,112))
    return s
def g8b(t):
    a=A(153)-.12; m=A(160)-.12; k=cc('shoes',(a,(.36,.64),1.30),(m-.2,(.40,.64),1.36),(m+.35,(.84,.56),1.42),(A(164),(.86,.55),1.5))(t); s,c=surf(Cam('shoes',pl('shoes')['f'],t,*k)); beam(c,t,200,0,1250,1050,430,.12); shade(c,.62); dust(c,t); kw=dict(x=960,al='c',y=150); HD(c,'Pehli January:','naye joote',t,a+.02,A(156)-.1,m-.05,s2=122,**kw); HD(c,'Aur','nayi bottle',t,m+.02,A(160)-.02,s2=122,**kw); return s
def g8c(t):
    a=A(164)-.12; k=cc('bedroom',(a,(.36,.66),1.30),(A(170),(.33,.68),1.5))(t); s,c=surf(Cam('bedroom',pl('bedroom')['f'],t,*k,warp=bedw(t,0))); beam(c,t,180,40,1200,1000,380,.12); shade(c,.5); dust(c,t); HD(c,'Saal bhar ka','plan bhi',t,a+.02,A(168)-.1,x=1330,al='c',y=190,s2=130); return s
def g9(t):
    a=A(170)-.12; go={3:0,5:1,8:2,9:3}; N=10; im=people('ten',t,lambda i:-1,.0); d=pl('ten')
    k=cc('ten',(a,(.42,.6),1.12),(A(173),(.42,.6),1.18),(A(183),(.44,.6),1.24))(t)
    # four of them leave: they shrink down and fade out
    order=sorted(d['s'],key=lambda i:d['s'][i][2]); gone=[order[z] for z in(2,4,7,8)]; u=[eio(pr(t,A(176)-.05+m*.22,.32)) for m in range(4)]
    if t>A(176)-.1 and os.path.exists(f'{SD}tenb_{VS}_F.png'):
        g=pl('tenb')['f']; m=np.zeros((H,W),np.uint8)
        for i,v in zip(gone,u):
            if v>0: a0,b0,c0,e0,_=d['s'][i]; cv2.rectangle(m,(c0-14,a0-20),(e0+60,b0+40),int(255*v),-1)
        m=cv2.GaussianBlur(m,(0,0),6)[...,None].astype(np.uint16); im=((g*m+im*(255-m))//255).astype(np.uint8)
    s,c=surf(q:=Cam('ten',im,t,*k)); shade(c,.62,h=520); dust(c,t,.7); HD(c,'March aate aate','jim khaali' if 0 else 'kya hota hai?',t,a+.02,a+.3,A(173)-.1); HD(c,'100 mein se 40','aana band.',t,A(173)-.03,A(178)-.1,s2=128)
    for i,v in zip(gone,u):
        if v>0: a0,b0,c0,e0,_=d['s'][i]; x,y=q.at(((c0+e0)/2,(a0+b0)/2)); mark(c,False,x,y,t,A(176)-.05+gone.index(i)*.22+.1,46)
    return s
def g10(t):
    a=A(183)-.12; b=A(186)-.05; k=cc('shoes',(a,(.42,.66),1.36),(A(189),(.46,.62),1.16))(t); s,c=surf(q:=Cam('shoes',pl('shoes')['f'],t,*k)); beam(c,t,200,0,1250,1050,430,.12); shade(c,.60); dust(c,t); HD(c,'Joote ghar par.','Paise gym mein.',t,a+.02,b,x=960,al='c',y=150,s2=122); return s
def g11(t):
    a=A(189)-.12; b=A(197)-.12; e=A(207)-.12; N=pl('crowd')['n']; k=cc('crowd',(a,(.5,.5),1.05),(b,(.6,.62),1.34),(e,(.58,.6),1.26),(A(212),(.5,.5),1.06))(t); s,c=surf(Cam('crowd',people('crowd',t,lambda i:a+.1+i*.013,.45),t,*k,shake=3.5*(b>t>A(193)))); beam(c,t,60,60,1150,1050,420,.12); shade(c,.68,h=580); dust(c,t)
    HD(c,'Ab socho,','sab roz aane lagein?',t,a+.02,A(193)-.1,b-.05,s2=122); T(c,'Gym ko lena padega',110,170,t,b,64,CREAM,'Light',out=e-.05)
    for i,(s_,q_) in enumerate((('Badi jagah',199),('Zyada machine',203),('Zyada staff',205))): pill(c,s_,[320,920,1530][i],300,t,A(q_)-.1,(255,208,90),INK,72,[-3,2,-2][i],out=e-.05)
    HD(c,'Aur fees','',t,e+.02,out=9e9); pill(c,'₹1,000',470,330,t,A(209)-.12,CREAM,INK,150,-3,strike=A(210)-.05); T(c,'nahi rahegi',860,350,t,A(210),88,GO); return s
def g12(t):
    a=A(212)-.12; j=pl('split')['j']; k=cc('split',(a,(.72,.6),1.30),(A(220)-.3,(.68,.6),1.24),(A(222)+.2,(.5,.52),1.06),(A(228),(.48,.52),1.09))(t); d=pl('split'); bob=5*math.sin(t*13)
    px,py=j['t'][0],j['t'][1]+150
    def wp(X,Y): g=np.exp(-(((X-px)/75)**2+((Y-py)/125)**2)**2); b=np.exp(-(((X-560)/330)**2+((Y-560)/150)**2)); return g*0,g*bob+b*6*math.sin(t*2.1)
    s,c=surf(q:=Cam('split',d['f'],t,*k,warp=wp)); shade(c,.62,h=430); dust(c,t,.8); HD(c,'Jo roz aata hai,','uski fees sasti',t,a+.02,A(217)-.1,A(220)-.1,x=960,al='c',y=130); HD(c,'Paise wo bhar raha hai','jo so raha hai',t,A(220)-.04,A(224)-.1,x=960,al='c',y=130)
    x,y=q.at(j['b']); zz(c,x+30,y+60,t,62,110); f0=A(220)-.1
    p,r=q.at(j['b1']),q.at(j['t1'])
    for i in range(9):
        u=(t-f0-i*.30)/1.0
        if 0<u<1: X=lerp(p[0]-40,r[0]+20,u); Y=lerp(p[1]+20,r[1]+10,u)-330*4*u*(1-u)*.8; coin(c,X,Y,210*min(1,u*6,(1-u)*6),360*u*.3)
    return s
def g13(t):
    a=A(228)-.12; b=A(236)-.1; e=A(246)-.12; N=pl('crowd')['n']; ld=lambda i:e+.75+i*.017 if i!=0 else -1; k=cc('crowd',(a,(.42,.45),1.30),(b,(.44,.48),1.22),(e,(.46,.5),1.14),(A(255),(.5,.5),1.05))(t); s,c=surf(Cam('crowd',people('crowd',t,ld,.3),t,*k)); beam(c,t,60,60,1150,1050,420,.16); shade(c,.66,h=560); dust(c,t,1.3)
    HD(c,'Par gym waale ko bhi','chain nahi hai.',t,a+.02,A(233)-.1,b-.05,s2=118); HD(c,'Jo aaya hi nahi, wo agle saal','plan kyun lega?',t,b,A(243)-.1,e-.05,s2=118); HD(c,'Har January','naye log dhoondho',t,e+.35,A(250)-.1,s2=118); return s
def g14(t):
    a=A(255)-.12; r=A(273)-.05; g=A(287)-.08; f=A(290)+.12; w=A(295)
    rk=pr(t,r,.30); gk=pr(t,g,.30); u=t-r-.24; an=0
    if t<r+.24: an=1.2*math.sin((t-a)*2.2)
    if u>=0: an=13.5*(1-math.exp(-u*5)*math.cos(u*9))
    if t>w: v=t-w; an=13.5+2.2*math.sin(v*8)*math.exp(-v*2)
    sh=8*(1-pr(t,r+.24,.25))*(t>r+.24)+5*(1-pr(t,g+.24,.2))*(t>g+.24); k=cc('bar',(a,L((.5,.56),(.5,.6)),L(1.20,1.10)),(r-.3,(.5,.55),L(1.10,1.08)),(r+.5,L((.56,.57),(.5,.6)),L(1.14,1.10)),(A(280)-.2,L((.56,.57),(.5,.6)),L(1.16,1.12)),(A(280)+.5,L((.46,.56),(.5,.6)),L(1.14,1.10)),(f+.3,(.5,.55),1.06),(A(298),(.5,.55),1.10))(t)
    s,c=surf(q:=Cam('bar',pl('bar')['f'],t,*k,shake=sh)); beam(c,t,*L((100,0,1300,1000),(0,500,900,1500)),L(460,380),.12); bars(c,q,t,an,gk,rk); shade(c,.60,h=L(480,800)); dust(c,t); cx=L(960,540); y=L(140,340); kw=dict(x=cx,al='c',y=y)
    HD(c,'Apni fees ka','asli daam nikaalo',t,a+.02,A(259)-.1,A(262)-.12,**kw); HD(c,'Saal ka plan','₹12,000',t,A(262)-.05,A(265)-.1,A(267)-.12,s2=L(140,140),**kw); HD(c,'Poore saal mein','10 din gaye?',t,A(267)-.05,A(270)-.1,r-.08,**kw); HD(c,'Poore saal mein','150 din gaye?',t,A(280)-.05,A(280),A(284)-.05,**kw); HD(c,'Wahi','ek din',t,A(284),A(285)-.05,g,**kw); HD(c,'Gym wahi,','machine wahi.',t,f+.1,A(293)-.1,w-.1,**kw); HD(c,'Daam','tumne badla.',t,w-.03,A(296)-.1,s2=L(98,130),**kw)
    x,y_=side(q,'r',an); hh=L(1.36,1.36); up=L(190,150)*q.z; X=min(x+L(60,0),L(1660,800)); num(c,'₹1,200','ek din, 10 din gaye',X,y_-up-L(150,130),t,r+.22,L(120,92),CREAM if t>A(280) else GO,ssz=L(42,36))
    x,y_=side(q,'l',an); num(c,'₹80','ek din, 150 din gaye',max(x,L(330,232)),y_+L(250,210)*q.z,t,g+.22,L(140,104),GO,ssz=L(42,33)); ex(c); return s
DAYS=[2,4,6,9,11,13,16,18,20,23,25,27]
def g15(t):
    a=A(298)-.12; j=pl('cal')['j']; k=cc('cal',(a,L((.6,.42),(.5,.52)),L(1.10,1.08)),(A(309)-.3,L((.66,.42),(.5,.5)),L(1.16,1.12)),(A(309)+.4,L((.70,.44),(.5,.48)),L(1.34,1.26)),(A(315),L((.7,.45),(.5,.48)),L(1.38,1.3)),(A(319),L((.6,.45),(.5,.5)),L(1.12,1.1)))(t); s,c=surf(q:=Cam('cal',pl('cal')['f'],t,*k)); beam(c,t,*L((100,0,1300,1000),(0,600,900,1500)),L(420,330),.12); shade(c,L(0,.5),left=L(.62,0)); dust(c,t)
    p=[q.at(j[m],.35) for m in 'abcd']; bl=lambda u,v:tuple(lerp(lerp(p[0][m],p[1][m],u),lerp(p[3][m],p[2][m],u),v) for m in(0,1)); n=0
    for m,d in enumerate(DAYS):
        ta=A(309)+m*(A(314)-A(309)+.3)/12
        if t>ta: n=m+1; mark(c,True,*bl(((d-1)%7+.5)/7,(290+(d-1)//7*168)/1102),t,ta,L(38,42))
    y=L(330,340); x=L(110,540); kw=dict(x=x,y=y,mw=L(650,900)); HD(c,'Saal ka plan','mat lo.',t,a+.02,A(303)-.1,A(305)-.15,s2=L(120,120),**kw); mark(c,False,L(180,540),L(600,600),t,A(303),L(66,56),A(305)-.15); HD(c,'Pehle','ek mahine ka lo.',t,A(305)-.08,A(306)-.1,A(309)-.15,s2=L(100,108),**kw); HD(c,'Us mahine','12 din gaye?' if t>A(312) else '%d din'%max(1,n),t,A(309)-.05,A(309),A(315)-.12,s2=L(100,112),**kw); HD(c,'Tab lena','saal ka plan.',t,A(315)-.05,A(316)-.1,s2=L(110,112),**kw); return s
def g16c(t):
    a=A(319)-.12; b=A(337)-.12; k=cc('hallc',(a,(.5,.44),1.16),(b,(.5,.42),1.05))(t); s,c=surf(Cam('hallc',pl('hallc')['f'],t,*k,px=20,py=8)); shade(c,.78,.2,h=440); dust(c,t,.6); HD(c,'America ka ek gym chain','Planet Fitness',t,a+.02,A(325)-.1,A(327)-.12,x=960,al='c',y=120); HD(c,'Ek gym mein aate hain','kareeb 300 log',t,A(327)-.05,A(334)-.1,x=960,al='c',y=120); return s
def g16(t):
    a=A(319)-.12; b=A(337)-.12; e=A(347)-.12; d=pl('hall'); rg=A(338)-.1; N=d['n']; ld=lambda i:(-1 if i==1 and 0 else a+.0) if i==1 else rg+(i-2)*(A(345)+.35-rg)/N
    lt=np.array([1 if t>=ld(i) else 0 for i in range(1,N+1)],np.uint8); lt=np.concatenate([[0],lt]); m=cv2.compare(lt[d['v']],0,cv2.CMP_GT); im=d['e'].copy(); cv2.copyTo(d['f'],m,im)
    bx=(d['j']['box'][0]/W,.5); k=cc('hall',(b,(.5,.40),1.55),(A(345)+.3,(.5,.5),1.045),(e,(.5,.5),1.06),(A(359),(.5,.48),1.16))(t); s,c=surf(q:=Cam('hall',im,t,*k,px=22,py=9)); shade(c,.74,.35,h=440); dust(c,t,.5)
    f=k[1]; n=int(6500*eio(pr(t,rg,A(345)+.35-rg)))//10*10; HD(c,'Ek gym ke member','kareeb %s'%format(n,',') if t>A(343) else format(max(n,300),','),t,b,b+.1,e-.05,x=960,al='c',y=130,s2=128); HD(c,'Gym chal raha hai, kyunki','sab ek saath nahi aate.',t,e+.02,A(352)-.1,x=960,al='c',y=130)
    return s
def g17(t):
    a=A(359)-.12; k=cc('shoes',(a,(.5,.55),1.06),(a+6,(.46,.62),1.24))(t); s,c=surf(q:=Cam('shoes',pl('shoes')['f'],t,*k)); beam(c,t,200,0,1250,1050,430,.12); shade(c,.62); dust(c,t); HD(c,'Is mahine tum','kitne din gaye?',t,a+.02,A(362)-.1,x=960,al='c',y=150,s2=122); pill(c,'NUMBER COMMENT KARO',960,400,t,A(365)-.05,GO,INK,72); T(c,'Aise hisaab ke liye subscribe karo',960,540,t,A(369)+.45,48,CREAM,'Medium',al='c'); return s
def hB(t):
    a=127.9; k=cc('shoes',(a,(.45,.6),1.08),(a+3,(.42,.62),1.24))(t); s,c=surf(q:=Cam('shoes',pl('shoes')['f'],t,*k)); beam(c,t,0,500,900,1500,380,.12); shade(c,.6); dust(c,t); tt(c,'b1',540,370,86,t-a+.4,0,CREAM,'c',900); tt(c,'b2',540,510,124,t-a+.4,0,GO,'c',920); return s
SC=[(0,g1),(A(12)-.10,g2),(A(17)-.10,g3),(A(43)-.12,g4),(A(51)-.12,g5),(A(74)-.10,g6),(A(94)-.12,g7),(A(148)-.10,g8),(A(153)-.12,g8b),(A(164)-.12,g8c),(A(170)-.12,g9),(A(183)-.12,g10),(A(189)-.12,g11),(A(212)-.12,g12),(A(228)-.12,g13),(A(255)-.12,g14),(A(298)-.12,g15),(A(319)-.12,g16c),(A(337)-.12,g16),(A(359)-.12,g17),(127.85 if V else 999,hB)]
if V: SC=[q for q in SC if q[1] not in(g2,g8b)]
def g1v(t):   # tall clip keeps the crowd for the door line
    ld=lambda i:-1 if i<=34 else .10+(i-34)*.0265; k=cc('crowd',(0,(.56,.62),1.16),(3.7,(.5,.55),1.045),(5.5,(.5,.6),1.12))(t); s,c=surf(Cam('crowd',people('crowd',t,ld,.3),t,*k)); beam(c,t,60,500,900,1700,420,.13); shade(c,.55); dust(c,t); o=A(12)-.12; tt(c,'a1',540,370,92,t+.4,0,CREAM,'c',900,o); tt(c,'a2',540,510,122,t+.4,0,GO,'c',920,o); HD(c,'Darwaza bhi band','nahi hoga.',t,o+.08,A(15)-.1,s2=116); return s
if V: SC[0]=(0,g1v)
_g=[]
for s in range(3):
    n=np.random.default_rng(s).normal(0,3.2,(H,W)); _g+= [skia.Image.fromarray(np.dstack([np.full((H,W,3),v,np.uint8),np.clip(x,0,30).astype(np.uint8)]),skia.kRGBA_8888_ColorType,skia.kUnpremul_AlphaType) for v,x in((0,-n),(255,n))]
def brand(c): f=F('Bold',26); s='OOPS MY BUSINESS'; wd=f.measureText(s); x,y=L((70,H-92),(540-wd/2-22,1524)); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x,y,wd+44,50),25,25),P(CREAM)); c.drawString(s,x+22,y+34,f,P(INK))
VG=skia.Paint(Shader=skia.GradientShader.MakeRadial(skia.Point(W/2,H/2),math.hypot(W,H)/2,[skia.Color(0,0,0,0),skia.Color(0,0,0,0),skia.Color(0,0,0,115)],[0,.55,1]))
def where(t):
    """output time -> source time, segment start"""
    for a,b in SEG:
        if t<b-a: return a+t,a
        t-=b-a
    a,b=SEG[-1]; return b+t,None
def scene(s,start):
    i=max(k for k,(v,_) in enumerate(SC) if s>=v-1e-6); a=SC[i][0]; q=pr(s,a,.20); fr=SC[i][1](s)
    if i and q<1 and (start is None or a>start+.05):
        x=np.asarray(fr.toarray(colorType=skia.kRGBA_8888_ColorType)); y=np.asarray(SC[i-1][1](a-.001).toarray(colorType=skia.kRGBA_8888_ColorType)); z=1+.10*(1-eo(q)); x=cv2.warpAffine(x,np.float32([[z,0,W/2*(1-z)],[0,z,H/2*(1-z)]]),(W,H)); m=cv2.addWeighted(x,eo(q),y,1-eo(q),0); return m
    return fr.toarray(colorType=skia.kRGBA_8888_ColorType)
def endc(t,u):
    k=cc('crowd',(0,(.5,.55),1.05),(2.4,(.5,.6),1.16))(u); s,c=surf(Cam('crowd',people('crowd',u+50,lambda i:-1,.45),u+3,*k)); shade(c,.62); dust(c,u); HD(c,'Gym ka','poora hisaab',u,.0,.05,s2=112); pill(c,'YouTube par dekho',540,640,u,.25,GO,INK,60); return s.toarray(colorType=skia.kRGBA_8888_ColorType)
def frame(t):
    t=min(t,DUR-.001); s,st=where(t)
    if V and st is None: u=s-SEG[-1][1]; x=endc(t,u); q=eo(pr(u,0,.2)); x=x if q>=1 else cv2.addWeighted(x,q,scene(SEG[-1][1]-.001,SEG[-1][0]),1-q,0)
    else: x=scene(s if st is not None else s,st if V else 0)
    x=np.ascontiguousarray(x); S=skia.Surface(x); c=S.getCanvas(); n=int(t*30)%3; c.drawImage(_g[n*2],0,0); c.drawImage(_g[n*2+1],0,0); brand(c); S.flushAndSubmit(); x[...,3]=255; return x
if __name__=='__main__':
    m=sys.argv[2]
    if m=='nframes': print(int(DUR*30),round(DUR,2))
    elif m=='still':
        n=L(4,8); sz=L((480,270),(240,427)); ims=[cv2.resize(cv2.cvtColor(frame(float(v)),cv2.COLOR_RGBA2BGR),sz,interpolation=cv2.INTER_AREA) for v in sys.argv[4:]]
        while len(ims)%n: ims.append(ims[0]*0)
        cv2.imwrite(sys.argv[3],np.vstack([np.hstack(ims[k:k+n]) for k in range(0,len(ims),n)]))
    elif m=='range':
        f0,f1,out=int(sys.argv[3]),int(sys.argv[4]),sys.argv[5]; p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgba','-s',f'{W}x{H}','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','fast','-crf','20','-threads','1','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',out],stdin=subprocess.PIPE)
        for f in range(f0,f1):
            p.stdin.write(frame(f/30).tobytes())
            if f%200==0: print(f,flush=True)
        p.stdin.close(); p.wait(); print('done',p.returncode)
