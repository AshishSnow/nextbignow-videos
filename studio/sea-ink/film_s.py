exec(open('kit_s.py').read())
AL=json.load(open('work/align.json')); A=lambda i:AL[i][1]; VEND=169.35; DUR=VEND+3.0; FPS=24
def big(c,s,x,y,z,col=YEL,e=13,k=1.,r=0): k>.02 and TW.big(s,x,y,z,col,e,r,k)
def pop(t,a,d=.28): return back((t-a)/d) if t>a else 0.
N=[0]; W3=(255,255,255); RDT=(255,90,80); GRT=(130,240,140)
def K_(t): return (N[0],int(t*12+1e-6))
def shake(im,q,t): return cv2.warpAffine(im,np.float32([[1,0,14*q*math.sin(t*90)],[0,1,18*q*math.cos(t*80)]]),(CW,CH),borderMode=cv2.BORDER_REPLICATE) if q>.03 else im
def jig(h,a=8): return a*math.sin(h*21)
def lite(c,x,y,r,col=(255,250,200),a=160): c.drawCircle(x,y,r,skia.Paint(AntiAlias=True,Color=A8(col,a),MaskFilter=BL(r*.35)))
def rush(c,t,n=30,up=True):
    r=np.random.default_rng(6)
    for i in range(n): x=r.uniform(0,CW); y=(r.uniform(0,CH)-t*r.uniform(900,1900)*(1 if up else -1))%(CH+200)-100; q=r.uniform(10,34); c.drawCircle(x,y,q,P((224,250,255),.45)); c.drawCircle(x,y,q,TW.ln(5,W3)); 
C5=(.5,.5); D2=lambda a,b:A(a)-A(b)
DV=dict(L=SEA,src=(900,-200))
def dfig(im,f,k,L=SEA,src=(900,-200),R_=2200): return fig(im,f,k,L,src,R_)
def swim(h,a=12): return a*math.sin(h*2.4)
# 0 aasman se?
def s00(t,d):
    h=hold(t); b=D2(6,0); im=shadow(BP('beach'),[(X(560,420),X(1110,1780),260)],.4); im=fig(im,lambda c:P1('raju',X(560,420),X(1110,1780),X(.66,.94),h,eyes='dot' if h<b else 'big',look=(0,0) if h<b else (.7,-.9),brow=.3,mouth='flat' if h<b else 'O',hands=((-250,1080),(190,840)) if h<b else ((-250,1080),(330,520))),K_(t),'noon',(1500,-200),1700)
    def o(c):
        x,y,s=X((560,1110,.66),(420,1780,.94)); h<b and G(c,x+190*s,y-(1290-790)*s,.42*s/.66,8); h<b and (TW.box(-120,-210,240,420,(44,42,52),16,34,False),TW.box(-98,-180,196,360,(150,220,255),6,14,False),c.restore()); sx,sy=X((1560,470),(900,930)); sat(c,sx,sy+10*math.sin(t*2)-900*max(0,1-(t+.2)/.6)**2,X(1.15,.72),6*math.sin(t*1.5),(-.6,.8),False)
        [c.drawArc(R(sx-60-i*60,sy+130-20*i,120+i*120,100+i*70),30,120,False,TW.ln(10,(255,255,255),int(200*(.5+.5*math.sin(t*9-i))))) for i in range(3)] if t>b else None; k=pop(t,b); k>0 and big(c,'?',X(870,760),X(560,1300),X(260,280),W3,20,k,12)
    return post(im,o),C5+(1.0+.012*t,)
# 1 nahi, neeche se
def s01(t,d):
    b=D2(9,8); im=BP('sea'); y0=CH*max(0,1-t/.7)**2
    if t<.7: q=BP('surf'); im=np.vstack([q,im])[int(CH*eio(t/.7)):][:CH]
    yc=X(1010,1700)+y0*0
    def o(c):
        t>.45 and cab(c,-120,yc,CW+120,yc-20,X(70,72),24,.45,t); t<1.1 and rush(c,t); bubbles(c,X(300,200),X(700,1300)-160*t,6,1.1); bubbles(c,X(1800,980),X(820,1400)-180*t,6,1.0,4); [fish(c,X((500+i*560,1500-140*t+i*330)[0],160+i*330)+130*t*(1 if i%2 else -1),X(420+i*130,1080+i*150)+10*math.sin(t*3+i),X(.62,.7),[(255,150,60),(250,210,70),(240,110,150)][i%3],-1 if i%2 else 1,t) for i in range(3)]
        big(c,'NAHI!',CW/2,X(330,700),X(210,220),RDT,22,pop(t,.02,.2) if t<b else 0); big(c,'SAMUNDAR SE!',CW/2,X(400,760),X(180,140),YEL,20,pop(t,b))
    return post(im,o),C5+(1.0+.012*t,)
# 2 pipe jitni patli
def s02(t,d):
    b=D2(16,13)-.05; im=BP('sb')
    def o(c):
        y=X(780,1400); k=pop(t,.05); G(c,0,y,1); cab(c,-120,0,CW+120,-10,X(120,124),16,.5,t); c.restore(); big(c,'INTERNET KI TAAR',CW/2,y-X(130,140),X(100,96),W3,15,k)
        if t>b:
            u=eo((t-b)/.4); x1=lerp(-900,CW+120,u); yy=X(420,900); P_=[(-120,yy+30),(CW*.3,yy-10),(CW*.62,yy+24),(max(x1,-100),yy)]; q,_=curve(P_,120); wl(c,q,X(134,138),(30,60,30)); wl(c,q,X(112,116),(70,180,90)); wl(c,q+np.float32([-10,-26]),22,(180,240,170)); big(c,'PAANI KA PIPE',CW/2,yy-X(130,140),X(100,96),GRT,15,pop(t,b+.15))
            for i in range(9): r=np.random.default_rng(i); v=(t*1.6+r.random())%1; u>=1 and c.drawCircle(CW-60-10*i+20*v,yy+90+300*v*v,12,P((190,236,255)))
        big(c,'=',X(1800,CW/2),X(680,1170),X(150,170),YEL,18,pop(t,D2(19,13)))
    return post(im,o),C5+(1.0+.014*t,)
# 3 kaat diya
def s03(t,d):
    b=D2(26,21)-.05; cutd=t>b; im=BP('sea',dim=1. if not cutd else .82); hit=math.exp(-6*max(0,t-b))*cutd; y=X(760,1240); g=X(230,170)*eo((t-b)/.25) if cutd else 0; m=CW/2
    def o(c):
        cab(c,-120,y+30,m-g,y-20*cutd,X(110,110),10,.5 if not cutd else None,t); cab(c,m+g,y-20*cutd,CW+120,y+30,X(110,110),10,.5 if not cutd else None,t)
        if cutd: cut(c,m-g,y-20,2.0); cut(c,m+g,y-20,2.0,-1); int(t*14)%3 and spark(c,m,y-20,1.5+.3*math.sin(t*40)); bubbles(c,m,y-160-120*(t-b),5,1.3)
        else:
            u=1-cl((b-t)/.5); a=26*(1-u); [ (c.save(),c.translate(m+20,y-470+210*eio(u)),c.rotate(q*a),c.drawPath(TW.poly((-16*q,0),(-40*q,300),(10*q,330),(26*q,0)),P((210,216,226))),c.drawPath(TW.poly((-16*q,0),(-40*q,300),(10*q,330),(26*q,0)),TW.ln(12)),TW.limb([(6*q,0),(70*q,-170)],40,(214,40,60),12),c.restore()) for q in(-1,1)] if t>b-1.0 else None
        big(c,'KAAT DIYA!',CW/2,X(330,720),X(200,158),RDT,22,pop(t,b,.2),-4)
    return shake(post(im,o),hit,t),C5+(1.02+.012*t,)
# 4 interview
def room(cx=1200,z=1.05,blur=3,n='bed',dim=1.): return BP(n,cx,600,z,blur,dim)
def s04(t,d):
    h=hold(t); b=D2(37,28); im=room(); lx,ly,ls=X((1420,600,1.05),(690,1010,.80))
    def f(c): laptop(c,lx,ly,ls,h,lambda c:office(c,h,'smile',look=(-.4,.2))); P1('rajut',X(480,270),X(1330,1880),X(.98,.72),h,eyes='dot' if h<b else 'big',look=X((.8,-.1),(.4,-.9)),brow=.1,mouth='smile' if h<b else 'grin',hands=((-250,1090),(250,1080)),legs=False,front=tie,tilt=2*math.sin(h*2))
    im=fig(im,f,K_(t),'day',(1500,200),1700)
    def o(c): big(c,'INTERVIEW',X(500,594),X(250,560),X(130,140),W3,16,pop(t,.35) if not VERT else 0,-4); k=pop(t,b); k>0 and [big(c,'*',X(250+i*230,250+i*330),X(420+(i%2)*60,1420),X(150,130),YEL,12,k,t*60+i*40) for i in range(3)]
    return post(im,o),C5+(1.0+.012*t,)
