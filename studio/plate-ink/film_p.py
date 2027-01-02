exec(open('kit_p.py').read()); import soundfile as sf
_S=open('../sea-ink/film_s.py').read(); exec(_S[_S.index('def big('):_S.index('def rush(')]); C5=(.5,.5)
TL=json.load(open('work/tl.json')); LAB=list(TL); A=lambda k:TL[k][1]; B=lambda k:TL[k][2]; VEND=max(v[2] for v in TL.values()); DUR=VEND+3.4; FPS=24
exec(open('base_p.py').read())
_v,_=sf.read('work/vo.wav'); _h=4000; ENV=np.array([np.sqrt(np.mean(_v[i:i+_h]**2)) for i in range(0,len(_v),_h)]); ENV=np.clip((ENV-.02)/.13,0,1)
T0=[0.]; CUR=['1a']
def tk(): return float(ENV[min(len(ENV)-1,int(T0[0]*12+1e-6))]) if TL[CUR[0]][0]!='nar' else 0.
cv('bada','uncle',top=(70,70,84),leg=(50,50,60),hc=(226,226,232),hair='bald',sk=(240,190,156)); cv('lady','girl',top=(250,120,150),hc=(150,60,40),sk=(246,200,164)); cv('malik','uncle',top=(120,90,60),leg=(70,60,50),hc=(60,50,50),hair='none',sk=(206,140,96))
SU['bada']=suit((60,120,220),(40,40,52)); HAT['bada']=specs; SU['malik']=suit((60,160,90),(80,58,40)); HAT['malik']=slick
def PER(c,w,x,y,s,h,tilt=0,**k):
    if w in HAT: W_(c,w,x,y,s,h,HAT[w],tilt,**{**(dict(front=SU[w]) if w in SU else {}),**k})
    elif w.startswith('gr'): gra(c,x,y,s,h,w,tilt,**k)
    elif w=='lady': W_(c,w,x,y,s,h,None,tilt,**{**dict(front=bib),**k})
    else: W_(c,w,x,y,s,h,None,tilt,**k)
# ------------------------------------------------ sets
def bld(c,x,y,s,sign='RESTAURANT',face=None,r=0,col=(226,70,60)):
    """the restaurant from outside, y = ground"""
    G(c,x,y,s,r); TW.box(-420,-430,840,430,(250,226,180),14,10); [c.drawLine(-420,-430+i*62,420,-430+i*62,TW.ln(4,(214,180,130))) for i in range(1,7)]; TW.shp(TW.poly((-480,-420),(-400,-600),(400,-600),(480,-420)),col,14,-14,-20)
    for q in(-1,1): TW.box(q*260-100,-320,200,170,(130,210,250),12,12); c.drawLine(q*260,-320,q*260,-150,TW.ln(9)); TW.shp(TW.poly((q*260-130,-350),(q*260+130,-350),(q*260+150,-296),(q*260-150,-296)),(255,255,255),9); [c.drawPath(TW.poly((q*260-130+i*52,-350),(q*260-104+i*52,-350),(q*260-102+i*58,-296),(q*260-146+i*58,-296)),P(col)) for i in range(5)]
    TW.box(-90,-260,180,260,(150,84,54),12,14); c.drawCircle(56,-120,13,P((255,206,60))); TW.box(-330,-720,660,150,(255,250,236),14,26); T_(sign,0,-616,104 if len(sign)<12 else 92,col,620)
    if face: [(c.drawCircle(q*60,-500,40,P(WH3)),c.drawCircle(q*60,-500,40,TW.ln(9)),c.drawCircle(q*60+14*face[0],-500+14*face[1],16,P(DK_))) for q in(-1,1)]
    c.restore()
def ext_(w,h,night=False):
    s=skia.Surface(w,h); c=s.getCanvas(); TW.use(c); f=h*.78
    grad(c,w,h,[(30,34,100),(70,60,150),(150,90,170)] if night else [(70,180,246),(170,230,252),(255,240,206)])
    if night: r=np.random.default_rng(3); [c.drawCircle(x,y,q,P((255,250,214))) for x,y,q in zip(r.uniform(0,w,60),r.uniform(0,h*.5,60),r.uniform(3,8,60))]
    else: clouds(c,w,h,((.14,.14,1.3),(.55,.08,1.),(.88,.18,1.3)))
    c.drawRect(R(0,f-90,w,100),P((20,90,170) if night else (40,160,214))); c.drawLine(0,f-90,w,f-90,TW.ln(9)); TW.shp(TW.poly((-40,f),(w+40,f),(w+40,h+40),(-40,h+40)),(110,90,130) if night else (246,210,140),13); [c.drawOval(R(x,f+40+(i%3)*70,90,16),P((90,70,110) if night else (226,180,104))) for i,x in enumerate(range(0,w,170))]
    return finish(s)
def off_(w,h):
    s=skia.Surface(w,h); c=s.getCanvas(); TW.use(c); f=h*.80; grad(c,w,h,[(120,90,200),(140,110,216),(160,130,226)]); [c.drawRect(R(x,0,40,f),P((112,82,190))) for x in range(0,w,120)]
    for x in np.arange(w*.5-1240,w+620,620): r=R(x+130,h*.16,360,h*.30); TW.box(r.left()-18,r.top()-18,396,r.height()+36,(250,240,220),12,12); c.save(); c.clipRect(r); c.drawRect(r,P((150,216,250))); [TW.box(r.left()+i*74-10,r.bottom()-60-(i*53)%120,66,220,((250,160,90),(110,140,210),(240,110,120))[i%3],7,3) for i in range(6)]; c.restore(); c.drawRect(r,TW.ln(11)); c.drawLine(r.centerX(),r.top(),r.centerX(),r.bottom(),TW.ln(9))
    c.drawRect(R(0,f,w,h),P((120,64,110))); c.drawLine(0,f,w,f,TW.ln(12)); return finish(s)
PR.update(din=diner,dn=lambda w,h:diner(w,h,False),ext=ext_,exn=lambda w,h:ext_(w,h,True),off=off_,sm=lambda w,h:studio((226,60,110),w,h),st=lambda w,h:studio((30,160,170),w,h))
DIN=lambda z=1.06,cx=1056,b=3.5,n='din':BP(n,cx,594,z,b)
def tab(c,y=None,w=0): cloth(c,CW,y or X(900,1180),CH)
def chair(c,x,y,s): G(c,x,y,s); TW.limb([(-80,0),(-90,-210),(-70,-420)],26,(190,104,54),9); TW.limb([(80,0),(90,-210),(70,-420)],26,(190,104,54),9); TW.box(-92,-430,184,150,(226,70,60),11,20); TW.box(-110,-220,220,46,(226,70,60),11,16); c.restore()
def dcoin(c,x,y,s,ph=0): q=max(.12,abs(math.cos(ph))); G(c,x,y,s,0,q); c.drawCircle(0,0,150,P((255,200,60))); c.drawCircle(0,0,150,TW.ln(16)); T_('$',0,70,200,(130,66,14)); c.restore()
def badge(c,x,y,n,col,r=66,k=1.): k>.02 and (c.drawCircle(x,y,r*k,P(col)),c.drawCircle(x,y,r*k,TW.ln(11)),T_(n,x,y+r*.47*k,r*1.4*k,W3))
def sheet(c,x,y,s,L,r=0,k=1.,col=(255,252,240)):
    """offer poster. L=[(text,size,colour)]"""
    if k<.03: return
    G(c,x,y,s*k,r); h=90+sum(z*1.15 for _,z,_ in L); TW.box(-330,-h/2,660,h,col,14,18); yy_=-h/2+40
    for q,z,cl in L: yy_+=z*1.15; T_(q,0,yy_-z*.18,z,cl,600)
    c.drawCircle(0,-h/2+26,16,P((226,60,60))); c.drawCircle(0,-h/2+26,16,TW.ln(7)); c.restore()
def xout(c,x,y,r,k=1.,w=40): k>.03 and [TW.limb([(x-q*r*k,y-r*k*.7),(x+q*r*k,y+r*k*.7)],w,(226,40,50),12) for q in(-1,1)]
def shutter(c,x,y,w,h,u,lab=''):
    c.save(); c.clipRect(R(x-w/2,y,w,h)); H=h*u; c.drawRect(R(x-w/2,y,w,H),P((150,160,180))); [c.drawLine(x-w/2,y+H-i*44,x+w/2,y+H-i*44,TW.ln(7,(96,104,126))) for i in range(int(h/44)+1)]; c.drawLine(x-w/2,y+H,x+w/2,y+H,TW.ln(20)); c.restore(); c.drawRect(R(x-w/2,y,w,h),TW.ln(14))
def ulk(c,x0,y0,n,t,v=900,seed=2,s=.5):
    """money flying out"""
    r=np.random.default_rng(seed)
    for i in range(n): a=r.uniform(-2.9,-.25); u=t-r.uniform(0,.25); vx,vy=math.cos(a)*v*r.uniform(.5,1.2),math.sin(a)*v*r.uniform(.8,1.3); u>0 and dcoin(c,x0+vx*u,y0+vy*u+1300*u*u,s*r.uniform(.6,1),t*8+i)
