exec(open('kit_m.py').read()); A8=lambda q,a:skia.Color(*[int(v) for v in q],int(a))
def grad(c,w,h,L): c.drawRect(R(0,0,w,h),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,0),(0,h)],[skia.Color(*q) for q in L])))
def sea(w,h,floor=.86,seed=4):
    """under the sea, painted"""
    s=skia.Surface(w,h); c=s.getCanvas(); TW.use(c); r=np.random.default_rng(seed); grad(c,w,h,[(120,236,240),(30,170,214),(14,104,176),(16,60,130)])
    for i in range(9): x=w*(.04+.115*i)+r.uniform(-30,30); q=skia.Path(); q.moveTo(x,-10); q.lineTo(x+r.uniform(50,120),-10); q.lineTo(x-w*.10+r.uniform(120,240),h); q.lineTo(x-w*.10-60,h); q.close(); c.drawPath(q,skia.Paint(AntiAlias=True,Color=A8((220,255,250),r.uniform(20,48)),MaskFilter=BL(14)))
    for k,(b,col) in enumerate((( .10,(24,92,150)),(.045,(20,112,150)))):
        P_=[(-60,h+60)]+[(w*i/9,h*(floor-b)-r.uniform(0,.10)*h*(1.2-k*.5)) for i in range(10)]+[(w+60,h+60)]; TW.shp(TW.sm(P_),col,8,-14,-14)
    P_=[(-80,h+80)]+[(w*i/8,h*floor+r.uniform(-14,14)) for i in range(9)]+[(w+80,h+80)]; TW.shp(TW.sm(P_),(250,214,140),12,0,-26)
    for i in range(26): x,y=r.uniform(0,w),r.uniform(h*floor+34,h); c.drawOval(R(x,y,r.uniform(14,40),r.uniform(6,12)),P((214,164,96)))
    for x,sz,col in ((.05,1.2,(250,96,110)),(.17,.8,(255,160,60)),(.86,1.25,(214,90,200)),(.965,.9,(255,120,90))):
        X=w*x; Y=h*floor+30
        for a in(-52,-28,-4,22,48): L_=sz*r.uniform(170,270); e=(X+L_*math.sin(math.radians(a)),Y-L_*math.cos(math.radians(a))); TW.limb([(X,Y),((X+e[0])/2+14,(Y+e[1])/2),e],34*sz,col,9)
    for x in(.11,.24,.79,.91): X=w*x; [TW.limb([(X+j*30,h*floor+40),(X+j*30-26,h*floor-90),(X+j*30+20,h*floor-190-30*(j%2)),(X+j*30-10,h*floor-280-40*(j%2))],22,((40,170,96),(90,200,90))[j%2],8) for j in range(3)]
    im=s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[...,:3]; im=pigment(warp(im.astype(np.float32),2.2,30,4),4,1.0,.7); f=rich(im,1.25,1.08); return np.clip(f*255,0,255).astype(np.uint8)
