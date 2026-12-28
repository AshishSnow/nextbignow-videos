exec(open('kit_m.py').read())
AL=json.load(open('work/align.json')); A=lambda i:AL[i][1]; VEND=179.10; DUR=VEND+3.0; FPS=24
def big(c,s,x,y,z,col=YEL,e=13,k=1.,r=0): k>.02 and TW.big(s,x,y,z,col,e,r,k)
def pop(t,a,d=.28): return back((t-a)/d) if t>a else 0.
N=[0]
def K_(t): return (N[0],int(t*12+1e-6))
def shake(im,q,t): return cv2.warpAffine(im,np.float32([[1,0,14*q*math.sin(t*90)],[0,1,18*q*math.cos(t*80)]]),(CW,CH),borderMode=cv2.BORDER_REPLICATE) if q>.03 else im
def lines_(c,t,n=22,cx=1056,cy=560,a=.5):
    r=np.random.default_rng(4)
    for i in range(n): b=r.uniform(0,6.28); u=(t*1.8+r.random())%1; q0=420+900*u; q1=q0+110+160*u; c.drawLine(cx+q0*math.cos(b),cy+.7*q0*math.sin(b),cx+q1*math.cos(b),cy+.7*q1*math.sin(b),skia.Paint(AntiAlias=True,Color=skia.Color(255,255,255,int(255*a*math.sin(math.pi*u))),StrokeWidth=5+7*u,StrokeCap=skia.Paint.kRound_Cap))
def roadz(n,t,sp=.10,blur=0): 
    """slow push down the street"""
    return crop(PLT(n),1056,590,1.0+sp*t,blur)
def jig(h,a=8): return a*math.sin(h*21)
CART=dict(eyes='big',look=(.8,-.3),brow=-.1,mouth='grin',tilt=4,blink=False)
def cart(im,x,y,s,h,walk=None,L='noon',src=(1500,-200),full=1.,kind='raju',key=0,**k):
    q=s/.68; tx,ty,ts=x+420*q,y+5,1.18*q; hop=abs(math.sin((walk or 0)*2*math.pi))*7; im=shadow(im,[(x+10,y-5,300*q),(tx+20,y-5,520*q)],.45)
    if full>0: im=post(im,lambda c:phones(c,tx,ty-hop,ts))
    def f(c): P1(kind,x,y,s,h,**{**CART,**dict(walk=walk,hands=((130,905),(290,960))),**k}); thela(c,tx,ty-hop,ts,False,0,(walk or 0)*9)
    return fig(im,f,K_(h)+(key,),L,src,1700)
# ================================================================= shots (t local, d length)
def s00(t,d):
    h=hold(t); im=roadz('jd',t+.2,.035); j=jig(h); im=shadow(im,[(640,1160,330)],.4)
    im=fig(im,lambda c:rider(c,'raju',640+4*math.sin(h*5),1165+j,.57,h,lean=2.4*math.sin(h*2.2),eyes='big' if h>1.9 else 'dot',look=(.85,-.2) if h>.7 else (0,0),brow=-.4 if h>1.9 else .1,mouth='O' if h>1.9 else 'grin',blink=False),K_(t),'noon',(1500,-200),1700)
    return post(im,lambda c:ph(c,1660+4*math.sin(t*3),660,1.24,6+math.sin(t*2),lerp(.86,1,pop(t+.3,0)),cl((t-1.0)/1.6),t=t)),(.5,.5,1.0+.012*t)
def s01(t,d):
    h=hold(t); b=A(17)-A(10); im=roadz('rd',t,.02); r1=cl((t-(A(15)-A(10)))/.35); r2=cl((t-(A(20)-A(10)))/.35); out1=max(0,t-(A(17)-A(10)-.1))
    im=shadow(im,[(620,1090,230)]+([(1500,1090,150)] if t>b else []),.4*(1 if out1<.1 else .3))
    if out1<.7:
        im=fig(im,lambda c:P1('pol',620,1090+1500*out1**2,.62,h,eyes='dot' if r1<=0 else 'big',look=(.6,0),brow=.2,mouth='flat' if r1<=0 else 'O',hands=((-250,1080),(300,560+60*math.sin(h*9))),tilt=-14*out1),K_(t),'noon',(1500,-200),1700)
    def o(c):
        c.save(); c.translate(0,1500*out1**2); cross(c,620,690,210,r1,64); c.restore()
        k=pop(t,b-.05); k>0 and camera_(c,1440,1090,1.25*k); cross(c,1560,480,180,r2,60)
        for i in range(3): u=(t*1.4+i/3)%1; k>.9 and c.drawCircle(1600,430,60+150*u,skia.Paint(AntiAlias=True,Color=skia.Color(255,255,255,int(150*(1-u))),Style=skia.Paint.kStroke_Style,StrokeWidth=10)) if r2<=0 else None
    return post(im,o),(.5,.5,1.0+.012*t)
cv('pol','uncle',top=(250,250,246),leg=(40,60,120),hair='cap',cap=(40,70,150)); 
CAPW=(250,250,250)
def s02(t,d):
    h=hold(t); e=A(30)-A(21); u=(t-(A(30)-A(21)-.05))*.8; im=shadow(BG('berlin',1056,640,1.12),[(1056,1080,620)],.5)
    if u>0: im=post(im,lambda c:phones(c,1056,1080,1.75))
    im=fig(im,lambda c:thela(c,1056,1080,1.75,False),K_(0)+(1,),'dusk',(1050,560),1300)
    def o(c):
        v=max(0,u); X=1400*v**1.6; Y=-900*v**1.3; w=(1-cl(v*1.5))*14*math.sin(t*3)
        if v<1.1:
            c.save(); c.translate(1056+X,560+Y); c.rotate(40*v); c.scale(1.12,1.12); TW.shp(TW.sm([(-390,330),(-330,60),(-240+w,-190),(-60,-270),(120+w,-262),(270,-160),(350,80),(400,330),(300,300),(200,346),(90,304),(-20,350),(-140,304),(-260,350)]),(206,50,120),14,-40,-26); [c.drawPath(TW.sm([(a_,-150),(a_*1.25+w,60),(a_*1.4,270)],False),TW.ln(8,(150,26,86))) for a_ in(-180,-50,90,210)]; T_('?',0,110,260,YEL); c.restore()
        if u>.1:
            for i in range(8): a=i*.785+t*.5; q=.5+.5*math.sin(t*9+i); x,y=1056+640*math.cos(a),560+400*math.sin(a); [c.drawLine(x-p*30*q,y-r_*30*q,x+p*30*q,y+r_*30*q,TW.ln(11,(255,255,255))) for p,r_ in((1,0),(0,1))]
    return post(im,o),(.5,.54,1.04+.05*eio(t/d))
def s03(t,d):
    h=hold(t); a=A(36)-A(33); n=int(cl((t-.25)/(A(38)-A(33)-.1))*99); im=shadow(BG('berlin',900,700,1.6,5),[(1130,1130,800)],.5)
    rows=(6,5,4); tot=int(n/99*15+.01)
    def f0(c):
        k=0; G(c,1130,1130,1.62); r=np.random.default_rng(5)
        for j_,m in reversed(list(enumerate(rows))):
            for i in range(m): r.uniform()
        for j_,m in enumerate(rows):
            for i in range(m):
                if k<tot or (k==tot and n<99):
                    v=0 if k<tot else 1-cl(((t-.25)/(A(38)-A(33)-.1)*15)%1); xx=-(m-1)*41+i*82-2; yy=-372-j_*92-420*v; c.save(); c.translate(xx,yy); c.rotate((-1)**k*6+60*v); TW.box(-37,-70,74,140,(40,38,50),7,14,False); c.drawRRect(skia.RRect.MakeRectXY(R(-28,-58,56,116),7,7),P((226,238,214))); c.drawLine(4,58,-4,-58,skia.Paint(AntiAlias=True,Color=skia.Color(214,28,36),StrokeWidth=13)); c.drawCircle(1,18,9,P(BLU)); c.restore()
                k+=1
        c.restore()
    im=post(im,f0); b=6*math.exp(-6*((t*9)%1))*(n<99); im=fig(im,lambda c:thela(c,1130,1130+b,1.62,False),K_(t)+(1,),'dusk',(1050,200),1500)
    return post(im,lambda c:(big(c,f'{n}',330,560,320,YEL,24,1+.3*math.exp(-7*max(0,t-(A(38)-A(33)-.1))) if n==99 else 1),big(c,'PHONE',330,700,120,WH3,16))),(.5,.5,1.0+.02*t)
def s04(t,d):
    h=hold(t); x=lerp(200,900,h/d); return cart(BG('rd'),x,1080,.60,h,h*1.5),(lerp(.44,.56,t/d),.60,1.16)
