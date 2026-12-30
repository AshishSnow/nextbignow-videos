exec(open('frames_s.py').read().split("if __name__=='__main__':")[0])
cv('rajun','raju',top=(120,170,236)); cv('malik','uncle',top=(250,240,214),leg=(250,240,214))
def studio(col,w,h,seed=6,cy=.55):
    s=skia.Surface(w,h); c=s.getCanvas(); TW.use(c); c.clear(skia.Color(*col)); n=22; m=max(w,h)
    for i in range(0,n,2): a,b=2*math.pi*i/n,2*math.pi*(i+1)/n; c.drawPath(TW.poly((w/2,h*cy),(w/2+1.3*m*math.cos(a),h*cy+1.3*m*math.sin(a)),(w/2+1.3*m*math.cos(b),h*cy+1.3*m*math.sin(b))),P(tuple(min(255,q*1.13+8) for q in col)))
    im=s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[...,:3]; im=pigment(warp(im.astype(np.float32),2.2,30,seed),seed,1.0,.7); return np.clip(rich(im,1.15,1.04)*255,0,255).astype(np.uint8)
def oct82(c,x,y,s,r=0,hole=1.,back=None):
    """October 1582 wall page: 1-4, a torn hole, 15-31 (1 Oct 1582 was a Monday)"""
    G(c,x,y,s,r); W,H=840,820; c.drawRect(R(-W/2+16,-H/2+20,W,H),P((30,16,44),.35)); hp=TW.sm([(58,-150),(70,-206),(190,-190),(300,-208),(392,-196),(398,-120),(392,-40),(398,22),(280,34),(150,20),(0,36),(-150,20),(-290,34),(-392,20),(-398,-40),(-390,-92),(-260,-80),(-120,-94),(20,-84),(56,-100)])
    if hole>0: c.save(); c.clipPath(hp,skia.ClipOp.kDifference,True)
    TW.box(-W/2,-H/2,W,H,(255,250,234),16,16); c.save(); c.clipRect(R(-W/2,-H/2,W,170)); TW.box(-W/2,-H/2,W,200,(222,52,56),16,16); c.restore(); c.drawLine(-W/2,-H/2+170,W/2,-H/2+170,TW.ln(12)); T_('OCTOBER 1582',0,-H/2+118,92,WH3,760)
    for d in range(1,32): i=d-1; X,Y=-342+(i%7)*114,-150+(i//7)*118; ((d<5 or d>14) or hole<=0) and T_(str(d),X,Y+20 if d<5 else Y+20,64,DK_ if (i%7)<6 else RED)
    if hole>0: c.restore(); c.drawPath(hp,TW.ln(26,(255,250,234))); c.drawPath(hp,TW.ln(10))
    for q in(-1,1): TW.limb([(q*250,-H/2-40),(q*250,-H/2+40)],26,(150,154,170),9)
    c.restore()
def page(c,x,y,s,r,n): G(c,x,y,s,r); TW.box(-70,-80,140,160,(255,250,234),10,8); c.drawRect(R(-64,-74,128,34),P((222,52,56))); T_(str(n),0,50,84,DK_); c.restore()
def thief(c,x,y,s,ph=0.,flip=1,sack=True,r=0,look=(.5,-.2)):
    """the 11 minutes: an alarm clock with a robber mask and a sack of dates"""
    c.save(); c.translate(x,y); c.scale(s*flip,s); c.rotate(r)
    a=math.sin(ph*math.pi*2); [TW.limb([(q*60,150),(q*70+q*a*70,230),(q*60+q*a*120,300-26*max(0,q*a))],34,(60,50,80),11) for q in(-1,1)]; [TW.shp(TW.sm([(q*60+q*a*120-34,300-26*max(0,q*a)),(q*60+q*a*120+58,292-26*max(0,q*a)),(q*60+q*a*120+60,330-26*max(0,q*a)),(q*60+q*a*120-34,330-26*max(0,q*a))]),(214,40,60),9) for q in(-1,1)]
    if sack: [page(c,-250+dx,-150+dy,.72,rr,n) for dx,dy,rr,n in((-70,-20,-24,7),(50,-34,14,9),(-10,-60,-4,12))]; TW.shp(TW.sm([(-330,-110),(-170,-130),(-110,40),(-160,180),(-340,190),(-410,60)]),(176,122,70),14,-26,-20); T_('10',-300,40,92,WH3,150),T_('DIN',-300,112,62,WH3,150)
    [TW.shp(skia.Path().addCircle(q*110,-160,56),(255,190,40),13) for q in(-1,1)]; TW.limb([(0,-170),(0,-214)],22,(150,154,170),9); c.drawCircle(0,0,196,P((214,52,56))); c.drawCircle(0,0,196,TW.ln(15)); c.drawCircle(0,0,158,P((255,250,234))); c.drawCircle(0,0,158,TW.ln(10)); [c.drawLine(130*math.cos(q),130*math.sin(q),148*math.cos(q),148*math.sin(q),TW.ln(9)) for q in np.arange(12)*math.pi/6]
    m=TW.sm([(-170,-70),(0,-54),(170,-70),(172,4),(90,26),(0,0),(-90,26),(-172,4)]); c.drawPath(m,P((40,26,60))); c.drawPath(m,TW.ln(9)); [TW.shp(TW.poly((-166,-40),(-250,-76+q),(-238,-20+q)),(40,26,60),8,sh=False) for q in(0,40)]
    for q in(-1,1): c.drawCircle(q*70,-26,34,P(WH3)); c.drawCircle(q*70,-26,34,TW.ln(7)); c.drawCircle(q*70+14*look[0],-26+14*look[1],14,P(DK_))
    g=TW.sm([(-70,54),(0,76),(76,46),(50,112),(-30,116)]); c.drawPath(g,P((255,255,255))); c.drawPath(g,TW.ln(9)); [c.drawLine(-40+i*28,62,-36+i*26,112,TW.ln(5)) for i in range(4)]
    if sack: TW.limb([(-150,70),(-190,-10),(-222,-104)],30,(60,50,80),10); c.drawCircle(-222,-108,30,P(WH3)); c.drawCircle(-222,-108,30,TW.ln(9))
    TW.limb([(170,60),(250,10+40*a),(300,-50+30*a)],30,(60,50,80),10); c.drawCircle(306,-58+30*a,30,P(WH3)); c.drawCircle(306,-58+30*a,30,TW.ln(9)); c.restore()
def nightcap(c):
    TW.shp(TW.sm([(-196,330),(-120,190),(60,130),(230,170),(330,330),(300,352),(210,280),(196,340),(0,300)]),(70,120,220),13,-16,-14); TW.limb([(-196,338),(0,306),(196,338)],52,(255,255,250),11); c.drawCircle(318,356,40,P((255,255,250))); c.drawCircle(318,356,40,TW.ln(10))
def hd(c,kind,x,y,s,t,tilt,f):
    ph=t*2.1+sum(map(ord,kind)); br=6*math.sin(ph); c.save(); c.translate(x,y); c.scale(s,s); c.translate(0,-1290+br); c.translate(0,800); c.rotate(tilt+1.2*math.sin(ph*.7)); c.translate(0,-800+br*.5); f(c); c.restore()
def lens(c,x,y,s,r): G(c,x,y,s,r); TW.limb([(90,90),(230,240)],50,(176,92,20),13); c.drawCircle(0,0,130,P((190,240,255),.55)); c.drawCircle(0,0,130,TW.ln(46)); c.drawCircle(0,0,130,TW.ln(26,(255,190,40))); wl(c,[(-70,-40),(-30,-80)],14,WH3,.9); c.restore()
def bed(c,w,y): TW.shp(TW.sm([(-80,y+30),(w*.2,y-20),(w*.5,y+20),(w+80,y),(w+80,y+700),(-80,y+700)]),(90,150,236),15,0,-30); [c.drawCircle(80+i*170+(j%2)*80,y+120+j*120,20,P((255,226,120))) for i in range(16) for j in range(5)]
def raju(c,x,y,s,**k): P1('rajun',x,y,s,.4,**{**dict(eyes='big',look=(.9,-.1),brow=-1.,mouth='O',hands=((-260,820),(270,820)),legs=False,blink=False),**k}); hd(c,'rajun',x,y,s,.4,k.get('tilt',0),nightcap)
def A_(w=2112,h=1188):
    im=cv2.imread if 0 else np.load('work/pl_bed.npy'); im=cv2.GaussianBlur(im,(0,0),5); im=post(im,lambda c:oct82(c,1060,440,.80,-2)); im=fig(im,lambda c:raju(c,480,1330,.92,tilt=-4),(1,0,2),'day',(1500,200),1700)
    im=fig(im,lambda c:P1('malik',1730,1330,.90,.7,eyes='dot',look=(-.9,.1),brow=.9,mouth='open',hands=((-330,800),(250,1080)),legs=False,flip=-1) if 0 else P1('malik',1730,1330,.90,.7,eyes='dot',look=(-.9,.1),brow=.9,mouth='open',hands=((-330,800),(250,1080)),legs=False),(2,0,2),'day',(1500,200),1700)
    return post(im,lambda c:(bed(c,1010,1010),bub(c,'Poora|kiraya do!',1740,250,84,(-10,120),WH3,1.)))
def B_(w=2112,h=1188):
    im=post(np.load('work/pl_rd.npy') if os.path.exists('work/pl_rd.npy') else studio((250,190,70),w,h),lambda c:None); im=shadow(im,[(1420,1090,300),(480,1120,260)],.4)
    im=fig(im,lambda c:thief(c,1440,790,1.0,.25),(1,0,3),'noon',(1500,-200),1700); im=fig(im,lambda c:P1('raju',470,1130,.72,.3,eyes='big',look=(.9,-.1),brow=.8,mouth='open',hands=((-260,860),(330,700)),walk=1.2,blink=False,tilt=5),(2,0,3),'noon',(1500,-200),1700)
    def o(c): lens(c,790,640,.95,-20); [page(c,x,y,.8,r,n) for x,y,r,n in((980,500,-20,5),(800,960,24,8),(1010,930,-14,14))]; G(c,1700,300,1.,4); TW.box(-210,-86,420,172,(255,216,40),14,22); T_('11 MINUTE',0,30,84,DK_,380); c.restore()
    return post(im,o)
def pill(c,x,y,q='OOPS MY BUSINESS'): f=F('Bold',30); w=f.measureText(q); c.drawRRect(skia.RRect.MakeRectXY(R(x-w/2-24,y,w+48,52),26,26),P(INK)); c.drawString(q,x-w/2,y+37,f,P(CRM))
if __name__=='__main__':
    cv2.imwrite('Din-Style-Frame-A.jpg',done(A_(),'"Poore mahine ka |kiraya do!"',''),[1,95]); cv2.imwrite('Din-Style-Frame-B.jpg',done(B_(),'Chor nikla sirf |gyarah minute.',''),[1,95])
    im=studio((255,170,60),CW,CH,cy=.62); im=post(im,lambda c:oct82(c,1130,850,.80,-3)); im=fig(im,lambda c:raju(c,430,1420,1.02,tilt=-4),(1,0,4),'day',(1500,200),1700); im=fig(im,lambda c:thief(c,1740,810,.98,.25),(2,0,4),'day',(1500,200),1700)
    im=cv2.resize(im,(W2,H2),interpolation=cv2.INTER_LANCZOS4); s_,s,c=sk(im); TW.use(c); c.scale(W2/1920,W2/1920); out2(c,'d1',1130,150,140,WH3,14); out2(c,'d2',1130,340,170,(255,216,40),16); pill(c,1700,1006); s.flushAndSubmit(); cv2.imwrite('Din-Thumbnail-YouTube.jpg',cv2.cvtColor(s_,cv2.COLOR_RGBA2BGR),[1,94])
    CW,CH=1188,2112; yy,xx=np.mgrid[0:CH,0:CW].astype(np.float32); _F.clear(); im=studio((64,170,230),CW,CH,cy=.5); im=post(im,lambda c:oct82(c,594,1130,.98,-3)); im=fig(im,lambda c:raju(c,320,2130,.74,tilt=-4),(1,0,4),'day',(1500,200),1700); im=fig(im,lambda c:thief(c,900,1470,.74,.25),(2,0,4),'day',(1500,200),1700)
    im=cv2.resize(im,(1080,1920),interpolation=cv2.INTER_AREA); s_,s,c=sk(im); TW.use(c); out2(c,'d1',540,350,190,WH3,15); out2(c,'d2',540,560,164,(255,216,40),15); pill(c,760,1610); s.flushAndSubmit(); cv2.imwrite('Din-Cover-Instagram.jpg',cv2.cvtColor(s_,cv2.COLOR_RGBA2BGR),[1,94])
