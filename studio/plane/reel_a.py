"""IndiGo video. reel_a.py <long|C1..C6> still out t.. | range f0 f1 out | nframes"""
import sys,os,json,math,subprocess,numpy as np,cv2,skia
cv2.setNumThreads(1)
MODE=sys.argv[1] if len(sys.argv)>1 and sys.argv[1] in('long','C1','C2','C3','C4','C5','C6') else 'long'; V=MODE!='long'; W,H=(1080,1920) if V else (1920,1080); L=lambda h,v:v if V else h; VS='V' if V else 'H'
SD=os.environ.get('SD','s/'); w1=json.load(open('work/align1.json')); w2=json.load(open('work/align2.json')); OFF=128.24+.24; A=lambda i:w1[i][1]; B=lambda i:OFF+w2[i][1]; VEND=OFF+142.72; TAIL=2.4
CUT=json.load(open('work/cuts.json')); SEG=dict(long=[(0,VEND)],C1=[(0,CUT[0])],C2=[(CUT[0],CUT[1])],C3=[(CUT[1],128.22)],C4=[(OFF,CUT[2])],C5=[(CUT[2],CUT[3])],C6=[(CUT[3],CUT[4])])[MODE]; DUR=sum(b-a for a,b in SEG)+TAIL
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
    r=lambda s:cv2.imread(f'{SD}{n}_{VS}_{s}.png',cv2.IMREAD_UNCHANGED); up=lambda i,q=cv2.INTER_CUBIC:i if i.shape[1]==W else cv2.resize(i,(W,H),interpolation=q); rgba=lambda i:cv2.cvtColor(grade(up(cv2.convertScaleAbs(i[:,:,:3],alpha=.90) if n in('air','gate') else i)),cv2.COLOR_BGR2RGBA); d=dict(f=rgba(r('F')),j={k:tuple(v) for k,v in json.load(open(f'{SD}{n}_{VS}.json')).items()})
    if r('Z') is None: _p[n]=d; return d
    z=up(r('Z')); z=z[:,:,0].astype(np.float32); z/=(65535 if z.max()>256 else 255); z=np.where(z<=0,1,z)*45; q=1/cv2.resize(z,(W//4,H//4),interpolation=cv2.INTER_NEAREST); lo,hi=np.percentile(q,1),np.percentile(q,99); q=np.clip((q-lo)/(hi-lo+1e-9),0,1); d['z']=cv2.GaussianBlur(cv2.dilate(q.astype(np.float32),np.ones((5,5))),(0,0),3)
    I=r('I')
    if I is None and os.path.exists(f'{SD}{n}_{VS}_E.png'): d['e']=rgba(r('E'))
    if I is not None:
        d['e']=rgba(r('E')) if os.path.exists(f'{SD}{n}_{VS}_E.png') else None; I=up(I,cv2.INTER_NEAREST); sc=(65535 if I.dtype==np.uint16 else 255); g=np.rint(I[:,:,2]/sc*255).astype(int)+256*np.rint(I[:,:,1]/sc*255).astype(int); g[(I[:,:,0]>sc*.02)|(g>500)]=0; M=g.max(); d['n']=M; d['id']=g.astype(np.int16)
        _,lb=cv2.distanceTransformWithLabels((g==0).astype(np.uint8),cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL); mp=np.zeros(lb.max()+1,np.int32); k=g>0; mp[lb[k]]=g[k]; d['v']=mp[lb].astype(np.int16); d['s']={}
        if 0:
            for i in range(1,M+1):
                ys,xs=np.where(g==i)
                if len(ys)<30: continue
                a,b,c,e=ys.min(),ys.max()+1,xs.min(),xs.max()+1; d['s'][i]=(a,b,c,e,cv2.GaussianBlur((g[a:b,c:e]==i).astype(np.uint8)*255,(3,3),0))
    _p[n]=d; return d
def paste(im,src,al,y,x):
    h,w=al.shape; y0,x0=max(0,-y),max(0,-x); y1,x1=min(h,H-y),min(w,W-x)
    if y1<=y0 or x1<=x0: return
    a=al[y0:y1,x0:x1,None].astype(np.uint16); d=im[y+y0:y+y1,x+x0:x+x1]; d[:]=((src[y0:y1,x0:x1]*a+d*(255-a))//255).astype(np.uint8)
class Cam:
    """im plate, c=(x,y) plate point in the middle of the screen, z zoom"""
    def __init__(s,n,im,t,c,z,px=16,py=6,warp=None,shake=0):
        s.n=n; d=pl(n); z=max(z,1.045); mx=W/2/z; my=H/2/z; m=20; cx=min(max(c[0],mx+m),W-mx-m) if W-2*mx>2*m else W/2; cy=min(max(c[1],my+m*.6),H-my-m*.6) if H-2*my>m*1.2 else H/2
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
def lum(n):
    """where the movable thing changes the picture (its body, shadow and reflection)"""
    d=pl(n)
    if 'm' not in d:
        x=cv2.absdiff(d['f'][:,:,:3],d['e'][:,:,:3]).max(2); b=cv2.morphologyEx((x>26).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((15,15))); k,lb,st,_=cv2.connectedComponentsWithStats(b); ar=st[:,4].copy(); ar[0]=0; g=(ar>ar.max()*.10)[lb].astype(np.uint8)*255; g=cv2.GaussianBlur(cv2.dilate(g,np.ones((25,25))),(0,0),9); g[int(H*.822):]=0 if n=='rent' else g[int(H*.822):]; y=cv2.GaussianBlur(cv2.dilate(x,np.ones((9,9))),(0,0),4); d['m']=(np.clip(y.astype(np.float32)*9-60,0,255)*(g/255.)).astype(np.uint8)
    return d['m']
def slide(n,dx,dy=0):
    d=pl(n)
    if abs(dx)<.5 and abs(dy)<.5: return d['f']
    m=lum(n); M=np.float32([[1,0,dx],[0,1,dy]]); a=cv2.warpAffine(m,M,(W,H)); f=cv2.warpAffine(d['f'],M,(W,H),borderMode=cv2.BORDER_REPLICATE); return mixm(d['e'],f,a)
def mixm(e,f,a): a=a[...,None].astype(np.uint16); return ((f*a+e*(255-a))//255).astype(np.uint8)
def sc(n,im,t,path,sh=0,top=.6,h=None,warp=None,beam_=None,left=0,bot=0,d_=.8,px=16,py=6,rt=0):
    q=Cam(n,im,t,*path,shake=sh,px=px,py=py,warp=warp); q.n=n; s,c=surf(q); beam_ and beam(c,t,*beam_); shade(c,top,bot,left,h=h); rt and c.drawRect(skia.Rect.MakeWH(W,H),skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(W*.90,0),skia.Point(W*.40,0)],[skia.Color(8,5,8,int(255*rt)),skia.Color(8,5,8,0)]))); dust(c,t,d_); return s,c,q
def ch(c,k,t,a,out,y=None,h1=None,h2=None):
    """chapter title in Hindi; already on screen when a clip starts with it"""
    a=a-.45 if V else a; y=y or L(118,345); h1=h1 or L(74,82); h2=h2 or L(108,112); tt(c,k+'a',L(960,540),y,h1,t,a,CREAM,'c',L(1700,900),out); tt(c,k+'b',L(960,540),y+h2*1.16,h2,t,a+.05,GO,'c',L(1700,930),out)
def TP(c,l1,l2,t,a,a2=None,out=9e9,s2=None,**k):
    """headline over the scene, centred at the top"""
    HD(c,l1,l2,t,a,a2,out,x=k.get('x',L(960,540)),y=k.get('y',L(108,350)),al=k.get('al','c'),s1=k.get('s1',L(62,68)),s2=s2 or L(92,96),mw=k.get('mw',L(1720,920)))
def LF(c,l1,l2,t,a,a2=None,out=9e9,s2=None,**k): HD(c,l1,l2,t,a,a2,out,x=L(110,540),y=k.get('y',L(200,350)),s2=s2,mw=k.get('mw',L(900,920)))
def big(c,s,x,y,t,a,sz,ok=None,at=None,out=9e9,col=GO):
    num(c,s,None,x,y,t,a,sz,col,out=out)
    if ok is not None: mark(c,ok,x+F('Bold',sz).measureText(s)/2+sz*.55,y-sz*.36,t,at or a+.3,sz*.36,out)
CH=CUT; INDI=(1.0,.80,.24)
def quad(c,q,pre,w,h):
    j=pl(q.n)['j']; mx=sum(j[pre+k][0] for k in 'abcd')/4; my=sum(j[pre+k][1] for k in 'abcd')/4; nr=float(q.d[int(min(H-1,max(0,my))/4),int(min(W-1,max(0,mx))/4)]); D=[skia.Point(*q.at(j[pre+k],nr)) for k in 'abcd']; m=skia.Matrix(); m.setPolyToPoly([skia.Point(0,0),skia.Point(w,0),skia.Point(w,h),skia.Point(0,h)],D); c.save(); c.concat(m)
def ct(c,s,x,y,sz,col,f='Bold',mw=9e9,al='c',glow=0):
    fo=F(f,sz); w=fo.measureText(s); w>mw and fo.setSize(sz*mw/w); w=fo.measureText(s); X=x-w/2 if al=='c' else x-w if al=='r' else x
    glow and c.drawString(s,X,y,fo,skia.Paint(AntiAlias=True,Color=skia.Color(*col,150),MaskFilter=BL(glow))); c.drawString(s,X,y,fo,P(col))
def sgn(c,q,t,*st):
    """board with swapping text. st=(time,line1,line2)"""
    k=max(i for i,z in enumerate(st) if t>=z[0]-1e-6 or i==0); a,l1,l2=st[k]; quad(c,q,'b',1000,491); u=pr(t,a,.28) if k else 1; c.translate(500,245); c.scale(1,max(.04,abs(math.cos(math.pi*(1-u))) if u<1 else 1));
    if u<.5: l1,l2=st[k-1][1:]
    if l2: ct(c,l1,0,-28,168,(62,14,8),mw=900); ct(c,l2,0,170,196,(150,16,10),mw=900)
    else: ct(c,l1,0,70,220,(62,14,8),mw=900)
    c.restore()
def meter(c,q,top,s,col=(255,196,66)): quad(c,q,'m',1000,568); ct(c,top,500,170,104,(190,220,255),'Medium',mw=880); ct(c,s,500,410,240,col,mw=890,glow=26); c.restore()
def tint(n,key,fn):
    """colour every numbered object. fn(ids)->(k,3)"""
    d=pl(n); ck=(n,key)
    if d.get('tk')==ck: return d['tv']
    M=d['n']; C=np.ones((M+1,3),np.float32); C[1:]=fn(np.arange(1,M+1)); m=C[d['id']]; m=cv2.GaussianBlur(m,(3,3),0); o=d['f'].copy(); o[...,:3]=np.clip(d['f'][...,:3].astype(np.float32)*m,0,255).astype(np.uint8); d['tk']=ck; d['tv']=o; return o
def show(n,keep,im=None):
    """only the objects whose number passes keep(v)"""
    d=pl(n); m=((d['v']==0)|keep(d['v'])).astype(np.uint8)*255; return mixm(d['e'],im if im is not None else d['f'],cv2.GaussianBlur(m,(0,0),1.6))
cen=lambda a,b,s=1.05,e=1.12,p=(.5,.5),r=None:cc('',(a,p,s),(b,r or p,e))
_rk={}
def order(n,seed=3):
    if (n,seed) not in _rk: _rk[(n,seed)]=np.random.default_rng(seed).permutation(n)
    return _rk[(n,seed)]
def fl(t,gold,base=1,dimc=(.16,.34,.95)):
    """fleet: 'base' share visible, first 'gold' planes gold"""
    nb=int(round(442*base)); g=int(gold)
    def f(i):
        C=np.ones((len(i),3),np.float32); C[i>nb]=dimc; 
        if g>0: C[i>g]*= (.42,.50,.78); C[i<=g]=(1.12,.80,.16)
        return C
    return tint('fleet',(nb,g),f)
def rw(c,s,x,y,t,a,sz=46,ok=None,out=9e9,al='l'):
    k=eo(pr(t,a,.28))*(1-pr(t,out,.14))
    if k<=0: return
    f=F('Medium',sz); wd=f.measureText(s)+(sz*2.3 if ok is not None else sz*1.2); X=x-(wd/2 if al=='c' else 0)-(1-k)*50; r=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(X,y-sz*1.05,wd,sz*1.62),sz*.8,sz*.8); c.drawRRect(r,skia.Paint(AntiAlias=True,Color=skia.Color(12,8,34,int(205*k)))); c.drawString(s,X+(sz*1.7 if ok is not None else sz*.6),y+sz*.10,f,P(CREAM,k))
    if ok is not None: mark(c,ok,X+sz*.92,y-sz*.24,t,a+.1,sz*.44,out)
