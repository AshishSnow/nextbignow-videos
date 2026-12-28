"""plates, vehicles, phones, map world, camera for the Google Maps film (canvas 2112x1188, output 2560x1440)"""
exec(open('kit_n.py').read()); exec(open('frames_m.py').read().split("W2,H2=2560")[1].split("if __name__")[0].join(["W2,H2=2560",""]))
BLU=(50,120,240); JAM=(214,28,36); GO_=(70,196,96); WH3=(255,255,255)
def _chai(L='dusk'):
    n='chaig'; o=lay(n)
    if L=='dusk': out=base(n,0.); b0=out.copy(); out=ambient(out,o,b0,amb=(.66,.54,.70),sky=(1.,.70,.58))
    else: out=day(glass(o,base(n,0.,skyl('day',.62,9))),o,(1.02,1.02,.98),(1000,-300,900),(1.,.95,.8),.22)
    onq(out,o,'s',1000,190,(('RAMU CHAI WALE',116,136,(96,8,20),'Bold','c',.97),)); onq(out,o,'b',540,250,(('CHAI',110,106,DK_,'Bold'),('₹10',140,226,RED,'Bold'))); return out
def _ber(): o=lay('berlinc'); out=ambient(base('berlinc',0.),o,base('berlinc',0.),amb=(.74,.66,.86),sky=(1.02,.74,.80)); onq(out,o,'s',900,190,(('BÄCKEREI',138,144,(96,8,20),'Bold'),)); return out
_r=lambda n,**k:(lambda o:ambient(base(n,0.),o,base(n,0.),**k))(lay(n)); _d=lambda n,t=(1.03,1.02,.98):(lambda o:day(glass(o,base(n,0.,skyl('day',.60,9))),o,t,(1500,-200,1000),(1.,.95,.8),.22))(lay(n))
MK.clear(); MK.update(rd=lambda:_d('road'),jd=lambda:_d('roadj'),rn=lambda:_r('road',amb=(.50,.44,.80),sky=(.80,.46,.74)),jn=lambda:_r('roadj',amb=(.50,.44,.80),sky=(.80,.46,.74)),
 rk=lambda:_r('road',amb=(.78,.60,.68),sky=(1.08,.74,.60)),jk=lambda:_r('roadj',amb=(.78,.60,.68),sky=(1.08,.74,.60)),chai=lambda:_chai('day'),berlin=lambda:_ber(),mud=lambda:day(base('mud',0.,skyl('day',.60,9)),lay('mud'),(1.03,1.02,.96),(1500,-200,1000),(1.,.95,.8),.22),
 mudk=lambda:day(base('mud',0.,skyl('dusk',.60,14)),lay('mud'),(1.10,.92,.84),(1500,200,900),(1.,.66,.36),.34),mw=lambda:_mw(0),mwn=lambda:_mw(1),pok=lambda:_pok())
# ---------------------------------------------------------------- the city seen from above
MAIN=[(-120,640),(260,600),(620,650),(1000,700),(1380,640),(1740,560),(2240,600)]; SIDE=[(1000,700),(1130,900),(1330,1010),(1640,960),(1800,760),(1830,545)]
def curve(P_,n=400):
    P_=np.float32(P_); o=[]
    for i in range(len(P_)-1):
        a,b,d,e=P_[max(0,i-1)],P_[i],P_[i+1],P_[min(len(P_)-1,i+2)]
        for u in np.linspace(0,1,40,endpoint=False): o.append(.5*((2*b)+(d-a)*u+(2*a-5*b+4*d-e)*u*u+(-a+3*b-3*d+e)*u**3))
    o=np.array(o+[P_[-1]]); s=np.r_[0,np.cumsum(np.hypot(*np.diff(o,axis=0).T))]; q=np.linspace(0,s[-1],n); return np.stack([np.interp(q,s,o[:,k]) for k in(0,1)],1),s[-1]
CM,LM=curve(MAIN); CS,LS=curve(SIDE)
def at(C_,u): u=min(max(u,0),1)*(len(C_)-1); i=min(int(u),len(C_)-2); p=C_[i]+(C_[i+1]-C_[i])*(u-i); d=C_[min(i+3,len(C_)-1)]-C_[max(i-3,0)]; return p[0],p[1],math.degrees(math.atan2(d[1],d[0]))
def wl(c,pts,w,col,a=1.):
    p=skia.Path(); p.moveTo(*map(float,pts[0])); [p.lineTo(*map(float,q)) for q in pts[1:]]; c.drawPath(p,skia.Paint(AntiAlias=True,Color=skia.Color(*[int(q) for q in col],int(255*a)),Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join))