def runner(c,i,x,y,s,t,**k): gra(c,x,y,s,t+i,('gr','gr2','gr3','gr4','gr5')[i%5],6,legs=True,walk=t*2.6+i*.37,hands=((-300,820+60*math.sin(t*16+i)),(320,760-60*math.sin(t*16+i))),mouth='grin',eyes='big',look=(.8,0),**k)
def biscuit(c,x,y,s,t=0): G(c,x,y,s); TW.shp(TW.sm([(-90,30),(-80,-40),(0,-76),(80,-40),(90,30),(0,46)]),(240,176,84),11,-14,-16); [c.drawCircle(a,b,7,P((90,160,70))) for a,b in((-40,-20),(10,-40),(44,-8),(-8,6))]; c.restore()
def basket(c,x,y,s,t): [biscuit(c,x+a*s,y+b*s,s*.9) for a,b in((-110,-60),(0,-80),(110,-60),(-56,-130),(56,-130))]; TW.shp(TW.sm([(x-230*s,y-50*s),(x+230*s,y-50*s),(x+170*s,y+90*s),(x-170*s,y+90*s)]),(190,120,60),12); [steam(c,x+q*90*s,y-200*s,s,t) for q in(-1,1)]
def clk(c,x,y,r,t,sp=1.): clock(c,x,y,r,(t*sp/12)%12,(t*sp*5)%60)
def halo(c,x,y,s,t): c.drawOval(R(x-120*s,y-30*s+6*math.sin(t*4),240*s,60*s),TW.ln(34*s)); c.drawOval(R(x-120*s,y-30*s+6*math.sin(t*4),240*s,60*s),TW.ln(18*s,Y6))
def shf(c,x,y,s,r=0,look=(.3,0),m=1):
    """shrimp with a face"""
    shrimp(c,x,y,s*1.0,r); G(c,x,y,s,r); [(c.drawCircle(46+q*26,-62,21,P(WH3)),c.drawCircle(46+q*26,-62,21,TW.ln(7)),c.drawCircle(46+q*26+8*look[0],-62+8*look[1],9,P(DK_))) for q in(-1,1)]; c.drawPath(TW.sm([(30,-26),(46,-26+12*m),(64,-28)],False),TW.ln(7)); c.restore()
# ------------------------------------------------ shot makers
HAND=dict(shock=((-300,800),(300,800)),down=((-250,1090),(250,1090)),finger=((-250,1090),(330,560)),point=((-250,1090),(350,640)),head=((-226,545),(226,545)),arms=((200,900),(-200,930)),up=((-330,520),(330,520)),stop=((-320,640),(320,640)),chin=((-250,1090),(90,830)))
def cu(t,bg,w,txt=(),prop=None,side=0,hands='down',s=1.,back=None,L='day',tb=False,sh=.5,wob=0.,tilt=0,dy=0,**k):
    """huge face, 1-3 big words, one prop"""
    h=hold(t); q=math.exp(-10*t); has=prop is not None or back is not None; fx,tx=((620,1500),(1490,610))[side]
    x,y,z=(((400,790)[side] if prop else 594),(1900 if has else 1930)+dy,(1.02 if has else 1.14)) if VERT else (fx,1560+dy,1.28); z*=s*(1+.07*q); im=bg if isinstance(bg,np.ndarray) else BP(bg)
    kw={**dict(eyes='dot',look=((.7,-.7)[side],0),brow=.2,mouth='smile',talk=tk()),**k}; im=im if not back else post(im,lambda c:back(c,0,0,1,t))
    im=Fg(im,lambda c:PER(c,w,x,y+50*q,z,h,(4,-4)[side]*.6+tilt+wob*math.sin(h*9),hands=HAND[hands] if isinstance(hands,str) else hands,**kw),t,L,e=(round(q,2),))
    def o(c):
        tb and tab(c,X(1010,1500))
        if prop: prop(c,*(((880,300)[side],1120,.80) if VERT else (tx,720 if txt else 600,1.45)),t)
        n=len(txt)
        for i,(wd,col,dl,sz) in enumerate(txt):
            if VERT: bt(c,wd,594,(655 if n==1 else 565+i*160),min(235 if len(wd)<6 and n==1 else 165,sz*.86),col,18,pop(t,dl,.16),(-2,2)[i%2])
            else: bt(c,wd,tx,(260 if prop else 620 if n==1 else 480+i*240)+(i*190 if prop else 0),min(sz,1010/(.7*len(wd))),col,20,pop(t,dl,.16),(-2,2)[i%2])
    return shake(post(im,o),sh*q,t),C5+(1.0+.03*t,)
def obj(t,bg,f,z=.02,sh=.4,foc=C5):
    """objects only on a colour set"""
    return shake(post(BP(bg) if isinstance(bg,str) else bg,lambda c:f(c,t)),sh*math.exp(-9*t),t),foc+(1.0+z*t,)
def two(t,bg,a,b,f=None,ta=True,pre=None,z=.015,foc=C5,L='day'):
    """two people at the table. a,b = (who, kwargs)"""
    h=hold(t); im=bg if isinstance(bg,np.ndarray) else BP(bg); pre and (im:=post(im,lambda c:pre(c,t)))
    PA=X((500,1400,.98),(300,1540,.72)); PB=X((1600,1400,.98),(890,1540,.72))
    def g(c):
        for (w,k),(x,y,s),l in((a,PA,.8),(b,PB,-.8)): k=dict(k); hh=k.pop('hands','down'); y+=k.pop('dy',0); PER(c,w,x,y,s,h,k.pop('tilt',0),**{**dict(eyes='dot',look=(l,0),brow=.2,hands=HAND[hh] if isinstance(hh,str) else hh),**k})
    if ta:
        im=Fg(im,lambda c:None if 0 else g(c),t,L); im=post(im,lambda c:tab(c,X(930,1250)))
    else: im=Fg(im,g,t,L)
    return (post(im,lambda c:f(c,t)) if f else im),foc+(1.0+z*t,)
def run_(t,bg,txt,n=5,sp=900,night=False):
    h=hold(t); im=BP(bg); xs=[X(-300,-260)+h*sp-i*X(420,300)+X(900,700) for i in range(n)]
    im=Fg(im,lambda c:[runner(c,i,x,X(1120,1560)+(i%2)*X(50,90),X(.56,.60),h) for i,x in enumerate(xs)],t,'day')
    return post(im,lambda c:[bt(c,w,CW/2,X(190,600)+i*X(170,160),X(150,150),col,20,pop(t,.06+i*.15,.18),-2) for i,(w,col) in enumerate(txt)]),C5+(1.0+.02*t,)
S={}
def sh(*lab):
    def d(f):
        for l in lab: S[l]=f
        return f
    return d
crabp=lambda c,x,y,k,t:crabi(c,x,y+10*math.sin(t*8),1.9*k*.8,4*math.sin(t*6))
CR_='KEKDA'
# ======== 1 hook
@sh('1a')
def _(t,d):
    h=hold(t); u=eo(min(1,h/1.0)); wx=lerp(X(2300,1400),X(1600,930),u)
    im=Fg(DIN(1.05),lambda c:(PER(c,'wt',wx,X(1330,1500),X(.92,.66),h,4,hands=((-330,690),(250,1090)),eyes='dot',look=(-.8,0),mouth='smile',brow=.3),PER(c,'gr',X(520,300),X(1400,1540),X(.98,.72),h,-3,hands=HAND['down'],eyes='dot',look=(.8,0),brow=.1,mouth='smile')),t)
    return post(im,lambda c:(tab(c,X(930,1250)),[(plate_(c,x,y,X(.72,.56),None),badge(c,x+X(110,84),y+X(40,40),n,(50,170,90),X(44,40))) for x,y,n in(X((880,970,'1'),(470,1420,'1')),X((1180,985,'2'),(720,1420,'2')))],plate_(c,wx-330*X(.92,.66),X(1330,1500)-600*X(.92,.66)-X(20,20),X(.8,.6)))),C5+(1.0+.015*t,)
@sh('1b')
def _(t,d):
    e=.95; u=eo(min(1,max(0,t-e+.18)/.18)); y=lerp(-300,X(760,1160),u) if t>e-.18 else -400
    def f(c,t): tab(c,X(560,900)); [(plate_(c,x,yy_,X(1.,.72),None),badge(c,x+X(160,110),yy_+X(70,60),n,(50,170,90),X(62,54))) for x,yy_,n in(X((430,760,'1'),(240,1020,'1')),X((1690,760,'2'),(940,1020,'2')))]; plate_(c,CW/2,y,X(1.5,1.35)); badge(c,CW/2+X(260,230),X(880,1290),'3',(226,40,50),X(84,84),pop(t,e+.06,.2)); bt(c,'TEESRI PLATE!',CW/2,X(250,640),X(170,140),Y6,22,pop(t,e,.2),-2)
    im,c=obj(t,DIN(1.3),f); return shake(im,.9*math.exp(-8*max(0,t-e))*(t>e),t),c
EA=lambda bg='so',**k:(lambda t,d:cu(t,DIN(1.25,1056,6) if bg=='din' else bg,'gr',[('EK',W3,0,300),('AUR.',Y6,.16,300)],hands='finger',**{**dict(tb=True),**k}))
S['c1']=EA('din')
@sh('1c')
def _(t,d):
    e=1.1; return two(t,DIN(1.05),('gr',dict(mouth='smile')),('boss',dict(eyes='big' if t>e else 'dot',look=(-.8,.3),brow=-1. if t>e else .2,mouth='O' if t>e else 'smile',hands='head' if t>e else 'down')),lambda c,t:(plate_(c,X(1056,594),X(975,1420),X(.9,.7)),t>e and ulk(c,X(1400,760),X(900,1180),14,t-e),bt(c,'GHAATA!',X(1056,594),X(230,640),X(210,190),RDT,22,pop(t,e,.18),-4)))
