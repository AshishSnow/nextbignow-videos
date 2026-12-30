"""props + plates for the undersea cable film; every shot works wide (2112x1188) and tall (1188x2112)"""
exec(open('frames_s.py').read().split("if __name__=='__main__':")[0]); VERT=False
X=lambda a,b:b if VERT else a
cv('boss','uncle',top=(52,64,110),hc=(150,96,50),sk=(250,206,176),leg=(40,46,70),hair='long',mous=0); C_['boss'].pop('mous',None); C_['boss']['hair']='messy'
cv('rajut','raju',top=(250,250,246)); cv('isl','girl',top=(255,150,60),hc=(40,28,30),sk=(176,112,76)); cv('isl2','boy',top=(90,190,110),cap=(255,210,60),sk=(176,112,76)); cv('capt','uncle',top=(250,250,246),hair='cap',cap=(40,70,150),leg=(40,60,120)); cv('eng','boy',top=(255,140,40),cap=(255,210,50),leg=(60,70,110))
def finish(s,sat=1.24,con=1.07,sd=4): im=s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[...,:3]; im=pigment(warp(im.astype(np.float32),2.2,30,sd),sd,1.0,.7); return np.clip(rich(im,sat,con)*255,0,255).astype(np.uint8)
def waves(c,w,y,h,col=(30,160,204),seed=3,n=9,amp=14):
    r=np.random.default_rng(seed); TW.shp(TW.sm([(-80,y+r.uniform(-amp,amp))]+[(w*i/n,y+r.uniform(-amp,amp)) for i in range(1,n)]+[(w+80,y),(w+80,h+80),(-80,h+80)]),col,10,0,-20)
def ripples(c,w,y0,y1,n=24,seed=5):
    r=np.random.default_rng(seed); [wl(c,[(x,y),(x+24,y-8),(x+50,y),(x+76,y-8)],6,(214,248,250),.85) for x,y in zip(r.uniform(0,w,n),r.uniform(y0,y1,n))]
def clouds(c,w,h,L): [[c.drawCircle(w*x+(i-2)*52*k,h*y-18*k*(i%2),(46+12*(i%3))*k,P((255,255,252),.95)) for i in range(5)] for x,y,k in L]
def surf(w,h,wy=.46):
    """open sea cut open: sky, waterline, deep water, sea floor"""
    s=skia.Surface(w,h); c=s.getCanvas(); TW.use(c); grad(c,w,h,[(70,176,240),(170,228,250),(255,240,206),(255,240,206)]); clouds(c,w,h,((.12,.08,1.1),(.62,.06,.9),(.90,.13,1.2))); c.save(); y=h*wy
    waves(c,w,y,h,(30,166,212)); c.drawRect(R(0,y+30,w,h),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,y),(0,h)],[skia.Color(40,190,226),skia.Color(18,96,170),skia.Color(16,60,130)]))); ripples(c,w,y+10,y+60,12); c.restore()
    r=np.random.default_rng(2); TW.shp(TW.sm([(-60,h+60)]+[(w*i/8,h*.88-r.uniform(0,.05)*h) for i in range(9)]+[(w+60,h+60)]),(24,92,150),8); TW.shp(TW.sm([(-80,h+80)]+[(w*i/8,h*.91+r.uniform(-10,10)) for i in range(9)]+[(w+80,h+80)]),(250,214,140),12,0,-20); return finish(s)
def ocean(w,h):
    """top view sea for the cable web"""
    s=skia.Surface(w,h); c=s.getCanvas(); TW.use(c); grad(c,w,h,[(40,176,214),(24,130,196),(20,96,170)]); r=np.random.default_rng(8)
    [wl(c,[(x,y),(x+30,y-10),(x+62,y),(x+94,y-10)],7,(120,214,236),.55) for x,y in zip(r.uniform(0,w,70),r.uniform(0,h,70))]; return finish(s)
