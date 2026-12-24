"""Parle-G film kit: cached kitchen rooms, biscuit/packet sprites, thick outlined type."""
import style as Y
from style import *
_C={}
def spr(key,w,h,fn):
    if key not in _C:
        s=skia.Surface(int(w),int(h)); s.getCanvas().clear(0); fn(s.getCanvas()); i=s.makeImageSnapshot(); _C[key]=i.withDefaultMipmaps() or i
    return _C[key]
def put(c,i,cx,cy,w,h,rot=0,a=1):
    if a<=0 or w<1: return
    c.save(); c.translate(cx,cy); c.rotate(rot); p=skia.Paint(); p.setAlphaf(cl(a)); c.drawImageRect(i,skia.Rect.MakeXYWH(-w/2,-h/2,w,h),MIP,p); c.restore()
RM={'teal':((10,120,130),(90,220,205)),'org':((206,70,20),(255,170,60)),'red':((120,14,40),(240,60,70)),'vio':((50,24,130),(150,90,250)),'grn':((12,90,60),(80,210,130)),'blu':((16,60,170),(90,170,255)),'pnk':((170,20,90),(255,110,170)),'yel':((214,130,0),(255,224,90)),'nig':((14,18,60),(70,80,170))}
def R(c,n,ty=800):
    W_,H_=K.W,K.H
    def f(q):
        if W_==1920: room(q,*RM[n],ty=ty); return
        p=skia.Paint(); p.setShader(skia.GradientShader.MakeRadial(skia.Point(W_*.5,H_*.4),1300,[skia.Color(*RM[n][1]),skia.Color(*RM[n][0])])); q.drawPaint(p)
        for i in range(0,W_,135): q.drawLine(i,0,i,ty,S(WHITE,2,.10))
        for j in range(0,ty,130): q.drawLine(0,j,W_,j,S(WHITE,2,.10))
        q.drawRect(skia.Rect.MakeXYWH(0,ty,W_,H_-ty),lin(0,ty,0,H_,((196,116,56),(100,48,20)))); q.drawRect(skia.Rect.MakeXYWH(0,ty,W_,10),P((255,214,150),.75))
    c.drawImage(spr(('r',n,ty,W_),W_,H_,f),0,0)
    for i in range(9):                              # slow drifting biscuits keep every set alive
        x=(i*W_/6.3+TM[0]*(14+i%3*7))%(W_+300)-150; y=60+(i*157)%max(200,ty-130)+22*math.sin(TM[0]*.8+i*1.9); bis(c,x,y,110+(i*37)%70,i*40+TM[0]*(9 if i%2 else -9),.17)
TM=[0.0]
def bis(c,x,y,w,rot=0,a=1):
    i=spr('bis',480,330,lambda q:Y.biscuit(q,240,160,400)); z=w/400; put(c,i,x,y+5*z,480*z,330*z,rot,a)
def pack(c,x,y,w,price='₹5',rot=0,a=1,h=None,hue=None,name=None):
    h=h or w*.33; r=round(w/h,1); H0=300; W0=int(H0*r)
    def f(q):
        q.translate(W0/2+60,H0/2+50); Y.packet(q,0,0,W0,H0,price,'')
        if name: q.drawRect(skia.Rect.MakeXYWH(-W0/2,-H0*.27,W0,H0*.54),P(hue)); text(q,name,0,H0*.09,'xb',min(H0*.26,W0/len(name)*1.25),WHITE)
    i=spr(('p',r,price,name),W0+120,H0+120,f); z=w/W0; put(c,i,x,y+10*z,(W0+120)*z,(H0+120)*z,rot,a)
def F_(c,s,x,y,k,sz,col=WHITE,al='l',ow=None,maxw=None):
    if k<=0: return
    e=eo(k); z=1+.35*(1-e)-.05*math.sin(e*math.pi); c.save(); c.translate(x,y); c.scale(z,z); 
    if e<1: c.saveLayerAlpha(None,int(255*e))
    fat(c,s,0,0,sz,col,ow or max(10,sz*.13),al,maxw=maxw)
    if e<1: c.restore()
    c.restore()