def fly(c,p0,p1,t,a,n=10,h=260,w=120,d=.8,st=.09):
    for i in range(n):
        u=(t-a-i*st)/d
        if 0<u<1: coin(c,lerp(p0[0],p1[0],u),lerp(p0[1],p1[1],u)-h*4*u*(1-u),w*min(1,u*6,(1-u)*8),360*u*.5,1)
# ---- 1
def s1(t):
    x=1-eo(pr(t,-.35,1.6)); s,c,q=sc('sale',slide('sale',420*x) if not V else pl('sale')['f'],t,cc('',(0,(.5,.5),1.05),(6.8,L((.47,.53),(.5,.54)),1.13))(t),top=L(.35,.35),h=L(420,900)); sgn(c,q,t,(0,'NAYA','PLANE'),(A(9)-.05,'BECHNA','HAI'),(A(16)-.05,'KIRAYE','PAR')); ch(c,'1',t+(0 if V else .45),0,9e9,y=L(96,345),h1=L(70,82),h2=L(100,112)); return s
def s2(t):
    a=A(20)-.10; g=A(31)-.05; n=min(1,.02+.98*eio(pr(t,a,1.7))); s,c,q=sc('fleet',fl(t,41*eo(pr(t,g,.7)) if t>g else 0,n),t,cc('',(a,(.5,.52),1.05),(g,(.5,.54),1.09),(A(33),L((.5,.42),(.5,.42)),1.20))(t),top=.72,h=L(400,820)); TP(c,'IndiGo ke paas','%d plane'%int(442*n),t,a+.03,A(23)-.2,A(28)-.12,s2=L(130,140)); TP(c,'Poori tarah','apne?',t,A(28)-.05,A(30)-.1,g-.03,s2=L(130,140)); TP(c,'Sirf','41',t,g,g,s2=L(190,200),y=L(96,340)); return s
