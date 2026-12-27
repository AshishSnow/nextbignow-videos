"""Petrol pump video. reel_p.py <long|C1..C6> still out t.. | range f0 f1 out | nframes"""
import sys,os,json,math,subprocess,numpy as np,cv2,skia
cv2.setNumThreads(1)
MODE=sys.argv[1] if len(sys.argv)>1 and sys.argv[1] in('long','C1','C2','C3','C4','C5','C6') else 'long'; V=MODE!='long'; W,H=(1080,1920) if V else (1920,1080); L=lambda h,v:v if V else h; VS='V' if V else 'H'
SD=os.environ.get('SD','s/'); w1=json.load(open('work/align1.json')); w2=json.load(open('work/align2.json')); OFF=97.93+.22; A=lambda i:w1[i][1]; B=lambda i:OFF+w2[i][1]; VEND=OFF+171.95; TAIL=2.4
SEG=dict(long=[(0,VEND)],C1=[(0,31.28)],C2=[(31.30,62.66)],C3=[(62.96,97.92)],C4=[(OFF,OFF+54.36)],C5=[(OFF+93.12,OFF+126.62)],C6=[(OFF+126.72,OFF+161.72)])[MODE]; DUR=sum(b-a for a,b in SEG)+TAIL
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
    r=lambda s:cv2.imread(f'{SD}{n}_{VS}_{s}.png',cv2.IMREAD_UNCHANGED); up=lambda i,q=cv2.INTER_CUBIC:i if i.shape[1]==W else cv2.resize(i,(W,H),interpolation=q); rgba=lambda i:cv2.cvtColor(grade(up(cv2.convertScaleAbs(i[:,:,:3],alpha=.80 if n=='places' else .92) if n in('places','haq') else i)),cv2.COLOR_BGR2RGBA); d=dict(f=rgba(r('F')),j={k:tuple(v) for k,v in json.load(open(f'{SD}{n}_{VS}.json')).items()})
    if r('Z') is None: _p[n]=d; return d
    z=up(r('Z')); z=z[:,:,0].astype(np.float32); z/=(65535 if z.max()>256 else 255); z=np.where(z<=0,1,z)*45; q=1/cv2.resize(z,(W//4,H//4),interpolation=cv2.INTER_NEAREST); lo,hi=np.percentile(q,1),np.percentile(q,99); q=np.clip((q-lo)/(hi-lo+1e-9),0,1); d['z']=cv2.GaussianBlur(cv2.dilate(q.astype(np.float32),np.ones((5,5))),(0,0),3)
    I=r('I')
    if I is None and os.path.exists(f'{SD}{n}_{VS}_E.png'): d['e']=rgba(r('E'))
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
        x=cv2.absdiff(d['f'][:,:,:3],d['e'][:,:,:3]).max(2); b=cv2.morphologyEx((x>26).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((15,15))); k,lb,st,_=cv2.connectedComponentsWithStats(b); ar=st[:,4].copy(); ar[0]=0; g=(ar>ar.max()*.10)[lb].astype(np.uint8)*255; g[:int(H*.52)]=0; g=cv2.GaussianBlur(cv2.dilate(g,np.ones((25,25))),(0,0),9); y=cv2.GaussianBlur(cv2.dilate(x,np.ones((9,9))),(0,0),4); d['m']=(np.clip(y.astype(np.float32)*9-60,0,255)*(g/255.)).astype(np.uint8)
    return d['m']
def slide(n,dx,dy=0):
    d=pl(n)
    if abs(dx)<.5 and abs(dy)<.5: return d['f']
    m=lum(n); M=np.float32([[1,0,dx],[0,1,dy]]); a=cv2.warpAffine(m,M,(W,H)); f=cv2.warpAffine(d['f'],M,(W,H),borderMode=cv2.BORDER_REPLICATE); return mixm(d['e'],f,a)
def mixm(e,f,a): a=a[...,None].astype(np.uint16); return ((f*a+e*(255-a))//255).astype(np.uint8)
def fill(k):
    """petrol column filled to share k"""
    d=pl('column'); 
    if k>=1: return d['f']
    y=d['j']['bot'][1]+(d['j']['top'][1]-d['j']['bot'][1])*k; a=np.zeros((H,W),np.uint8); x=d['j']['bot'][0]; r=L(330,300); cv2.rectangle(a,(int(x-r),int(y)),(int(x+r),H),255,-1); a=cv2.GaussianBlur(a,(0,0),2); return mixm(d['e'],d['f'],a)
def drain(k):
    """under ground tank, level at share k of full"""
    d=pl('under')
    if k>=1: return d['f']
    y0,y1=d['j']['s0'][1],d['j']['bt'][1]; y=y1+(y0-y1)*k; a=np.zeros((H,W),np.uint8); cv2.rectangle(a,(0,int(y)),(W,H),255,-1); a[:int(y0)-3]=0; return mixm(d['e'],d['f'],cv2.GaussianBlur(a,(0,0),1.5))
def quad(c,q,pre,w,h):
    j=pl(q.n)['j']; D=[skia.Point(*q.at(j[pre+k],.6)) for k in 'abcd']; m=skia.Matrix(); m.setPolyToPoly([skia.Point(0,0),skia.Point(w,0),skia.Point(w,h),skia.Point(0,h)],D); c.save(); c.concat(m)
def scr(c,q,pre,rs,lt,hot=0,sz=150):
    """numbers on a dispenser screen"""
    quad(c,q,pre,600,410); col=(255,190,64); f=F('Bold',sz)
    for s,k,y in((rs,'₹',178),(lt,'L',356)):
        fo=F('Bold',sz); wd=fo.measureText(s); wd>470 and fo.setSize(sz*470/wd); wd=fo.measureText(s); c.drawString(s,566-wd,y,fo,skia.Paint(AntiAlias=True,Color=skia.Color(*col,150),MaskFilter=BL(16))); c.drawString(s,566-wd,y,fo,P(col)); c.drawString(k,30,y-6,F('Bold',78),P((170,226,226)))
    if hot>0: c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-26,-26,652,462),50,50),skia.Paint(AntiAlias=True,Color=skia.Color(*GO,int(255*cl(hot))),Style=skia.Paint.kStroke_Style,StrokeWidth=17))
    c.restore()
def bd(c,q,s,u=1,col=(255,196,66)):
    """price on the big board. u = flip 0..1"""
    quad(c,q,'b',1000,469); f=F('Bold',365); z=abs(math.cos(math.pi*(1-cl(u)))) if 0<u<1 else 1; c.translate(500,262); c.scale(1,max(.05,z)); w_=f.measureText(s)
    for p in(skia.Paint(AntiAlias=True,Color=skia.Color(*col,150),MaskFilter=BL(34)),P(col)): c.drawString(s,-w_/2,128,f,p)
    c.restore()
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
idle=lambda t:(('500.00','4.90'),('100.00','0.98'))
def sP(c,q,rs=500,b=100): f=lambda v:('%.2f'%v,'%.2f'%(v/102.12)); scr(c,q,'p',*f(rs)); scr(c,q,'q',*f(b))
def s1(t):
    x=eo(pr(t,-.25,1.7)); k=cc('pump',(0,(.5,.5),1.05),(4.4,L((.5,.46),(.46,.47)),L(1.12,1.12)))(t); s,c,q=sc('pump',slide('pump',L(900,560)*(1-x)),t,k,top=L(.55,.4),h=L(420,900)); v=500*eio(pr(t,.5,2.6)); sP(c,q,v,100); ch(c,'1',t+.0 if V else t+.45,0,9e9,y=L(90,345),h1=L(70,82),h2=L(98,112)); return s