def mapw(t,rot=0): return PLT('mw')
def cartm(c,x,y,s,r=0): G(c,x,y,s,r); [TW.box(-34+i*24,-86-(i%2)*8,20,44,(40,38,50),5,4,False) for i in range(4)]; TW.shp(TW.poly((-66,-54),(66,-54),(44,10),(-44,10)),(214,58,50),9); c.drawCircle(0,20,18,P((50,46,58))); c.drawCircle(0,20,18,TW.ln(7)); TW.limb([(-66,-44),(-116,-60)],10,(190,126,76),6); c.restore()
def s05(t,d):
    b=A(53)-A(46)-.05; u=lerp(.18,.66,t/d); g=cl((t-b+.35)/.55); hit=math.exp(-7*max(0,t-b))*(t>b)
    def o(c):
        route(c,CM,GO_); t>b-.35 and route(c,CM,JAM,max(0,.42-.40*g),min(1,.42+.44*g)); r=np.random.default_rng(3)
        for i in range(26): v=u-.10*r.random()-.005*i%.04; x,y,_=at(CM,v); dotp(c,x+r.uniform(-16,16),y+r.uniform(-20,20),9)
        x,y,_=at(CM,u); cartm(c,x,y-20-6*abs(math.sin(t*9)),1.9)
        big(c,'JAM!',1056,390,250,(255,80,70),22,pop(t,b,.22),-4)
    return shake(post(mapw(t),o),hit,t),(.5,.54,lerp(1.32,1.06,eio(t/d)))
def s06(t,d):
    h=hold(t); b=A(60)-A(56); im=cart(BG('rd'),720,1010,.42,h,None,look=(0,0),brow=0,mouth='flat',eyes='dot',blink=(b+.3<h<b+.42) or (b+.9<h<b+1.0))
    def o(c):
        u=(t*.32)%1.2; x=-100+2500*u; c.save(); c.translate(x,1090-40*abs(math.sin(t*5))); c.rotate(t*300); [c.drawArc(R(-46+i*5,-46+i*4,92-i*9,92-i*8),i*50,250,False,TW.ln(7,(170,120,60))) for i in range(5)]; c.restore()
        k=pop(t,.05); 
        if t<b+.1: G(c,1560,420,k,-5); TW.box(-250,-100,500,200,WHT_,13,26); T_('JAM: 0',0,40,120,RED); c.restore()
        big(c,'BAS THELA!',1420,440,120,YEL,16,pop(t,A(61)-A(56)),-4) if t>=b+.1 else None
    return post(im,o),(.46,.60,1.10+.05*t/d)
def s07(t,d):
    h=hold(t); b=A(67)-A(63); w=h<1.3; im=shadow(roadz('rk',t,.02),[(800,1150,360)],.45); y0=700*max(0,1-h/.35)**2
    im=fig(im,lambda c:rider(c,'raju',800,1160+y0+jig(h,6),.74,h,lean=2*math.sin(h*2),eyes='dot',look=(0,0) if w else (.7,0),brow=.2 if w else -.1,mouth='grin' if w else 'smile',hands=((-268,812),(330,470+50*math.sin(h*13))) if w and h>.4 else ((-268,812),(268,812)),talk=False),K_(t),'dusk',(1650,460),1100)
    def o(c):
        k=pop(t,A(65)-A(63)-.05); G(c,1480,420,k,-4); TW.box(-250,-96,500,192,(226,50,60),14,96) if k>.02 else None; k>.02 and T_('RAJU',0,50,140,WH3); c.restore()
        clock(c,1370,770,140*pop(t,A(69)-A(63)-.1),7,0) if t>A(69)-A(63)-.1 else None
        k=pop(t,A(73)-A(63)); 
        if k>0: G(c,1740,760,k,7); TW.box(-150,-200,300,400,(255,236,210),12,16); TW.box(-120,-170,240,340,(200,30,70),7,10); T_('SHUBH',0,-60,56,YEL); T_('VIVAH',0,10,70,YEL); T_('8 baje',0,96,50,WH3); c.restore()
    return post(im,o),(.5,.5,1.0+.012*t)
def s08(t,d):
    h=hold(t); b=A(83)-A(77); op=eio((t-.35)/.5); late=h>b
    im=fig(BG('rk',1500,560,1.8,7),lambda c:P1('raju',620,1330,1.0,h,eyes='dot' if not late else 'big',look=(.85,.25) if not late else (.3,0),brow=.2 if not late else -.9,mouth='smile' if not late else 'sad',hands=((-250,1080),(430,900)),legs=False,sweat=late,blink=False),K_(t),'dusk',(1750,300),1100)
    def o(c):
        ringbox(c,1330,840+10*math.sin(t*2),1.65,op,t)
        k=pop(t,A(86)-A(77)-.05)
        if k>0: G(c,1500,340,k,-5); TW.box(-430,-105,860,210,(200,24,44),15,24); T_('SHAADI RUKI!',0,46,120,WH3,800); c.restore()
    return post(im,o),(.5,.5,1.0+.02*t)
def s09(t,d):
    h=hold(t); b=A(94)-A(88)-.08; g=h>b; im=fig(BG('rk',700,560,1.7,7),lambda c:P1('raju',560,1330,.98,h,eyes='dot' if not g else 'big',look=(.9,.1),brow=.1 if not g else -.3,mouth='flat' if not g else 'O',hands=((-250,1080),(400,860)),legs=False),K_(t),'dusk',(1750,300),1100)
    y=lerp(1500,620,back(cl(t/.45)))
    return post(im,lambda c:(ph(c,1390,y,1.45,5,1.,0.,'40 min' if g else 'Shaadi',t=t),c.drawCircle(1400,340,1,P(YEL)))),(.5,.5,1.0+.022*t)
def s10(t,d):
    h=hold(t); im=crop(PLT('rk'),1056,500,1.6,9)
    im=fig(im,lambda c:P1('raju',1056,1390,1.02,h,eyes='dot',look=(.4*math.sin(h*2.2),-.7),brow=.5,mouth='flat',hands=((-250,1090),(130,790+16*math.sin(h*8))),legs=False,tilt=5),K_(t),'dusk',(1700,300),1100)
    def o(c):
        big(c,'40',390,480,300,YEL,22,pop(t,A(100)-A(96)-.2),-7); r=np.random.default_rng(2)
        for i,(x,y,z) in enumerate(((1620,330,260),(1830,560,170),(1500,640,130),(330,760,170))): big(c,'?',x,y+14*math.sin(t*3+i),z,WH3,18,pop(t,.15+i*.2),(-1)**i*12+8*math.sin(t*4+i))
    return post(im,o),(.5,.5,1.0+.03*t)
def s11(t,d):
    a=A(108)-A(103); b=A(113)-A(103)-.05; e=A(117)-A(103)-.05; im=PLT('pok'); y=lerp(1500,700,back(cl((t-.45)/.5)))
    def o(c):
        for i in range(4):
            u=(t*.7+i/4)%1
            if t>a+.4: c.drawCircle(860,560,300+620*u,skia.Paint(AntiAlias=True,Color=skia.Color(255,236,150,int(150*(1-u))),Style=skia.Paint.kStroke_Style,StrokeWidth=16*(1-u)+4))
        phf(c,860,y+8*math.sin(t*3),1.18,3*math.sin(t*2),(.6*math.sin(t*1.7),-.3) if t<b else (0,0),(.5+.5*math.sin(t*19)) if t>b else 0,.6+.3*math.sin(t*7) if t>a else 0)
        t<a+1.4 and T_('sshh...',360,520,90,(255,236,190)) if t>a+.1 else None
        bub(c,'Main yahan hoon!',1500,420,92,(-240,110),WH3,pop(t,b,.22)) if b<t<e+.1 else None
        if t>e: bub(c,'Speed: 32!',1480,330,104,(-240,90),YEL,pop(t,e,.22)); spd(c,1560,780,1.25,32+3*math.sin(t*4),60,GO_,'km/h',pop(t,e+.2))
    return post(im,o),(.5,.52,1.0+.012*t)
def dots(n,sp,t,seed=1): r=np.random.default_rng(seed); return (r.random(n)+t*sp)%1.
def s12(t,d):
    b=A(133)-A(122); n=int(1+199*eio((t-b+.15)/1.0)) if t>b-.15 else 1; U=np.r_[.42,dots(199,.05,t)][:n]; one=t<b-.15
    def o(c):
        cars_(c,CM,U if not one else [.42+.02*t],0,22 if one else 13)
        if one: x,y,_=at(CM,.42+.02*t); big(c,'1 phone = ?',x,y-120,120,WH3,16,pop(t,.2))
        else: big(c,f'{n} PHONE',1056,360,170,YEL,18,pop(t,b-.1))
    return post(mapw(t),o),(lerp(.45,.5,eio((t-b)/.8)),.56,lerp(1.9,1.06,eio((t-b+.3)/.9)))
def s13(t,d):
    U=dots(200,.22,t+3); 
    return post(mapw(t),lambda c:(route(c,CM,GO_,0,cl(t/.5+.1)),cars_(c,CM,U,0,13),spd(c,560,345,1.2,50+2*math.sin(t*7),60,GO_,'km/h',pop(t,.25)),big(c,'SADAK SAAF',1250,370,150,(130,240,140),17,pop(t,A(145)-A(138))))),(.5,.54,1.06+.01*t)
def s14(t,d):
    U=dots(200,.012,t+3); b=A(154)-A(147)-.05; hit=math.exp(-7*max(0,t-b))*(t>b); v=lerp(50,5,eio(t/.7))
    return shake(post(mapw(t),lambda c:(route(c,CM,GO_),t>.3 and route(c,CM,JAM,max(0,.5-.7*eio((t-.3)/1.4)),min(1,.5+.7*eio((t-.3)/1.4))),cars_(c,CM,U,0,13),spd(c,560,345,1.2,v,60,JAM,'km/h'),big(c,'LAAL LINE',1250,370,170,(255,84,74),18,pop(t,b)))),hit,t),(.5,.54,1.06+.012*t)
