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
def person(h,kind=0,phase=0.,face=1,bag=True,lw=None):
    """returns rgba (premul off) h px tall figure, sprite origin at feet centre: (img, ox, oy)"""
    ss=2; u=h*ss/100; W,H=int(150*u),int(118*u); im=np.zeros((H,W,4),np.uint8); s=skia.Surface(im); c=s.getCanvas(); c.clear(skia.Color(0,0,0,0)); c.translate(75*u,112*u); c.scale(u*face,u); lw=lw or 1.5
    INK=skia.Paint(AntiAlias=True,Color=skia.Color(62,38,30),Style=skia.Paint.kStroke_Style,StrokeWidth=lw,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join)
    def fill(p,col,shade=True):
        c.drawPath(p,skia.Paint(AntiAlias=True,Color=skia.Color(*col)))
        if shade: c.save(); c.clipPath(p,True); b=p.getBounds(); q=skia.Path(p); q.offset(-face*max(2.2,b.width()*.26),-1.2); c.saveLayer(None,None); c.drawPath(p,skia.Paint(AntiAlias=True,Color=skia.Color(int(col[0]*.64+16),int(col[1]*.64+14),int(col[2]*.80+38)))); c.drawPath(q,skia.Paint(AntiAlias=True,BlendMode=skia.BlendMode.kClear)); c.restore(); c.restore()
        c.drawPath(p,INK)
    K=[dict(sk=0,top=(232,96,70),bot=(62,84,140),hair=(58,38,34),f=0),dict(sk=1,top=(246,196,74),bot=(236,226,206),hair=(48,34,34),f=1),dict(sk=0,top=(86,162,206),bot=(98,82,74),hair=(52,36,34),f=0),dict(sk=2,top=(242,238,226),bot=(74,74,96),hair=(150,146,150),f=0),dict(sk=1,top=(104,176,120),bot=(70,82,120),hair=(44,32,34),f=1),dict(sk=0,top=(226,120,150),bot=(120,78,120),hair=(52,34,32),f=1),dict(sk=1,top=(255,146,60),bot=(52,62,96),hair=(46,34,32),f=0)][kind%7]
    sw=math.sin(phase*2*math.pi); sk=SK[K['sk']]; hip=(0,-47); sh=(2,-79)
    def leg(q,col,shoe):
        foot=(q*13,-2-max(0,-q)*3); kn=(q*7+3.2,-24); fill(limb(hip,kn,(foot[0]-1,foot[1]-3),5.4,4.4,3.4),col); fill(pth([(foot[0]-4.5,foot[1]-4),(foot[0]+1,foot[1]-5),(foot[0]+8,foot[1]-1.5),(foot[0]+8,foot[1]+1.5),(foot[0]-4.5,foot[1]+1.5)]),shoe,False)
    def arm(q,col):
        el=(sh[0]+q*6-1,-63); hd=(sh[0]+q*13+2,-49); fill(limb((sh[0],sh[1]+2),el,hd,3.6,3.2,2.4),col); fill(skia.Path().addCircle(hd[0]+.6,hd[1]+1.5,2.7),sk,False); return hd
    if bag:
        bx=-30-2*sw; hd=(-11,-50); c.drawLine(bx+7,-33,hd[0],hd[1],skia.Paint(AntiAlias=True,Color=skia.Color(70,56,60),StrokeWidth=2.2)); c.save(); c.translate(bx,0); c.rotate(14); col=[(74,150,190),(214,92,70),(110,164,96),(150,110,170),(236,170,64)][kind%5]; fill(skia.Path().addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-8,-35,18,30),3,3)),col); [c.drawLine(x,-31,x,-9,skia.Paint(AntiAlias=True,Color=skia.Color(62,38,30,150),StrokeWidth=.9)) for x in(-3,2,6)]; [fill(skia.Path().addCircle(x,-2.6,2.6),(60,50,56),False) for x in(-5,7)]; c.restore()
    leg(-sw,tuple(int(v*.82) for v in K['bot']),(70,50,46)); 
    if not bag: arm(-sw*.9,tuple(int(v*.85) for v in K['top']))
    leg(sw,K['bot'],(92,62,50))
    if K['f']: tor=[(-7,-80),(-8.5,-66),(-8,-54),(-12,-33),(3,-31),(13,-34),(9,-54),(9.5,-68),(8,-80),(1,-84)]
    else: tor=[(-8,-80),(-9.5,-66),(-8.5,-45),(0,-43.5),(9.5,-45),(10,-66),(8.5,-80),(1,-84)]
    fill(pth(tor),K['top']); fill(limb((1.2,-80),(1.6,-84),(2,-87),2.8,2.7,2.7),sk,False)
    if bag: fill(limb((0,-78),(-6,-64),(-11,-51),3.7,3.2,2.4),K['top']); fill(skia.Path().addCircle(-11.6,-49.5,2.7),sk,False)
    arm(sw*.9 if not bag else .55+.25*sw,K['top'])
    hx,hy=3.2,-93.5; fill(pth([(hx-6.2,hy-2),(hx-5,hy+5),(hx,hy+8),(hx+4.5,hy+6.5),(hx+6.2,hy+1.5),(hx+7.6,hy+.6),(hx+6.2,hy-3),(hx+3,hy-7.4),(hx-3,hy-7.2)]),sk)
    if K['f']: hr=[(hx+4.6,hy-5.4),(hx+1,hy-9.4),(hx-5,hy-8.6),(hx-8.6,hy-2),(hx-8,hy+8),(hx-9.5,hy+17),(hx-3.5,hy+15),(hx-3.4,hy+4),(hx-1.5,hy-2)]
    else: hr=[(hx+6,hy-4),(hx+4.6,hy-8.6),(hx-2,hy-10),(hx-7.4,hy-6.4),(hx-7.4,hy+1),(hx-5.6,hy+4.4),(hx-3.6,hy+1),(hx-1.5,hy-3.4)]
    fill(pth(hr),K['hair'],False); c.drawCircle(hx+3.6,hy-.6,.95,skia.Paint(AntiAlias=True,Color=skia.Color(50,30,28)))
    s.flushAndSubmit(); import cv2; a=im[...,3:4].astype(np.float32)/255; rgb=im[...,:3].astype(np.float32); sm=cv2.resize(np.dstack([rgb,a*255]),(W//ss,H//ss),interpolation=cv2.INTER_AREA); al=sm[...,3:]/255; sm[...,:3]=np.where(al>0,sm[...,:3]/np.maximum(al,1e-3),0); return sm,75*u/ss,112*u/ss
if __name__=='__main__':
    import cv2
    o=np.full((330,1500,3),(226,243,251),np.float32)
    for i in range(7):
        f,ox,oy=person(260,i,.18+i*.1,1,i!=3); y,x=20,i*205-60; x0=max(0,x); w=min(f.shape[1],1500-x); f=f[:300,x0-x:w]; a=f[...,3:]/255; o[y:y+f.shape[0],x0:x0+f.shape[1]]=o[y:y+f.shape[0],x0:x0+f.shape[1]]*(1-a)+f[...,2::-1]*a
    cv2.imwrite('pp.png',o)
