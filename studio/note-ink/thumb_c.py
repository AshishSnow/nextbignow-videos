"""clean cartoon thumbnail: story scene, thick ink, wall of cash"""
import skia,numpy as np,cv2,math
W,H=1920,1080; S=skia.Surface(W,H); c=S.getCanvas(); IN=(28,22,24); D='o/tt_%s.png'
C=lambda q,a=255:skia.Color(int(q[0]),int(q[1]),int(q[2]),int(a)); FL=lambda q,a=255:skia.Paint(AntiAlias=True,Color=C(q,a))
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
# ---- sky, old town, light
c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,0),(0,900)],[C((18,58,84)),C((46,122,140)),C((246,206,140)),C((255,232,180))],[0,.34,.74,1])))
c.drawCircle(960,640,620,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial((960,620),620,[C((255,246,206),235),C((255,240,190),0)])))
for x,w,h,k in((-40,210,430,0),(170,170,520,1),(340,190,400,0),(1370,190,430,1),(1560,170,540,0),(1730,230,440,1)):
    b=(120,120,132) if k else (134,124,128); y=900; hc=fog(b,.42); I=fog(IN,.55); p=poly((x,y),(x,y-h*.72),(x+w*.14,y-h*.72),(x+w*.14,y-h*.84),(x+w*.30,y-h*.84),(x+w*.30,y-h*.95),(x+w*.70,y-h*.95),(x+w*.70,y-h*.84),(x+w*.86,y-h*.84),(x+w*.86,y-h*.72),(x+w,y-h*.72),(x+w,y)); c.drawPath(p,FL(hc)); c.drawPath(p,ln(5,I))
    for r in range(4):
        for q in(.2,.45,.7): c.drawRect(skia.Rect.MakeXYWH(x+w*q,y-h*.66+r*70,w*.13,40),FL(fog((250,214,130),.25))); c.drawRect(skia.Rect.MakeXYWH(x+w*q,y-h*.66+r*70,w*.13,40),ln(3,I))