def s2(t):
    a=A(12)-.10; k=cc('column',(a,L((.54,.5),(.55,.52)),1.05),(A(16),L((.54,.5),(.55,.52)),1.09),(A(17)+.35,L((.5,.62),(.52,.50)),L(1.30,1.12)),(A(19),L((.5,.62),(.52,.50)),L(1.34,1.16)))(t); s,c,q=sc('column',fill(eo(pr(t,a-.1,1.0))),t,k,left=L(.5,0),top=L(.3,.6),beam_=L((100,0,900,1000,420,.08),(0,500,800,1500,360,.08)))
    if not V: scr(c,q,'p','500.00','4.90')
    X=L(430,540); y=L(330,470); big(c,'₹100?',X,y,t,A(12),L(190,170),False,A(13)+.28,A(14)-.1); big(c,'₹50?',X,y,t,A(14),L(190,170),False,A(15)-.05,A(16)-.12); HD(c,'Kareeb','₹19',t,A(16)-.05,A(17)-.05,x=L(150,540),y=L(230,330),s2=L(230,200))
    j=pl('column')['j']; u=pr(t,A(17),.3)
    if u>0:
        x0,y0=q.at((j['bot'][0]-L(255,212),j['cut'][1])); x1,y1=q.at((j['bot'][0]+L(255,212),j['bot'][1])); w_=.6+.4*math.sin(t*9); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0-14,y0-12,x1+14,y1+18),24,24),skia.Paint(AntiAlias=True,Color=skia.Color(*GO,int(255*u*w_)),Style=skia.Paint.kStroke_Style,StrokeWidth=7)); T(c,'pump waale ka hissa',L(420,540),L(860,1482),t,A(17)+.2,L(44,48),CREAM,'Medium',al='c')
    return s
def s3(t):
    a=A(19)-.10; k=cc('close',(a,L((.5,.5),(.5,.5)),1.05),(A(28),L((.55,.45),(.53,.47)),L(1.16,1.12)),(A(37)-.2,L((.60,.40),(.55,.45)),L(1.26,1.2)),(A(37)+.5,L((.5,.5),(.5,.5)),1.07),(A(49),L((.5,.5),(.5,.5)),1.13))(t); s,c,q=sc('close',pl('close')['f'],t,k,left=L(.45,0),top=L(.35,.6),beam_=L((100,0,900,1000,420,.08),(0,500,800,1500,360,.08))); v=500*eio(pr(t,A(28)-.1,A(35)-A(28))) if t>A(28)-.1 else 102.12*eio(pr(t,a,.9)); scr(c,q,'p','%.2f'%v,'%.2f'%(v/102.12),pr(t,A(32),.2)*(1-pr(t,A(37)-.2,.2)))
    LF(c,'Dilli mein petrol','₹102 litre',t,a+.05,A(22)-.1,A(28)-.12,s2=L(150,130)); LF(c,'₹500 mein aaya','4.9 litre',t,A(28)-.05,A(32)-.1,A(37)-.12,s2=L(150,150)); LF(c,'Pump waale ko har litre par','kareeb ₹4',t,A(37)-.05,A(46)-.1,s2=L(160,150),mw=L(860,920)); return s
def drive(t,a,d=1.5): return L(1500,1050)*(1-eo(pr(t,a,d)))
def s4(t):
    a=A(49)-.10; k=cc('road',(a,L((.36,.5),(.5,.5)),L(1.22,1.10)),(A(58)-.2,L((.38,.5),(.5,.5)),L(1.26,1.14)),(A(58)+.6,(.5,.5),1.05),(A(63),(.5,.5),1.08))(t); s,c,q=sc('road',slide('road',drive(t,A(58)-.3)),t,k,top=L(.7,.5),h=L(420,800)); bd(c,q,'₹102'); TP(c,'Ye ₹4 bhi','wo khud tay nahi karta',t,a+.03,A(53)-.1,A(58)-.12); TP(c,'Oil company','tay karti hai',t,A(58)-.05,A(60)-.1); return s
def steam(c,q,t,k=1):
    j=pl('cost')['j']['j2']
    for i in range(9): u=(t*.33+i/9)%1; x,y=q.at((j[0]+30*math.sin(i*2.4)+(55*math.sin(t*1.3+i*1.7))*u,j[1]-10-330*u)); r=(18+66*u)*q.z; c.drawCircle(x,y,r,skia.Paint(AntiAlias=True,Color=skia.Color(255,206,150,int(95*k*math.sin(math.pi*u))),MaskFilter=BL(r*.55)))
def cP(i,z): j=pl('cost')['j']['j%d'%i]; return ((L(j[0]/W,lerp(.5,j[0]/W,.7)),L(min(.6,j[1]/H+.05),.47)),L(z,1+(z-1)*.55))
def s5(t):
    a=A(63)-.10; k=cc('cost',(a,(.5,.52),1.06),(A(69)-.35,(.42,.52),1.10),(A(69)+.2,*cP(0,L(1.45,1.35))),(A(74)-.25,*cP(0,L(1.5,1.4))),(A(74)+.3,*cP(1,L(1.45,1.35))),(A(78),*cP(1,L(1.5,1.4))))(t); s,c,q=sc('cost',pl('cost')['f'],t,k,top=.62,h=L(440,860),beam_=L((150,0,1100,1000,420,.08),(0,500,800,1500,360,.08))); steam(c,q,t,.45); TP(c,'Aur abhi inhi','₹19 se',t,a+.03,A(66)-.1,A(69)-.12,s2=L(130,130)); TP(c,'Staff ki','salary',t,A(69)-.05,A(71)-.1,A(74)-.1,s2=L(120,130)); TP(c,'Bijli ka','bill',t,A(74)-.05,A(76)-.1,s2=L(120,130)); return s
def s6(t):
    a=A(78)-.10; k=cc('pump',(a,L((.5,.46),(.5,.47)),L(1.13,1.13)),(A(89),(.5,.5),1.05))(t); s,c,q=sc('pump',pl('pump')['f'],t,k,top=L(.62,.45),h=L(420,900)); sP(c,q); TP(c,'To log crore lagakar','pump kholte kyun hain?',t,a+.03,A(84)-.1,y=L(90,350)); return s