def beach(w,h):
    s=skia.Surface(w,h); c=s.getCanvas(); TW.use(c); r=np.random.default_rng(3); grad(c,w,h,[(70,176,240),(150,220,250),(255,240,206),(255,240,206)])
    for x,y,k in((.14,.13,1.2),(.52,.09,.9),(.84,.17,1.3)): [c.drawCircle(w*x+(i-2)*52*k,h*y-18*k*(i%2),(46+12*(i%3))*k,P((255,255,252),.95)) for i in range(5)]
    for i in range(16): X=-30+i*w/14; H_=r.uniform(.07,.20)*h; TW.box(X,h*.44-H_,w/16,H_+40,[(250,170,130),(150,196,230),(250,214,130),(200,170,224)][i%4],7,4); [c.drawRect(R(X+14+a*30,h*.44-H_+18+b*30,14,16),P((255,250,214))) for a in range(3) for b in range(int(H_/34))]
    TW.shp(TW.sm([(-80,h*.44),(w*.3,h*.435),(w*.7,h*.445),(w+80,h*.44),(w+80,h*.70),(w*.62,h*.665),(w*.34,h*.72),(-80,h*.69)]),(30,160,204),10,0,-30)
    for i in range(22): x,y=r.uniform(0,w),r.uniform(h*.47,h*.64); wl(c,[(x,y),(x+24,y-8),(x+50,y),(x+76,y-8)],6,(214,248,250),.9)
    TW.shp(TW.sm([(-90,h+90),(-90,h*.675),(w*.16,h*.70),(w*.34,h*.715),(w*.62,h*.66),(w+90,h*.69),(w+90,h+90)]),(255,218,140),0,0,0); wl(c,curve([(-90,h*.675),(w*.16,h*.70),(w*.34,h*.715),(w*.62,h*.66),(w+90,h*.69)],120)[0],24,(255,255,252)); [c.drawOval(R(r.uniform(0,w),r.uniform(h*.76,h),r.uniform(10,34),8),P((224,176,100))) for i in range(40)]
    im=s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[...,:3]; im=pigment(warp(im.astype(np.float32),2.2,30,4),4,1.0,.7); f=rich(im,1.22,1.06); return np.clip(f*255,0,255).astype(np.uint8)
def shark(c,x,y,s,flip=1,mouth=1.,look=(0,0),r=0):
    c.save(); c.translate(x,y); c.scale(s*flip,s); c.rotate(r); B=(86,132,170); W_=(238,244,246)
    TW.shp(TW.sm([(430,-20),(600,-190),(640,-170),(560,0),(640,150),(600,170),(420,60)]),B,13,-14,-14); TW.shp(TW.sm([(20,-190),(120,-390),(170,-380),(190,-160)]),B,13,-14,-10)
    TW.shp(TW.sm([(-420,-30),(-330,-190),(-90,-250),(190,-190),(440,-40),(450,40),(200,150),(-80,210),(-300,170),(-410,70)]),B,14,-30,-24); TW.shp(TW.sm([(-396,60),(-250,40),(20,70),(260,60),(400,30),(200,142),(-80,200),(-300,162)]),W_,0,0,0)
    TW.shp(TW.sm([(-40,120),(60,330),(110,320),(130,120)]),dk_(B,.88),12,-10,-10); [wl(c,[(20+q*44,-60),(6+q*44,0),(20+q*44,56)],10,(40,60,86)) for q in range(3)]
    m=TW.sm([(-392,54),(-250,30),(-110,24),(-140,110),(-240,150),(-350,124)]); c.drawPath(m,P((130,24,44))); c.save(); c.clipPath(m,True); [c.drawPath(TW.poly((-396+i*40,28),(-356+i*40,16),(-376+i*40,66)),P((255,255,255))) for i in range(8)]; [c.drawPath(TW.poly((-380+i*40,150),(-340+i*40,150),(-360+i*40,102)),P((255,255,255))) for i in range(7)]; c.restore(); c.drawPath(m,TW.ln(11))
    c.drawCircle(-230,-86,50,P(WH3)); c.drawCircle(-230,-86,50,TW.ln(11)); c.drawCircle(-230+16*look[0],-86+16*look[1],20,P(DK_)); TW.limb([(-292,-150),(-180,-160)],14,(40,60,86),0); c.restore()
def cable(c,P_,w=44):
    q,_=curve(P_,160); wl(c,q,w+18,(36,22,40)); wl(c,q,w,(255,190,40)); wl(c,q+np.float32([-w*.12,-w*.20]),w*.22,(255,238,170))
    [wl(c,[(q[i][0]-0,q[i][1]-w*.5),(q[i][0]+8,q[i][1]+w*.5)],7,(176,92,20)) for i in range(8,156,12)]