S['b1']=lambda t,d:cu(t,'sr','boss',[('KYA?!',Y6,0,300)],hands='head',eyes='big',brow=-1.,mouth='O',sweat=True,sh=.9)
@sh('1d')
def _(t,d):
    def f(c,t): TW.box(-60,X(830,1210),CW+120,90,(90,96,120),14); [c.drawCircle(((i*190-t*420)%(CW+300))-150,X(875,1255),30,P((200,206,220))) for i in range(14)]; [plate_(c,((i*430-t*420)%(430*X(6,4)))-200,X(780,1160),X(.9,.9)) for i in range(X(6,4))]; bt(c,'UNLIMITED',CW/2,X(330,660),X(250,150),Y6,26,pop(t,.28,.2),-2)
    return obj(t,'st',f)
S['1e']=lambda t,d:cu(t,'sy','gr',[('JITNA',W3,0,230),('CHAHO!',Y6,.25,230)],hands='up',eyes='big',mouth='grin',look=(.2,-.9),back=lambda c,x,y,k,t:[crabi(c,X(160,80)+i*X(310,210),((i*317)%CH+t*900)%(CH+300)-150,X(.8,.7),t*200+i*50) for i in range(7)])
@sh('1f')
def _(t,d):
    b=.55*d
    def f(c,t): bld(c,X(1056,594),X(1040,1420),X(1.0,1.0)*(1+.05*math.exp(-9*t)),'UNLIMITED',(math.sin(t*3),-.2)); [dcoin(c,X(300,180)+i*X(1500,830),X(500,800)+30*math.sin(t*5+i),X(.7,.5)*pop(t,b,.2),t*5) for i in(0,1)]; bt(c,'KAMATA KAISE HAI?',CW/2,X(150,610),X(150,130),Y6,20,pop(t,b,.2),-1)
    return obj(t,BP('ext'),f)
@sh('1g')
def _(t,d):
    def f(c,t): bld(c,X(1056,594),X(1040,1420),X(1.0,1.0),'UNLIMITED',(0,.8),6*math.sin(t*14)); [TW.limb([(CW/2+q*X(1000,640),X(1180,1560)),(CW/2+q*X(760,520),X(800,1200)),(CW/2+q*X(560,430),X(620,1060))],80,(232,60,44),16) for q in(-1,1)]; [(G(c,CW/2+q*X(520,420),X(600,1040),X(2.1,1.9)*1.,q*-50+6*math.sin(t*14)),TW.shp(TW.sm([(0,60),(-60,-30),(-30,-110),(4,-40),(50,-104),(62,-20)]),(232,60,44),9),c.restore()) for q in(-1,1)]; bt(c,'PHANSA KAISE?',CW/2,X(160,610),X(170,140),RDT,22,pop(t,.25,.18),-3)
    return obj(t,BP('exn'),f,sh=.9)