def s7(t):
    a=31.27; k=cc('road',(a,L((.38,.5),(.5,.52)),L(1.14,1.06)),(A(102),L((.36,.48),(.5,.5)),L(1.18,1.14)),(A(110),L((.38,.5),(.5,.5)),L(1.24,1.2)))(t); im=pl('road')['e']; s,c,q=sc('road',im,t,k,top=L(.72,.55),h=L(430,800),sh=5*(t>A(91))*(1-pr(t,A(91),.3))); v=102+int(10*eo(pr(t,A(91)-.05,.55))); bd(c,q,'₹%d'%v,col=(255,196,66) if v==102 else (255,96,58)); ch(c,'2',t,a+.05,A(102)-.1,y=L(92,345),h1=L(62,82),h2=L(92,112)); y=L(210,430); big(c,'₹10?',L(1470,540),y+L(260,60),t,A(102)-.05,L(190,170),False,A(103)+.02,A(104)-.05); big(c,'₹1?',L(1470,540),y+L(260,60),t,A(104),L(190,170),False,A(105)+.35,A(106)-.1); HD(c,'Sirf kareeb','9 paise',t,A(106)-.05,A(108)-.08,x=L(1470,540),al='c',y=L(360,340),s2=L(160,180),mw=L(740,920)); return s
def s8(t):
    a=A(110)-.10; k=cc('close',(a,L((.5,.5),(.5,.46)),1.10),(A(132),L((.5,.5),(.5,.46)),1.15),(A(147),(.5,.5),1.06))(t); s,c,q=sc('close',pl('close')['f'],t,k,left=L(.55,0),top=L(.3,.65)); w_=t>A(125) and t<A(132); v=102.12+(9*math.sin((t-A(125))*3.4) if w_ else 0); scr(c,q,'p','%.2f'%v,'1.00'); LF(c,'Uske commission ka','bada hissa fix hai',t,a+.03,A(114)-.1,A(118)-.1,s2=L(92,96),mw=L(860,920)); HD(c,'Har litre par','₹3.14 fix',t,A(118)-.05,A(118),A(125)-.1,s2=L(150,140),mw=L(860,920)); LF(c,'Daam badhe ya ghate,','ye nahi hilta',t,A(125)-.05,A(129)-.1,A(132)-.1,s2=L(112,112),mw=L(860,920)); LF(c,'Daam ke saath chalta hai','1% se bhi kam',t,A(132)-.05,A(141)-.1,s2=L(120,120),mw=L(860,920))
    # the commission as one bar: a big fixed part, a thin moving part
    X,Y,w,h=L((110,470,760,92),(120,555,840,84)); u=eo(pr(t,A(114)-.1,.6))
    if u>0:
        g=.80; mv=12*math.sin(t*5) if (w_ or t>A(134)) else 0; R=lambda x,w1,col:c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x,Y,w1,h),18,18),P(col)); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(X+6,Y+12,w*u,h),18,18),skia.Paint(AntiAlias=True,Color=skia.Color(0,0,0,140),MaskFilter=BL(16))); R(X,w*g*u-6,GO); u>.85 and R(X+w*g+3,w*(1-g)-6+mv,RED); f=F('Bold',46); c.drawString('FIX',X+30,Y+h*.67,f,P(INK,pr(t,A(116)-.1,.2))); t>A(132) and c.drawString('0.87%',X+w*g+14,Y+h*.65,F('Bold',38),P((255,246,230),pr(t,A(132),.2)))
    return s
def s9(t):
    a=A(147)-.10; k=cc('column',(a,(.5,.5),1.06),(A(162),L((.46,.54),(.5,.54)),1.16))(t); s,c,q=sc('column',pl('column')['f'],t,k,left=L(.5,0),top=L(.3,.65)); (not V) and scr(c,q,'p','510.00','4.90'); LF(c,'Tumhari jeb se','₹10 gaye',t,a+.03,A(151)-.1,A(154)-.12,s2=L(150,150)); LF(c,'Uski jeb mein','10 paise bhi nahi',t,A(154)-.05,A(157)-.1,s2=L(104,108),mw=L(860,920))
    p0=L((560,1180),(150,1250)); X=q.at(pl('column')['j']['top'])
    for i in range(10):
        u=(t-A(149)-i*.13)/.85
        if 0<u<1: x=lerp(p0[0]-i*14,X[0],u); y=lerp(p0[1]-240,X[1]+L(60,40),u)-L(260,300)*4*u*(1-u); coin(c,x,y,L(170,150)*min(1,u*6),360*u*.4,1-cl((u-.86)*7))
    return s
def s10(t):
    a=A(162)-.10; k=cc('road',(a,(.5,.5),1.05),(A(170),L((.55,.50),(.52,.55)),L(1.10,1.14)),(A(178),L((.60,.50),(.52,.55)),L(1.16,1.2)))(t); s,c,q=sc('road',slide('road',drive(t,a+.1,1.5)),t,k,top=L(.7,.5),h=L(430,800)); bd(c,q,'₹112',col=(255,96,58)); TP(c,'Ulta uska kharcha','badh gaya',t,a+.03,A(165)-.1,A(167)-.12,s2=L(100,120)); TP(c,'Wahi tanker bharne mein','zyada paise lagenge',t,A(167)-.05,A(174)-.1); return s
def s11(t):
    a=62.93; k=cc('pump',(a,(.5,.5),1.05),(A(189),L((.5,.46),(.5,.47)),L(1.12,1.12)))(t); x=eo(pr(t,a-.3,1.3)); s,c,q=sc('pump',slide('pump',L(900,560)*(1-x)) if not V else pl('pump')['f'],t,k,top=L(.6,.45),h=L(420,900)); sP(c,q,500*eio(pr(t,a+.4,2.5))); ch(c,'3',t,a+.05,9e9,y=L(90,345),h1=L(66,82),h2=L(94,112)); return s