def cut(c,x,y,s,flip=1):
    c.save(); c.translate(x,y); c.scale(s*flip,s); [TW.limb([(0,(i-2)*14),(56,(i-2)*30),(96+12*(i%2),(i-2)*46)],11,((80,220,255),(255,90,120),(130,240,130),(255,150,250),(255,255,255))[i],6) for i in range(5)]; [c.drawCircle(98+12*(i%2),(i-2)*46,30,skia.Paint(AntiAlias=True,Color=A8((255,255,190),150),MaskFilter=BL(10))) for i in range(5)]; c.restore()
def spark(c,x,y,s):
    for i in range(10): a=i*.628; q=(1.,.6)[i%2]; c.drawLine(x+70*s*math.cos(a),y+70*s*math.sin(a),x+(70+110*q)*s*math.cos(a),y+(70+110*q)*s*math.sin(a),TW.ln(17*s,(60,24,40))); c.drawLine(x+70*s*math.cos(a),y+70*s*math.sin(a),x+(70+110*q)*s*math.cos(a),y+(70+110*q)*s*math.sin(a),TW.ln(9*s,(255,244,120)))
def bubbles(c,x,y,n,s,seed=1):
    r=np.random.default_rng(seed)
    for i in range(n): X,Y,q=x+r.uniform(-50,50)*s,y-i*62*s,r.uniform(10,28)*s; c.drawCircle(X,Y,q,P((220,250,255),.45)); c.drawCircle(X,Y,q,TW.ln(5*s,(255,255,255))); c.drawCircle(X-q*.3,Y-q*.3,q*.22,P(WH3))
def mask(c,x,y,s):
    """diving mask + snorkel over a face; same origin and scale as P1 (feet)"""
    G(c,x,y-1290*s,s); TW.limb([(250,600),(292,430),(284,230)],34,(255,150,40),10); g=TW.sm([(-206,470),(0,444),(206,470),(222,580),(150,664),(44,650),(0,612),(-44,650),(-150,664),(-222,580)]); c.drawPath(g,P((170,236,255),.38)); c.drawPath(g,skia.Paint(AntiAlias=True,Color=A8((40,14,24),255),Style=skia.Paint.kStroke_Style,StrokeWidth=44)); c.drawPath(g,skia.Paint(AntiAlias=True,Color=A8((255,90,60),255),Style=skia.Paint.kStroke_Style,StrokeWidth=26)); wl(c,[(-140,500),(-90,486)],14,WH3,.9); c.restore()
def router(c,x,y,s,r=0): G(c,x,y,s,r); [TW.limb([(q*90,-40),(q*120,-190)],20,(50,48,60),8) for q in(-1,1)]; TW.box(-150,-60,300,110,(60,58,72),12,22); [c.drawCircle(-90+i*46,0,13,P((255,60,50) if i<3 else (110,110,120))) for i in range(5)]; c.restore()
SEA=((.86,.98,1.06),(.10,.20,.24))
def under(im,w,h,rx,ry,rs,sx,sy,ss,cy,gap):
    def back(c): cable(c,[(-120,cy+70),(gap[0]*.5,cy+36),(gap[0],cy-10)],54*rs/.9); cable(c,[(gap[1],cy-14),((gap[1]+w)/2,cy+50),(w+140,cy+16)],54*rs/.9)
    im=post(im,back); im=fig(im,lambda c:shark(c,sx,sy,ss,1,1.,(-.8,.5)),(0,0,1),SEA,(w*.4,-200),2200)
    im=fig(im,lambda c:P1('raju',rx,ry,rs,.4,eyes='big',look=(.9,-.1),brow=-.9,mouth='O',hands=((-250,900),(330,850)),legs=False,blink=False,tilt=-4),(1,0,2),SEA,(w*.4,-200),2200)
    return im
def A_(w=2112,h=1188):
    im=sea(w,h); im=under(im,w,h,520,1290,.92,1480,520,.80,1040,(860,1290))
    def o(c): mask(c,520,1290,.92); cut(c,850,1010,1.15); cut(c,1300,1006,1.15,-1); spark(c,1075,1000,.95); bubbles(c,800,420,5,1.1); bubbles(c,1120,330,4,.8,5)
    return post(im,o)
