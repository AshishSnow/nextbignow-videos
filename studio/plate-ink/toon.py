"""toon.py : our cartoon cast and props (round heads, thick ink, flat colour, two-tone shade)"""
import skia,numpy as np,cv2,math,functools
IN=(28,22,24); C=lambda q,a=255:skia.Color(int(q[0]),int(q[1]),int(q[2]),int(a)); FL=lambda q,a=255:skia.Paint(AntiAlias=True,Color=C(q,a)); c=None; D='o/tt_%s.png'
def use(x):
    global c; c=x
FN='/usr/share/fonts/truetype/google-fonts/Poppins-%s.ttf'
@functools.lru_cache(None)
def F(w,z): return skia.Font(skia.Typeface.MakeFromFile(FN%w),z)
def text(s,x,y,z,col=IN,w='Bold',mw=9e9,al='c'):
    f=F(w,z); m=f.measureText(s)
    if m>mw: z=z*mw/m; f=F(w,round(z,1)); m=f.measureText(s)
    c.drawString(s,x-(m/2 if al=='c' else 0),y,f,FL(col)); return m
def big(s,x,y,z,col=(255,255,255),e=16,r=0,k=1.):
    """headline with thick ink edge"""
    c.save(); c.translate(x,y); c.rotate(r); c.scale(k,k); f=F('Bold',z); m=f.measureText(s); p=ln(e*2); c.drawString(s,-m/2+4,8,f,p); c.drawString(s,-m/2,0,f,p); c.drawString(s,-m/2,0,f,FL(col)); c.restore()
def ln(w,q=IN,a=255): return skia.Paint(AntiAlias=True,Color=C(q,a),Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join)
def poly(*q): p=skia.Path(); p.moveTo(*q[0]); [p.lineTo(*z) for z in q[1:]]; p.close(); return p
def sm(pts,close=True):
    n=len(pts); p=skia.Path(); p.moveTo(*pts[0])
    for i in range(n if close else n-1):
        a,b,d,e=pts[(i-1)%n],pts[i],pts[(i+1)%n],pts[(i+2)%n]
        if not close and i==0: a=b
        if not close and i==n-2: e=d
        p.cubicTo(b[0]+(d[0]-a[0])/6,b[1]+(d[1]-a[1])/6,d[0]-(e[0]-b[0])/6,d[1]-(e[1]-b[1])/6,d[0],d[1])
    if close: p.close()
    return p
def dk(q,k=.74): return (q[0]*k,q[1]*k,q[2]*k+6)
def shp(p,col,lw=9,dx=-26,dy=-14,sh=True):
    c.drawPath(p,FL(col))
    if sh: c.save(); c.clipPath(p,True); c.saveLayer(None,None); c.drawPath(p,FL(dk(col))); q=skia.Path(p); q.offset(dx,dy); k=FL((0,0,0)); k.setBlendMode(skia.BlendMode.kClear); c.drawPath(q,k); c.restore(); c.restore()
    c.drawPath(p,ln(lw))
def limb(pts,w,col,lw=9):
    """tube arm"""
    p=sm(pts,False); c.drawPath(p,ln(w+lw*2)); c.drawPath(p,ln(w,col)); 