def s15(t,d):
    b=A(162)-A(156)-.1; x1=cl((t-(A(160)-A(156)))/.4); im=cv2.convertScaleAbs(crop(PLT('mw'),1056,594,1.3,7),alpha=.62)
    n=0 if t<b else min(3,1+int((t-b)/.42))
    def o(c):
        [car_s(c,360+i*330,430+i*190,.62,((240,180,50),(80,150,220),(230,90,70))[i],0) for i in range(2)]; T_('GAADI',540,880,110,WH3); cross(c,540,480,240,x1,70)
        if t>b:
            for i in range(3):
                k=pop(t,b+i*.36)
                if k>0: phf(c,1230+i*280,520,.52*k,(-6,3,7)[i],(0,.3)); big(c,str(i+1),1230+i*280,820,110,YEL,14,k)
            k=pop(t,A(163)-A(156)); big(c,'DHEEME PHONE',1510,980,120,(255,100,86),16,k)
    return post(im,o),(.5,.5,1.0+.014*t)
def s16(t,d):
    h=hold(t); b=A(179)-A(167)-.1; im=shadow(BG('chai'),[(330,1080,190),(640,1090,190),(950,1080,190)],.4)
    def f(c):
        for i,(k,x) in enumerate((('uncle',330),('aunty',640),('kisan',950))): sip=(int(h*1.3)+i)%3==0; P1(k,x,1080,.46,h+i,eyes='dot',look=(.5,0) if h<b else (1.,-.2),brow=.1,mouth='smile' if not sip else 'O',hands=((-240,1080),(180,720 if sip else 900)),front=None)
        P1('chacha',1640,800,.30,h,eyes='dot',look=(-.6,0),mouth='smile',legs=False)
    im=fig(im,f,K_(t),'noon',(1000,-300),1700); im[838:,1330:]=np.where(True,BG('chai')[838:,1330:],0)
    def o(c):
        for i,x in enumerate((330,640,950)):
            sip=(int(h*1.3)+i)%3==0; cup(c,x+100,(1080-590*.46*1.0-(120 if sip else 40)) if 0 else (1080-1290*.46+(700 if sip else 880)*.46),.36); steam(c,x+96,1080-1290*.46+(640 if sip else 820)*.46,.45,t+i)
            k=pop(t,A(174)-A(167)+i*.12); G(c,x-150,740,.17*k); k>.02 and TW.box(-190,-340,380,680,(40,38,48),40,54,False); k>.02 and c.drawCircle(0,0,100,P(BLU)); c.restore(); k>0 and T_('0',x-150,850,54,WH3)
        ph(c,1810,420,.78,6,pop(t,b),0.,t=t); big(c,'JAM kahan hai?',1090,250,110,YEL,15,pop(t,A(181)-A(167)-.1),-3)
    return post(im,o),(.5,.52,1.0+.01*t)
def s17(t,d):
    h=hold(t); b=A(191)-A(184); g=A(194)-A(184); st=h>b; x=lerp(120,420,cl(h/b)); jam=1-eio((t-g+.2)/.5)
    im=cart(BG('rd'),x,1080,.58,h,h*1.5 if not st else None,look=(.8,-.4) if not st else (1.,-.3),mouth='grin' if not st else 'O',brow=-.1 if not st else -.6)
    def o(c): ph(c,1700,610,1.30,6,1,jam,t=t); st and t<g and big(c,'RUKA',x+240,330,130,WH3,16,pop(t,b),-5); big(c,'JAM GAYAB!',980,250,140,YEL,17,pop(t,g),-3)
    return post(im,o),(.5,.52,1.03+.01*t)
def s18(t,d):
    h=hold(t); a=A(202)-A(198)-.1; g=A(207)-A(198); u=(t-a)/.85; im=cart(BG('rd'),330,1040,.50,h,h*1.5,look=(1,-.2) if h<a else (.9,.2),brow=-.5)
    def o(c):
        v=cl((t-a-.35)/1.0); ph(c,1710,520,1.10,6,1,1-eio(v),t=t)
        if -.1<u<1.3: x=lerp(-500,2700,u); [c.drawLine(x-420-60*i,900+i*56,x-900-90*i,900+i*56,TW.ln(12,(255,255,255))) for i in range(4)]; car_s(c,x,1150,1.05,(236,70,60),t*50,r=-2)
        big(c,'SAAF!',1000,300,190,(130,240,140),19,pop(t,g+.5),-4)
    im=post(im,o); return shake(im,.6*math.exp(-6*abs(t-a-.35)),t),(.5,.53,1.04)
def s19(t,d):
    U=dots(150,.012,t+3); q=eio((t-.2)/2.0); b=A(216)-A(210)
    def o(c):
        route(c,CM,JAM); route(c,CM,GO_,0,q); cars_(c,CM,U,0,13); x,y,a=at(CM,q); [dotp(c,*at(CM,max(0,q-.018*i))[:2],24-3*i,YEL) for i in range(6,0,-1)]; dotp(c,x,y,34,YEL); big(c,'1 tez phone',x if 420<x<1700 else np.clip(x,420,1700),y-110,86,WH3,14,pop(t,.2)); big(c,'RASTA KHULA HAI',1056,330,150,(130,240,140),18,pop(t,b))
    return post(mapw(t),o),(.5,.54,1.06+.01*t)
def s20(t,d):
    h=hold(t); a=A(226)-A(219); b=A(231)-A(219); im=shadow(BG('jd'),[(430,1120,520),(1690,1120,520),(1056,820,300)],.45); hk=abs(math.sin(h*8))*8*(h>a)
    def f(c):
        for x,y,s,k,col in((790,800,.40,'girl',(250,200,60)),(1330,800,.40,'uncle',(120,190,110))): car_f(c,x,y,s,col,k,h,'flat',False)
        car_f(c,430,1120-hk,.98,(80,150,220),'uncle',h,'open' if h>a else 'flat',brow=.9,eyes='dot',talk=h>a); car_f(c,1690,1120-hk*.6,.98,(230,90,70),'aunty',h+1,'sad',brow=.8)
    im=fig(im,f,K_(t)+(1,),'noon',(1500,-200),1700); u=cl((h-b+.25)/1.75)
    if u>0:
        s=lerp(.16,1.0,u**1.8); y=lerp(690,1420,u**1.8); im=fig(im,lambda c:rider(c,'boy',1056+60*math.sin(h*6)*u,y,s*.92,h,(60,170,90),7*math.sin(h*6),(240,200,60),eyes='dot',mouth='grin',brow=.1),K_(t)+(2,),'noon',(1500,-200),1700)
    def o(c): a<t<b+.3 and (bub(c,'PEEP! PEEP!',620,360,96,(-90,120),YEL,pop(t,a,.2)),); u>.35 and big(c,'SUURRR!',1500,300,130,WH3,16,pop(t,b+.5),6)
    return post(im,o),(.5,.5,1.0+.01*t)
def bikei(c,x,y,s,col=DK_):
    G(c,x,y,s); [(c.drawCircle(q,0,42,P(col)),c.drawCircle(q,0,22,P(WH3)),c.drawCircle(q,0,9,P(col))) for q in(-88,88)]; c.drawPath(TW.sm([(-104,-62),(-60,-82),(-8,-78),(14,-104),(66,-98),(74,-66),(46,-22),(-30,-14),(-52,-48)]),P(col)); c.drawLine(88,0,58,-108,TW.ln(15,col)); c.drawLine(58,-120,20,-134,TW.ln(14,col)); c.drawCircle(80,-92,16,P(col)); c.drawLine(-88,0,-30,-20,TW.ln(16,col)); c.restore()
def cari(c,x,y,s,col=DK_): G(c,x,y,s); p=TW.sm([(-130,10),(-128,-40),(-70,-54),(-36,-104),(50,-104),(84,-54),(128,-40),(130,10)]); c.drawPath(p,P(col)); [(c.drawCircle(q,14,28,P(col)),c.drawCircle(q,14,12,P(WH3))) for q in(-68,68)]; c.restore()
def s21(t,d):
    h=hold(t); a=A(244)-A(237)-.1; b=A(247)-A(237)-.05; im=fig(BG('jd',1300,560,1.7,7),lambda c:rider(c,'raju',560,1190+jig(h,6),.86,h,eyes='big' if h>a else 'dot',look=(.9,-.3),brow=-.1,mouth='grin',blink=False),K_(t),'noon',(1500,-200),1700)
    def o(c):
        G(c,1380,620,1.42,5); TW.box(-190,-340,380,680,(40,38,48),16,54,False); c.drawRRect(skia.RRect.MakeRectXY(R(-164,-308,328,616),30,30),P((240,246,236))); on=t>a; TW.box(-146,-270,140,150,(255,255,255) if on else (190,216,255),8,18,False); TW.box(8,-270,140,150,(150,240,160) if on else (255,255,255),8,18,False); cari(c,-76,-176,.44); bikei(c,80,-180,.50); T_('BIKE MODE' if on else 'CAR MODE',0,-60,50,(24,110,60) if on else (40,80,168)); wl(c,curve([(-120,240),(-60,120),(40,150),(120,10)],50)[0],44,GO_ if on else JAM); c.drawCircle(-120,240,20,P(BLU)); pin(c,120,10,.42); c.drawRRect(skia.RRect.MakeRectXY(R(-164,-308,328,616),30,30),TW.ln(8)); on and c.drawCircle(80,-195,90*(1+max(0,(t-a)*1.4)),skia.Paint(AntiAlias=True,Color=skia.Color(26,120,60,int(255*max(0,1-(t-a)*1.6))),Style=skia.Paint.kStroke_Style,StrokeWidth=12)); c.restore()
        k=pop(t,b,.24); 
        if k>0: G(c,1490,890,k*.94,-5); TW.box(-430,-92,860,184,(255,150,40),14,24); T_('SABSE PEHLE INDIA',0,36,84,WH3,800); c.restore()
    return post(im,o),(.5,.5,1.0+.01*t)