def _mw(night):
    s=skia.Surface(CW,CH); c=s.getCanvas(); TW.use(c); r=np.random.default_rng(11); c.clear(skia.Color(236,232,214)); bl=[(250,220,170),(196,228,170),(250,206,190),(198,220,244),(236,214,240),(252,232,160)]
    SR=[[(300,-60),(330,300),(260,600),(300,900),(260,1260)],[(700,-60),(680,300),(640,652),(720,940),(690,1260)],[(1390,-60),(1430,300),(1380,640)],[(1760,-60),(1720,300),(1740,560)],[(-60,250),(330,300),(680,300),(1100,250),(1430,300),(1720,300),(2200,240)],[(-60,960),(300,900),(720,940),(1130,900)],[(1050,-60),(1100,250),(1000,700)],[(1330,1010),(1300,1260)],[(1640,960),(1720,1100),(2200,1120)],[(1800,760),(2200,800)]]
    for i in range(26):
        for j in range(15): x,y=i*84+r.uniform(-10,10),j*84+r.uniform(-10,10); w,h=r.uniform(44,70),r.uniform(40,66); TW.box(x,y,w,h,bl[int(r.integers(0,6))],4,8)
    TW.shp(TW.sm([(60,20),(240,10),(250,200),(120,220),(40,140)]),(120,200,110),6); TW.shp(TW.sm([(1470,700),(1680,690),(1740,800),(1600,890),(1450,860)]),(110,196,106),6); TW.shp(TW.sm([(760,760),(900,770),(980,900),(1000,1080),(840,1120),(750,980)]),(120,190,236),6)
    for g_,w,col in((0,58,(70,50,60)),(0,48,(255,253,246))): [wl(c,curve(q,120)[0],w,col) for q in SR]
    for w,col in((92,(60,40,50)),(80,(255,253,246))): wl(c,CS,w-14,col); wl(c,CM,w+6,col)
    for x,y in((110,90),(180,150),(1530,760),(1640,790),(1570,840),(470,440),(860,160),(1240,460),(1900,980),(520,1080),(2000,420),(90,790)): TW.shp(TW.sm([(x-34,y),(x-20,y-34),(x+16,y-38),(x+36,y-4),(x+14,y+28),(x-22,y+26)]),(70,160,80),6,-8,-8)
    im=s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[...,:3]; im=pigment(warp(im.astype(np.float32),2.2,30,4),4,1.0,.7); f=rich(im,1.25,1.06)
    if night: f=f*np.float32([.62,.56,.86])
    return np.clip(f*255,0,255).astype(np.uint8)
def _pok():
    """inside a cloth pocket"""
    s=skia.Surface(CW,CH); c=s.getCanvas(); TW.use(c); c.clear(skia.Color(116,66,40))
    [c.drawLine(x,-10,x+260,CH+10,TW.ln(5,(134,80,50))) for x in range(-400,CW,46)]; TW.shp(TW.sm([(-60,-60),(CW+60,-60),(CW+60,190),(1500,250),(1056,270),(600,250),(-60,190)]),(166,102,62),14,0,-26); [c.drawLine(x,205+30*math.sin(math.pi*x/CW),x+40,205+30*math.sin(math.pi*(x+40)/CW),TW.ln(9,(250,214,150))) for x in range(20,CW,78)]
    im=s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[...,:3]; im=pigment(warp(im.astype(np.float32),2.2,30,4),4,1.0,.7).astype(np.uint8); o=lay('road'); return day(im,o,(1.04,1.,.94),(1056,620,760),(1.,.80,.45),.55)
# ---------------------------------------------------------------- phones on the map
def dotp(c,x,y,r=15,col=BLU): c.drawCircle(x+2,y+5,r+6,P((30,16,44),.35)); c.drawCircle(x,y,r+6,P(WH3)); c.drawCircle(x,y,r,P(col))
def route(c,C_,col,a=0.,b=1.,w=54,al=1.):
    i,j=int(a*(len(C_)-1)),int(b*(len(C_)-1))+1
    if j-i>1: wl(c,C_[i:j],w+12,(60,24,40),al*.9); wl(c,C_[i:j],w,col,al)