def fog(col,k,f=(214,206,170)): return tuple(col[i]*(1-k)+f[i]*k for i in range(3))
G=(104,178,92); GT=(150,212,128); GS=(66,128,70); BD=(238,228,190)
def tower(x,y,w,n,k=0.,rh=44,cols=2,d=46,lw=6,jit=0):
    """stack of note bundles, y=base"""
    r=np.random.default_rng(int(x+n+500)); I=fog(IN,k*.8)
    for i in range(n):
        ox=r.uniform(-jit,jit); y0=y-(i+1)*rh; cw=w/cols
        c.drawPath(poly((x+w+ox,y0),(x+w+ox+d,y0-d*.55),(x+w+ox+d,y0+rh-d*.55),(x+w+ox,y0+rh)),FL(fog(GS,k))); c.drawPath(poly((x+w+ox,y0),(x+w+ox+d,y0-d*.55),(x+w+ox+d,y0+rh-d*.55),(x+w+ox,y0+rh)),ln(lw,I))
        for j in range(cols):
            a=x+j*cw+ox; c.drawRect(skia.Rect.MakeXYWH(a,y0,cw,rh),FL(fog(G,k))); c.drawRect(skia.Rect.MakeXYWH(a+cw*.36,y0,cw*.28,rh),FL(fog(BD,k))); [c.drawLine(a+8,y0+rh*q,a+cw*.36-6,y0+rh*q,ln(2.5,fog(GS,k))) for q in(.35,.65)]; [c.drawLine(a+cw*.64+6,y0+rh*q,a+cw-8,y0+rh*q,ln(2.5,fog(GS,k))) for q in(.35,.65)]; c.drawRect(skia.Rect.MakeXYWH(a,y0,cw,rh),ln(lw,I))
        if i==n-1:
            for j in range(cols): a=x+j*cw+ox; t=poly((a,y0),(a+cw,y0),(a+cw+d,y0-d*.55),(a+d,y0-d*.55)); c.drawPath(t,FL(fog(GT,k))); c.drawPath(poly((a+cw*.36,y0),(a+cw*.64,y0),(a+cw*.64+d,y0-d*.55),(a+cw*.36+d,y0-d*.55)),FL(fog((252,244,212),k))); c.drawPath(t,ln(lw,I))
def bundle(x,y,r=0,s=1.,lw=8):
    c.save(); c.translate(x,y); c.rotate(r); c.scale(s,s); w,h,d=190,58,40; X,Y=-w/2,-h/2
    for q,col in((poly((X+w,Y),(X+w+d,Y-d*.6),(X+w+d,Y+h-d*.6),(X+w,Y+h)),GS),(poly((X,Y),(X+w,Y),(X+w+d,Y-d*.6),(X+d,Y-d*.6)),GT),(poly((X,Y),(X+w,Y),(X+w,Y+h),(X,Y+h)),G)): c.drawPath(q,FL(col)); c.drawPath(q,ln(lw))
    c.drawRect(skia.Rect.MakeXYWH(X+w*.36,Y,w*.28,h),FL(BD)); c.drawPath(poly((X+w*.36,Y),(X+w*.64,Y),(X+w*.64+d,Y-d*.6),(X+w*.36+d,Y-d*.6)),FL((252,244,212))); [c.drawLine(X+w*q,Y,X+w*q,Y+h,ln(4)) for q in(.36,.64)]; c.restore()
def note(x,y,r,s=1.,k=0.):
    c.save(); c.translate(x,y); c.rotate(r); c.scale(s,s); p=skia.Path(); p.moveTo(-90,-40); p.cubicTo(-40,-66,30,-20,90,-48); p.lineTo(92,40); p.cubicTo(30,66,-40,16,-88,46); p.close(); c.drawPath(p,FL(fog(GT,k))); c.drawPath(p,ln(8,fog(IN,k*.8))); c.drawOval(skia.Rect.MakeXYWH(-24,-26,48,52),FL(fog((240,246,214),k))); c.drawOval(skia.Rect.MakeXYWH(-24,-26,48,52),ln(4,fog(GS,k))); c.restore()
def word(n,x,y,h,col,edge=20,img=None):
    """x = left edge. returns width"""
    i=cv2.imread(D%n,-1)[...,3]; z=h/160; i=cv2.copyMakeBorder(i,60,60,60,60,cv2.BORDER_CONSTANT); i=cv2.resize(i,None,fx=z,fy=z,interpolation=cv2.INTER_CUBIC); e=lambda r:cv2.GaussianBlur(cv2.dilate(i,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,)*2)),(0,0),1.1); X,Y=x-60*z,y-266*z
    for m,cl,dx,dy in((e(edge),IN,0,0),(e(edge),IN,5,12),(i,col,0,0)): q=np.dstack([np.full(i.shape+(3,),cl,np.uint8),m]).copy(); c.drawImage(skia.Image.fromarray(q,skia.kRGBA_8888_ColorType,skia.kUnpremul_AlphaType),X+dx,Y+dy)
    return i.shape[1]-120*z