def s3(t):
    a=A(33)-.10; g=A(44)-.10; n=.06+.94*eio(pr(t,A(39)-.4,1.7)); s,c,q=sc('fleet',fl(t,0,n),t,cc('',(a,(.5,.5),1.16),(A(53),(.5,.53),1.05))(t),top=.72,h=L(400,820)); TP(c,'Ab trick','samjho',t,a+.03,A(35)-.1,A(36)-.1,s2=L(130,140)); TP(c,'Ek saath','sainkdon plane order',t,A(36)-.05,A(39)-.1,g); TP(c,'Bada order,','bhaari discount',t,g+.02,A(49)-.1,s2=L(110,112)); pill(c,'DISCOUNT',L(960,540),L(640,980),t,A(50)-.05,RED,(255,250,240),L(130,110),-5); return s
def s4(t):
    a=A(53)-.10; g=A(63)-.08; e=A(72)-.10; m=A(81)-.10; mv=eio(pr(t,A(78)-.2,1.0)); s,c,q=sc('deal',slide('deal',L(150,70)*mv),t,cc('',(a,(.5,.5),1.05),(g,(.48,.54),1.12),(m,(.5,.52),1.08),(A(92),(.5,.54),1.14))(t),top=.55,h=L(420,880),beam_=L((100,0,900,1000,420,.08),(0,500,800,1500,360,.08))); j=pl('deal')['j']; l,r=q.at(j['l']),q.at(j['r']); up=L(30,24)
    TP(c,'IndiGo ko pada','₹400 crore',t,a+.03,A(58)-.1,g-.03,s2=L(130,140)); TP(c,'Bazaar mein wahi plane','₹450 crore',t,g,A(67)-.1,e-.02,s2=L(130,140)); TP(c,'Leasing company ko','bech diya',t,e+.02,A(78)-.1,m-.02,s2=L(120,130)); TP(c,'₹50 crore upar,','₹400 crore wapas',t,m,A(85)-.05,s2=L(110,108)); up=up if not V else -500; T(c,'IndiGo',l[0],l[1]-up,t,a+.2,L(40,38),CREAM,'Medium',al='c'); T(c,'Leasing company',min(r[0],L(1660,870)),r[1]-up-L(0,8),t,e,L(40,38),CREAM,'Medium',al='c')
    fly(c,(r[0],r[1]+60),(l[0],l[1]+60),t,m-.1,14,L(330,300),L(110,96),.95,.12); ex(c); return s
def s5(t):
    a=A(92)-.10; g=A(102)-.12; s,c,q=sc('air',pl('air')['f'],t,cc('',(a,(.5,.5),1.05),(g,(.46,.5),1.12),(A(106),(.44,.48),1.20))(t),top=.62,h=L(420,860),px=26); TP(c,'Plane kahin','nahi gaya',t,a+.03,A(94)-.1,g-.02,s2=L(110,120)); X,Y,d=L((1330,640,110),(330,1090,116)); [rw(c,z,X,Y+i*d,t,A(k)-.08,L(54,54),True,g-.02) for i,(z,k) in enumerate((('Wahi rang',96),('Wahi staff',98),('Wahi flight',100)))]; TP(c,'Bas maalik','badal gaya',t,g+.02,A(104)-.1,s2=L(140,140)); return s
def s6(t):
    a=A(106)-.10; g=A(112)-.10; k=1+441*eio(pr(t,A(112)-.2,3.6))**1.6 if t>g-.1 else 1+6*pr(t,a+.3,1.6); s,c,q=sc('fleet',fl(t,k),t,cc('',(a,L((.36,.36),(.42,.36)),1.5),(g,L((.40,.40),(.44,.40)),1.4),(A(119),(.5,.53),1.05))(t),top=.74,h=L(400,820)); TP(c,'Usi paise se','agla plane',t,a+.03,A(110)-.1,g-.02,s2=L(120,130)); TP(c,'Ek plane se','desh ki sabse badi',t,g+.02,A(119)-.1,s2=L(104,104)); return s
# ---- 2
def s7(t):
    a=CH[0]; g=A(143)-.08; f=A(152)-.10; s,c,q=sc('rent',pl('rent')['f'],t,cc('',(a,(.5,.5),1.05),(g,L((.44,.5),(.46,.53)),1.10),(f,L((.36,.50),(.40,.55)),L(1.22,1.18)),(A(159),L((.34,.50),(.38,.55)),L(1.30,1.24)))(t),top=.55,h=L(430,880)); v='₹ ?' if t<A(139)-.05 else '₹10 lakh' if t<A(141)-.05 else '₹1 crore' if t<g else '$400,000' if t<f+.75 else '₹3.75 cr'; meter(c,q,'KIRAYA / MAHINA',v,(255,196,66) if t<g or t>f else (120,240,160)); ch(c,'2',t,a+.05,A(139)-.1,y=L(96,345),h1=L(66,82),h2=L(96,112))
    X,Y=L((1180,330),(540,470)); big(c,'₹10 lakh?',X,Y,t,A(139)-.05,L(150,130),False,A(140)+.25,A(141)-.1); big(c,'₹1 crore?',X,Y,t,A(141)-.05,L(150,130),False,A(142)+.2,g-.05); kw=dict(x=L(1240,540),mw=L(1150,920),y=L(170,350)); TP(c,'Naye A320 ka kiraya','kareeb $4 lakh',t,g,A(149)-.1,f-.02,s2=L(120,120),**kw); TP(c,'Yaani har mahine','₹3.75 crore',t,f+.02,A(155)-.1,s2=L(140,140),**kw); return s
def s8(t):
    a=A(159)-.10; u=eio(pr(t,a,1.0))-eio(pr(t,A(162)-.15,.55)); s,c,q=sc('rent',slide('rent',-60*u,-230*u) if not V else pl('rent')['f'],t,cc('',(a,(.5,.5),1.06),(A(168),(.47,.5),1.12))(t),top=.55,h=L(430,880),sh=5*(t>A(163)-.05)*(1-pr(t,A(163)-.05,.3))); meter(c,q,'KIRAYA CHALU','₹3.75 cr'); TP(c,'Plane ude ya khada rahe,','kiraya dena hi hai',t,a+.03,A(164)-.1,s2=L(108,104)); return s