def cars_(c,C_,U,off=0,r=14,col=BLU):
    for k,u in enumerate(U):
        if 0<=u<=1: x,y,a=at(C_,u); n=(-math.sin(math.radians(a)),math.cos(math.radians(a))); o=((k%2)*2-1)*11+off; dotp(c,x+n[0]*o,y+n[1]*o,r,col)
def pinm(c,x,y,s,k=1.):
    if k>.02: pin(c,x,y,s*k)
def spd(c,x,y,s,v,mx,col,lab,k=1.):
    """speed dial"""
    if k<.02: return
    G(c,x,y,s*k); c.drawCircle(8,12,150,P((30,16,44),.4)); c.drawCircle(0,0,150,P(WHT_)); c.drawCircle(0,0,150,TW.ln(13)); [c.drawArc(R(-112,-112,224,224),180+i*60,60,False,skia.Paint(AntiAlias=True,Color=skia.Color(*q),Style=skia.Paint.kStroke_Style,StrokeWidth=30)) for i,q in enumerate((JAM,(250,180,40),GO_))]
    a=math.pi*(1-cl(v/mx)); c.drawLine(0,0,96*math.cos(a),-96*math.sin(a),TW.ln(16)); c.drawCircle(0,0,17,P(DK_)); T_(str(int(round(v))),0,86,84,col); T_(lab,0,126,34,DK_); c.restore()
def ph(c,x,y,s,r=0,k=1.,jam=0.,eta=None,face=None,t=0,note=None,mode=None,late=None):
    """big phone with a live map. jam 0..1 = how much of the road is red"""
    if k<.02: return
    G(c,x,y,s*k,r); c.drawRRect(skia.RRect.MakeRectXY(R(-184,-326,380,680),54,54),P((30,16,44),.35)); TW.box(-190,-340,380,680,(40,38,48),16,54,False); p=skia.Path().addRRect(skia.RRect.MakeRectXY(R(-164,-308,328,616),30,30)); c.save(); c.clipPath(p,True); c.drawRect(R(-170,-310,340,620),P((226,238,214)))
    for bx,by,bw,bh,q in((-150,-290,120,150,(250,232,190)),(60,-300,130,130,(198,226,240)),(-160,-60,110,170,(214,232,190)),(70,-80,120,150,(250,232,190)),(-150,190,130,130,(198,226,240)),(80,170,110,150,(190,224,170))): c.drawRRect(skia.RRect.MakeRectXY(R(bx,by,bw,bh),12,12),P(q))
    M,_=curve([(20,330),(10,180),(24,20),(-6,-140),(14,-330)],120); [wl(c,curve(q,30)[0],40,WH3) for q in([(-200,-110),(0,-100),(200,-120)],[(-200,150),(0,140),(200,150)])]; wl(c,M,64,WH3); wl(c,M,44,(90,200,110)); jam>.02 and wl(c,M[32:32+max(2,int(62*jam))],46,JAM)
    if eta: c.drawRRect(skia.RRect.MakeRectXY(R(-150,-292,300,118),22,22),P((24,110,60) if jam<.3 else (150,20,34))); T_(eta,0,-208,82 if len(eta)<7 else 62,WH3,280)
    if late: c.drawRRect(skia.RRect.MakeRectXY(R(-150,196,300,96),22,22),P(YEL)); T_(late,0,262,50,DK_,280)
    q=1+.12*math.sin(t*6); c.drawCircle(18,96,66*q,P(BLU,.22)); c.drawCircle(18,96,42,P(WH3)); c.drawCircle(18,96,31,P(BLU)); c.drawCircle(18,96,42,TW.ln(6)); c.restore(); c.drawPath(p,TW.ln(8)); c.restore()