GOLD=(255,222,40)
def coin(c,x,y,r,l,k=1,silver=False,spin=0):
    if k<=0: return
    col=((226,232,240),(130,140,156)) if silver else ((255,226,120),(196,140,30)); e=eo(k); c.save(); c.translate(x,y); c.scale(max(.05,abs(math.cos(spin)))*e,e)
    p=skia.Path(); p.addCircle(0,0,r); shadow(c,p,r*.09,r*.08,.45); c.drawCircle(0,0,r,lin(-r,-r,r,r,col)); c.drawCircle(0,0,r*.88,S(WHITE,r*.03,.55))
    f=text(c,l,0,r*.28,'xb',r*(.85 if len(l)<3 else .62),INK); c.restore()
def cross(c,x,y,r,k,w=34):
    if k<=0: return
    a=cl(k*2); b=cl(k*2-1); c.drawLine(x-r,y-r,x-r+2*r*a,y-r+2*r*a,S(RED,w)); 
    if b>0: c.drawLine(x+r,y-r,x+r-2*r*b,y-r+2*r*b,S(RED,w))
def sc(c,cx,base,w,read,sub='GRAM'): Y.scale(c,cx,base,w,read,sub)
def chai(c,x,y,s): Y.chai(c,x,y,s)
def stack(c,cx,base,n,w,k,step=.17,cols=1):
    """tower of biscuits growing from the table; returns top y"""
    tot=n*k; soft(c,cx,base+w*.05,w*.62*cols,24); top=base
    for i in range(int(math.ceil(tot))):
        d=cl(tot-i); y=base-w*.28-i*w*step-(1-d)*160
        for j in range(cols): bis(c,cx+(j-(cols-1)/2)*w*1.04+6*math.sin(i*2.1+j),y,w,2*math.sin(i*1.7+j),d)
        top=y-w*.31
    return top
def arrow(c,x0,y0,x1,y1,k,col=WHITE,w=16):
    if k<=0: return
    e=eo(k); x=lerp(x0,x1,e); y=lerp(y0,y1,e); an=math.atan2(y1-y0,x1-x0); c.drawLine(x0,y0,x,y,S(col,w)); h=w*2.6
    c.drawPath(skia.Path.Polygon([skia.Point(x+h*math.cos(an),y+h*math.sin(an)),skia.Point(x+h*.8*math.cos(an+2.2),y+h*.8*math.sin(an+2.2)),skia.Point(x+h*.8*math.cos(an-2.2),y+h*.8*math.sin(an-2.2))],True),P(col))
def sack(c,x,base,s,label,col,k=1):
    if k<=0: return
    e=eo(k); c.save(); c.translate(x,base+(1-e)*140); soft(c,0,4,s*.5,s*.07); p=skia.Path(); p.moveTo(-s*.36,0); p.cubicTo(-s*.50,-s*.4,-s*.42,-s*.7,-s*.24,-s*.82); p.lineTo(-s*.34,-s*.98); p.lineTo(s*.34,-s*.98); p.lineTo(s*.24,-s*.82); p.cubicTo(s*.42,-s*.7,s*.50,-s*.4,s*.36,0); p.close(); c.drawPath(p,lin(-s*.4,0,s*.4,0,((240,214,170),(186,146,96)),e)); c.drawLine(-s*.25,-s*.82,s*.25,-s*.82,S((150,60,40),s*.04,e)); c.drawPath(rrect(-s*.30,-s*.56,s*.60,s*.26,10),P(col,e)); text(c,label,0,-s*.38,'xb',s*.15,WHITE,a=e,maxw=s*.54); c.restore()