def s9(t):
    a=A(168)-.10; g=A(171)-.08; e=A(182)-.10; s,c,q=sc('deal',pl('deal')['f'],t,cc('',(a,(.5,.5),1.06),(e,(.5,.56),1.16),(A(193),(.52,.55),1.20))(t),top=.62,h=L(430,880),beam_=L((100,0,900,1000,420,.08),(0,500,800,1500,360,.08))); TP(c,'Phir fayda','kya?',t,a+.03,A(169)-.1,g-.02,s2=L(130,140)); TP(c,'Khareedte to ek hi plane mein','₹500 crore phas jaate',t,g+.02,A(173)-.1,e-.02,s2=L(108,100)); TP(c,'Plane purana hua, to bechne ka','sardard bhi tumhara',t,e+.02,A(190)-.1,s2=L(108,104)); return s
def s10(t):
    a=A(193)-.10; g=A(197)-.10; e=A(208)-.08; f=A(216)-.08; up=math.sin(math.pi*pr(t,A(212)-.1,.55)); s,c,q=sc('dollar',slide('dollar',0,-L(46,40)*up),t,cc('',(a,(.5,.5),1.05),(e,(.5,.52),1.10),(f,(.5,.54),1.14),(A(226),(.5,.54),1.18))(t),top=.60,h=L(430,900),sh=6*(t>f+.1)*(1-pr(t,f+.1,.35)),beam_=L((100,0,900,1000,420,.08),(0,500,800,1500,360,.08))); j=pl('dollar')['j']; TP(c,'Par ek','khatra hai',t,a+.03,A(195)-.1,g-.02,s2=L(130,140)); TP(c,'Kiraya dollar mein,','ticket rupaye mein',t,g+.02,A(202)-.1,e-.02,s2=L(104,104)); TP(c,'Dollar sirf','₹1 mehnga',t,e+.02,A(210)-.1,f-.02,s2=L(130,136)); TP(c,'IndiGo par asar kareeb','₹900 crore',t,f+.02,A(219)-.12,s2=L(150,150)); p=q.at(j['d']); pill(c,"+ ₹1",p[0]+L(-150,120),p[1]+L(30,40)-L(46,40)*up,t,A(212)-.05,RED,(255,250,240),L(66,58),-5); return s
def s11(t):
    a=A(226)-.10; g=A(235)-.10; k=107+70*eio(pr(t,A(239)-.1,1.3)); s,c,q=sc('fleet',fl(t,k),t,cc('',(a,(.5,.5),1.12),(CH[1],(.5,.53),1.05))(t),top=.74,h=L(400,820)); TP(c,'Isliye ab IndiGo','tareeka badal raha hai',t,a+.03,A(231)-.1,g-.02,s2=L(100,92)); TP(c,'2030 tak, 100 mein se','40 plane apne*',t,g+.02,A(242)-.1,s2=L(120,120)); T(c,'* apne ya finance lease par',L(960,540),L(1005,1470),t,A(244)-.1,L(36,38),CREAM,'Medium',al='c'); return s
# ---- 3
def s12(t):
    a=CH[1]; n=int(11*pr(t,a-.2,2.6)); s,c,q=sc('gate',show('gate',lambda v:v<=n),t,cc('',(a,(.5,.5),1.05),(A(264),L((.42,.52),(.46,.52)),1.14))(t),top=.62,h=L(430,900)); ch(c,'3',t,a+.05,9e9,y=L(96,345),h1=L(66,82),h2=L(100,120)); return s
def s13(t):
    a=A(264)-.10; s,c,q=sc('rent',pl('rent')['f'],t,cc('',(a,(.5,.5),1.05),(A(273),L((.42,.52),(.44,.54)),1.16))(t),top=.58,h=L(430,880)); meter(c,q,'KAMAI','₹0',(255,110,90)); TP(c,'Zameen par khada plane','₹1 bhi nahi kamata',t,a+.03,A(269)-.1,s2=L(108,108)); return s
def s14(t):
    a=A(273)-.10; x=eo(pr(t,a-.25,1.2)); s,c,q=sc('air',slide('air',L(500,380)*(1-x),L(90,90)*(1-x)),t,cc('',(a,(.5,.5),1.05),(A(278),(.48,.5),1.10))(t),top=.6,h=L(420,860)); TP(c,'Kamai sirf','hawa mein hai',t,a+.03,A(275)-.12,s2=L(120,130)); return s
def s15(t):
    a=A(278)-.10; g=A(287)-.10; s,c,q=sc('gate',pl('gate')['f'],t,cc('',(a,L((.30,.55),(.40,.53)),L(1.4,1.25)),(A(294),L((.36,.52),(.46,.52)),L(1.55,1.38)))(t),top=.72,h=L(470,900)); TP(c,'Ramp par bag ghaseeto,','seedha chalo',t,a+.03,A(283)-.1,g-.02,s2=L(116,120)); TP(c,'Wheelchair bhi','usi raaste se',t,g+.02,A(289)-.1,s2=L(116,120)); return s
def clockd(c,x,y,r,mn,t,a,col=GO,lb='minute'):
    k=back(pr(t,a,.3))
    if k<=0: return
    c.save(); c.translate(x,y); c.scale(k,k); c.drawCircle(0,10,r*1.05,skia.Paint(AntiAlias=True,Color=skia.Color(0,0,0,140),MaskFilter=BL(18))); c.drawCircle(0,0,r,P((22,14,52))); c.drawArc(skia.Rect.MakeLTRB(-r*.86,-r*.86,r*.86,r*.86),-90,360*mn/15,False,skia.Paint(AntiAlias=True,Color=skia.Color(*col),Style=skia.Paint.kStroke_Style,StrokeWidth=r*.16,StrokeCap=skia.Paint.kRound_Cap)); ct(c,'%d'%round(mn),0,r*.20,r*.82,CREAM); ct(c,lb,0,r*.50,r*.24,CREAM,'Medium'); c.restore()
def s16(t):
    a=A(294)-.10; g=A(304)-.10; e=A(318)-.10; s,c,q=sc('gate',pl('gate')['f'],t,cc('',(a,(.5,.52),1.06),(g,(.46,.52),1.12),(e,(.5,.52),1.08),(A(325),(.5,.52),1.12))(t),top=.72,bot=L(.2,.35),h=L(470,900)); TP(c,'Pehle, 2 darwaaze se','13 minute',t,a+.03,A(300)-.1,g-.02,s2=L(130,140)); TP(c,'IndiGo ne khola','teesra darwaaza',t,g+.02,A(307)-.1,A(311)-.1,s2=L(116,112)); TP(c,'CEO ne kaha,','ab 7 minute',t,A(311)-.05,A(315)-.1,e-.02,s2=L(130,136)); TP(c,'6 minute bache.','Kya farak padta hai?',t,e+.02,A(321)-.1,s2=L(104,100))
    v=13-6*eio(pr(t,A(315)-.15,.8)); clockd(c,L(1610,820),L(690,1190),L(170,165),v,t,A(300)-.15,GO if v>7.2 else (120,235,150)); return s