def phf(c,x,y,s,r=0,eyes=(0,0),talk=0.,limbs=0.,k=1.,mood=0):
    """a little phone character: face on the glass"""
    G(c,x,y,s*k,r)
    if limbs: [TW.limb([(q*182,60),(q*250,30-60*limbs*math.sin(limbs*3)),(q*286,-60*limbs)],30,(40,38,48),8) for q in(-1,1)]
    TW.box(-190,-320,380,640,(40,38,48),16,54,False); TW.box(-162,-288,324,576,(150,220,250),8,30,False)
    for q in(-1,1): c.drawOval(R(q*70-46,-110,92,108),P((255,255,252))); c.drawOval(R(q*70-46,-110,92,108),TW.ln(9)); c.drawCircle(q*70+eyes[0]*20,-56+eyes[1]*22,17,P(DK_))
    [c.drawOval(R(q*112-26,30,52,30),P((244,140,130),.7)) for q in(-1,1)]; h=12+40*talk; m=TW.sm([(-54,60),(0,48-0*h),(54,60),(34,60+h),(0,66+h*1.1),(-34,60+h)]); c.drawPath(m,P((126,36,42))); c.drawPath(m,TW.ln(9)); c.restore()
# ---------------------------------------------------------------- vehicles, seen from the front
def scoot_f(c,x,y,s,col=(230,60,56),lean=0,on=1.):
    """scooter front, drawn over the rider. y = wheel bottom"""
    G(c,x,y,s,lean); TW.box(-40,-190,80,190,(48,44,54),11,38); TW.shp(TW.sm([(-150,-190),(-128,-430),(-70,-540),(70,-540),(128,-430),(150,-190),(90,-130),(-90,-130)]),col,13,-26,-10); TW.shp(TW.sm([(-66,-210),(0,-290),(66,-210),(52,-96),(-52,-96)]),dk_(col),11,-8,-8)
    TW.limb([(-250,-560),(-90,-548),(90,-548),(250,-560)],34,(60,56,66),10); [TW.limb([(q*250,-560),(q*300,-562)],44,(40,38,46),9) for q in(-1,1)]; [TW.limb([(q*180,-570),(q*230,-690)],14,(60,56,66),8) for q in(-1,1)]; [TW.shp(skia.Path().addCircle(q*238,-712,44),(180,214,232),10,-10,-8) for q in(-1,1)]
    on>0 and c.drawCircle(0,-470,110,skia.Paint(AntiAlias=True,Color=skia.Color(255,240,170,int(130*on)),MaskFilter=BL(30))); TW.shp(skia.Path().addCircle(0,-470,56),(255,246,196) if on>0 else (200,206,214),12,-10,-8); c.restore()
dk_=lambda q,k=.74:tuple(v*k for v in q)
def rider(c,kind,x,y,s,t,col=(230,60,56),lean=0,helmet=None,**k):
    """person sitting behind the handlebar"""
    c.save(); c.translate(x,y); c.rotate(lean); c.translate(-x,-y); P1(kind,x,y-60*s,s,t,**{**dict(legs=False,hands=((-268,812),(268,812))),**k})
    if helmet: G(c,x,y-60*s-1290*s,s); TW.shp(TW.sm([(-250,560),(-250,400),(-150,280),(0,250),(150,280),(250,400),(250,560),(214,470),(0,440),(-214,470)]),helmet,12,-24,-14); c.restore()
    c.restore(); scoot_f(c,x,y+30*s,s*.98,col,lean)
def car_f(c,x,y,s,col,kind=None,t=0,mouth='flat',lights=True,**k):
    G(c,x,y,s); [TW.box(q*215-48,-120,96,120,(44,42,50),11,22) for q in(-1,1)]; TW.shp(TW.sm([(-200,-330),(-150,-540),(-60,-576),(60,-576),(150,-540),(200,-330)]),col,13,-24,-14); w_=TW.sm([(-168,-344),(-130,-508),(0,-532),(130,-508),(168,-344)]); c.drawPath(w_,P((188,226,240)))
    if kind: c.save(); c.clipPath(w_,True); P1(kind,40,-196,.36,t,mouth=mouth,legs=False,**k); c.restore()
    c.drawPath(w_,TW.ln(11)); TW.shp(TW.sm([(-262,-300),(-190,-352),(190,-352),(262,-300),(270,-140),(236,-84),(-236,-84),(-270,-140)]),col,13,-26,-14); TW.box(-120,-190,240,62,(60,56,68),9,14); [c.drawLine(-100+i*40,-186,-100+i*40,-132,TW.ln(5,(150,150,160))) for i in range(6)]
    for q in(-1,1): lights and c.drawCircle(q*196,-222,86,skia.Paint(AntiAlias=True,Color=skia.Color(255,240,170,110),MaskFilter=BL(24))); TW.shp(skia.Path().addCircle(q*196,-222,40),(255,246,196),10,-6,-6); TW.shp(TW.sm([(q*262,-350),(q*320,-376),(q*324,-326),(q*264,-314)]),col,9,-6,-6)
    c.restore()