def s22(t,d):
    b=A(256)-A(252)-.05; im=BG('jd',1056,600,1.15,8)
    def o(c):
        for x,lab,v,col,k,f,q in((560,'BIKE',28,(150,240,160),pop(t,.05),bikei,GO_),(1550,'CAR',7,(255,190,170),pop(t,b),cari,JAM)):
            if k>.02: G(c,x,560,k,(-2,2)[x>1000]); TW.box(-340,-400,680,800,col,15,36); f(c,0,-190,1.5); spd(c,0,60,1.05,v+1.5*math.sin(t*6),60,q,'km/h'); T_(lab,0,340,130,DK_); c.restore()
    return post(im,o),(.5,.5,1.0+.014*t)
def s23(t,d):
    h=hold(t); b=A(262)-A(259); e=A(269)-A(259)-.1; im=shadow(roadz('rk',t,.02),[(620,1150,330)],.45); im=fig(im,lambda c:rider(c,'raju',620,1150+jig(h,6),.70,h,lean=2*math.sin(h*2),eyes='dot' if h<b else 'big',look=(.9,-.2),brow=.1 if h<e else -.6,mouth='smile' if h<b else 'O',blink=False),K_(t),'dusk',(1650,460),1100)
    def o(c): ph(c,1610,620,1.36,5,pop(t,.1),.95*(.5+.5*math.sin(t*9)) if t>b else 0.,'40 min',t=t); t>b and big(c,'20 min BAAD!',930,230,110,(255,100,86),15,pop(t,b),-4); t>e and big(c,'KAISE?',960,420,150,YEL,17,pop(t,e),3)
    return post(im,o),(.5,.5,1.0+.012*t)