def uH(c,l1,l2,t,a,a2=None,out=9e9,s2=None): HD(c,l1,l2,t,a,a2,out,x=L(56,540),y=L(735,350),s1=L(48,70),s2=s2 or L(62,104),mw=L(420,920))
def s12(t):
    a=A(189)-.10; k=cc('under',(a,L((.48,.5),(.5,.45)),1.05),(A(193),L((.47,.55),(.5,.45)),L(1.08,1.07)),(A(206),L((.47,.53),(.5,.45)),L(1.06,1.10)))(t); s,c,q=sc('under',drain(lerp(.12,1,eo(pr(t,a,1.3)))),t,k,top=L(.15,.6),bot=.3); (not V) and bd(c,q,'₹105'); sP(c,q); j=pl('under')['j']; x=(q.at(j['s0'])[0]+q.at(j['s1'])[0])/2; y=(q.at(j['s0'])[1]+q.at(j['bt'])[1])/2; num(c,'%s L'%format(int(10000*eo(pr(t,A(193)-.1,.5)))//100*100,','),None,x,y+L(45,40),t,A(193)-.15,L(130,110),(255,246,226)); uH(c,'Uske tank mein','petrol',t,a+.03,A(196)-.1,A(199)-.12); uH(c,'Kal hi khareeda,','purane daam par',t,A(199)-.05,A(203)-.1); return s
def s13(t):
    a=A(206)-.10; g=A(209)-.03; k=cc('road',(a,L((.37,.5),(.5,.5)),L(1.20,1.10)),(g,L((.35,.47),(.5,.48)),L(1.24,1.22)),(A(221),L((.38,.48),(.5,.5)),L(1.16,1.14)))(t); s,c,q=sc('road',pl('road')['e'],t,k,top=L(.72,.55),h=L(430,800),sh=9*(t>g)*(1-pr(t,g,.4))); v=105-int(9*pr(t,g,.45)+.001); bd(c,q,'₹%d'%v,col=(255,196,66) if v==105 else (110,232,150)); m=.20*eio(pr(t,A(213)-.2,1.4))
    if m>0: c.drawRect(skia.Rect.MakeWH(W,H),skia.Paint(BlendMode=skia.BlendMode.kPlus,Shader=skia.GradientShader.MakeLinear([skia.Point(0,0),skia.Point(0,H*.75)],[skia.Color(255,120,50,int(255*m)),skia.Color(255,170,90,0)])))
    X=L(1470,540); HD(c,'Raat ko daam','₹9 gir gaya',t,a+.03,A(209)-.08,A(213)-.12,x=X,al='c',y=L(330,340),s2=L(130,140),mw=L(730,920)); HD(c,'Subah naye daam par','bechna padega',t,A(213)-.05,A(219)-.1,x=X,al='c',y=L(330,340),s2=L(110,116),mw=L(730,920)); return s
def s14(t):
    a=A(221)-.10; g=A(229)-.05; k=cc('under',(a,L((.47,.56),(.5,.45)),L(1.06,1.07)),(A(232),L((.46,.55),(.5,.45)),L(1.10,1.10)))(t); s,c,q=sc('under',pl('under')['f'],t,k,top=L(.15,.6),bot=.3,sh=8*(t>g)*(1-pr(t,g,.35))); (not V) and bd(c,q,'₹96',col=(110,232,150)); sP(c,q); j=pl('under')['j']; x=(q.at(j['s0'])[0]+q.at(j['s1'])[0])/2; y=(q.at(j['s0'])[1]+q.at(j['bt'])[1])/2; f=L(110,84); num(c,'10,000 × ₹9',None,x,y+L(40,34),t,A(221)-.05,f,(255,246,226),out=g-.02); num(c,'− ₹90,000',None,x,y+L(48,40),t,g,L(150,118),(255,246,226)); uH(c,'Ek raat mein','₹90,000 gaye',t,A(226)-.08,g); ex(c,430); return s
def s15(t):
    a=A(232)-.10; b=A(247)-.12; k=cc('pump',(a,L((.60,.62),(.44,.47)),L(1.46,1.12)),(A(261),L((.57,.60),(.46,.47)),L(1.30,1.06)))(t); s,c,q=sc('pump',pl('pump')['e'],t,k,top=L(.85,.6),h=L(620,950),left=L(.2,0),rt=L(.88,0)); sP(c,q,0,0); kw=dict(x=L(1400,540),y=L(430,350),mw=L(820,920)); TP(c,'Ye sach mein','hua hai',t,a+.03,A(235)-.1,A(237)-.1,s2=L(110,130),**kw); TP(c,'May 2022: daam','ek jhatke mein gira',t,A(237)-.05,A(243)-.1,b,**kw); TP(c,'Bihar ke dealers: har pump ko','₹3 lakh nuksaan',t,b+.02,A(256)-.1,**kw); T(c,'ausat, unke hisaab se',L(1400,540),L(640,540),t,A(255)-.05,L(44,46),CREAM,'Medium',al='c'); return s
def s16(t):
    a=A(261)-.10; b=A(271)-.12; g=A(264)-.05; k=cc('road',(a,L((.37,.5),(.5,.5)),L(1.3,1.18)),(b,L((.38,.5),(.5,.5)),L(1.2,1.12)),(98.2,(.5,.5),1.05))(t); s,c,q=sc('road',pl('road')['e'] if t<b else slide('road',drive(t,b-.1,1.4)),t,k,top=L(.7,.55),h=L(430,800)); v=96+int(9*eo(pr(t,g,.5))); bd(c,q,'₹%d'%v,col=(255,196,66)); TP(c,'Daam achanak badhe, to','fayda bhi hota hai',t,a+.03,A(266)-.1,b-.03); TP(c,'Par dono uske','haath mein nahi',t,b,A(274)-.1); return s
def s17(t):
    a=OFF-.10; k=cc('pump',(a,L((.5,.46),(.5,.5)),1.12),(B(14),(.5,.5),1.05))(t); s,c,q=sc('pump',pl('pump')['f'],t,k,top=L(.62,.45),h=L(420,900)); sP(c,q,500*eio(pr(t,OFF,2)),100); ch(c,'4',t,OFF-.02,B(9)-.1,y=L(90,345),h1=L(64,72),h2=L(96,118)); TP(c,'Chalo, ek','example hisaab',t,B(9)-.05,B(11)-.1,y=L(90,350)); return s
def s18(t):
    a=B(14)-.10; k=cc('pump',(a,L((.60,.62),(.42,.47)),L(1.42,1.14)),(B(29),L((.58,.62),(.41,.47)),L(1.54,1.20)))(t); s,c,q=sc('pump',pl('pump')['e'],t,k,top=L(.85,.6),h=L(620,950),rt=L(.88,0)); scr(c,q,'p','60,000','PETROL',pr(t,B(23)-.1,.2)*(1-pr(t,B(26)-.1,.2))) if t>B(23)-.1 else scr(c,q,'p','0','PETROL'); scr(c,q,'q','90,000' if t>B(26)-.1 else '0','DIESEL',pr(t,B(26)-.1,.2)); kw=dict(x=L(1400,540),y=L(430,350),mw=L(820,920)); TP(c,'Ek pump, mahine mein','1.5 lakh litre',t,a+.03,B(18)-.1,B(23)-.1,**kw,s2=L(120,130)); TP(c,'Petrol','60,000 litre',t,B(23)-.05,B(23),B(26)-.1,**kw,s2=L(120,130)); TP(c,'Diesel','90,000 litre',t,B(26)-.05,B(26),**kw,s2=L(120,130)); ex(c); return s
def s19(t):
    a=B(29)-.10; k=cc('close',(a,L((.56,.44),(.53,.47)),L(1.12,1.1)),(B(43),L((.58,.42),(.54,.46)),L(1.24,1.18)),(B(50),L((.56,.44),(.53,.47)),L(1.14,1.12)))(t); s,c,q=sc('close',pl('close')['f'],t,k,left=L(.5,0),top=L(.35,.65)); v=int(14700000*eio(pr(t,B(31),B(35)-B(31)+.3))); i=str(v); i=(i[:-7]+','+i[-7:-5]+','+i[-5:-3]+','+i[-3:]) if v>=10000000 else (i[:-5]+','+i[-5:-3]+','+i[-3:]) if v>=100000 else format(v,','); lt=format(int(150000*eio(pr(t,B(31),1.8))),',').replace('150,000','1,50,000'); scr(c,q,'p',i,lt,pr(t,B(35),.2)*(1-pr(t,B(43)-.1,.2))); LF(c,'Mahine ki bikri','₹1.47 crore',t,a+.03,B(32)-.1,B(43)-.12,s2=L(130,136)); LF(c,'Par commission sirf','₹4.75 lakh',t,B(43)-.05,B(47)-.1,s2=L(140,140)); ex(c); return s
def s20(t):
    a=B(50)-.10; T_=[B(52)-.12,B(60)-.12,B(65)-.12,B(83)-.12]; e=B(91)-.12; z=L(1.42,1.36); k=cc('cost',(a,(.5,.52),1.05),(T_[0]-.1,(.45,.52),1.08),(T_[0]+.4,*cP(0,z)),(T_[1]-.15,*cP(0,z+.05)),(T_[1]+.35,*cP(1,z)),(T_[2]-.15,*cP(1,z+.05)),(T_[2]+.35,*cP(2,z)),(T_[3]-.15,*cP(2,z+.10)),(T_[3]+.35,*cP(3,z)),(e,*cP(3,z+.05)))(t); s,c,q=sc('cost',pl('cost')['f'],t,k,top=.72,h=L(520,900),beam_=L((150,0,1100,1000,420,.07),(0,500,800,1500,360,.07))); steam(c,q,t,.5+.9*(T_[2]<t<T_[3])); y=L(130,350)
    TP(c,'Ab','kharcha',t,a+.03,B(51)-.1,T_[0],y=y,s2=L(130,140))
    for i,(l1,l2,w_,o) in enumerate((('10 logon ka staff','₹1,40,000',56,T_[1]),('Bijli aur marammat','₹60,000',63,T_[2]),('Petrol jo bhaap ban ke uda','₹30,000',66,T_[3]),('Licence fee, card machine, security','₹70,000',88,9e9))): TP(c,l1,l2,t,T_[i]+.02,B(w_)-.1,o,y=y,s1=L(60,56),s2=L(124,136))
    ex(c); return s
def s21(t):
    a=B(91)-.10; b=B(95)-.12; k=cc('cost',(a,(.5,.5),1.045),(B(101),(.5,.5),1.05))(t); s,c,q=sc('cost',pl('cost')['f'],t,k,top=.75,h=L(560,950)); steam(c,q,t); j=pl('cost')['j']; y=L(130,350); TP(c,'Kul kharcha','₹3 lakh',t,a+.03,B(93)-.1,b-.02,y=y,s2=L(140,150)); TP(c,'Haath mein bacha','₹1.75 lakh',t,b+.03,B(98)-.1,y=y,s2=L(140,150))
    for i,s_ in enumerate(('₹1,40,000','₹60,000','₹30,000','₹70,000')): x,y_=q.at(j['t%d'%i]); num(c,s_,None,min(max(x,L(190,230)),W-L(170,230)),y_-6+L(0,12+400*(i>1)),t,a-.3+i*.08,L(56,48),CREAM)
    ex(c); return s
def s22(t):
    a=B(101)-.10; b=B(110)-.10; k=cc('close',(a,L((.56,.44),(.53,.47)),L(1.10,1.08)),(B(120),L((.60,.42),(.54,.46)),L(1.26,1.2)))(t); s,c,q=sc('close',pl('close')['f'],t,k,left=L(.55,0),top=L(.35,.65)); scr(c,q,'p','1.47 Cr' if t<b else '100.00','SALE') if 0 else scr(c,q,'p','1,47,00,000' if t<b else '100.00','1,50,000' if t<b else '0.98'); LF(c,'₹1.5 crore ki bikri,','₹1.75 lakh bachat',t,a+.03,B(105)-.1,b-.03,s2=L(100,104),mw=L(860,920)); LF(c,'Yaani har ₹100 par','kareeb ₹1.20',t,b+.02,B(116)-.1,s2=L(140,140),mw=L(860,920)); ex(c); return s
def s23(t):
    a=B(120)-.10; g=B(138)-.12; k=cc('pump',(a,(.5,.5),1.05),(B(134),L((.5,.46),(.5,.52)),1.12),(B(146),(.5,.5),1.06))(t); s,c,q=sc('pump',pl('pump')['e'],t,k,top=L(.7,.6),h=L(440,900),bot=L(.75,.3)*pr(t,g,.4)); sP(c,q,0,0); y=L(92,350); TP(c,'Aur lagaya','kitna tha?',t,a+.03,B(122)-.1,B(124)-.12,y=y); TP(c,'Sheher ya highway par','₹1.5 se 3 crore',t,B(124)-.05,B(128)-.1,B(134)-.12,y=y,s2=L(98,116)); pill(c,'zameen alag',L(1400,540),L(700,640),t,B(132)-.1,CREAM,INK,L(54,54),out=B(134)-.1); TP(c,'Maan lo','₹2 crore',t,B(134)-.05,B(134)+.05,g,y=y,s2=L(108,140)); TP(c,'Paisa wapas aane mein','kareeb 9.5 saal',t,g+.03,B(143)-.1,y=y,s2=L(98,116))
    if t>g:
        X,Y,w,h=L((360,900,1200,52),(110,1330,860,52)); u=eio(pr(t,g+.1,B(145)-g)); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(X,Y,w,h),26,26),P((255,243,220),.28)); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(X,Y,max(h,w*.95*u),h),26,26),P(GO)); f=F('Bold',L(34,32))
        for i in range(1,10): x=X+w*i/10; n_=str(i); c.drawString(n_,x-f.measureText(n_)/2,Y+h*.72,f,P(INK if u*.95>=i/10-.01 else CREAM))
    ex(c); return s