def s17(t):
    a=A(325)-.10; g=A(336)-.10; e=A(348)-.10; s,c,q=sc('air',pl('air')['f'],t,cc('',(a,(.5,.5),1.06),(e,(.46,.5),1.14),(A(355),(.5,.52),1.05))(t),top=.62,bot=.25,h=L(420,860),px=26); TP(c,'Ek plane, din mein','ausat 5 baar',t,a+.03,A(332)-.1,g-.02,s2=L(126,130)); TP(c,'5 × 6 minute =','30 minute roz',t,g+.02,A(346)-.1,e-.02,s2=L(126,126)); TP(c,'Aur plane hain','400 se zyada',t,e+.02,A(351)-.1,s2=L(126,130))
    X=L(960,540); d=L(190,170); t<e and [(lambda x,y:(mark(c,True,x,y,t,A(332)-.1+i*.17,L(54,56)),T(c,'+6',x,y+L(118,120),t,A(340)-.1+i*.12,L(54,54),GO,al='c')))(X+(i-2)*d,L(840,1230)) for i in range(5)]; return s
def s18(t):
    a=A(355)-.10; g=A(359)-.10; s,c,q=sc('rent',pl('rent')['f'],t,cc('',(a,L((.40,.5),(.42,.54)),1.16),(g,L((.36,.5),(.40,.54)),1.22))(t),top=.58,h=L(430,880)); meter(c,q,'KIRAYA','₹3.75 cr'); TP(c,'Kiraya','utna hi hai',t,a+.03,A(356)-.1,s2=L(126,130)); return s
def s19(t):
    a=A(359)-.10; g=A(363)-.10; s,c,q=sc('seats',tint('seats',0,lambda i:np.tile(np.float32([[1.08,.62,.18]]),(len(i),1))),t,cc('',(a,(.5,.5),1.05),(OFF,(.5,.52),1.12))(t),top=.62,h=L(420,860)); TP(c,'Plane jitna','zyada udega',t,a+.03,A(361)-.1,g-.02,s2=L(120,130),y=L(108,300)); TP(c,'har seat par kiraya','utna kam',t,g+.02,A(369)-.1,s2=L(130,140),y=L(108,300)); return s
# ---- 4
def tag(c,q,n,s,hot=0):
    quad(c,q,n,1000,343); ct(c,s,500,240,250,(255,246,226),mw=900,glow=22*hot); c.restore()
def s20(t):
    a=OFF-.05; v0=3200*eo(pr(t,B(12)-.15,.7)) if t>B(8)-.1 else 0; v1=6800*eo(pr(t,a-.2,1.3)); f=lambda v:'₹{:,}'.format(int(v)) if v>1 else '₹ ?'; foc=(1 if t<B(8)-.1 else -1)*(1-eio(pr(t,B(16),.6))); s,c,q=sc('cabin',pl('cabin')['f'],t,cc('',(a,L((.54,.52),(.52,.53)),L(1.10,1.08)),(B(8)-.1,L((.58,.55),(.54,.54)),L(1.22,1.14)),(B(12),L((.42,.55),(.46,.54)),L(1.22,1.14)),(B(17),(.5,.53),1.10),(B(23),(.5,.54),1.16))(t),top=.62,h=L(420,860)); tag(c,q,'t0',f(v0)); tag(c,q,'t1',f(v1)); ch(c,'4',t,a+.05,B(21)-.1,y=L(96,345),h1=L(66,82),h2=L(98,112)); TP(c,'Seat same, flight same.','Dhokha hua?',t,B(21)-.05,B(21)+.1,s2=L(120,130)); T(c,'Example fare',L(960,540),L(1026,1502),t,a+.6,L(30,30),CREAM,'Medium',al='c'); return s
C3=np.float32([(.20,.95,.42),(1.10,.66,.10),(1.10,.17,.12)])
def seatcol(fr,base=(.92,.90,.96)):
    """fr = share sold in each of three price steps"""
    o=order(180); k=tuple(int(60*x) for x in fr)
    def f(i):
        r=o[i-1]; C=np.tile(np.float32(base),(len(i),1))
        for b in range(3): C[(r>=60*b)&(r<60*b+k[b])]=C3[b]
        return C
    return tint('seats',('p',k),f)
def leg(c,t,its,out=9e9):
    n=len(its)
    for i,(s_,a,col) in enumerate(its):
        k=eo(pr(t,a,.25))*(1-pr(t,out,.14)); x,y=L((960+(i-(n-1)/2)*430,970),(185,820+i*140)); 
        if k>0: sz=L(60,54); f=F('Bold',sz); w=f.measureText(s_); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x-w/2-34,y-sz*1.0+(1-k)*40,w+68,sz*1.5),26,26),P(col,k)); c.drawString(s_,x-w/2,y+sz*.10+(1-k)*40,f,P((255,250,238),k))
SX=dict(y=L(108,300))
def s21(t):
    a=B(23)-.10; g=B(33)-.10; e=B(42)-.10; f1=B(50)-.10; f2=B(57)-.10; s,c,q=sc('seats',seatcol((eio(pr(t,B(45)-.1,1.1)),eio(pr(t,f1+.1,1.1)),.75*eio(pr(t,f2+.1,1.0)))),t,cc('',(a,(.5,.5),1.05),(B(60),(.5,.52),1.13))(t),top=.62,bot=.2,h=L(420,860)); TP(c,'Nahi. Saari seat','ek daam par nahi bikti',t,a+.03,B(27)-.1,g-.02,s2=L(100,92),**SX); TP(c,'Socho, plane mein','180 seat',t,g+.02,B(37)-.1,e-.02,s2=L(130,140),**SX); TP(c,'Pehli kuch seat','sabse sasti',t,e+.02,B(45)-.1,f1-.02,s2=L(120,130),**SX); TP(c,'Wo biki, to','agla daam khula',t,f1+.02,B(50)-.05,f2-.02,s2=L(112,116),**SX); TP(c,'Wo bhi biki, to','usse mehnga',t,f2+.02,B(59)-.1,s2=L(120,130),**SX); leg(c,t,(('₹3,200',B(45)-.05,(18,120,62)),('₹4,900',f1+.05,(196,112,10)),('₹6,800',f2+.05,RED))); return s