def s24(t,d):
    b=A(276)-A(271)-.05; e=A(278)-A(271)-.05; im=crop(PLT('rk'),600,500,1.8,14); im=cv2.addWeighted(im,.55,np.full_like(im,(250,214,150)),.45,0)
    def o(c):
        for i in range(8):
            k=pop(t,b+i*.10,.2); x,y=330+(i%4)*484,386+(i//4)*420; r_=(-4,3,-2,5,3,-4,4,-2)[i]; cal(c,x,y,.98,r_,'MANGAL','7:00',None,k,(40,80,168),red=t>e+i*.13)
        if t<b+.1: phf(c,1056,620,1.05*pop(t,.05),0,(.5*math.sin(t*3),-.5),0,0); bub(c,'Mujhe sab yaad hai!',1500,240,84,(-200,110),WH3,pop(t,.35,.2))
        t>e+1.0 and big(c,'HAR BAAR LAAL!',1056,600,150,(255,90,80),19,pop(t,e+1.15),-4)
    return post(im,o),(.5,.5,1.0+.01*t)
def s25(t,d):
    b=A(291)-A(288)-.1; e=A(294)-A(288); f_=A(297)-A(288)-.05; im=crop(PLT('mw'),700,500,1.5,10); im=cv2.convertScaleAbs(im,alpha=.72)
    def o(c):
        cal(c,400,520,1.45,-4,'PURANA','7:00',None,pop(t,.05),(40,80,168),True); big(c,'+',760,600,220,WH3,18,pop(t,b-.1)); spd(c,1056,540,1.45,14+2*math.sin(t*6),60,(214,120,20),'ABHI',pop(t,b)); big(c,'=',1370,600,220,WH3,18,pop(t,e+.3)); ph(c,1730,560,1.12,4,pop(t,f_),1.,'7:25','' and None,t=t); big(c,'AAGE KA JAM',1056,950,110,YEL,15,pop(t,f_+.2))
    return post(im,o),(.5,.5,1.0+.01*t)
def s26(t,d):
    b=A(308)-A(302)-.15; n=int(cl((t-.6)/(b+.5-.6))*97); im=cv2.convertScaleAbs(crop(PLT('rk'),1500,500,1.6,12),alpha=.6)
    def o(c):
        for i in range(100):
            x,y=180+(i%20)*92,350+(i//20)*138; on=i<n; bad=i>=97 and t>b+.7; k=1+.25*math.exp(-9*max(0,(t-.6)*97/(b-.1)-i))*on
            G(c,x,y,.18*k); TW.box(-190,-300,380,600,GO_ if on else JAM if bad else (90,86,110),44,60,False); c.restore()
            if on: wl(c,[(x-14,y),(x-3,y+13),(x+17,y-15)],9,WH3)
            elif bad: [c.drawLine(x-12,y-12*q,x+12,y+12*q,TW.ln(9,WH3)) for q in(-1,1)]
        big(c,f'{n}',1030,250,170 if n<97 else 180,YEL,18,1 if n<97 else 1+.3*math.exp(-7*max(0,t-b-.5))); T_('/ 100',1290,246,80,WH3)
    return post(im,o),(.5,.5,1.0+.008*t)
def s27(t,d):
    h=hold(t); b=A(317)-A(314)-.1; hit=[b+.0+i*.16 for i in range(3)]; g=h>b; im=shadow(roadz('rk',t,.02),[(1056,1150,340)],.45); dn=sum(26*math.exp(-9*max(0,h-q))*(h>q) for q in hit)
    im=fig(im,lambda c:rider(c,'raju',1056,1160+dn,.80,h,eyes='dot' if not g else 'big',look=(0,-.8),brow=.1 if not g else -1.,mouth='smile' if not g else 'sad',blink=False),K_(t),'dusk',(1650,460),1100)
    def o(c):
        for i,q in enumerate(hit):
            v=t-q; y=430-900*max(0,-v/.3)**1 if v<0 else 430-120*abs(math.sin(min(v*4,3.14)))-0; x=1056+(i-1)*(150+260*max(0,min(v,.8))) if v>0 else 1056+(i-1)*60; y=y+(500*max(0,v-.55)**2 if v>0 else 0)
            if v>-.3: G(c,x,y,.34,(i-1)*24*max(0,v)*3); TW.box(-190,-300,380,600,JAM,26,60,False); [c.drawLine(-90,-90*q_,90,90*q_,TW.ln(54,WH3)) for q_ in(-1,1)]; c.restore()
        big(c,'BAAKI 3',480,320,140,(255,100,86),17,pop(t,b),-6)
    return post(im,o),(.5,.5,1.02+.012*t)
def s28(t,d):
    h=hold(t); a=A(321)-A(319)-.05; b=A(323)-A(319)-.05; im=shadow(BG('jk'),[(560,1150,330)],.45); im=fig(im,lambda c:rider(c,'raju',560,1150+jig(h,5),.72,h,eyes='dot' if h<a else 'big',look=(.9,-.2),brow=-.2,mouth='flat' if h<a else 'grin',blink=False),K_(t),'dusk',(1650,460),1100)
    def o(c): phf(c,1690,740,.98,4+2*math.sin(t*5),(-.8,0),.5+.5*math.sin(t*18),.5+.3*math.sin(t*6)); bub(c,'Shortcut lo!',1230,290,120,(260,130),YEL,pop(t,a,.22)) if a<t<b else None; t>=b and bub(c,'15 min bachenge!',1190,290,108,(280,130),YEL,pop(t,b,.22))
    return post(im,o),(.5,.5,1.0+.012*t)
def s29(t,d):
    b=A(329)-A(326); u=lerp(.40,.62,cl(t/.5)); q=cl((t-.45)/(d-.2)); 
    def o(c):
        route(c,CM,JAM); [c.drawCircle(*map(float,CS[i]),12,P(BLU,.9)) for i in range(0,400,11)]; cars_(c,CM,dots(120,.012,t+3),0,12)
        for i in range(34):
            v=q*.80-.022*i-(.10 if i else 0)+.0; 
            if i and t<b-.2: continue
            if v>0: x,y,_=at(CS,v); dotp(c,x+((-1)**i*9 if i else 0),y,13)
        x,y,_=at(CS,q*.80) if t>.45 else at(CM,lerp(.38,.485,t/.45)); dotp(c,x,y,32,YEL); big(c,'RAJU',x,y-66,70,YEL,13); pinm(c,1830,545,.7); t>b and big(c,'SAB PEECHE!',1200,480,110,WH3,17,pop(t,b),-3)
    return post(mapw(t),o),(.62,.66,1.36-.06*eio(t/d))
def s30(t,d):
    h=hold(t); b=A(336)-A(334)-.05; im=shadow(BG('mudk',1056,620,1.10),[(1056,1130,420)],.4); g=h>b; z=min(1,max(0,(h-b)/.25)); y=1100+130*z
    im=fig(im,lambda c:rider(c,'raju',1056,y,.78,h,lean=-9*z,eyes='dot' if not g else 'big',look=(0,.6) if h<b+.7 else (0,0),brow=.1 if not g else -.8,mouth='grin' if not g else 'sad',blink=False),K_(t),'rise',(1500,200),1300)
    def o(c):
        TW.shp(TW.sm([(520,1130),(760,1060+30*(1-z)),(930,1090),(1056,1066),(1200,1092),(1400,1058),(1640,1130),(1500,1260),(640,1260)]),(124,78,48),12,-18,-12) if z>0 else None
        if g:
            for i in range(18): r=np.random.default_rng(i); v=t-b; a=r.uniform(-2.8,-.3); p=r.uniform(500,1100); x,y_=1056+p*math.cos(a)*v,1080+p*math.sin(a)*v+1300*v*v; y_<1250 and c.drawCircle(x,y_,r.uniform(10,30),P((112,70,46)))
            [splat(c,*q,pop(t,b+.05+i*.05,.15),i) for i,q in enumerate(((900,560,.40),(1230,760,.36),(1100,420,.26)))]
        big(c,'KEECHAD!',1056,250,190,WH3,20,pop(t,b,.2),-4)
    return shake(post(im,o),math.exp(-6*max(0,t-b))*(t>b),t),(.5,.5,1.0+.02*t)
def s31(t,d):
    h=hold(t); im=fig(BG('mudk',900,560,1.8,7),lambda c:P1('raju',1056,1330,1.08,h,eyes='dot',look=(0,0),brow=.8,mouth='flat',hands=((-250,1090),(250,1090)),legs=False,blink=(.5<h<.62),bob=.4),K_(t),'rise',(1500,200),1300)
    def o(c): [splat(c,*q,1,i+3) for i,q in enumerate(((830,520,.55),(1290,700,.5),(1130,330,.4),(900,860,.35)))]; u=(t*.5)%1; c.drawOval(R(1282,770+140*u,20,34+20*u),P((112,70,46)))
    return post(im,o),(.5,.46,1.05+.10*eio(t/d))
def s32(t,d):
    h=hold(t); b=A(346)-A(340)-.05; e=A(354)-A(340); im=PLT('mud'); cols=((236,80,70),(80,150,220),(250,200,60),(120,190,110),(240,240,236),(240,150,60),(150,110,200)); n=int(eio((t-.1)/4.2)*62); r=np.random.default_rng(8); im=shadow(im,[(1056,1130,900)],.2)
    def f(c):
        k=0
        for row in range(7):
            y=690+row*row*10.6+row*6; s=.15+row*.075; m=11-row
            for i in range(m):
                k+=1; x=1056+(i-(m-1)/2)*(700*s+40)+r.uniform(-20,20)
                if (k*37)%62<n or t>4.6: car_s(c,x,y+130*s+(3*math.sin(h*17+k) if h>e else 0),s*.9,cols[(i*3+row)%7],h*9 if h>e else 0,(-1)**(i+row),1.0,r.uniform(-5,5))
    im=fig(im,f,K_(t),'noon',(1500,-200),2000)
    def o(c): big(c,'~100 GAADIYAN',960,300,130,YEL,19,pop(t,b)); t>e and [c.drawCircle(1056+(-900+((i*97)%1800)),980-60*abs(math.sin(t*6+i)),8+i%7,P((112,70,46))) for i in range(24)]
    return post(im,o),(.5,.53,1.02+.012*t)
def s33(t,d):
    b=A(362)-A(357)-.1; h=hold(t); x=lerp(1056,1650,eio((t-b)/.5)); im=PLT('mudk').copy(); im=fig(im,lambda c:rider(c,'raju',620,1190,.62,h,lean=-8,eyes='dot',look=(.9,-.4),brow=.7,mouth='flat'),K_(t),'rise',(1500,200),1700) if t>b else im
    def o(c):
        s=1.45; G(c,x,600,s,4*eio((t-b)/.5)); TW.box(-190,-340,380,680,(40,38,48),16,54,False); p=skia.Path().addRRect(skia.RRect.MakeRectXY(R(-164,-308,328,616),30,30)); c.save(); c.clipPath(p,True); c.drawRect(R(-170,-310,340,620),P((196,228,170))); wl(c,curve([(0,340),(6,120),(-16,-60),(4,-340)],60)[0],96,WH3); wl(c,curve([(0,340),(6,120),(-16,-60),(4,-340)],60)[0],58,BLU,.85); c.drawCircle(4,160,40,P(WH3)); c.drawCircle(4,160,29,P(BLU)); c.restore(); c.drawPath(p,TW.ln(8)); T_('SADAK',0,-210,74,DK_); c.restore(); wl(c,[(x+190,420),(x+230,460),(x+310,360)],0.01,GO_)
        t>b+.1 and big(c,'KEECHAD: ?',640,300,150,YEL,17,pop(t,b+.15),-4)
    return post(im,o),(.5,.5,1.0+.014*t)
def s34(t,d):
    h=hold(t); b=A(366)-A(364)-.05; e=A(371)-A(364)-.05; im=shadow(BG('rk',800,620,1.25,3),[(560,1140,360)],.45)
    im=fig(im,lambda c:rider(c,'raju',560,1150,.76,h,lean=-5,eyes='dot' if h<b else 'big',look=(.2,.8) if h<b else (.9,-.2),brow=-.9,mouth='sad' if h<e else 'grin',blink=False),K_(t),'dusk',(1650,460),1100)
    im=post(im,lambda c:[splat(c,*q,1,i+3) for i,q in enumerate(((430,590,.24),(690,700,.24)))])
    def o(c):
        smoke(c,560,900,1.1,t); G(c,1470,620,1.42*pop(t,b),4); 
        if t>b: 
            TW.box(-190,-340,380,680,(40,38,48),16,54,False); c.drawRRect(skia.RRect.MakeRectXY(R(-164,-308,328,616),30,30),P((232,240,222))); TW.box(-146,-290,292,66,WH3,6,33,False); T_('mechanic',-20,-242,40,(90,80,100))
            for i,(nm,q) in enumerate((('MECHANIC',e),('Mechanic 2',b+.35),('Mechanic 3',b+.5))):
                k=pop(t,q); k>0 and (c.save(),c.translate(0,-140+i*150),c.scale(k,k),TW.box(-146,-62,292,124,YEL if i==0 else WH3,7,16,False),pin(c,-106,42,.42 if i==0 else .34),T_(nm,36,18 if i else 4,42 if i==0 else 34,DK_,196),i==0 and T_('sabse upar',36,44,28,(140,60,20)),c.restore())
        c.restore()
    return post(im,o),(.5,.5,1.0+.012*t)
def s35(t,d):
    h=hold(t); b=A(379)-A(373)-.1; e=A(382)-A(373)-.05; g=A(387)-A(373)-.05; im=shadow(BG('chai',500,640,1.35,5),[(300,1130,220),(620,1130,220),(1800,1130,240)],.4)
    im=fig(im,lambda c:(P1('chacha',300,1130,.56,h,eyes='dot',look=(.9,0),mouth='grin' if h<g else 'flat',brow=.1,hands=((-240,1080),(330,760))),P1('aunty',620,1130,.56,h+1,eyes='dot',look=(.9,0),mouth='smile',hands=((-240,1080),(330,800))),P1('raju',1800,1130,.56,h,eyes='dot',look=(-.9,0),mouth='grin' if h>e else 'flat',hands=((-300,800),(240,1080)))),K_(t),'noon',(1000,-300),1700)
    def o(c):
        up=eio((t-.2)/.9); G(c,1200,600,1.35,0); TW.box(-190,-340,380,680,(40,38,48),16,54,False); c.drawRRect(skia.RRect.MakeRectXY(R(-164,-308,328,616),30,30),P((232,240,222)))
        for i in range(3): y=(-190+i*170) if i else lerp(150,-190,up); y=y if i else y; (i==0 or True) and (TW.box(-146,y-66,292,132,YEL if i==0 else WH3,7,16,False),pin(c,-104,y+44,.42),c.drawLine(-50,y-14,120,y-14,TW.ln(14,(120,100,110))),c.drawLine(-50,y+20,70,y+20,TW.ln(10,(180,170,180)))) if i else None
        y=lerp(320,-190,up); TW.box(-146,y-66,292,132,YEL,7,16,False); pin(c,-104,y+44,.46); T_('AD',50,y+22,70,RED); c.restore()
        for i in range(12):
            u=(t-b)*1.0-i*.17
            if 0<u<1: x0,y0=((470,760),(790,790))[i%2]; x=lerp(x0,1150,u); y=lerp(y0,600,u)-260*math.sin(math.pi*u); coinp(c,x,y,.34,u*9)
        big(c,'FREE',1800,420,150,(130,240,140),17,pop(t,A(385)-A(373)),4); big(c,'FREE NAHI',460,330,130,(255,110,90),16,pop(t,g),-4)
    return post(im,o),(.5,.5,1.0+.01*t)
def s36(t,d):
    a=A(392)-A(390)-.1; b=A(402)-A(390)-.15; im=cv2.convertScaleAbs(crop(PLT('jd'),1056,594,1.4,10),alpha=.8)
    def o(c):
        for i,(n,q) in enumerate((('TAXI',(240,170,30)),('KHANA',(226,60,60)),('SAAMAN',(70,120,220)))): app(c,420+i*420,560,1.10,n,q,pop(t,a+i*.16),t+i)
        k=pop(t,A(395)-A(390)); 
        if k>0: G(c,1790,560,1.5*k); pin(c,0,130,1.5); c.restore(); T_('GOOGLE KA',1790,850,60,WH3); T_('MAP',1790,940,100,WH3)
        for i in range(24):
            u=(t-b)*.9-i*.11
            if 0<u<1: x0=420+(i%3)*420; x=lerp(x0,1790,u); y=lerp(760,560,u)-240*math.sin(math.pi*u); coinp(c,x,y,.30,u*8)
    return post(im,o),(.5,.5,1.0+.01*t)
def s37(t,d):
    b=A(411)-A(405)-.05; e=A(415)-A(405)-.1; g=A(420)-A(405)-.05; h=hold(t); im=shadow(BG('jd',1056,640,1.10,2),[(560,1130,760)],.4); own=t>g
    def o(c):
        if not own:
            for i in range(26):
                u=(t-b)*.8-i*.10
                if 0<u<1 and t<e: x=lerp(700,1960,u); y=lerp(620,1000,u)-110*math.sin(math.pi*u); coinp(c,x,y,.36,u*8)
            k=pop(t,b,.22)
            if k>0: G(c,1480,400,k,-3); TW.box(-500,-190,1000,380,WHT_,16,26); T_('₹100 CRORE',0,10,170,RED,920); T_('har saal (Ola ke mutabik)',0,120,62,DK_); c.restore()
        else: ph(c,1420,610,1.36,5,pop(t,g,.24),0.,'APNA MAP',t=t)
        car_s(c,560,1130+jig(h,4),1.35,(250,206,60),t*6 if own else 0); G(c,560,560,1); TW.box(-120,-50,240,96,(30,28,36),11,14); T_('OLA',0,32,84,YEL); c.restore()
    return post(im,o),(.5,.5,1.0+.01*t)
def s38(t,d):
    h=hold(t); a=A(430)-A(425)-.05; b=A(435)-A(425)-.05; q=eio((t-b)/.9); im=redroad(PLT('rn'),0.,q); im=shadow(im,[(520,1150,330)],.45); im=fig(im,lambda c:rider(c,'raju',520,1150,.70,h,eyes='dot' if h<b else 'big',look=(.8,-.4),brow=0 if h<b else -.7,mouth='flat' if h<b else 'O',blink=False),K_(t),'night',(600,350),1300)
    im=post(im,lambda c:[splat(c,*s,1,i+3) for i,s in enumerate(((400,640,.2),(640,740,.2)))])
    def o(c): ph(c,1690,640,1.26,6,pop(t,.15),q,'200 m' if t>a else 'Shaadi',t=t); q>0 and big(c,'PHIR LAAL!',1130,250,150,(255,90,80),18,pop(t,b+.3),-3)
    return shake(post(im,o),math.exp(-6*max(0,t-b-.2))*(t>b+.2)*.7,t),(.5,.5,1.0+.012*t)
def s39(t,d):
    h=hold(t); b=A(445)-A(438); st=h>b+.45; u=cl(h/(b+.45)); x=lerp(180,1180,u); im=redroad(PLT('rn'),0.,1.); im=shadow(im,[(x,1090,240)],.45)
    im=fig(im,lambda c:P1('raju',x,1090,.60,h,eyes='big',look=(.9,0) if not st else (.9,-.3),brow=-.5,mouth='open' if not st else 'O',walk=h*2.7 if not st else None,hands=((-260,860),(330,640)),tilt=8 if not st else -7,sweat=True,blink=False),K_(t),'night',(1500,300),1300)
    sx=1090-1290*.60; hx,hy=x+330*.6,sx+640*.6-(0 if st else 13*abs(math.sin(h*2.7*2*math.pi)))
    def o(c):
        ringbox(c,hx+16,hy-50,.42,1,t); not st and [c.drawLine(x-230-30*i,760+i*80,x-430-50*i,760+i*80,TW.ln(11,(255,255,255))) for i in range(4)]
        if st: r=.5+.5*math.sin(t*9); c.drawRect(R(CW-700,0,720,CH),skia.Paint(Shader=skia.GradientShader.MakeLinear([(CW-700,0),(CW,0)],[skia.Color(255,200,60,0),skia.Color(255,int(120+100*r),int(60+140*(1-r)),150)])))
    return post(im,o),(lerp(.42,.56,eio(u)),.56,1.14)
def s40(t,d):
    h=hold(t); k=int(h*4)%3; L_=(((.62,.56,.80),(1.2,.60,.36)),((.62,.56,.80),(.44,1.1,.56)),((.62,.56,.80),(1.1,.36,1.)))[k]
    im=fig(BG('rn',700,500,1.8,8),lambda c:P1('raju',1056,1330,1.10,h,eyes='big',look=(.7*math.sin(h*4),0) if h>.6 else (0,0),brow=-.9,mouth='O',hands=((-190,700),(190,700)),legs=False,blink=False),K_(t),L_,(1500,200),1200)
    def o(c):
        for i in range(16): r=np.random.default_rng(i); x,y=r.uniform(0,CW),r.uniform(0,CH); c.drawCircle(x+60*math.sin(t*2+i),y,r.uniform(30,90),skia.Paint(AntiAlias=True,Color=skia.Color(*[(255,120,60),(80,220,120),(220,90,240)][(i+int(t*4))%3],90),MaskFilter=BL(16)))
        big(c,'GAADI: 0',1690,420,130,WH3,18,pop(t,A(452)-A(448)-.2))
    return post(im,o),(.5,.46,1.02+.05*t/d)
cv('dulha','kisan',top=(250,226,170),cap=(214,40,60),leg=(250,226,170)); cv('dholi','boy',top=(250,130,40),cap=(250,200,60),leg=(250,226,170))
def baraat(im,h,t,dul=True,x0=1056,key=0,rj=None,beat=4.4):
    ks=['uncle','aunty','boy','girl','u3','a2','u2','g2','b2','k2','a2','b3']; r=np.random.default_rng(7); b=abs(math.sin(h*beat))
    def f(c):
        for row,(y,s,n,xa,xb) in enumerate(((760,.26,9,-500,500),(850,.32,8,-590,590),(960,.40,6,-520,620))):
            for i in range(n):
                x=x0+xa+(xb-xa)*i/(n-1)+r.uniform(-20,20); k=ks[(i*5+row*3)%12]; ph_=i*1.9+row; j=abs(math.sin(h*beat+ph_))*34*s*3; up=(i+row+int(h*2.2))%2
                P1(k,x+10*math.sin(h*2+i),y-j,s,h+i+row*1.3,eyes='dot',look=(r.uniform(-.6,.6),0),mouth='grin' if i%3 else 'open',hands=((-270,600),(280,560)) if up else ((-250,900),(300,640)),tilt=8*math.sin(h*beat+ph_),blink=False)
                xx=x+10*math.sin(h*2+i)+(280*s if up else 300*s); yy=y-j-(1290-(560 if up else 640))*s; TW.box(xx-42*s,yy-78*s,84*s,156*s,(44,42,54),5,5,False); TW.box(xx-30*s,yy-63*s,60*s,126*s,(150,220,255),2,3,False)
        def mala():
            for i in range(15): u=-1+2*i/14; c.drawCircle(150*u,850+210*(1-u*u),30,P((255,150,40) if i%2 else (255,206,60))); c.drawCircle(150*u,850+210*(1-u*u),30,TW.ln(6))
        def dhol(): TW.box(-210,930,420,210,(206,60,50),13,60); [TW.shp(skia.Path().addOval(R(q*210-46,930,92,210)),(250,230,190),11,-8,-8) for q in(-1,1)]; [c.drawLine(-150+i*75,940,-110+i*75,1130,TW.ln(8,YEL)) for i in range(4)]
        P1('dholi',x0+430,1100-24*b,.52,h,eyes='dot',look=(-.5,0),mouth='grin',hands=((-260,1000-110*(int(h*8)%2)),(260,1000-110*(1-int(h*8)%2))),front=dhol,tilt=6*math.sin(h*beat),blink=False)
        if dul: P1('dulha',x0+70,1080-40*b,.62,h,eyes='dot',look=(0,0),mouth='grin',hands=((-280,560+90*math.sin(h*beat*2)),(280,560-90*math.sin(h*beat*2))),front=mala,blink=False,tilt=7*math.sin(h*beat))
    im=shadow(im,[(x0+70,1080,240),(x0+430,1100,220)],.45); return fig(im,f,K_(h)+(key,),'dusk',(600,300),1500)
def bulbs_(c,t):
    for j,(a,b,s) in enumerate((((-40,250),(1056,150),130),((1056,150),(2160,250),130))):
        q=[(lerp(a[0],b[0],u),lerp(a[1],b[1],u)+s*4*u*(1-u)) for u in np.linspace(0,1,14)]; wl(c,q,6,(40,20,50))
        for i,(x,y) in enumerate(q[1:-1]): col=((255,90,80),(120,240,130),(255,214,60),(250,120,240))[(i+int(t*4))%4]; c.drawCircle(x,y+16,34,skia.Paint(AntiAlias=True,Color=skia.Color(*col,120),MaskFilter=BL(12))); c.drawCircle(x,y+16,14,P(col)); c.drawCircle(x,y+16,14,TW.ln(5))
def s41(t,d):
    h=hold(t); b=A(457)-A(453)-.05; e=A(464)-A(453)-.05; im=baraat(PLT('jn'),h,t,False)
    def o(c):
        bulbs_(c,t); confetti(c,t+2,40); t<e and big(c,'200 MEHMAN',610,330,110,WH3,16,pop(t,.45),-4); b<t<e and big(c,'200 PHONE',1530,330,115,YEL,16,pop(t,b),4)
        if t>=e:
            u=t-e; x=lerp(250,430,u/2.2); G(c,x,985,1.7*pop(t,e,.2)); [(c.drawOval(R(q-34*z,-46*z,68*z,60*z),P((60,34,40))),c.drawOval(R(q-34*z,-46*z,68*z,60*z),TW.ln(6))) for q,z in((-62,1.1),(0,.8),(54,.95))]; [c.drawLine(q,6,q+14*math.sin(t*14+q),40,TW.ln(8)) for q in(-60,-20,10,40)]; c.drawCircle(68,-22,9,P(WH3)); c.drawCircle(70,-22,4,P(DK_)); c.restore(); big(c,'CHEENTI KI SPEED',1056,330,130,YEL,17,pop(t,e+.1),-3)
    return post(im,o),(.5,lerp(.58,.55,t/d),1.12-.05*eio(t/d))
def s42(t,d):
    h=hold(t); b=A(472)-A(468)-.05; hit=math.exp(-6*max(0,t-b))*(t>b); im=baraat(PLT('jn'),h,t,True)
    im=fig(im,lambda c:P1('raju',380,1420,.90,h,eyes='big',look=(.8,-.1) if h<b+.5 else (0,0),brow=-.7,mouth='O' if h<b+.4 else 'open',hands=((-190,700),(190,700)),legs=False,blink=False),K_(t)+(4,),'dusk',(1100,300),1100)
    def o(c):
        bulbs_(c,t); confetti(c,t+3,60) if t>b else None; ph(c,1820,680,.90,7,1,1.,t=t); t<b and (big(c,'JAM',1130,310,190,(255,90,80),19,pop(t,.1)),cross(c,1130,240,150,cl((t-(A(470)-A(468)))/.35),46)); big(c,'BARAAT!',1130,330,240,YEL,24,pop(t,b,.2),-4)
    return shake(post(im,o),hit,t),(.5,.5,1.02+.02*math.exp(-3*abs(t-b)))
def s43(t,d):
    h=hold(t); b=A(480)-A(475)-.1; im=crop(PLT('jn'),1056,560,1.35,5)
    def f(c):
        def mala():
            for i in range(15): u=-1+2*i/14; c.drawCircle(150*u,850+210*(1-u*u),30,P((255,150,40) if i%2 else (255,206,60))); c.drawCircle(150*u,850+210*(1-u*u),30,TW.ln(6))
        P1('dulha',1440,1330,.98,h,eyes='dot',look=(-.7,0) if h>b else (0,0),brow=.1,mouth='grin' if h<b else 'open',talk=h>b,hands=((-280,560+80*math.sin(h*9)),(280,560-80*math.sin(h*9))) if h<b else ((-300,760),(280,1080)),front=mala,legs=False,tilt=5*math.sin(h*4.4))
        P1('raju',560,1330,.96,h,eyes='big' if h<b+.6 else 'dot',look=(.8,0) if h<b+1.1 else (0,0),brow=-.4 if h<b+.6 else .3,mouth='O' if h<b+.6 else 'grin',hands=((-250,1080),(400,900)),legs=False,blink=False if h<b+.6 else None)
    im=fig(im,f,K_(t),'dusk',(1056,200),1300)
    def o(c): bulbs_(c,t); ringbox(c,960,850,.72,1,t); bub(c,'Main bhi late hoon!',1130,280,88,(180,110),WH3,pop(t,b,.22)); t>b+.6 and confetti(c,t,30)
    return post(im,o),(.5,.5,1.0+.014*t)
def s44(t,d):
    h=hold(t); b=A(492)-A(483)-.05; e=A(496)-A(483)-.05; im=shadow(BG('mud',1056,620,1.10),[(520,1130,320)],.4); im=fig(im,lambda c:rider(c,'raju',520,1130,.72,h,eyes='dot' if h<1.2 else 'big',look=(.9,-.1) if h<b else (.9,.1) if h<e else (0,0),brow=-.2,mouth='flat' if h<e else 'open',talk=h>e,blink=None),K_(t),'noon',(1500,-200),1700)
    def o(c):
        cow(c,1170,640,1.25,h); phf(c,1790,760,.80,5,(-.8,0),.5+.5*math.sin(t*18) if .8<t<e else 0,.5+.3*math.sin(t*5)); t<e and bub(c,'Aap pahunch gaye!',1500,250,92,(200,110),YEL,pop(t,.7,.22))
        if t>=e: k=pop(t,e,.22)*(1+.04*math.sin(t*9)); G(c,1170,240,k,-3); TW.box(-430,-110,860,220,(50,120,240),15,40); T_('COMMENT KARO',0,42,104,WH3,800); c.restore()
    return post(im,o),(.5,.5,1.0+.01*t)
def s45(t,d):
    h=hold(t); a=A(501)-A(498)-.1; b=A(505)-A(498); im=redroad(PLT('jk'),0,eio((t-a)/.6)); im=shadow(im,[(430,1130,520),(1700,1130,520),(1056,1150,330)],.45)
    def f(c):
        for x,y,s,k,col in((800,800,.40,'girl',(250,200,60)),(1310,800,.40,'uncle',(120,190,110))): car_f(c,x,y,s,col,k,h,'flat',False)
        car_f(c,400,1130,.94,(80,150,220),'uncle',h,'sad',brow=-.8); car_f(c,1720,1130,.94,(230,90,70),'aunty',h+1,'flat',brow=.8); rider(c,'raju',1056,1180+jig(h,3),.74,h,eyes='dot',look=(0,-.5) if a<h<b else (0,0),brow=.4 if h<b else 0,mouth='flat' if h<b else 'smile')
    im=fig(im,f,K_(t),'dusk',(1650,460),1200); return post(im,lambda c:big(c,'LAAL LINE',1056,250,170,(255,90,80),19,pop(t,a+.3))),(.5,.5,1.0+.012*t)
def s46(t,d):
    b=A(513)-A(508)-.05; e=VEND-A(508); g=eio((t-.0)/1.6); U=dots(200,.010,t+3); x,y,_=at(CM,.52); hit=math.exp(-6*max(0,t-(A(516)-A(508))))*(t>A(516)-A(508)); u=eo((t-b)/.5)
    def o(c):
        route(c,CM,JAM); cars_(c,CM,U,0,13); q=1+.18*math.sin(t*7); c.drawCircle(x,y,70*q,P(YEL,.35)); dotp(c,x,y,34,YEL); big(c,'AAP',x,y-70,100,YEL,16,pop(t,.35)) if t<b else None
        if t>=b: big(c,'AAP HI',1056,330,190,WH3,22,pop(t,b),-2); big(c,'JAM HO!',1056,1020 if 0 else 505,250 if 0 else 200,(255,84,74),24,pop(t,A(516)-A(508)-.1,.2),-2)
        if t>e+.5: k=pop(t,e+.5); G(c,1056,930,k); TW.box(-520,-86,1040,172,YEL,14,30); T_('Kabhi galat raasta? Haan / Naa',0,30,66,DK_,980); c.restore()
    return shake(post(mapw(t),o),hit,t),(lerp(x/CW,.5,u),lerp(y/CH,.54,u),lerp(2.6,1.06,u) if t>b else 2.6-.1*t)
W_=lambda i,o=0:A(i)+o
SC=[(0,s00),(W_(10,-.12),s01),(W_(21,-.05),s02),(W_(33,-.05),s03),(W_(40,-.05),s04),(W_(46,-.05),s05),(W_(56,-.1),s06),(W_(63,-.1),s07),(W_(77,-.1),s08),(W_(88,-.02),s09),(W_(96,-.05),s10),(W_(103,-.05),s11),(W_(122,-.02),s12),(W_(138,-.1),s13),(W_(147,-.1),s14),(W_(156,-.1),s15),(W_(167,-.1),s16),(W_(184,-.1),s17),(W_(198,-.02),s18),(W_(210,-.02),s19),(W_(219,-.05),s20),(W_(237,-.1),s21),(W_(252,-.1),s22),(W_(259,-.02),s23),(W_(271,-.1),s24),(W_(288,-.15),s25),(W_(302,-.05),s26),(W_(314,-.1),s27),(W_(319,-.1),s28),(W_(326,-.1),s29),(W_(334,-.1),s30),(W_(338,-.02),s31),(W_(340,-.02),s32),(W_(357,-.1),s33),(W_(364,-.1),s34),(W_(373,-.1),s35),(W_(390,-.1),s36),(W_(405,-.02),s37),(W_(425,-.02),s38),(W_(438,-.1),s39),(W_(448,-.1),s40),(W_(453,-.05),s41),(W_(468,-.1),s42),(W_(475,-.1),s43),(W_(483,-.1),s44),(W_(498,-.1),s45),(W_(508,-.1),s46)]
SOFT={2,7,16,20,24,32,34,38,44}
TAGS={2:'Berlin, 2020',7:'Shaam 7 baje',20:'India',21:'2017',32:'America, 2019',37:'2024',38:'Raat 8 baje'}
TAGD={37:A(415)-A(405)-.1}
EXA={9,12,13,14,22,28}
CAP=[(10,'Sadak par uska |koi aadmi nahi.'),(17,'Koi |camera| bhi nahi.'),(21,'Berlin mein ek kalakar ne |mazedaar cheez| dikhayi.'),(33,'Ek thele mein |99 phone| rakhe,'),(40,'aur |khaali sadak| par ghoomne laga.'),(46,'Google Maps ne khaali sadak ko |laal kar diya!'),(56,'Jam |tha hi nahi.'),(60,'Bas |thela| tha.'),(63,'Ab milo |Raju| se.'),(67,'Shaam ke 7 baje hain, |dost ki shaadi| hai.'),(77,'Angoothi |Raju ki jeb mein| hai.'),(83,'Der hui, to |shaadi ruki.'),(88,'Raju ne Map khola. Map bola, |40 minute.'),(96,'Par use kaise pata, |40 hi kyun?'),(103,'Raju ki |jeb mein dekho.'),(108,'Phone chupchaap bata raha hai, |main kahan hoon,'),(116,'aur |kitna tez| chal raha hoon.'),(122,'Ek phone se |kuch pata nahi chalta.'),(129,'Par isi sadak par |aise 200 phone hain.'),(138,'Sab 50 ki speed par hain, |to sadak saaf.'),(147,'Sab 5 par reng rahe hain, |to laal line.'),(156,'Yaani laal line |gaadiyan nahi ginti.'),(162,'Wo |dheeme phone| ginti hai.'),(167,'Par chai peene walon ke phone |bhi to ruke hain.'),(179,'Wahan |jam kyun nahi| dikhta?'),(184,'Yahi us kalakar ne |bhi dekha.'),(190,'Thela rukte hi |jam gayab| ho jaata tha.'),(198,'Ek car bhi tezi se nikal jaaye, |to sadak phir saaf!'),(210,'Ek tez phone bata deta hai, |rasta khula hai.'),(219,'Phir Bharat mein |ek mushkil| aayi.'),(225,'Yahan car phansi rehti hai, |aur bike nikal jaati hai.'),(237,'To 2017 mein Google ne |bike wala mode'),(247,'|sabse pehle Bharat mein| diya.'),(252,'Bike ki speed alag, |car ki alag.'),(259,'Jo jam abhi laga hi nahi, |wo Map ko kaise pata?'),(271,'Use |purane din yaad| hain.'),(276,'Har |mangalwar shaam 7 baje| is sadak par kya hua tha.'),(288,'Purana hisaab aur |abhi ki speed,'),(294,'dono milakar |aage ka andaza.'),(302,'Google kehta hai, |100 mein se 97 baar| samay sahi.'),(314,'Raju ko |baaki 3| mile.'),(319,'"Shortcut lo, |15 minute| bachenge."'),(326,'Raju mud gaya. |Aur peeche sab mud gaye.'),(334,'Aage sirf |keechad| tha.'),(338,'Hanso mat.'),(340,'2019 mein America mein |kareeb 100 gaadiyan'),(349,'aise hi |ek khet mein phans gayi.'),(357,'Map ne |sadak dekhi thi.'),(362,'Keechad |nahi.'),(364,'Scooter |band.'),(366,'Map par sabse upar |ek mechanic| dikha.'),(373,'Upar dikhne ke liye |kai dukanein paise deti hain.'),(382,'Map aapke liye |free| hai, unke liye nahi.'),(390,'Jo apps |Google ka map| lagate hain,'),(400,'wo bhi |paise dete hain.'),(405,'Ola ke mutabik, wo saal ke |₹100 crore| deti thi.'),(415,'2024 mein usne |apna hi map| laga liya.'),(425,'Shaadi |200 meter| door.'),(434,'Aur poori sadak |laal!'),(438,'Raju |angoothi lekar| bhaaga.'),(442,'Jam tak pahuncha, |aur ruk gaya.'),(448,'Wahan |gaadiyan thi hi nahi.'),(453,'200 mehman the. |200 phone.'),(460,'Sab naach rahe the, |cheenti ki speed par.'),(468,'Wo |jam nahi| tha.'),(472,'Wo |baraat thi!'),(475,'Aur |dulha bhi| abhi tak nahi pahuncha tha.'),(483,'Map ne kabhi aapko |galat raaste| par bheja hai?'),(492,'Kahan pahuncha diya tha, |comment karo.'),(498,'Agli baar |laal line| mein phanso, to yaad rakhna.'),(508,'Aap |jam mein nahi| phanse.'),(513,'Aap hi |wo jam ho.')]
CT=[A(i)-.04 for i,_ in CAP]+[VEND+.35]
def idx(t): return max(i for i,q in enumerate(SC) if t>=q[0]-1e-6)
SH_=np.float32([[0,-.12,0],[-.12,1.48,-.12],[0,-.12,0]])
def scene(i,t):
    a=SC[i][0]; b=SC[i+1][0] if i+1<len(SC) else DUR; N[0]=i; im,(cx,cy,z)=SC[i][1](t-a,b-a); z=max(1.,z); cx=min(max(cx,.5/z),1-.5/z); cy=min(max(cy,.5/z),1-.5/z); s=W2/CW*z; return cv2.warpAffine(im,np.float32([[s,0,W2/2-cx*CW*s],[0,s,H2/2-cy*CH*s]]),(W2,H2),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
FL2=cv2.GaussianBlur(cv2.resize(FL,(W2,H2)),(0,0),20); YY,XX=np.mgrid[0:H2,0:W2].astype(np.float32)
_prev={}
def frame(t):
    t=min(t,DUR-.001); i=idx(t); a=SC[i][0]; im=scene(i,t); w=.5
    if i in SOFT and t-a<w:
        if _prev.get('i')!=i: sv=dict(_F); _F.clear(); _prev.update(i=i,im=scene(i-1,a-.02)); _F.clear(); _F.update(sv)
        d_=(XX/W2+.25*(YY/H2))/1.25+FL2*.55; u=eio((t-a)/w)*1.5-.25; m=np.clip((u-d_)/.07,0,1); rim=np.clip(1-np.abs(u-d_)/.07,0,1)*.45; im=cv2.blendLinear(im,_prev['im'],m,1-m); im=cv2.multiply(im,np.clip(255*(1-rim[...,None]*np.float32([.6,.8,.5])),0,255).astype(np.uint8),scale=1/255)
    im=cv2.multiply(im,ED2,scale=1/255); im=cv2.blendLinear(im,WH2,EM2,1-EM2); im=cv2.multiply(im,PA2,scale=1/255); s_,s,c=sk(im); TW.use(c); c.scale(W2/1920,W2/1920)
    if i==0: out2(c,'m3',650,214,100,WH3,10); out2(c,'m4',650,368,138,(255,216,40),13)
    tg=TAGS.get(i); td=TAGD.get(i,0)
    if tg and t-a>td: c.save(); q=eo((t-a-td-.12)/.3); c.translate((1-q)*500,0); place_(c,tg); c.restore()
    if i in EXA: f=F('Bold',26); c.drawString('Example',W-190,H-60,f,P((30,16,44),.9)); c.drawString('Example',W-192,H-62,f,P((255,255,255)))
    j=max([q for q in range(len(CAP)) if t>=CT[q]],default=-1)
    if j>=0 and CAP[j][1] and t<CT[j+1]-.02:
        f=F('Bold',46); S=CAP[j][1].split('|'); w_=sum(f.measureText(q) for q in S); k=eo((t-CT[j])/.12); c.save(); c.translate(0,(1-k)*14); c.drawRoundRect(R(960-w_/2-34,944,w_+68,84),16,16,P((18,12,28),k)); x=960-w_/2
        for q_,q in enumerate(S): c.drawString(q,x,1002,f,P(YEL if q_%2 else (255,255,255),k)); x+=f.measureText(q)
        c.restore()
    c.drawRRect(skia.RRect.MakeRectXY(R(63,59,F('Bold',22).measureText('OOPS MY BUSINESS')+44,48),24,24),P(CRM)); brand(c); s.flushAndSubmit(); s_[...,3]=255; return s_
if __name__=='__main__':
    m=ARG[1]
    if m=='mids':
        a,b=int(ARG[3]),int(ARG[4]); L=[]
        for i in range(a,min(b,len(SC))):
            e=SC[i+1][0] if i+1<len(SC) else DUR
            for q in(.40,.90): t=lerp(SC[i][0],e,q); g=cv2.resize(cv2.cvtColor(frame(t),cv2.COLOR_RGBA2BGR),(800,450),interpolation=cv2.INTER_AREA); cv2.putText(g,f'{i} {t:.1f}',(8,440),0,.7,(0,0,255),2); L.append(g)
        while len(L)%4: L.append(L[0]*0)
        cv2.imwrite(ARG[2],np.vstack([np.hstack(L[i:i+4]) for i in range(0,len(L),4)]),[1,88])
    elif m=='still': cv2.imwrite(ARG[2],cv2.cvtColor(frame(float(ARG[3])),cv2.COLOR_RGBA2BGR),[1,94])
    elif m=='nframes': print(int(DUR*FPS))
    elif m=='sc': json.dump([[i,round(a,3),f.__name__] for i,(a,f) in enumerate(SC)],open('work/sc.json','w'))
    elif m=='warm': [PLT(n) for n in MK]
    else:
        a,b=int(ARG[2]),int(ARG[3]); p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgba','-s',f'{W2}x{H2}','-r',str(FPS),'-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','13','-g','48','-threads','1','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',ARG[4]],stdin=subprocess.PIPE)
        for q in range(a,b):
            p.stdin.write(frame(q/FPS).tobytes())
            if q%96==0: print(q,flush=True)
        p.stdin.close(); p.wait(); print('done',p.returncode); sys.exit(p.returncode)
