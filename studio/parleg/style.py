from prime_kit import *
import math
HQ=skia.SamplingOptions(skia.CubicResampler.Mitchell())
def lin(x0,y0,x1,y1,cols,a=1): 
    p=skia.Paint(AntiAlias=True); p.setShader(skia.GradientShader.MakeLinear([skia.Point(x0,y0),skia.Point(x1,y1)],[skia.Color(*q,int(255*a)) for q in cols])); return p
def room(c,wall,glow,table=((196,116,56),(120,60,26)),ty=800):
    p=skia.Paint(); p.setShader(skia.GradientShader.MakeRadial(skia.Point(W*.55,H*.4),1300,[skia.Color(*glow),skia.Color(*wall)])); c.drawPaint(p)
    for i in range(0,W,160):                                   # soft tile lines
        c.drawLine(i,0,i,ty,S(WHITE,2,.10))
    for j in range(0,ty,130): c.drawLine(0,j,W,j,S(WHITE,2,.10))
    c.drawRect(skia.Rect.MakeXYWH(0,ty,W,H-ty),lin(0,ty,0,H,table)); c.drawRect(skia.Rect.MakeXYWH(0,ty,W,10),P((255,214,150),.75))
    rng=np.random.default_rng(3)
    for k in range(26): y=ty+20+rng.random()*(H-ty-20); x=rng.random()*W; c.drawLine(x,y,x+200+rng.random()*500,y+rng.uniform(-3,3),S((80,36,12),2.5,.22))
def soft(c,x,y,rx,ry,a=.45):
    p=P((40,14,4),a); p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,18)); c.drawOval(skia.Rect.MakeXYWH(x-rx,y-ry,2*rx,2*ry),p)
def biscuit(c,cx,cy,w,rot=0,a=1,sh=True):
    h=w*.62; c.save(); c.translate(cx,cy); c.rotate(rot)
    path=skia.Path(); n=15; m=9; r=w/n/2
    base=rrect(-w/2+r*.6,-h/2+r*.6,w-r*1.2,h-r*1.2,r*2); path.addPath(base)
    for i in range(n): x=-w/2+r+i*(w-2*r)/(n-1); path.addCircle(x,-h/2+r,r); path.addCircle(x,h/2-r,r)
    for j in range(m): y=-h/2+r+j*(h-2*r)/(m-1); path.addCircle(-w/2+r,y,r); path.addCircle(w/2-r,y,r)
    path.setFillType(skia.PathFillType.kWinding)
    if sh: shadow(c,path,w*.05,w*.05,.4)
    c.drawPath(path,lin(-w/2,-h/2,w/2,h/2,((246,190,106),(212,136,58)),a))
    c.drawPath(rrect(-w*.41,-h*.36,w*.82,h*.72,w*.03),S((168,96,34),w*.012,a*.8)); c.drawPath(rrect(-w*.405,-h*.35,w*.82,h*.72,w*.03),S((255,224,160),w*.007,a*.7))
    for dx,dy in ((-.33,-.22),(0,-.22),(.33,-.22),(-.33,.22),(0,.22),(.33,.22)): c.drawCircle(dx*w,dy*h,w*.014,P((140,76,24),a))
    f=K.font('xb',w*.115); s='GLUCOSE'; tw_=f.measureText(s); b=skia.TextBlob.MakeFromString(s,f); c.drawTextBlob(b,-tw_/2+w*.004,w*.042+w*.005,P((255,226,164),a)); c.drawTextBlob(b,-tw_/2,w*.042,P((160,88,30),a)); c.restore()