def car_s(c,x,y,s,col,t=0,flip=1,sink=0,r=0,win=True):
    """side view. y = ground"""
    c.save(); c.translate(x,y); c.scale(s*flip,s); c.rotate(r); c.translate(0,sink*40)
    TW.shp(TW.sm([(-330,-96),(-340,-210),(-250,-236),(-150,-370),(90,-376),(190,-246),(320,-214),(338,-96)]),col,13,-20,-16); [TW.shp(TW.poly(*q),(190,226,240),10,-8,-8) for q in(((-206,-240),(-128,-338),(-40,-340),(-40,-240)),((-8,-240),(-8,-340),(74,-342),(140,-240)))]; c.drawOval(R(290,-196,40,42),P((255,240,170))); c.drawOval(R(290,-196,40,42),TW.ln(8)); c.drawLine(-24,-232,-24,-110,TW.ln(7))
    for q in(-190,190):
        c.drawCircle(q,-66,66,P((44,42,50))); c.drawCircle(q,-66,66,TW.ln(10)); c.drawCircle(q,-66,28,P((210,214,220))); [c.drawLine(q,-66,q+44*math.cos(t+a),-66+44*math.sin(t+a),TW.ln(7,(210,214,220))) for a in(0,2.09,4.19)]
    c.restore()
def camera_(c,x,y,s): 
    G(c,x,y,s); TW.limb([(0,0),(0,-520)],26,(130,136,150),9); TW.limb([(0,-500),(120,-540)],22,(130,136,150),9); c.save(); c.translate(150,-560); c.rotate(14); TW.box(-90,-52,200,104,(240,240,236),11,18); TW.box(100,-40,54,80,(50,48,58),10,10); c.drawCircle(-54,-20,10,P((230,40,40))); c.restore(); c.restore()
def cross(c,x,y,r,k,w=52):
    if k>0: a=min(1,k*2); b=max(0,k*2-1); [c.drawLine(x-r,y-r,x-r+2*r*a,y-r+2*r*a,TW.ln(w+(q==0)*22,(255,255,255) if q==0 else JAM)) for q in(0,1)]; b>0 and [c.drawLine(x+r,y-r,x+r-2*r*b,y-r+2*r*b,TW.ln(w+(q==0)*22,(255,255,255) if q==0 else JAM)) for q in(0,1)]; c.drawLine(x-r,y-r,x-r+2*r*a,y-r+2*r*a,TW.ln(w,JAM))
def ringbox(c,x,y,s,op=1.,t=0):
    G(c,x,y,s); TW.shp(TW.poly((-170,-20),(170,-20),(150,130),(-150,130)),(176,24,60),13,-22,-14); h=lerp(20,190,op); TW.shp(TW.sm([(-170,-24),(-160,-h),(0,-h-26),(160,-h),(170,-24)]),(206,40,80),13,-18,-10); op>.4 and TW.shp(TW.sm([(-130,-34),(-122,-h+34),(0,-h+16),(122,-h+34),(130,-34)]),(255,226,214),8,sh=False); c.drawOval(R(-140,-44,280,46),P((255,226,214))); c.drawOval(R(-140,-44,280,46),TW.ln(9))
    if op>.4:
        c.drawCircle(0,-70,56,TW.ln(34)); c.drawCircle(0,-70,56,TW.ln(18,(255,200,50))); TW.shp(TW.poly((-44,-164),(-22,-196),(22,-196),(44,-164),(0,-116)),(150,224,250),9,-8,-6)
        for i in range(4): q=.5+.5*math.sin(t*7+i*1.7); a=i*1.57+.6; X,Y=130*math.cos(a),-170+100*math.sin(a); [c.drawLine(X-u*26*q,Y-v*26*q,X+u*26*q,Y+v*26*q,TW.ln(9,(255,255,255))) for u,v in((1,0),(0,1))]
    c.restore()
