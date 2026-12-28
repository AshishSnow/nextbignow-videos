"""vertical reels 1080x1920. reel.py R1|R2|R3|R4 mids|still|render"""
import sys; RN=sys.argv[1]; CMD=sys.argv[2:]; sys.argv=['x','none']
exec(open('film_m.py').read().split("W_=lambda i,o=0")[0]); FM=open('film_m.py').read(); FNN=open('../note-ink/film_n.py').read(); FROM='c' if RN in('R3','R4') else 'm'
def grab(s,k): i=s.index('\n'+k+'=')+1; return s[i:s.index('\n',i)]
if FROM=='c':
    AL=json.load(open('../note-ink/work/align.json')); A=lambda i:AL[i][1]; VEND=169.16; DUR=VEND+3.; WAV='../note-ink/work/mix.wav'; exec(grab(FNN,'CAP')); exec(grab(FNN,'TAGS')); EXA={9,14}; SCT=json.load(open('../note-ink/work/sc.json'))
else: WAV='work/mix.wav'; exec(grab(FM,'CAP')); exec(grab(FM,'TAGS')); EXA={12,13,14}; SCT=json.load(open('work/sc.json'))
SCT=[(a,i) for i,a,_ in SCT]; CT=[A(i)-.04 for i,_ in CAP]+[VEND+.35]
PLW={}; lay('gully') if FROM=='c' else None
def plw(n): 
    if n not in PLW: PLW[n]=np.load(f'work/pl_{n}.npy')
    return PLW[n]