def s24(t):
    a=B(146)-.10; b=B(151)-.1; k=cc('places',(a,(.5,.46),1.10),(B(156),(.44,.45),1.14),(B(157),(.42,.45),1.18))(t); s,c,q=sc('places',pl('places')['f'],t,k,top=.72,h=430,d_=.4); TP(c,'To log','kholte kyun hain?',t,a+.03,B(148)-.1,b); TP(c,'Jawab ek shabd mein:','VOLUME',t,b+.03,B(156)-.08,s2=130); return s
def s25(t):
    a=B(157)-.10; k=cc('places',(a,(.34,.46),1.34),(B(172),(.31,.47),1.42),(B(185),(.33,.46),1.36))(t); s,c,q=sc('places',pl('places')['f'],t,k,top=.85,h=560,d_=.4); O=[B(165)-.12,B(172)-.12,B(179)-.12]; TP(c,'Wahi pump beche','2.5 lakh litre',t,a+.03,B(160)-.1,O[0],s2=112); TP(c,'To commission','kareeb ₹8 lakh',t,O[0]+.03,B(169)-.1,O[1],s2=112); TP(c,'Par staff aur bijli','utne nahi badhte',t,O[1]+.03,B(176)-.1,O[2],s2=108); TP(c,'Asli kamai','yahin shuru hoti hai',t,O[2]+.03,B(181)-.1,s2=108); ex(c); return s