def cal(c,x,y,s,r,top,main,sub=None,k=1.,col=RED,red=False):
    if k<.02: return
    G(c,x,y,s*k,r); c.drawRRect(skia.RRect.MakeRectXY(R(-142,-172,300,360),18,18),P((30,16,44),.35)); TW.box(-150,-180,300,360,WHT_,12,18); TW.box(-150,-180,300,96,col,12,18); T_(top,0,-112,56,WH3,270); T_(main,0,10,88,DK_,260)
    if red: wl(c,curve([(-110,110),(-50,86),(20,120),(110,90)],40)[0],40,(60,24,40)); wl(c,curve([(-110,110),(-50,86),(20,120),(110,90)],40)[0],28,JAM)
    elif sub: T_(sub,0,120,60,col,260)
    [TW.limb([(q*80,-200),(q*80,-160)],16,(120,120,130),6) for q in(-1,1)]; c.restore()
def app(c,x,y,s,name,col,k=1.,t=0):
    if k<.02: return
    G(c,x,y,s*k); TW.box(-150,-250,300,500,(40,38,48),14,44,False); p=skia.Path().addRRect(skia.RRect.MakeRectXY(R(-128,-226,256,452),26,26)); c.save(); c.clipPath(p,True); c.drawRect(R(-130,-230,260,460),P((232,240,222))); c.drawRect(R(-130,-230,260,110),P(col)); T_(name,0,-152,58,WH3,230); [wl(c,q,26,WH3) for q in(((-140,20),(140,0)),((-30,-120),(-10,240)))]; c.restore(); c.drawPath(p,TW.ln(8)); pin(c,-14,60+8*math.sin(t*4),.6); T_('Google ka map',0,196,30,DK_,240); c.restore()
def confetti(c,t,n=60,seed=3,al=1.):
    r=np.random.default_rng(seed)
    for i in range(n): x=r.uniform(0,CW); y=(r.uniform(-CH,0)+t*r.uniform(260,520))%(CH*1.1)-40; q=(JAM,YEL,GO_,BLU,(255,130,190),(255,150,40))[i%6]; c.save(); c.translate(x+30*math.sin(t*3+i),y); c.rotate(t*200*r.uniform(-1,1)+i*40); c.drawRect(R(-13,-8,26,16*abs(math.cos(t*5+i))+3),P(q,al)); c.restore()
def splat(c,x,y,s,k,seed=1,col=(112,70,46)):
    if k<=0: return
    r=np.random.default_rng(seed); pts=[]; n=16
    for i in range(n): a=2*math.pi*i/n; q=(1. if i%2 else .80)*r.uniform(.85,1.10)*150*s*k; pts.append((x+q*math.cos(a),y+q*.8*math.sin(a)))
    TW.shp(TW.sm(pts),col,10,-14,-12)
def smoke(c,x,y,s,t,n=6,col=(90,86,100)):
    for i in range(n): u=(t*.7+i/n)%1; c.drawCircle(x+40*s*math.sin(i*2+t*2)*u,y-260*s*u,(20+62*u)*s,P(col,.62*(1-u)))
def coinp(c,x,y,s,ph_=0): q=max(.12,abs(math.cos(ph_))); G(c,x,y,s,0,q); c.drawCircle(0,0,150,P((255,200,60))); c.drawCircle(0,0,150,TW.ln(16)); T_('₹',0,66,190,(130,66,14)); c.restore()
def redroad(im,a,b,col=JAM,al=.80):
    """paint the real road surface from near a to far b (0 near ... 1 horizon)"""
    if b-a<.01: return im
    m=np.zeros((CH,CW),np.float32); y0,y1=lerp(1210,585,a),lerp(1210,585,b); X=lambda y,q:1056+q*(y-575)*1.05; cv2.fillPoly(m,[np.int32([(X(y0,-1),y0),(X(y0,1),y0),(X(y1,1),y1),(X(y1,-1),y1)])],1.); m=cv2.GaussianBlur(m,(0,0),5)[...,None]*al; g=im.astype(np.float32).mean(2,keepdims=True)/105; return np.clip(im*(1-m)+m*np.float32(col)*np.clip(g,.55,1.7),0,255).astype(np.uint8)