def s22(t):
    a=B(60)-.10; g=B(65)-.08; e=B(69)-.08; f=B(72)-.10; s,c,q=sc('cabin',pl('cabin')['f'],t,cc('',(a,L((.70,.55),(.68,.55)),L(1.62,1.5)),(B(76),L((.72,.56),(.70,.55)),L(1.80,1.62)))(t),top=.85,h=L(480,860)); tag(c,q,'t1','₹6,800'); tag(c,q,'t0','₹3,200'); TP(c,'Aakhri din','kaun khareedta hai?',t,a+.03,B(62)-.1,g-.02,s2=L(108,104)); TP(c,'Jise','jaana hi hai',t,g+.02,B(66)-.1,f-.02,s2=L(126,130)); X,Y,d=L((1130,560,112),(380,1290,104)); [rw(c,z,X if not V else (190,500,845)[i],Y+i*d if not V else 600,t,B(k)-.08,L(56,46),al=L('l','c')) for i,(z,k) in enumerate((('Shaadi',69),('Interview',70),('Emergency',71)))]; TP(c,'Wo daam','nahi dekhta',t,f+.02,B(74)-.1,s2=L(126,130)); return s
def s23(t):
    a=B(76)-.10; g=B(83)-.10; x=pr(t,g,2.2)**2; s,c,q=sc('air',slide('air',-L(1500,900)*x,-L(300,260)*x),t,cc('',(a,(.5,.5),1.10),(g,(.5,.5),1.05),(B(92),(.5,.5),1.09))(t),top=.62,h=L(420,860)); TP(c,'Par airline ko','ek darr hai',t,a+.03,B(79)-.1,g-.02,s2=L(120,130)); TP(c,'Plane ud gaya, to khaali seat','₹0',t,g+.02,B(91)-.12,s2=L(200,210)); return s
def s24(t):
    a=B(92)-.10; o=order(180,8); u=int(36*eio(pr(t,B(101)-.2,1.0))); s,c,q=sc('seats',tint('seats',('e',u),lambda i:np.where((o[i-1]<u)[:,None],np.float32([[1.1,.16,.12]]),np.float32([[.30,.80,.98]]))),t,cc('',(a,(.5,.52),1.12),(B(106),(.5,.5),1.05))(t),top=.62,h=L(420,860)); TP(c,'July se September,','IndiGo ki',t,a+.03,B(94)-.1,B(98)-.12,s2=L(116,126),**SX); TP(c,'100 mein se kareeb','20 seat khaali',t,B(98)-.08,B(102)-.12,s2=L(126,122),**SX); return s
def s25(t):
    a=B(106)-.10; g=B(113)-.10; s,c,q=sc('seats',seatcol((eio(pr(t,B(109)-.2,1.0)),eio(pr(t,B(111)-.1,.7)),eio(pr(t,B(116)-.2,.8)))),t,cc('',(a,(.5,.5),1.05),(CH[2],(.5,.52),1.12))(t),top=.62,bot=.2,h=L(420,860)); TP(c,'Shuru mein sasti,','taaki plane bhare',t,a+.03,B(110)-.1,g-.02,s2=L(110,108),**SX); TP(c,'Ant mein mehngi,','taaki kamai ho',t,g+.02,B(117)-.1,s2=L(116,116),**SX); return s
# ---- 5
GC=np.float32([1.12,.86,.30])
def coinim(nv,red,blue,extra=0):
    d=pl('coins')
    def f(i):
        C=np.tile(GC,(len(i),1)); C[i<=red]=(1.15,.20,.07); C[(i>red)&(i<=min(100,red+blue))]=(.24,.52,1.05); C[i>100]=(1.25,.16,.10); return C
    im=tint('coins',(red,blue),f); return show('coins',lambda v:(v<=nv)&(v<=100)|(v>100)&(v<=100+extra),im)
def s26(t):
    a=CH[2]; g=B(131)-.10; n=int(100*eio(pr(t,a-.1,2.0))) if not V else 100; s,c,q=sc('coins',coinim(n,0,0),t,cc('',(a,(.5,.5),1.05),(B(140),(.48,.52),1.12))(t),top=.66,h=L(430,880)); ch(c,'5',t,a+.05,g-.02,y=L(96,345),h1=L(66,82),h2=L(100,116)); TP(c,'July se September','2026 ka hisaab',t,g+.02,B(134)-.05,s2=L(112,112)); return s
def s27(t):
    a=B(140)-.10; g=B(150)-.10; e=B(163)-.10; f=B(171)-.10; r=int(41*eio(pr(t,B(143)-.2,1.1))); b=int(59*eio(pr(t,B(151)-.1,B(159)-B(151)))); x=int(8*eio(pr(t,B(160)-.1,.7))); s,c,q=sc('coins',coinim(100,r,b,x),t,cc('',(a,(.5,.52),1.12),(g,(.48,.52),1.10),(e,(.5,.5),1.05),(B(180),(.5,.52),1.10))(t),top=.66,h=L(430,880),sh=6*(t>B(168))*(1-pr(t,B(168),.35)))
    TP(c,'₹100 mein se, sirf fuel mein','₹%d'%max(1,r),t,a+.03,B(143)-.15,g-.02,s2=L(170,180)); TP(c,'Baaki kharcha','kareeb ₹%d'%min(67,b+x),t,g+.02,B(151)-.1,e-.02,s2=L(150,150)); TP(c,'Kamaye ₹100,','kharch ₹108',t,e+.02,B(166)-.1,f-.02,s2=L(140,136)); TP(c,'3 mahine mein nuksaan','₹1,900 crore',t,f+.02,B(174)-.1,s2=L(136,136)); X,Y,d=L((1500,640,88),(0,0,0)); its=(('Kiraya',151),('Staff',152),('Airport',153),('Repair',154),('Dollar ka asar',156))
    if V: [rw(c,z,(300,760,240,560,840)[i],(1396,1396,1480,1480,1480)[i],t,B(k)-.06,42,None,B(159)+.1,'c') for i,(z,k) in enumerate(its)]
    else: [rw(c,z,1500,560+i*92,t,B(k)-.06,46,None,B(159)+.1) for i,(z,k) in enumerate(its)]
    return s
def s28(t):
    a=B(180)-.10; g=B(189)-.10; k=int(442*eio(pr(t,B(197)-.3,1.0))); s,c,q=sc('fleet',fl(t,k) if k else tint('fleet','r',lambda i:np.tile(np.float32([[1.1,.26,.20]]),(len(i),1))) if t>B(188)-.1 else pl('fleet')['f'],t,cc('',(a,(.5,.5),1.10),(B(206),(.5,.53),1.05))(t),top=.74,h=L(400,820)); TP(c,'Desh ki sabse badi airline,','phir bhi ghaata',t,a+.03,B(186)-.1,g-.02,s2=L(116,116)); TP(c,'Par 2024-25 mein munafa','₹7,000 crore se zyada',t,g+.02,B(197)-.1,s2=L(108,98)); return s