def s26(t):
    a=B(185)-.10; b=B(194)-.08; e=B(196)-.12; k=cc('places',(a,(.40,.46),1.2),(b,(.5,.46),1.10),(e,(.5,.46),1.09),(e+.5,(.70,.46),1.32),(B(207),(.71,.46),1.42))(t); s,c,q=sc('places',pl('places')['f'],t,k,top=.85,h=500,d_=.4); TP(c,'Pump mein sabse mehngi cheez','machine nahi hai',t,a+.03,B(191)-.1,b-.02,s2=104); TP(c,'Sabse mehngi cheez','jagah hai',t,b-.0,b+.02,e-.02,s2=130); TP(c,'Galat sadak par wahi pump:','bachat lagbhag zero',t,e+.03,B(204)-.1,s2=112); return s
def s27(t):
    a=B(207)-.10; g=B(222)-.05; d=pl('many'); N=d['n']; k=cc('many',(a,(.5,.6),1.34),(g,(.5,.56),1.24),(B(226)+.3,(.5,.5),1.05),(B(227),(.5,.5),1.06))(t); lt=np.array([0]+[1 if t>=g+(i-1)*1.5/N else 0 for i in range(1,N+1)],np.uint8); m=cv2.compare(lt[d['v']],0,cv2.CMP_GT); im=d['e'].copy(); cv2.copyTo(d['f'],m,im); im=np.where((d['v']==0)[...,None],d['f'],im) if 0 else im; s,c,q=sc('many',im,t,k,top=.88,h=520,d_=.5,px=22,py=9); TP(c,'Aur mukaabla bhi','badh gaya hai',t,a+.03,B(210)-.1,B(213)-.12,s2=108); TP(c,'10 saal pehle desh mein','50,000 pump',t,B(213)-.05,B(218)-.1,g,s2=130); v=50000+int(50266*eio(pr(t,g,1.7))); i=str(v); TP(c,'Ab','%s%s'%((i[:-5]+',' if v>=100000 else '')+i[-5:-3]+','+i[-3:],' pump') if t<g+1.7 else '1 lakh se zyada',t,g+.01,g+.03,s2=130); return s
def s28(t):
    a=B(227)-.10; P0=[(.25,.56),(.5,.6),(.78,.56)]; T_=[B(235)-.15,B(236)-.15,B(238)-.15]; e=B(239)-.12; k=cc('more',(a,(.5,.5),1.05),(T_[0]-.15,(.45,.52),1.08),(T_[0]+.25,P0[0],1.38),(T_[1]-.05,P0[0],1.40),(T_[1]+.3,P0[1],1.34),(T_[2]-.1,P0[1],1.38),(T_[2]+.25,P0[2],1.38),(e,P0[2],1.41),(e+.5,(.5,.5),1.05),(B(250),(.5,.5),1.09))(t); s,c,q=sc('more',pl('more')['f'],t,k,top=.92,h=560); scr(c,q,'p','300.00','4.02'); TP(c,'Isliye ab pump par','sirf petrol nahi milta',t,a+.03,B(231)-.1,T_[0]-.05); [TP(c,l,m_,t,T_[i],T_[i]+.05,(T_+[e])[i+1]-.02,s2=120) for i,(l,m_) in enumerate((('Saath mein','CNG'),('Saath mein','EV charging'),('Saath mein','dukaan')))]; TP(c,'₹4 ke commission se','bahar nikalne ka raasta',t,e+.03,B(245)-.1); return s
S5=93.12+OFF; S6=126.72+OFF; S7=161.88+OFF
def s29(t):
    a=S5-.06; b=B(258)-.1; e=B(264)-.1; f=B(273)-.1; k=cc('pump',(a,(.5,.5),1.06),(b,L((.5,.46),(.44,.47)),L(1.10,1.1)),(e-.1,L((.5,.46),(.44,.47)),L(1.12,1.12)),(e+.45,L((.60,.62),(.42,.47)),L(1.46,1.16)),(B(276),L((.58,.62),(.41,.47)),L(1.56,1.2)))(t); s,c,q=sc('pump',pl('pump')['e'],t,k,top=L(.75,.6),h=L(480,950),rt=L(.88,0)*pr(t,e,.4)); scr(c,q,'p','100.00','0.98',pr(t,a+.3,.2)*(1-pr(t,b,.2))); scr(c,q,'q','110.00','1.08',pr(t,b,.2)*(1-pr(t,e,.2))); ch(c,'5',t,a+.03,e-.02,y=L(92,345),h1=L(68,84),h2=L(104,122)); kw=dict(x=L(1400,540),y=L(430,350),mw=L(820,920)); TP(c,'Unhe lagta hai, ₹100 par','machine kam deti hai',t,e+.03,B(269)-.1,f-.02,**kw); TP(c,'Sach','kya hai?',t,f,f+.05,**kw,s2=L(120,140)); return s
def btn(c,q,i,t,a,col=GO):
    k=pr(t,a,.18)
    if k<=0: return
    x,y=q.at(pl('close')['j']['k%d'%i],.6); w_=L(86,72)*q.z; h=L(78,66)*q.z; z=1+.35*(1-eo(k)); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x-w_*z/2,y-h*z/2,w_*z,h*z),14,14),skia.Paint(AntiAlias=True,Color=skia.Color(*col,int(255*k)),Style=skia.Paint.kStroke_Style,StrokeWidth=7))
def s30(t):
    a=B(276)-.10; b=B(292)-.12; kb=pl('close')['j']['k1']; K=(kb[0]/W,kb[1]/H); k=cc('close',(a,L((.55,.45),(.53,.47)),1.10),(B(280),(L(K[0]-.13,.5),K[1]-.04),L(1.62,1.62)),(B(298),(L(K[0]-.12,.5),K[1]-.04),L(1.74,1.72)))(t); s,c,q=sc('close',pl('close')['f'],t,k,left=L(.6,0),top=L(.45,.7)); p=B(294)+.05; v=500*eio(pr(t,p,1.4)); scr(c,q,'p','%.2f'%v,'%.2f'%(v/102.12)); [btn(c,q,i,t,B(w_)-.05) for i,w_ in enumerate((280,281,283))]; LF(c,'₹100, ₹200, ₹500:','button pehle se set',t,a+.03,B(286)-.1,b-.02,s2=L(84,92),mw=L(800,920)); LF(c,'Ek button dabao,','kaam jaldi',t,b+.03,B(296)-.1,s2=L(120,130),mw=L(800,920)); return s