# ======== 2 wish
@sh('2a')
def _(t,d): return obj(t,'sb',lambda c,t:(bt(c,'2003',CW/2,X(760,1160),X(560,400),W3,34,pop(t,.02,.25),-3),[crabi(c,X(260,200)+i*X(1590,790),X(930,1400)-abs(math.sin(t*7+i))*80,X(1.0,.8),(-1)**i*8) for i in(0,1)]))
S['2b']=lambda t,d:obj(t,BP('ext'),lambda c,t:bld(c,X(1056,594),X(1050,1420),X(1.12,1.05),'RED LOBSTER'),z=.09)
@sh('2c')
def _(t,d):
    def f(c,t): [bld(c,X(170,160)+(i%9)*X(222,290) if not VERT else 160+(i%4)*290,X(470,900)+(i//X(9,4))*X(230,240),X(.235,.30)*pop(t,.02+i*.022,.16),'',None,0,((226,70,60),(60,130,220),(255,160,50),(60,170,110))[i%4]) for i in range(X(27,12))]; bt(c,'700 RESTAURANT',CW/2,X(180,610),X(170,130),Y6,22,pop(t,.35,.2))
    return obj(t,'sg',f)
@sh('2d')
def _(t,d):
    c1,c2=.70,1.50
    def f(c,t): [(c.drawCircle(x,y,X(270,190)*pop(t,a,.22),P(W3)),c.drawCircle(x,y,X(270,190)*pop(t,a,.22),TW.ln(15))) for x,y,a in zip(X((400,1056,1712),(594,594,594)),X((560,560,560),(620,1020,1420)),(0.02,c1,c2))]; z=X(1.7,1.1); fish(c,X(390,584),X(560,620),z*pop(t,.02),(90,170,240),1,t); shrimp(c,X(1056,594),X(570,1020),z*pop(t,c1),8*math.sin(t*6)); crabi(c,X(1712,594),X(590,1440),z*pop(t,c2)*.9,5*math.sin(t*7)); [bt(c,w,x,y,X(120,90),Y6,16,pop(t,a+.05)) for w,x,y,a in zip(('MACHHLI','JHEENGA','KEKDA'),X((400,1056,1712),(594,594,594)),X((960,960,960),(850,1250,1660)),(.02,c1,c2))]
    return obj(t,'st',f)
@sh('2e')
def _(t,d):
    h=hold(t); im=post(DIN(1.0,1056,2),lambda c:[chair(c,X(180,140)+i*X(350,300),X(1090,1500),X(1.,.85)) for i in range(X(6,4))]); im=Fg(im,lambda c:PER(c,'boss',X(1056,594),X(1290,1700),X(.78,.72),h,-3,hands=HAND['chin'],eyes='big',look=(math.sin(h*3),.2),brow=-.7,mouth='sad'),t)
    return post(im,lambda c:bt(c,'KURSIYAN KHAALI',CW/2,X(170,610),X(140,120),W3,18,pop(t,.3,.2))),C5+(1.0+.02*t,)
WISH=lambda w,bg:(lambda t,d:cu(t,bg,w,[('SAARI',W3,0,200),('KURSIYAN',Y6,.28,190),('BHAR DO!',W3,.62,200)] if not VERT else [('KURSIYAN',Y6,.28,190),('BHAR DO!',W3,.62,200)],hands='point',brow=.6))
S['b2']=WISH('boss','so')
S['2f']=lambda t,d:cu(t,BP('off',1056,594,1.05,3),'boss',[],lambda c,x,y,k,t:sheet(c,x,lerp(y+900,y,eo(t/.35)),k*.95,[('OFFER',190,RED),('???',150,DK_)],4),hands='point',mouth='grin')
@sh('2g')
def _(t,d):
    def f(c,t): sheet(c,CW/2,X(590,1040),X(1.35,1.12),[('$23',250,RED),('KEKDA',130,DK_)]+([('JITNA CHAHO!',100,(30,110,190))] if t>1.3 else []),2*math.sin(t*2),pop(t,.02,.2)); [crabi(c,X(280,160)+i*X(1540,870),X(760,1530)+20*math.sin(t*6+i),X(1.1,.62),6*math.sin(t*6)) for i in(0,1)]
    return obj(t,'sy',f)
@sh('2h')
def _(t,d):
    h=hold(t); im=Fg(BP('off',1056,594,1.05,3),lambda c:[PER(c,w,X(420,220)+i*X(630,370),X(1400,1760),X(.92,.62),h+i,3*math.sin(h*26+i),hands=HAND['head'],eyes='big',look=(0,.2),brow=-1.,mouth='flat',sweat=True) for i,w in enumerate(('mgr','lady','wt'))],t); return post(im,lambda c:bt(c,'DAR GAYE',CW/2,X(190,610),X(170,150),W3,20,pop(t,.9,.2))),C5+(1.02,)
S['m1']=lambda t,d:cu(t,BP('off',1056,594,1.2,6),'mgr',[('ZYADA',W3,.3,210),('KHA GAYE?',Y6,.8,200)],hands='chin',brow=-.9,sweat=True,mouth='flat')
S['b3']=lambda t,d:cu(t,'so','boss',[('KITNA',W3,.3,220),('KHA LEGA?',Y6,.9,200)],side=1,hands='stop',brow=.1,wob=2.)
# ======== 3 crab
def ginti(n,ok):
    """plate n lands between the two, same picture every time"""
    def g(t,d):
        u=eo(t/.16); im,c=two(t,DIN(1.05),('gr',dict(mouth='grin',hands='up' if n<3 else 'finger')),('boss',dict(mouth='grin' if ok else 'flat',eyes='dot' if ok else 'big',brow=.3 if ok else -1.,hands='down')),lambda c,t:([plate_(c,X(1056,594)+(i-(n-1)/2)*X(330,250),lerp(0,X(965,1400),u if i==n-1 else 1),X(.76,.60),'crab' if i==n-1 else None) for i in range(n)],bt(c,f'PLATE {n}',CW/2,X(200,620),X(200,170),(GRT if ok else RDT),22,pop(t,.02,.16),-2)),z=.02); return shake(im,.6*math.exp(-9*max(0,t-.1)),t),c
    return g
S['3a']=ginti(1,1); S['3c']=ginti(2,1); S['3e']=ginti(3,0)
def kama(txt,k): return lambda t,d:cu(t,'sg','boss',[(txt,W3,.05,190)],lambda c,x,y,q,t:[dcoin(c,x+(i%2-.5)*X(330,210),y+X(-120,-130)+(i//2)*X(230,190)+14*math.sin(t*8+i),q*.52*pop(t,i*.07),t*5+i) for i in range(k)],hands='up',mouth='grin',eyes='dot')
S['3b']=kama('KAMAI',4); S['3d']=kama('THODI KAMAI',1)
S['b4']=lambda t,d:cu(t,'sy','boss',[('BADHIYA!',Y6,0,210)],side=1,hands='up',brow=.4)
S['b5']=lambda t,d:cu(t,'sy','boss',[('BADHIYA.',W3,0,180)],side=1,hands='down',brow=-.1)
S['b6']=lambda t,d:cu(t,'sr','boss',[('RUKO!',Y6,0,290)],side=1,hands='stop',eyes='big',brow=-1.,mouth='flat',sh=.9)
S['c2']=EA('din')
def bars(c,t,n,a=0):
    y0=X(790,1230); c.drawLine(X(260,120),y0,CW-X(260,120),y0,TW.ln(14))
    for i in range(n): hh=(260,120,-90,-170,-240,-300)[i]*X(1.1,1.2); k=pop(t,a+i*.11,.2); x=X(430,210)+i*X(250,155); col=(60,190,100) if hh>0 else (226,50,56); k>.03 and (TW.box(x-X(84,58),y0-max(0,hh*k),X(168,116),abs(hh*k),col,12,8),T_(str(i+1),x,y0+(X(66,60) if hh>0 else -24),X(64,54),W3))
S['3f']=lambda t,d:obj(t,'dk',lambda c,t:(bars(c,t,3),bt(c,'TEESRI KE BAAD',CW/2,X(190,620),X(150,120),W3,18,pop(t,.1,.2))))
@sh('3g')
def _(t,d): return obj(t,'dk',lambda c,t:(bars(c,t+.3,6,-.1),bt(c,'HAR PLATE GHAATA',CW/2,X(190,620),X(160,120),RDT,20,pop(t,.05,.2),-2),[crabi(c,X(1700,980),X(420,860),X(.9,.6),8*math.sin(t*9))]),sh=.8)
@sh('3h')
def _(t,d): return obj(t,'sm',lambda c,t:(crabi(c,X(700,594),X(700,1120),X(2.7,2.0),4*math.sin(t*5)),[c.drawRect(R(X(700,594)+q*X(90,74)-X(64,52),X(370,870),X(128,104),X(60,50)),P(DK_)) for q in(-1,1)],c.drawLine(X(560,480),X(385,882),X(840,708),X(385,882),TW.ln(20)),sheet(c,X(1500,900),X(600,1370),X(.95,.56),[('KEKDA',130,DK_),('$'*min(4,1+int(t*2.4)),210,RED)],6,pop(t,.2)),bt(c,'BAHUT MEHNGA!',CW/2,X(170,620),X(150,130),Y6,20,pop(t,1.2,.2),-2)))
S['3i']=lambda t,d:two(t,BP('off',1056,594,1.05,3),('mgr',dict(mouth='smile')),('boss',dict(mouth='grin',hands=((-300,760+60*math.sin(t*16)),(250,1090)))),lambda c,t:sheet(c,X(1056,594),X(560,900),X(.72,.8),[('$23',230,RED),('OFFER',130,DK_)],3*math.sin(t*9)),ta=False)
@sh('3j')
def _(t,d): return obj(t,BP('off',1056,594,1.3,8),lambda c,t:(G(c,CW/2,X(640,1160),X(1.,1.1)),TW.box(-260,-330,520,660,(70,76,100),15,30),TW.box(-210,-280,420,130,(190,230,190),11,10),T_('0',160,-180,110,DK_),[TW.box(-210+i*145,-110+j*140,130,120,(240,240,246),9,16) for i in range(3) for j in range(3)],[wl(c,[(-260,-330),(-60+i*80,-200+i*90)],5,(250,250,255),.9) for i in range(5)],[wl(c,[(-230+j*56,-230-j*20+j*30),(-130+j*50,-250+j*50)],5,(250,250,255),.9) for j in range(4)],c.restore(),bt(c,'HISAAB KIYA HI NAHI',CW/2,X(170,620),X(140,110),Y6,18,pop(t,.2,.2))))
S['b7']=lambda t,d:cu(t,BP('off',1056,594,1.2,6),'boss',[('KISI NE',W3,0,220),('NAHI?',Y6,.25,230)],hands='down',eyes='big',brow=-.6,mouth='flat')
S['m2']=lambda t,d:cu(t,BP('off',1056,594,1.2,6),'mgr',[('AB SOCHA.',Y6,.05,200)],side=1,hands='chin',eyes='big',brow=-.9,mouth='flat',sweat=True)
S['3k']=lambda t,d:obj(t,'sr',lambda c,t:(crabi(c,CW/2,X(1180,1640)-X(460,480)*eo(t/.3),X(3.2,2.4),5*math.sin(t*12)),bt(c,'MUSEEBAT NO. 2',CW/2,X(190,620),X(160,120),W3,20,pop(t,.05,.2),-2)),sh=.8)
@sh('3l')
def _(t,d): return cu(t,DIN(1.2,1056,6),'gr',[('JALDI NAHI!',W3,.5,180)],lambda c,x,y,k,t:crabi(c,x-X(330,120)+X(14,10)*math.sin(t*22),y+X(-10,60),k*X(1.5,1.2),12*math.sin(t*9)),hands=((-250,1000),(330,760+40*math.sin(t*20))),eyes='big',brow=.9,mouth='flat',wob=5.,sweat=True)
def step3(w,n,f,bg): return lambda t,d:obj(t,bg,lambda c,t:(f(c,t),badge(c,X(260,200),X(250,860),str(n),(40,90,180),X(90,76),pop(t,0,.15)),bt(c,w,CW/2+X(60,0),X(220,640),X(210,170),Y6,24,pop(t,.02,.16),-2)),sh=.9)
def hammer(c,x,y,s,r): G(c,x,y,s,r); TW.limb([(0,0),(0,330)],44,(190,120,60),12); TW.box(-150,-90,300,150,(150,160,180),14,16); c.restore()
S['3m']=step3('TODO',1,lambda c,t:(crabi(c,CW/2,X(840,1300),X(2.3,1.9),14*math.sin(t*30)*math.exp(-3*t)),hammer(c,X(1500,850),X(420,980),X(1.1,.9),-40-50*abs(math.sin(t*9))),spark(c,X(1200,700),X(640,1130),X(1.1,.9)*(math.sin(t*18)>0))),'so')
S['3n']=step3('NIKALO',2,lambda c,t:(plate_(c,CW/2,X(880,1340),X(1.5,1.3),None),crabi(c,CW/2-X(300,220)*eo(t/.5),X(760,1240),X(1.3,1.),-20),[TW.shp(TW.sm([(CW/2+X(100,60)+i*70,X(840,1300)),(CW/2+X(130,90)+i*70,X(770,1230)-i*16),(CW/2+X(180,130)+i*70,X(830,1290))]),(255,236,214),9) for i in range(3)]),'st')
S['3o']=lambda t,d:cu(t,'sy','gr',[('KHAO',Y6,0,290)],hands=((-60,790),(80,790)),eyes='big',mouth='drool',sh=.7)
@sh('3p')
def _(t,d):
    h=hold(t); u=t/d; n='din' if int(t*3)%2==0 else 'dn'; im=Fg(DIN(1.05,1056,3.5,n),lambda c:PER(c,'gr',X(760,420),X(1400,1580),X(.98,.74),h,-2,hands=HAND['down'],eyes='dot',look=(.5,0),mouth='smile'),t,e=(int(n=='dn'),)); return post(im,lambda c:(tab(c,X(930,1250)),stack(c,X(760,420)+X(420,330),X(1060,1440),X(.8,.66),int(2+8*u)),clk(c,X(1690,900),X(430,880),X(230,160),t,150),bt(c,'GHANTON...',X(1000,594),X(190,640),X(150,140),W3,18,pop(t,.3,.2)))),C5+(1.0+.01*t,)
S['d1']=lambda t,d:cu(t,DIN(1.3,700,7),'gr3',[('TABLE',W3,0,220),('KHAALI?',Y6,.4,210)],side=1,hands='chin',brow=-.6,mouth='flat')
S['c3']=EA('din')
S['w1']=lambda t,d:cu(t,DIN(1.3,1400,7),'wt',[('NAHI',W3,0,240),('HOGI.',Y6,.3,240)],hands='down',brow=-.5,mouth='sad',tilt=-4)
@sh('3q')
def _(t,d):
    e=1.25; return shake(obj(t,'sb',lambda c,t:(sheet(c,CW/2,X(665,1130),X(1.14,1.4),[('KEKDA',130,DK_),('$23' if t<e else '$28',300,RED)],3*math.sin(t*4)),bt(c,'+5 DOLLAR',CW/2,X(170,620),X(180,150),Y6,22,pop(t,e,.2),-3)))[0],.8*math.exp(-8*max(0,t-e))*(t>e),t),C5+(1.0+.02*t,)
S['c4']=lambda t,d:cu(t,DIN(1.25,1056,6),'gr',[('THEEK HAI.',W3,0,190)],hands='down',tilt=6*math.sin(t*10),tb=True)
S['c4b']=EA('din')
def band(bg,txt='OFFER BAND'):
    def g(t,d):
        u=eo(min(1,t/.45)); return shake(obj(t,BP(bg),lambda c,t:(bld(c,X(1056,594),X(1050,1440),X(1.15,1.05),'UNLIMITED',(0,.5)),shutter(c,X(1056,594),X(560,990),X(930,840),X(480,440),u),bt(c,txt,CW/2,X(840,1260),X(170,150),Y6,22,pop(t,.42,.2),-3)))[0],.9*math.exp(-8*max(0,t-.4))*(t>.4),t),C5+(1.0+.02*t,)
    return g
S['3r']=band('ext'); S['4e']=band('ext'); S['7g']=band('ext')
def loss(a,b,e,bg='dk',who='boss'):
    def g(t,d):
        h=hold(t); im=post(BP(bg),lambda c:[dcoin(c,X(80,60)+(i*263)%CW,((i*397)%CH+t*1100)%(CH+300)-150,X(.5,.44),t*7+i) for i in range(18)]); im=Fg(im,lambda c:PER(c,who,CW/2,X(1500,1930),X(.92,1.0),h,4*math.sin(h*10),hands=HAND['head'],eyes='big',look=(0,-.8),brow=-1.,mouth='O',sweat=True),t)
        return shake(post(im,lambda c:(bt(c,a,CW/2,X(120,590),X(118,112),W3,16,pop(t,.02,.2)),bt(c,b,CW/2,X(372,745),X(180,150),RDT,24,pop(t,e,.2),-2))),.8*math.exp(-8*max(0,t-e))*(t>e),t),C5+(1.0+.02*t,)
    return g
S['3s']=loss('NUKSAAN','33 LAKH DOLLAR',.85)
def press(w,a,b=None):
    def g(t,d):
        h=hold(t); im=post(BP('sb'),lambda c:None); im=Fg(im,lambda c:([PER(c,w,X(1056,594),X(1330,1790),X(.95,.92),h,0,**a)],b and PER(c,b[0],X(1750,960),X(1400,1830),X(.80,.60),h,-5,**b[1])),t)
        return post(im,lambda c:(TW.shp(TW.poly((X(760,300),X(930,1390)),(X(1352,888),X(930,1390)),(X(1290,830),X(1260,1800)),(X(822,360),X(1260,1800))),(176,104,60),14),[(TW.limb([(X(1056,594)+q*60,X(930,1390)),(X(1056,594)+q*40,X(840,1300))],14,(60,60,76),7),c.drawCircle(X(1056,594)+q*40,X(826,1286),30,P((60,60,76)))) for q in(-1,0,1)],[c.drawCircle((X(160,90)+i*371)%CW,X(160,640)+(i%3)*90,X(70,54),P(WH3,.9)) for i in range(6) if int(t*9+i*1.7)%4==0])),C5+(1.0+.02*t,)
    return g
S['3t']=press('bada',dict(hands=HAND['down'],eyes='dot',brow=-.5,mouth='flat',sweat=True))
S['g1']=lambda t,d:cu(t,'sb','bada',[('DOOSRI',W3,.35,210),('NAHI...',W3,.95,200)],hands='stop',brow=-.6,mouth='flat')
S['g1b']=lambda t,d:cu(t,'sr','bada',[('TEESRI',Y6,0,230),('PLATE!',Y6,.25,230)],lambda *a:None,hands='finger',brow=.9,mouth='flat',sh=.8)
S['b8']=lambda t,d:cu(t,'sm','boss',[('CHAUTHI',Y6,.3,210),('NE BHI.',W3,.65,210)],side=1,hands='finger',brow=-.9,mouth='sad',tilt=5)
S['3u']=lambda t,d:cu(t,BP('off',1056,594,1.1,4),'boss',[('SABAK!',GRT,.1,220)],hands='chin',brow=.3,eyes='dot',look=(0,-.8))
S['b9']=lambda t,d:cu(t,'sr','boss',[('KABHI',W3,.3,230),('NAHI.',Y6,.55,240)],hands='arms',brow=1.,mouth='flat')
# ======== 4 shrimp
@sh('4a')
def _(t,d): return obj(t,'sg',lambda c,t:(cal(c,CW/2,X(640,1160),X(1.6,1.4),8*math.sin(t*9)*math.exp(-3*t),'SAAL','2004' if 0 else '',None,pop(t,0,.15)),T_('2004',CW/2,X(740,1235),X(180,156),DK_),bt(c,'AGLE HI SAAL',CW/2,X(170,620),X(150,130),Y6,18,pop(t,.02,.16),-2)))
shp_=lambda c,x,y,k,t:shf(c,x,y,k*2.0,10*math.sin(t*6),(-.8,0))
S['b10']=lambda t,d:cu(t,'so','boss',[('JHEENGA!',Y6,.9,210)],lambda c,x,y,k,t:t>.8 and shp_(c,x,y,k*pop(t,.85,.2),t),hands='up' if t>.9 else 'point',brow=.4)
S['m3']=lambda t,d:cu(t,BP('off',1056,594,1.2,6),'mgr',[('SIR...',W3,0,230)],side=1,hands=((-250,1090),(40,560)),brow=-.9,mouth='sad',tilt=-5)
S['b11']=lambda t,d:cu(t,'st','boss',[('SASTA',Y6,.2,240)],shp_,hands='point',brow=.3)
S['b11b']=lambda t,d:cu(t,'sg','boss',[('PET BHAR',W3,.1,210),('DEGA',Y6,.5,230)],side=1,hands=((-90,1060),(90,1060)),brow=.3)
@sh('4b')
def _(t,d):
    im,c=cu(t,'sb','boss',[('BOSS',W3,.7,230),('SAHI HAI',GRT,.95,210)],hands='arms',mouth='grin',brow=.3); return post(im,lambda c:t>.7 and halo(c,X(620,594),X(165,760),X(1.5,1.2),t)),c
S['4c']=lambda t,d:obj(t,'sy',lambda c,t:(sheet(c,X(640,594),X(610,960),X(1.15,1.0),[('JHEENGA',130,DK_),('UNLIMITED',100,RED)],-4,pop(t,0,.2)),cal(c,X(1480,594),X(620,1420),X(1.3,.8),5,'THODE','DIN',None,pop(t,.5,.2))))
S['4d']=lambda t,d:run_(t,'ext',[('BHAAGO!',Y6)])
S['4f']=lambda t,d:cu(t,DIN(1.25,1056,6),'wt',[('EK',W3,.5,220),('TARKEEB...',Y6,.8,190)],hands=((-250,1090),(190,740)),brow=.5,mouth='grin',look=(0,0))
S['4g']=lambda t,d:obj(t,DIN(1.4,1056,8),lambda c,t:(tab(c,X(800,1200)),[shf(c,X(560,300)+i*X(500,300),X(800,1180)+12*math.sin(t*8+i),X(1.7,1.1),0,(math.sin(t*6),.3),-1) for i in range(3)],bt(c,'JHEENGE SE PEHLE',CW/2,X(200,620),X(150,110),W3,18,pop(t,.02,.2))))
S['4h']=lambda t,d:obj(t,DIN(1.4,1056,8),lambda c,t:(tab(c,X(800,1200)),basket(c,CW/2,X(900,1330)-X(500,400)*(1-eo(t/.2)),X(2.1,1.9),t),bt(c,'GARAM BISCUIT!',CW/2,X(190,620),X(160,130),Y6,20,pop(t,.1,.2),-2)),sh=.7)
def serve(n): return lambda t,d:two(t,DIN(1.05),('gr',dict(mouth='grin' if n==1 else 'flat',eyes='dot' if n==1 else 'big',brow=.2 if n==1 else -.8)),('wt',dict(hands=((-330,720+20*math.sin(t*9)),(250,1090)),mouth='smile',talk=tk())),lambda c,t:([biscuit(c,X(900,470)+(i%3)*X(140,100),X(1020,1430)-(i//3)*X(80,60)-X(300,200)*(1-eo((t-.04*i)/.2)),X(.95,.7)) for i in range(4 if n==1 else 11)],bt(c,'AUR LIJIYE!',CW/2,X(190,620),X(170,140),Y6,20,pop(t,0,.18),2*(-1)**n)))
S['w2']=serve(1); S['w3']=serve(2); S['c5']=EA('din')
S['c6']=lambda t,d:cu(t,DIN(1.25,1056,6),'gr',[('PET BHAR',W3,0,210),('GAYA',Y6,.35,240)],hands=((-170,1080),(170,1080)),eyes='sad',brow=-.9,mouth='sad',tilt=8,tb=False,s=1.06)
S['b12']=lambda t,d:cu(t,'sy','boss',[('BADHIYA!',Y6,0,220)],side=1,hands='up',brow=.5,wob=4.)
@sh('4i')
def _(t,d):
    u=eo(t/.9); return obj(t,'sp',lambda c,t:(c.drawCircle(CW/2,X(640,1130),X(360,330),P((90,96,130))),c.drawCircle(CW/2,X(640,1130),X(360,330),TW.ln(20)),c.drawCircle(CW/2,X(640,1130),X(280,250),TW.ln(10)),G(c,CW/2,X(640,1130),X(1.,.9),220*u),[TW.limb([(0,0),(210*math.cos(a),210*math.sin(a))],34,(255,206,60),10) for a in np.arange(5)*1.2566],c.drawCircle(0,0,60,P((255,206,60))),c.drawCircle(0,0,60,TW.ln(11)),c.restore(),bt(c,'UNLIMITED KA RAAZ',CW/2,X(160,620),X(150,110),Y6,20,pop(t,.5,.2))))
def raaz(n):
    def f(c,t):
        for i in range(n): x,y=X((400+i*656,610),(594,760+i*330)); k=pop(t,.02,.2) if i==n-1 else 1.; card(c,x,y,X(560,820),X(560,290),((60,170,110),(255,150,50),(60,130,220))[i],'',10,W3,k,(-2,1,2)[i]); k>.05 and ((shrimp(c,x-X(0,270),y-X(90,0),X(1.5,1.)*k,0) if i==0 else biscuit(c,x-X(0,270),y-X(80,0),X(1.7,1.2)*k) if i==1 else cal(c,x-X(0,270),y-X(90,0),X(.62,.42)*k,4,'DIN','5')),bt(c,('SASTA','BHARA PET','THODE DIN')[i],x+X(0,110),y+X(200,30),X(96,84),Y6 if i==n-1 else W3,16,k)); badge(c,x-X(230,370),y-X(230,100),str(i+1),(40,30,70),X(54,48),k)
    return lambda t,d:obj(t,'sp',f,sh=.6)
S['4j']=raaz(1); S['4k']=raaz(2); S['4l']=raaz(3)
@sh('4m')
def _(t,d): yr=int(min(2022,2004+18*min(1,t/1.3))); return obj(t,'st',lambda c,t:(bt(c,str(yr),CW/2,X(760,1180),X(480,360),W3,32,1.,2*math.sin(t*20)),bt(c,'18 SAAL CHALA',CW/2,X(250,620),X(150,130),Y6,18,pop(t,.3,.2))))
S['4n']=lambda t,d:cu(t,'beach','boss',[('SUKOON',W3,.1,210)],lambda c,x,y,k,t:[dcoin(c,x+(i%3-1)*X(190,120),y+X(260,200)-(i//3)*X(110,80),k*.38,0.4) for i in range(9)],hands='head',mouth='grin',eyes='dot',tilt=5)
# ======== 5 forever
S['5a']=lambda t,d:obj(t,'sm',lambda c,t:(bt(c,'2023',CW/2,X(760,1160),X(560,400),W3,34,pop(t,.35,.25),3),[shf(c,X(280,220)+i*X(1550,750),X(960,1420)-abs(math.sin(t*7+i))*80,X(1.5,1.1),0,(0,0)) for i in(0,1)]))
S['5b']=lambda t,d:cu(t,BP('off',1056,594,1.15,5),'boss2',[('NAYA',W3,.2,230),('BOSS',Y6,.4,240)],hands='arms',mouth='grin',brow=.5,dy=int(500*(1-eo(t/.25))))
@sh('5c')
def _(t,d): return cu(t,BP('off',1056,594,1.15,5),'boss2',[('PURANI',W3,.25,200)],lambda c,x,y,k,t:(c.drawOval(R(x-X(430,250),y-X(260,210),X(860,500),X(580,440)),P(W3)),c.drawOval(R(x-X(430,250),y-X(260,210),X(860,500),X(580,440)),TW.ln(14)),[chair(c,x+(i-1)*X(240,140),y+X(210,150),k*.62) for i in range(3)]),hands='chin',look=(.8,-.5),mouth='smile')
S['b13']=WISH('boss2','sp')
@sh('5d')
def _(t,d):
    e=1.0; im,c=obj(t,'sr',lambda c,t:(sheet(c,CW/2,X(640,1130),X(1.35,1.35),[('JHEENGA',130,DK_),('THODE DIN' if t<e+.25 else 'HAMESHA!',150,RED if t>e else (30,110,190))],2*math.sin(t*3)),e-.15<t<e+.25 and xout(c,CW/2,X(700,1200),X(300,300),pop(t,e-.15,.12)),bt(c,'HAR DIN!',CW/2,X(170,620),X(180,150),Y6,22,pop(t,e+.25,.2),-3))); return shake(im,.9*math.exp(-8*max(0,t-e-.2))*(t>e+.2),t),c
S['5e']=lambda t,d:obj(t,'sy',lambda c,t:(bt(c,'$20',CW/2,X(780,1180),X(620,480),RDT,36,pop(t,0,.2),-4),bt(c,'JITNA CHAHO KHAO',CW/2,X(1010,1440),X(110,100),W3,16,pop(t,.35,.2))),sh=.8)
S['m4']=lambda t,d:cu(t,BP('off',1056,594,1.2,6),'mgr',[],lambda c,x,y,k,t:(G(c,x,y,k*.9,5*math.sin(t*3)),TW.box(-240,-260,480,560,W3,14,8),c.drawRect(R(-200,-220,400,390),P((120,200,240))),crabi(c,0,10,1.3),T_('2003',0,260,80,RED),c.restore()),hands=((-250,1090),(330,800)),brow=-.9,sweat=True,mouth='flat')
S['b14']=lambda t,d:cu(t,'sb','boss2',[('KAUN SA',W3,0,210),('KEKDA?',Y6,.25,230)],side=1,hands='stop',eyes='dot',brow=.1,look=(0,-.6),mouth='flat')
S['5f']=lambda t,d:run_(t,'ext',[('LOG AAYE',W3)],3,760)
S['5g']=lambda t,d:run_(t+1.,'ext',[('AUR AAYE!',Y6)],7,1000)
def crowd(t,night=True,f=None,still=False,bm='flat',z=.02,bh=None,txt=True):
    h=hold(t) if not still else 0.; im=DIN(1.0,1056,2.5,'dn' if night else 'din'); W='gr gr2 gr3 gr4 gr5'.split()
    rows=X([((1010,.50),(200,600,1512,1912)),((1330,.66),(190,690,1422,1922))],[((1480,.46),(150,1040)),((1790,.56),(190,594,1000))])
    g=lambda c,y,s,xs,r:[PER(c,W[(i*2+r)%5],x,y-(0 if still else 14*abs(math.sin(h*6+i))),s,h+i,(-3,2,3,-2)[i%4] if not still else 0,hands=HAND['finger'] if f=='ek' else HAND['down'],eyes='dot',look=(0,0),brow=.1,mouth='smile',talk=tk() if f=='ek' else False) for i,x in enumerate(xs)]
    (y,s),xs=rows[0]; im=Fg(im,lambda c:(g(c,y,s,xs,0),PER(c,'boss2',CW/2,X(1190,1560),X(.78,.66),h,0,eyes='big',look=(math.sin(h*4) if not still else 0,.1),brow=-1. if bm!='grin' else .4,mouth=bm,hands=HAND[bh or 'down'])),t); (y,s),xs=rows[1]; im=post(im,lambda c:tab(c,X(1000,1440))) if not VERT else im; n=N[0]; N[0]=n+500; im=Fg(im,lambda c:g(c,y,s,xs,1),t); N[0]=n
    return im
@sh('5h')
def _(t,d): return post(crowd(t,False,bm='grin',bh='up'),lambda c:bt(c,'AUR BAITH GAYE',CW/2,X(150,600),X(130,120),W3,18,pop(t,.25,.2))),C5+(1.0+.02*t,)
S['5i']=lambda t,d:cu(t,DIN(1.2,1056,6),'lady',[('4.5 GHANTE',Y6,.5,170)],lambda c,x,y,k,t:clk(c,x,y+X(60,0),X(260,190),t,130),hands=((-60,800),(330,760)),eyes='dot',mouth='drool' if int(t*5)%2 else 'smile',tb=True)
@sh('5j')
def _(t,d): u=min(1,t/1.1); return cu(t,DIN(1.2,1056,6),'lady',[('108!' if t>1.15 else str(int(108*u)),Y6,0,300)],lambda c,x,y,k,t:[shrimp(c,x+((i*53)%9-4)*X(66,42),y+X(390,300)-(i//7)*X(74,60),k*.42,(i*47)%60-30) for i in range(int(49*u)+1)],hands='up',mouth='grin',tb=True,sh=.3)
S['w4']=lambda t,d:cu(t,'sy','wt',[('GARV HAI!',Y6,.5,200)],lambda c,x,y,k,t:(TW.shp(TW.poly((x-60*k,y-200*k),(x+60*k,y-200*k),(x+20*k,y),(x-20*k,y)),(226,60,60),10),c.drawCircle(x,y+70*k,120*k,P((255,206,60))),c.drawCircle(x,y+70*k,120*k,TW.ln(14)),T_('108',x,y+106*k,100*k,DK_)),hands=((-250,1090),(60,900)),eyes='sad',brow=-.7)
S['b15']=lambda t,d:cu(t,'dk','boss2',[('MUJHE',W3,0,220),('NAHI.',RDT,.3,240)],side=1,hands='arms',brow=.9,mouth='flat',look=(0,0))
@sh('5k')
def _(t,d): return cu(t,'sy','boss2',[('ICHCHA',W3,.9,210),('POORI!',Y6,1.3,230)],hands='up',mouth='grin',eyes='big',look=(0,-.7),brow=.5,back=lambda c,x,y,k,t:[c.drawLine(X(620,594),X(560,1150),X(620,594)+2400*math.cos(a+t*.3),X(560,1150)+2400*math.sin(a+t*.3),TW.ln(60,(255,250,200))) for a in np.arange(12)*.5236])
@sh('5l')
def _(t,d):
    st=t>B('5l')-A('5l')+.15; return post(crowd(t,bm='grin' if not st else 'smile',bh='up' if not st else 'down',still=st),lambda c:not st and bt(c,'HOUSE FULL!',CW/2,X(150,600),X(170,150),Y6,20,pop(t,.5,.2),-2)),C5+(1.0+(.02*t if not st else .03+.10*eo((t-1.4)/1.5)),)
S['5m']=lambda t,d:cu(t,BP('dn',1056,594,1.2,7),'boss2',[('KOI UTHA',W3,.1,200),('HI NAHI',RDT,.6,210)],hands='down',eyes='big',look=(math.sin(hold(t)*7),.1),brow=-1.,mouth='flat',sweat=True,sh=0)
S['c7']=lambda t,d:(post(crowd(t,f='ek',bm='O',bh='head'),lambda c:bt(c,'EK AUR!',CW/2,X(160,600),X(210,190),Y6,24,pop(t,0,.15),-2)),C5+(1.03,))
# ======== 6 bill
def daam(a,b,e):
    def g(t,d): im,c=obj(t,'sb',lambda c,t:(sheet(c,CW/2,X(665,1130),X(1.14,1.4),[('JHEENGA',130,DK_),(a if t<e else b,300,RED)],3*math.sin(t*5)),bt(c,'DAAM UPAR',CW/2,X(170,620),X(150,140),Y6,18,pop(t,e,.2),-2))); return shake(im,.8*math.exp(-8*max(0,t-e))*(t>e),t),c
    return g
S['6a']=daam('$20','$22',.95); S['6b']=daam('$22','$25',.35); S['c8']=EA('so',tb=False); S['c9']=lambda t,d:cu(t,'so','gr',[('EK',W3,0,300),('AUR.',Y6,.1,300)],hands='finger',s=1.35,dy=300)
S['6c']=loss('3 MAHINE KA NUKSAAN','1.1 CRORE DOLLAR',1.5,who='boss2')
S['6d']=lambda t,d:obj(t,BP('exn'),lambda c,t:(bld(c,X(1056,594),X(1050,1440),X(1.15,1.05),'RED LOBSTER',(0,.9),-3),G(c,CW/2,X(760,1200),pop(t,.75,.16),-8),TW.box(-470,-110,940,220,(226,40,50),16,20),T_('DIWALIYA',0,62,180,W3,860),c.restore()),z=.03)
S['b16']=lambda t,d:cu(t,'sr','boss2',[('JHEENGE',W3,.2,200)],lambda c,x,y,k,t:shf(c,x,y+X(60,0),k*1.9,-8,(-1,-.2),-1),hands='point',brow=1.,mouth='flat',sh=.9)
S['6e']=lambda t,d:obj(t,'st',lambda c,t:(shf(c,CW/2,X(720,1200),X(4.0,3.2),4*math.sin(t*6),(0,-.3),-1),halo(c,CW/2+X(180,140),X(290,860),X(1.5,1.2),t),bt(c,'SIRF MERI GALTI NAHI',CW/2,X(170,620),X(140,100),W3,18,pop(t,.1,.2))))
@sh('6f')
def _(t,d):
    e=1.55; return obj(t,BP('ext'),lambda c,t:(bld(c,X(1056,594),X(830,1180),X(.82,.85),'RED LOBSTER',(0,.9 if t>e else 0)),TW.shp(TW.poly((X(500,110),X(820,1170)),(X(1612,1078),X(820,1170)),(X(1530,1010),X(1040,1420)),(X(590,180),X(1040,1420))),(150,100,60),15),T_('ZAMEEN',CW/2,X(960,1320),X(110,100),W3),G(c,X(1560,900),X(900,1330),X(1.,.8)*pop(t,e,.18),-12),TW.box(-230,-80,460,160,Y6,14,14),T_('BIK GAYI',0,38,104,RED,420),c.restore()),z=.02)
S['6g']=lambda t,d:two(t,BP('ext',1056,594,1.1,4),('boss2',dict(eyes='big',brow=-.9,mouth='flat',hands='down',sweat=True)),('malik',dict(hands=((-350,800+14*math.sin(t*8)),(250,1090)),mouth='grin',brow=.5)),lambda c,t:bt(c,'KIRAYA DO!',CW/2,X(190,620),X(180,140),Y6,20,pop(t,.9,.2),-2),ta=False)
S['6h']=lambda t,d:cu(t,'sg','malik',[('1 SAAL',W3,.1,220),('KA',W3,.4,200)],hands='finger',mouth='grin',brow=.4)
S['6i']=loss('KIRAYA','19 CRORE DOLLAR',.25,who='boss2')
S['b17']=lambda t,d:cu(t,'dk','boss2',[('SASTA',Y6,.55,220)],lambda c,x,y,k,t:shf(c,x,y+X(40,0),k*1.5,6*math.sin(t*5),(-1,0)),hands='chin',brow=-.9,mouth='sad')
# ======== 7 one more
S['7a']=lambda t,d:cu(t,BP('off',1056,594,1.15,5),'boss3',[('EK AUR',Y6,.15,230),('NAYA BOSS',W3,.55,200)],hands='down',mouth='grin',brow=.3,dy=int(600*(1-eo(t/.25))))
S['7b']=press('boss3',dict(hands=HAND['down'],eyes='dot',look=(0,0),brow=.1,mouth='smile'))
S['c10']=lambda t,d:cu(t,'so','gr',[('JHEENGA',Y6,.4,200),('WAPAS?',W3,.8,220)],hands='finger',eyes='big',brow=-.6,mouth='flat')
S['b18']=lambda t,d:cu(t,'sb','boss3',[('NAHI.',W3,0,290)],side=1,hands='stop',brow=.5,mouth='flat',sh=.8)
S['b18b']=lambda t,d:cu(t,'sb','boss3',[('HISAAB',Y6,.25,190)],lambda c,x,y,k,t:(G(c,x,y+X(50,0),k*.72,6),TW.box(-230,-280,460,600,(70,76,100),14,26),TW.box(-180,-230,360,120,(190,230,190),10,10),T_('3',130,-140,90,DK_),[TW.box(-180+i*125,-80+j*125,108,104,(240,240,246),8,14) for i in range(3) for j in range(3)],c.restore()),hands='point',brow=.4,mouth='smile')
@sh('7c')
def _(t,d):
    h=hold(t); im=Fg(BP('ext',1056,594,1.1,3),lambda c:[PER(c,'gr gr3 gr4 gr5'.split()[i],X(300,180)+i*X(500,410),X(1330,1720)-30*abs(math.sin(h*8+i)),X(.78,.60),h+i,0,hands=HAND['finger'],eyes='big',look=(0,-.3),brow=.6,mouth='open',talk=True) for i in range(X(4,3))],t); return post(im,lambda c:[(TW.limb([(X(300,180)+i*X(500,410)+X(250,100),X(760,1290)),(X(300,180)+i*X(500,410)+X(250,100),X(420,960))],20,(190,120,60),9),card(c,X(300,180)+i*X(500,410)+X(215,20),X(330,830)-20*abs(math.sin(t*8+i)),X(390,300),X(190,160),W3,'JHEENGA!',X(70,60),RED,1.,(-5,4,-3,5)[i])) for i in range(X(4,3))]),C5+(1.02,)
@sh('7d')
def _(t,d):
    e=2.0; im,c=obj(t,'sg',lambda c,t:(cal(c,X(560,594),X(620,870) if not VERT else 870,X(1.45,.95),-4,'APRIL','2026' if 0 else '',None,pop(t,0,.2)),T_('2026',X(560,594),X(700,930),X(162,106),DK_),sheet(c,X(1480,594),lerp(X(1700,2300),X(620,1370) if VERT else 620,eo((t-e+.2)/.25)),X(1.1,.72),[('JHEENGA',130,DK_),('UNLIMITED',100,RED)],4),bt(c,'WAPAS!',X(1480,594),X(190,620),X(190,170),Y6,22,pop(t,e+.1,.2),-3))); return shake(im,.8*math.exp(-8*max(0,t-e))*(t>e),t),c
S['7e']=lambda t,d:obj(t,'sy',lambda c,t:(sheet(c,CW/2,X(590,1060),X(1.2,1.2),[('JHEENGA',130,DK_),('UNLIMITED',100,RED)],-2),[card(c,x,y,X(640,760),X(190,190),col,w,X(110,110),W3,pop(t,a,.2),r) for x,y,col,w,a,r in((X(500,560),X(900,1330),(60,130,220),'THODE DIN',.1,-5),(X(1560,640),X(330,760),(226,50,56),'MEHNGA',1.15,5))]))
S['7f']=lambda t,d:run_(t,'ext',[('PHIR DAUDE!',Y6)],6,950)
@sh('7h')
def _(t,d): return obj(t,'dk',lambda c,t:(cal(c,CW/2,X(650,1140),X(1.9,1.6)*(1+.06*t),0,'AUGUST','',None,pop(t,.45,.2)),t>.45 and [T_('?',CW/2,X(820,1290),X(320,280),RED)]),z=.06)
@sh('b19')
def _(t,d):
    e=B('b19')-A('b19')+.55; h=hold(t); im=DIN(1.15,1056,5); im=Fg(im,lambda c:PER(c,'boss3',X(620,594),X(1560,1930),X(1.28,1.10)*(1+.06*math.exp(-9*t)),h,-4,hands=HAND['finger'],eyes='dot',look=(.1,0),brow=.5,mouth='smile' if t<e-.2 else 'grin',talk=tk()),t)
    def o(c):
        if t<e or not VERT: bt(c,'EK',X(1480,594),X(430,620),X(260,0) or 150,W3,22,pop(t,0,.15) if t<e else 0) if not VERT else bt(c,'EK AUR.',594,620,200,Y6,22,pop(t,0,.15)); not VERT and t<e and bt(c,'AUR.',1480,720,300,Y6,24,pop(t,.14,.15),2)
        if t>=e: G(c,X(1480,594),X(470,620),X(1.,1.05)*pop(t,e,.25),-2); TW.box(-470,-170,940,340,Y6,15,34); T_('Aap kitni plate khaate?',0,-34,76,DK_,880); T_('Comment karo',0,92,92,RED); c.restore()
    return post(im,o),C5+(1.0+.01*t,)

def split(l,e,f2):
    f1=S[l]
    def g(t,d):
        if t<e: return f1(t,e)
        n=N[0]; N[0]=n+1000
        try: return f2(t-e,d-e)
        finally: N[0]=n
    S[l]=g
def zoom(l,e,z,foc):
    f1=S[l]; S[l]=lambda t,d:((lambda q:(q[0],q[1] if (t<e or VERT) else (foc[0],foc[1],z*q[1][2])))(f1(t,d)))
split('1c',1.5,lambda t,d:cu(t,'sr','boss',[('COMPANY',W3,.05,200),('GHAATE MEIN',RDT,.2,190)] if VERT else [('GHAATA!',Y6,.05,250)],side=1,hands='head',eyes='big',brow=-1.,mouth='O',sweat=True,sh=.8))
split('1f',1.5,lambda t,d:cu(t,'sp','boss',[('KAMAI',W3,0,230),('KAISE?',Y6,.2,240)],lambda *a:None,hands='chin',brow=.5,mouth='smile',look=(.5,-.6)) if 0 else cu(t,'sp','boss',[('KAMAI',W3,0,230),('KAISE?',Y6,.2,240)],hands='chin',brow=.5,mouth='smile',look=(.5,-.6)))
_5k=S['5k']; S['5k']=lambda t,d:cu(t,'sb','boss2',[('AAKHIR...',W3,.1,200)],side=1,hands='chin',eyes='dot',look=(0,-.8),mouth='smile'); split('5k',1.15,lambda t,d:_5k(t+.9,d))
split('6c',1.35,lambda t,d:loss('NUKSAAN','1.1 CRORE DOLLAR',.1,who='boss2')(t,d)); _s6=S['6c']; S['6c']=lambda t,d:cu(t,'sb','mgr',[('3 MAHINE',W3,.05,210),('BAAD...',Y6,.4,220)],side=1,hands='chin',brow=-.9,mouth='flat',sweat=True) if t<1.35 else _s6(t,d)
split('6f',1.5,lambda t,d:cu(t,'sg','malik',[('ZAMEEN',W3,0,210),('BIK GAYI!',Y6,.3,200)],hands='up',mouth='grin',brow=.4))
split('7d',1.9,lambda t,d:cu(t,'sy','gr',[('WAPAS',W3,0,230),('AA GAYA!',Y6,.25,220)],hands='up',eyes='big',mouth='grin',brow=.5,sh=.8))
split('2e',1.1,lambda t,d:cu(t,'dk','boss',[('BAS EK',W3,0,210),('CHEEZ.',Y6,.2,220)],hands='finger',brow=.2,mouth='flat'))
split('7e',1.15,lambda t,d:cu(t,'so','gr3',[('MEHNGA!',RDT if 0 else W3,.1,210)],hands='head',eyes='big',brow=-.9,mouth='O'))
split('3h',1.35,lambda t,d:cu(t,'sr','mgr',[('BAHUT',W3,0,220),('MEHNGA!',Y6,.2,210)],hands='head',eyes='big',brow=-1.,mouth='O',sweat=True))
zoom('5i',1.1,1.14,X((.62,.42),(.5,.45))); zoom('2g',1.35,1.22,X((.5,.56),(.5,.55))); 
# ------------------------------------------------ order, captions
miss=[l for l in LAB if l not in S]; miss and print('MISSING',miss)
def wr(l,f):
    def g(t,d): T0[0]=max(0,(0 if l=='1a' else A(l)-.07)+t); CUR[0]=l; return f(t,d)
    g.__name__='s'+l; return g
SC=[(0 if i==0 else A(l)-.07,wr(l,S[l])) for i,l in enumerate(LAB) if l in S]; SL=[l for l in LAB if l in S]
SOFT={SL.index(k) for k in('2a','4a','5a')}; TAGD={}; EXA=set()
_tg={'2b':'America','3t':'2003','4m':'2004 se 2022','6d':'2024'}; TAGS={SL.index(k):v for k,v in _tg.items()}
CP=dict(zip(LAB,['America ka |ek restaurant.','Ek aadmi |teesri plate| mangaata hai.','"Ek |aur."','Aur is table par, |company ghaate mein.','"Kya?!"','Yahan khaana |unlimited| hai.','|Jitna chaho, khao.','To unlimited khaane se |restaurant kamata kaise hai?','Aur ye wala |phansa kaise?',
'Saal |2003.','Ye hai |Red Lobster.','Kareeb |700 restaurant.','|Machhli, jheenga, kekda.','Aur boss ko bas |ek cheez| chahiye.','"Saari kursiyan |bhar do."','To ek |offer| banta hai.','|23 dollar| do, kekda |jitna chaho khao.','Office mein kuch log |dar jaate hain.','"Log bahut |kha gaye to?"','"Koi kitna kekda |kha lega?"',
'|Pehli| plate.','Company |kamati hai.','"Badhiya."','|Doosri| plate.','Ab bhi |theek hai.','"Badhiya."','|Teesri| plate.','"Ruko."','"Ek |aur."','Teesri se aage,','|har plate ghaata| hai.','Kyunki us saal |kekda bahut mehnga| hai.','Aur offer banaate samay,','ye |kisi ne socha hi nahi.','"Kisi ne |nahi?"','"Ab |socha."','|Doosri| museebat.','Kekda |jaldi nahi| khaya jaata.','Pehle |todo.','Phir |nikalo.','Phir |khao.','Log |ghanton| baithe rehte hain.','"Table |khaali hogi?"','"Ek |aur."','"Nahi |hogi."','Boss daam |5 dollar| badha deta hai.','"Theek hai."','"Ek |aur."','7 hafte mein, |offer band.','Nuksaan, |33 lakh dollar.','Phir |bade boss| khud maante hain.','"Dard |doosri| plate ne nahi diya."','"|Teesri| ne diya."','"Aur |chauthi ne."','|Sabak| mil gaya.','"Ab |kabhi nahi."',
'|Agle saal.','"Is baar, |jheenga!"','"Sir..."','"Jheenga |sasta| hai."','"Aur |pet bhi bharta| hai."','Aur is baar, |boss sahi hai.','Offer |thode din| ke liye aata hai.','Log |daudkar| aate hain.','Phir |offer band.','Waiter bhi |ek tarkeeb| jaante hain.','Jheenge se pehle,','|garam biscuit.','"Aur |lijiye."','"Ek |aur."','"Aur |lijiye."','"Pet |bhar gaya."','"Badhiya!"','Yahi hai |unlimited ka raaz.','|Sasta| khaana,','|bhara pet,','aur |thode din.','Kareeb |18 saal| tak,','ye |chalta rehta| hai.',
'Phir aata hai |2023.','Boss |naya| hai.','Ichcha |purani| hai.','"Saari kursiyan |bhar do."','Wo offer ko |hamesha ke liye| kar deta hai.','|20 dollar| mein.','"Sir, wo |kekde wali baat..."','"Kaun sa |kekda?"','Log |aate hain.','|Aur| aate hain.','Aur |baith jaate hain.','Ek aurat |saadhe 4 ghante| mein,','|108 jheenge| khaati hai.','"Humein aap par |garv hai."','"Mujhe |nahi hai."','Aur aakhir, boss ki |ichcha poori| ho jaati hai.','|Saari kursiyan| bhar gayin.','Aur |koi uth nahi raha.','"Ek |aur."',
'Daam 20 se |22| hota hai.','"Ek |aur."','Phir |25.','"Ek |aur."','3 mahine ka nuksaan, |1 crore 10 lakh dollar.','Agle saal, |company diwaliya.','"Sab |jheenge ki galti| hai!"','|Sirf| jheenge ki nahi.','Saalon pehle, restaurants ki |zameen bech di| gayi thi.','Ab usi zameen ka |kiraya| dena padta hai.','Ek saal ka,','|19 crore dollar.','"Jheenga to |sasta nikla."',
'Phir ek aur |naya boss| aata hai.','Sab |ek hi baat| poochhte hain.','"Unlimited jheenga |wapas aayega?"','"Nahi."','"Mujhe |hisaab aata hai."','Log |maangte| rehte hain.','Aur April 2026 mein, |offer wapas aa jaata hai.','Thode din ke liye, aur |mehnge daam| par.','Log |daudkar| aate hain.','Phir |offer band.','Aur phir, |August mein,','"Ek |aur."']))
assert len(CP)==len(LAB) and CP['b19']=='"Ek |aur."',(len(CP),len(LAB))
CAP=[(l,CP[l]) for l in LAB]; CT=[max(0,A(l)-.05) for l in LAB]+[VEND+.35]; CE=[B(l)+.30 for l in LAB]
_M=open('/home/claude/studio/projects/map-ink/film_m.py').read(); i_=_M.index('def idx(t)'); _o="if i==0: out2(c,'m3',650,214,100,WH3,10); out2(c,'m4',650,368,138,(255,216,40),13)"; assert _o in _M
FR=_M[i_:].replace(_o,"if t<1.6: out2(c,'h1',960,200,120,WH3,13); out2(c,'h2',960,372,140,(255,216,40),15)").replace("t<CT[j+1]-.02:","t<min(CT[j+1]-.02,CE[j]+(.0 if 1 else 0)):")
if ARG[0].endswith('film_p.py') or ARG[1:2]==['none']: exec(FR if ARG[1:2]!=['none'] else FR.split("if __name__=='__main__':")[0])
