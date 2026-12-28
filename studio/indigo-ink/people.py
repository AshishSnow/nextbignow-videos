"""drawn people, side or back view, on transparent sprites. colour + shade masks"""
import skia,math,numpy as np
SK=[(226,172,128),(198,140,98),(168,112,76)]
def pth(pts,close=True):
    """smooth closed curve through points"""
    p=skia.Path(); n=len(pts); p.moveTo(*pts[0]); R=range(n if close else n-1)
    for i in R:
        a,b,c,d=pts[(i-1)%n] if close or i>0 else pts[i],pts[i],pts[(i+1)%n],pts[(i+2)%n] if close or i+2<n else pts[(i+1)%n]; k=.17; p.cubicTo(b[0]+(c[0]-a[0])*k,b[1]+(c[1]-a[1])*k,c[0]-(d[0]-b[0])*k,c[1]-(d[1]-b[1])*k,c[0],c[1])
    close and p.close(); return p
def limb(a,b,c,w0,w1,w2):
    """tapered bent limb as an outline"""
    def off(p,q,w): d=math.hypot(q[0]-p[0],q[1]-p[1])+1e-6; return (-(q[1]-p[1])/d*w,(q[0]-p[0])/d*w)
    n0,n2=off(a,b,w0),off(b,c,w2); n1=off(a,c,w1); return pth([(a[0]+n0[0],a[1]+n0[1]),(b[0]+n1[0],b[1]+n1[1]),(c[0]+n2[0],c[1]+n2[1]),(c[0]-n2[0],c[1]-n2[1]),(b[0]-n1[0],b[1]-n1[1]),(a[0]-n0[0],a[1]-n0[1])])