def s31(t):
    a=B(298)-.10; b=B(306)-.12; e=B(311)-.10; f=B(317)-.12; k=cc('close',(a,L((.56,.46),(.53,.47)),L(1.16,1.12)),(b,L((.58,.42),(.54,.46)),L(1.24,1.2)),(f,L((.60,.38),(.55,.44)),L(1.40,1.34)),(B(327),L((.58,.42),(.54,.46)),L(1.26,1.22)))(t); s,c,q=sc('close',pl('close')['f'],t,k,left=L(.55,0),top=L(.4,.68)); u=eio(pr(t,b,1.3)); r=eio(pr(t,e,.9)); w_=t>f+.7; scr(c,q,'p','110.00' if w_ else '%.2f'%(100*(r if t>b else 1)),'1.08' if w_ else '%.2f'%(.98*(u if t>b else 1)),(1-pr(t,f,.2))*pr(t,b,.2)); LF(c,'Naapne ka tareeka','wahi rehta hai',t,a+.03,B(303)-.1,b-.02,s2=L(104,110),mw=L(860,920)); LF(c,'Machine pehle','litre naapti hai',t,b+.03,B(308)-.1,e-.02,s2=L(104,112),mw=L(860,920)); LF(c,'Phir use','rupaye mein badalti hai',t,e+.03,B(313)-.1,f-.02,s2=L(88,92),mw=L(860,920)); LF(c,'₹100 ho ya ₹110,','hisaab ek hi hai',t,f+.03,B(323)-.1,s2=L(110,112),mw=L(860,920)); return s
def s32(t):
    a=B(327)-.10; b=B(334)-.12; e=B(347)-.10; k=cc('pump',(a,L((.60,.62),(.42,.47)),L(1.46,1.18)),(b,L((.59,.62),(.42,.47)),L(1.38,1.14)),(e,L((.54,.60),(.37,.48)),L(1.72,1.32)),(S6,L((.53,.59),(.36,.48)),L(1.88,1.42)))(t); s,c,q=sc('pump',pl('pump')['e'],t,k,top=L(.85,.62),h=L(640,950),rt=L(.88,0)); z=B(341)-.05; v=110*(1-eo(pr(t,z-.35,.35))) if t>b else (100 if int(t*3)%2 else 110); scr(c,q,'p','%.2f'%v,'%.2f'%(v/102.12),pr(t,z,.2)); scr(c,q,'q','100.00','0.98'); kw=dict(x=L(1400,540),y=L(430,350),mw=L(820,920)); TP(c,'Number badalne se','kuch nahi badalta',t,a+.03,B(331)-.1,b-.02,**kw,s2=L(100,110)); TP(c,'Dekho, meter zero se','shuru hua ya nahi',t,b+.03,B(343)-.1,e-.02,**kw,s2=L(100,110)); TP(c,'Number mat badlo.','Zero dekho.',t,e+.03,B(350)-.08,**kw,s2=L(130,150)); return s
def hQ(i,z): j=pl('haq')['j']['t%d'%i]; return ((j[0]/W,min(L(.5,.52),j[1]/H+L(.22,.10))),z)
def s33(t):
    a=S6-.02; T_=[B(367)-.15,B(369)-.12,B(373)-.12]; z=L(1.38,1.30); k=cc('haq',(a,(.5,.5),1.05),(T_[0]-.2,(.46,.52),1.10),(T_[0]+.3,*hQ(0,z)),(T_[1]-.1,*hQ(0,z+.04)),(T_[1]+.35,*hQ(1,z)),(T_[2]-.1,*hQ(1,z+.04)),(T_[2]+.4,*hQ(2,z)),(B(384),*hQ(2,z+.1)))(t); s,c,q=sc('haq',pl('haq')['f'],t,k,top=.72,h=L(520,900)); ch(c,'6',t,B(357)-.1 if not V else a+.05,T_[0]-.05,y=L(120,345),h1=L(70,76),h2=L(108,124)); (not V) and TP(c,'Ek kaam ki','baat',t,a+.03,a+.15,B(357)-.14,y=130,s2=120); y=L(130,350); TP(c,'Hawa','FREE',t,T_[0]+.0,B(368)-.08,T_[1]-.02,y=y,s2=L(150,160)); TP(c,'Peene ka paani','FREE',t,T_[1]+.02,B(372)-.08,T_[2]-.02,y=y,s2=L(150,160)); TP(c,'Toilet aur first aid box','har pump par zaroori',t,T_[2]+.02,B(382)-.1,y=y,s2=L(100,100)); [mark(c,True,L(1230,868),L(250,486),t,B(w_)+.12,L(46,44),o) for w_,o in((368,T_[1]-.05),(372,T_[2]-.05))]; return s
def s34(t):
    a=B(384)-.10; b=B(390)-.12; d=B(402)-.12; e=B(406)-.12; f=B(411)-.12; j=pl('measure')['j']; S=(j['seal'][0]/W,j['seal'][1]/H); k=cc('measure',(a,(.5,.5),1.06),(b,L((.42,.52),(.46,.55)),1.10),(b+.6,L((S[0]+.10,.52),(S[0]+.06,.58)),L(1.26,1.24)),(d,L((S[0]+.10,.54),(S[0]+.06,.58)),L(1.32,1.28)),(d+.5,L((S[0]+.08,S[1]-.05),(S[0]+.06,S[1]-.06)),L(1.60,1.5)),(e,L((S[0]+.08,S[1]-.05),(S[0]+.06,S[1]-.06)),L(1.66,1.55)),(e+.6,L((S[0]+.16,.48),(S[0]+.08,.55)),L(1.22,1.2)),(B(424),L((S[0]+.16,.46),(S[0]+.08,.54)),L(1.34,1.3)))(t); s,c,q=sc('measure',pl('measure')['f'],t,k,top=.66,h=L(520,900),beam_=L((100,0,1100,1000,420,.08),(0,500,800,1500,360,.08))); kw=dict(x=L(1330,540),y=L(190,350),mw=L(1000,920))
    TP(c,'Shaq ho ki','petrol kam aaya?',t,a+.03,B(387)-.1,b-.02,s2=L(100,110),**kw); TP(c,'To maango','5 litre ka maap',t,b+.03,B(391)-.1,d-.02,s2=L(116,120),**kw); TP(c,'Har pump par, saath mein','sarkari mohar',t,d+.03,d+.06,e-.02,s2=L(116,120),**kw); TP(c,'Tumhare saamne','naap kar dikhana padega',t,e+.03,B(408)-.1,f-.02,s2=L(84,82),**kw); TP(c,'5 litre mein farak','25 ml tak',t,f+.03,B(414)-.1,s2=L(140,150),**kw); T(c,'usse zyada nahi',L(1330,540),L(450,610),t,B(421)-.1,L(56,58),CREAM,'Medium',al='c')
    if d<t<e: x,y=q.at(j['seal'],.8); r=L(92,78)*q.z*(1+.05*math.sin(t*8)); c.drawCircle(x,y,r,skia.Paint(AntiAlias=True,Color=skia.Color(*GO,int(255*pr(t,d,.2))),Style=skia.Paint.kStroke_Style,StrokeWidth=8))
    return s