def B_(w=2112,h=1188):
    im=beach(w,h); im=post(im,lambda c:(cable(c,[(1600,745),(1480,800),(1290,890),(1010,1010),(700,1130),(300,1240)],46),[wl(c,[(1530+i*8,700+i*22),(1590+i*10,684+i*22),(1660+i*6,704+i*22)],13,WH3,.95) for i in range(4)]))
    im=shadow(im,[(620,1110,250)],.4); im=fig(im,lambda c:P1('raju',620,1110,.70,.3,eyes='big',look=(.9,-.1),brow=-.5,mouth='O',hands=((-270,860),(330,640)),blink=False),(2,0,3),'noon',(1500,-200),1700)
    def o(c):
        router(c,430,790,.85,-10); G(c,1500,330,1,-3); TW.box(-420,-130,840,260,WHT_,15,26); T_('INTERNET',0,-12,120,(24,90,180)); T_('yahan se samundar mein',0,82,56,DK_); c.restore(); wl(c,[(1560,470),(1600,540),(1590,620)],20,(214,28,36)); TW.shp(TW.poly((1548,612),(1630,616),(1584,680)),(214,28,36),8,sh=False)
    return post(im,o)
if __name__=='__main__':
    a=A_(); cv2.imwrite('Sea-Style-Frame-A.jpg',done(a,'Raju: "Kaat diya isne |mera internet!"','Samundar ke neeche'),[1,95]); cv2.imwrite('Sea-Style-Frame-B.jpg',done(B_(),'Raju wire ke peeche |samundar tak| pahunch gaya.','Mumbai'),[1,95])
    # wide thumbnail
    im=sea(CW,CH); im=under(im,CW,CH,470,1400,1.02,1540,650,.82,1075,(900,1240))
    im=post(im,lambda c:(mask(c,470,1400,1.02),cut(c,890,1045,1.2),cut(c,1250,1041,1.2,-1),spark(c,1070,1030,1.0),bubbles(c,740,520,3,1.0)))
    im=cv2.resize(im,(W2,H2),interpolation=cv2.INTER_LANCZOS4); s_,s,c=sk(im); TW.use(c); c.scale(W2/1920,W2/1920); out2(c,'s1',1000,140,150,WH3,14); out2(c,'s2',1000,345,196,(255,216,40),17); f=F('Bold',30); q='OOPS MY BUSINESS'; w=f.measureText(q); c.drawRRect(skia.RRect.MakeRectXY(R(1920-w-90,1000,w+44,52),26,26),P(INK)); c.drawString(q,1920-w-68,1037,f,P(CRM)); s.flushAndSubmit(); cv2.imwrite('Sea-Thumbnail-YouTube.jpg',cv2.cvtColor(s_,cv2.COLOR_RGBA2BGR),[1,93])
    # vertical cover
    CW,CH=1188,2112; yy,xx=np.mgrid[0:CH,0:CW].astype(np.float32); _F.clear(); im=sea(CW,CH,.88,6); im=under(im,CW,CH,360,2010,.86,760,1000,.62,1740,(700,960)); im=post(im,lambda c:(mask(c,360,2010,.86),cut(c,690,1712,1.),cut(c,968,1710,1.,-1),spark(c,830,1690,.85),bubbles(c,110,1180,4,1.)))
    im=cv2.resize(im,(1080,1920),interpolation=cv2.INTER_AREA); s_,s,c=sk(im); TW.use(c); out2(c,'s1',540,470,150,WH3,13); out2(c,'s2',540,668,170,(255,216,40),15); f=F('Bold',30); w=f.measureText(q); c.drawRRect(skia.RRect.MakeRectXY(R(540-w/2-24,1616,w+48,52),26,26),P(INK)); c.drawString(q,540-w/2,1653,f,P(CRM)); s.flushAndSubmit(); cv2.imwrite('Sea-Cover-Instagram.jpg',cv2.cvtColor(s_,cv2.COLOR_RGBA2BGR),[1,94])