def magn(c,x,y,r,k,fn):
    """magnifier with fn(c) drawn inside"""
    if k<=0: return
    e=eo(k); c.save(); c.translate(x,y+(1-e)*200); c.save(); c.rotate(45); c.drawPath(rrect(r*.98,-r*.11,r*.95,r*.22,r*.1),lin(0,-r*.1,0,r*.1,((90,60,40),(50,30,18)))); c.restore(); p=skia.Path(); p.addCircle(0,0,r); shadow(c,p,26,20,.5); c.drawPath(p,P((255,252,240))); c.save(); c.clipPath(p,True); fn(c); c.restore(); c.drawPath(p,S((210,218,230),r*.09)); c.drawPath(p,S(WHITE,r*.03,.8)); c.restore()
def factory(c,cx,base,w,sign,k=1,t=0,ks=1):
    e=eo(k); h=w*.42; c.save(); c.translate(cx,base+(1-e)*160); soft(c,0,4,w*.55,20); c.drawRect(skia.Rect.MakeXYWH(-w/2,-h,w,h),lin(0,-h,0,0,((214,120,80),(160,76,50)),e))
    for i in range(4): x=-w/2+i*w/4; c.drawPath(skia.Path.Polygon([skia.Point(x,-h),skia.Point(x,-h-w*.13),skia.Point(x+w/4,-h)],True),P((120,60,50),e))
    c.drawRect(skia.Rect.MakeXYWH(w*.33,-h-w*.30,w*.07,w*.30),P((130,66,54),e))
    for i in range(4): q=(t*.35+i/4)%1; c.drawCircle(w*.365+q*60,-h-w*.32-q*150,18+q*34,P(WHITE,.35*(1-q)*e))
    for i in range(5):
        if i!=2: c.drawPath(rrect(-w*.44+i*w*.19,-h*.46,w*.10,h*.26,4),P((255,226,140),e))
    c.drawRect(skia.Rect.MakeXYWH(-w*.06,-h*.42,w*.12,h*.42),P((80,40,30),e)); c.drawPath(rrect(-w*.30,-h*.90,w*.60,h*.32,10),P(WHITE,e)); c.drawPath(rrect(-w*.30,-h*.90,w*.60,h*.32,10),S(INK,6,e)); text(c,sign,0,-h*.66,'xb',h*.23,INK if sign!='?' else RED,a=e*eo(ks)); c.restore()
def toffee(c,x,y,s,col,rot):
    c.save(); c.translate(x,y); c.rotate(rot)
    for d in (-1,1): c.drawPath(skia.Path.Polygon([skia.Point(d*s*.45,0),skia.Point(d*s*.95,-s*.34),skia.Point(d*s*.95,s*.34)],True),P(col,.85))
    c.drawPath(rrect(-s*.52,-s*.34,s*1.04,s*.68,s*.3),P(col)); c.drawPath(rrect(-s*.36,-s*.24,s*.5,s*.14,s*.07),P(WHITE,.5)); c.restore()
def tagp(c,s,x,y,w,k,col=WHITE,rot=0,fg=INK):
    if k<=0: return
    e=eo(k); h=w*.42; c.save(); c.translate(x,y); c.rotate(rot+(1-e)*14); c.scale(e,e); p=skia.Path.Polygon([skia.Point(-w*.5,0),skia.Point(-w*.36,-h/2),skia.Point(w*.5,-h/2),skia.Point(w*.5,h/2),skia.Point(-w*.36,h/2)],True); shadow(c,p,20,16,.5); c.drawPath(p,P(col)); c.drawCircle(-w*.36,0,w*.03,P(INK)); text(c,s,w*.05,h*.24,'xb',h*.68,fg,maxw=w*.72); c.restore()
def endcard(c,t,a,ksub):
    R(c,'red'); [bis(c,(180+i*330)%2000,250+((i*173+t*30)%700),220,i*40+t*8,.85) for i in range(8)]
    F_(c,'OOPS',K.W/2,480,pr(t,a,.3),290,WHITE,'c'); F_(c,'MY BUSINESS',K.W/2,640,pr(t,a+.15,.3),120,GOLD,'c'); chip(c,'SUBSCRIBE',K.W/2,800,pr(t,ksub,.3),WHITE,RED,72)