R=skia.Rect.MakeXYWH; HRC=(58,38,34)
CAST=dict(raju=dict(sk=(236,176,126),top=(150,92,58),hair='messy',hc=HRC,scarf=(220,70,60),leg=(70,82,120)),chacha=dict(sk=(244,190,142),top=(70,132,196),hair='chef',hc=(88,54,42),leg=(90,80,84),apron=1),aunty=dict(sk=(214,150,104),top=(196,64,128),hair='bun',hc=(44,30,32),leg=(196,64,128),dress=1),uncle=dict(sk=(226,164,116),top=(244,200,92),hair='bald',hc=(120,112,112),leg=(110,92,74),mous=1),girl=dict(sk=(240,186,138),top=(92,178,170),hair='long',hc=(70,40,34),leg=(60,90,140),dress=1),boy=dict(sk=(222,160,112),top=(226,98,58),hair='cap',hc=(44,34,36),cap=(52,104,180),leg=(80,74,96)),thief=dict(sk=(232,176,130),top=(66,66,80),hair='cap',hc=(40,32,34),cap=(50,48,60),leg=(48,46,58),mask=1),kisan=dict(sk=(206,142,96),top=(240,234,216),hair='pag',hc=(60,50,50),cap=(230,120,50),leg=(230,224,206),mous=1))
def person(kind,x,y,s=1.,t=0.,eyes='dot',look=(0,0),brow=0.,mouth='smile',hands=None,walk=None,flip=False,tilt=0.,legs=True,talk=False,front=None,sweat=False,bob=1.,blink=None):
    """x,y = feet. hands=((lx,ly),(rx,ry)) in body units (body 0..-1290). front = fn drawn in front of the body, behind the hands"""
    K=CAST[kind]; SK,TP=K['sk'],K['top']; ph=t*2.1+sum(map(ord,kind)); br=6*math.sin(ph)*bob; hop=0
    if walk is not None: hop=-22*abs(math.sin(walk*math.pi*2))
    c.save(); c.translate(x,y); c.scale(s*(-1 if flip else 1),s); c.translate(0,-1290+hop); lw=11
    if legs:
        for q in(-1,1):
            a=0 if walk is None else math.sin(walk*2*math.pi+(0 if q<0 else math.pi)); hx,hy=q*70,1120; fx,fy=q*78+a*120,1270-max(0,-a*0)-(26*max(0,math.cos(walk*2*math.pi+(0 if q<0 else math.pi))) if walk is not None else 0)-hop
            limb([(hx,hy),((hx+fx)/2+(10 if walk is not None else 0),(hy+fy)/2),(fx,fy-20)],52,K['leg'],8); shp(sm([(fx-38,fy+16),(fx-36,fy-30),(fx+10,fy-38),(fx+66,fy-6),(fx+66,fy+16)]),(60,44,42),8,-6,-6)
    c.translate(0,br)
    if K.get('dress'): shp(sm([(-190,1190),(-176,930),(-130,810),(0,785),(130,810),(176,930),(190,1190),(0,1206)]),TP,lw)
    else: shp(sm([(-196,1160),(-206,930),(-140,812),(0,784),(140,812),(206,930),(196,1160),(0,1176)]),TP,lw)
    if K.get('apron'): shp(sm([(-122,1168),(-120,930),(-92,866),(92,866),(120,930),(122,1168),(0,1178)]),(250,247,238),9); limb([(-92,870),(-66,812)],18,(250,247,238),7); limb([(92,870),(70,812)],18,(250,247,238),7)
    if K.get('scarf'): shp(sm([(-120,800),(0,850),(120,800),(134,850),(0,912),(-134,850)]),K['scarf'],9,-10,-8)
    c.save(); c.translate(0,800); c.rotate(tilt+1.2*math.sin(ph*.7)); c.translate(0,-800+br*.5); H=K['hair']; hc=K['hc']
    if H=='long': shp(sm([(-236,540),(-210,370),(-110,300),(0,286),(110,300),(210,370),(236,540),(250,760),(190,850),(-190,850),(-250,760)]),hc,10,sh=False)
    if H=='bun': shp(sm([(-90,330),(-96,230),(0,176),(96,230),(90,330)]),hc,10,-14,-10)
    shp(sm([(-220,580),(-206,440),(-120,360),(0,340),(120,360),(206,440),(222,580),(190,710),(96,790),(0,806),(-96,790),(-190,710)]),SK,lw,-34,-20); [shp(sm([(q*216,560),(q*254,550),(q*258,622),(q*214,636)]),SK,9,-8,-6) for q in(-1,1)]
    if H=='messy': shp(sm([(-222,560),(-240,430),(-180,330),(-90,300),(-60,262),(0,296),(70,268),(90,306),(186,340),(238,430),(222,560),(192,476),(120,430),(60,452),(0,420),(-80,456),(-150,440),(-196,480)]),hc,10,sh=False)
    elif H=='chef':
        [shp(sm([(q*214,520),(q*200,440),(q*160,430),(q*168,520),(q*186,600)]),hc,8,sh=False) for q in(-1,1)]; W_=(250,247,238); shp(sm([(-196,410),(-262,300),(-190,214),(-90,222),(0,176),(96,220),(196,216),(262,304),(196,410)]),W_,lw,-24,-16); shp(sm([(-204,452),(-196,392),(0,366),(196,392),(204,452),(0,424)]),W_,10,-10,-10); [c.drawPath(sm([(x_,386),(x_*1.12,320),(x_*1.04,280)],False),ln(6)) for x_ in(-90,0,92)]
    elif H=='long': shp(sm([(-214,560),(-214,420),(-120,330),(0,312),(120,330),(214,420),(214,560),(176,470),(60,410),(-40,440),(-150,470)]),hc,10,sh=False)
    elif H=='bun': shp(sm([(-216,540),(-206,420),(-110,336),(0,322),(110,336),(206,420),(216,540),(150,430),(0,396),(-150,430)]),hc,10,sh=False); c.drawCircle(0,470,17,FL((214,40,60)))
    elif H=='bald': [shp(sm([(q*218,540),(q*222,460),(q*184,430),(q*176,520),(q*192,610)]),hc,8,sh=False) for q in(-1,1)]; c.drawPath(sm([(-40,372),(0,352),(50,366)],False),ln(6))
    elif H=='cap': [shp(sm([(q*216,540),(q*214,450),(q*166,440),(q*176,520),(q*192,590)]),hc,8,sh=False) for q in(-1,1)]; shp(sm([(-222,450),(-206,350),(-110,282),(0,268),(110,282),(206,350),(222,450),(0,436)]),K['cap'],10,-20,-14); shp(sm([(-60,436),(120,424),(300,452),(296,482),(120,470),(-60,474)]),dk(K['cap'],.85),9,-6,-6)
    elif H=='pag': shp(sm([(-236,460),(-230,350),(-120,268),(20,252),(150,276),(236,360),(236,460),(120,430),(-60,424)]),K['cap'],10,-20,-14); [c.drawPath(sm(p,False),ln(6)) for p in([(-220,430),(-60,340),(150,280)],[(-120,430),(40,370),(230,380)])]
    bl=(ph*.5%3.3<.13) if blink is None else blink; lx,ly=look; ox=lx*34
    if K.get('mask'): shp(sm([(-216,520),(0,500),(216,520),(212,610),(60,640),(0,600),(-60,640),(-212,610)]),(40,38,46),8,sh=False)
    for q in(-1,1):
        ex=q*78+ox*.7
        if bl: c.drawPath(sm([(ex-30,574),(ex,584),(ex+30,574)],False),ln(10)); continue
        if eyes=='big' or K.get('mask'): z=1. if eyes=='big' else .8; e=R(ex-56*z,570-62*z,112*z,124*z); c.drawOval(e,FL((255,253,246))); c.drawOval(e,ln(9)); c.drawCircle(ex+lx*28*z,570+ly*30*z,16*z,FL(IN))
        elif eyes=='rupee': e=R(ex-56,508,112,124); c.drawOval(e,FL((255,236,130))); c.drawOval(e,ln(9)); text('₹',ex,604,96,(40,120,60))
        elif eyes=='sad': c.drawOval(R(ex-15,552,30,42),FL(IN)); c.drawPath(sm([(ex-34,616),(ex,626),(ex+34,614)],False),ln(6,(160,100,80)))
        else: c.drawOval(R(ex-15+lx*8,546+ly*8,30,46),FL(IN))
    up=26 if eyes in('big','rupee') else 0
    for q in(-1,1): a=-brow*q; c.drawPath(sm([(q*78+ox*.7-48,508-up-a*22*1.0),(q*78+ox*.7,490-up-abs(brow)*4),(q*78+ox*.7+48,508-up+a*22)],False),ln(15,hc if H!='bald' else (90,80,80)))
    nx=ox*1.0; c.drawPath(sm([(nx+8,606),(nx+36,644),(nx,654)],False),ln(9))
    if K.get('mous'): shp(sm([(nx,664),(nx+60,656),(nx+112,690),(nx+60,696),(nx,684),(nx-60,696),(nx-112,690),(nx-60,656)]),hc if H!='bald' else (110,100,100),7,sh=False)
    my=726 if K.get('mous') else 706; o=(talk if isinstance(talk,float) else .5+.5*math.sin(t*17)) if talk else 1.; mx=nx
    RED=(126,36,42)
    if mouth=='smile' and not talk: c.drawPath(sm([(mx-64,my-6),(mx,my+26),(mx+64,my-6)],False),ln(10))
    elif mouth=='flat' and not talk: c.drawPath(sm([(mx-46,my+6),(mx,my),(mx+46,my+8)],False),ln(10))
    elif mouth=='sad' and not talk: c.drawPath(sm([(mx-56,my+22),(mx,my-4),(mx+56,my+22)],False),ln(10))
    elif mouth=='grin': m=sm([(mx-108,my-40),(mx,my-20),(mx+108,my-44),(mx+86,my+22),(mx,my+48),(mx-84,my+28)]); c.drawPath(m,FL((255,253,246))); c.drawPath(m,ln(9)); c.save(); c.clipPath(m,True); c.drawPath(sm([(mx-110,my+4),(mx,my+20),(mx+110,my-6)],False),ln(5)); [c.drawLine(mx+w_,my-60,mx+w_+4,my+60,ln(4.5)) for w_ in(-60,-20,20,58)]; c.restore()
    elif mouth=='drool': m=sm([(mx-74,my+10),(mx-24,my-14),(mx+26,my+6),(mx+74,my-12),(mx+84,my+28),(mx+40,my+64),(mx-24,my+66),(mx-72,my+50)]); c.drawPath(m,FL(RED)); c.drawPath(m,ln(9)); d=.5+.5*math.sin(t*3); p=skia.Path(); p.moveTo(mx+66,my+46); p.cubicTo(mx+90,my+84+30*d,mx+84,my+120+30*d,mx+66,my+122+30*d); p.cubicTo(mx+46,my+120+30*d,mx+50,my+84,mx+58,my+50); c.drawPath(p,FL((168,220,244))); c.drawPath(p,ln(6))
    else:
        w_=56 if mouth!='O' else 40; h_=max(8,(44 if mouth!='O' else 54)*o); m=sm([(mx-w_,my),(mx,my-h_*.55),(mx+w_,my),(mx+w_*.6,my+h_*.8),(mx,my+h_),(mx-w_*.6,my+h_*.8)]); c.drawPath(m,FL(RED)); c.save(); c.clipPath(m,True); c.drawOval(R(mx-40,my+h_*.35,80,50),FL((232,108,108))); c.restore(); c.drawPath(m,ln(9))
    [c.drawOval(R(q*140-34,626,68,40),FL((238,120,96),95)) for q in(-1,1)]
    if sweat:
        for i,(a,b_,z) in enumerate(((-268,430,1.),(-304,510,.8),(272,420,.9))): u=(t*.9+i*.33)%1; yy=b_+40*u; p=skia.Path(); p.moveTo(a,yy-34*z); p.cubicTo(a+32*z,yy+8*z,a+20*z,yy+34*z,a,yy+34*z); p.cubicTo(a-20*z,yy+34*z,a-32*z,yy+8*z,a,yy-34*z); c.drawPath(p,FL((126,204,240),255*(1-u*.6))); c.drawPath(p,ln(7,a=255*(1-u*.6)))
    c.restore()
    if front: front()
    if hands is None: w0=0 if walk is None else 60*math.sin(walk*2*math.pi); hands=((-236+w0,1090),(236+w0,1090))
    for q,(hx,hy) in zip((-1,1),hands):
        sx,sy=q*178,884; dx,dy=hx-sx,hy-sy; L=math.hypot(dx,dy)+1e-6; bend=max(0,1-L/330)*120+26; side=q if hy>sy-60 else q; ex_,ey_=(sx+hx)/2+side*bend*(abs(dy)/L),(sy+hy)/2+bend*(abs(dx)/L)*.8; limb([(sx,sy),(ex_,ey_),(hx,hy)],66,TP,9); shp(sm([(hx-36,hy-6),(hx-22,hy-36),(hx+16,hy-38),(hx+38,hy-10),(hx+30,hy+28),(hx-6,hy+38),(hx-32,hy+24)]),SK,9,-8,-8); [c.drawLine(hx-8+i*14,hy+6,hx-6+i*14,hy+24,ln(5)) for i in(0,1)]
    c.restore()
