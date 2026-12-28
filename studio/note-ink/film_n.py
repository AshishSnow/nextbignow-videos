exec(open('kit_n.py').read())
AL=json.load(open('work/align.json')); A=lambda i:AL[i][1]; VEND=169.16; DUR=VEND+3.0; FPS=24
def big(c,s,x,y,z,col=YEL,e=13,k=1.,r=0): k>.02 and TW.big(s,x,y,z,col,e,r,k)
def pop(t,a,d=.28): return back((t-a)/d) if t>a else 0.
N=[0]
def K_(t): return (N[0],int(t*12+1e-6))
def ch_wide(im,t,mouth='grin',brow=.3,L='day',src=(1500,480),look=(-.8,0),x=1600):
    r=fig(im,lambda c:P1('chacha',x,888,.205,t,eyes='dot',look=look,brow=brow,mouth=mouth,legs=False),K_(t)+(1,0),L,src,600,0); q=im.copy(); q[:778,x-170:x+170]=r[:778,x-170:x+170]; return q
QK=['aunty','uncle','girl','boy','kisan','a2','u2','g2','b2','k2','u3','b3']
def queue(c,t,x0,n,y=850,s=.19,step=104,act=None,skip=0,cashy=True):
    for i in reversed(range(n)):
        k=QK[(i+skip)%12]; j=abs(math.sin(t*6+i*1.7))*18 if act else 0; up=act and (i*7+int(t*2.2))%3==0
        P1(k,x0-i*step,y-j+(i%2)*10,s,t+i,eyes='big' if up else 'dot',look=(.8,0),mouth='open' if up else ('smile' if cashy else 'sad'),talk=bool(up),hands=((-150,1030),(260,600)) if up else ((-150,1040),(150,1040)),front=(lambda i=i:(TW.bundle(0,1040,3,1.1),TW.bundle(16,985,-4,1.05))) if cashy else None)
# ---------------------------------------------------------------- shots. t local, d length
def s00(t,d):
    h=hold(t); im=BG('gd',sign=('1 BREAD','₹100'))
    def f(c):
        for i,(k,x,s_) in enumerate((('girl',250,.30),('u2',1000,.29),('aunty',460,.33),('boy',820,.33),('raju',640,.42))):
            j=abs(math.sin(h*5.2+i*1.3))*70; P1(k,x,1010-j,s_,h+i,eyes='big',look=(0,-.6),brow=-.2,mouth='open' if i%2 else 'grin',hands=((-270,560),(270,560)),blink=False)
    im=shadow(im,[(x,1012,170) for x in(250,1000,460,820,640)]); im=ch_wide(im,h,'grin',.3,'dusk'); im=rain(im.copy(),t+1.2,24,3,(.7,1.1)); im=fig(im,f,K_(t),'dusk',(1500,480),1300); im=rain(im.copy(),t+1.2,9,8,(1.1,1.7),(1130,CW)); return im,(.5,.5,1.0+.03*t)
def mach(t,plate='bank',calm=False): return fig(BG(plate,1056,560,1.5,7),lambda c:machine(c,1056,640,1.05,t,1.,calm),K_(t),'room',(1056,0),1300)
def s01(t,d):
    h=hold(t); im=mach(h); r=np.random.default_rng(4)
    def f(c): c.drawRect(R(0,0,0,0),P(DK_))
    for i in range(30):
        u=t*1.5-i*.11
        if 0<u<1.6: a=r.uniform(-1.2,1.2); put(im,art('note',150,84),1056+a*760*u,560-900*u+720*u*u,200*u*a,1.4)
        else: r.uniform()
    return im,(.5,.5,1.02+.03*t)
def s02(t,d):
    h=hold(t); im=mach(h); k=pop(t,.35); 
    def f(c):
        c.drawRect(R(0,0,CW,CH),P((30,16,44),.36*cl(t/.3))); bnote(c,1056,470,1.65*k,-4+2*math.sin(t*2)); q=pop(t,1.05)
        if q>0: c.save(); c.translate(1420,760); c.scale(q,q); c.rotate(-7); TW.shp(TW.poly((-300,0),(-220,-105),(300,-105),(300,105),(-220,105)),YEL,12); c.drawCircle(-205,0,20,P((60,40,50))); T_('₹2.29',50,42,150,RED); c.restore()
        big(c,'chhapne ka kharcha',980,960,76,(255,255,255),11,pop(t,1.35))
    return post(im,f),(.5,.5,1.0+.02*t)
def s03(t,d):
    h=hold(t); im=ch_wide(BG('gm',sign=('1 BREAD','₹100')),h,'smile',.1,look=(0,0)).copy(); spots=((250,250),(110,520),(540,430),(760,640),(870,210),(960,470),(1260,250),(1900,420))
    def f(c):
        for i,(x,y) in enumerate(spots):
            k=pop(t,.10+i*.21,.22)
            if k>0: bub(c,'+₹1 CRORE',x+90,y+20,50,(-50,64),YEL if i%2 else (255,255,255),k)
    return post(im,f),(.47,.46,1.12-.10*eio(t/d))
def s04(t,d):
    h=hold(t); im=BG('bed',560,640,1.45,2); g=h>.9; j=-90*abs(math.sin((h-1.9)*8))*(h>1.9)*math.exp(-1.*(h-1.9)); sq=.12*math.exp(-8*abs(h-.92))
    def f(c):
        c.save(); squash(c,800,1330,sq); P1('raju',800,1330+j,.88,h,eyes='dot' if not g else 'rupee' if h>1.5 else 'big',look=(.7,.1),brow=.1 if not g else -.4,mouth='flat' if not g else 'grin' if h>1.5 else 'O',hands=((-300,1080),(330,800)) if not g else ((-330,560 if h>1.9 else 900),(330,800)),legs=False,blink=h<.45 or None,tilt=-3); c.restore()
    im=fig(im,f,K_(t),'day',(1700,300),1100); q=pop(t,.35,.25)
    def o(c): TW.shp(TW.sm([(120,1060),(300,960),(800,980),(1320,960),(1560,1050),(1580,1300),(100,1300)]),(74,124,204),12,-26,-20); [c.drawPath(TW.sm([(500+i*300,990),(530+i*300,1080),(500+i*300,1180)],False),TW.ln(8,(44,80,150))) for i in range(3)]; phone(c,1230+6*math.sin(t*50)*(t<1.0),540,1.25,8,q)
    im=post(im,o)
    if t>1.6: im=rain(im.copy(),t-1.6,18,6,(1.,1.7),v=620)
    return im,(.5,.5,1.0+.025*t)
def s05(t,d):
    h=hold(t); im=BG('bedn',1430,500,1.7,5); g=.05*math.sin(h*9)*(1.0<h<1.7)
    def f(c): P1('raju',1010,1330,1.0,h,eyes='big',look=(0,.6 if h<1.4 else 0),brow=-1.0,mouth='sad',hands=((-60,1010),(60,1030)),legs=False,tilt=-5+3*math.sin(h*2),bob=.5,blink=(.6<h<.72) or (1.9<h<2.02))
    im=fig(im,f,K_(t),'dim',(1700,200),1200); k=pop(t,1.0,.2)
    if k>0: im=post(im,lambda c:[big(c,'GRRR',1500+i*150,900-i*120,(120,84)[i],(255,255,255),14,k*(1+.08*math.sin(t*30+i)),-10+i*14) for i in(0,1)])
    return im,(.5,.5,1.0+.05*t)
def pot(c,x,y,s,r=0,col=(196,204,214)):
    G(c,x,y,s,r); TW.shp(TW.sm([(-120,-110),(-90,-70),(-140,20),(-110,110),(0,134),(110,110),(140,20),(90,-70),(120,-110),(0,-128)]),col,12,-28,-10); c.drawOval(R(-116,-134,232,46),P((90,96,110))); c.drawOval(R(-116,-134,232,46),TW.ln(9)); c.restore()
def s06(t,d):
    h=hold(t); im=BG('kit',1150,640,1.45,2); g=h>1.75; tp=eio((h-1.2)/.5)
    def f(c): P1('raju',560,1340,.92,h,eyes='dot' if not g else 'big',look=(.8,.1) if h<2.3 else (0,0),brow=.1 if not g else -.6,mouth='smile' if not g else 'O' if h<2.5 else 'flat',hands=((-260,1080),(430,lerp(720,640,tp))),legs=False)
    im=fig(im,f,K_(t),'day',(300,300),1100)
    def o(c):
        TW.shp(TW.poly((1240,760),(1560,760),(1520,920),(1280,920)),(120,126,140),12); TW.limb([(1560,800),(1760,780)],30,(60,56,66),10); steam(c,1400,730,1.4,t); c.save(); pot(c,1000,lerp(640,560,tp),1.0,lerp(0,118,tp)); c.restore()
        if t>1.9: u=(t-1.9)%1.2; c.drawOval(R(1130,640+380*u*u,20,28),P((255,255,255),1-u*.6))
        big(c,'DOODH?',1640,360,120,(255,255,255),14,pop(t,2.0),-5)
    return post(im,o),(.5,.5,1.0+.02*t)