def s29(t):
    a=B(206)-.10; s,c,q=sc('dollar',slide('dollar',0,-L(46,40)*math.sin(math.pi*pr(t,B(208)-.1,.55))),t,cc('',(a,(.5,.52),1.06),(B(215),(.5,.54),1.14))(t),top=.60,h=L(430,900),beam_=L((100,0,900,1000,420,.08),(0,500,800,1500,360,.08))); TP(c,'Fuel aur dollar badla, to','poora khel badal gaya',t,a+.03,B(211)-.1,s2=L(104,96)); return s
def s30(t):
    a=B(215)-.10; g=B(230)-.10; s,c,q=sc('cabin',pl('cabin')['f'],t,cc('',(a,(.5,.52),1.06),(g,L((.46,.54),(.5,.54)),1.14),(B(243),(.5,.55),1.20))(t),top=.80,h=L(420,860)); tag(c,q,'t0','+ ₹590' if t>B(237)-.1 else 'SEAT'); tag(c,q,'t1','+ ₹590' if t>B(237)-.1 else 'MEAL'); TP(c,'Ab samajh aaya?','Har cheez ke paise kyun',t,a+.03,B(218)-.1,g-.02,s2=L(100,88)); X,Y,d=L((70,560,96),(330,1290,104)); [rw(c,z,X if not V else (290,730,520)[i],Y+i*d if not V else (606,606,684)[i],t,B(k)-.08,L(40,38),None,g-.02,L('l','c')) for i,(z,k) in enumerate((('Seat ke paise',218),('Khaane ke paise',222),('Extra bag ke paise',225)))]; TP(c,'Ticket ke alaawa, har yaatri se','kareeb ₹590',t,g+.02,B(236)-.1,s2=L(140,140)); return s
def s31(t):
    a=B(243)-.10; g=B(250)-.10; e=B(260)-.10; o=order(180,5); u=int(36*eio(pr(t,B(251)-.15,1.0))); bl=.75+.25*math.sin((t-e)*9) if t>e else 1; kb=int(bl*8); s,c,q=sc('seats',tint('seats',('f',u,kb),lambda i:np.where((o[i-1]<u)[:,None],np.float32([[.18*kb/8,1.05*kb/8,.42*kb/8]]),np.float32([[.62,.60,.72]]))),t,cc('',(a,(.5,.5),1.05),(CH[3],(.5,.52),1.13))(t),top=.62,h=L(420,860)); TP(c,'Agli baar seat chunte waqt','ruko',t,a+.03,B(249)-.1,g-.02,s2=L(140,150),**SX); TP(c,'Kareeb 20% seat','free mein',t,g+.02,B(254)-.1,e-.02,s2=L(130,140),**SX); TP(c,'Pehle','wahi dhoondho',t,e+.02,B(261)-.1,s2=L(120,126),**SX); return s
# ---- 6
def ph(c,q,fn):
    quad(c,q,'s',600,L(1146,1117)); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeWH(600,L(1146,1117)),34,34),True); c.drawRect(skia.Rect.MakeWH(600,1150),skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(0,0),skia.Point(0,1150)],[skia.Color(38,22,96),skia.Color(16,10,46)]))); fn(); c.restore()
def tick_(c,col,y,h): c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(36,y,528,h),36,36),P(col))
def ticket(c,st,col,nm='RAHUL'):
    tick_(c,(255,243,220),130,560); ct(c,'BOARDING PASS',300,205,44,INK,'Medium'); ct(c,'DEL',160,346,98,INK); ct(c,'BOM',440,346,98,INK); c.drawLine(262,312,304,312,skia.Paint(AntiAlias=True,Color=skia.Color(*INK),StrokeWidth=8)); ct(c,'NAME',300,450,38,INK,'Medium'); ct(c,nm,300,545,92,INK); [c.drawCircle(60+i*32,610,4,P(INK)) for i in range(16)]; tick_(c,col,760,170); ct(c,st,300,872,76,(255,250,240),mw=490)
def s32(t):
    a=CH[3]; g=B(273)-.08; st,col=('BOOKED',GRN) if t<B(270)-.1 else ('PLAN BADLA',RED); s,c,q=sc('phone',pl('phone')['f'],t,cc('',(a,(.5,.5),1.05),(B(277),L((.50,.5),(.5,.5)),1.14))(t),top=.60,h=L(420,860),sh=5*(t>B(271))*(1-pr(t,B(271),.3)),beam_=L((100,0,900,1000,420,.07),(0,500,800,1500,360,.07))); ph(c,q,lambda:ticket(c,st,col)); kw=KL(); y,h1,h2=L((96,60,88),(345,82,112)); tt(c,'6a',L(590,540),y,h1,t,a+.05-(.45 if V else 0),CREAM,'c',L(1080,900),g-.02); tt(c,'6b',L(590,540),y+h2*1.16,h2,t,a+.10-(.45 if V else 0),GO,'c',L(1080,930),g-.02); TP(c,'Paise doob gaye?','Nahi',t,g+.02,B(276)-.05,s2=L(170,180),**kw); return s
KL=lambda **k:dict(dict(x=L(590,540),mw=L(980,930)),**k)
def s33(t):
    a=B(277)-.10; g=B(280)-.10; e=B(293)-.10
    def f():
        u=pr(t,g,3.2); ct(c,'BOOKING KE BAAD',300,250,46,(200,215,255),'Medium',mw=520); ct(c,'48:00',300,500,190,GO,mw=530,glow=20); ct(c,'GHANTE',300,590,60,CREAM,'Medium'); tick_(c,GRN if t>B(288)-.1 else (70,56,140),760,170); ct(c,'CANCEL: ₹0' if t>B(288)-.1 else 'CANCEL',300,872,80,(255,250,240),mw=490)
    s,c,q=sc('phone',pl('phone')['f'],t,cc('',(a,L((.50,.5),(.5,.5)),1.14),(e,L((.50,.5),(.5,.5)),1.20),(e+.6,(.5,.5),1.06),(B(318),L((.50,.5),(.5,.5)),1.14))(t),top=.62,h=L(420,860)); ph(c,q,f); TP(c,'Naya','niyam hai',t,a+.03,B(278)-.1,g-.02,s2=L(130,140),**KL()); TP(c,'Booking ke 48 ghante mein','cancel charge ₹0',t,g+.02,B(288)-.1,e-.02,s2=L(110,110),**KL()); TP(c,'Bas','2 shart',t,e+.02,B(294)-.1,s2=L(140,150),**KL()); X=L(150,540); al=L('l','c'); sz=L(46,42); rw(c,'Ticket airline ki website / app se',X,L(500,1390),t,B(297)-.1,sz,True,9e9,al); rw(c,'Desh mein: flight 7+ din door',X,L(610,1476),t,B(306)-.1,sz,True,9e9,al); return s