def s35(t):
    a=B(424)-.10; b=B(429)-.12; d=B(432)-.12; e=B(435)-.12; f=B(438)-.12; j=pl('measure')['j']; Pa=(j['pa'][0]/W,j['pa'][1]/H); k=cc('measure',(a,L((.6,.5),(.52,.52)),1.12),(b,L((Pa[0]+.0,.56),(Pa[0],.6)),L(1.24,1.22)),(d,L((Pa[0],.60),(Pa[0],.64)),L(1.36,1.34)),(B(446),L((Pa[0]-.02,.66),(Pa[0],.68)),L(1.62,1.56)))(t); s,c,q=sc('measure',pl('measure')['f'],t,k,top=.72,h=L(520,900)); kw=dict(x=L(760,540),y=L(150,350),mw=L(1100,920)); hit=d+.62; p=q.at(j['pa'],.8); tp=q.at(j['tip'],.8)
    if d<t<hit+.02: u=((t-d)/(hit-d)); g=cl((u-.45)/.55); x=lerp(tp[0],p[0],g); y=lerp(tp[1]+18*q.z,p[1],g*g); r=(6+9*cl(u/.45))*q.z; pa=skia.Path(); pa.moveTo(x,y-r*2); pa.quadTo(x+r*1.3,y,x,y+r); pa.quadTo(x-r*1.3,y,x,y-r*2); c.drawPath(pa,P((255,150,20)))
    if t>=hit:
        g=eo((t-hit)/.5); dry=eio(pr(t,e,f-e)); st=pr(t,f+.05,.5); R=78*q.z*g; al=.75*(1-.88*dry)+.60*st; c.save(); c.translate(*p); c.scale(1,.42); c.drawCircle(0,0,R,skia.Paint(AntiAlias=True,Color=skia.Color(*((214,120,30) if st<=0 else (120,62,20)),int(255*cl(al))),MaskFilter=BL(6))); c.drawCircle(0,0,R*.96,skia.Paint(AntiAlias=True,Color=skia.Color(120,60,16,int(200*cl(al))),Style=skia.Paint.kStroke_Style,StrokeWidth=6)); c.restore()
    TP(c,'Petrol asli hai','ya nahi?',t,a+.03,B(427)-.1,b-.02,s2=L(120,130),**kw); TP(c,'Maango','filter paper',t,b+.03,B(429)+.1,d-.02,s2=L(120,130),**kw); TP(c,'Bas','ek boond',t,d+.03,B(433)-.1,e-.02,s2=L(130,140),**kw); TP(c,'Ruko','2 minute',t,e+.03,B(435)+.02,f-.02,s2=L(130,140),**kw); TP(c,'Daag reh gaya, to','milawat ho sakti hai',t,f+.03,B(442)-.1,s2=L(96,100),**kw)
    if e<t<f: x,y=L((1500,300),(540,690)); r=L(92,84); u=pr(t,e,f-e); c.drawCircle(x,y,r,P((20,10,4),.55)); c.drawArc(skia.Rect.MakeLTRB(x-r,y-r,x+r,y+r),-90,360*u,False,skia.Paint(AntiAlias=True,Color=skia.Color(*GO),Style=skia.Paint.kStroke_Style,StrokeWidth=14)); s_='%d:%02d'%divmod(int(120*(1-u)),60); fo=F('Bold',52); c.drawString(s_,x-fo.measureText(s_)/2,y+18,fo,P(CREAM))
    return s
def s36(t):
    a=B(446)-.10; k=cc('haq',(a,(.5,.5),1.14),(S7,(.5,.5),1.05))(t); s,c,q=sc('haq',pl('haq')['f'],t,k,top=.72,h=L(520,900)); TP(c,'Ye sab likha hai','Indian Oil ke apne niyam mein',t,a+.03,B(448)-.1,y=L(130,350),s2=L(96,72)); return s
def s37(t):
    a=S7-.05; b=B(467)-.12; x=eo(pr(t,a-.2,1.5)); k=cc('pump',(a,(.5,.5),1.06),(b,L((.5,.46),(.42,.56)),L(1.10,1.2)),(B(473),L((.5,.46),(.42,.56)),L(1.14,1.30)))(t); s,c,q=sc('pump',slide('pump',L(900,560)*(1-x)),t,k,top=L(.75,.6),h=L(470,950)); sP(c,q,500*eio(pr(t,a+.3,2.2))); y=L(100,350); TP(c,'Agli baar ₹500 ka petrol,','to yaad rakhna',t,a+.03,B(465)-.1,b-.02,y=y); TP(c,'Pump waale ko mile','₹19',t,b+.03,B(471)-.08,y=y,s2=L(108,170)); return s
def s38(t):
    a=B(473)-.10; b=B(486)-.1; k=cc('haq',(a,(.40,.52),1.20),(a+6,(.36,.54),1.34))(t); s,c,q=sc('haq',pl('haq')['f'],t,k,top=.75,h=540); TP(c,'Tum pump par hawa ke','paise dete ho, ya free?',t,a+.03,B(478)-.1,y=130,s2=108); pill(c,'COMMENT KARO',960,390,t,b,GO,INK,76); T(c,'Aise hisaab ke liye subscribe karo',960,520,t,B(488)+.4,48,CREAM,'Medium',al='c'); return s
SC=[(0,s1),(A(12)-.10,s2),(A(19)-.10,s3),(A(49)-.10,s4),(A(63)-.10,s5),(A(78)-.10,s6),(31.27,s7),(A(110)-.10,s8),(A(147)-.10,s9),(A(162)-.10,s10),(62.90,s11),(A(189)-.10,s12),(A(206)-.10,s13),(A(221)-.10,s14),(A(232)-.10,s15),(A(261)-.10,s16),(OFF-.12,s17),(B(14)-.10,s18),(B(29)-.10,s19),(B(50)-.10,s20),(B(91)-.10,s21),(B(101)-.10,s22),(B(120)-.10,s23),(B(146)-.10,s24),(B(157)-.10,s25),(B(185)-.10,s26),(B(207)-.10,s27),(B(227)-.10,s28),(S5-.08,s29),(B(276)-.10,s30),(B(298)-.10,s31),(B(327)-.10,s32),(S6-.04,s33),(B(384)-.10,s34),(B(424)-.10,s35),(B(446)-.10,s36),(S7-.08,s37),(B(473)-.10,s38)]
if V: SC=[q for q in SC if q[1] not in(s24,s25,s26,s27,s28,s37,s38)]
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
    k=cc('pump',(0,(.5,.48),1.05),(2.4,(.5,.46),1.10))(u); s,c,q=sc('pump',pl('pump')['f'],u+3,k,top=.6,h=950); sP(c,q); HD(c,'Petrol pump ka','poora hisaab',u,-.15,-.1,s2=112); pill(c,'YouTube par dekho',540,585,u,.2,GO,INK,60); return s.toarray(colorType=skia.kRGBA_8888_ColorType)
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