def s07(t,d):
    h=hold(t); im=BG('bed',1050,560,1.35,2); br=10*math.sin(h*2.4); up=h>1.95
    def f(c):
        c.save(); c.translate(560,860); c.rotate(-66); P1('kisan',0,560+br*.4,.64,h,blink=(not up) or (h>2.7),eyes='big',look=(.5,-.5),brow=.2,mouth='smile' if not up else 'flat',legs=False); c.restore()
        for i in range(11): TW.bundle(720+(i%6)*130+(i//6)*60,980-(i//6)*76+br,(-1)**i*5,1.35)
    im=fig(im,f,K_(t),'day',(1500,300),1100)
    def o(c):
        clock(c,1690,900,120,4,0,.9<t<2.4,t); cow(c,1568,500,.78,h); (bub(c,'Uthna|nahi hai?',1180,300,56,(150,60),k=pop(t,2.1)))
        for i in range(3): u=(t*.6+i*.33)%1; not up and T_('Z',560+90*u+i*20,470-190*u,50+60*u,(255,255,255))
    return post(im,o),(.5,.5,1.0+.02*t)
def s08(t,d):
    h=hold(t); im=ch_wide(BG('gm',sign=('1 BREAD','₹100')),h,'smile'); x=lerp(150,960,t/d); xh=lerp(150,960,h/d); im=shadow(im,[(xh,1012,190)])
    return fig(im,lambda c:P1('raju',xh,1010,.44,h,eyes='dot',look=(.8,0),mouth='smile',walk=h*1.9,hands=((-230,1080),(210,1000)),front=lambda:cash(h,5,1.1)),K_(t),'day',(200,100),1300),(lerp(.44,.52,t/d),.56,1.14)
def s09(t,d):
    h=hold(t); im=BG('gm',1560,640,2.6,7)
    im=fig(im,lambda c:P1('chacha',1056,1000,.80,h,eyes='dot',look=(0,.4),brow=.1,mouth='smile',legs=False,hands=((-420,1080),(420,1080)),tilt=2*math.sin(h*3)),K_(t),'day',(300,100),1300)
    def o(c):
        c.drawRect(R(-10,905,CW+20,300),P((150,84,52))); c.drawRect(R(-10,880,CW+20,56),P((216,140,84))); [c.drawLine(-10,q,CW+10,q,TW.ln(11)) for q in(880,936)]; [c.drawLine(q,940,q,CH,TW.ln(7,(104,56,38))) for q in range(130,CW,330)]
        for i in range(10): k=pop(t,.55+i*.10,.2); k>0 and loaf(250+(i%5)*402,(905 if i>4 else 800),.62*k,(-1)**i*3)
        big(c,'10 BREAD',1056,230,150,YEL,16,pop(t,1.55))
    return post(im,o),(.5,.5,1.0+.02*t)
def s10(t,d):
    h=hold(t); im=ch_wide(BG('gm',sign=('1 BREAD','₹100')),h,'O',-.5); im=shadow(im,[(1180-i*104,856,90) for i in range(12)]); im=fig(im,lambda c:queue(c,h,1180,12,act=False),K_(t),'day',(200,100),1300)
    return post(im,lambda c:big(c,'50 CROREPATI!',900,520,120,YEL,16,pop(t,.75),-3)),(lerp(.72,.40,eio(t/1.5)),.62,1.42)
def shout(kind,line,x,flip,t,h,bgx,key,brow=-.5):
    im=BG('gm',bgx,640,2.0,7)
    def f(c): P1(kind,x,1370-20*abs(math.sin(h*9)),1.0,h,eyes='big',look=(.7 if x<1056 else -.7,0),brow=brow,mouth='open',talk=True,hands=((-210,1080),(330,620)) if x<1056 else ((-330,620),(210,1080)),legs=False,front=lambda:cash(h,6),blink=False)
    im=fig(im,f,key,'day',(300,100),1300); return post(im,lambda c:bub(c,line,1500 if x<1056 else 600,360,118,(-160,90) if x<1056 else (160,90),YEL,pop(t,.05,.2)))
def s11(t,d):
    a,b=A(88)-A(86),A(90)-A(86); h=hold(t)
    if t<a: im=shout('aunty','₹1,000!',640,0,t,h,500,K_(t)+(1,0))
    elif t<b: im=shout('uncle','₹10,000!',1450,1,t-a,h,900,K_(t)+(2,0))
    else: im=shout('boy','₹1 LAKH!',640,0,t-b,h,400,K_(t)+(3,0))
    u=t if t<a else t-a if t<b else t-b; return im,(.5,.5,1.10-.08*eo(u/.25))
def flipper(t,F0,l2a,l2b,plate,L,one=False,d=3.4,inv=False):
    h=hold(t); im=BG(plate,1560,640,2.6,8); u=cl((h-F0)/.34); sc=math.cos(math.pi*u); new=u>=.5; sy=max(.04,abs(sc)); hit=math.exp(-9*max(0,t-F0-.34))*(t>F0+.34)
    an=-24*math.sin(math.pi*cl((h-F0+.35)/.35)); dn=20*math.exp(-7*max(0,h-F0-.34))*math.sin((h-F0-.34)*26) if h>F0+.34 else 0; Y=1010+an+dn
    r=fig(im,lambda c:P1('chacha',1056,Y,.86,h,eyes='dot',look=(-.55 if h<F0-.3 or h>F0+1.1 else 0,.2 if F0-.3<h<F0+.4 else 0),brow=.55 if new else .2,mouth='grin' if new else 'smile',hands=((-625,978),(625,978)),legs=False,tilt=4*math.sin(h*4) if new else 0),K_(t),L,(1056,60),1300)
    def o(c):
        c.drawRect(R(-10,905,CW+20,300),P((150,84,52))); c.drawRect(R(-10,880,CW+20,56),P((216,140,84))); [c.drawLine(-10,q,CW+10,q,TW.ln(11)) for q in(880,936)]; [c.drawLine(q,940,q,CH,TW.ln(7,(104,56,38))) for q in range(130,CW,330)]; y=742+an+dn
        if not one: pboard(c,1056,y,1.,'1 BREAD',l2b if new else l2a,(RED if new else GRNN) if not inv else (GRNN if new else RED),sy,1080,316)
        else:
            c.save(); c.translate(1056,y); c.scale(1.,sy); c.drawRRect(skia.RRect.MakeRectXY(R(-532,-136,1080,316),18,18),P((40,14,24),.35)); TW.box(-540,-158,1080,316,WHT_,12,18); T_('1 BREAD',0,-62,84); ft=TW.F('Bold',142); q='₹1,00,00,00'; A_=ft.measureText(q); b_=ft.measureText('1'); z_=ft.measureText('0'); x=-(A_+z_)/2; c.drawString(q,x,92,ft,P(DK_ if new else RED))
            if new: k=1+.55*math.exp(-6*max(0,h-F0-.3)); c.save(); c.translate(x+A_+b_*.62+30,40); c.scale(k,k); c.drawCircle(0,0,64,P(YEL)); c.drawCircle(0,0,64,TW.ln(8)); c.drawString('1',-b_/2-4,53,ft,P(RED)); c.restore()
            else: c.drawString('0',x+A_,92,ft,P(RED))
            c.restore()
        for q in(-1,1): hx,hy=1056+q*540,y; TW.shp(TW.sm([(hx-38,hy-30),(hx-10,hy-46),(hx+26,hy-42),(hx+42,hy-8),(hx+32,hy+32),(hx-6,hy+44),(hx-36,hy+26)]),(236,170,122),10,-8,-8); [c.drawLine(hx-20,hy-12+i*18,hx+16,hy-12+i*18,TW.ln(6)) for i in(0,1)]
    r=post(r,o)
    if hit>.03: M=np.float32([[1,0,12*hit*math.sin(t*90)],[0,1,16*hit*math.cos(t*80)]]); r=cv2.warpAffine(r,M,(CW,CH),borderMode=cv2.BORDER_REPLICATE)
    return r,(.5,.5,1.02+.04*eio(t/d))
def s12(t,d): return flipper(t,.55,'₹100','₹1 LAKH','gm','day',d=d)
def close_r(t,plate,L,pose,sign=None,src=(1500,480),x=560,y=0,s=1.0,cx=1345,z=1.64):
    h=hold(t); return fig(BG(plate,cx,672,z,6,sign),lambda c:P1('raju',x,CH+120+y,s,h,**pose),K_(t),L,src,900)
def s13(t,d):
    h=hold(t); g=h>1.2; im=close_r(t,'gke','noon',dict(eyes='dot' if h<.9 else 'big',look=(.9,-.05) if h<1.9 else (0,0),brow=.1 if not g else -.9,mouth='grin' if not g else 'sad',hands=((-210,1090),(230,1080)),legs=False,front=lambda:cash(h),tilt=-3-5*spring(h-1.2,1.4,4)),('BREAD','KHATAM'))
    return im,(lerp(.5,.54,eio(t/d)),.52,1.02+.10*eio(t/d))
def s14(t,d):
    im=BG('kit',1400,780,1.9,14); n=int(lerp(2,30,eio((t-.3)/1.1))); b=A(112)-A(109)
    def f(c):
        c.drawRect(R(-10,900,CW+20,320),P((214,146,92))); c.drawLine(-10,900,CW+10,900,TW.ln(11))
        for i in range(n): TW.bundle(250+(i%5)*140+((i//5)%2)*36,880-(i//5)*92,(-1)**i*3,1.35)
        for i in range(10): loaf(1330+(i%4 if i<4 else (i-4)%3 if i<7 else (i-7)%2 if i<9 else 0)*190+(0 if i<4 else 95 if i<7 else 190 if i<9 else 285),(850,735,620,505)[0 if i<4 else 1 if i<7 else 2 if i<9 else 3],.42,(-1)**i*2)
        big(c,'NOTE',560,170,110,(255,255,255),14,pop(t,.1)); big(c,'x 10',560,290,130,(120,240,130),15,pop(t,.9)); big(c,'BREAD',1610,170,110,(255,255,255),14,pop(t,b-.1)); big(c,'wahi 10',1610,290,130,YEL,15,pop(t,b+.5))
    return post(im,f),(.5,.5,1.0+.015*t)
def hand_(c,x,y,s,r,col,sk_=(236,176,126)):
    G(c,x,y,s,r); TW.limb([(-520,60),(-250,40),(-60,0)],150,col,12); TW.shp(TW.sm([(-90,-70),(20,-92),(120,-60),(150,-20),(120,20),(150,60),(60,92),(-70,80)]),sk_,12,-14,-16); [c.drawPath(TW.sm([(40,q),(100,q-4),(130,q+4)],False),TW.ln(8)) for q in(-24,24)]; c.restore()
def s15(t,d):
    im=BG('gn',1500,740,2.4,16); f0=A(119)-A(116); a=A(121)-A(116); b=A(123)-A(116); ph=math.pi*eio((t-f0+.15)/.45)
    def f(c):
        c.drawRect(R(-10,900,CW+20,320),P((196,122,74))); c.drawLine(-10,900,CW+10,900,TW.ln(11))
        if t<a-.1:
            k=math.cos(ph); (bnote(c,1056,500,1.7,-3,sx=max(.05,abs(k))) if ph<math.pi/2 else token(c,1056,500,1.9,ph)); ph>math.pi/2 and big(c,'TOKEN',1056,960,110,YEL,14,pop(t,f0+.3)) if 0 else None
        else:
            u=eio((t-a+.1)/.45); v=eio((t-b+.05)/.5); hx=lerp(200,900,u); token(c,hx+130,500,1.0,0); hand_(c,hx,560,1.0,0,(150,92,58)); bx=lerp(2700,1430,v); c.save(); c.translate(bx,560); c.scale(-1,1); hand_(c,0,0,1.0,0,(70,132,196),(244,190,142)); c.restore(); loaf(bx-60,470,.95,-6)
            big(c,'Token do',620,230,96,(255,255,255),13,pop(t,a+.1)); big(c,'Bread lo',1500,230,96,YEL,13,pop(t,b+.2))
    return post(im,f),(.5,.5,1.0+.015*t)
def s16(t,d):
    h=hold(t); bt=h>.55; no=h>1.05; im=BG('gn',700,620,1.9,8)
    def f(c): P1('raju',1056,1330+(16*math.sin(h*40) if .55<h<.95 else 0),1.0,h,eyes='dot' if not bt else 'big',look=(0,.3) if not no else (0,0),brow=.2 if not bt else -.8,mouth='open' if not bt else 'sad' if no else 'grin',hands=((-120,lerp(1000,760,eo(h/.45))),(120,lerp(1000,760,eo(h/.45)))) if not no else ((-300,980),(300,960)),legs=False,blink=.55<h<.95,tilt=-6*no)
    im=fig(im,f,K_(t),'noon',(300,100),1200)
    def o(c): y=lerp(980,715,eo(t/.45)) if not no else 745; token(c,1056+(330 if no else 0),y+(60 if no else 0),.86,.35 if no else 0); .55<t<1.1 and big(c,'KATTT!',1580,380,150,(255,255,255),16,pop(t,.56,.15),8)
    return post(im,o),(.5,.5,1.02+.04*t)
def s17(t,d):
    h=hold(t); on=h>1.3; im=BG('gn',560,600,1.8,8)
    def f(c): P1('raju',640,1400-26*math.exp(-6*max(0,h-1.35))*on,1.0,h,eyes='dot' if not on else 'big',look=(.2,-.9) if not on else (.6,-.2),brow=.5 if not on else -.2,mouth='flat' if not on else 'grin',hands=((-260,1090),(150,740)) if not on else ((-260,1090),(320,560)),legs=False,tilt=5*math.sin(h*2) if not on else -3)
    im=fig(im,f,K_(t),'noon',(1000,0),1200); b=A(140)-A(132)
    def o(c):
        bulb(c,640,205,.95,pop(t,1.3,.2) if t>1.3 else 0) if t>1.25 else None
        for i,(n_,s_) in enumerate((('1','THELA'),('2','BADA NOTE'),('3','KAL LUNGA'))):
            k=pop(t,b-.1+i*.26)
            if k>0: c.save(); c.translate(1500,330+i*250); c.scale(k,k); c.rotate((-2,1.5,-1)[i]); TW.box(-420,-96,840,192,WHT_,12,20); c.drawCircle(-300,0,70,P((RED,GRNN,(40,80,168))[i])); c.drawCircle(-300,0,70,TW.ln(10)); T_(n_,-300,34,100,(255,255,255)); T_(s_,90,28,84,DK_,570); c.restore()
    return post(im,o),(.5,.5,1.0+.015*t)
def s18(t,d):
    h=hold(t); xh=lerp(-120,820,h/d); im=ch_wide(BG('gn'),h,'O',-.4,'noon'); im=shadow(im,[(xh,1012,190),(xh+330,1010,420)])
    def f(c): P1('raju',xh,1010,.46,h,eyes='big',look=(.8,0),brow=.3,mouth='grin',walk=h*2.1,hands=((105,915),(280,965)),tilt=6,sweat=True,blink=False); thela(c,xh+300,1010,.88,True,0,h*8)
    return fig(im,f,K_(t),'noon',(1000,-200),1600),(lerp(.36,.46,t/d),.60,1.20)
def s19(t,d):
    h=hold(t); b=A(159)-A(152)-.1; ga=t>b; im=ch_wide(BG('gke'),h,'smile',.2,'noon') if 0 else BG('gke')
    if not ga:
        th=h>1.0; tx=lerp(-160,330,eo((h-1.0)/.7)); rx=lerp(960,1330,cl(h/1.1)); im=shadow(im,[(760,1010,420)]+([(tx,1012,190)] if th else []))
        def f(c):
            if h<1.2: P1('raju',rx,1000,.46,h,eyes='dot',look=(.8,0),mouth='smile',walk=h*1.8)
            thela(c,760,1010,.88)
            if th: P1('thief',tx,1010,.46,h,eyes='big',look=(.9,0),brow=.5,mouth='grin',walk=h*2.2 if h<1.7 else None,tilt=5,hands=((-150,900),(150,900)))
    else:
        q=h-b; rx=lerp(1500,1180,eo(q/.45)); g=q>.55; im=shadow(im,[(rx,1012,190)])
        def f(c):
            for i in range(15): j=i if i<7 else i-7 if i<12 else i-12; r_=0 if i<7 else 1 if i<12 else 2; TW.bundle(430+j*104+r_*100,990-r_*62,(-1)**i*7,1.05)
            P1('raju',rx,1010,.50,h,eyes='dot' if not g else 'big',look=(-.9,.2),brow=0 if not g else -.9,mouth='smile' if not g else 'O',hands=((-250,1080),(250,1080)) if q<1.5 else ((-190,700),(190,700)),walk=h*2 if q<.45 else None,sweat=g,blink=False)
    im=fig(im,f,K_(t),'noon',(1000,-200),1600)
    if ga: im=post(im,lambda c:big(c,'THELA GAYAB!',760,520,130,YEL,16,pop(t,A(164)-A(152)),-3))
    return im,(.40,.62,1.24) if not ga else (.42,.62,1.26+.03*(t-b))
def s20(t,d):
    h=hold(t); b=A(169)-A(167); im=BG('berlin'); x=lerp(260,1500,cl((h-.2)/3.6)**1.2); im=shadow(im,[(x,1032,190),(x+330,1030,420)])
    def f(c): (P1('ger',-60+lerp(0,300,eo((h-1.3)/.6)),960,.42,h,eyes='big',look=(.9,0),brow=-.8,mouth='O',hands=((-300,600),(300,600)),sweat=True,blink=False) if h>1.3 else None); P1('thief',x,1030,.48,h,eyes='big',look=(.8 if int(h*1.2)%2 else -.8,0),brow=.5,mouth='grin',walk=h*2.7,hands=((105,915),(280,965)),tilt=7,blink=False); thela(c,x+300,1030,.88,False,-3,h*14)
    return fig(im,f,K_(t),'dusk',(1050,700),1300),(lerp(.44,.60,eio(t/d)),.62,1.22)
def s21(t,d):
    b=A(189)-A(180); h=hold(t)
    if t<b:
        n=min(11,int(max(0,t-.2)/.10)+1); v=2*10**n; q=f'{v:,}'
        def o(c): c.drawRect(R(0,0,CW,CH),P((30,16,44),.30)); loaf(1056,330,1.7,-4); pboard(c,1056,790,1.0,'1 BREAD (1923)',q+' MARK' if n<11 else '200 ARAB MARK',RED,1.,1560,360,-1)
        im=post(BG('berlin',1000,720,2.2,8),o); return im,(.5,.5,1.0+.02*t)
    im=fig(BG('berlin',1000,720,2.0,8),lambda c:P1('thief',760,1350,1.0,h,eyes='big',look=(.8,0) if t-b<1.2 else (0,0),brow=.6,mouth='grin',hands=((-260,1090),(330,760)),legs=False,tilt=3*math.sin(h*5),blink=(t-b)>1.9 and (t-b)<2.05),K_(t),'dusk',(1500,500),1200)
    im=post(im,lambda c:thela(c,1650,1060,1.30,False,-4+2*math.sin(t*5))); return im,(.5,.5,1.02+.03*(t-b))
def s22(t,d):
    h=hold(t); b=A(201)-A(197)-.05; im=BG('bank')
    onq(im:=im.copy(),lay('bank'),'s',900,205,(('BANK',150,156,(96,8,20),'Bold'),)); sh_=h>b
    cl_=fig(im,lambda c:P1('clerk',1075,985,.40,h,eyes='big' if sh_ else 'dot',look=(-.7,.1),brow=-.3 if sh_ else 0,mouth='O' if sh_ else 'flat',legs=False),K_(t)+(1,0),'room',(1056,0),1200,0); im[:790,880:1280]=cl_[:790,880:1280]; im=shadow(im,[(640,1080,240)])
    im=fig(im,lambda c:P1('raju',640,1080-16*abs(math.sin(h*7))*sh_,.62,h,eyes='dot' if not sh_ else 'big',look=(.8,-.1),brow=.3,mouth='smile' if not sh_ else 'open',talk=sh_,hands=((-240,1080),(330,620) if sh_ else (240,1080)),blink=False if sh_ else None),K_(t)+(2,0),'room',(1056,0),1300)
    return post(im,lambda c:bub(c,'Sabse BADA|note do!',900,250,80,(-150,80),YEL,pop(t,b,.2)) if t>b else None),(lerp(.46,.42,t/d),lerp(.50,.54,t/d),1.12)
def s23(t,d):
    h=hold(t); a=A(211)-A(205)-.1; n=int(cl((t-a)/1.0)*14); w=lerp(900,1880,eio((t-a)/1.1)); im=BG('bank',1056,560,1.5,8); y=lerp(1500,745,back(cl(t/.5)))
    def f(c): P1('raju',1056,1100+20*math.sin(h*3),.80,h,eyes='rupee' if t>a+1.0 else 'big',look=(0,.5),brow=-.3,mouth='grin' if t>a+1. else 'O',hands=((-300,1100),(300,1100)),legs=False,blink=False)
    im=fig(im,f,K_(t),'room',(1056,0),1200)
    def o(c):
        c.save(); c.translate(1056,y+90); c.rotate(-1.5+math.sin(t*2)); TW.box(-w/2,-175,w,350,(168,196,226),13,14); c.drawRRect(skia.RRect.MakeRectXY(R(-w/2+24,-151,w-48,302),10,10),TW.ln(6,(60,90,140))); T_('ZIMBABWE',0,-94,54,(50,70,120)); s=str(10**n); s=' '.join([s[max(0,i-3):i] for i in range(len(s),0,-3)][::-1]); T_(s,0,46,158,(30,44,90),w-130); T_('DOLLARS',0,126,62,(50,70,120)); c.restore(); big(c,'100 LAKH CRORE!',1056,1000,120,YEL,15,pop(t,A(214)-A(205),.25)) if 0 else None
        k=pop(t,A(214)-A(205)); big(c,'100 lakh crore dollar',1056,1035,92,YEL,14,k) if 0 else None
    return post(im,o),(.5,.48,1.0+.02*t)
def s24(t,d):
    h=hold(t); b=A(228)-A(219); u=eio((t-.7)/.7); im=BG('bank',1080,560,1.9,5)
    im=fig(im,lambda c:P1('clerk',1056,1200,.88,h,eyes='dot',look=(0,.4),brow=0 if t<b else .2,mouth='flat' if t<b else 'smile',hands=((-420,1010),(420,1010)),legs=False,sweat=False),K_(t),'room',(1056,0),1200)
    def o(c):
        c.drawRect(R(-10,960,CW+20,300),P((150,84,52))); c.drawRect(R(-10,930,CW+20,60),P((216,140,84))); [c.drawLine(-10,q,CW+10,q,TW.ln(11)) for q in(930,990)]
        if t<b+.1: k=1-cl((t-b+.35)/.4); bnote(c,lerp(300,1056,u),lerp(760,800,u),1.45*max(.02,k),-3,'100 LAKH CR',(168,196,226),620,250,z=78)
        for i,(v,x) in enumerate((('₹10',860),('₹10',1060),('₹5',1260))):
            q=t-(b+.35+i*.28)
            if q>0: y=905-560*max(0,(.30-q)/.30)**1.4-60*abs(math.sin(min(1,(q-.30)/.35)*math.pi))*(.30<q<.65); token(c,x,y-70,.62,0,v)
        big(c,'₹25',1630,560,230,YEL,20,pop(t,A(232)-A(219)))
    return post(im,o),(.5,.5,1.0+.02*t)
def s25(t,d):
    h=hold(t); b=A(238)-A(234)-.1; g=t>b; im=BG('gn',560,600,1.8,8)
    im=fig(im,lambda c:P1('raju',1056,1330,1.0,h,eyes='dot' if not g else 'big',look=(0,.1) if not g else ((.6,.35) if h<b+1.0 else (0,0)),brow=0 if not g else -.5,mouth='flat',hands=((-330,900),(330,900)),legs=False,blink=(b+1.1<h<b+1.25)),K_(t),'noon',(300,100),1200)
    def o(c): bnote(c,440,650,1.12*pop(t,.1),-6,'100 LAKH CR',(168,196,226),620,250,z=78); vada(c,1640,640,1.7*pop(t,b))
    return post(im,o),(.5,.5,1.0+.03*t)
def s26(t,d):
    h=hold(t); b=A(247)-A(241); im=close_r(t,'gd','dusk',dict(eyes='dot',look=(.9,-.1) if h<b else (-.5,-.2),brow=.3 if h<b else 0,mouth='flat' if h<b-.2 else 'open',talk=h>1.1,hands=((-230,1090),(230,1080)) if h<b else ((-230,1090),(360,700+30*math.sin(h*12))),legs=False,tilt=0 if h<b else 5),('1 BREAD','₹5 LAKH'))
    return post(im,lambda c:bub(c,'Kal le lunga.',1330,420,92,(-190,110),(255,255,255),pop(t,b,.22))),(.5,.5,1.0+.02*t)
def s27(t,d):
    h=hold(t); im=BG('gd',1560,640,2.6,9)
    im=fig(im,lambda c:P1('chacha',1056,1330,1.12,h,eyes='dot',look=(0,0),brow=.75,mouth='smile' if h<.9 else 'grin',legs=False,hands=((-90+20*math.sin(h*8),1000),(90-20*math.sin(h*8),1000)),tilt=-4+2*math.sin(h*3)),K_(t),'dusk',(1056,0),1300)
    return post(im,lambda c:big(c,'SABSE MEHNGI GALTI',1056,1020,0.01)) if 0 else im,(.5,.42,1.0+.16*eio(t/d))
def s28(t,d):
    b=A(259)-A(255); v=t-b; hrs=max(0,v)*13; k=int(hrs//15); im=BG('buda',1000,560,1.35,3)
    im=ambient_day(im,hrs) if 0 else im
    def o(c):
        c.drawRect(R(0,0,CW,CH),P((30,16,44),.25)); clock(c,560,540,300,7+hrs,(hrs%1)*60); pr_=10*2**min(k,2); q=(v-k*15/13) if v>0 else 9; kk=1+.35*math.exp(-7*q) if k>0 else 1
        G(c,1430,560,kk,-3); TW.shp(TW.poly((-430,0),(-330,-170),(430,-170),(430,170),(-330,170)),YEL,14); c.drawCircle(-318,0,30,P((60,40,50))); T_('DAAM',40,-78,66,(90,40,30)); T_(f'{pr_}',60,122,230,RED); c.restore(); big(c,'har 15 ghante',560,980,96,(255,255,255),13,pop(t,A(260)-A(255))); big(c,'DOUBLE!',1430,980,130,YEL,15,pop(t,A(264)-A(255)))
    return post(im,o),(.5,.5,1.0+.012*t)
def s29(t,d):
    b=A(273)-A(267); u=eio((t-b-.05)/.7); im=cv2.addWeighted(BG('kit',1150,560,1.35,9),1-u,(BG('bedn',1430,560,1.5,9)),u,0)
    def o(c):
        c.drawRect(R(-10,900,CW+20,320),P(mix((214,146,92),(96,70,110),u))); c.drawLine(-10,900,CW+10,900,TW.ln(11)); sy=lerp(260,1000,u); u<.9 and (c.drawCircle(520,sy,120,P((255,206,70))),c.drawCircle(520,sy,120,TW.ln(12))); my=lerp(1000,270,u)
        if u>.1: c.save(); p=skia.Op(skia.Path().addCircle(520,my,120),skia.Path().addCircle(580,my-34,104),skia.PathOp.kDifference_PathOp); c.drawPath(p,P((250,240,206))); c.drawPath(p,TW.ln(11)); c.restore()
        c.drawRect(R(-10,900,CW+20,320),P(mix((214,146,92),(96,70,110),u))); c.drawLine(-10,900,CW+10,900,TW.ln(11)); steam(c,1056,640,2.,t); cup(c,1056,770,1.55); new=t>A(277)-A(267)-.1; k=1+.4*math.exp(-7*(t-(A(277)-A(267)-.1))) if new else pop(t,.9)
        G(c,1620,470,k,5); TW.shp(TW.poly((-260,0),(-180,-120),(260,-120),(260,120),(-180,120)),YEL,12); T_('₹20' if new else '₹10',40,52,160,RED); c.restore()
    return post(im,o),(.5,.5,1.0+.015*t)
def s30(t,d):
    b=A(285)-A(279); L=[10,30,90,280,850,2600,7800,20000]; dy=min(7,int(max(0,t-.35)/((b-.35)/7))) if t<b else 7; im=BG('kit',1150,560,1.35,9)
    def o(c):
        c.drawRect(R(-10,900,CW+20,320),P((214,146,92))); c.drawLine(-10,900,CW+10,900,TW.ln(11)); s_=lerp(1.5,.75,eio(t/b)); steam(c,520,860-150*s_,1.2*s_,t); cup(c,520,900-130*s_,s_); q=(t-.35)%((b-.35)/7) if t<b else t-b; k=lerp(.8,1.75,dy/7)*(1+.18*math.exp(-9*q)); j=10*math.exp(-6*q)*math.sin(t*80) if t>b else 0
        G(c,1290+j,520,k,-3); TW.shp(TW.poly((-360,0),(-280,-130),(360,-130),(360,130),(-280,130)),YEL,12); T_('₹'+lac(L[dy])+('+' if dy==7 else ''),40,54,170,RED,560); c.restore(); T_(f'DIN {dy}' if dy else 'DIN 0',1290,170,100,(255,255,255)) if 0 else big(c,f'DIN {dy}',520,250,110,(255,255,255),14)
    return post(im,o),(.5,.5,1.0+.012*t)
def s31(t,d):
    u=t/d; h=hold(t); im=BG('gkn',sign=('1 BREAD','₹90 LAKH')); im=ch_wide(im,h,'smile',.2,'night'); x=lerp(230,1010,h/d); im=shadow(im,[(x,962,170)],.5)
    return fig(im,lambda c:P1('raju',x,960,.42,h,eyes='big',look=(.9,0),brow=-.4,mouth='open',hands=((-190,1040),(210,1030)),walk=h*2.6,front=lambda:cash(h,9,1.2),blink=False,sweat=True,tilt=6),K_(t),'night',(1450,640),900),(lerp(.36,.56,eio(u)),.58,lerp(1.12,1.24,u))
def s32(t,d):
    h=hold(t); e=spring(h-.02,1.5,4.2); x=lerp(-420,560,min(1.08,e)); g=h>.5
    return fig(BG('gkn',1345,672,1.64,6,('1 BREAD','₹90 LAKH')),lambda c:P1('raju',x,CH+120,1.0,h,eyes='big' if not g else 'dot',look=(.85,-.1) if h<1.2 else (0,0),brow=.12 if g else -.2,mouth='grin' if g else 'open',hands=((-210,1090),(230,1080)),legs=False,front=lambda:cash(h),tilt=-3+2*math.sin(h*5)),K_(t),'night',(1500,520),900),(.5,.5,1.03+.02*t)
def s33(t,d): return flipper(t,A(304)-A(302)-.12,'','','gkn',((.70,.60,.78),(.95,.66,.34)),True,d)
def s34(t,d):
    h=hold(t); a=h>.35; b=h>.7; fa=h-1.0; s=spring(h-.7,1.3,4); dim=1-.30*eio((t-.7)/1.2); lk=(.9,-.05) if h<.8 else (.1,.75) if h<1.6 else (0,0); hd=((-210,1090),(230,1080)) if fa<.15 else ((-268,1130),(268,1130))
    im=fig(BG('gkn',1345,672,1.64,6,('1 BREAD','₹1,00,00,001')),lambda c:P1('raju',560,CH+120+58*s*b,1.0,h,eyes='big' if a else 'dot',look=lk,brow=.12 if not a else -.35 if not b else -1.0,mouth='grin' if not a else 'flat' if not b else 'sad',hands=hd,legs=False,front=lambda:cash(h,fall=fa if fa>0 else None),tilt=-3-7*s*b,blink=(1.45<h<1.6),sweat=b and h<1.7,bob=.6),K_(t),'night',(1500,520),900,fl=dim).copy()
    if t>1.2: v=t-1.2; put(im,art('note',150,84),1180-120*math.sin(v*2.3),-60+430*v,28*math.sin(v*2.3+.6),1.3)
    return im,(lerp(.5,.47,eio(t/d)),.51,1.03+.10*eio(t/d))
def alm_money(c,t,k=1.,x=1530,y=560):
    G(c,x,y,.62*k); [TW.bundle((-70 if i%2 else 70),-24-(i//2)*58,(-1)**i*3,1.0) for i in range(6)]; c.restore()
def s35(t,d):
    h=hold(t); b=A(325)-A(319); im=BG('alm'); im=shadow(im,[(960,1070,230),(520,1080,230)])
    def f(c): alm_money(c,h); P1('raju',500,1080,.58,h,eyes='dot',look=(.8,0),brow=-.7,mouth='sad' if h<b+1 else 'flat',hands=((-60,1020),(60,1030))); P1('aunty',930,1070,.60,h,eyes='dot',look=(.4,0) if h<b else (-.7,0),brow=0,mouth='smile',talk=h>b,hands=((-240,1080),(330,700)))
    return fig(im,f,K_(t),'lamp',(960,60),1300),(lerp(.44,.52,eio(t/d)),.54,1.10+.06*eio(t/d))
def s36(t,d):
    h=hold(t); im=BG('alm',1540,560,1.9,5)
    im=fig(im,lambda c:(P1('aunty',620,1340,.98,h,eyes='dot',look=(0,0),brow=-.15,mouth='smile',hands=((-240,1090),(330,760)),legs=False),G(c,1500,700,1.5),[TW.bundle((-70 if i%2 else 70),-24-(i//2)*58,(-1)**i*3,1.0) for i in range(6)],c.restore()),K_(t),'lamp',(900,0),1300)
    return im,(.5,.5,1.0+.05*t)
def s37(t,d):
    b=A(343)-A(340); e=A(346)-A(340); u=eio((t-e-.2)/3.0); h=hold(t); im=BG('alm',1440,580,1.8,4)
    def o(c):
        s_=1-.24*u; G(c,1090,780,1.8*s_); [TW.bundle((-70 if i%2 else 70),-24-(i//2)*58,(-1)**i*3,1.0) for i in range(6)]; c.restore()
        if u>0:
            for i in range(20): q=(t*.8+i*.137)%1; c.drawCircle(1130+(i%9-4)*46+40*math.sin(t*2+i),560-420*q,(17-11*q),P((150,240,140),.85*(1-q)))
        k=pop(t,.15,.22); 
        if k>0:
            G(c,480,560,1.25*k); q=TW.ln(44); c.drawPath(TW.sm([(-70,-40),(-72,-130),(0,-190),(72,-130),(70,-40)],False),TW.ln(58)); c.drawPath(TW.sm([(-70,-40),(-72,-130),(0,-190),(72,-130),(70,-40)],False),skia.Paint(AntiAlias=True,Color=skia.Color(190,198,210),Style=skia.Paint.kStroke_Style,StrokeWidth=36,StrokeCap=skia.Paint.kRound_Cap)); TW.box(-130,-60,260,210,(244,186,60),13,26); c.drawCircle(0,24,26,P(DK_)); c.drawRect(R(-10,30,20,56),P(DK_)); c.restore()
        if t>b: big(c,'Chor? Nahi aaya.',480,880,70,(255,255,255),11,pop(t,b))
        v=10000-580*u; pboard(c,1700,330,1.,'TAAKAT','₹'+lac(round(v/10)*10),GRNN if u<.03 else RED,1.,620,300,2)
        big(c,'-₹600',1700,690,150,(255,110,90),17,pop(t,A(351)-A(340)))
    return post(im,o),(.5,.5,1.0+.012*t)
def s38(t,d):
    h=hold(t); b=A(364)-A(358); im=BG('alm',1100,560,1.35,3); x=lerp(2300,1250,eo(h/.7)) if h<b else lerp(1250,820,eio((h-b)/1.0)); y=600+26*math.sin(h*2.6)
    def dr(c):
        TW.box(560,250,130,800,(118,76,54),12) if 0 else None; ghost(c,x,y,1.55,h,h>b+1.0)
        if h>.8: q=(h-.8); TW.bundle(x-330+40*math.sin(h*4),y+200-20*q,-8,1.3)
    im=fig(im,dr,K_(t),'lamp',(900,0),1300)
    def o(c):
        big(c,'MEHNGAI',1056,220,170,YEL,18,pop(t,A(363)-A(358)-.05),-3)
        if t>b: G(c,420,760,1.35*pop(t,b)); c.drawPath(TW.sm([(-70,-40),(-72,-130),(0,-190),(72,-130),(70,-40)],False),TW.ln(58)); c.drawPath(TW.sm([(-70,-40),(-72,-130),(0,-190),(72,-130),(70,-40)],False),skia.Paint(AntiAlias=True,Color=skia.Color(190,198,210),Style=skia.Paint.kStroke_Style,StrokeWidth=36)); TW.box(-130,-60,260,210,(244,186,60),13,26); c.drawCircle(0,24,26,P(DK_)); c.drawRect(R(-10,30,20,56),P(DK_)); c.restore()
    return post(im,o),(.5,.5,1.0+.015*t)
def s39(t,d):
    b=A(376)-A(370); e=A(380)-A(370); h=hold(t)
    if t<b:
        im=mach(h*.5,calm=True); n=int(max(0,t-.6)/.32)
        def o(c):
            [bnote(c,340+(i%3)*30,1010-i*46,.62,(-1)**i*2) for i in range(min(8,n))]; u=((t-.6)%.32)/.32 if t>.6 else 0; n<8 and t>.6 and bnote(c,lerp(900,360,u),lerp(700,600,u),.62,-10*u); pboard(c,1056,190,1.,'RBI KI GINTI',str(min(8,n)) if 1 else '',GRNN,1.,620,250); 
        return post(im,o),(.5,.5,1.0+.01*t)
    im=BG('bank',1056,560,1.5,9); q=t-b
    def o(c):
        c.drawRect(R(-10,960,CW+20,300),P((196,122,74))); c.drawLine(-10,960,CW+10,960,TW.ln(11))
        if t<e:
            if q<A(378)-A(376): r=eo((q-.3)/.4)*26; [ (c.save(),c.clipPath(TW.poly(*(((0,0),(1040,0),(1010,400),(1080,700),(1030,1188),(0,1188)) if s_<0 else ((1040,0),(2112,0),(2112,1188),(1030,1188),(1080,700),(1010,400)))) if 0 else R(0,0,1056,CH) if s_<0 else R(1056,0,1056,CH)) if 0 else None) for s_ in(-1,1)]
            tear=eo((q-.35)/.4); new=q>A(378)-A(376)-.05
            if not new:
                for s_ in(-1,1): c.save(); c.translate(s_*110*tear,30*tear); c.rotate(s_*7*tear,1056,560); c.clipRect(R(0,0,1056,CH) if s_<0 else R(1056,0,1056,CH)); bnote(c,1056,540,1.7,-3,'₹500',(196,204,160)); c.restore()
            else: k=pop(q,A(378)-A(376)-.05); rays(c,1056,540,t); bnote(c,1056,540,1.7*k,3); big(c,'NAYA',1056,900,110,YEL,14,k)
        else:
            q2=t-e; n=1 if q2>A(383)-A(380)-.1 else 0; [loaf(380+(i%4)*210+(i//4)*100,900-(i//4)*120,.46,(-1)**i*2) for i in range(5)]; q2>.35 and [loaf(590+i*210,780,.46*pop(q2,.35+i*.12),3) for i in range(1,3)]
            [TW.bundle(1480+(i%2)*170,920-(i//2)*96,(-1)**i*3,1.5) for i in range(4)]; n and TW.bundle(1560,728,-3,1.5*pop(q2,A(383)-A(380)-.1)); big(c,'+2 bread',640,330,110,(255,255,255),14,pop(q2,.4)); big(c,'+ thode note',1560,330,100,(140,240,140),14,pop(q2,A(383)-A(380)-.1))
    return post(im,o),(.5,.5,1.0+.012*q)
def s40(t,d):
    h=hold(t); im=ch_wide(BG('gr'),h,'O' if h>1.8 else 'smile',-.3,'rise'); x=lerp(160,900,cl(h/2.4)); im=shadow(im,[(x,1012,190)],.3); im=fig(im,lambda c:P1('raju',x,1010,.46,h,eyes='dot',look=(.8,-.1),brow=.1,mouth='smile',walk=h*1.7 if h<2.4 else None),K_(t),'rise',(700,420),1300)
    return im,(lerp(.42,.50,eio(t/d)),.54,1.10+.05*t/d)
def s41(t,d):
    h=hold(t); b=A(404)-A(395); a=A(398)-A(395)
    if t<b+.9:
        im=close_r(t,'gr','rise',dict(eyes='dot',look=(.8,-.05),brow=-.1 if h<b else .3,mouth='smile',talk=h>b,hands=((-300,1040),(300,1040)) if h<a else ((-300,900),(300,900)) if h<b-.3 else ((-230,1090),(360,760)),legs=False,tilt=2*math.sin(h*2)),None,(700,200))
        def o(c):
            if a<t<b-.2: bnote(c,1330,620,1.1*pop(t,a),-5); k=pop(t,a+.45); k>0 and [c.drawLine(1100,400,1100+460*k,400+440*k,TW.ln(44,(210,30,40))),c.drawLine(1560,400,1560-460*k,400+440*k,TW.ln(44,(210,30,40)))]
            t>b-.05 and bub(c,'Chacha, aata|kahan hai?',1390,380,96,(-230,110),(255,255,255),pop(t,b-.05,.22))
        return post(im,o),(.5,.5,1.0+.015*t)
    q=h-b-.9; im=fig(BG('gr',1560,640,2.6,8),lambda c:P1('chacha',1056,1330,1.08,h,eyes='big' if q<.9 else 'dot',look=(-.6,0) if q<.9 else (0,0),brow=-.6 if q<.9 else 0,mouth='O' if q<.55 else 'smile',legs=False,blink=False),K_(t),'rise',(700,100),1300); return im,(.5,.45,1.05+.05*q)
def s42(t,d):
    h=hold(t); b=A(412)-A(408); im=BG('bak').copy(); n=int(cl((t-.3)/(A(415)-A(408)+.2))*20+.01)
    def dr(c):
        for i,(k,x) in enumerate((('chacha',560),('rajuc',1130))): p=math.sin(h*9+i*3); P1(k,x,985,.60,h,eyes='dot',look=(0,.8) if (int(h*1.4)+i)%2 else ((.8,0) if i==0 else (-.8,0)),brow=0,mouth='smile' if i==0 else 'grin',hands=((-120+40*p,1060),(120+40*p,1060-20*abs(p))),legs=False,tilt=3*p,bob=1.5)
    im2=fig(im,dr,K_(t),'fire',(1600,700),1300); im2[845:]=im[845:]; im=im2
    def o(c):
        for i in(0,1): p=math.sin(h*9+i*3); x=(560,1130)[i]; TW.shp(TW.sm([(x-120-20*p,850),(x-90,800+14*p),(x+20*p,786-14*p),(x+96,806),(x+126-20*p,850),(x,870)]),(250,226,180),11,-12,-14)
        for i in range(n): r_=i//10; loaf(380+(i%10)*148 if 0 else 330+(i%10)*160,(1002 if r_==0 else 922),.33,(-1)**i*3)
        G(c,1056,175,1+.06*math.sin(t*20)*(n<20)); big(c,f'{n} BREAD',0,40,150,YEL if n>10 else (255,255,255),16); c.restore()
        r=np.random.default_rng(3); [c.drawCircle(300+r.uniform(0,1200)+20*math.sin(t+i),760-((t*60*r.uniform(.5,1)+r.uniform(0,300))%360),r.uniform(3,8),P((255,250,236),.5)) for i in range(26)]
    return post(im,o),(.5,.52,1.0+.02*t)
def s43(t,d):
    a=A(419)-A(417)-.05; b=A(424)-A(417)-.05; h=hold(t)
    if t<a:
        im=ch_wide(BG('gm',sign=('1 BREAD','₹1 CRORE')),h,'smile',0); im=shadow(im,[(1180-i*150,1000,130) for i in range(3)]); return fig(im,lambda c:queue(c,h,1180,3,1000,.36,250,None,0,False) if 0 else [P1(k,1180-i*230,1000,.36,h+i,eyes='dot',look=(.8,0),mouth='smile') for i,k in reversed(list(enumerate(('girl','kisan','uncle'))))],K_(t),'day',(200,100),1300),(.58,.60,1.28)
    if t<b: q=t-a; im,_=flipper(q,.55,'₹1 CRORE','₹100','gm','day',d=2.,inv=True); return im,(.5,.5,1.05)
    q=h-(b); im=fig(BG('bak',500,520,1.6,7),lambda c:P1('rajuc',1056,1330,1.0,h,eyes='dot',look=(0,.2) if q<.7 else (0,0),brow=0,mouth='open' if q<.45 else 'smile',talk=.45<q<1.7,hands=((-110,900 if q<.5 else 860),(120,900 if q<.5 else 860)),legs=False,blink=q>1.0 or None,tilt=3*math.sin(h*4)),K_(t),'fire',(1700,500),1300)
    def o(c): loaf(1056,790 if q<.45 else 830,.85*(1 if q<.45 else .72),-8); q>.45 and [c.drawCircle(1056+120*math.sin(i*2.1)*(t-b),830+300*(((t-b)*1.3+i*.17)%1),7,P((214,150,80))) for i in range(8)]
    return post(im,o),(.5,.5,1.0+.05*(t-b))
def s44(t,d):
    b=A(436)-A(429)-.1; im=BG('gr',sign=('1 BREAD','₹100')).copy(); k=eio((t-b+1.4)/2.2)
    def o(c):
        H_=(2,3,5,7,9)
        for j,x in enumerate((330,620,910,1200,1490)):
            for i in range(H_[j]):
                q=pop(t,.25+(i+j)*.13+(b*.25),.2); q>0 and loaf(x+90,990-i*88,.52*q,(-1)**i*3)
        if t>b-.2: q=eo((t-b+.2)/.6); pt=[(330,720),(700,640),(1000,470),(1290,330),(1290+470*q,330-190*q)]; c.drawPath(TW.sm(pt[:4]+[pt[4]],False),TW.ln(52)); c.drawPath(TW.sm(pt[:4]+[pt[4]],False),TW.ln(32,(90,210,110))); x,y=pt[4]; c.save(); c.translate(x,y); c.rotate(-24); TW.shp(TW.poly((-30,-66),(90,0),(-30,66)),(90,210,110),11); c.restore()
        big(c,'AMEER DESH',560,300,140,YEL,16,pop(t,A(433)-A(429)-.1),-3)
    return post(im,o),(.5,.5,1.0+.02*t)
def s45(t,d):
    h=hold(t); b=A(449)-A(440); e=A(455)-A(440); im=BG('gm',700,600,1.8,8)
    im=fig(im,lambda c:P1('raju',1056,1330,1.0,h,eyes='dot' if h>.8 else 'big',look=(0,0),brow=.2 if h<b else -.2,mouth='open',talk=h<e+1,hands=((-260,1090),(150,1000+16*math.sin(h*5))) if h<1.0 else ((-330,820),(330,820)),legs=False,tilt=4*math.sin(h*1.7)),K_(t),'day',(300,100),1200)
    def o(c):
        1.0<t<b+.2 and phone(c,1600,560,1.3,7,pop(t,1.0)); 
        for i,(s_,col,x,w0) in enumerate((('HAAN',(60,170,90),420,455),('NAA',(210,50,50),1690,457))):
            k=pop(t,A(w0)-A(440)-.05)
            if k>0: k*=1+.05*math.sin(t*8+i*3); G(c,x,560,k,(-6,6)[i]); TW.box(-260,-130,520,260,col,14,36); T_(s_,0,52,150,(255,255,255)); c.restore()
    return post(im,o),(.5,.5,1.0+.01*t)
def s46(t,d):
    h=hold(t); b=A(461)-A(458)-.1; e=A(468)-A(458)-.1
    if t<b: im=ch_wide(BG('gr',sign=('1 BREAD','₹100')),h,'grin',0,'rise',look=(-.8,0)); x=lerp(560,1010,h/b); im=shadow(im,[(x,1012,190)],.3); return fig(im,lambda c:P1('rajuc',x,1010,.48,h,eyes='dot',look=(.8,0),mouth='grin',walk=h*2.0,hands=((-250,1050),(300,620))),K_(t),'rise',(700,420),1300),(.48,.56,1.16)
    q=h-b; bt=h>e
    im=fig(BG('bak',760,560,1.35,6),lambda c:P1('rajuc',1056,1330,1.0,h,eyes='dot',look=(-.8,.2) if not bt else (0,0),brow=-.2 if not bt else 0,mouth='flat' if not bt else 'smile' if h>e+.9 else 'open',talk=bt and h<e+1.6,hands=((-330,820),(330,820)) if not bt else ((-330,900),(130,860)) if h<e+1.7 else ((-60,1040+10*math.sin(h*5)),(60,1050+10*math.sin(h*5))),legs=False,tilt=0 if not bt else 3*math.sin(h*2.4),blink=(h>e+1.0 and h<e+2.2) or None),K_(t),'fire',(1700,500),1300)
    def o(c):
        if not bt: bnote(c,480,650,1.25*pop(t,b+.05),-6,'₹1 CRORE'); k=pop(t,A(466)-A(458)); k>0 and [c.drawLine(300,470,300+360*k,470+360*k,TW.ln(42,(210,30,40))),c.drawLine(660,470,660-360*k,470+360*k,TW.ln(42,(210,30,40)))]
        else:
            h<e+1.7 and loaf(1190,830,.7,-10); loaf(1660,640,1.15*pop(t,e+.2),-5); big(c,'PET BHAR GAYA',1056,230,130,YEL,16,pop(t,A(472)-A(458)))
            if t>VEND-A(458)+.5: bub(c,'Haan ya naa?|Comment karo!',470,520,72,(200,90),(255,255,255),pop(t,VEND-A(458)+.5))
    return post(im,o),(.5,.5,1.0+.014*(t-b))
W_=lambda i,o=0:A(i)+o
SC=[(0,s00),(W_(8,-.05),s01),(W_(16),s02),(W_(28),s03),(W_(37),s04),(W_(44),s05),(W_(50),s06),(W_(58),s07),(W_(68),s08),(W_(72,-.05),s09),(W_(81,-.05),s10),(W_(86,-.08),s11),(W_(92,-.1),s12),(W_(102),s13),(W_(109,-.05),s14),(W_(116,-.1),s15),(W_(126),s16),(W_(132,-.1),s17),(W_(143,-.05),s18),(W_(152,-.05),s19),(W_(167,-.1),s20),(W_(180),s21),(W_(197),s22),(W_(205),s23),(W_(219),s24),(W_(234,-.1),s25),(W_(241,-.1),s26),(W_(250),s27),(W_(255),s28),(W_(267),s29),(W_(279),s30),(W_(289),s31),(W_(297,-.05),s32),(W_(302),s33),(W_(312),s34),(W_(319),s35),(W_(332),s36),(W_(340,-.1),s37),(W_(358,-.1),s38),(W_(370,-.1),s39),(W_(385,-.1),s40),(W_(395,-.1),s41),(W_(408,-.05),s42),(W_(417,-.05),s43),(W_(429,-.1),s44),(W_(440),s45),(W_(458,-.05),s46)]
SOFT={3,5,6,20,28,31,35,40,44}  # chapter changes: ink wipe
TAGS={3:'Subah 7 baje',5:'Aaj raat',6:'Subah 8 baje',9:'Subah 9 baje',18:'Dopahar 12 baje',20:'Germany, 1923',22:'Dopahar 3 baje',23:'Zimbabwe, 2009',24:'2015',26:'Shaam 6 baje',28:'Hungary, 1946',31:'Raat 9 baje',40:'Agli subah, 5 baje'}
EXA={3,9,14,29,30,37}
CAP=[(8,'Chalo, |ek din ke liye| bana dete hain.'),(16,'₹500 ka note |₹2.29 mein| chhapta hai.'),(28,'Subah 7 baje, |sabke khaate mein 1 crore!'),(37,'Ye hai |Raju.'),(40,'Abhi abhi |crorepati| bana hai.'),(44,'Aur aaj raat, |ye bhookha soyega.'),(50,'Chai chadhi. |Par doodh nahi aaya.'),(58,'Doodhwala bhi |crorepati| hai.'),(62,'Wo subah 4 baje |kyun uthe?'),(68,'Raju |bread| lene nikla.'),(72,'Dukaan mein roz ki tarah |10 bread.'),(81,'Aur line mein |50 crorepati.'),(86,''),(92,'Chacha ne |board palat diya.'),(97,'1 bread, |1 lakh rupaye.'),(102,'Raju ki baari aayi, |aur bread khatam.'),(109,'Paisa |sabka badha.'),(112,'Bread |wahi 10 rahi.'),(116,'Note bas ek |token| hai.'),(121,'Token dikhao, |bread le jao.'),(126,'Aur token |koi kha nahi sakta.'),(132,'Par Raju |haar maanne wala nahi tha.'),(139,'Usne lagayi |3 tarkeebein.'),(143,'Pehli: |thela bharkar note| le aaya.'),(152,'2 minute ke liye |thela bahar chhoda.'),(159,'Lauta, to note zameen par, |aur thela gayab!'),(167,'Hanso mat.'),(169,'Kehte hain, 1923 ke Germany mein |sach mein yahi hua tha.'),(180,'Wahan 1 bread |200 arab mark| ki thi.'),(189,'Chor jaanta tha, |kaam ki cheez thela hai.'),(197,'Doosri: |Raju bank pahuncha.'),(205,'Zimbabwe ne 2009 mein |yahi kiya.'),(211,'Ek hi note, |100 lakh crore dollar| ka.'),(219,'6 saal baad bank ne |wo note wapas liya.'),(228,'Badle mein mile, |kareeb ₹25.'),(234,'100 lakh crore mein, |ek vada pav.'),(241,'Teesri: |"Aaj mehngi hai, kal le lunga."'),(250,'Ye |sabse mehngi galti| thi.'),(255,'1946 ke Hungary mein, daam |har 15 ghante mein double.'),(267,'Subah 7 baje chai |₹10 ki,'),(273,'to raat 10 baje |₹20 ki.'),(279,'Ek hafte baad, wahi chai |₹20,000 se upar!'),(289,'Raat ke 9 baje. |Raju aakhri baar bhaaga.'),(297,'Haath mein |poore 1 crore.'),(302,'Chacha ne |board palta.'),(306,'1 bread, |1 crore 1 rupaya!'),(312,'Raju |ek rupaye se| gareeb reh gaya.'),(319,'Ghar par Mummy ne |almirah kholi.'),(325,'"Beta, maine |₹10,000| bachakar rakhe hain."'),(332,'Aisi ek almirah |aapke ghar mein bhi hai.'),(340,'Taala laga hai. |Chor aaya nahi.'),(346,'Phir bhi 1 saal mein, |kareeb ₹600 ki taakat gayab.'),(358,'Is chor ka naam hai |mehngai.'),(364,'Ise |taala todna hi nahi padta.'),(370,'Isiliye RBI |note ginkar| chhapwata hai.'),(376,'Purane phate, |to naye.'),(380,'Saamaan badha, |to thode aur.'),(385,'Subah 5 baje. Raju |phir dukaan par hai.'),(395,'Par is baar usne |note nahi nikaale.'),(402,'Usne poochha, |"Chacha, aata kahan hai?"'),(408,'Us din dukaan mein 10 nahi, |20 bread bani.'),(417,'Line |chhoti hui.'),(420,'Daam |neeche aaya.'),(423,'Aur Raju ne |pet bharkar khaya.'),(429,'Desh bhi aise hi |ameer| hota hai.'),(436,'Jab |bread badhti hai.'),(440,'Ab |aap batao.'),(443,'Khaate mein 1 crore aa jaye, |to agle din kaam par jaoge?'),(455,'Haan |ya naa?'),(458,'Raju to |gaya.'),(461,'1 crore se jo |pet nahi bhara,'),(468,'wo |ek bread se bhar gaya.')]
CT=[A(i)-.04 for i,_ in CAP]+[VEND+.35]
def idx(t): return max(i for i,q in enumerate(SC) if t>=q[0]-1e-6)
def scene(i,t):
    a=SC[i][0]; b=SC[i+1][0] if i+1<len(SC) else DUR; N[0]=i; im,(cx,cy,z)=SC[i][1](t-a,b-a); z=max(1.,z); cx=min(max(cx,.5/z),1-.5/z); cy=min(max(cy,.5/z),1-.5/z); s=W/CW*z; return cv2.warpAffine(im,np.float32([[s,0,W/2-cx*CW*s],[0,s,H/2-cy*CH*s]]),(W,H),flags=cv2.INTER_AREA if s<1 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
FL2=cv2.GaussianBlur(cv2.resize(FL,(W,H)),(0,0),16); YY,XX=np.mgrid[0:H,0:W].astype(np.float32)
_prev={}
def frame(t):
    t=min(t,DUR-.001); i=idx(t); a=SC[i][0]; im=scene(i,t); w=.5
    if i in SOFT and t-a<w:
        if _prev.get('i')!=i: sv=dict(_F); _F.clear(); _prev.update(i=i,im=scene(i-1,a-.02)); _F.clear(); _F.update(sv)
        d_=(XX/W+.25*(YY/H))/1.25+FL2*.55; u=eio((t-a)/w)*1.5-.25; m=np.clip((u-d_)/.07,0,1); rim=np.clip(1-np.abs(u-d_)/.07,0,1)*.45; im=cv2.blendLinear(im,_prev['im'],m,1-m); im=cv2.multiply(im,np.clip(255*(1-rim[...,None]*np.float32([.6,.8,.5])),0,255).astype(np.uint8),scale=1/255)
    im=cv2.multiply(im,EDG,scale=1/255); im=cv2.blendLinear(im,WHT,EM,EM1); im=cv2.multiply(im,PAP,scale=1/255); s_,s,c=sk(im); TW.use(c)
    if i==0:
        k=1.
        for dx,dy,q in [(9*math.cos(q),9*math.sin(q),0) for q in np.arange(0,6.28,.39)]+[(6,14,0),(0,0,1)]: tt(c,'na',900+dx,170+dy,96,(255,255,255) if q else (24,12,36)); tt(c,'nb',900+dx,322+dy,138,(255,216,40) if q else (24,12,36))
    tg=TAGS.get(i)
    if tg: c.save(); q=eo((t-a-.12)/.3); c.translate((1-q)*500,0); place_(c,tg); c.restore()
    if i in EXA: f=F('Bold',26); c.drawString('Example',W-190,H-60,f,P((30,16,44),.9)); c.drawString('Example',W-192,H-62,f,P((255,255,255)))
    j=max([q for q in range(len(CAP)) if t>=CT[q]],default=-1)
    if j>=0 and CAP[j][1] and t<CT[j+1]-.02:
        f=F('Bold',46); S=CAP[j][1].split('|'); w_=sum(f.measureText(q) for q in S); k=eo((t-CT[j])/.12); c.save(); c.translate(0,(1-k)*14); c.drawRoundRect(R(960-w_/2-34,944,w_+68,84),16,16,P((18,12,28),k)); x=960-w_/2
        for q_,q in enumerate(S): c.drawString(q,x,1002,f,P(YEL if q_%2 else (255,255,255),k)); x+=f.measureText(q)
        c.restore()
    c.drawRRect(skia.RRect.MakeRectXY(R(63,59,F('Bold',22).measureText('OOPS MY BUSINESS')+44,48),24,24),P(CRM)); brand(c); s.flushAndSubmit(); s_[...,3]=255; return s_
if __name__=='__main__':
    m=ARG[1]
    if m=='mids':   # contact sheet: two frames per scene
        a,b=int(ARG[3]),int(ARG[4]); L=[]
        for i in range(a,min(b,len(SC))):
            e=SC[i+1][0] if i+1<len(SC) else DUR
            for q in(.40,.88): t=lerp(SC[i][0],e,q); g=cv2.resize(cv2.cvtColor(frame(t),cv2.COLOR_RGBA2BGR),(640,360),interpolation=cv2.INTER_AREA); cv2.putText(g,f'{i} {t:.1f}',(8,350),0,.6,(0,0,255),2); L.append(g)
        while len(L)%4: L.append(L[0]*0)
        cv2.imwrite(ARG[2],np.vstack([np.hstack(L[i:i+4]) for i in range(0,len(L),4)]),[1,90])
    elif m=='still': cv2.imwrite(ARG[2],cv2.cvtColor(frame(float(ARG[3])),cv2.COLOR_RGBA2BGR),[1,94])
    elif m=='nframes': print(int(DUR*FPS))
    elif m=='sc': print(json.dumps([[i,round(a,2),f.__name__] for i,(a,f) in enumerate(SC)]))
    else:
        a,b=int(ARG[2]),int(ARG[3]); p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgba','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','medium','-crf','17','-g','48','-threads','1','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',ARG[4]],stdin=subprocess.PIPE)
        for q in range(a,b):
            p.stdin.write(frame(q/FPS).tobytes())
            if q%96==0: print(q,flush=True)
        p.stdin.close(); p.wait(); print('done',p.returncode)