# ---- wall of cash
for x,w,n,k,co in((-60,220,11,.42,2),(230,210,8,.42,2),(480,200,10,.46,2),(1230,200,11,.46,2),(1480,210,9,.42,2),(1720,240,13,.42,2)): tower(x,960,w,n,k,40,co,36,5)
for x,w,n,k,co in((-90,300,11,.16,2),(640,260,6,.2,2),(1010,250,5,.2,2),(1650,320,12,.16,2)): tower(x,1040,w,n,k,48,co,46,6)
for x,y,r,s,k in((90,330,-18,.8,.25),(560,360,16,.7,.35),(1330,330,-14,.7,.35),(1850,300,20,.85,.2),(1000,300,10,.55,.45),(700,470,-24,.6,.35)): note(x,y,r,s,k)
bx,by=960,560
c.drawCircle(bx,by,400,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial((bx,by),400,[C((255,252,220),255),C((255,236,150),170),C((255,230,130),0)],[0,.45,1])))
for i in range(16): a=i*math.pi/8+.1; c.drawLine(bx+225*math.cos(a),by+165*math.sin(a),bx+(300+(i%2)*40)*math.cos(a),by+(228+(i%2)*30)*math.sin(a),ln(12,(255,252,226),235))
# ---- baker (right)
c.save(); c.translate(1440,0)
SK=(244,190,142); WH=(250,247,238)
limb([(-150,900),(-290,870),(-370,780),(-365,680)],78,(70,132,196))
shp(sm([(-230,1130),(-225,900),(-150,800),(0,770),(150,800),(235,900),(245,1130)]),(70,132,196),11)
shp(sm([(-130,1130),(-128,930),(-96,862),(96,862),(128,930),(132,1130)]),WH,9); limb([(-96,868),(-70,812)],20,WH,7); limb([(96,868),(74,812)],20,WH,7)
shp(sm([(-215,560),(-205,440),(-120,370),(0,350),(120,370),(205,440),(218,560),(190,700),(100,780),(0,800),(-100,780),(-190,700)]),SK,11,-34,-20)
[shp(sm([(q*214,540),(q*252,530),(q*256,600),(q*212,616)]),SK,9,-8,-6) for q in(-1,1)]
shp(sm([(-214,520),(-196,440),(-160,430),(-168,520),(-186,600)]),(88,54,42),8,sh=False); shp(sm([(214,520),(196,440),(160,430),(168,520),(186,600)]),(88,54,42),8,sh=False)
shp(sm([(-196,410),(-262,300),(-190,214),(-90,222),(0,176),(96,220),(196,216),(262,304),(196,410)]),WH,11,-24,-16); shp(sm([(-204,452),(-196,392),(0,366),(196,392),(204,452),(0,424)]),WH,10,-10,-10); [c.drawPath(sm([(x,386),(x*1.12,320),(x*1.04,280)],False),ln(6)) for x in(-90,0,92)]
for q in(-1,1): c.drawOval(skia.Rect.MakeXYWH(-14+q*66-30,540,30,46),FL(IN))
c.drawPath(sm([(-150,520),(-110,494),(-62,506)],False),ln(15,(88,54,42))); c.drawPath(sm([(4,496),(52,470),(100,486)],False),ln(15,(88,54,42)))
c.drawPath(sm([(-34,566),(-64,612),(-26,622)],False),ln(9))
m=sm([(-116,650),(-20,672),(96,634),(82,706),(-4,744),(-88,716)]); c.drawPath(m,FL((255,253,246))); c.drawPath(m,ln(9)); c.save(); c.clipPath(m,True); c.drawPath(sm([(-110,694),(-10,712),(100,670)],False),ln(5)); [c.drawLine(x,630,x+4,750,ln(4.5)) for x in(-68,-28,12,50)]; c.restore(); c.drawPath(sm([(100,618),(116,640),(108,656)],False),ln(8)); [c.drawOval(skia.Rect.MakeXYWH(x-34,606,68,40),FL((238,120,96),110)) for x in(-140,138)]
c.restore()
# ---- the one bread, glowing in the middle
c.save(); c.translate(bx,by); c.rotate(-9); shp(sm([(-215,10),(-190,-62),(-90,-96),(20,-102),(130,-86),(205,-40),(214,24),(170,74),(40,92),(-90,88),(-180,66)]),(222,142,66),11,-16,-34); [ (lambda p:(c.drawPath(p,FL((252,214,146))),c.drawPath(p,ln(7))))(sm([(x-34,34),(x-30,-22),(x+6,-72),(x+30,-78),(x+22,-26),(x-4,20)])) for x in(-118,-28,62,146)]; c.restore()
# hand under bread
H_=[(1090,655)]; shp(sm([(1040,640),(1096,612),(1130,632),(1136,690),(1096,724),(1052,706)]),SK,9,-12,-8); [shp(sm([(x-20,646),(x-14,604),(x+12,602),(x+18,648),(x,664)]),SK,8,-5,-4) for x in(1050,1088)]
# price tag
c.drawPath(sm([(905,634),(884,672),(880,706)],False),ln(7)); c.save(); c.translate(850,790); c.rotate(-7); c.scale(1.2,1.2); shp(poly((-190,0),(-130,-68),(190,-68),(190,68),(-130,68)),(226,50,44),10,-10,-10); c.drawCircle(-134,0,14,FL(WH)); c.drawCircle(-134,0,14,ln(7)); i=cv2.imread(D%'u3',-1)[...,3]; z=.43; q=skia.Image.fromarray(np.dstack([np.full(i.shape+(3,),255,np.uint8),i]).copy(),skia.kRGBA_8888_ColorType,skia.kUnpremul_AlphaType); c.drawImageRect(q,skia.Rect.MakeXYWH(-108,-66,i.shape[1]*z*1.0,300*z),skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kNone)); c.restore()
# ---- customer (left): arms full of cash, starving
c.save(); c.translate(430,30); SK2=(236,176,126); JK=(150,92,58); HR=(58,38,34)
shp(sm([(-250,1130),(-235,900),(-150,810),(0,780),(150,810),(235,900),(250,1130)]),JK,11); shp(sm([(-120,800),(0,850),(120,800),(134,850),(0,912),(-134,850)]),(220,70,60),9,-10,-8)
shp(sm([(-220,580),(-206,440),(-120,360),(0,340),(120,360),(206,440),(222,580),(190,710),(96,790),(0,806),(-96,790),(-190,710)]),SK2,11,-34,-20); [shp(sm([(q*216,560),(q*254,550),(q*258,622),(q*214,636)]),SK2,9,-8,-6) for q in(-1,1)]
shp(sm([(-222,560),(-240,430),(-180,330),(-90,300),(-60,262),(0,296),(70,268),(90,306),(186,340),(238,430),(222,560),(192,476),(120,430),(60,452),(0,420),(-80,456),(-150,440),(-196,480)]),HR,10,sh=False)
for q in(-1,1): e=skia.Rect.MakeXYWH(44+q*78-56,508,112,124); c.drawOval(e,FL((255,253,246))); c.drawOval(e,ln(9)); c.drawCircle(44+q*78+24,572,15,FL(IN))
c.drawPath(sm([(-96,486),(-56,452),(-8,452)],False),ln(14,HR)); c.drawPath(sm([(84,448),(134,450),(172,488)],False),ln(14,HR)); [c.drawPath(sm([(44+q*78-38,652),(44+q*78,664),(44+q*78+38,650)],False),ln(6,(160,100,80))) for q in(-1,1)]
c.drawPath(sm([(56,606),(84,646),(48,656)],False),ln(9)); m=sm([(-30,716),(20,692),(70,712),(118,694),(128,734),(84,770),(20,772),(-28,756)]); c.drawPath(m,FL((126,36,42))); c.save(); c.clipPath(m,True); c.drawRect(skia.Rect.MakeXYWH(4,690,34,28),FL((255,253,246))); c.drawRect(skia.Rect.MakeXYWH(42,694,30,24),FL((255,253,246))); c.drawOval(skia.Rect.MakeXYWH(10,744,96,50),FL((232,108,108))); c.restore(); c.drawPath(m,ln(9))
p=skia.Path(); p.moveTo(112,752); p.cubicTo(134,790,130,826,112,828); p.cubicTo(92,826,96,790,104,756); c.drawPath(p,FL((168,220,244))); c.drawPath(p,ln(6))
for x,y,s in((-262,420,1.),(-300,500,.8)): p=skia.Path(); p.moveTo(x,y-34*s); p.cubicTo(x+32*s,y+8*s,x+20*s,y+34*s,x,y+34*s); p.cubicTo(x-20*s,y+34*s,x-32*s,y+8*s,x,y-34*s); c.drawPath(p,FL((126,204,240))); c.drawPath(p,ln(7))
c.restore()
for x,y,r in((250,1040,4),(440,1050,-5),(640,1040,6),(330,984,-6),(540,990,5),(445,930,-3)): bundle(x,y,r,1.02)
c.save(); c.translate(430,30)
for q in(-1,1): limb([(q*225,900),(q*300,960),(q*250,1010),(q*150,985)],74,JK); shp(sm([(q*170,950),(q*110,944),(q*84,970),(q*88,1006),(q*130,1022),(q*172,1012)]),SK2,9,-8,-8); [c.drawPath(sm([(q*94,y),(q*126,y+2)],False),ln(6)) for y in(970,990)]
c.restore()
for x,y,r in((40,1050,-8),(1130,1052,5),(1300,1066,-4),(1800,1050,6)): bundle(x,y,r,.95)
note(730,960,18,.95); note(1560,1010,-14,.9) if 0 else None
# ---- top shade + words + brand
c.drawRect(skia.Rect.MakeWH(W,330),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,0),(0,330)],[C((8,26,40),225),C((8,26,40),0)])))
Z=204; w1=(cv2.imread(D%'u1',-1).shape[1])*Z/160; w2=(cv2.imread(D%'u2',-1).shape[1])*Z/160; g=62; x0=(W-w1-g-w2)/2; print(w1+w2+g); word('u1',x0,234,Z,(255,255,255)); word('u2',x0+w1+g,234,Z,(255,214,40))
f=skia.Font(skia.Typeface.MakeFromFile('/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'),24); t='OOPS MY BUSINESS'; w=f.measureText(t); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(28,1014,w+40,46),23,23),FL(IN)); c.drawString(t,48,1045,f,FL((253,247,230)))
S.flushAndSubmit(); a=S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3]; cv2.imwrite('Note-Thumbnail-C.jpg',a,[1,95])