def s34(t):
    a=B(318)-.10; g=B(324)-.10; e=B(329)-.10; ok=t>e; s,c,q=sc('phone',pl('phone')['f'],t,cc('',(a,L((.50,.48),(.5,.5)),1.18),(B(333),L((.50,.48),(.5,.5)),1.28))(t),top=.62,h=L(420,860)); ph(c,q,lambda:ticket(c,'THEEK HO GAYA' if ok else 'SPELLING GALAT',GRN if ok else RED,'RAHUL' if ok else 'RAHLU')); TP(c,'Naam ki spelling','galat ho gayi?',t,a+.03,B(321)-.1,g-.02,s2=L(112,120),**KL()); TP(c,'24 ghante mein bata do,','free mein theek',t,g+.02,e,s2=L(112,112),**KL()); return s
def dep(c,q,rows,hot):
    w,h=L((1400,468),(1000,753)); quad(c,q,'b',w,h); c.drawRect(skia.Rect.MakeWH(w,h),P((12,12,22))); n=len(rows); H1=h/(n+.75); ct(c,'DEPARTURES',40,H1*.52,H1*.40,(150,190,255),'Medium',al='l')
    for i,(a_,b_,col) in enumerate(rows):
        y=H1*(.75+i); hot==i and c.drawRect(skia.Rect.MakeXYWH(0,y,w,H1),P((58,40,10))); ct(c,a_ if not V else a_[:3],40,y+H1*.70,H1*L(.52,.42),(255,240,210),al='l',mw=w*.44); ct(c,b_,w-40,y+H1*.70,H1*L(.52,.42),col,al='r',mw=w*L(.50,.72),glow=10)
    c.restore()
def s35(t):
    a=B(333)-.10; g=B(345)-.10; e=B(367)-.10; G=(120,240,150); Y=(255,196,66); R_=(255,96,72); r=[('BOM 07:10','ON TIME',G),('GOI 08:20','6+ GHANTE LATE' if t>B(334)-.1 else 'ON TIME',Y if t>B(334)-.1 else G),('BLR 09:45','CANCELLED' if t>B(351)-.1 else 'ON TIME',R_ if t>B(351)-.1 else G)]; s,c,q=sc('depart',pl('depart')['f'],t,cc('',(a,(.5,.5),1.05),(g,(.5,.52),1.09),(e,(.5,.52),1.12),(B(375),(.5,.53),1.15))(t),top=.62,h=L(430,860)); dep(c,q,r,1 if t<g else 2); kw=dict(); TP(c,'Flight 6 ghante se zyada late?','Poora refund, ya doosri flight',t,a+.03,B(339)-.1,g-.02,s2=L(92,76),**kw); TP(c,'Samay par bataye bina cancel?','Refund + ₹10,000 tak',t,g+.02,B(355)-.1,e-.02,s2=L(100,100),**kw); TP(c,'Mausam jaisi wajah ho, to','muaavza nahi milta',t,e+.02,B(372)-.1,s2=L(100,104),**kw); return s
def s36(t):
    a=B(375)-.10; g=B(384)-.02; fl_=max(0,1-abs(t-B(385)-.12)/.16); s,c,q=sc('phone',pl('phone')['f'],t,cc('',(a,L((.50,.5),(.5,.5)),1.10),(B(387),L((.50,.5),(.5,.5)),1.18))(t),top=.62,h=L(420,860))
    def f():
        ct(c,'MERE HAQ',300,150,72,GO)
        for i,(x,y_) in enumerate((('48 ghante','free cancel'),('24 ghante','naam theek'),('6+ ghante late','poora refund'),('Cancel hui','₹10,000 tak'))): k=eo(pr(t,a+.25+i*.22,.25)); tick_(c,(66,46,150),215+i*215,185) if k>0 else None; k>0 and (ct(c,x,300,292+i*215,50,(210,220,255),'Medium',mw=490),ct(c,y_,300,366+i*215,62,(255,246,226),mw=490))
    ph(c,q,f); TP(c,'Ye DGCA ke niyam hain,','sirf IndiGo ke nahi',t,a+.03,B(380)-.1,g,s2=L(104,104),**KL()); TP(c,'Screenshot','le lo',t,g+.02,B(385)-.05,s2=L(150,160),**KL()); fl_>0 and c.drawRect(skia.Rect.MakeWH(W,H),P((255,255,255),.55*fl_)); return s
def s37(t):
    a=CH[4]; g=B(401)-.10; s,c,q=sc('sale',pl('sale')['f'],t,cc('',(a,(.5,.5),1.06),(B(407),(.44,.53),1.18))(t),top=.45,h=430); sgn(c,q,t,(a,'NAAM','INDIGO'),(g,'MAALIK','KAUN?')); TP(c,'IndiGo mein baitho, to yaad rakhna:','plane par naam uska',t,a+.03,B(396)-.1,g-.02,s2=100); TP(c,'Par maalik shaayad','koi aur hai',t,g+.02,B(404)-.1,s2=126); return s
def s38(t):
    a=B(407)-.10; b=B(416)-.1; s,c,q=sc('deal',pl('deal')['f'],t,cc('',(a,(.5,.5),1.06),(a+7,(.5,.55),1.18))(t),top=.7,h=500,beam_=(100,0,900,1000,420,.08)); TP(c,'Tum hote to plane khareedte,','ya kiraye par lete?',t,a+.03,B(412)-.1,s2=104); pill(c,'COMMENT KARO',960,390,t,b,GO,INK,76); T(c,'Aise hisaab ke liye subscribe karo',960,520,t,B(418)+.35,48,CREAM,'Medium',al='c'); return s
SC=[(0,s1),(A(20)-.10,s2),(A(33)-.10,s3),(A(53)-.10,s4),(A(92)-.10,s5),(A(106)-.10,s6),(CH[0]-.01,s7),(A(159)-.10,s8),(A(168)-.10,s9),(A(193)-.10,s10),(A(226)-.10,s11),(CH[1]-.01,s12),(A(264)-.10,s13),(A(273)-.10,s14),(A(278)-.10,s15),(A(294)-.10,s16),(A(325)-.10,s17),(A(355)-.10,s18),(A(359)-.10,s19),(OFF-.06,s20),(B(23)-.10,s21),(B(60)-.10,s22),(B(76)-.10,s23),(B(92)-.10,s24),(B(106)-.10,s25),(CH[2]-.01,s26),(B(140)-.10,s27),(B(180)-.10,s28),(B(206)-.10,s29),(B(215)-.10,s30),(B(243)-.10,s31),(CH[3]-.01,s32),(B(277)-.10,s33),(B(318)-.10,s34),(B(333)-.10,s35),(B(375)-.10,s36),(CH[4]-.01,s37),(B(407)-.10,s38)]
if V: SC=[q for q in SC if q[1] not in(s37,s38)]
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
    k=cc('air',(0,(.5,.48),1.05),(2.4,(.5,.46),1.10))(u); s,c,q=sc('air',pl('air')['f'],u+3,k,top=.6,h=950); HD(c,'IndiGo ka','poora hisaab',u,-.15,-.1,s2=112); pill(c,'YouTube par dekho',540,585,u,.2,GO,INK,60); return s.toarray(colorType=skia.kRGBA_8888_ColorType)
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