def isle(w,h):
    s=skia.Surface(w,h); c=s.getCanvas(); TW.use(c); grad(c,w,h,[(70,176,240),(170,228,250),(255,236,196),(255,236,196)]); clouds(c,w,h,((.16,.10,1.1),(.82,.08,1.))); y=h*.52; waves(c,w,y,h,(30,176,204)); ripples(c,w,y+30,h*.72,18)
    TW.shp(TW.sm([(w*.03,h*.86),(w*.10,h*.70),(w*.32,h*.62),(w*.62,h*.63),(w*.80,h*.72),(w*.88,h*.88),(w*.5,h*1.0)]),(255,222,146),12,0,-24); TW.shp(TW.sm([(w*.12,h*.74),(w*.22,h*.60),(w*.44,h*.55),(w*.64,h*.60),(w*.74,h*.72),(w*.44,h*.77)]),(96,196,96),11,-20,-20)
    for px,py,k in((.17,.70,1.1),(.27,.62,.9),(.69,.68,1.2)):
        x0,y0=w*px,h*py; TW.limb([(x0,y0),(x0+26*k,y0-120*k),(x0+16*k,y0-240*k)],26*k,(170,112,66),9); [TW.shp(TW.sm([(x0+16*k,y0-240*k),(x0+16*k+math.cos(a)*90*k,y0-250*k+math.sin(a)*70*k-26*k),(x0+16*k+math.cos(a)*170*k,y0-236*k+math.sin(a)*110*k),(x0+16*k+math.cos(a)*84*k,y0-222*k+math.sin(a)*70*k)]),(52,166,84),8,-4,-4) for a in(-2.7,-2.0,-1.1,-.4,.25,2.9)]
    for px,py,k,col in((.38,.66,1.,(250,140,110)),(.52,.65,.9,(120,190,220))): x0,y0=w*px,h*py; TW.box(x0-70*k,y0-90*k,140*k,96*k,col,9,6); TW.shp(TW.poly((x0-100*k,y0-86*k),(x0,y0-180*k),(x0+100*k,y0-86*k)),(230,186,104),9); TW.box(x0-18*k,y0-54*k,36*k,58*k,(110,66,44),7,4)
    return finish(s)
def tube(w,h):
    """inside the cable"""
    s=skia.Surface(w,h); c=s.getCanvas(); TW.use(c); c.clear(skia.Color(18,20,60)); m=max(w,h)
    for i,(q,col) in enumerate(((1.05,(96,54,30)),(.90,(150,150,166)),(.76,(226,134,60)),(.60,(40,44,110)),(.50,(22,24,74)))): c.drawCircle(w/2,h/2,m*.62*q,P(col)); c.drawCircle(w/2,h/2,m*.62*q,TW.ln(12))
    return finish(s,1.15,1.05)
def sky_(w,h):
    s=skia.Surface(w,h); c=s.getCanvas(); TW.use(c); grad(c,w,h,[(28,28,90),(50,70,160),(120,120,210)]); r=np.random.default_rng(1); [c.drawCircle(x,y,q,P((255,250,214))) for x,y,q in zip(r.uniform(0,w,70),r.uniform(0,h*.8,70),r.uniform(2,8,70))]; TW.shp(skia.Path().addCircle(w*.5,h*1.0+max(w,h)*.55,max(w,h)*.66),(40,140,214),14,0,-40); [TW.shp(TW.sm([(w*a,h*b),(w*(a+.10),h*(b-.04)),(w*(a+.17),h*(b+.03)),(w*(a+.06),h*(b+.09))]),(96,190,100),9) for a,b in((.18,.94),(.46,.93),(.70,.96))]; return finish(s)
def deck(w,h):
    s=skia.Surface(w,h); c=s.getCanvas(); TW.use(c); grad(c,w,h,[(70,176,240),(190,232,250),(255,240,206),(255,240,206)]); clouds(c,w,h,((.2,.12,1.1),(.76,.10,1.2))); waves(c,w,h*.50,h); ripples(c,w,h*.52,h*.62,14); c.drawRect(R(-10,h*.66,w+20,h),P((206,130,80))); [c.drawLine(-10,h*.66+i*h*.07,w+10,h*.66+i*h*.07,TW.ln(8,(150,86,50))) for i in range(6)]; [TW.limb([(x,h*.67),(x,h*.52)],20,(250,250,246),9) for x in np.arange(60,w+80,260)]; TW.limb([(-20,h*.53),(w+20,h*.53)],20,(250,250,246),9); return finish(s)