import functools
@functools.lru_cache(maxsize=900)
def person(h,kind=0,phase=0.,face=1,bag=True,lw=None,pose='walk',item=None):
    """returns rgba (premul off) h px tall figure, sprite origin at feet centre: (img, ox, oy)"""
    ss=2; u=h*ss/100; W,H=int(150*u),int(118*u); im=np.zeros((H,W,4),np.uint8); s=skia.Surface(im); c=s.getCanvas(); c.clear(skia.Color(0,0,0,0)); c.translate(75*u,112*u); c.scale(u*face,u); (c.rotate(7) if pose=='run' else None); (c.translate(0,-3.5*abs(math.sin(phase*2*math.pi))) if pose=='run' else None); (c.translate(0,20) if pose=='sit' else None); lw=lw or 1.5
    INK=skia.Paint(AntiAlias=True,Color=skia.Color(62,38,30),Style=skia.Paint.kStroke_Style,StrokeWidth=lw,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join)
    def fill(p,col,shade=True):
        c.drawPath(p,skia.Paint(AntiAlias=True,Color=skia.Color(*col)))
        if shade: c.save(); c.clipPath(p,True); b=p.getBounds(); q=skia.Path(p); q.offset(-face*max(2.2,b.width()*.26),-1.2); c.saveLayer(None,None); c.drawPath(p,skia.Paint(AntiAlias=True,Color=skia.Color(int(col[0]*.64+16),int(col[1]*.64+14),int(col[2]*.80+38)))); c.drawPath(q,skia.Paint(AntiAlias=True,BlendMode=skia.BlendMode.kClear)); c.restore(); c.restore()
        c.drawPath(p,INK)
    KK=kind; kind=kind%20; K=[dict(sk=0,top=(232,96,70),bot=(62,84,140),hair=(58,38,34),f=0),dict(sk=1,top=(246,196,74),bot=(236,226,206),hair=(48,34,34),f=1),dict(sk=0,top=(86,162,206),bot=(98,82,74),hair=(52,36,34),f=0),dict(sk=2,top=(242,238,226),bot=(74,74,96),hair=(150,146,150),f=0),dict(sk=1,top=(104,176,120),bot=(70,82,120),hair=(44,32,34),f=1),dict(sk=0,top=(226,120,150),bot=(120,78,120),hair=(52,34,32),f=1),dict(sk=1,top=(255,146,60),bot=(52,62,96),hair=(46,34,32),f=0)][kind%7]
    if KK>=20: K=dict(K,top=(255,150,54),f=0)
    sw=math.sin(phase*2*math.pi)*(1.75 if pose=='run' else 1 if pose in('walk','push') else 0);  sk=SK[K['sk']]; hip=(0,-47); sh=(2,-79)
    def leg(q,col,shoe):
        if pose=='sit':
            kn=(17+q*2,-45); foot=(18+q*3,-23); fill(limb((0,-47),(9,-47.5),kn,6,5.4,4.6),col); fill(limb((kn[0],kn[1]),(kn[0]+.6,-34),(foot[0],foot[1]-2),4.8,4.2,3.4),col); fill(pth([(foot[0]-4,foot[1]-4),(foot[0]+1,foot[1]-5),(foot[0]+9,foot[1]-1.5),(foot[0]+9,foot[1]+1.5),(foot[0]-4,foot[1]+1.5)]),shoe,False); return
        foot=(q*13,-2-max(0,-q)*3); kn=(q*7+3.2,-24); fill(limb(hip,kn,(foot[0]-1,foot[1]-3),5.4,4.4,3.4),col); fill(pth([(foot[0]-4.5,foot[1]-4),(foot[0]+1,foot[1]-5),(foot[0]+8,foot[1]-1.5),(foot[0]+8,foot[1]+1.5),(foot[0]-4.5,foot[1]+1.5)]),shoe,False)
    def arm(q,col,back=False):
        el=(sh[0]+q*6-1,-63); hd=(sh[0]+q*13+2,-49)
        if pose=='run': el=(sh[0]+q*7-3,-64); hd=(el[0]+9,el[1]+3-q*4)
        if pose=='shake' and not back: el=(sh[0]+9,-67); hd=(sh[0]+20,-64)
        if pose in('push','hold') : el=(sh[0]+8,-66); hd=(sh[0]+18,-62 if pose=='hold' else -58)
        if pose=='sit': el=(sh[0]+5,-64); hd=(sh[0]+14,-60)
        if pose=='up' and not back: el=(sh[0]+9,-84); hd=(sh[0]+13,-98)
        fill(limb((sh[0],sh[1]+2),el,hd,3.6,3.2,2.4),col); fill(skia.Path().addCircle(hd[0]+.6,hd[1]+1.5,2.7),sk,False); return hd
    if bag:
        bx=-30-2*sw; hd=(-11,-50); c.drawLine(bx+7,-33,hd[0],hd[1],skia.Paint(AntiAlias=True,Color=skia.Color(70,56,60),StrokeWidth=2.2)); c.save(); c.translate(bx,0); c.rotate(14); col=[(74,150,190),(214,92,70),(110,164,96),(150,110,170),(236,170,64)][kind%5]; fill(skia.Path().addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-8,-35,18,30),3,3)),col); [c.drawLine(x,-31,x,-9,skia.Paint(AntiAlias=True,Color=skia.Color(62,38,30,150),StrokeWidth=.9)) for x in(-3,2,6)]; [fill(skia.Path().addCircle(x,-2.6,2.6),(60,50,56),False) for x in(-5,7)]; c.restore()
    leg(-sw,tuple(int(v*.82) for v in K['bot']),(70,50,46)); 
    if not bag and pose!='sit': arm(-sw*.9,tuple(int(v*.85) for v in K['top']),True)
    leg(sw,K['bot'],(92,62,50))
    if K['f'] and pose=='sit': tor=[(-7,-80),(-8.5,-66),(-9,-50),(-8,-42),(6,-41),(14,-44),(9,-52),(9.5,-68),(8,-80),(1,-84)]
    elif K['f']: tor=[(-7,-80),(-8.5,-66),(-8,-54),(-12,-33),(3,-31),(13,-34),(9,-54),(9.5,-68),(8,-80),(1,-84)]
    else: tor=[(-8,-80),(-9.5,-66),(-8.5,-45),(0,-43.5),(9.5,-45),(10,-66),(8.5,-80),(1,-84)]
    fill(pth(tor),K['top']); fill(limb((1.2,-80),(1.6,-84),(2,-87),2.8,2.7,2.7),sk,False)
    if bag: fill(limb((0,-78),(-6,-64),(-11,-51),3.7,3.2,2.4),K['top']); fill(skia.Path().addCircle(-11.6,-49.5,2.7),sk,False)
    hd_=arm(sw*.9 if not bag else .55+.25*sw,K['top'])
    if item=='phone': c.save(); c.translate(hd_[0]+2,hd_[1]-4); c.rotate(12); fill(skia.Path().addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-2.4,-5.5,5,10.5),1,1)),(60,70,110),False); c.restore()
    if item=='paper': c.save(); c.translate(hd_[0]+4,hd_[1]-4); c.rotate(8); fill(skia.Path().addRect(skia.Rect.MakeXYWH(-5,-6,11,13)),(250,244,226),False); [c.drawLine(-3,y,4,y,skia.Paint(AntiAlias=True,Color=skia.Color(62,38,30,170),StrokeWidth=.8)) for y in(-3,0,3)]; c.restore()
    if item=='money': c.save(); c.translate(hd_[0]+1,hd_[1]+9); fill(skia.Path().addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-9,-6,18,14),2,2)),(150,104,62)); fill(skia.Path().addRect(skia.Rect.MakeXYWH(-3,-9,6,3)),(110,74,48),False); c.restore()
    if item=='cap' or kind>=20: pass
    hx,hy=3.2,-93.5; fill(pth([(hx-6.2,hy-2),(hx-5,hy+5),(hx,hy+8),(hx+4.5,hy+6.5),(hx+6.2,hy+1.5),(hx+7.6,hy+.6),(hx+6.2,hy-3),(hx+3,hy-7.4),(hx-3,hy-7.2)]),sk)
    if K['f']: hr=[(hx+4.6,hy-5.4),(hx+1,hy-9.4),(hx-5,hy-8.6),(hx-8.6,hy-2),(hx-8,hy+8),(hx-9.5,hy+17),(hx-3.5,hy+15),(hx-3.4,hy+4),(hx-1.5,hy-2)]
    else: hr=[(hx+6,hy-4),(hx+4.6,hy-8.6),(hx-2,hy-10),(hx-7.4,hy-6.4),(hx-7.4,hy+1),(hx-5.6,hy+4.4),(hx-3.6,hy+1),(hx-1.5,hy-3.4)]
    fill(pth(hr),K['hair'],False); c.drawCircle(hx+3.6,hy-.6,.95,skia.Paint(AntiAlias=True,Color=skia.Color(50,30,28)))
    if KK>=20: fill(pth([(hx-7.6,hy-2.5),(hx-6,hy-9),(hx,hy-11.4),(hx+6,hy-8.6),(hx+7,hy-3),(hx+11,hy-2)]),(252,214,70))
    s.flushAndSubmit(); import cv2; a=im[...,3:4].astype(np.float32)/255; rgb=im[...,:3].astype(np.float32); sm=cv2.resize(np.dstack([rgb,a*255]),(W//ss,H//ss),interpolation=cv2.INTER_AREA); al=sm[...,3:]/255; sm[...,:3]=np.where(al>0,sm[...,:3]/np.maximum(al,1e-3),0); return sm,75*u/ss,112*u/ss
@functools.lru_cache(maxsize=200)
def front(h,kind=0,mood=0,look=0.,item=None,blink=False):
    """seated passenger seen from the front, waist up"""
    ss=2; u=h*ss/100; W,H=int(120*u),int(112*u); im=np.zeros((H,W,4),np.uint8); s=skia.Surface(im); c=s.getCanvas(); c.clear(skia.Color(0,0,0,0)); c.translate(60*u,108*u); c.scale(u,u); lw=1.35
    INK=skia.Paint(AntiAlias=True,Color=skia.Color(62,38,30),Style=skia.Paint.kStroke_Style,StrokeWidth=lw,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join); st=skia.Paint(INK); st.setStrokeWidth(1.7)
    def fill(p,col,shade=True):
        c.drawPath(p,skia.Paint(AntiAlias=True,Color=skia.Color(*col)))
        if shade: c.save(); c.clipPath(p,True); b=p.getBounds(); q=skia.Path(p); q.offset(-b.width()*.20,-1.5); c.saveLayer(None,None); c.drawPath(p,skia.Paint(AntiAlias=True,Color=skia.Color(int(col[0]*.66+16),int(col[1]*.66+14),int(col[2]*.80+38)))); c.drawPath(q,skia.Paint(AntiAlias=True,BlendMode=skia.BlendMode.kClear)); c.restore(); c.restore()
        c.drawPath(p,INK)
    sk=SK[[0,1,0,2,1,0,1][kind%7]]; top=[(232,96,70),(246,196,74),(86,162,206),(242,238,226),(104,176,120),(226,120,150),(255,146,60)][kind%7]; hair=[(58,38,34),(48,34,34),(52,36,34),(160,156,160),(44,32,34),(52,34,32),(46,34,32)][kind%7]; fem=kind%7 in(1,4,5)
    if fem: fill(pth([(-19,-84),(-14,-100),(0,-105),(14,-100),(19,-84),(20,-62),(16,-46),(-16,-46),(-20,-62)]),hair,False)
    fill(pth([(-30,0),(-31,-26),(-24,-42),(-9,-48),(9,-48),(24,-42),(31,-26),(30,0)]),top); fill(pth([(-6,-56),(-6.5,-46),(0,-41),(6.5,-46),(6,-56)]),sk,False)
    x=look*3; fill(pth([(-15,-82),(-14,-66),(-7,-55.5),(0,-53),(7,-55.5),(14,-66),(15,-82),(9,-95),(-9,-95)]),sk)
    if fem: fill(pth([(-16.5,-76),(-15,-92),(-4,-101),(8,-100),(16,-90),(16.5,-76),(11,-86),(2,-92),(-8,-88)]),hair,False)
    else: fill(pth([(-16.5,-80),(-16,-95),(-6,-104),(8,-103),(16.5,-94),(16.5,-80),(13,-89),(3,-92.5),(-9,-91)]),hair,False)
    D=skia.Paint(AntiAlias=True,Color=skia.Color(50,30,28))
    for q in(-1,1):
        ex=q*6.2+x
        if blink: c.drawLine(ex-2,-75,ex+2,-75,st)
        else: c.drawOval(skia.Rect.MakeXYWH(ex-1.6,-77.4,3.2,4.4),D)
        dy=[0,1.6*q*0-2.2,1.8][mood%3]; c.drawLine(ex-3.2,-82+dy*(1 if q>0 else 1)-(1.2 if mood==1 else 0),ex+3.2,-82+dy*.6,st)
    c.drawPath(pth([(x+.4,-73),(x+2.2,-68.4),(x-.8,-67.6)],False),st)
    if mood==0: c.drawPath(pth([(-5+x,-62.5),(x,-59.8),(5+x,-62.5)],False),st)
    elif mood==1: c.drawOval(skia.Rect.MakeXYWH(x-2.6,-64.5,5.2,5.6),skia.Paint(AntiAlias=True,Color=skia.Color(130,50,50))); c.drawOval(skia.Rect.MakeXYWH(x-2.6,-64.5,5.2,5.6),INK)
    else: c.drawPath(pth([(-5+x,-60.4),(x,-62.6),(5+x,-60.4)],False),st)
    if item:
        for q in(-1,1): fill(limb((q*25,-30),(q*24,-14),(q*11,-16),5,4.6,3.4),top)
        c.save(); c.translate(0,-19); c.rotate(-3); fill(skia.Path().addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-19,-11,38,20),1.5,1.5)),(253,247,230),False); f=skia.Font(skia.Typeface.MakeFromFile('/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'),6.1); w=f.measureText(item); c.drawString(item,-w/2,2.8,f,skia.Paint(AntiAlias=True,Color=skia.Color(204,66,30))); c.restore(); [fill(skia.Path().addCircle(q*17.5,-16,3.3),sk,False) for q in(-1,1)]
    s.flushAndSubmit(); import cv2; a=im[...,3:4].astype(np.float32)/255; rgb=im[...,:3].astype(np.float32); sm=cv2.resize(np.dstack([rgb,a*255]),(W//ss,H//ss),interpolation=cv2.INTER_AREA); al=sm[...,3:]/255; sm[...,:3]=np.where(al>0,sm[...,:3]/np.maximum(al,1e-3),0); return sm,60*u/ss,108*u/ss
if __name__=='__main__':
    import cv2
    o=np.full((720,1700,3),(226,243,251),np.float32)
    def pst(f,x,y):
        x0=max(0,x); w=min(f.shape[1],1700-x); g=f[:,x0-x:w]; a=g[...,3:]/255; o[y:y+g.shape[0],x0:x0+g.shape[1]]=o[y:y+g.shape[0],x0:x0+g.shape[1]]*(1-a)+g[...,2::-1]*a
    for i,(k,ps,bg,it) in enumerate(((0,'run',False,None),(5,'run',True,None),(3,'shake',False,'money'),(2,'shake',False,None),(4,'sit',False,'phone'),(21,'push',False,None),(6,'up',False,None),(1,'stand',False,'paper'))): pst(person(260,k,.22,1 if i!=3 else -1,bg,None,ps,it)[0],i*205-70,20)
    for i,(m,it) in enumerate(((0,'₹3,200'),(1,'₹6,800'),(2,None),(0,None),(0,None),(2,None),(1,None))): pst(front(330,i,m,0,it)[0],i*235-60,345)
    cv2.imwrite('pp.png',o)