# 5 boss bola
def s05(t,d):
    h=hold(t); b=D2(43,40)-.1; im=room(blur=8); im=fig(im,lambda c:laptop(c,CW/2,X(640,1180),X(1.75,1.10),h,lambda c:office(c,h,'open' if h>b else 'smile',h>b,look=(0,0),brow=.2)),K_(t)+(1,),'day',(1500,200),1700)
    return post(im,lambda c:bub(c,X('Raju, tum hamare yahan kyun...','Raju, tum hamare|yahan kyun...'),CW/2,X(170,640),X(76,96),(X(40,30),X(90,110)),W3,pop(t,b,.22))),C5+(1.0+.016*t,)
# 6 screen ruk gayi
def s06(t,d):
    im=room(blur=8); im=fig(im,lambda c:laptop(c,CW/2,X(640,1180),X(1.75,1.10),1.,lambda c:office(c,1.13,'O',False,look=(.9,-.9),brow=1.,eyes='big',blink=False)),(N[0],0,1),'day',(1500,200),1700); s=X(1.75,1.10); x0,y0=int(CW/2-430*s),int(X(640,1180)-292*s); w_,h_=int(860*s),int(540*s); q=im[y0:y0+h_,x0:x0+w_]
    n=X(46,40); sm=cv2.resize(cv2.resize(q,(w_//n,h_//n),interpolation=cv2.INTER_AREA),(w_,h_),interpolation=cv2.INTER_NEAREST); r=np.random.default_rng(int(t*3)); m=np.zeros((h_,w_),np.float32)
    for i in range(16): a,b_=int(r.integers(0,w_//n)),int(r.integers(0,h_//n)); m[b_*n:(b_+int(r.integers(1,4)))*n,a*n:(a+int(r.integers(1,6)))*n]=1
    im=im.copy(); im[y0:y0+h_,x0:x0+w_]=np.where(m[...,None]>0,sm,(q*.82).astype(np.uint8))
    return shake(post(im,lambda c:(spinner(c,CW/2,X(640,1180),X(130,110),t),big(c,'RUK GAYI!',CW/2,X(230,640),X(190,190),RDT,22,pop(t,.12,.2),-3))),math.exp(-8*t),t),C5+(1.03,)
# 7 router ko thappad
def s07(t,d):
    h=hold(t); a=D2(56,52); b=D2(58,52); e=D2(60,52); im=room(1500,1.1,4); hit=math.exp(-7*max(0,t-b))*(t>b); rx,ry,rs=X((1330,760,1.7),(850,1290,1.1)); s=X(.98,.86); px,py=X((560,1330),(320,1850))
    pat=h<b-.15; ang=(abs(math.sin(h*7))*70) if .3<h<b-.15 else 0; hy=X(860,820)-ang if pat else (560 if h<b else 880); hd_=((-250,1080),(X(520,330),hy)) if h<e else ((-300,900),(300,900))
    sq=1-.35*hit
    def f(c): P1('rajut',px,py,s,h,eyes='dot' if pat else 'big',look=(.9,.2) if h<e else (0,0),brow=.2 if pat else -1.,mouth='smile' if pat else 'open' if h<e else 'flat',hands=hd_,legs=False,front=tie)
    im=fig(im,f,K_(t),'day',(1500,200),1700)
    def o(c): c.save(); c.translate(rx,ry+100*rs); c.scale(1+.3*hit,sq); c.translate(-rx,-ry-100*rs); rout(c,rx,ry,rs,t,3*math.sin(t*60)*hit,False,(-.9,-.2)); c.restore(); big(c,'THAP THAP',X(1330,594),X(300,620),X(120,130),W3,15,pop(t,.45) if t<b else 0,-5); big(c,'CHATAAK!',X(1330,594),X(330,640),X(190,165),YEL,21,pop(t,b,.15) if t<e+.1 else 0,-7); big(c,'KUCH NAHI!',X(1330,594),X(330,640),X(150,160),RDT,18,pop(t,e+.1))
    return shake(post(im,o),hit,t),C5+(1.0+.01*t,)
# 8 taar ke peeche
def pull(c,h,x,y,s,**k): P1('raju',x,y,s,h,**{**dict(eyes='big',look=(.9,.2),brow=-.5,mouth='flat',walk=h*2.1,hands=((90,930),(290,900)),tilt=5,blink=False),**k})
def s08(t,d):
    h=hold(t); x=lerp(X(200,60),X(980,620),h/d); y=X(1090,1760); s=X(.64,.88); im=BP('chai',X(900,900),594,1.); im=shadow(im,[(x,y,250)],.4); im=post(im,lambda c:cab(c,-120,y-20,x+290*s,y-390*s,34,60)); im=post(im,lambda c:cab(c,x+290*s,y-390*s,CW+140,y+10,34,90)); im=fig(im,lambda c:pull(c,h,x,y,s),K_(t),'noon',(1500,-200),1700)
    return post(im,lambda c:big(c,'Ye jaati kahan hai?',CW/2,X(250,640),X(110,92),W3,15,pop(t,.4),-2)),C5+(1.02,)
# 9 ghar gali sadak samundar
def s09(t,d):
    h=hold(t); g=D2(73,70); r=D2(77,70); q=D2(79,70); i=0 if t<g else 1 if t<r else 2; n=('chai','rd','beach')[i]; lab=('GALI','SADAK','SAMUNDAR!')[i]; t0=(0,g,r)[i]; u=t-t0; e=(g,r,d)[i]-t0; x=lerp(X(260,120),X(1300,760),u/e) if i<2 else lerp(X(200,60),X(720,430),min(1,u/.7)); y=X(1090,1760); s=X(.58,.80); stop=i==2 and u>.7
    im=BP(n,1056 if i else 700,594,1.); im=shadow(im,[(x,y,230)],.4); im=post(im,lambda c:(cab(c,-120,y-10,x+280*s,y-380*s,34,50),cab(c,x+280*s,y-380*s,*((CW+140,y+10) if i<2 else X((1650,790),(940,1330))),34,70)))
    im=fig(im,lambda c:pull(c,h,x,y,s,walk=None if stop else h*2.8,mouth='O' if stop else 'flat',tilt=-4 if stop else 7),K_(t)+(i,),'noon',(1500,-200),1700)
    return post(im,lambda c:big(c,lab,CW/2 if i<2 else X(1250,594),X(270,660),X(180,150),(W3,W3,YEL)[i],20,pop(t,t0,.2),-4)),C5+(1.0+.03*u,)
# 10 mumbai beach
def s10(t,d):
    h=hold(t); b=D2(86,81)-.05; im=BP('beach'); n=13
    def back(c):
        for i in range(7): k=cl((t-.2-i*.09)/.4); x0=X(980,330)+i*X(150,104); y0=X(1240,2180); x1=X(1040,400)+i*X(110,72); y1=X(800,1380); k>0 and cab(c,x0,y0,lerp(x0,x1,k),lerp(y0,y1,k),X(28,28),0,.5,t+i*.2)
        [wl(c,[(X(1010,370)+i*X(110,72),y1_),(X(1040,400)+i*X(110,72),y1_-14),(X(1074,434)+i*X(110,72),y1_)],12,W3) for i in range(7) for y1_ in(X(800,1380),X(776,1350))]
    im=post(im,back); px,py,s=X((480,1110,.68),(230,1800,.74)); im=shadow(im,[(px,py,240)],.4); im=fig(im,lambda c:P1('raju',px,py,s,h,eyes='big',look=(.9,-.1),brow=-.6,mouth='O',hands=((-250,1080),(300,760)),blink=False),K_(t),'noon',(1500,-200),1700)
    def o(c):
        k=pop(t,b)
        if k>0: x0,x1,y=X((960,1860,560),(330,1080,1180)); c.drawLine(x0,y,x0+(x1-x0)*min(1,k),y,TW.ln(20)); c.drawLine(x0,y,x0+(x1-x0)*min(1,k),y,TW.ln(9,W3)); [TW.shp(TW.poly((x,y),(x+q*44,y-30),(x+q*44,y+30)),W3,8,sh=False) for x,q in((x0,1),(x1,-1))]; big(c,'SIRF 6 KM',(x0+x1)/2,y-46,X(150,130),YEL,18,k)
    return post(im,o),C5+(1.0+.012*t,)
# 11 atharah mein se terah
def s11(t,d):
    b=D2(98,90)-.05; im=BP('sb'); a=D2(92,90)-.05
    def o(c):
        for i in range(18):
            k=pop(t,a-.3+i*.035); q=t>b+i*.045 and i<13; x=X(230,160)+(i%X(9,6))*X(206,174); y=X(500,900)+(i//X(9,6))*X(300,230); 
            if k>0: G(c,x,y,X(1.,.86)*k,-8); TW.box(-80,-40,160,80,(255,190,40) if q else (150,160,180),12,38); c.drawCircle(80-10,0,28,P((226,134,60) if q else (120,126,140))); c.drawCircle(70,0,28,TW.ln(8)); c.restore(); q and lite(c,x,y,70,(255,240,160),70)
        big(c,'INDIA KI 18',CW/2,X(290,640),X(140,140),W3,18,pop(t,a) if t<b else 0); big(c,'13+ YAHIN SE!',CW/2,X(290,640),X(170,136),YEL,20,pop(t,b))
    return post(im,o),C5+(1.0+.01*t,)
# 12 upar bhutta neeche call
def s12(t,d):
    h=hold(t); b=D2(110,104)-.1; im=BP('beach').copy(); y=X(760,1330); im[y:]=(im[y:]*np.float32([.80,.62,.46])).astype(np.uint8)
    im=post(im,lambda c:(wl(c,[(-40,y),(CW*.3,y+10),(CW*.7,y-8),(CW+40,y+4)],16,(110,66,40)),cab(c,-120,X(980,1640),CW+120,X(980,1640),X(84,84),10,None,t)))
    P_=X(((430,'uncle'),(1000,'girl'),(1560,'boy')),((240,'uncle'),(600,'girl'),(950,'boy'))); s=X(.44,.60)
    im=fig(im,lambda c:[P1(k,x,y+10,s,h+i,eyes='dot',look=(0,.2),mouth='open' if int(h*3+i)%2 else 'smile',hands=((-240,1080),(130,740 if int(h*1.5+i)%2 else 860))) for i,(x,k) in enumerate(P_)],K_(t),'noon',(1500,-200),1700)
    def o(c):
        [corn(c,x+130*s,y+10-(1290-(690 if int(h*1.5+i)%2 else 810))*s,s*.95) for i,(x,_) in enumerate(P_)]
        if t>b:
            for i in range(4): u=((t-b)*.33+i/4)%1; x=lerp(-150,CW+150,u); yy=X(980,1640); G(c,x,yy,X(.9,.9)*min(1,pop(t,b))); TW.box(-90,-62,180,124,W3,11,22); c.drawCircle(-24,-12,24,P((236,176,126))); c.drawCircle(-24,-12,24,TW.ln(7)); TW.shp(TW.sm([(-70,44),(-24,14),(22,44)]),((214,60,60),(60,120,220),(90,180,110),(240,170,50))[i],7,sh=False); TW.shp(TW.poly((36,-24),(74,-40),(74,30),(36,14)),(60,180,100),7,sh=False); c.restore()
        big(c,'UPAR BHUTTA',CW/2,X(240,600),X(130,130),W3,17,pop(t,.2) if t<b else 0); big(c,'NEECHE VIDEO CALL',CW/2,X(240,600),X(130,104),YEL,17,pop(t,b))
    return post(im,o),C5+(1.0+.01*t,)
# 13 satellite
def s13(t,d):
    b=D2(125,120); im=BP('space')
    def o(c): sat(c,CW/2,X(640,960)+14*math.sin(t*2),X(1.7,1.4),4*math.sin(t*1.3),(0,.9),t>b); big(c,'SATELLITE?',CW/2,X(230,560),X(150,150),W3,18,pop(t,.2) if t<b else 0); big(c,'BAHUT KAM!',CW/2,X(230,560),X(170,160),RDT,20,pop(t,D2(128,120))); [ (lambda u:c.drawCircle(CW/2+(i%3-1)*40,X(780,1200)+300*u,14,P((120,250,255),1-u)))((t*.5+i/3)%1) for i in range(3)]
    return post(im,o),C5+(1.0+.012*t,)
# 14 95%
def s14(t,d):
    b=D2(136,132)-.05; im=BP('ocean'); A0,B0,L=net(t); v=int(95*eio((t-b)/.8))
    def o(c): [(cable(c,[tuple(C[j]) for j in(0,60,120,180,239)],30),packets(c,C,t+i*.13,9,.35,(120,250,255))) for i,C in enumerate(L)]; node(c,*A0,X(1.,.9),'INDIA',(40,80,168)); node(c,*B0,X(1.,.9),'DUNIYA',(200,50,70)); t>b and big(c,f'{v}%'+('+' if v>=95 else ''),CW/2,X(640,1200),X(330,300),YEL,28,pop(t,b)); t>b and T_ and big(c,'internet inhi taaron se',CW/2,X(790,1340),X(96,84),W3,14,pop(t,D2(141,132)))
    return post(im,o),C5+(1.0+.01*t,)
# 15 kaanch ke dhaage
def s15(t,d):
    b=D2(149,146); e=D2(157,146)-.05; im=BP('tube'); r=np.random.default_rng(3); z=1.0+.25*eio(t/d)
    def o(c):
        R0=X(330,400); cx,cy=CW/2,CH/2; TH=[(0,0)]+[(R0*.42*math.cos(a),R0*.42*math.sin(a)) for a in np.arange(6)*math.pi/3]+[(R0*.84*math.cos(a),R0*.84*math.sin(a)) for a in np.arange(12)*math.pi/6]
        for i,(x,y) in enumerate(TH):
            k=pop(t,.1+i*.04); col=[(90,220,255),(255,120,150),(140,240,140),(255,210,90)][i%4]; f=.5+.5*math.sin(t*9-math.hypot(x,y)*.02+i); 
            if k>0: t>e and lite(c,cx+x,cy+y,90,col,int(200*f)); c.drawCircle(cx+x,cy+y,52*k,P(col)); c.drawCircle(cx+x,cy+y,52*k,TW.ln(9)); c.drawCircle(cx+x-14,cy+y-14,14*k,P(W3)); t>e and c.drawCircle(cx+x,cy+y,24*f,P(W3))
        big(c,'BAAL JITNE PATLE',cx,X(290,640),X(110,100),W3,16,pop(t,b) if t<e else 0); big(c,'ROSHNI DAUDTI HAI',cx,X(290,640),X(112,88),YEL,17,pop(t,e))
    return post(im,o),C5+(z,)
# 16 hello
def s16(t,d):
    h=hold(t); a=D2(161,160)-.05; b=D2(164,160)-.05; im=BP('sea'); y=X(870,1560); xa,xb=X((330,1780),(230,960)); s=X(.62,.62); ya,yb=X((810,810),(1420,1420))
    im=fig(im,lambda c:(P1('rajut',xa,ya+60,s,h,eyes='dot',look=(.8,0),mouth='open' if a<h<a+.7 else 'smile',talk=a<h<a+.7,legs=False,front=tie),P1('boss',xb,yb+60,s,h,eyes='dot' if h<b+.4 else 'big',look=(-.8,0),mouth='smile' if h<b+.4 else 'grin',legs=False,front=tie)),K_(t),'day',(900,-200),1700); u=eio((t-a-.25)/(b+.4-a-.25))
    def o(c):
        cab(c,xa,y,xb,y,X(80,70),24); t>a+.2 and u<1 and (lambda x:(lite(c,x,y+18,120,(120,250,255),220),big(c,'hello',x,y+40,70,W3,12)))(lerp(xa,xb,u)); a<t<a+.9 and bub(c,'hello',xa+X(250,130),X(200,560),X(90,100),(-70,90),W3,pop(t,a,.2)); u>=1 and bub(c,'hello!',xb-X(250,130),X(200,560),X(90,100),(70,90),YEL,pop(t,b+.4,.2)); T_('INDIA',xa,y+X(118,130),X(70,64),W3); T_('LONDON',xb,y+X(118,130),X(70,64),W3)
    return post(im,o),C5+(1.0+.01*t,)
# 17 mask pehna, kooda
def s17(t,d):
    h=hold(t); b=D2(172,167)-.1; wy=X(546,970); x0=X(640,380); 
    if h<b: im=fig(BP('beach',1056,500,1.2,5),lambda c:(P1('raju',CW/2,X(1330,1900),X(1.06,1.10),h,eyes='big',look=(0,0),brow=-.4,mouth='flat',hands=((-240,600),(240,600)) if h<.9 else ((-300,900),(300,900)),legs=False,blink=False),hd(c,'raju',CW/2,X(1330,1900)-900*max(0,1-h/.5)**2,X(1.06,1.10),h,0,mask_)),K_(t),'noon',(1500,-200),1700); return post(im,lambda c:big(c,'MASK ON!',CW/2,X(200,560),X(150,160),W3,18,pop(t,.5))),C5+(1.0+.03*t,)
    u=(h-b)/.75; im=BP('surf',1056,594,1.0); x=lerp(x0,x0+X(420,240),u); y=wy-X(380,420)*(u-u*u*2.0)*1.6-60; 
    if u<1.: im=fig(im,lambda c:(c.save(),c.translate(x,y),c.rotate(130*u),c.translate(-x,-y),diver(c,x,y+X(330,430),X(.46,.62),h,mouth='open',legs=True,hands=((-240,500),(240,500))),c.restore()),K_(t)+(2,),'noon',(1500,-200),1700); im2=BP('surf').copy(); m=slice(wy+30,None); im[m]=(im[m]*.25+im2[m]*.75).astype(np.uint8)
    def o(c): v=(t-b)-.55; 0<v<1.3 and (splash_(c,x0+X(420,240),wy,X(1.,1.),v),big(c,'CHHAPAAK!',CW/2,X(280,640),X(190,170),YEL,21,pop(v,0,.18),-5))
    return shake(post(im,o),.7*math.exp(-6*max(0,t-b-.55))*(t>b+.55),t),C5+(1.02,)
# 18 taar kati, shark
def seabase(t,dim=1.,g=None,y=None):
    y=y or X(1040,1700); g=g or X((900,1240),(520,860)); im=BP('sea',dim=dim)
    return post(im,lambda c:(cab(c,-120,y+40,g[0],y-10,X(58,58),16),cab(c,g[1],y-10,CW+120,y+30,X(58,58),16),cut(c,g[0],y-10,1.15),cut(c,g[1],y-10,1.15,-1),int(t*12)%3 and spark(c,(g[0]+g[1])/2,y-14,.8)))
RP=lambda:X((480,1330,.92),(330,1960,.86))
def s18(t,d):
    h=hold(t); b=D2(180,174)-.1; im=seabase(t); x,y,s=RP(); v=eo((h-b)/.55); y0=lerp(y-X(700,900),y,eo(h/.7)); sx=lerp(X(2900,1900),X(1510,850),v)
    im=dfig(im,lambda c:(shark(c,sx,X(520,900)+swim(h),X(.86,.62),1,1.,(-.8,.6),2*math.sin(h*3)) if h>b else None,diver(c,x,y0+swim(h+1),s,h,3*math.sin(h*2),look=(.6,.8) if h<b+.2 else (.9,-.3),mouth='O',brow=-.3 if h<b else -1.)),K_(t))
    return shake(post(im,lambda c:(bubbles(c,x+X(260,210),y0-X(860,860)-80*(t%1),4,1.),big(c,'SHARK!!',X(1050,594),X(270,620),X(200,210),RDT,23,pop(t,b+.25,.2),-5))),math.exp(-6*max(0,t-b-.3))*(t>b+.3)*.8,t),C5+(1.0+.012*t,)
# 19 tune khaya
def s19(t,d):
    h=hold(t); b=D2(185,183)-.05; e=D2(189,183)-.05; im=seabase(t); x,y,s=RP(); im=dfig(im,lambda c:(shark(c,X(1510,850),X(560,910)+swim(h),X(.86,.62),1,1.,(-.6,.2) if h<e else (.9*(-1 if int(h*3)%2 else 1),0),2*math.sin(h*3)),diver(c,x,y+swim(h+1),s,h,4 if h<e else -2,look=(.9,-.3),brow=-1.,mouth='open',talk=h<e,hands=((-250,1000),(400,640+30*math.sin(h*12))))),K_(t))
    return post(im,lambda c:(b<t<e+.1 and bub(c,'Tune khaya|mera internet?',X(960,520),X(230,600),X(90,94),(X(-180,-120),X(120,170)),W3,pop(t,b,.22)),t>e and bub(c,'...',X(1400,840),X(200,640),130,(30,110),W3,pop(t,e,.22)),bubbles(c,x+X(260,210),y-X(860,860)-90*(t%1),4,1.))),C5+(1.0+.012*t,)
# 20 sab shark ko chor maante
def s20(t,d):
    b=D2(197,192)-.1; im=BP('sr',blur=0); q=X([(420,560,1.25,-6),(1056,600,1.4,3),(1690,560,1.25,7)],[(340,900,1.0,-6),(840,1080,1.0,5)])
    return post(im,lambda c:[poster(c,x,y,s,r,pop(t,.1+i*.3 if i<1 else b+.15*(i-1)),'CHOR!',lambda c:shark(c,24,20,.42,1,1.,(0,.6))) for i,(x,y,s,r) in enumerate(q)]),C5+(1.0+.014*t,)
# 21 2007-2014: 0
def s21(t,d):
    h=hold(t); b=D2(214,203)-.05; im=BP('sg'); im=dfig(im,lambda c:shark(c,X(560,594),X(740,1330)+swim(h),X(1.0,.88),1,1.,(.6,-.6) if h<b else (0,0),2*math.sin(h*3)),K_(t),'day')
    def o(c):
        k=pop(t,.35); x,y=X((1500,520),(594,690)); G(c,x,y,k*X(1.,.92),2); TW.box(-420,-250,840,X(500,480),(40,96,70),20,20); T_('2007 - 2014',0,-120,120,W3); T_('Shark ne kaati',0,-20,76,(220,240,226)); c.restore(); t>b and big(c,'0',x,y+X(200,200),X(240,230),YEL,20,pop(t,b,.2))
        if t>b+.3: hx,hy=X((330,500),(390,1130)); c.save(); c.translate(hx,hy-60+6*math.sin(t*4)); c.scale(1,.32); c.drawCircle(0,0,X(120,110),TW.ln(44)); c.drawCircle(0,0,X(120,110),TW.ln(24,(255,226,90))); c.restore(); big(c,'BEKASOOR!',X(640,594),X(262,1770),X(120,130),W3,16,pop(t,b+.5))
    return post(im,o),C5+(1.0+.008*t,)
# 22 asli chor kaun
def s22(t,d):
    h=hold(t); im=seabase(t,.7); im=dfig(im,lambda c:diver(c,CW/2,X(1370,1960),X(1.05,1.02),h,5*math.sin(h*3),look=(.9*math.sin(h*5),0),mouth='flat',brow=.6,hands=((-250,1090),(180,770))),K_(t)); return post(im,lambda c:(big(c,'ASLI CHOR KAUN?',CW/2,X(210,600),X(150,108),YEL,19,pop(t,.1)),[big(c,'?',X((380,1720,520)[i],(150,1040,980)[i]),X((620,560,860)[i],(1000,900,1380)[i]),X(220,180),W3,18,pop(t,.1+i*.15),12*(-1)**i) for i in range(3)])),C5+(1.0+.04*t,)
# 23 jahaz aur langar
def anch(c,t,ax,ay,s,sx,sy,sc,kind='cargo',col=(214,60,56),face=False,r=0): ship(c,sx,sy+8*math.sin(t*2),sc,-1,col,'',kind); chain(c,sx-X(330,300)*sc,sy+40*sc,ax,ay-300*s); anchor(c,ax,ay,s,r,face)
def s23(t,d):
    h=hold(t); a=D2(229,224); b=D2(234,224); im=BP('surf'); wy=X(546,970); cy=X(1090,1900); u=cl((t-b)/(d-b)); ax=lerp(X(1500,960),X(1010,560),eio(u)); s=X(.72,.66); ay=X(900,1690)
    im=post(im,lambda c:(cab(c,-120,cy,CW+120,cy-10,X(44,46),8,.4,t),t>a-.1 and anch(c,t,ax,lerp(wy+200,ay,eio((t-a)/1.6)),s,ax+X(330,230)*pop(t,a-.1,.4),wy-20,X(.95,.80),r=14*u+3*math.sin(t*9)*u))); x,y=X((360,1080),(230,1700)); im=dfig(im,lambda c:diver(c,x,y+swim(h),X(.46,.56),h,-8,look=(.7,-.9) if h<b else (.9,.2),mouth='O',legs=True,hands=((-260,800),(260,800))),K_(t))
    def o(c):
        if u>0: r=np.random.default_rng(int(t*12)); [c.drawCircle(ax+X(40,30)+r.uniform(0,X(260,200)),ay+X(130,120)+r.uniform(-40,24),r.uniform(14,40),P((240,210,150),.8)) for i in range(9)]; big(c,'GHISAT RAHA HAI',X(1056,594),X(200,620),X(120,104),W3,16,pop(t,D2(237,224)))
    return post(im,o),C5+(1.0+.01*t,)
# 24 yahi hai chor
def s24(t,d):
    b=.12; im=seabase(t,.86,X((760,1350),(330,860)),X(980,1560)); hit=math.exp(-6*max(0,t-b))*(t>b); y=lerp(-600,X(790,1290),eo(t/.2)); 
    return shake(post(im,lambda c:(chain(c,CW/2+40,-60,CW/2,y-300*X(1.5,1.45)),anchor(c,CW/2,y,X(1.5,1.45),3*math.sin(t*5)),big(c,'YAHI HAI CHOR!',CW/2,X(210,640),X(160,118),RDT,21,pop(t,b+.1,.2),-3))),hit*1.3,t),C5+(1.04-.02*t,)
# 25 das mein saat
def s25(t,d):
    b=D2(247,243)-.05; n1=D2(250,243)-.05; n2=D2(254,243)-.05; im=BP('sy')
    def o(c):
        for i in range(10):
            k=pop(t,.1+i*.05); q=i<7 and t>b+i*.07; x=X(260,190)+(i%5)*X(400,204); y=X(420,850)+(i//5)*X(230,150); 
            if k>0: G(c,x,y,k*X(1.,.60),-6); (TW.box(-150,-30,300,60,(255,190,40),13,28) if not q else [TW.box(-150 if z<0 else 34,-30,116,60,(255,120,60),13,18) for z in(-1,1)]); q and spark(c,0,0,.42); c.restore()
        big(c,'10 MEIN 7',CW/2,X(230,660),X(190,190),RDT,21,pop(t,b)); 
        if t>n1: k=pop(t,n1); G(c,X(700,330),X(900,1310),k*X(.95,.9)); [c.drawLine(-190+i*48,-110,-120+i*30,110,TW.ln(9,(60,110,90))) for i in range(9)]; [c.drawLine(-200+i*14,-100+i*44,200-i*14,-100+i*44,TW.ln(9,(60,110,90))) for i in range(5)]; fish(c,-30,10,.9,t=t); fish(c,70,70,.6,(90,170,240),-1,t); c.restore(); T_('JAAL',X(440,330),X(930,1180),X(70,70),DK_)
        if t>n2: anchor(c,X(1420,860),X(930,1330),X(.62,.48)*pop(t,n2)); T_('LANGAR',X(1740,860),X(930,1160),X(70,70),DK_)
    return post(im,o),C5+(1.0+.008*t,)
# 26 red sea
def s26(t,d):
    h=hold(t); a=D2(269,261)-.05; b=D2(271,261)-.05; im=BP('surf'); wy=X(546,970); y=X(1040,1760); g=X(120,90)*eo((t-a)/.25) if t>a else 0; m=X(1000,560)
    def o(c):
        cab(c,-120,y,m-g,y-10,X(60,56),8,None if g else .5,t); cab(c,m+g,y-10,CW+120,y,X(60,56),8,None if g else .5,t); g and (cut(c,m-g,y-10,1.1),cut(c,m+g,y-10,1.1,-1),int(t*12)%3 and spark(c,m,y-10,.8)); anch(c,t,m+X(90,60),y-X(170,170),X(.56,.5),m+X(420,240),wy-20,X(.9,.75),col=(70,110,170)); t>b and (big(c,'SHAK: JAHAZ',X(560,594),X(330,640),X(130,120),YEL,17,pop(t,b),-3),)
    return shake(post(im,o),math.exp(-7*max(0,t-a))*(t>a),t),C5+(1.0+.012*t,)
def s27(t,d):
    h=hold(t); im=room(1300,1.1,5,'bedn'); im=fig(im,lambda c:(laptop(c,X(1430,620),X(640,900),X(1.0,.95),h,lambda c:(c.drawRect(R(-440,-300,900,600),P((30,40,80))),spinner(c,0,-20,120,h))),P1('girl',X(500,430),X(1330,2020),X(.96,.88),h,eyes='dot',look=(.8,-.2),brow=.8,mouth='flat',hands=((-250,1090),(170,790)),legs=False)),K_(t),'dim',(1500,500),1500); return post(im,lambda c:big(c,'INTERNET DHEEMA',CW/2,X(200,560),X(130,110),RDT,17,pop(t,.25))),C5+(1.0+.014*t,)
# 28 dheema hi kyun
def s28(t,d):
    h=hold(t); b=D2(288,284); im=dfig(seabase(t),lambda c:diver(c,X(560,400),X(1330,1960),X(.98,.90),h,-4+3*math.sin(h*2),look=(.7,-.6),brow=.6,mouth='flat',hands=((-250,1090),(200,760))),K_(t)); return post(im,lambda c:(big(c,'DHEEMA?',X(1450,594),X(430,640),X(180,170),YEL,20,pop(t,.1)),big(c,'BAND NAHI?',X(1450,594),X(680,860),X(170,160),W3,20,pop(t,b)))),C5+(1.0+.016*t,)
# 29 raste kai
def s29(t,d):
    a=D2(297,292)-.05; b=D2(301,292)-.05; im=BP('ocean'); A0,B0,L=net(t); g=.045 if t>a else 0
    def o(c):
        for i,C in enumerate(L):
            al=[tuple(C[j]) for j in(0,48,96,144,192,239)]
            if i==0 and g: p1=C[:int(240*(.5-g))]; p2=C[int(240*(.5+g)):]; [cable(c,[tuple(p[j]) for j in(0,len(p)//3,2*len(p)//3,len(p)-1)],32) for p in(p1,p2)]; spark(c,*C[120],1.0) if int(t*12)%3 else None
            else: cable(c,al,32)
        t<a and packets(c,L[0],t,10,.40,(120,250,255)); t>b and [packets(c,L[i],t+i*.2,9,.36,(130,255,150) if i==1 else (255,230,110)) for i in(1,2)]; a<t<b and packets(c,L[0],t,6,.40,(255,120,110),b=.42)
        node(c,*A0,X(1.,.9),'INDIA',(40,80,168)); node(c,*B0,X(1.,.9),'LONDON',(200,50,70)); big(c,'RAASTE KAI HAIN',X(1160,594),X(150,560),X(120,110),W3,16,pop(t,.2) if t<a else 0); big(c,'TOOTI!',X(1000,860),X(1010,1300),X(96,120),RDT,16,pop(t,a) if t<b else 0); big(c,'GHOOMKAR NIKLA!',X(1160,594),X(150,560),X(120,110),GRT,16,pop(t,b))
    return post(im,o),C5+(1.0+.008*t,)
# 30 ek hi raasta
def s30(t,d):
    b=D2(314,308)-.05; im=BP('ocean',1300,500,1.15); p,q=X((420,840),(330,1500)),X((1640,470),(840,760))
    def o(c): cable(c,[p,(lerp(p[0],q[0],.35),p[1]-20),(lerp(p[0],q[0],.65),q[1]+60),q],40); C,_=curve([p,(lerp(p[0],q[0],.35),p[1]-20),(lerp(p[0],q[0],.65),q[1]+60),q],240); t<b and packets(c,C,t,8,.35,(120,250,255)); node(c,*p,X(1.2,1.1),'EK DESH',(40,80,168),1,on=t<b); node(c,*q,X(1.1,1.),'DUNIYA',(200,50,70)); t>b and (cross(c,(p[0]+q[0])/2,(p[1]+q[1])/2,X(120,110),cl((t-b)/.3),50),big(c,'PHAS GAYE',CW/2+X(200,0),X(1010,1280) if 0 else X(980,1220),X(150,140),RDT,18,pop(t,b+.1))); big(c,'EK HI RAASTA',X(700,594),X(260,560),X(140,130),W3,17,pop(t,.3))
    return post(im,o),C5+(1.0+.012*t,)
# 31 tonga
def s31(t,d):
    h=hold(t); b=D2(325,317)-.05; im=BP('isle'); im=post(im,lambda c:cab(c,X(1500,860),X(900,1500),CW+140,X(1050,1720),X(40,40),20,.5,t)); im=fig(im,lambda c:[P1(k,x,y,s,h+i,eyes='dot',look=(0,0),mouth='grin',hands=((-250,1080),(260,560+40*math.sin(h*9+i)))) for i,(k,x,y,s) in enumerate(X((('isl',820,960,.36),('isl2',1120,980,.36)),(('isl',420,1640,.50),('isl2',720,1660,.50))))],K_(t),'noon',(1500,-200),1700); return post(im,lambda c:(big(c,'TONGA',CW/2,X(200,600),X(170,180),W3,20,pop(t,.1)),big(c,'BAHAR KI TAAR: 1',CW/2,X(1010,1290) if VERT else 370,X(110,104),YEL,15,pop(t,b)))),C5+(1.0+.012*t,)
# 32 jwalamukhi
def s32(t,d):
    a=D2(336,329)-.05; b=D2(339,329)-.05; im=BP('surf'); wy=X(546,970); vx=X(760,430); fy=X(1100,1930); q=max(0,t-a); m=X(1330,840); g=X(100,80)*eo((t-b)/.25) if t>b else 0; y=X(1050,1840)
    def o(c):
        cab(c,-120,y+20,m-g,y,X(54,54),6,None if g else .5,t); cab(c,m+g,y,CW+120,y+10,X(54,54),6,None if g else .5,t)
        if q>0:
            r=np.random.default_rng(3)
            for i in range(46): v=(q*1.1+r.random())%1; k=min(1,q*2); x=vx+r.uniform(-1,1)*(60+X(300,240)*v); yy=fy-X(330,460)-(fy-X(120,330))*v*.86*k; c.drawCircle(x,yy,(40+90*v),P([(90,80,96),(130,116,128),(255,120,40),(255,190,60)][i%4 if v<.35 else i%2],.85*(1-v*.5)))
            for i in range(14): a_=r.uniform(-2.6,-.5); p_=r.uniform(500,1000); v=(q*.8+i*.09)%1; c.drawCircle(vx+p_*math.cos(a_)*v,wy-40+p_*math.sin(a_)*v+900*v*v,16,P((255,110,40))); c.drawCircle(vx+p_*math.cos(a_)*v,wy-40+p_*math.sin(a_)*v+900*v*v,16,TW.ln(6))
        TW.shp(TW.sm([(vx-X(420,330),fy+80),(vx-X(200,170),fy-X(200,300)),(vx-80,fy-X(360,480)),(vx+80,fy-X(360,480)),(vx+X(200,170),fy-X(190,290)),(vx+X(420,330),fy+80)]),(120,78,70),14,-30,-20); TW.shp(TW.sm([(vx-76,fy-X(356,476)),(vx,fy-X(320,440)),(vx+76,fy-X(356,476)),(vx,fy-X(384,504))]),(255,120,40),9,sh=False)
        g and (cut(c,m-g,y,1.1),cut(c,m+g,y,1.1,-1),int(t*12)%3 and spark(c,m,y,.8)); big(c,'DHOOOM!',X(1440,594),X(370,620),X(180,180),RDT,22,pop(t,a,.18),-5)
    return shake(post(im,o),(1.2*math.exp(-1.6*q) if q>0 else 0),t),C5+(1.02,)
# 33 38 din
def s33(t,d):
    h=hold(t); n=int(cl((t-.05)/1.0)*38); b=D2(348,342)-.05; im=BP('isle',dim=.8); im=fig(im,lambda c:[P1(k,x,y,s,h+i,eyes='dot',look=(.4,.5),brow=-.8,mouth='sad',hands=((-250,1080),(150,850))) for i,(k,x,y,s) in enumerate(X((('isl',420,1130,.60),('isl2',1700,1130,.60)),(('isl',290,1760,.66),('isl2',880,1760,.66))))],K_(t),'noon',(1500,-200),1700)
    def o(c): [nosig(c,x+160*s,y-(1290-820)*s,s*.62,-6,t) for x,y,s in X(((420,1130,.6),(1700,1130,.6)),((290,1760,.66),(880,1760,.66)))]; cal(c,CW/2,X(590,960),X(1.9,1.7),-2+3*math.sin(t*30)*(n<38),'DIN','',None,1.); big(c,str(n),CW/2,X(690,1070),X(270,250),RED,4); t>b and big(c,'OFFLINE!',CW/2,X(200,1500),X(150,170),RDT,20,pop(t,b),-3)
    return post(im,o),C5+(1.0+.01*t,)
# 34 khaas jahaz
def s34(t,d):
    b=D2(354,349); im=BP('surf'); wy=X(546,970); x=lerp(X(2700,1700),X(1150,620),eo((t-b+.2)/1.3)); y=X(1050,1840)
    def o(c): cab(c,-120,y+20,X(760,440),y,X(54,54),6); cab(c,X(1000,640),y,CW+120,y+10,X(54,54),6); cut(c,X(760,440),y,1.1); cut(c,X(1000,640),y,1.1,-1); ship(c,x,wy-30+8*math.sin(t*2),X(1.25,1.05),1,(40,120,190),'CABLE SHIP','rep'); big(c,'JODTA KAUN?',CW/2,X(200,540),X(150,140),W3,18,pop(t,.1) if t<b else 0)
    return post(im,o),C5+(1.0+.01*t,)
# 35 kaanta daala
def s35(t,d):
    a=D2(362,359)-.1; f_=D2(366,359); b=D2(370,359)-.05; im=BP('surf'); wy=X(546,970); sx=X(1150,620); y0=X(1050,1840); lift=eio((t-b-.15)/1.2)*X(330,520) if t>b else 0; hy=lerp(wy+40,y0+6,eio((t-a)/(b-a-.1)))-lift; hx=sx+X(560,440)*1.0-X(0,30)
    hx=X(1150+555,620+410); hx2=X(900,560) if 0 else hx
    def o(c):
        cab(c,-120,y0+20,X(560,250),y0,X(54,54),6); q=[(hx-X(560,430),y0+10),(hx-X(200,150),y0-lift*.45),(hx,hy+20 if t>b else y0),(hx+X(180,90),y0-lift*.4),(CW+160,y0+10)]; cable(c,q,X(54,54)); ship(c,sx,wy-30+8*math.sin(t*2),X(1.25,1.05),1,(40,120,190),'CABLE SHIP','rep'); wl(c,[(hx+X(18,0),wy-X(290,250)),(hx,hy-90)],14,DK_); wl(c,[(hx+X(18,0),wy-X(290,250)),(hx,hy-90)],7,(200,204,214))
        G(c,hx,hy,1.1); [TW.limb([(0,-90),(0,10),(q_*60,30),(q_*84,-24)],24,(150,154,170),9) for q_ in(-1,1)]; c.restore(); u=(t-f_); fx=hx-X(500,420)+X(420,340)*eo(u/.8) if u>0 else -300; u>0 and fish(c,fx if u<1.1 else fx-900*(u-1.1),y0-X(230,330)+10*math.sin(t*4),1.,flip=-1 if u<1.1 else 1,t=t); big(c,'MACHHLI? NAHI!',X(760,594),X(235,540),X(104,120),W3,16,pop(t,f_+.4) if t<b else 0); big(c,'TAAR PAKDI!',X(760,594),X(235,540),X(120,140),YEL,17,pop(t,b))
    return post(im,o),C5+(1.0+.008*t,)
# 36 kaata joda wapas
def s36(t,d):
    h=hold(t); a=D2(375,373)-.05; b=D2(376,373)-.05; e=D2(378,373)-.05; im=BP('deck'); y=X(700,1240); m=CW/2; g=X(260,190); im=fig(im,lambda c:[P1('eng',x,X(1330,1960) if 0 else yy,s,h+i,eyes='dot',look=((.8,-.8)[i],.3),mouth='smile',brow=.1,hands=((-200,960),(300,760)) if i==0 else ((-300,760),(200,960)),legs=False) for i,(x,yy,s) in enumerate(X(((300,1290,.80),(1812,1290,.80)),((220,1950,.76),(970,1950,.76))))],K_(t),'noon',(1500,-200),1700); dn=X(700,1000)*eio((t-e-.1)/.8) if t>e+.1 else 0
    def o(c):
        c.save(); c.translate(0,dn); cab(c,-160,y,m-g,y,X(80,80),0); cab(c,m+g,y,CW+160,y,X(80,80),0)
        if t<a+.6: k=t-a; c.save(); c.translate(0,max(0,k)**2*2600); c.rotate(0); TW.box(m-g,y-40,2*g,80,(120,90,80),14,20); T_('TOOTA',m,y+22,X(70,60),W3); c.restore()
        if t>b: x=lerp(-600,m,eo((t-b)/.3)); TW.box(x-g,y-46,2*g,92,(90,220,130),14,24); T_('NAYA',x,y+24,X(76,68),DK_); t>b+.3 and t<b+.6 and spark(c,m-g,y,.9); t>b+.3 and t<b+.6 and spark(c,m+g,y,.9)
        c.restore(); lab,c_,t0=(('KAATA',RDT,a),('JODA',GRT,b),('PAANI MEIN!',W3,e))[(t>b)+(t>e)*1]; t>a and big(c,lab,m,X(260,600),X(180,160),c_,20,pop(t,t0,.2),-3)
    return post(im,o),C5+(1.0+.01*t,)
# 37 india ke paas 0
def s37(t,d):
    b=D2(389,382)-.05; e=D2(394,382)-.1; im=BP('surf'); wy=X(546,970)
    def o(c):
        x=X(700,430); 
        if t<e+.2: s=skia.Paint(AntiAlias=True,Color=A8(W3,230),Style=skia.Paint.kStroke_Style,StrokeWidth=11,PathEffect=skia.DashPathEffect.Make([34,24],t*40)); G(c,x+X(250,140),wy-40,X(1.2,1.05)); c.drawPath(TW.sm([(-460,-70),(-300,-40),(300,-40),(500,-110),(400,110),(-360,110)]),s); c.drawRect(R(90,-300,150,250),s); c.drawCircle(-60,-130,90,s); c.restore(); big(c,'?',x+X(250,140),wy+30,170,W3,18,pop(t,.4))
        t<e and big(c,'INDIA KE PAAS',CW/2,X(170,530),X(110,120),W3,15,pop(t,.1)); b<t<e and big(c,'0',CW/2,X(1000,1600),X(330,360),RDT,28,pop(t,b,.2))
        if t>e: xx=lerp(X(2700,1800),X(1100,600),eo((t-e)/1.0)); ship(c,xx,wy-30+8*math.sin(t*2),X(1.25,1.05),1,(120,90,170),'VIDESHI','rep'); big(c,'BAHAR SE BULAO',CW/2,X(190,530),X(140,120),YEL,18,pop(t,e+.1))
    return post(im,o),C5+(1.0+.01*t,)
# 38 kiski
def s38(t,d):
    im=BP('sea'); y=X(860,1500); return post(im,lambda c:(cab(c,-120,y,CW+120,y-10,X(110,110),16,.5,t),wl(c,[(CW/2,y),(CW/2+30,y-120)],10,DK_),G(c,CW/2+30,y-X(270,300),pop(t,.1)*X(1.,1.),6+5*math.sin(t*3)),TW.box(-330,-150,660,290,(255,236,196),16,24),c.drawCircle(-280,-6,20,P((60,130,190))),T_('MAALIK KAUN?',36,30,92,DK_,490),c.restore())),C5+(1.0+.016*t,)
# 39 google meta
def reel(c,x,y,s,lab,col,k,t,tcol=W3):
    if k<.02: return
    G(c,x,y,s*k); c.drawCircle(10,14,250,P((30,16,44),.35)); TW.shp(skia.Path().addCircle(0,0,250),(255,190,40),16); [c.drawCircle(0,0,200-i*36,TW.ln(9,(176,92,20))) for i in range(3)]; TW.box(-240,-80,480,160,col,14,24); T_(lab,0,36,104,tcol,420); c.restore()
def s39(t,d):
    b=D2(411,404)-.05; e=D2(413,404)-.05; a=D2(415,404); im=BP('surf',dim=1.); wy=X(546,970)
    def o(c):
        if t<b: k=pop(t,.1); G(c,CW/2,X(720,1150),X(1.4,1.4)*k); [TW.limb([(q*90,150),(0,-250)],22,(230,70,60),9) for q in(-1,1)]; [c.drawLine(-70+i*16,90-i*80,70-i*16,90-i*80,TW.ln(12,(230,70,60))) for i in range(4)]; [c.drawArc(R(-60-i*50,-310-i*50,120+i*100,120+i*100),200,140,False,TW.ln(11,W3)) for i in range(int(t*4)%4)]; c.restore(); big(c,'TELECOM COMPANIES',CW/2,X(215,560),X(112,100),W3,17,pop(t,D2(405,404)))
        else:
            y=X(1010,1700); k=cl((t-a+.2)/1.6); cab(c,-120,y,lerp(0,CW+140,k),y,X(50,50),6,.6,t); cab(c,-120,y+X(80,90),lerp(0,CW+140,k*.9),y+X(80,90),X(50,50),6,.6,t+.3); reel(c,X(640,594),X(560,860),X(1.15,.95),'GOOGLE',(50,120,240),pop(t,b),t); reel(c,X(1480,594),X(560,1380) if not VERT else 1400,X(1.15,.95),'META',(40,60,120),pop(t,e),t); big(c,'KHUD BICHHA RAHE',CW/2,X(170,540),X(120,104),YEL,16,pop(t,a))
    return post(im,o),C5+(1.0+.008*t,)
# 40 sadak bhi unki
def s40(t,d):
    h=hold(t); b=D2(427,420)-.05; im=BP('rd').copy()
    def f(c):
        G(c,X(500,330),X(860,1300),X(1.05,1.)); TW.box(-250,-330,500,460,(250,214,130),15,10); TW.box(-190,-130,250,250,(120,190,226),11,8); TW.box(90,-130,120,260,(150,86,50),11,8); [TW.box(-290+i*96.7,-250,97,110,((230,70,60),W3)[i%2],9,10,False) for i in range(6)]; TW.box(-270,-420,540,120,(50,120,240),12,14); T_('APP KI DUKAAN',0,-338,66,W3,500); c.restore()
    im=fig(im,f,(N[0],0,1),'noon',(1500,-200),1700); k=eio((t-b)/.6)
    if k>0:
        m=np.zeros((CH,CW),np.float32); sc=1.7778 if VERT else 1.; Y=lambda y:(y-594)*sc+CH/2; XX_=lambda y,q:CW/2+q*(y-575)*1.05*sc; y1=lerp(1210,585,k); cv2.fillPoly(m,[np.int32([(XX_(1210,-1),Y(1210)),(XX_(1210,1),Y(1210)),(XX_(y1,1),Y(y1)),(XX_(y1,-1),Y(y1))])],1.); m=cv2.GaussianBlur(m,(0,0),5)[...,None]*.8; g=im.astype(np.float32).mean(2,keepdims=True)/105; im=np.clip(im*(1-m)+m*np.float32((255,190,40))*np.clip(g,.55,1.5),0,255).astype(np.uint8)
    return post(im,lambda c:(big(c,'DUKAAN UNKI',X(1350,594),X(330,580),X(140,140),W3,18,pop(t,.4)),big(c,'SADAK BHI UNKI!',X(1430,594),X(620,1560),X(118,120),YEL,18,pop(t,b+.1)))),C5+(1.0+.01*t,)
# 41 taar judi, ghar bhaaga
def drip(c,x,y,s,t): [c.drawCircle(x+(-150+i*60)*s,y+((t*2+i*.37)%1)*420*s,11*s/.6,P((150,220,250))) for i in range(6)]
def s41(t,d):
    h=hold(t); b=D2(433,431)-.1; e=D2(439,431)-.05
    if t<b: im=BP('sea'); y=X(860,1300); return post(im,lambda c:(cab(c,-120,y,CW+120,y,X(110,110),10,.9,t),lite(c,CW/2,y,220,(130,255,150),int(230*math.exp(-3*t))),big(c,'JUD GAYI!',CW/2,X(420,760),X(210,200),GRT,22,pop(t,.05,.2)))),C5+(1.03,)
    if t<e: u=(h-b)/(e-b); x=lerp(X(100,-100),X(1700,1000),u); y=X(1090,1760); s=X(.64,.88); im=shadow(BP('chai',900),[(x,y,240)],.4); im=fig(im,lambda c:diver(c,x,y,s,h,8,legs=True,walk=h*3.,look=(.9,0),mouth='open',hands=((-250,860),(290,700))),K_(t),'noon',(1500,-200),1700); return post(im,lambda c:([c.drawOval(R(x-160-i*150,y-8,90,24),P((150,220,250),.8)) for i in range(7)],drip(c,x,y-620*s,s,t))),C5+(1.02,)
    im=room(); q=t-e; im=fig(im,lambda c:laptop(c,CW/2,X(620,1080),X(1.5,1.10),h,lambda c:office(c,h,'smile',look=(0,0)) if h>e+.25 else (c.drawRect(R(-440,-300,900,600),P((90,220,130))))),K_(t)+(3,),'day',(1500,200),1700); return post(im,lambda c:(big(c,'CALL WAPAS!',CW/2,X(200,600),X(170,132),GRT,20,pop(t,e+.1)),)),C5+(1.03,)
# 42 sorry raju
def s42(t,d):
    h=hold(t); b=D2(446,442)-.05; im=room(blur=8); im=fig(im,lambda c:laptop(c,CW/2,X(680,1230),X(1.6,1.10),h,lambda c:office(c,h,'open',h>.5,look=(.2,0),brow=-.8)),K_(t)+(1,),'day',(1500,200),1700); return post(im,lambda c:(t<b and bub(c,'Sorry Raju...',CW/2,X(170,680),X(100,110),(40,X(90,110)),W3,pop(t,D2(444,442)-.05,.22)),t>=b and bub(c,X('Hamara internet chala gaya tha!','Hamara internet|chala gaya tha!'),CW/2,X(170,660),X(76,100),(40,X(90,110)),YEL,pop(t,b,.22)))),C5+(1.0+.014*t,)
# 43 machhli giri
def s43(t,d):
    h=hold(t); b=D2(457,451)-.15; e=D2(458,451)-.05; im=room(1100,1.1,5); x,y,s=CW/2-X(260,60),X(1340,1920),X(1.04,1.04)
    im=fig(im,lambda c:P1('rajut',x,y,s,h,eyes='dot' if h<b or h>e else 'big',look=(0,-.8) if h<b else (.8,.6) if h<e else (0,0),brow=.2 if h<e else .3,mouth='flat' if h<e else 'open' if h<d-.5 else 'grin',talk=e<h<d-.6,hands=((-250,1090),(250,1090)) if h<e else ((-250,1090),(330,700)),legs=False,front=tie,blink=None),K_(t),'day',(1500,200),1700)
    def o(c):
        drip(c,x,y-760*s,s,t); v=t-b; fx,fy=(x+20,y-1045*s) if v<0 else (x+40+X(420,300)*min(v,.7),y-1045*s-260*math.sin(min(1,v/.5)*math.pi)*(v<.5)+(1500*max(0,v-.25)**2 if v>.25 else 0)); fy<CH+100 and (c.save(),c.translate(fx,fy),c.rotate(90+300*max(0,v) if v>0 else 10*math.sin(t*16)),fish(c,0,0,X(.9,.9),t=t),c.restore()); t>e and bub(c,X('Main theek kar aaya, sir!','Main theek|kar aaya, sir!'),X(1370,680),X(280,620),X(76,104),(X(-300,-60),X(150,130)),YEL,pop(t,e+.3,.22)); 0<v-.55<.8 and big(c,'CHHAP!',x+X(560,320),X(1000,1300),X(110,110),W3,15,pop(v,.55,.15),8)
    return post(im,o),C5+(1.0+.014*t,)
# 44 comment
def s44(t,d):
    h=hold(t); b=D2(475,466)-.05; im=BP('sb'); im=fig(im,lambda c:P1('raju',X(560,CW/2),X(1330,1960),X(1.02,1.02),h,eyes='big' if h<b else 'dot',look=(.8,-.2) if h<b else (0,0),brow=-.8 if h<b else .3,mouth='sad' if h<b else 'open',talk=h>b,hands=((-250,1090),(320,640)) if h>b else ((-190,700),(190,700)),legs=False),K_(t),'day',(1500,200),1700)
    def o(c):
        cx,cy=X((1500,600),(594,760)); t<b and (spinner(c,cx,cy-40,X(200,150),t),big(c,'GALAT TIME PAR?',cx,X(980,540) if not VERT else 540,X(110,110),W3,15,pop(t,D2(470,466)))); 
        if t>=b: k=pop(t,b,.22)*(1+.04*math.sin(t*9)); G(c,cx,X(560,640),k,-3); TW.box(-430,-110,860,220,(230,60,70),15,40); T_('COMMENT KARO',0,42,104,W3,800); c.restore(); big(c,'Kab gaya tha?',cx,X(780,840),X(110,100),YEL,15,pop(t,b+.25))
    return post(im,o),C5+(1.0+.01*t,)
# 45 router ko mat maarna
def s45(t,d):
    h=hold(t); b=D2(484,478)-.05; im=room(1500,1.1,5); im=fig(im,lambda c:P1('raju',X(520,320),X(1330,1850),X(.98,.86),h,eyes='dot',look=(.9,.2),brow=-.6 if h<b else .5,mouth='flat' if h<b else 'smile',hands=((-250,1080),(X(430,320),480 if h<b+.2 else 820)),legs=False),K_(t),'day',(1500,200),1700)
    return post(im,lambda c:(rout(c,X(1330,850),X(760,1290),X(1.6,1.1),t,3*math.sin(t*50) if t<b+.2 else 0,t>b+.4,(-.9,-.6) if t<b+.4 else (-.5,0)),t>b and big(c,'MAT MAARNA!',X(1330,594),X(320,640),X(160,122),YEL,19,pop(t,D2(486,478)-.05),-3))),C5+(1.0+.012*t,)
# 46 langar daal diya
def s46(t,d):
    h=hold(t); b=D2(493,488)-.05; e=VEND-A(488); im=BP('surf'); wy=X(546,970); y=X(1080,1890); ay=lerp(wy-60,y-X(150,150),eio((t-b)/.9)) if t>b else wy-60; hit=math.exp(-6*max(0,t-b-.9))*(t>b+.9); g=0
    def o(c):
        cab(c,-120,y,CW+120,y-6,X(52,52),6,.5 if t<b+.9 else None,t); ax=X(900,480); anch(c,t,ax,ay,X(.62,.60),ax+X(420,300),wy-20,X(1.0,.88)); t>b+.9 and (spark(c,ax,y-20,1.1) if int(t*12)%3 else None); fish(c,X(300,200)+60*t,X(820,1400)+10*math.sin(t*3),.8,flip=-1,t=t); fish(c,X(1700,900)-50*t,X(900,1550)+10*math.sin(t*3+1),.7,(250,210,70),1,t); big(c,'OOPS!',X(1560,594),X(260,620),X(200,210),RDT,22,pop(t,b+1.0,.2),-5) if t<e+.6 else None
        if t>=e+.6: G(c,X(1500,594),X(300,640),pop(t,e+.6)); TW.box(-470,-140,940,280,YEL,15,34); T_('Internet kab gaya tha?',0,-22,78,DK_,880); T_('Comment karo',0,80,82,RED); c.restore()
    return shake(post(im,o),hit,t),C5+(1.0+.01*t,)
W_=lambda i,o=0:max(0,A(i)+o)
ST=[0,8,13,21,28,40,48,52,63,70,81,90,104,120,132,146,160,167,174,183,192,203,220,224,240,243,261,277,284,292,308,317,329,342,349,359,373,382,399,404,420,431,442,451,466,478,488]
FS=[globals()[f's{i:02d}'] for i in range(47)]; assert len(ST)==47
SC=[(0 if i==0 else W_(w,-.08),f) for i,(w,f) in enumerate(zip(ST,FS))]
SOFT={4,8,13,17,23,28,31,34,38,41}
TAGS={0:'',10:'Mumbai',26:'Red Sea, 2025',32:'2022'}; TAGS={k:v for k,v in TAGS.items() if v}; TAGD={}
EXA={29,14}
CAP=[(0,'Aapka internet |kahan se| aata hai?'),(6,'|Aasman| se?'),(8,'Nahi. |Samundar ke neeche se.'),(13,'Ek taar hai, |paani ke pipe jitni patli.'),(21,'Aur aaj kisi ne |use kaat diya.'),(28,'Raju ka |interview| chal raha tha.'),(34,'London ki company, |sapnon wali naukri.'),(40,'Boss ne poocha, |"Raju, tum hamare yahan kyun..."'),(48,'Aur |screen ruk gayi.'),(52,'Raju ne router ko |thapthapaya.'),(57,'Phir |thappad| maara.'),(60,'Kuch |nahi hua.'),(63,'To Raju |taar ke peeche| chal pada.'),(70,'Ghar se gali, gali se sadak,'),(76,'aur sadak se |seedha samundar!'),(81,'Mumbai ka |ek beach.'),(85,'Yahan |6 kilometre| ke andar'),(90,'India ki 18 mein se |kam se kam 13 cables| nikalti hain.'),(104,'Upar log |bhutta| kha rahe hain.'),(110,'Neeche se poore desh ke |video call| ja rahe hain.'),(120,'Par |satellite| kyun nahi?'),(124,'Satellite ke hisse |bahut kam| aata hai.'),(132,'Deshon ke beech ka |95% se zyada| internet'),(141,'|inhi taaron| se chalta hai.'),(146,'Andar |baal jitne patle| kaanch ke dhaage hain.'),(156,'Unmein |roshni| daudti hai.'),(160,'Aapka "hello" |roshni bankar| London pahunchta hai.'),(167,'Raju ne mask pehna |aur kood gaya.'),(174,'Neeche |taar kati| padi thi.'),(179,'Aur saamne |ek shark!'),(183,'Raju chillaya, |"Tune khaya mera internet?"'),(189,'Shark bechari |chup.'),(192,'Log saalon se |shark ko hi chor| maante hain.'),(203,'Par |2007 se 2014| tak'),(212,'shark ne |ek bhi taar| kharab nahi ki.'),(220,'To |asli chor| kaun?'),(224,'Raju ne upar dekha. |Ek jahaz| khada tha.'),(232,'Uska |langar| zameen par ghisat raha tha.'),(240,'Yahi hai |chor!'),(243,'|10 mein se kareeb 7 baar,'),(249,'taar |jaal ya langar| se hi tootti hai.'),(261,'2025 mein |Red Sea| mein bhi taarein kati.'),(271,'Shak |ek jahaz par| hi gaya.'),(277,'Aur India tak |internet dheema| pad gaya.'),(284,'Par |dheema hi kyun?| Band kyun nahi hua?'),(292,'Kyunki |raaste kai| hain.'),(296,'Ek taar tooti, to data |doosri taar se ghoomkar| nikal jaata hai.'),(308,'Jiske paas |ek hi raasta| ho, wo phansta hai.'),(317,'|Tonga| ke paas bahar ki |ek hi taar| thi.'),(329,'2022 mein samundar ke neeche |jwalamukhi phata,'),(338,'aur |taar toot gayi.'),(342,'|38 din| tak poora desh lagbhag |offline!'),(349,'Ab ise |jodta kaun| hai?'),(354,'Ek |khaas jahaz| aata hai.'),(359,'Wo |kaanta| daalta hai, jaise machhli pakadte hain.'),(369,'Par pakadta |taar| hai.'),(373,'Toota hissa kaata, |naya joda,'),(378,'aur |wapas paani mein.'),(382,'India ke paas abhi aisa apna |ek bhi jahaz nahi| hai.'),(394,'|Bahar se| bulana padta hai.'),(399,'Aur ye taarein hain |kiski?'),(404,'Pehle |telecom companies| ki hoti thi.'),(410,'Ab |Google aur Meta| apni taarein khud bichha rahe hain.'),(420,'Jis sadak par unki dukaan chalti hai,'),(427,'wo |sadak bhi unki.'),(431,'Taar |judi.'),(433,'Raju |geele kapdon mein| ghar bhaaga.'),(439,'Call |wapas aayi!'),(442,'Boss bola, |"Sorry Raju,'),(446,'hamara |internet chala gaya tha."'),(451,'Raju ke baalon se |ek machhli giri.'),(458,'"Koi baat nahi sir, |main theek kar aaya."'),(466,'Aapka internet kabhi |sabse galat time| par gaya hai?'),(475,'Kab, |comment karo.'),(478,'Agli baar video ruke, |to router ko mat maarna.'),(488,'Shayad samundar mein kisi ne |langar daal diya| hai.')]
CT=[A(i)-.04 for i,_ in CAP]+[VEND+.35]
_M=open('/home/claude/studio/projects/map-ink/film_m.py').read(); i_=_M.index('def idx(t)'); FR=_M[i_:].replace("if i==0: out2(c,'m3',650,214,100,WH3,10); out2(c,'m4',650,368,138,(255,216,40),13)","if t<2.75: out2(c,'s1',620,210,118,WH3,12); out2(c,'s2',620,384,150,(255,216,40),14)")
if ARG[0].endswith('film_s.py') or ARG[1:2]==['none']: exec(FR if ARG[1:2]!=['none'] else FR.split("if __name__=='__main__':")[0])