def bread(x,y,s=1.,r=0,lw=11):
    c.save(); c.translate(x,y); c.rotate(r); c.scale(s,s); shp(sm([(-215,10),(-190,-62),(-90,-96),(20,-102),(130,-86),(205,-40),(214,24),(170,74),(40,92),(-90,88),(-180,66)]),(222,142,66),lw,-16,-34)
    for x_ in(-118,-28,62,146): p=sm([(x_-34,34),(x_-30,-22),(x_+6,-72),(x_+30,-78),(x_+22,-26),(x_-4,20)]); c.drawPath(p,FL((252,214,146))); c.drawPath(p,ln(lw*.64))
    c.restore()
def box(x,y,w,h,col,lw=9,r=0,sh=True): shp(skia.Path().addRRect(skia.RRect.MakeRectXY(R(x,y,w,h),r,r)),col,lw,-14,-12,sh)
def caption(s,W=1920,y=996,k=1.):
    f=F('Medium',38); m=f.measureText(s); c.drawRRect(skia.RRect.MakeRectXY(R(W/2-m/2-30,y,m+60,64),16,16),FL((20,18,22),220*k)); c.drawString(s,W/2-m/2,y+45,f,FL((255,255,255),255*k))
def brand(): f=F('Bold',24); s='OOPS MY BUSINESS'; w=f.measureText(s); c.drawRRect(skia.RRect.MakeRectXY(R(40,36,w+40,46),23,23),FL(IN)); c.drawString(s,60,67,f,FL((253,247,230)))
def place(s,t=9,a=0):
    k=min(1,max(0,(t-a)/.25)); f=F('Bold',30); w=f.measureText(s)+48; c.save(); c.translate(1880-w+(1-k)*(w+60),40); c.rotate(1.2); c.drawRect(R(5,8,w,60),FL((0,0,0),70)); c.drawRect(R(0,0,w,60),FL((255,214,40))); c.drawRect(R(0,0,w,60),ln(6)); c.drawString(s,24,42,f,FL(IN)); c.restore()
def sun(cx,cy,r,col,a=220): c.drawCircle(cx,cy,r,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial((cx,cy),r,[C(col,a),C(col,0)])))
def grad(a,b,m=None,h=1080): c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,0),(0,h)],[C(a),C(m or tuple((p+q)/2 for p,q in zip(a,b))),C(b)],[0,.55,1])))
def speech(s,x,y,z=44,tail=(0,90),col=(255,255,255),mw=520,k=1.):
    L=s.split('|'); f=F('Bold',z); w=max(f.measureText(q) for q in L)+64; h=len(L)*z*1.22+44; c.save(); c.translate(x,y); c.scale(k,k); p=skia.Path().addRRect(skia.RRect.MakeRectXY(R(-w/2,-h/2,w,h),30,30)); tx,ty=tail; q=poly((-26+tx*.2,h/2-6),(tx,h/2+ty-10),(30+tx*.2,h/2-6)); u=skia.Op(p,q,skia.PathOp.kUnion_PathOp); c.drawPath(u,FL(col)); c.drawPath(u,ln(9)); [c.drawString(a,-f.measureText(a)/2,-h/2+22+z*(.98+1.22*i),f,FL(IN)) for i,a in enumerate(L)]; c.restore()