def packet(c,cx,cy,w,h,price,gram,rot=0):
    """invented generic glucose-biscuit packet: no real logo or artwork"""
    c.save(); c.translate(cx,cy); c.rotate(rot); z=skia.Path(); n=int(h/16); z.moveTo(-w/2,-h/2)
    z.lineTo(w/2,-h/2)
    for i in range(n): z.lineTo(w/2+(9 if i%2==0 else 0),-h/2+(i+1)*h/n)
    z.lineTo(-w/2,h/2)
    for i in range(n): z.lineTo(-w/2-(9 if i%2==0 else 0),h/2-(i+1)*h/n)
    z.close(); shadow(c,z,26,22,.5); c.save(); c.clipPath(z,True); c.drawPaint(P((255,206,40)))
    for i in range(-20,40): c.drawPath(skia.Path.Polygon([skia.Point(-w/2+i*46,-h/2),skia.Point(-w/2+i*46+20,-h/2),skia.Point(-w/2+i*46+20-h*.35,h/2),skia.Point(-w/2+i*46-h*.35,h/2)],True),P((255,232,140),.6))
    c.drawRect(skia.Rect.MakeXYWH(-w/2,-h*.27,w,h*.54),P((214,24,40))); c.drawRect(skia.Rect.MakeXYWH(-w/2,-h*.30,w,h*.02),P(WHITE)); c.drawRect(skia.Rect.MakeXYWH(-w/2,h*.28,w,h*.02),P(WHITE))
    c.drawRect(skia.Rect.MakeXYWH(-w/2-10,-h/2,w+20,h),lin(0,-h/2,0,h/2,((255,255,255),(120,50,0)),.18)); c.drawRect(skia.Rect.MakeXYWH(-w/2,-h*.44,w,h*.07),P(WHITE,.35))
    c.restore(); text(c,'GLUCOSE',0,h*.02,'xb',min(h*.25,w*.17),WHITE); text(c,'BISCUITS',0,h*.19,'xb',min(h*.14,w*.095),YEL,track=2)
    if price:
        c.drawCircle(w*.40,-h*.36,h*.19,P(WHITE)); c.drawCircle(w*.40,-h*.36,h*.19,S((214,24,40),6)); text(c,price,w*.40,-h*.36+h*.065,'xb',h*.17,INK)
    if gram: text(c,gram,-w*.46,h*.435,'xb',h*.10,INK,align='l')
    c.restore()
def scale(c,cx,base,w,read,sub='GRAM'):
    soft(c,cx,base+6,w*.62,26); b=skia.Path.Polygon([skia.Point(cx-w*.42,base-w*.36),skia.Point(cx+w*.42,base-w*.36),skia.Point(cx+w*.52,base),skia.Point(cx-w*.52,base)],True); c.drawPath(b,lin(cx-w/2,0,cx+w/2,0,((250,250,252),(176,186,204)))); c.drawPath(rrect(cx-w*.30,base-w*.29,w*.60,w*.22,14),P((14,34,24))); text(c,read,cx-w*.02,base-w*.105,'xb',w*.17,(110,255,150),glow=(20,200,90)); text(c,sub,cx+w*.21,base-w*.105,'b',w*.045,(110,255,150))
    c.drawPath(rrect(cx-w*.56,base-w*.43,w*1.12,w*.075,16),lin(0,base-w*.43,0,base-w*.36,((255,255,255),(150,160,180))))
def chai(c,x,y,s):
    soft(c,x,y,s*.62,s*.10); g=skia.Path.Polygon([skia.Point(x-s*.36,y-s),skia.Point(x+s*.36,y-s),skia.Point(x+s*.28,y),skia.Point(x-s*.28,y)],True); c.drawPath(g,P(WHITE,.35)); q=skia.Path.Polygon([skia.Point(x-s*.34,y-s*.82),skia.Point(x+s*.34,y-s*.82),skia.Point(x+s*.27,y-s*.04),skia.Point(x-s*.27,y-s*.04)],True); c.drawPath(q,lin(0,y-s,0,y,((214,140,76),(150,78,30))))
    for i in (-.22,-.07,.08,.23): c.drawLine(x+i*s,y-s*.95,x+i*s*.8,y-s*.05,S(WHITE,s*.02,.45))
    c.drawPath(g,S(WHITE,4,.7))
    for k in range(3):
        p=skia.Path(); xx=x+(k-1)*s*.18; p.moveTo(xx,y-s*1.08); p.cubicTo(xx+s*.14,y-s*1.25,xx-s*.14,y-s*1.4,xx+s*.04,y-s*1.6); v=S(WHITE,s*.05,.4); v.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,6)); c.drawPath(p,v)
def fat(c,s,x,y,sz,col,ow=20,al='l',out=INK,maxw=None):
    f=K.font('xb',sz); wd=f.measureText(s)
    if maxw and wd>maxw: f=K.font('xb',sz*maxw/wd); wd=maxw
    x=x-(wd/2 if al=='c' else 0); b=skia.TextBlob.MakeFromString(s,f)
    for dx,dy in ((7,10),(0,0)): p=P(out); p.setStyle(skia.Paint.kStrokeAndFill_Style); p.setStrokeWidth(ow); p.setStrokeJoin(skia.Paint.kRound_Join); c.drawTextBlob(b,x+dx,y+dy,p)
    c.drawTextBlob(b,x,y,P(col))