def studio(col,w,h,seed=6):
    s=skia.Surface(w,h); c=s.getCanvas(); TW.use(c); c.clear(skia.Color(*col)); n=22; m=max(w,h)
    for i in range(0,n,2): a,b=2*math.pi*i/n,2*math.pi*(i+1)/n; p=TW.poly((w/2,h*.55),(w/2+1.3*m*math.cos(a),h*.55+1.3*m*math.sin(a)),(w/2+1.3*m*math.cos(b),h*.55+1.3*m*math.sin(b))); c.drawPath(p,P(tuple(min(255,q*1.14+8) for q in col)))
    return finish(s,1.1,1.03,seed)
PR=dict(sea=sea,surf=surf,ocean=ocean,isle=isle,tube=tube,space=sky_,deck=deck,beach=beach,sy=lambda w,h:studio((250,190,70),w,h),sr=lambda w,h:studio((236,96,84),w,h),sg=lambda w,h:studio((84,190,140),w,h),sb=lambda w,h:studio((80,160,226),w,h))
_BV={}
def BP(n,cx=1056,cy=594,z=1.,blur=0,dim=1.):
    """plate for the current orientation; photo-like sets get a tall crop"""
    k=(n,cx,cy,z,blur,dim,VERT)
    if k not in _BV:
        if n in PR:
            f=f'work/pr_{n}_{int(VERT)}.npy'
            if not os.path.exists(f): np.save(f,PR[n](CW,CH))
            im=np.load(f); s=z; x0,y0=CW/2+(cx-1056)*CW/2112,CH/2+(cy-594)*CH/1188
        else: im=np.load(f'work/pl_{n}.npy'); s=(1.7778 if VERT else 1.)*z; x0,y0=cx,cy
        h_,w_=im.shape[:2]; x0=min(max(x0,CW/2/s),w_-CW/2/s); y0=min(max(y0,CH/2/s),h_-CH/2/s); im=cv2.warpAffine(im,np.float32([[s,0,CW/2-x0*s],[0,s,CH/2-y0*s]]),(CW,CH),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
        if blur: im=cv2.GaussianBlur(im,(0,0),blur)
        if dim!=1: im=cv2.convertScaleAbs(im,alpha=dim)
        if len(_BV)>16: _BV.pop(next(iter(_BV)))
        _BV[k]=im
    return _BV[k]
def hd(c,kind,x,y,s,t,tilt,f):
    """draw something stuck to the head of P1 (same breathing and tilt)"""
    ph=t*2.1+sum(map(ord,kind)); br=6*math.sin(ph); c.save(); c.translate(x,y); c.scale(s,s); c.translate(0,-1290+br); c.translate(0,800); c.rotate(tilt+1.2*math.sin(ph*.7)); c.translate(0,-800+br*.5); f(c); c.restore()
def mask_(c):
    TW.limb([(250,600),(292,430),(284,230)],34,(255,150,40),10); g=TW.sm([(-206,470),(0,444),(206,470),(222,580),(150,664),(44,650),(0,612),(-44,650),(-150,664),(-222,580)]); c.drawPath(g,P((170,236,255),.38)); c.drawPath(g,TW.ln(44)); c.drawPath(g,TW.ln(26,(255,90,60))); wl(c,[(-140,500),(-90,486)],14,WH3,.9)
def tie(): c=TW.c; TW.shp(TW.poly((-26,830),(26,830),(16,866),(-16,866)),(214,40,60),8); TW.shp(TW.poly((-16,866),(16,866),(38,1060),(0,1110),(-38,1060)),(214,40,60),9)
def diver(c,x,y,s,h,tilt=0,**k): P1('raju',x,y,s,h,**{**dict(legs=False,tilt=tilt,blink=False,eyes='big',brow=-.3),**k}); hd(c,'raju',x,y,s,h,tilt,mask_)
def laptop(c,x,y,s,h,inner,r=0):
    G(c,x,y,s,r); TW.box(-470,-330,940,620,(60,58,72),16,34); p=skia.Path().addRRect(skia.RRect.MakeRectXY(R(-430,-292,860,540),16,16)); c.save(); c.clipPath(p,True); inner(c); c.restore(); c.drawPath(p,TW.ln(9)); TW.shp(TW.poly((-470,290),(470,290),(600,400),(-600,400)),(150,152,168),14); c.restore()
def office(c,h,mouth='smile',talk=False,frozen=False,**k):
    c.drawRect(R(-440,-300,900,600),P((214,206,226))); TW.box(-380,-260,300,300,(150,190,226),9,8); [TW.box(-360+i*70,-90-i%2*60,54,140+i%2*60,(120,130,160),6,3) for i in range(4)]; c.drawLine(-230,-260,-230,40,TW.ln(9)); [c.drawLine(-360+i*46,-230+(i*37)%90,-372+i*46,-190+(i*37)%90,TW.ln(5,(240,250,255))) for i in range(6)]; TW.box(232,-262,188,96,(250,214,120),8,8); T_('LONDON',326,-200,40)
    P1('boss',40,560,.80,h,mouth=mouth,talk=talk,legs=False,front=tie,**k)
def spinner(c,x,y,r,t,col=WH3):
    for i in range(12): a=i*math.pi/6; u=((i/12-t*1.1)%1); c.drawLine(x+r*.55*math.cos(a),y+r*.55*math.sin(a),x+r*math.cos(a),y+r*math.sin(a),TW.ln(r*.20,DK_)); c.drawLine(x+r*.55*math.cos(a),y+r*.55*math.sin(a),x+r*math.cos(a),y+r*math.sin(a),TW.ln(r*.13,col,int(70+185*u)))
def rout(c,x,y,s,t,r=0,on=False,face=None):
    G(c,x,y,s,r); [TW.limb([(q*110,-60),(q*150,-230)],24,(50,48,60),9) for q in(-1,1)]; TW.box(-200,-80,400,180,(66,64,82),14,30); [c.drawCircle(-120+i*60,60,14,P((90,240,120) if on else (255,60,50) if int(t*4+i)%2 else (120,40,40))) for i in range(5)]
    if face: [(c.drawCircle(q*70,-24,30,P(WH3)),c.drawCircle(q*70,-24,30,TW.ln(7)),c.drawCircle(q*70+face[0]*10,-24+face[1]*10,12,P(DK_))) for q in(-1,1)]; c.drawPath(TW.sm([(-24,26),(0,14),(24,26)],False),TW.ln(8))
    c.restore()
def sat(c,x,y,s,r=0,look=(0,.5),sad=True):
    G(c,x,y,s,r); [(TW.box(q*210-120,-60,240,120,(60,110,210),12,8),[c.drawLine(q*210-120+i*60,-60,q*210-120+i*60,60,TW.ln(6,(160,200,250))) for i in range(1,4)]) for q in(-1,1)]; TW.box(-86,-100,172,200,(240,240,236),13,18); [(c.drawCircle(q*34,-30,24,P(WH3)),c.drawCircle(q*34,-30,24,TW.ln(7)),c.drawCircle(q*34+8*look[0],-30+8*look[1],9,P(DK_))) for q in(-1,1)]; c.drawPath(TW.sm([(-26,46),(0,30 if sad else 58),(26,46)],False),TW.ln(9)); TW.limb([(0,-100),(0,-160)],12,(150,150,160),7); TW.shp(TW.sm([(-60,-190),(60,-190),(30,-150),(-30,-150)]),(230,70,60),9); c.restore()
def ship(c,x,y,s,flip=1,col=(214,60,56),lab='',kind='cargo'):
    c.save(); c.translate(x,y); c.scale(s*flip,s)
    if kind=='cargo': [TW.box(-330+i*110,-190-(j*84),104,80,[(240,180,50),(80,150,220),(90,190,110),(240,120,60)][(i+j*3)%4],9,4) for j in range(2) for i in range(5)]
    else: TW.box(-300,-150,240,110,(250,250,246),10,8); TW.shp(skia.Path().addCircle(-60,-130,90),(255,190,40),12); c.drawCircle(-60,-130,56,TW.ln(9,(176,92,20))); c.drawCircle(-60,-130,24,P(DK_)); TW.limb([(300,-60),(420,-230),(470,-210)],26,(255,150,40),10)
    TW.box(240 if kind=='cargo' else 90,-300,150,270,(250,250,246),11,8); [TW.box((262 if kind=='cargo' else 112)+i*54,-270,40,40,(120,190,226),7,6) for i in range(2)]; TW.shp(TW.sm([(-460,-70),(-300,-40),(300,-40),(500,-110),(400,110),(-360,110)]),col,14,-20,-16); c.save(); c.scale(flip,1); lab and T_(lab,0,56,70,WH3,560); c.restore(); c.restore()
def chain(c,x0,y0,x1,y1): 
    n=max(2,int(math.hypot(x1-x0,y1-y0)/34)); a=math.degrees(math.atan2(y1-y0,x1-x0))
    for i in range(n): u=(i+.5)/n; c.save(); c.translate(lerp(x0,x1,u),lerp(y0,y1,u)); c.rotate(a); c.drawOval(R(-20,-(9 if i%2 else 4),40,18 if i%2 else 8),TW.ln(15)); c.drawOval(R(-20,-(9 if i%2 else 4),40,18 if i%2 else 8),TW.ln(7,(190,194,206))); c.restore()
def anchor(c,x,y,s,r=0,face=True):
    G(c,x,y,s,r); col=(96,100,120); TW.shp(skia.Path().addCircle(0,-250,52),col,14); c.drawCircle(0,-250,24,P((40,14,24))); TW.limb([(-120,-150),(120,-150)],46,col,12); TW.limb([(0,-200),(0,130)],60,col,13); TW.limb([(-230,-10),(-190,110),(0,170),(190,110),(230,-10)],58,col,13); [TW.shp(TW.poly((q*230,-90),(q*300,30),(q*170,20)),col,13) for q in(-1,1)]
    if face: [(c.drawCircle(q*36,-40,28,P(WH3)),c.drawCircle(q*36,-40,28,TW.ln(8)),c.drawCircle(q*36+4,-34,11,P(DK_)),TW.limb([(q*66,-88),(q*14,-70)],13,DK_,0)) for q in(-1,1)]; c.drawPath(TW.sm([(-34,34),(0,54),(34,30)],False),TW.ln(10))
    c.restore()
def fish(c,x,y,s,col=(255,150,60),flip=1,t=0): c.save(); c.translate(x,y); c.scale(s*flip,s); TW.shp(TW.poly((60,0),(130,-54+10*math.sin(t*14)),(130,54+10*math.sin(t*14))),col,10); TW.shp(TW.sm([(-100,0),(-40,-56),(50,-30),(76,0),(50,30),(-40,56)]),col,11,-10,-10); c.drawCircle(-56,-12,15,P(WH3)); c.drawCircle(-56,-12,15,TW.ln(6)); c.drawCircle(-59,-12,6,P(DK_)); c.restore()
def cab(c,x0,y0,x1,y1,w=46,sag=20,glow=None,t=0):
    P_=[(x0,y0),(lerp(x0,x1,.33),lerp(y0,y1,.33)+sag),(lerp(x0,x1,.67),lerp(y0,y1,.67)+sag),(x1,y1)]; cable(c,P_,w)
    if glow is not None:
        q,_=curve(P_,200)
        for i in range(5): u=(t*glow+i/5)%1; X_,Y_=q[int(u*199)]; c.drawCircle(X_,Y_,w*.95,skia.Paint(AntiAlias=True,Color=A8((120,250,255),170),MaskFilter=BL(16))); c.drawCircle(X_,Y_,w*.30,P(WH3))
def node(c,x,y,s,lab,col,k=1.,t=0,on=True):
    if k<.02: return
    G(c,x,y,s*k); TW.shp(TW.sm([(-190,30),(-130,-60),(20,-84),(160,-50),(200,40),(90,104),(-90,100)]),(255,222,146),12); TW.shp(TW.sm([(-140,14),(-80,-50),(40,-62),(130,-24),(120,44),(-60,64)]),(96,196,96) if on else (150,150,150),10); [TW.box(-70+i*46,-70-(i%2)*30,40,80+(i%2)*30,[(250,170,130),(150,196,230),(250,214,130)][i],8,3) for i in range(3)]; TW.box(-160,60,320,84,col,11,18); T_(lab,0,120,58,WH3,290); c.restore()
def net(t,cutk=0.,flow=1.,back_=False):
    """schematic web: Mumbai to London over several lines"""
    A0,B0=X((330,800),(300,1560)),X((1790,420),(880,720)); L=X([[A0,(700,910),(1200,890),(1560,720),B0],[A0,(720,640),(1200,560),B0],[A0,(560,420),(1000,250),(1460,250),B0]],[[A0,(820,1660),(1010,1300),(980,960),B0],[A0,(480,1260),(700,1000),B0],[A0,(130,1240),(240,900),(560,680),B0]]); return A0,B0,[curve(q,240)[0] for q in L]
def packets(c,C,t,n,sp,col,r=17,a=0.,b=1.):
    for i in range(n): u=(t*sp+i/n)%1; x,y,_=at(C,lerp(a,b,u)); c.drawCircle(x,y,r*2,skia.Paint(AntiAlias=True,Color=A8(col,130),MaskFilter=BL(9))); c.drawCircle(x,y,r,P(WH3)); c.drawCircle(x,y,r,TW.ln(5))
def poster(c,x,y,s,r,k=1.,head='CHOR?',inner=None):
    if k<.02: return
    G(c,x,y,s*k,r); c.drawRect(R(-222,-284,460,600),P((30,16,44),.35)); TW.box(-230,-296,460,600,(255,236,196),13,8); T_('WANTED',0,-196,96,RED,410); TW.box(-180,-160,360,290,(150,214,236),9,4,False); c.save(); c.clipRect(R(-180,-160,360,290)); inner and inner(c); c.restore(); T_(head,0,250,96,DK_,410); c.restore()
def corn(c,x,y,s,r=20): G(c,x,y,s,r); TW.shp(TW.sm([(-34,60),(-40,-60),(0,-130),(40,-60),(34,60)]),(255,206,60),10); [c.drawCircle(-20+j*20,-70+i*28,6,P((214,140,20))) for i in range(5) for j in range(3)]; TW.shp(TW.sm([(-50,20),(-20,80),(0,150),(20,80),(50,20),(0,90)]),(96,190,80),9); c.restore()
def splash_(c,x,y,s,u):
    for i in range(16): a=-math.pi*(i+.5)/16; v=u*(380+70*(i%3))*s; X_,Y_=x+v*math.cos(a),y+v*math.sin(a)*1.3+520*s*u*u; Y_<y+60 and c.drawCircle(X_,Y_,(30-12*u)*s,P((214,246,252))); Y_<y+60 and c.drawCircle(X_,Y_,(30-12*u)*s,TW.ln(6,(60,150,200)))
def nosig(c,x,y,s,r=0,t=0): G(c,x,y,s,r); TW.box(-110,-190,220,380,(40,38,48),14,34,False); TW.box(-90,-166,180,322,(120,120,140),6,14,False); [c.drawArc(R(-20-i*24,-40-i*24,40+i*48,40+i*48),225,90,False,TW.ln(13,(210,210,220))) for i in range(3)]; c.drawLine(-60,-80,60,60,TW.ln(26,WH3)); c.drawLine(-60,-80,60,60,TW.ln(16,JAM)); c.restore()