CW,CH=1188,2112; yy,xx=np.mgrid[0:CH,0:CW].astype(np.float32); WO,HO=1080,1920; CX=594
RO=lambda a:cv2.resize(np.ascontiguousarray(np.rot90(a)),(WO,HO))
EMV=RO(EM2); EDV=RO(ED2); PAV=RO(PA2); WHV=np.full((HO,WO,3),255,np.uint8)
_BV={}
def BV(n,cx=1056,z=1.,cy=594,blur=0,sign=None):
    k=(n,round(cx,1),round(z,3),cy,blur,sign)
    if k not in _BV:
        im=plw(n)
        if sign: im=im.copy(); onq(im,lay('gully'),'b',540,250,((sign[0],96,102,DK_,'Bold'),(sign[1],140,224,RED,'Bold')))
        s=1.7778*z; cx=min(max(cx,594/s),2112-594/s); cy=min(max(cy,1056/s),1188-1056/s); r=cv2.warpAffine(im,np.float32([[s,0,594-cx*s],[0,s,1056-cy*s]]),(CW,CH),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
        if blur: r=cv2.GaussianBlur(r,(0,0),blur)
        if len(_BV)>12: _BV.pop(next(iter(_BV)))
        _BV[k]=r
    return _BV[k]
MWV=np.ascontiguousarray(np.rot90(plw('mw'))); CV=np.stack([CM[:,1]-20,2112-CM[:,0]],1)
MWV=cv2.warpAffine(MWV,np.float32([[1,0,-20],[0,1,0]]),(CW,CH),borderMode=cv2.BORDER_REPLICATE)
def cartv(im,x,y,s,h,walk=None,key=0,**k):
    q=s/.68; tx,ty,ts=x+400*q,y+5,1.12*q; hop=abs(math.sin((walk or 0)*2*math.pi))*7; im=shadow(im,[(x+10,y-5,300*q),(tx+20,y-5,520*q)],.45); im=post(im,lambda c:phones(c,tx,ty-hop,ts))
    def f(c): P1('raju',x,y,s,h,**{**CART,**dict(walk=walk,hands=((130,905),(290,960))),**k}); thela(c,tx,ty-hop,ts,False,0,(walk or 0)*9)
    return fig(im,f,K_(h)+(key,),'noon',(1000,-200),2400)
C5=(.5,.5)
# ================= Maps
def m00(t,d): h=hold(t); return cartv(BV('rd'),330,1790,.72,h,h*1.5),(.5,.5,1.0+.012*t)
def m01(t,d):
    h=hold(t); b=A(17)-A(10); im=BV('rd'); r1=cl((t-(A(15)-A(10)))/.35); r2=cl((t-(A(20)-A(10)))/.35); o1=max(0,t-(A(17)-A(10)-.1)); im=shadow(im,[(594,1690,300)],.4)
    if o1<.7: im=fig(im,lambda c:P1('pol',594,1690+2200*o1**2,.92,h,eyes='dot' if r1<=0 else 'big',look=(.3,0),brow=.2,mouth='flat' if r1<=0 else 'O',hands=((-250,1080),(300,560+60*math.sin(h*9))),tilt=-14*o1),K_(t),'noon',(1000,-200),2200)
    def o(c):
        c.save(); c.translate(0,2200*o1**2); cross(c,594,1080,300,r1,80); c.restore(); k=pop(t,b-.05); k>0 and camera_(c,440,1690,1.75*k); cross(c,640,720,240,r2,76)
    return post(im,o),C5+(1.0+.012*t,)
def m02(t,d):
    h=hold(t); u=(t-(A(30)-A(21)-.05))*.8; im=shadow(BV('berlin',1056,1.02),[(594,1640,620)],.5)
    if u>0: im=post(im,lambda c:phones(c,594,1640,1.42))
    im=fig(im,lambda c:thela(c,594,1640,1.42,False),K_(0)+(1,),'dusk',(594,900),1700)
    def o(c):
        v=max(0,u); X=900*v**1.6; Y=-1300*v**1.3; w=(1-cl(v*1.5))*14*math.sin(t*3)
        if v<1.2: c.save(); c.translate(594+X,1200+Y); c.rotate(40*v); c.scale(.94,.94); TW.shp(TW.sm([(-390,330),(-330,60),(-240+w,-190),(-60,-270),(120+w,-262),(270,-160),(350,80),(400,330),(300,300),(200,346),(90,304),(-20,350),(-140,304),(-260,350)]),(206,50,120),14,-40,-26); [c.drawPath(TW.sm([(a_,-150),(a_*1.25+w,60),(a_*1.4,270)],False),TW.ln(8,(150,26,86))) for a_ in(-180,-50,90,210)]; T_('?',0,110,260,YEL); c.restore()
        if u>.1:
            for i in range(8): a=i*.785+t*.5; q=.5+.5*math.sin(t*9+i); x,y=594+450*math.cos(a),1150+560*math.sin(a); [c.drawLine(x-p*30*q,y-r_*30*q,x+p*30*q,y+r_*30*q,TW.ln(11,(255,255,255))) for p,r_ in((1,0),(0,1))]
    return post(im,o),(.5,.52,1.02+.05*eio(t/d))
def m03(t,d):
    h=hold(t); e=A(38)-A(33)-.1; n=int(cl((t-.25)/e)*99); im=shadow(BV('berlin',900,1.4,700,5),[(594,1690,700)],.5); rows=(6,5,4); tot=int(n/99*15+.01)
    def f0(c):
        k=0; G(c,594,1690,1.46)
        for j_,m in enumerate(rows):
            for i in range(m):
                if k<tot or (k==tot and n<99): v=0 if k<tot else 1-cl(((t-.25)/e*15)%1); xx_=-(m-1)*41+i*82-2; yy_=-372-j_*92-420*v; c.save(); c.translate(xx_,yy_); c.rotate((-1)**k*6+60*v); TW.box(-37,-70,74,140,(40,38,50),7,14,False); c.drawRRect(skia.RRect.MakeRectXY(R(-28,-58,56,116),7,7),P((226,238,214))); c.drawLine(4,58,-4,-58,skia.Paint(AntiAlias=True,Color=skia.Color(214,28,36),StrokeWidth=13)); c.drawCircle(1,18,9,P(BLU)); c.restore()
                k+=1
        c.restore()
    im=post(im,f0); b=6*math.exp(-6*((t*9)%1))*(n<99); im=fig(im,lambda c:thela(c,594,1690+b,1.46,False),K_(t)+(1,),'dusk',(594,600),1800); kk=1+.25*math.exp(-7*max(0,t-e)) if n==99 else 1
    return post(im,lambda c:(big(c,f'{n} PHONE',594,640,190,YEL,20,kk))),C5+(1.0+.02*t,)
def m04(t,d): h=hold(t); x=lerp(180,380,h/d); return cartv(BV('rd'),x,1720,.70,h,h*1.5),C5+(1.04,)
def m05(t,d):
    b=A(53)-A(46)-.05; u=lerp(.18,.60,t/d); g=cl((t-b+.35)/.55); hit=math.exp(-7*max(0,t-b))*(t>b)
    def o(c):
        route(c,CV,GO_,0,1,64); t>b-.35 and route(c,CV,JAM,max(0,.42-.40*g),min(1,.42+.46*g),64); r=np.random.default_rng(3)
        for i in range(26): v=u-.10*r.random(); x,y,_=at(CV,v); dotp(c,x+r.uniform(-20,20),y+r.uniform(-16,16),10)
        x,y,_=at(CV,u); cartm(c,x,y-20-6*abs(math.sin(t*9)),2.5); big(c,'JAM!',594,760,260,(255,80,70),24,pop(t,b,.22),-4)
    return shake(post(MWV,o),hit,t),(.52,.54,lerp(1.3,1.04,eio(t/d)))
def m06(t,d):
    h=hold(t); b=A(60)-A(56); im=cartv(BV('rd'),330,1650,.62,h,None,look=(0,0),brow=0,mouth='flat',eyes='dot',blink=(b+.3<h<b+.42) or (b+.9<h<b+1.0))
    def o(c):
        u=(t*.32)%1.2; c.save(); c.translate(-100+1500*u,1740-40*abs(math.sin(t*5))); c.rotate(t*300); [c.drawArc(R(-46+i*5,-46+i*4,92-i*9,92-i*8),i*50,250,False,TW.ln(7,(170,120,60))) for i in range(5)]; c.restore()
        if t<b+.1: G(c,594,620,pop(t,.05),-5); TW.box(-290,-120,580,240,WHT_,14,26); T_('JAM: 0',0,50,150,RED); c.restore()
        else: big(c,'BAS THELA!',594,660,160,YEL,18,pop(t,A(61)-A(56)),-4)
    return post(im,o),(.5,.55,1.02+.05*t/d)
def m12(t,d):
    b=A(133)-A(122); n=int(1+199*eio((t-b+.15)/1.0)) if t>b-.15 else 1; one=t<b-.15; U=[.42+.02*t] if one else np.r_[.42,dots(199,.05,t)][:n]
    def o(c):
        cars_(c,CV,U,0,24 if one else 14)
        if one: x,y,_=at(CV,.42+.02*t); big(c,'1 phone = ?',x,y-110,86,WH3,14,pop(t,.2))
        else: big(c,f'{n} PHONE',594,800,150,YEL,20,pop(t,b-.1))
    return post(MWV,o),(.52,.55,lerp(1.7,1.03,eio((t-b+.3)/.9)))
def m13(t,d): U=dots(200,.22,t+3); return post(MWV,lambda c:(route(c,CV,GO_,0,cl(t/.5+.1),64),cars_(c,CV,U,0,14),spd(c,594,720,1.35,50+2*math.sin(t*7),60,GO_,'km/h',pop(t,.25)),big(c,'SADAK SAAF',594,1150,140,(130,240,140),18,pop(t,A(145)-A(138))))),C5+(1.03+.01*t,)
def m14(t,d):
    U=dots(200,.012,t+3); b=A(154)-A(147)-.05; hit=math.exp(-7*max(0,t-b))*(t>b); v=lerp(50,5,eio(t/.7)); q=.7*eio((t-.3)/1.4)
    return shake(post(MWV,lambda c:(route(c,CV,GO_,0,1,64),t>.3 and route(c,CV,JAM,max(0,.5-q),min(1,.5+q),64),cars_(c,CV,U,0,14),spd(c,594,720,1.35,v,60,JAM,'km/h'),big(c,'LAAL LINE',594,1150,170,(255,84,74),20,pop(t,b)))),hit,t),C5+(1.03+.012*t,)
def m15(t,d):
    b=A(162)-A(156)-.1; x1=cl((t-(A(160)-A(156)))/.4); im=cv2.convertScaleAbs(cv2.GaussianBlur(MWV,(0,0),8),alpha=.62)
    def o(c):
        car_s(c,440,720,.74,(240,180,50),0); car_s(c,760,870,.74,(80,150,220),0); cross(c,594,665,215,x1,70)
        if t>b:
            [(phf(c,250+i*344,1130,.50*pop(t,b+i*.36),(-6,3,7)[i],(0,.3)),) for i in range(3) if t>b+i*.36]; big(c,'DHEEME PHONE',594,1410,112,(255,100,86),17,pop(t,A(163)-A(156)))
    return post(im,o),C5+(1.0+.014*t,)
def m46(t,d):
    b=A(513)-A(508)-.05; e=VEND-A(508); U=dots(200,.010,t+3); x,y,_=at(CV,.46); q0=A(516)-A(508); hit=math.exp(-6*max(0,t-q0))*(t>q0); u=eo((t-b)/.5)
    def o(c):
        route(c,CV,JAM,0,1,64); cars_(c,CV,U,0,14); q=1+.18*math.sin(t*7); c.drawCircle(x,y,74*q,P(YEL,.35)); dotp(c,x,y,38,YEL); t<b and big(c,'AAP',x,y-74,90,YEL,15,pop(t,.35))
        if t>=b: big(c,'AAP HI',594,640,230,WH3,24,pop(t,b),-2); big(c,'JAM HO!',594,860,230,(255,84,74),25,pop(t,q0-.1,.2),-2)
        if t>e+.4: G(c,594,1420,pop(t,e+.4)); TW.box(-450,-130,900,260,YEL,14,34); T_('Map ne kabhi phansaya?',0,-20,66,DK_,840); T_('Haan ya naa?',0,80,84,RED); c.restore()
    return shake(post(MWV,o),hit,t),(lerp(x/CW,.5,u),lerp(y/CH,.5,u),lerp(2.2,1.03,u) if t>b else 2.2-.1*t)
def m08(t,d):
    h=hold(t); b=A(83)-A(77); op=1.; late=h>b
    im=fig(BV('rk',1450,1.25,560,6),lambda c:P1('raju',400,1900,.94,h,eyes='dot' if not late else 'big',look=(.6,.5) if not late else (.3,0),brow=.2 if not late else -.9,mouth='smile' if not late else 'sad',hands=((-250,1080),(380,820)),legs=False,sweat=late,blink=False),K_(t),'dusk',(1000,700),1300)
    def o(c):
        ringbox(c,880,1330+10*math.sin(t*2),1.25,op,t); k=pop(t,A(86)-A(77)-.05)
        if k>0: G(c,594,840 if 0 else 880,k,-4); TW.box(-430,-105,860,210,(200,24,44),15,24); T_('SHAADI RUKI!',0,46,120,WH3,800); c.restore()
    return post(im,o),C5+(1.0+.02*t,)
def redv(im,b):
    if b<.01: return im
    m=np.zeros((CH,CW),np.float32); Y=lambda y:(y-594)*1.7778+1056; y1=lerp(1210,585,b); X=lambda y,q:594+q*(y-575)*1.05*1.7778; cv2.fillPoly(m,[np.int32([(X(1210,-1),Y(1210)),(X(1210,1),Y(1210)),(X(y1,1),Y(y1)),(X(y1,-1),Y(y1))])],1.); m=cv2.GaussianBlur(m,(0,0),6)[...,None]*.80; g=im.astype(np.float32).mean(2,keepdims=True)/105; return np.clip(im*(1-m)+m*np.float32(JAM)*np.clip(g,.55,1.7),0,255).astype(np.uint8)
def m38(t,d):
    h=hold(t); a=A(430)-A(425)-.05; b=A(435)-A(425)-.05; q=eio((t-b)/.9); im=shadow(redv(BV('rn'),q),[(400,1780,360)],.45); im=fig(im,lambda c:rider(c,'raju',400,1790,.86,h,eyes='dot' if h<b else 'big',look=(.8,-.5),brow=0 if h<b else -.7,mouth='flat' if h<b else 'O',blink=False),K_(t),'night',(900,900),1500)
    def o(c): ph(c,890,1080,.92,6,pop(t,.15),q,'200 m' if t>a else 'Shaadi',t=t); q>0 and big(c,'PHIR LAAL!',594,700,160,(255,90,80),20,pop(t,b+.3),-3)
    return shake(post(im,o),math.exp(-6*max(0,t-b-.2))*(t>b+.2)*.7,t),C5+(1.0+.012*t,)
def m39(t,d):
    h=hold(t); b=A(445)-A(438); st=h>b+.45; u=cl(h/(b+.45)); x=lerp(150,560,u); s=.86; im=shadow(redv(BV('rn'),1.),[(x,1700,300)],.45)
    im=fig(im,lambda c:P1('raju',x,1700,s,h,eyes='big',look=(.9,0) if not st else (.9,-.3),brow=-.5,mouth='open' if not st else 'O',walk=h*2.7 if not st else None,hands=((-260,860),(330,640)),tilt=8 if not st else -7,sweat=True,blink=False),K_(t),'night',(1000,900),1500); hx,hy=x+330*s,1700-650*s-(0 if st else 19*abs(math.sin(h*2.7*2*math.pi)))
    def o(c):
        ringbox(c,hx+16,hy-70,.56,1,t); not st and [c.drawLine(x-300-30*i,1240+i*110,x-520-50*i,1240+i*110,TW.ln(12,(255,255,255))) for i in range(4)]
        if st: r=.5+.5*math.sin(t*9); c.drawRect(R(CW-420,0,440,CH),skia.Paint(Shader=skia.GradientShader.MakeLinear([(CW-420,0),(CW,0)],[skia.Color(255,200,60,0),skia.Color(255,int(120+100*r),int(60+140*(1-r)),150)])))
    return post(im,o),C5+(1.02,)
def m40(t,d):
    h=hold(t); k=int(h*4)%3; L_=(((.62,.56,.80),(1.2,.60,.36)),((.62,.56,.80),(.44,1.1,.56)),((.62,.56,.80),(1.1,.36,1.)))[k]
    im=fig(BV('rn',800,1.3,560,7),lambda c:P1('raju',594,1960,1.10,h,eyes='big',look=(.7*math.sin(h*4),0) if h>.6 else (0,0),brow=-.9,mouth='O',hands=((-190,700),(190,700)),legs=False,blink=False),K_(t),L_,(1000,700),1400)
    def o(c):
        for i in range(16): r=np.random.default_rng(i); x,y=r.uniform(0,CW),r.uniform(0,CH); c.drawCircle(x+60*math.sin(t*2+i),y,r.uniform(40,100),skia.Paint(AntiAlias=True,Color=skia.Color(*[(255,120,60),(80,220,120),(220,90,240)][(i+int(t*4))%3],90),MaskFilter=BL(16)))
        big(c,'GAADI: 0',594,640,190,WH3,20,pop(t,A(452)-A(448)-.2))
    return post(im,o),C5+(1.02+.05*t/d,)
def mala():
    for i in range(15): u=-1+2*i/14; c=TW.c; c.drawCircle(150*u,850+210*(1-u*u),30,P((255,150,40) if i%2 else (255,206,60))); c.drawCircle(150*u,850+210*(1-u*u),30,TW.ln(6))
def baraatv(im,h,dul=True,key=0,beat=4.4):
    ks=['uncle','aunty','boy','girl','u3','a2','u2','g2','b2','k2','a2','b3']; r=np.random.default_rng(7); b=abs(math.sin(h*beat))
    def f(c):
        for row,(y,s,n,xa,xb) in enumerate(((1200,.34,6,130,1060),(1310,.42,5,90,1100),(1450,.52,4,150,1040))):
            for i in range(n):
                x=xa+(xb-xa)*i/(n-1)+r.uniform(-16,16)+10*math.sin(h*2+i); k=ks[(i*5+row*3)%12]; ph_=i*1.9+row; j=abs(math.sin(h*beat+ph_))*34*s*3; up=(i+row+int(h*2.2))%2; P1(k,x,y-j,s,h+i+row*1.3,eyes='dot',look=(r.uniform(-.6,.6),0),mouth='grin' if i%3 else 'open',hands=((-270,600),(280,560)) if up else ((-250,900),(300,640)),tilt=8*math.sin(h*beat+ph_),blink=False)
                X=x+(280*s if up else 300*s); Y=y-j-(1290-(560 if up else 640))*s; TW.box(X-42*s,Y-78*s,84*s,156*s,(44,42,54),5,5,False); TW.box(X-30*s,Y-63*s,60*s,126*s,(150,220,255),2,3,False)
        def dhol(): TW.box(-210,930,420,210,(206,60,50),13,60); [TW.shp(skia.Path().addOval(R(q*210-46,930,92,210)),(250,230,190),11,-8,-8) for q in(-1,1)]; [TW.c.drawLine(-150+i*75,940,-110+i*75,1130,TW.ln(8,YEL)) for i in range(4)]
        P1('dholi',930 if dul else 594,1640-30*b,.60,h,eyes='dot',look=(-.5,0) if dul else (0,0),mouth='grin',hands=((-260,1000-110*(int(h*8)%2)),(260,1000-110*(1-int(h*8)%2))),front=dhol,tilt=6*math.sin(h*beat),blink=False)
        if dul: P1('dulha',600,1640-46*b,.74,h,eyes='dot',look=(0,0),mouth='grin',hands=((-280,560+90*math.sin(h*beat*2)),(280,560-90*math.sin(h*beat*2))),front=mala,blink=False,tilt=7*math.sin(h*beat))
    im=shadow(im,[(560 if dul else 594,1710,320)],.45); return fig(im,f,K_(h)+(key,),'dusk',(200,800),1900)
def bulbsv(c,t):
    q=[(lerp(-40,1230,u),420+150*4*u*(1-u)*.8) for u in np.linspace(0,1,13)]; wl(c,q,6,(40,20,50))
    for i,(x,y) in enumerate(q[1:-1]): col=((255,90,80),(120,240,130),(255,214,60),(250,120,240))[(i+int(t*4))%4]; c.drawCircle(x,y+18,36,skia.Paint(AntiAlias=True,Color=skia.Color(*col,120),MaskFilter=BL(12))); c.drawCircle(x,y+18,15,P(col)); c.drawCircle(x,y+18,15,TW.ln(5))
def m41(t,d):
    h=hold(t); b=A(457)-A(453)-.05; e=A(464)-A(453)-.05; im=baraatv(BV('jn'),h,False)
    def o(c):
        bulbsv(c,t); confetti(c,t+2,40); t<b and big(c,'200 MEHMAN',594,760,138,WH3,18,pop(t,.45),-4); b<t<e and big(c,'200 PHONE',594,760,170,YEL,19,pop(t,b),3)
        if t>=e: big(c,'CHEENTI KI',594,690,150,YEL,18,pop(t,e+.1),-3); big(c,'SPEED!',594,850,170,YEL,19,pop(t,e+.2),-3)
    return post(im,o),(.5,.54,1.08-.05*eio(t/d))
def m42(t,d):
    h=hold(t); b=A(472)-A(468)-.05; hit=math.exp(-6*max(0,t-b))*(t>b); im=baraatv(BV('jn'),h,True); im=fig(im,lambda c:P1('raju',250,1790,.60,h,eyes='big',look=(.8,-.4) if h<b+.5 else (0,0),brow=-.7,mouth='O' if h<b+.4 else 'open',hands=((-190,700),(190,700)),legs=False,blink=False),K_(t)+(4,),'dusk',(800,900),1300)
    def o(c): bulbsv(c,t); t>b and confetti(c,t+3,60); t<b and (big(c,'JAM',594,790,230,(255,90,80),22,pop(t,.1)),cross(c,594,710,190,cl((t-(A(470)-A(468)))/.35),56)); big(c,'BARAAT!',594,800,205,YEL,26,pop(t,b,.2),-4)
    return shake(post(im,o),hit,t),C5+(1.02+.02*math.exp(-3*abs(t-b)),)
def m43(t,d):
    h=hold(t); b=A(480)-A(475)-.1
    def f(c):
        P1('dulha',850,1760,.80,h,eyes='dot',look=(-.7,0) if h>b else (0,0),brow=.1,mouth='grin' if h<b else 'open',talk=h>b,hands=((-280,560+80*math.sin(h*9)),(280,560-80*math.sin(h*9))) if h<b else ((-300,760),(280,1080)),front=mala,legs=False,tilt=5*math.sin(h*4.4))
        P1('raju',320,1800,.76,h,eyes='big' if h<b+.6 else 'dot',look=(.8,-.2) if h<b+1.1 else (0,0),brow=-.4 if h<b+.6 else .3,mouth='O' if h<b+.6 else 'grin',hands=((-250,1080),(330,900)),legs=False,blink=False if h<b+.6 else None)
    im=fig(BV('jn',1056,1.05,594,5),f,K_(t),'dusk',(594,700),1700)
    def o(c): bulbsv(c,t); bub(c,'Main bhi|late hoon!',594,640,110,(200,120),WH3,pop(t,b,.22)); t>b+.6 and confetti(c,t,30)
    return post(im,o),C5+(1.0+.014*t,)
# ================= 1 crore
SHX=1500
def chv(im,t,cx,z,mouth='smile',brow=0,L='day',look=(-.6,0),cy=594):
    s=1.7778*z; X=(1600-cx)*s+594; Y=(888-cy)*s+1056; top=int((778-cy)*s+1056); r=fig(im,lambda c:P1('chacha',X,Y,.205*s,t,eyes='dot',look=look,brow=brow,mouth=mouth,legs=False),K_(t)+(1,0),L,(X-200,Y-900),1000,0); q=im.copy(); a,b=int(max(0,X-190*s)),int(min(CW,X+190*s)); q[:top,a:b]=r[:top,a:b]; return q
def c00(t,d):
    h=hold(t); im=BV('gd',SHX,1.,594,0,('1 BREAD','₹100')); im=rain(im.copy(),t+1.2,16,3,(1.,1.5),v=560)
    def f(c):
        for i,(k,x,s_) in enumerate((('girl',210,.44),('u2',960,.44),('raju',594,.70))): j=abs(math.sin(h*5.2+i*1.3))*90; P1(k,x,1760-j,s_,h+i,eyes='big',look=(0,-.6),brow=-.2,mouth='open' if i%2 else 'grin',hands=((-270,560),(270,560)),blink=False)
    im=fig(shadow(im,[(x,1762,240) for x in(210,960,594)]),f,K_(t),'dusk',(900,800),1700); return rain(im.copy(),t+1.2,8,8,(1.5,2.2),v=560),C5+(1.0+.03*t,)
def c03(t,d):
    h=hold(t); im=chv(BV('gm',1360,1.,594,0,('1 BREAD','₹100')),h,1360,1.,'smile',.1); sp=((340,700),(850,820),(340,960),(850,1070)); im=shadow(im,[(330,1740,240)]); im=fig(im,lambda c:P1('girl',330,1740,.62,h,eyes='big',look=(.4,-.5),mouth='open',hands=((-250,1050),(270,560))),K_(t),'day',(200,200),1900)
    def o(c):
        for i,(x,y) in enumerate(sp): k=pop(t,.10+i*.32,.22); k>0 and bub(c,'+₹1 CRORE',x,y,82,(-50,74),YEL if i%2 else WH3,k)
    return post(im,o),C5+(1.05-.04*eio(t/d),)
def c04(t,d):
    h=hold(t); im=BV('bed',560,1.1,640,3); g=h>.9; j=-90*abs(math.sin((h-1.9)*8))*(h>1.9)*math.exp(-1.*(h-1.9))
    im=fig(im,lambda c:P1('raju',500,1960+j,.98,h,eyes='dot' if not g else 'rupee' if h>1.5 else 'big',look=(.7,.1),brow=.1 if not g else -.4,mouth='flat' if not g else 'grin' if h>1.5 else 'O',hands=((-300,1080),(330,800)) if not g else ((-330,560 if h>1.9 else 900),(330,800)),legs=False,blink=h<.45 or None,tilt=-3),K_(t),'day',(900,500),1500); q=pop(t,.35,.25)
    def o(c): phone(c,930,1130+6*math.sin(t*50)*(t<1.0),1.25,8,q); big(c,'RAJU',400,680,190,YEL,20,pop(t,.9),-5)
    im=post(im,o); return (rain(im.copy(),t-1.6,14,6,(1.4,2.1),v=760) if t>1.6 else im),C5+(1.0+.025*t,)
def c05(t,d):
    h=hold(t); im=fig(BV('bedn',1430,1.2,560,4),lambda c:P1('raju',594,2000,1.12,h,eyes='big',look=(0,.6 if h<1.4 else 0),brow=-1.0,mouth='sad',hands=((-60,1010),(60,1030)),legs=False,tilt=-5+3*math.sin(h*2),bob=.5,blink=(.6<h<.72) or (1.9<h<2.02)),K_(t),'dim',(900,500),1600); k=pop(t,1.0,.2)
    if k>0: im=post(im,lambda c:big(c,'GRRR...',594,740,180,WH3,20,k*(1+.05*math.sin(t*30)),-7))
    return im,C5+(1.0+.05*t,)
def c08(t,d):
    h=hold(t); im=chv(BV('gm',1400,1.,594,0,('1 BREAD','₹100')),h,1400,1.); x=lerp(200,520,h/d); im=shadow(im,[(x,1720,280)]); return fig(im,lambda c:P1('raju',x,1720,.72,h,eyes='dot',look=(.8,0),mouth='smile',walk=h*1.9,hands=((-230,1080),(210,1000)),front=lambda:cash(h,5,1.1)),K_(t),'day',(200,200),1900),C5+(1.03,)
def counter(c,y=1500):
    c.drawRect(R(-10,y,CW+20,900),P((150,84,52))); c.drawRect(R(-10,y-30,CW+20,70),P((216,140,84))); [c.drawLine(-10,q,CW+10,q,TW.ln(12)) for q in(y-30,y+40)]; [c.drawLine(q,y+44,q,CH,TW.ln(8,(104,56,38))) for q in range(120,CW,240)]
def c09(t,d):
    h=hold(t); im=fig(BV('gm',1560,1.7,640,6),lambda c:P1('chacha',594,1580,.92,h,eyes='dot',look=(0,.5),brow=.1,mouth='smile',legs=False,hands=((-360,1080),(360,1080)),tilt=2*math.sin(h*3)),K_(t),'day',(300,300),1700)
    def o(c):
        counter(c,1400)
        for i in range(10): k=pop(t,.55+i*.10,.2); r_=0 if i<4 else 1 if i<7 else 2 if i<9 else 3; j=i-(0,4,7,9)[r_]; k>0 and loaf(594+(j-((4,3,2,1)[r_]-1)/2)*262,1380-r_*112+ (0),.56*k,(-1)**i*3)
        big(c,'10 BREAD',594,650,190,YEL,20,pop(t,1.55))
    return post(im,o),C5+(1.0+.02*t,)
QK=['aunty','uncle','girl','boy','kisan','a2','u2','g2','b2','k2','u3','b3']
def c10(t,d):
    h=hold(t); im=chv(BV('gm',1400,1.,594,0,('1 BREAD','₹100')),h,1400,1.,'O',-.5)
    def f(c):
        for i in range(13): u=i/12; s=lerp(.24,.70,u**1.4); x=lerp(760,260,u)+(170*math.sin(i*1.9))*(.4+u*.7); y=lerp(1395,1900,u**1.4); P1(QK[(i*5)%12],x,y,s,h+i,eyes='dot',look=(.5,-.2),mouth='smile' if i%3 else 'grin',hands=((-150,1040),(150,1040)),front=lambda:(TW.bundle(0,1040,3,1.1),TW.bundle(16,985,-4,1.05)))
    im=fig(im,f,K_(t),'day',(200,200),2000); return post(im,lambda c:(big(c,'50',594,700,280,YEL,24,pop(t,.75),-3),big(c,'CROREPATI!',594,870,160,YEL,19,pop(t,.85),-3))),C5+(1.12-.10*eio(t/1.5),)
def c11(t,d):
    a,b=A(88)-A(86),A(90)-A(86); h=hold(t); k,line,q=('aunty','₹1,000!',t) if t<a else ('uncle','₹10,000!',t-a) if t<b else ('boy','₹1 LAKH!',t-b); n=1+int(t>=a)+int(t>=b)
    im=fig(BV('gm',(500,900,400)[n-1],1.4,640,7),lambda c:P1(k,594,2040-20*abs(math.sin(h*9)),1.12,h,eyes='big',look=(0,0),brow=-.5,mouth='open',talk=True,hands=((-210,1080),(330,620)),legs=False,front=lambda:cash(h,6),blink=False),K_(t)+(n,0),'day',(300,300),1700); return post(im,lambda c:bub(c,line,594,700,170,(60,120),YEL,pop(q,.05,.2))),C5+(1.10-.08*eo(q/.25),)
def flipv(t,F0,l1,l2,plate,L,one=False):
    h=hold(t); u=cl((h-F0)/.34); sc=math.cos(math.pi*u); new=u>=.5; sy=max(.04,abs(sc)); hit=math.exp(-9*max(0,t-F0-.34))*(t>F0+.34); an=-24*math.sin(math.pi*cl((h-F0+.35)/.35)); dn=20*math.exp(-7*max(0,h-F0-.34))*math.sin((h-F0-.34)*26) if h>F0+.34 else 0
    r=fig(BV(plate,1560,1.7,640,6),lambda c:P1('chacha',594,1560+an+dn,1.02,h,eyes='dot',look=(-.55 if h<F0-.3 or h>F0+1.1 else 0,.2 if F0-.3<h<F0+.4 else 0),brow=.55 if new else .2,mouth='grin' if new else 'smile',hands=((-440,960),(440,960)),legs=False,tilt=4*math.sin(h*4) if new else 0),K_(t),L,(594,500),1700)
    def o(c):
        counter(c,1440); y=1240+an+dn
        if not one: pboard(c,594,y,1.,'1 BREAD',l2 if new else l1,RED if new else GRNN,sy,980,380)
        else:
            c.save(); c.translate(594,y); c.scale(1.,sy); TW.box(-500,-190,1000,380,WHT_,13,18); T_('1 BREAD',0,-70,100); ft=TW.F('Bold',132); q='₹1,00,00,00'; A_=ft.measureText(q); z_=ft.measureText('0'); b_=ft.measureText('1'); x=-(A_+z_)/2; c.drawString(q,x,110,ft,P(DK_ if new else RED))
            if new: k=1+.55*math.exp(-6*max(0,h-F0-.3)); c.save(); c.translate(x+A_+b_*.62+22,60); c.scale(k,k); c.drawCircle(0,0,60,P(YEL)); c.drawCircle(0,0,60,TW.ln(8)); c.drawString('1',-b_/2-4,49,ft,P(RED)); c.restore()
            else: c.drawString('0',x+A_,110,ft,P(RED))
            c.restore()
    r=post(r,o); return shake(r,hit,t),C5+(1.02+.012*t,)
def c12(t,d): return flipv(t,.55,'₹100','₹1 LAKH','gm','day')
def c13(t,d):
    h=hold(t); g=h>1.2; im=BV('gke',1330,1.35,640,4,('BREAD','KHATAM')); im=fig(im,lambda c:P1('raju',560,2020,1.08,h,eyes='dot' if h<.9 else 'big',look=(.6,-.6) if h<1.9 else (0,0),brow=.1 if not g else -.9,mouth='grin' if not g else 'sad',hands=((-210,1090),(230,1080)),legs=False,front=lambda:cash(h),tilt=-3-5*spring(h-1.2,1.4,4)),K_(t),'noon',(900,500),1500)
    return post(im,lambda c:(G(c,594,680,pop(t,1.15),-4),TW.box(-440,-130,880,260,WHT_,15,20),T_('BREAD KHATAM',0,50,130,RED,820),c.restore()) if t>1.15 else None),C5+(1.02+.06*eio(t/d),)
def c14(t,d):
    im=BV('gm',1200,1.6,700,14); n=int(lerp(2,20,eio((t-.3)/1.1))); b=A(112)-A(109)
    def f(c):
        c.drawRect(R(-10,1500,CW+20,700),P((214,146,92))); c.drawLine(-10,1500,CW+10,1500,TW.ln(12))
        for i in range(n): TW.bundle(170+(i%2)*200+((i//2)%2)*30,1480-(i//2)*78,(-1)**i*3,1.2)
        for i in range(10): r_=0 if i<4 else 1 if i<7 else 2 if i<9 else 3; j=i-(0,4,7,9)[r_]; loaf(860+(j-((4,3,2,1)[r_]-1)/2)*140,1470-r_*88,.33,(-1)**i*2)
        big(c,'NOTE',300,560,120,WH3,16,pop(t,.1)); big(c,'x 10',300,690,130,(120,240,130),17,pop(t,.9)); big(c,'BREAD',850,560,120,WH3,16,pop(t,b-.1)); big(c,'wahi 10',850,690,120,YEL,16,pop(t,b+.5))
    return post(im,f),C5+(1.0+.015*t,)
def c31(t,d):
    h=hold(t); im=chv(BV('gkn',1400,1.,594,0,('1 BREAD','₹90 LAKH')),h,1400,1.,'smile',.2,'night'); x=lerp(150,520,h/d); im=shadow(im,[(x,1720,280)],.5); return fig(im,lambda c:P1('raju',x,1720,.76,h,eyes='big',look=(.9,-.2),brow=-.4,mouth='open',hands=((-190,1040),(210,1030)),walk=h*2.6,front=lambda:cash(h,9,1.2),blink=False,sweat=True,tilt=6),K_(t),'night',(1000,1000),1400),C5+(1.02+.05*t/d,)
def c32(t,d):
    h=hold(t); e=spring(h-.02,1.5,4.2); x=lerp(-420,520,min(1.08,e)); g=h>.5; im=fig(BV('gkn',1345,1.2,640,5,('1 BREAD','₹90 LAKH')),lambda c:P1('raju',x,2020,1.06,h,eyes='big' if not g else 'dot',look=(.6,-.5) if h<1.2 else (0,0),brow=.12 if g else -.2,mouth='grin' if g else 'open',hands=((-210,1090),(230,1080)),legs=False,front=lambda:cash(h),tilt=-3+2*math.sin(h*5)),K_(t),'night',(1000,700),1400); return post(im,lambda c:big(c,'₹1 CRORE',594,640,200,YEL,21,pop(t,A(300)-A(297)),-3)),C5+(1.03+.02*t,)
def c33(t,d): return flipv(t,A(304)-A(302)-.12,'','','gkn',((.70,.60,.78),(.95,.66,.34)),True)
def c34(t,d):
    h=hold(t); a=h>.35; b=h>.7; fa=h-1.0; s=spring(h-.7,1.3,4); dim=1-.30*eio((t-.7)/1.2); lk=(.7,-.5) if h<.8 else (.1,.75) if h<1.6 else (0,0); hd=((-210,1090),(230,1080)) if fa<.15 else ((-268,1130),(268,1130))
    im=fig(BV('gkn',1345,1.2,640,5,('1 BREAD','₹1,00,00,001')),lambda c:P1('raju',560,2020+58*s*b,1.06,h,eyes='big' if a else 'dot',look=lk,brow=.12 if not a else -.35 if not b else -1.0,mouth='grin' if not a else 'flat' if not b else 'sad',hands=hd,legs=False,front=lambda:cash(h,fall=fa if fa>0 else None),tilt=-3-7*s*b,blink=(1.45<h<1.6),sweat=b and h<1.7,bob=.6),K_(t),'night',(1000,700),1400,fl=dim); return post(im,lambda c:big(c,'₹1 KAM!',594,660,220,(255,96,84),22,pop(t,.8),-4)),C5+(1.03+.08*eio(t/d),)
def c44(t,d):
    b=A(436)-A(429)-.1; im=BV('gr',1100,1.)
    def o(c):
        for j,x in enumerate((230,594,958)):
            for i in range((3,6,9)[j]): q=pop(t,.05+(i+j)*.13,.2); q>0 and loaf(x,1690-i*84,.66*q,(-1)**i*3)
        big(c,'AMEER DESH',594,600,150,YEL,18,pop(t,A(433)-A(429)-.1),-3); t>b and big(c,'= BREAD',594,780,170,WH3,19,pop(t,b),2)
        if t>d-.95: G(c,594,1330,pop(t,d-.95)); TW.box(-470,-140,940,280,YEL,14,34); T_('1 crore mile to kaam',0,-26,76,DK_,880); T_('par jaoge? Haan ya naa',0,72,76,RED,880); c.restore()
    return post(im,o),C5+(1.0+.02*t,)
def c17(t,d):
    h=hold(t); im=fig(BV('gn0' if 0 else 'gm',560,1.4,620,7),lambda c:P1('raju',594,1960,1.08,h,eyes='dot' if h<1.3 else 'big',look=(.2,-.9) if h<1.3 else (0,-.2),brow=.5 if h<1.3 else -.2,mouth='flat' if h<1.3 else 'grin',hands=((-260,1090),(150,740)) if h<1.3 else ((-260,1090),(320,560)),legs=False,tilt=5*math.sin(h*2) if h<1.3 else -3),K_(t),'noon',(900,300),1600); return post(im,lambda c:bulb(c,594,620,1.2,pop(t,1.3,.2)) if t>1.3 else None),C5+(1.0+.02*t,)
def c18(t,d):
    h=hold(t); u=h/d; x=lerp(60,330,u); im=chv(BV('gm',1400,1.,594,0,('1 BREAD','₹2 LAKH')),h,1400,1.,'O',-.4,'noon'); im=shadow(im,[(x+100,1722,400)]); return fig(im,lambda c:(P1('raju',x,1720,.68,h,eyes='big',look=(.8,0),brow=.3,mouth='grin',walk=h*2.1,hands=((130,905),(290,960)),tilt=6,sweat=True,blink=False),thela(c,x+410,1722,1.16,True,0,h*8)),K_(t),'noon',(900,-200),2400),C5+(1.03,)
def c19(t,d):
    h=hold(t); b=A(159)-A(152)-.1; ga=t>b; im=BV('gke',900,1.)
    if not ga:
        th=h>1.0; tx=lerp(-160,170,eo((h-1.0)/.7)); im=shadow(im,[(600,1720,520)])
        def f(c):
            if h<1.2: P1('raju',lerp(900,1400,cl(h/1.1)),1700,.68,h,eyes='dot',look=(.8,0),mouth='smile',walk=h*1.8)
            thela(c,600,1720,1.2); th and P1('thief',tx,1720,.66,h,eyes='big',look=(.9,0),brow=.5,mouth='grin',walk=h*2.2 if h<1.7 else None,tilt=5,hands=((-150,900),(150,900)))
    else:
        q=h-b; rx=lerp(1400,840,eo(q/.45)); g=q>.55; im=shadow(im,[(rx,1720,280)])
        def f(c):
            for i in range(15): r_=0 if i<6 else 1 if i<11 else 2; j=i-(0,6,11)[r_]; TW.bundle(130+j*110+r_*50,1700-r_*66,(-1)**i*7,1.1)
            P1('raju',rx,1720,.74,h,eyes='dot' if not g else 'big',look=(-.9,.2),brow=0 if not g else -.9,mouth='smile' if not g else 'O',hands=((-250,1080),(250,1080)) if q<1.5 else ((-190,700),(190,700)),walk=h*2 if q<.45 else None,sweat=g,blink=False)
    im=fig(im,f,K_(t),'noon',(900,-200),2400)
    return (post(im,lambda c:(big(c,'THELA',594,600,210,YEL,21,pop(t,A(164)-A(152)),-3),big(c,'GAYAB!',594,800,210,YEL,21,pop(t,A(164)-A(152)+.1),-3))) if ga else im),C5+(1.03+.03*max(0,t-b),)
def c20(t,d):
    h=hold(t); x=lerp(60,420,cl((h-.2)/3.6)**1.2); im=BV('berlin0',1056,1.); im=shadow(im,[(x+160,1722,460)])
    def f(c): (P1('ger',-60+lerp(0,190,eo((h-1.3)/.6)),1580,.52,h,eyes='big',look=(.9,0),brow=-.8,mouth='O',hands=((-300,600),(300,600)),sweat=True,blink=False) if h>1.3 else None); P1('thief',x,1720,.70,h,eyes='big',look=(.8 if int(h*1.2)%2 else -.8,0),brow=.5,mouth='grin',walk=h*2.7,hands=((130,905),(290,960)),tilt=7,blink=False); thela(c,x+420,1722,1.2,False,-3,h*14)
    return fig(im,f,K_(t),'dusk',(594,1000),1700),C5+(1.03,)
def c21(t,d):
    b=A(189)-A(180); h=hold(t)
    if t<b:
        n=min(11,int(max(0,t-.2)/.10)+1); q=f'{2*10**n:,}'
        def o(c): c.drawRect(R(0,0,CW,CH),P((30,16,44),.30)); loaf(594,760,1.7,-4); pboard(c,594,1220,1.0,'1 BREAD (1923)',(q if n<11 else '200 ARAB')+' MARK',RED,1.,1040,420,-1)
        return post(BV('berlin0',1000,1.3,720,8),o),C5+(1.0+.02*t,)
    im=fig(BV('berlin0',1000,1.2,720,7),lambda c:P1('thief',480,1980,1.06,h,eyes='big',look=(.8,0) if t-b<1.2 else (0,0),brow=.6,mouth='grin',hands=((-260,1090),(330,760)),legs=False,tilt=3*math.sin(h*5),blink=(t-b)>1.9 and (t-b)<2.05),K_(t),'dusk',(900,900),1500); return post(im,lambda c:(thela(c,810,1010,1.05,False,-4+2*math.sin(t*5)),big(c,'THELA > NOTE',594,560,130,YEL,17,pop(t,A(195)-A(180)-.1)))),C5+(1.02+.03*(t-b),)
def c15(t,d):
    im=BV('gm',1500,1.5,740,14); f0=A(119)-A(116); a=A(121)-A(116); b=A(123)-A(116); ph_=math.pi*eio((t-f0+.15)/.45)
    def f(c):
        if t<a-.1: k=math.cos(ph_); (bnote(c,594,1050,1.9,-3,sx=max(.05,abs(k))) if ph_<math.pi/2 else token(c,594,1050,2.1,ph_)); t>f0+.2 and big(c,'BAS EK TOKEN',594,620,140,YEL,18,pop(t,f0+.2))
        else:
            u=eio((t-a+.1)/.45); v=eio((t-b+.05)/.5); hx=lerp(-300,420,u); token(c,hx+120,820,.95,0); hand_(c,hx,880,1.05,0,(150,92,58)); bx=lerp(1900,700,v); c.save(); c.translate(bx,1340); c.scale(-1,1); hand_(c,0,0,1.05,0,(70,132,196),(244,190,142)); c.restore(); loaf(bx-60,1240,.95,-6); big(c,'Token do',594,560,130,WH3,16,pop(t,a+.1)); big(c,'Bread lo',594,1130 if 0 else 1090,130,YEL,16,pop(t,b+.2))
    return post(im,f),C5+(1.0+.015*t,)
def hand_(c,x,y,s,r,col,sk_=(236,176,126)): G(c,x,y,s,r); TW.limb([(-620,60),(-250,40),(-60,0)],150,col,12); TW.shp(TW.sm([(-90,-70),(20,-92),(120,-60),(150,-20),(120,20),(150,60),(60,92),(-70,80)]),sk_,12,-14,-16); [c.drawPath(TW.sm([(40,q),(100,q-4),(130,q+4)],False),TW.ln(8)) for q in(-24,24)]; c.restore()
def c16(t,d):
    h=hold(t); bt=h>.55; no=h>1.05
    im=fig(BV('gm',700,1.3,620,7),lambda c:P1('raju',594,1980+(16*math.sin(h*40) if .55<h<.95 else 0),1.12,h,eyes='dot' if not bt else 'big',look=(0,.3) if not no else (0,0),brow=.2 if not bt else -.8,mouth='open' if not bt else 'sad' if no else 'grin',hands=((-120,lerp(1000,760,eo(h/.45))),(120,lerp(1000,760,eo(h/.45)))) if not no else ((-300,980),(300,960)),legs=False,blink=.55<h<.95,tilt=-6*no),K_(t),'noon',(300,300),1600)
    def o(c): y=lerp(1560,1290,eo(t/.45)) if not no else 1330; token(c,594+(300 if no else 0),y+(60 if no else 0),.92,.35 if no else 0); .55<t<1.1 and big(c,'KATTT!',594,680,190,WH3,20,pop(t,.56,.15),8); t>1.3 and big(c,'TOKEN KHAOGE?',594,640,102,YEL,17,pop(t,1.3),-3)
    return post(im,o),C5+(1.02+.03*t,)
def cT(t,d):
    h=hold(t); im=chv(BV('gm',1400,1.,594,0,('1 BREAD','₹1 LAKH')),h,1400,1.,'O',-.6); x=lerp(230,330,h/d); im=shadow(im,[(x+160,1722,460)])
    def f(c):
        for i in range(9): TW.bundle(120+(i%6)*190+(i//6)*90,1800-(i//6)*62+(i%2)*26,(-1)**i*9,1.05)
        P1('thief',x,1700,.74,h,eyes='big',look=(.8 if int(h*1.6)%2 else -.8,0),brow=.5,mouth='grin',walk=h*2.4,hands=((130,905),(290,960)),tilt=7,blink=False); thela(c,x+430,1702,1.22,False,-3,h*12)
    return fig(im,f,K_(t),'day',(200,200),2100),C5+(1.0+.012*t,)
V=dict(R1={0:m00,1:m01,2:m02,3:m03,4:m04,5:m05,6:m06,12:m12,13:m13,14:m14,15:m15,46:m46},R2={8:m08,38:m38,39:m39,40:m40,41:m41,42:m42,43:m43,15:m15,46:m46},R3={0:c00,3:c03,4:c04,5:c05,8:c08,9:c09,10:c10,11:c11,12:c12,13:c13,14:c14,31:c31,32:c32,33:c33,34:c34,44:c44},R4={12:cT,17:c17,18:c18,19:c19,20:c20,21:c21,15:c15,16:c16})[RN]
if RN=='R4': CAP=[(i,q.replace('Pehli: |thela bharkar note|','|Thela bharkar note|')) for i,q in CAP]
A0=lambda i:A(i)-.06
SG=dict(R1=lambda:[(0,A0(63)),(41.95,A0(167)),(A0(508),VEND+1.4)],R2=lambda:[(A0(77),A0(88)),(A0(425),A0(483)),(A0(156),A0(167)),(A0(508),VEND+1.4)],R3=lambda:[(0,A0(8)),(A0(28),A0(50)),(A0(68),A0(116)),(A0(289),A0(319)),(A0(429),A0(440)+.0)],R4=lambda:[(A0(97),A0(102)),(A0(132),A0(139)),(A0(144),A0(197)),(A0(116),A0(132))])[RN]()
TT=dict(R1=('m1','m2'),R2=('r3','r4'),R3=('r5','r6'),R4=('r7','r8'))[RN]; LEN=[b-a for a,b in SG]; RD=sum(LEN)
def src(t):
    for (a,b),l in zip(SG,LEN):
        if t<l-1e-6: return a+t
        t-=l
    return SG[-1][1]-.002
def tw(n,h): i=cv2.imread(f'o/tt_{n}.png',-1); return i.shape[1]*h/160
def wrap(c_):
    f=F('Bold',52); W_=[(w,q%2) for q,s in enumerate(c_.split('|')) for w in s.split()]; tot=f.measureText(' '.join(w for w,_ in W_)); n=1 if tot<880 else 2 if tot<1700 else 3; L=[[]]; x=0
    for w in W_:
        m=f.measureText(w[0]+' ')
        if x+m*.5>tot/n and len(L)<n: L.append([]); x=0
        L[-1].append(w); x+=m
    return f,L
TD=2.7
def vframe(t):
    t=min(t,RD-.002); T=src(t); i=[k for a,k in SCT if T>=a-1e-6][-1]; 
    if i not in V: i=min(V,key=lambda k:abs(dict((k_,a_) for a_,k_ in SCT)[k]-T))
    st=dict((k,a) for a,k in SCT); a=st[i]; b=st.get(i+1,DUR); N[0]=i; im,(cx,cy,z)=V[i](T-a,b-a); z=max(1.,z); cx=min(max(cx,.5/z),1-.5/z); cy=min(max(cy,.5/z),1-.5/z); s=WO/CW*z; im=cv2.warpAffine(im,np.float32([[s,0,WO/2-cx*CW*s],[0,s,HO/2-cy*CH*s]]),(WO,HO),flags=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    im=cv2.multiply(im,EDV,scale=1/255); im=cv2.blendLinear(im,WHV,EMV,1-EMV); im=cv2.multiply(im,PAV,scale=1/255); s_,s,c=sk(im); TW.use(c)
    if t<TD:
        c.drawRect(R(0,0,WO,760),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,0),(0,760)],[skia.Color(14,20,60,190),skia.Color(14,20,60,0)]))); h1=min(150,900/tw(TT[0],1)); h2=min(180,900/tw(TT[1],1)); out2(c,TT[0],540,500,h1,WH3,13); out2(c,TT[1],540,500+h2*1.32,h2,(255,216,40),15)
    tg=TAGS.get(i) if t>=TD else None; f=F('Bold',26); q='OOPS MY BUSINESS'; w=f.measureText(q); c.drawRRect(skia.RRect.MakeRectXY(R(540-w/2-24,262,w+48,50),25,25),P(INK)); c.drawString(q,540-w/2,296,f,P(CRM))
    if tg: f=F('Bold',40); w=f.measureText(tg); c.save(); c.translate(540,362); c.rotate(-1.2); c.drawRect(R(-w/2-22+5,-30+7,w+44,66),P((18,12,28),.6)); c.drawRect(R(-w/2-22,-30,w+44,66),P(YEL)); c.drawRect(R(-w/2-22,-30,w+44,66),TW.ln(5)); c.drawString(tg,-w/2,17,f,P(DK_)); c.restore()
    if i in EXA: f=F('Bold',24); c.drawString('Example',72,300,f,P((255,255,255)))
    j=max([q for q in range(len(CAP)) if T>=CT[q]],default=-1)
    if j>=0 and CAP[j][1] and T<CT[j+1]-.02:
        f,L=wrap(CAP[j][1]); k=eo((T-CT[j])/.12); mw=max(f.measureText(' '.join(w for w,_ in l)) for l in L); hh=len(L)*66+34; y0=1490-hh; c.drawRoundRect(R(540-mw/2-32,y0+(1-k)*14,mw+64,hh),20,20,P((18,12,28),k))
        for n,l in enumerate(L):
            x=540-f.measureText(' '.join(w for w,_ in l))/2
            for w,q in l: c.drawString(w,x,y0+66*n+66+(1-k)*14,f,P(YEL if q else WH3,k)); x+=f.measureText(w+' ')
    s.flushAndSubmit(); s_[...,3]=255; return s_
if CMD[0]=='mids':
    L=[]; print(RN,round(RD,2),[round(q,2) for q in LEN]); ts=[]; t=0
    marks=sorted({0.0}|{round(q,3) for q in np.arange(0,RD,RD/28)})
    for t in marks: g=cv2.resize(cv2.cvtColor(vframe(t+.3 if t else 0),cv2.COLOR_RGBA2BGR),(324,576),interpolation=cv2.INTER_AREA); cv2.putText(g,f'{t:.1f}',(8,566),0,.6,(0,0,255),2); L.append(g)
    while len(L)%10: L.append(L[0]*0)
    cv2.imwrite(CMD[1],np.vstack([np.hstack(L[i:i+10]) for i in range(0,len(L),10)]),[1,88])
elif CMD[0]=='still': cv2.imwrite(CMD[2],cv2.cvtColor(vframe(float(CMD[1])),cv2.COLOR_RGBA2BGR),[1,95])
elif CMD[0]=='render':
    import soundfile as sf
    m,sr=sf.read(WAV); o=[]
    for a,b in SG: q=m[int(round(a*sr)):int(round(b*sr))].copy(); n=int(.012*sr); r=np.linspace(0,1,n)[:,None]; q[:n]*=r; q[-n:]*=r[::-1]; o.append(q)
    o=np.concatenate(o); sf.write(f'work/{RN}.wav',o,sr); n=int(RD*24); tmp=f'seg/{RN}_x.mp4'
    p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgba','-s',f'{WO}x{HO}','-r','24','-i','-','-i',f'work/{RN}.wav','-map','0:v','-map','1:a','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','medium','-crf','15','-g','48','-threads','1','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-c:a','aac','-b:a','256k','-movflags','+faststart','-shortest',tmp],stdin=subprocess.PIPE)
    for q in range(n):
        p.stdin.write(vframe(q/24).tobytes()); q%96==0 and print(q,n,flush=True)
    p.stdin.close(); p.wait(); os.rename(tmp,CMD[1]); print('done',p.returncode)