O=[]
def new(): s=skia.Surface(W,H); return s,s.getCanvas()
def done(s): brand(s.getCanvas()); O.append(s.makeImageSnapshot())
if __name__=='__main__':
    # 1 hook
    s,c=new(); room(c,(10,120,130),(90,220,205)); chai(c,230,960,240); scale(c,1400,960,620,'55'); packet(c,1400,565,720,240,'₹5','',-3)
    fat(c,'PACKET',90,270,170,WHITE); fat(c,'UTHAO.',90,440,170,WHITE); fat(c,'WAZAN PADHO.',90,590,106,(255,222,40)); done(s)
    # 2 then/now
    s,c=new(); room(c,(206,70,20),(255,170,60)); c.drawRect(skia.Rect.MakeXYWH(W/2-3,120,6,620),P(WHITE,.6))
    for cx,yr,pw,pr_,g,n in ((500,'1994',760,'₹4','100 g',12),(1420,'2021',418,'₹5','55 g',6.6)):
        fat(c,yr,cx,170,120,WHITE,al='c'); packet(c,cx,370,pw,230,pr_,''); fat(c,g,cx,640,130,(255,222,40),al='c')
        for i in range(math.ceil(n)): 
            c.save(); xx=cx-330+(i%6)*132; yy=800+(i//6)*130
            if i+1>n: c.clipRect(skia.Rect.MakeXYWH(xx-70,yy-80,70+(n-i-.5)*124,190))
            biscuit(c,xx,yy,124); c.restore()
    done(s)
    # 3 50 paise crash: bars made of biscuits
    s,c=new(); room(c,(120,14,40),(240,60,70)); 
    for cx,n,l,col in ((1110,10,'₹4.00',WHITE),(1560,6,'₹4.50',(255,222,40))):
        soft(c,cx,905,190,24)
        for i in range(n): biscuit(c,cx+8*math.sin(i*2.1),880-i*66,300,2*math.sin(i*1.7))
        fat(c,l,cx,1025,92,col,16,al='c')
    fat(c,'SIRF',90,270,130,WHITE); fat(c,'50 PAISE',90,430,140,(255,222,40)); fat(c,'SALE',90,650,130,WHITE); fat(c,'−40%',90,850,220,(255,222,40)); done(s)
    # 4 real footage + callout
    s,c=new(); vid(c,49349,1,0,3,.12,'r'); fat(c,'DAAM',1120,330,130,WHITE); fat(c,'YAAD HAI.',1120,470,130,WHITE); fat(c,'WAZAN?',1120,680,150,(255,222,40)); done(s)
    # 5 calculator per kg
    s,c=new(); room(c,(50,24,130),(150,90,250)); fat(c,'1 KILO KA',90,170,100,WHITE); fat(c,'ASLI DAAM',90,290,100,WHITE)
    for cx,h,v,l,col in ((560,250,'₹40','1994',WHITE),(1340,540,'₹91','2021',(255,222,40))):
        k=int(h/50); soft(c,cx,905,230,24)
        for i in range(k): 
            for j in (-1,1): biscuit(c,cx+j*118,880-i*50,226,j*1.5)
        fat(c,v,cx,880-k*50-50,130,col,al='c'); fat(c,l,cx,1025,72,WHITE,12,al='c')
    done(s)
    # 6 coin vs note of change
    s,c=new(); room(c,(12,90,60),(80,210,130)); 
    for cx,l,col,sub in ((520,'₹5',((255,226,120),(196,140,30)),'JEB SE NIKLA, HO GAYA'),(1400,'₹6',((226,232,240),(130,140,156)),'"CHHUTTA NAHI HAI"')):
        soft(c,cx,800,230,26); c.drawCircle(cx,500,250,lin(cx-250,250,cx+250,750,col)); c.drawCircle(cx,500,222,S(WHITE,8,.55)); 
        for q in range(60): c.drawCircle(cx+236*math.cos(q*math.pi/30),500+236*math.sin(q*math.pi/30),4,P((120,80,10),.5))
        text(c,l,cx,575,'xb',220,INK); fat(c,sub,cx,930,58,WHITE,14,al='c',maxw=820)
    c.drawLine(1190,290,1610,710,S(RED,34)); c.drawLine(1610,290,1190,710,S(RED,34)); done(s)
    sh=skia.Surface(1920,1640); d=sh.getCanvas(); d.clear(skia.Color(14,16,28))
    for i,q in enumerate(O): d.drawImageRect(q,skia.Rect.MakeXYWH(10+(i%2)*955,10+(i//2)*543,945,532),HQ)
    sh.makeImageSnapshot().save('final/ParleG-style-frames.png',skia.kPNG)
