exec(open('kit_s.py').read()); exec(open('frames_d.py').read().split("exec(open('frames_s.py').read().split(\"if __name__=='__main__':\")[0])")[1].split("if __name__=='__main__':")[0])
_S=open('../sea-ink/film_s.py').read(); exec(_S[_S.index('def big('):_S.index('def rush(')]); C5=(.5,.5); D2=lambda a,b:A(a)-A(b)
AL=json.load(open('work/align.json')); A=lambda i:AL[i][1]; VEND=165.03; DUR=VEND+3.0; FPS=24
def night_(w,h):
    s=skia.Surface(w,h); c=s.getCanvas(); TW.use(c); grad(c,w,h,[(26,26,84),(44,52,140),(84,70,170)]); r=np.random.default_rng(1); [c.drawCircle(x,y,q,P((255,250,214))) for x,y,q in zip(r.uniform(0,w,80),r.uniform(0,h,80),r.uniform(2,8,80))]; return finish(s)
PR.update(dk=lambda w,h:studio((58,48,110),w,h),sp=lambda w,h:studio((168,110,214),w,h),so=lambda w,h:studio((255,170,60),w,h),night=night_)
cv('caes','uncle',top=(250,250,246),hc=(120,84,50),hair='messy',sk=(240,190,150),leg=(240,190,150),mous=0); cv('greg','uncle',top=(250,250,246),leg=(250,250,246),hc=(236,236,236),sk=(244,200,170),hair='bald',mous=0)
cv('brit','uncle',top=(52,56,92),leg=(60,60,80),hc=(130,70,40),hair='messy',sk=(250,206,176)); cv('swed','boy',top=(250,206,60),leg=(40,90,170),cap=(40,90,170),sk=(250,212,184)); cv('brid','girl',top=(255,250,250),hc=(230,180,90),sk=(250,212,184)); cv('groom','boy',top=(48,52,84),cap=(48,52,84),sk=(250,212,184)); cv('eth','boy',top=(90,180,90),cap=(250,206,60),sk=(140,90,60)); cv('nit','raju',top=(120,170,236)); cv('ny','girl',top=(255,170,190),hc=(60,40,34)); cv('ngu','uncle',top=(190,220,250),mous=1)
for q in('caes','greg'): C_[q].pop('mous',None)
Y6=(255,216,40); MD=lambda i,o=0:max(0,A(i)+o)
def bt(c,s,x,y,z,col=Y6,e=16,k=1.,r=0):
    m=2*min(x,CW-x)-X(60,70); z=min(z,m/(.70*len(s)))
    if not VERT: y=max(y,.92*z+62+(64 if x-.35*z*len(s)<380 else 0))
    big(c,s,x,y,z,col,e,k,r)
_cal=cal
def cal(c,x,y,s,r,top,main,sub=None,k=1.,col=RED,red=False):
    _cal(c,x,y,s,r,top,'',sub,k,col,red)
    if main and k>.02: G(c,x,y,s*k,r); T_(main,0,110,176,DK_,250); c.restore()
def laurel(c): [TW.shp(TW.sm([(q*x,y),(q*(x+20),y-34),(q*(x+56),y-44),(q*(x+34),y-4)]),(70,170,80),7,sh=False) for q in(-1,1) for x,y in((150,470),(176,420),(170,370),(130,330),(80,306))]
def zuch(c): TW.shp(TW.sm([(-170,420),(-140,320),(0,276),(140,320),(170,420),(0,390)]),(255,255,252),11,-12,-10); c.drawCircle(0,284,16,P((255,255,252))); c.drawCircle(0,284,16,TW.ln(8))
def bowl(c): TW.shp(TW.sm([(-160,400),(-160,280),(-80,200),(0,190),(80,200),(160,280),(160,400)]),(50,46,60),12,-16,-12); TW.shp(TW.sm([(-262,400),(0,366),(262,400),(250,440),(0,420),(-250,440)]),(50,46,60),12); 
def veil(c): TW.shp(TW.sm([(-214,460),(-170,330),(0,272),(170,330),(214,460),(120,370),(0,350),(-120,370)]),(255,255,255),10); [c.drawCircle(-120+i*60,356-12*(i in(1,2,3)),20,P((255,130,160))) for i in range(5)]
def cape(): c=TW.c; TW.shp(TW.sm([(-190,980),(-160,840),(-60,800),(0,840),(60,800),(160,840),(190,980),(0,1010)]),(206,44,56),11,-10,-10); c.drawLine(0,850,0,1000,TW.ln(8))
def toga(): TW.shp(TW.sm([(-190,900),(-120,820),(60,1000),(190,1130),(150,1170),(-60,1080)]),(206,60,90),10)
def Q(c,kind,x,y,s,h,hat=None,tilt=0,**k): P1(kind,x,y,s,h,**{**dict(legs=False,tilt=tilt),**k}); hat and hd(c,kind,x,y,s,h,tilt,hat)
def room(cx=1056,z=1.05,blur=5,n='bed',dim=1.): return BP(n,cx,594,z,blur,dim)
def zzz(c,x,y,t): [T_('Z',x+i*46+10*math.sin(t*2+i),y-i*62-((t*40)%30),50+i*20,W3) for i in range(3)]
def Fg(im,f,t,L='day',src=(1500,200),e=()): return fig(im,f,K_(t)+tuple(e),L,src,1700)
def lay_(c,al=1.,col=None): c.saveLayer(None,skia.Paint(ColorFilter=skia.ColorFilters.Blend(skia.Color(*col),skia.BlendMode.kSrcIn)) if col else skia.Paint(Alphaf=al))
def fly(c,t0,x,y,n,seed,s=.9):
    if t0<=0: return
    r=np.random.default_rng(seed); vx=r.uniform(-700,700); vy=r.uniform(-900,-400); page(c,x+vx*t0,y+vy*t0+700*t0*t0,s,r.uniform(-300,300)*t0,n)
def mini(c,x,y,s,t,look=(0,0),r=0): thief(c,x,y,s,t,1,False,r,look)
def face_(c,x,y,s,look=(0,0),m=1): [(c.drawCircle(x+q*34*s,y,24*s,P(W3)),c.drawCircle(x+q*34*s,y,24*s,TW.ln(6*s)),c.drawCircle(x+q*34*s+9*s*look[0],y+9*s*look[1],10*s,P(DK_))) for q in(-1,1)]; c.drawPath(TW.sm([(x-26*s,y+48*s),(x,y+(66 if m>0 else 36)*s),(x+26*s,y+48*s)],False),TW.ln(9*s))
def runl(c,x,y,s,ph,col=(60,50,80)): a=math.sin(ph*2*math.pi); [TW.limb([(x+q*44*s,y),(x+q*50*s+q*a*50*s,y+60*s),(x+q*44*s+q*a*90*s,y+120*s-20*s*max(0,q*a))],26*s,col,8*s) for q in(-1,1)]
def suraj(c,x,y,s,t,face=True): [c.drawLine(x+130*s*math.cos(a+t*.5),y+130*s*math.sin(a+t*.5),x+180*s*math.cos(a+t*.5),y+180*s*math.sin(a+t*.5),TW.ln(26*s,(200,110,20))) or c.drawLine(x+130*s*math.cos(a+t*.5),y+130*s*math.sin(a+t*.5),x+180*s*math.cos(a+t*.5),y+180*s*math.sin(a+t*.5),TW.ln(14*s,(255,214,60))) for a in np.arange(12)*math.pi/6]; c.drawCircle(x,y,112*s,P((255,200,50))); c.drawCircle(x,y,112*s,TW.ln(12*s)); face and face_(c,x,y-14*s,s,(.6,0))
def dharti(c,x,y,s,look=(0,0)): c.save(); c.clipPath(skia.Path().addCircle(x,y,90*s),True); c.drawCircle(x,y,90*s,P((50,150,224))); [c.drawPath(TW.sm([(x+a*s,y+b*s),(x+(a+50)*s,y+(b-26)*s),(x+(a+70)*s,y+(b+24)*s),(x+(a+20)*s,y+(b+44)*s)]),P((100,200,110))) for a,b in((-90,-40),(-10,-80),(10,30),(-60,50))]; c.restore(); c.drawCircle(x,y,90*s,TW.ln(11*s)); face_(c,x,y-8*s,.8*s,look)
def card(c,x,y,w,h,col,s,z,tc=W3,k=1.,r=0): 
    if k<.02: return
    G(c,x,y,k,r); TW.box(-w/2,-h/2,w,h,col,14,26); T_(s,0,z*.36,z,tc,w-50); c.restore()
def scis(c,x,y,s,op,r=0):
    G(c,x,y,s,r); [ (c.save(),c.rotate(q*op),c.drawPath(TW.poly((-20,0),(-10,-330),(20,-350),(24,0)),P((214,220,230))),c.drawPath(TW.poly((-20,0),(-10,-330),(20,-350),(24,0)),TW.ln(12)),TW.limb([(0,0),(-q*60,120)],36,(214,40,60),11),c.drawCircle(-q*74,180,54,TW.ln(44)),c.drawCircle(-q*74,180,54,TW.ln(26,(214,40,60))),c.restore()) for q in(-1,1)]; c.drawCircle(0,0,16,P(DK_)); c.restore()
def scroll(c,x,y,s,k=1.):
    if k<.02: return
    G(c,x,y,s*k); TW.box(-330,-300,660,620,(255,240,204),14,8); [TW.box(-370,q,740,70,(206,150,90),13,34) for q in(-340,290)]; c.restore()
def grid(c,cell='',hot=None,t=0):
    c.drawRect(R(-440,-300,900,600),P((250,252,250))); c.drawRect(R(-440,-300,900,64),P((40,150,90))); [c.drawLine(-440,-236+i*76,460,-236+i*76,TW.ln(4,(180,196,186))) for i in range(8)]; [c.drawLine(-430+i*215,-236,-430+i*215,300,TW.ln(4,(180,196,186))) for i in range(5)]
    [T_(q,-322+i*215,-182,40,(90,120,100)) for i,q in enumerate('ABCD')]
    if hot: c.drawRect(R(-215,-84,430,76*2),P((255,250,210))); c.drawRect(R(-215,-84,430,152),TW.ln(12,(40,150,90))); T_(hot,0,20,76,DK_,400)
def oldpc(c,x,y,s,t): G(c,x,y,s); TW.box(-260,-260,520,420,(226,214,186),14,26); TW.box(-206,-214,412,300,(24,50,40),11,20,False); T_('29 FEB',0,-90,84,(120,250,150),360); T_('1900',0,20,100,(120,250,150),360); TW.box(-320,180,640,110,(226,214,186),14,14); [TW.box(-290+i*72,204,56,24,(180,170,150),5,5,False) for i in range(8)]; [TW.box(-290+i*72,244,56,24,(180,170,150),5,5,False) for i in range(8)]; c.restore()
def folder(c,x,y,s,r=0,lab='FILE'): G(c,x,y,s,r); TW.shp(TW.poly((-110,-80),(-30,-80),(-6,-54),(110,-54),(110,80),(-110,80)),(255,200,70),11); T_(lab,0,32,54,DK_,190); c.restore()
def bagp(c,x,y,s,r=0): G(c,x,y,s,r); TW.limb([(-40,-70),(-34,-120),(34,-120),(40,-70)],16,(110,60,40),7); TW.box(-110,-72,220,160,(206,90,50),12,20); c.drawLine(-110,-6,110,-6,TW.ln(8)); TW.box(-20,-22,40,34,(255,210,70),7,6,False); c.restore()
def heart(c,x,y,s,col=(240,70,100)): G(c,x,y,s); TW.shp(TW.sm([(0,60),(-70,-6),(-60,-60),(-20,-64),(0,-34),(20,-64),(60,-60),(70,-6)]),col,9,-6,-6); c.restore()
def steamcup(c,x,y,s,t): cup(c,x,y,s,t); steam(c,x,y-150*s,s,t)
MK=lambda h,x,y,s,**k:lambda c:Q(c,'malik',x,y,s,h,**k)
# 0 soya / utha
def s00(t,d):
    h=hold(t); b=D2(6,0)-.05; e=D2(9,0)-.05; wk=t>b; im=room(1056,1.05,5,'bed' if wk else 'bedn'); cx,cy=X((1540,430),(880,1085)); x,y,s=X((560,1440,.80),(370,1850,.80)); up=eo((h-b)/.2) if wk else 0
    im=Fg(im,lambda c:Q(c,'nit',x,y+40*(1-up),s,h,nightcap,tilt=9 if not wk else -4,blink=True if not wk else False,eyes='dot' if h<e else 'big',look=(.9,-.2) if wk else (0,0),brow=-1. if h>e else 0,mouth='flat' if not wk else 'smile' if h<e else 'O',hands=((-240,1090),(240,1090)) if h<e else ((-280,820),(290,800))),t,'day' if wk else 'dim',(1500,200),(wk,))
    def o(c):
        bed(c,CW,y-X(370,300)); not wk and zzz(c,x+X(240,220),y-X(960,900)*1.0,t); n='15' if t>e else '4'; k=1-.0*t; q=math.exp(-7*max(0,t-e))*(t>e); cal(c,cx,cy,X(1.55,1.08)*(1+.25*q),3*math.sin(t*2)+10*q,'OCTOBER','',None,1.); big(c,n,cx,cy+X(70,60),X(230,170),RED if n=='15' else DK_,3)
        if wk and t<b+.25: c.drawColor(skia.Color(255,250,220,int(220*(1-(t-b)/.25))))
    return shake(post(im,o),.6*math.exp(-7*max(0,t-e))*(t>e),t),C5+(1.0+.012*t,)
# 1 beech ke 10 din gayab
def s01(t,d):
    b=D2(14,12)-.05; e=D2(16,12)-.05; im=BP('sr'); x,y,s=X((1056,735,.76),(594,1062,.95))
    def o(c):
        oct82(c,x,y,s,-2+2*math.sin(t*2),1. if t>b else 0.); 
        for i in range(10): dd=4+i; fly(c,t-b-i*.05,x+(-342+(dd%7)*114)*s,y+(-150+(dd//7)*118)*s,dd+1,i,.85*s)
        bt(c,'10 DIN GAYAB!',CW/2,X(190,615),X(150,140),Y6,19,pop(t,e,.2),-2)
    return shake(post(im,o),.8*math.exp(-6*max(0,t-b))*(t>b),t),C5+(1.0+.012*t,)
PR_=lambda:X((520,1400,.92),(300,1830,.72))
PM_=lambda:X((1600,1400,.92),(880,1830,.72))
def bedf(c): bed(c,X(1100,600),X(1080,1590)) if not VERT else None
# 2 makan malik
def s02(t,d):
    h=hold(t); b=D2(22,17)-.05; e=D2(24,17)-.05; a=D2(20,17)-.2; im=room(); rx,ry,rs=PR_(); mx,my,ms=PM_(); u=eo((h-a)/.35); mx+=X(900,700)*(1-u)
    def f(c): Q(c,'nit',rx,ry,rs,h,nightcap,tilt=-3,eyes='big',look=(.9,-.1),brow=-.9,mouth='O' if h>a else 'flat',hands=((-250,1080),(250,1080)),blink=False); Q(c,'malik',mx,my,ms,h,tilt=3*math.sin(h*9) if h>b else 0,eyes='dot',look=(-.9,0),brow=1.,mouth='open' if h>b else 'flat',talk=h>b,hands=((-340,820+20*math.sin(h*10)),(250,1080)))
    im=Fg(im,f,t)
    return post(im,lambda c:(t<a and bt(c,'THAK THAK!',X(1500,594),X(330,620),X(150,150),W3,18,pop(t,.25,.2),-5+3*math.sin(t*30)),b<t<e+.05 and bub(c,'Kiraya do!',X(1500,800),X(240,760),X(110,96),(X(60,40),X(110,110)),W3,pop(t,b,.2)),t>e and bub(c,'Poore mahine|ka!',X(1500,760),X(245,740),X(110,84),(X(60,50),X(120,110)),Y6,pop(t,e,.2)))),C5+(1.0+.012*t,)
# 3 21 din ka
def s03(t,d):
    h=hold(t); b=D2(29,27)-.05; e=D2(32,27)-.05; im=room(); rx,ry,rs=PR_(); mx,my,ms=PM_()
    def f(c): Q(c,'nit',rx,ry,rs,h,nightcap,tilt=3,eyes='big',look=(.8,-.1),brow=-.6,mouth='open',talk=h>b,hands=((-250,1080),(330,700+20*math.sin(h*9)))); Q(c,'malik',mx,my,ms,h,eyes='dot' if h<e else 'big',look=(-.8,0),brow=.6 if h<e else -.6,mouth='flat',hands=((-250,1080),(250,1080)))
    im=Fg(im,f,t)
    return post(im,lambda c:(b<t and bub(c,'Mahina to|21 din ka tha!',X(1040,520),X(210,730),X(100,92),(X(-250,-100),X(120,120)),W3,pop(t,b,.2)),)),C5+(1.0+.012*t,)
# 4 sach mein
def s04(t,d):
    h=hold(t); b=D2(40,36)-.05; Lb=[D2(k,36)-.05 for k in(44,45,47)]; e=D2(52,36); im=BP('so'); L=X([(400,1330,.72),(1056,1330,.72),(1712,1330,.72)],[(300,1700,.56),(840,1700,.56),(570,1250,.50)]); kk=('nit','ny','ngu'); nm=('ITALY','SPAIN','PORTUGAL')
    if t<Lb[0]-.05: return post(BP('so'),lambda c:(bt(c,'MAZAAK NAHI HAI!',CW/2,X(560,1050),X(190,150),W3,20,pop(t,.05,.2) if t<b else 0,-3),bt(c,'1582',CW/2,X(560,1050),X(420,360),Y6,30,pop(t,b,.2)))),C5+(1.0+.016*t,)
    im=Fg(im,lambda c:[Q(c,kk[i],x,y+300*(1-min(1,pop(h,Lb[i],.3))),s,h+i,nightcap,tilt=4*math.sin(h*4+i),eyes='big',look=(.7*math.sin(h*5+i),0),brow=-.8,mouth='O',hands=((-280,820),(280,820)),blink=False) for i,(x,y,s) in sorted(enumerate(L),key=lambda q:q[1][1]) if h>Lb[i]],t)
    return post(im,lambda c:[card(c,x,y-X(1230,1230)*s-X(40,20),X(430,360),X(120,100),((40,150,90),(224,60,60),(60,110,210))[i],nm[i],X(84,70),W3,pop(t,Lb[i]),(-3,2,3)[i]) for i,(x,y,s) in enumerate(L)]),C5+(1.0+.008*t,)
# 5 kisne churaye
def s05(t,d):
    b=D2(59,56)-.05; im=BP('dk'); x=lerp(X(-300,-300),X(1500,820),eio(t/1.3)); y=X(700,1130)
    def o(c): lite(c,x,y,X(420,420),(255,230,140),150); lay_(c,1.,(16,10,34)); thief(c,x,y,X(1.35,1.15),t*2.4,1); c.restore(); bt(c,'KISNE CHURAYE?',CW/2,X(210,640),X(180,140),Y6,20,pop(t,b,.2)); [bt(c,'?',X((330,640),(180,360))[i],X((620,760),(960,1200))[i],X(260,220),W3,20,pop(t,b+.1+i*.12),(-10,12)[i]) for i in range(2)]
    return post(im,o),C5+(1.0+.014*t,)
# 6 jasoos raju
def s06(t,d):
    h=hold(t); x=lerp(X(260,80),X(960,560),h/d); y=X(1090,1760); s=X(.70,.88); im=shadow(BP('rd',1056,594),[(x,y,260)],.4); im=Fg(im,lambda c:Q(c,'raju',x,y,s,h,legs=True,walk=h*2.4,tilt=6,eyes='big',look=(.9,.1),brow=.8,mouth='flat',hands=((-250,900),(340,700))),t,'noon',(1500,-200))
    return post(im,lambda c:(lens(c,x+430*s,y-660*s+8*math.sin(t*9),s*1.15,-16),[page(c,X(1300,700)+i*X(230,130),y-60-60*abs(math.sin(t*3+i)),X(.8,.8),10*math.sin(t*4+i*2),(6,9,13)[i]) for i in range(3)])),C5+(1.02,)
def caesar(c,x,y,s,h,**k): Q(c,'caes',x,y,s,h,laurel,front=toga,**k)
# 7 pehla shak
def s07(t,d):
    h=hold(t); b=D2(67,65)-.05; im=BP('sr'); im=Fg(im,lambda c:Q(c,'raju',X(480,300),X(1360,1860),X(.90,.74),h,eyes='big',look=(.9,-.3),brow=.9,mouth='O',hands=((-250,1080),(350,600))),t)
    return shake(post(im,lambda c:(poster(c,X(1330,730),X(600,1050),X(1.45,1.35),4,pop(t,.05,.25),'CAESAR' if t>b else '???',lambda c:(c.drawRect(R(-200,-200,400,400),P((250,206,120))),caesar(c,0,356,.50,h,eyes='dot',brow=.6,mouth='flat') if t>b else T_('?',0,70,240,DK_))),)),.5*math.exp(-7*max(0,t-b))*(t>b),t),C5+(1.0+.014*t,)
# 8 365 din 6 ghante
def s08(t,d):
    h=hold(t); a=D2(74,70)-.05; b=D2(79,70)-.05; im=BP('so'); im=Fg(im,lambda c:caesar(c,X(500,594),X(1360,1800),X(.92,.66),h,eyes='dot',look=(.8,-.4),brow=.3,mouth='grin' if h>a else 'smile',hands=((-250,1080),(350,620))),t)
    return post(im,lambda c:(cal(c,X(1130,340),X(560,800),X(1.55,1.0),-3,'1 SAAL','',None,pop(t,.2)),t>a and big(c,'365',X(1130,340),X(610,846),X(150,100),DK_,3,pop(t,a)),bt(c,'+',X(1430,594),X(560,850),X(190,150),W3,18,pop(t,b)),t>b and clock(c,X(1720,850),X(560,800),X(190,130)*pop(t,b),6,0),bt(c,'6 GHANTE',X(1720,850),X(850,1040),X(100,84),Y6,14,pop(t,b+.15)),bt(c,'DIN',X(1130,340),X(930,1080),X(100,84),W3,14,pop(t,a+.2)))),C5+(1.0+.01*t,)
# 9 har 4 saal +1
def s09(t,d):
    b=D2(86,82)-.05; e=D2(90,82)-.05; im=BP('sg')
    def o(c):
        for i in range(4): x,y=X((330+i*330,640),(310+(i%2)*330-0,900+(i//2)*320)); card(c,x,y,X(270,270),X(240,230),(250,250,240),f'SAAL {i+1}',X(66,66),DK_,pop(t,.05+i*.1)); t>.3+i*.12 and card(c,x,y+X(170,150),X(200,190),76,(60,130,220),'+6 GH.',44,W3,pop(t,.3+i*.12))
        cal(c,X(1730,900),X(640,1070),X(1.25,1.25),5*math.sin(t*4),'FEB','29',None,pop(t,b,.22)); bt(c,'+1 DIN',X(1730,900),X(360,780),X(120,96),Y6,16,pop(t,b+.1)); t>e and bt(c,'HISAAB BARABAR!',X(800,594),X(270,620),X(150,120),W3,18,pop(t,e,.2),-2)
    return post(im,o),C5+(1.0+.01*t,)
# 10 dharti suraj 11 min kam
def s10(t,d):
    b=D2(101,92)-.05; im=BP('night'); cx,cy=X((760,590),(594,1080)); rx,ry=X((520,330),(410,300)); a0=math.pi*.5; full=2*math.pi; u=min(1,t/(b-.1)); a=a0+full*eio(u)*.90
    def o(c):
        c.drawOval(R(cx-rx,cy-ry,2*rx,2*ry),skia.Paint(AntiAlias=True,Color=A8(W3,150),Style=skia.Paint.kStroke_Style,StrokeWidth=9,PathEffect=skia.DashPathEffect.Make([30,24],0)))
        if t>b: c.drawArc(R(cx-rx,cy-ry,2*rx,2*ry),math.degrees(a),math.degrees(full*.10),False,TW.ln(30,(255,80,70)))
        suraj(c,cx,cy,X(1.15,1.05),t); dharti(c,cx+rx*math.cos(a),cy+ry*math.sin(a),X(1.0,.9),(-.6*math.cos(a),-.6*math.sin(a)))
        t>b and (mini(c,X(1640,980),X(780,790),X(.85,.40),t*0+.25,(-.6,0),4*math.sin(t*14)),bt(c,'11 MINUTE KAM!',X(1500,594),X(330,620),X(130,130),Y6,18,pop(t,b,.2)))
    return post(im,o),C5+(1.0+.006*t,)
# 11 chai thandi nahi
def s11(t,d):
    h=hold(t); b=D2(108,106)-.05
    if t<b: return post(BP('so'),lambda c:(mini(c,CW/2,X(720,1180),X(1.25,1.3)*pop(t,-.12,.2),.25,(.8*math.sin(t*6),0),5*math.sin(t*20)),bt(c,'11 MINUTE!',CW/2,X(230,640),X(200,170),Y6,22,pop(t,.05,.2)))),C5+(1.0+.03*t,)
    im=BP('chai',1000,594,1.05,3); im=Fg(im,lambda c:Q(c,'raju',X(700,440),X(1370,1830),X(.98,.84),h,eyes='dot',look=(.8,.3),brow=.3,mouth='smile' if h%1.2<.7 else 'O',hands=((-250,1080),(330,840))),t,'day'); return post(im,lambda c:(steamcup(c,X(700,470)+330*X(.98,.86),X(890,1330),X(.95,.8),t),bt(c,'CHAI BHI GARAM HAI!',X(1400,594),X(300,640),X(110,110),W3,15,pop(t,b+.7)))),C5+(1.0+.012*t,)
# 12 jud te rahe
def s12(t,d):
    a=D2(124,118)-.05; b=D2(129,118)-.05; e=D2(132,118)-.05; g=D2(134,118)-.05; im=BP('sp'); n=int(min(128,max(1,t/b*128)))
    def o(c):
        if t<e:
            for i in range(int(min(18,1+t*7))): r=np.random.default_rng(i); mini(c,X(230,180)+(i%X(9,6))*X(206,166),X(850,1380)-(i//X(9,6))*X(230,170)+8*math.sin(t*8+i),X(.40,.36),.25,(math.sin(t*3+i),0),8*math.sin(t*10+i))
            t>a and bt(c,f'{n} SAAL' if t<b else '128 SAAL',X(760,594),X(270,640),X(150,130),W3,18,pop(t,a)); t>b and (bt(c,'= 1 DIN',X(1480,594),X(270,800),X(150,130),Y6,18,pop(t,b,.2)),)
        else:
            k=int(min(10,1+(t-e)/max(.1,(g-e+.35))*10)); [page(c,X(320,210)+(i%5)*X(368,192),X(490,980)+(i//5)*X(310,270)+6*math.sin(t*6+i),X(1.7,1.15)*pop(t,e+i*(g-e+.3)/10),(-6,5,-3,7,-5)[i%5],i+5) for i in range(k)]; bt(c,'POORE 10 DIN!',CW/2,X(230,640),X(170,140),Y6,20,pop(t,g,.2),-2)
    return post(im,o),C5+(1.0+.008*t,)
# 13 mausam aage calendar peeche
def s13(t,d):
    h=hold(t); b=D2(141,137)-.05; im=BP('rd',1056+60*t,594); y=X(880,1330); xs=lerp(X(900,560),X(1560,860),eo(t/1.2)); xc=lerp(X(200,60),X(560,330),eo(t/2)); ph=h*2.6
    def f(c): suraj(c,xs,y-150-26*abs(math.sin(ph*math.pi*2)),X(1.25,1.0),h); runl(c,xs,y-60,1.1,ph); runl(c,xc,y-40,1.,ph*.6); cal(c,xc,y-170,1.05,8*math.sin(h*8),'OCT','',None); face_(c,xc,y-150,1.2,(.8,0),-1); [c.drawOval(R(xc-110-i*40,y-300+i*50,20,34),P((150,220,255))) for i in range(3)]
    im=Fg(im,f,t,'noon',(1500,-200)); return post(im,lambda c:(bt(c,'MAUSAM',X(1620,800),X(330,700),X(130,110),Y6,17,pop(t,.2)),bt(c,'CALENDAR PEECHE',X(600,594),X(470,860) if not VERT else 860,X(110,96),W3,15,pop(t,b)))),C5+(1.02,)
# 14 chor 11 minute
def s14(t,d):
    b=D2(151,145)-.05; e=D2(153,145)-.05; h=hold(t)
    if t<b: im=BP('sr'); return post(im,lambda c:(poster(c,CW/2,X(590,1060),X(1.32,1.45),-3,1.,'CAESAR',lambda c:(c.drawRect(R(-200,-200,400,400),P((250,206,120))),caesar(c,0,356,.50,h,eyes='dot',brow=-.6,mouth='smile'))),cross(c,CW/2,X(590,1060),X(280,290),cl((t-D2(149,145)+.05)/.25),60))),C5+(1.0+.014*t,)
    return shake(post(BP('dk'),lambda c:(lite(c,CW/2,X(720,1160),X(460,460),(255,236,150),190),thief(c,CW/2+X(60,60),X(700,1160),X(1.18,1.15),.25+.1*math.sin(t*9),1,True,3*math.sin(t*5),(math.sin(t*5),0)),bt(c,'CHOR MIL GAYA!',CW/2,X(200,640),X(150,130),W3,18,pop(t,b,.2) if t<e else 0),bt(c,'11 MINUTE!',CW/2,X(200,640),X(200,170),Y6,22,pop(t,e,.18)))),math.exp(-6*max(0,t-e))*(t>e),t),C5+(1.0+.02*(t-b),)
def greg(c,x,y,s,h,**k): Q(c,'greg',x,y,s,h,zuch,front=cape,**k)
# 15 pope gregory
def s15(t,d):
    h=hold(t); b=D2(163,155)-.05; e=D2(167,155)-.05; im=BP('sy'); im=Fg(im,lambda c:greg(c,X(440,290),X(1360,1850),X(.90,.70),h,eyes='dot',look=(.8,-.1),brow=.2,mouth='smile' if h<b else 'grin',hands=((-250,1080),(340,760))),t); x,y,s=X((1370,610,.98),(700,860,.84)); hit=t>e
    def o(c):
        oct82(c,x,y,s,3,1. if hit else 0.); 
        if b<t<e+.25: scis(c,x-430*s+(t-b)/(e-b)*620*s,y+50*s,.62*X(1.,.95),16*abs(math.sin(t*14)),90)
        if hit: [fly(c,t-e-i*.03,x+(-342+((4+i)%7)*114)*s,y+(-150+((4+i)//7)*118)*s,5+i,i+20,.85*s) for i in range(10)]
        t>D2(168,155) and bt(c,'KAAT DIYE!',X(1370,594),X(600,870),X(130,130),Y6,18,pop(t,D2(168,155),.2),-3)
    return shake(post(im,o),.8*math.exp(-6*max(0,t-e))*hit,t),C5+(1.0+.008*t,)
# 16 4 ke baad 15
def s16(t,d):
    b=D2(172,169)-.05; im=BP('sb'); x0,y0=X((520,640),(330,1050)); x1,y1=X((1590,640),(850,1050)); k=eo((t-b)/.3)
    def o(c):
        cal(c,x0,y0,X(1.9,1.35),-3,'OCT','4',None,pop(t,.02)); cal(c,x1,y1,X(1.9,1.35),3,'OCT','15',None,pop(t,b+.2,.22)); 
        if k>0: ax,ay,ex,ey,up=x0+X(310,120),y0-X(60,300),x1-X(330,150),y0-X(80,310),X(330,260); q=np.float32([(lerp(ax,ex,j/79),lerp(ay,ey,j/79)-up*math.sin(math.pi*j/79)) for j in range(80)]); n=max(2,int(80*k)); wl(c,q[:n],44,DK_); wl(c,q[:n],26,Y6); k>.95 and TW.shp(TW.poly((q[-1][0]-70,q[-1][1]+4),(q[-1][0]+50,q[-1][1]-50),(q[-1][0]+36,q[-1][1]+74)),Y6,10)
    return post(im,o),C5+(1.0+.016*t,)
# 17 iphone
def pcal(c,x,y,s,r=0,gap=True,hl=0.,t=0):
    G(c,x,y,s,r); TW.box(-250,-470,500,940,(40,40,52),16,64); TW.box(-222,-436,444,872,(252,252,250),7,44,False); c.drawRRect(skia.RRect.MakeRectXY(R(-60,-416,120,28),14,14),P((40,40,52))); T_('October',0,-300,76,DK_,400); T_('1582',0,-216,76,RED,400); L=[1,2,3,4]+list(range(15,32))
    if hl>0: c.drawRRect(skia.RRect.MakeRectXY(R(-206+3*58+4,-160,120,72),20,20),P((255,216,40),hl))
    for i,q in enumerate(L): T_(str(q),-174+(i%7)*58,-108+(i//7)*92,38,DK_)
    c.restore()
def s17(t,d):
    h=hold(t); b=D2(181,174)-.05; e=D2(186,174)-.05; im=BP('sg'); im=Fg(im,lambda c:Q(c,'raju',X(480,270),X(1360,1850),X(.90,.70),h,eyes='dot' if h<e else 'big',look=(.9,-.1),brow=.2 if h<e else -.8,mouth='flat' if h<e else 'O',hands=((-250,1080),(330,740))),t)
    return post(im,lambda c:(pcal(c,X(1330,790),X(690,1010),X(.90,.92)*pop(t,.05,.25),4,True,.9*(.5+.5*math.sin(t*9)) if t>b else 0),t>e and bt(c,'4 ke baad 15!',X(1330,594),X(180,560),X(110,120),Y6,16,pop(t,e,.2)))),C5+(1.0+.012*t,)
def angrez(c,x,y,s,h,**k): Q(c,'brit',x,y,s,h,bowl,**k)
# 18 britain nahi mana
def s18(t,d):
    h=hold(t); b=D2(190,188)-.05; e=D2(192,188)-.05; n=int(170*eio((t-e)/.9)) if t>e else 0; im=BP('sr'); im=Fg(im,lambda c:angrez(c,X(620,594),X(1360,1880),X(.98,.94),h,tilt=7*math.sin(h*9) if h>b and h<e else -3,eyes='dot',look=(-.6,-.4) if h>b else (0,0),brow=1.,mouth='flat',hands=((200,900),(-200,930))),t)
    return post(im,lambda c:(b<t<e and bt(c,'NAHI!',X(1450,594),X(560,640),X(260,220),W3,24,pop(t,b,.2),-5),t>e and (bt(c,str(n),X(1450,594),X(480,560),X(330,260),Y6,26,pop(t,e,.2)),bt(c,'SAAL TAK!',X(1450,594),X(760,760),X(150,120),W3,18,pop(t,e+.15))))),C5+(1.0+.012*t,)
# 19 2 sept -> 14 sept
def s19(t,d):
    h=hold(t); a=D2(203,199)-.05; b=D2(207,199)-.05; e=D2(212,199)-.05
    if t<b: im=BP('sy'); return post(im,lambda c:([ (page(c,X(300,210)+(i%6)*X(302,154),X(560,960)+(i//6)*X(330,270),X(1.5,1.0),4*(-1)**i,3+i) if t<a+.25+i*.05 else fly(c,t-a-.25-i*.05,X(300,210)+(i%6)*X(302,154),X(560,960)+(i//6)*X(330,270),3+i,i+40,X(1.5,1.0))) for i in range(11)],bt(c,'11 DIN!',CW/2,X(220,640),X(200,180),RDT,22,pop(t,a,.2)))),C5+(1.0+.01*t,)
    wk=t>e; im=room(1056,1.05,5,'bed' if wk else 'bedn'); x,y,s=X((560,1420,.86),(420,1900,.84)); im=Fg(im,lambda c:Q(c,'ngu',x,y,s,h,nightcap,tilt=8 if not wk else -4,blink=not wk,eyes='big' if wk else 'dot',look=(.9,-.1) if wk else (0,0),brow=-1. if wk else 0,mouth='O' if wk else 'flat',hands=((-240,1090),(240,1090)) if not wk else ((-280,820),(290,800))),t,'day' if wk else 'dim',(1500,200),(wk,)); cx,cy=X((1430,600),(860,960))
    return post(im,lambda c:(bed(c,CW,y-X(330,280)),not wk and zzz(c,x+210,y-900*X(1.,.95),t),cal(c,cx,cy,X(1.9,1.35)*(1+.2*math.exp(-7*max(0,t-e))*wk),3,'SEPT','14' if wk else '2',None),wk and t<e+.2 and c.drawColor(skia.Color(255,250,220,int(200*(1-(t-e)/.2)))))),C5+(1.0+.01*t,)
# 20 paisa
def s20(t,d):
    h=hold(t); b=D2(221,217)-.05; im=BP('dk'); im=Fg(im,lambda c:[Q(c,k,x+6*math.sin(h*50+i),y,s,h+i,H_,eyes='big',look=(0,-.6),brow=-1.,mouth='sad',hands=((-120,760),(120,760)),blink=False) for i,(k,x,y,s,H_) in enumerate(X((('ny',420,1360,.80,None),('brit',1056,1390,.88,bowl),('ngu',1690,1360,.80,None)),(('ny',250,1800,.62,None),('ngu',940,1800,.62,None),('brit',594,1860,.70,bowl))))],t)
    return post(im,lambda c:(bt(c,'SABSE BADA DAR...',CW/2,X(200,620),X(140,110),W3,17,pop(t,.1) if t<b else 0),bt(c,'PAISA!',CW/2,X(210,640),X(260,230),Y6,24,pop(t,b,.2)),[coinp(c,X((170,400,1056,1710,1940)[i],140+i*220),X((420,300,-300,300,420)[i],860)+40*math.sin(t*6+i),X(.42,.38),t*6+i) for i in range(5)] if t>b else None)),C5+(1.0+.014*t,)
# 21 kiraya 11 din pehle?
def s21(t,d):
    h=hold(t); b=D2(224,222)-.05; im=BP('rd',1056+50*t,594); y=X(1100,1760); xa=X(1380,830)+20*math.sin(h*4); xb=X(560,270); s=X(.66,.72); im=shadow(im,[(xa,y,230),(xb,y,230)],.4)
    im=Fg(im,lambda c:(Q(c,'brit',xa,y,s,h,bowl,legs=True,walk=h*3.2,tilt=8,eyes='big',look=(-.8,0),brow=-1.,mouth='open',hands=((-280,820),(280,780))),Q(c,'malik',xb,y,s,h,legs=True,walk=h*3.,tilt=9,eyes='dot',look=(.9,0),brow=1.,mouth='open',talk=True,hands=((-250,900),(340,700)))),t,'noon',(1500,-200))
    return post(im,lambda c:(card(c,xb+430*s,y-(1290-660)*s-60,X(230,220),X(150,140),(255,250,234),'BILL',76,RED,1.,-8+5*math.sin(t*9)),bt(c,'11 DIN PEHLE?',CW/2,X(230,640),X(160,140),Y6,19,pop(t,b,.2),-2))),C5+(1.02,)
# 22 kanoon
def s22(t,d):
    b=D2(235,229)-.05; e=D2(236,229)-.05; im=BP('sg')
    def o(c):
        if t<e:
            scroll(c,CW/2,X(620,1050),X(1.25,1.25),pop(t,.02,.25)); u=cl((t-.3)/(b-.4)); T_('KANOON',CW/2,X(410,830),X(120,120),DK_); [c.drawLine(CW/2-300,X(520,950)+i*70,CW/2-300+600*cl(u*4-i),X(520,950)+i*70,TW.ln(16,(150,110,80))) for i in range(4)]
            if t>b: G(c,CW/2,X(700,1130),2-min(1,pop(t,b,.15)),-10); c.drawRRect(skia.RRect.MakeRectXY(R(-250,-100,500,200),24,24),P((255,240,204),.92)); c.drawRRect(skia.RRect.MakeRectXY(R(-250,-100,500,200),24,24),TW.ln(20,RED)); T_('NAHI!',0,54,150,RED); c.restore()
        else:
            u=eio((t-e-.3)/.9); x0,x1=X((560,1500),(330,850)); y=X(640,1050); cal(c,x0,y,X(1.7,1.25),-2,'KIRAYA','1',None,1.); cal(c,lerp(x0,x1,u),y-X(120,180)*math.sin(math.pi*u),X(1.7,1.25),3,'KIRAYA',str(int(1+11*u)),None,1.,(60,150,90)); bt(c,'+11 DIN',CW/2,X(200,650),X(180,170),Y6,20,pop(t,D2(238,229),.2))
    return shake(post(im,o),.8*math.exp(-7*max(0,t-b))*(b<t<e),t),C5+(1.0+.008*t,)
# 23 tax saal
def s23(t,d):
    a=D2(247,242)-.05; b=D2(252,242)-.05; e=D2(258,242)-.05; g=D2(261,242)-.05; q=D2(264,242)-.05; im=BP('sb')
    def o(c):
        if t<e: cal(c,X(1500,594),X(640,1130),X(2.1,1.9),3*math.sin(t*3),'APRIL','5' if t>b else '?',None,pop(t,.05,.25)); t<a and bt(c,'NISHAAN AAJ BHI',X(620,594),X(560,680),X(120,110),W3,16,pop(t,.1)); t>a and (bt(c,'BRITAIN KA',X(620,594),X(430,560),X(130,110),W3,16,pop(t,a)),bt(c,'TAX SAAL',X(620,594),X(600,690),X(150,130),Y6,18,pop(t,a+.2)),t>D2(255,242) and bt(c,'KHATM',X(620,594),X(800,1530) if not VERT else 810,X(150,110),RDT,18,pop(t,D2(255,242))))
        else: xs=X((400,1056,1700),(290,0,890)); y=X(620,980); cal(c,xs[0],y,X(1.75,1.35),-3,'MARCH','25',None,1.); bt(c,'+11',X(1050,594),X(600,980),X(200,120),Y6,20,pop(t,g,.2)); t>q and cal(c,xs[2],y,X(1.75,1.35),3,'APRIL','5',None,pop(t,q,.22)); t>q and bt(c,'5 APRIL!',CW/2,X(200,650),X(150,140),W3,18,pop(t,q+.15))
    return post(im,o),C5+(1.0+.006*t,)
def svensk(c,x,y,s,h,**k): Q(c,'swed',x,y,s,h,**k)
# 24 sweden dheere dheere
def s24(t,d):
    h=hold(t); b=D2(270,267)-.05; e=D2(273,267)-.05; im=BP('sy'); im=Fg(im,lambda c:svensk(c,X(520,320),X(1360,1850),X(.94,.76),h,eyes='dot' if h<e else 'big',look=(.8,-.4) if h<e else (.9*math.sin(h*9),.6*math.cos(h*9)),brow=.3 if h<e else -.9,mouth='smile' if h<e else 'O',tilt=0 if h<e else 8*math.sin(h*6),hands=((-250,1080),(200,760)) if h<e else ((-220,520),(220,520))),t)
    def o(c):
        b<t<e and bub(c,'Dheere-dheere|karenge',X(1280,650),X(370,940),X(110,80),(X(-330,-150),X(130,130)),W3,pop(t,b,.2))
        if t>e: [ (lambda a:page(c,X(1420,760)+X(330,240)*math.cos(a),X(600,1020)+X(300,230)*math.sin(a),X(1.1,.9),t*200+i*50,(28,29,30,1,2,31)[i]))(t*3+i*math.pi/3) for i in range(6)]; bt(c,'ULAJH GAYA!',X(1420,594),X(600,640),X(140,140),RDT,18,pop(t,e+.1,.2),-4)
    return post(im,o),C5+(1.0+.01*t,)
# 25 30 february
def s25(t,d):
    b=D2(282,277)-.05; im=BP('sp'); q=math.exp(-6*max(0,t-b))*(t>b)
    return shake(post(im,lambda c:(t<b and bt(c,'1712',CW/2,X(590,1080),X(420,340),W3,30,pop(t,.03,.2)),t>b and (rays(c,CW/2,X(660,1130),t),cal(c,CW/2,X(620,1040),X(2.05,1.95)*pop(t,b,.2),3*math.sin(t*5),'FEBRUARY','',None),big(c,'30',CW/2,X(790,1200),X(270,250),RED,4,pop(t,b,.2)),bt(c,'YE KYA?!',X(1740,594),X(480,600),X(140,150),Y6,18,pop(t,b+.6,.2),8),confetti(c,t-b,50)))),q,t),C5+(1.0+.012*t,)
# 26 shaadi
def s26(t,d):
    h=hold(t); b=D2(292,286)-.05; e=D2(296,286)-.05; im=BP('sr' if t<b else 'sb'); old=t>b
    def f(c):
        L=X((('groom',760,1370,.88),('brid',1350,1370,.86)),(('groom',340,1840,.76),('brid',850,1840,.74)))
        for i,(k,x,y,s) in enumerate(L): Q(c,k,x,y,s,h+i,veil if i else None,eyes='dot',look=((.8,-.8)[i],0) if not old else (0,-.6),brow=.2 if not old else -.8,mouth='grin' if not old else 'flat',hands=((-250,1080),(250,1000)) if i==0 else ((-250,1000),(250,1080)))
    im=Fg(im,f,t)
    def o(c):
        if not old: [heart(c,X(300,140)+i*X(300,180),X(420,900)-((t*160+i*70)%260)+60,X(.9,.8)) for i in range(6)]; bt(c,'30 FEB KO SHAADI',CW/2,X(190,640),X(140,110),W3,17,pop(t,.15))
        else: n=1712+int((t-b)/max(.1,(d-b))*314); bt(c,str(min(2026,n)),CW/2,X(200,620),X(200,170),W3,20,1.); t>e and bt(c,'SAALGIRAH: 0',CW/2,X(410,800),X(130,110),RDT,17,pop(t,e,.2)); 
    return post(im,o),C5+(1.0+.012*t,)
# 27 excel
def s27(t,d):
    h=hold(t); b=D2(300,298)-.05; im=room(1200,1.05,6); im=Fg(im,lambda c:(laptop(c,X(1380,660),X(650,930),X(1.15,.90),h,lambda c:grid(c)),Q(c,'raju',X(440,280),X(1360,1790),X(.90,.68),h,eyes='big',look=(.9,0),brow=-.5,mouth='O',hands=((-250,1080),(250,1000)))),t)
    return post(im,lambda c:bt(c,'EXCEL MEIN BHI!',X(1330,594),X(170,560),X(130,120),Y6,17,pop(t,b,.2))),C5+(1.0+.016*t,)
# 28 29 feb 1900
def s28(t,d):
    b=D2(309,304)-.05; e=D2(312,304)-.05; h=hold(t)
    if t<e: return shake(post(BP('sr'),lambda c:(cal(c,CW/2,X(700,1060),X(1.95,1.95),-3,'FEB 1900','29',None,pop(t,.03,.22)),cross(c,CW/2,X(740,1110),X(230,230),cl((t-b)/.25),64),bt(c,'THI HI NAHI!',CW/2,X(190,620),X(130,130),W3,16,pop(t,b+.2,.2)))),.6*math.exp(-6*max(0,t-b))*(t>b),t),C5+(1.0+.01*t,)
    g=D2(316,304)-.05; return post(Fg(room(1200,1.05,8),lambda c:laptop(c,CW/2,X(720,1080),X(1.32,1.08),h,lambda c:grid(c,hot='29-02-1900')),t,e=(1,)),lambda c:t>g and bt(c,'HAAN, THI!',CW/2,X(150,640),X(150,150),GRT,18,pop(t,g,.2),-3)),C5+(1.0+.012*(t-e),)
# 29 purana software
def s29(t,d):
    b=D2(326,320)-.05; e=D2(328,320)-.05; g=D2(330,320)-.05; h=hold(t)
    def o(c):
        if t<b: oldpc(c,CW/2,X(620,1080),X(1.35,1.35),t); bt(c,'PURANA SOFTWARE',CW/2,X(160,610),X(120,110),Y6,16,pop(t,.2)); return
        if t<g: card(c,CW/2,X(430,900),X(1100,900),X(230,200),W3,'MICROSOFT',X(150,130),(60,70,90),pop(t,b,.2)); t>e and bt(c,'JAANBOOJHKAR RAKHI',CW/2,X(770,1180),X(150,110),RDT,18,pop(t,e,.2),-3); return
        u=t-g; oldpc(c,X(400,300),X(620,980),X(.95,.72),t); laptop(c,X(1680,860),X(620,1000),X(.66,.50),h,lambda c:grid(c,hot='OK')); [ (lambda v:folder(c,lerp(X(560,360),X(1540,800),v),X(560,1000)-X(260,280)*math.sin(math.pi*v),X(1.0,.85),20*math.sin(v*6)))((u*.6+i/3)%1) for i in range(3)]; bt(c,'FILES CHALTI RAHEN',CW/2,X(180,640),X(120,100),W3,16,pop(t,g,.2))
    return post(BP('so' if t<b else 'sb'),o),C5+(1.0+.008*t,)
# 30 ethiopia 13
def s30(t,d):
    h=hold(t); b=D2(339,335)-.05; im=BP('sg'); im=Fg(im,lambda c:Q(c,'eth',X(430,594),X(1360,1770),X(.90,.64),h,eyes='dot',look=(.8,-.4) if not VERT else (0,-.8),brow=.3,mouth='grin',hands=((-250,1080),(340,620+30*math.sin(h*8)))),t); n=X(5,5)
    def o(c):
        for i in range(13): x=X(900,170)+(i%5)*X(240,212); y=X(400,640)+(i//5)*X(240,190); k=pop(t,.2+i*.05) if i<12 else pop(t,b,.2); card(c,x,y,X(200,180),X(190,170),(250,250,240) if i<12 else (255,216,40),str(i+1),X(110,100),DK_,k*(1.15 if i==12 else 1),0 if i<12 else 6*math.sin(t*8))
        t>b and bt(c,'13 MAHINE!',X(1805,905),X(960,1050),X(110,110),Y6,17,pop(t,b+.1,.2))
    return post(im,o),C5+(1.0+.01*t,)
# 31 2027 vs 2019
def s31(t,d):
    a=D2(345,344)-.05; b=D2(351,344)-.05; e=D2(353,344)-.05; im=BP('sp'); p=X((560,640),(594,830)); q=X((1550,640),(594,1230))
    return post(im,lambda c:(card(c,*p,X(860,960),X(560,340),(40,90,180),'',10,W3,pop(t,.02)),bt(c,'DUNIYA',p[0],p[1]-X(110,60),X(110,80),W3,15,pop(t,.1)),bt(c,'2027',p[0],p[1]+X(160,120),X(240,180),Y6,22,pop(t,a,.2)),t>b and (card(c,*q,X(860,960),X(560,340),(40,150,90),'',10,W3,pop(t,b)),bt(c,'ETHIOPIA',q[0],q[1]-X(110,60),X(110,80),W3,15,pop(t,b+.1)),t>e and bt(c,'2019',q[0],q[1]+X(160,120),X(240,180),Y6,22,pop(t,e,.2))))),C5+(1.0+.01*t,)
# 32 bag utha liya
def s32(t,d):
    h=hold(t); b=D2(364,359)-.05; g=D2(366,359)-.05; im=BP('rd',1056+90*t,594); x=X(700,400) if h<b else X(860,440); y=X(1100,1780); s=X(.72,.92); 
    if h>g: s*=1-.16*eo((h-g)/.5)
    im=shadow(im,[(x,y,250)],.4); im=Fg(im,lambda c:Q(c,'raju',x,y,s,h,legs=True,walk=h*2.8,tilt=8,eyes='dot' if h<b else 'big',look=(.9,-.2),brow=.2,mouth='grin' if h<b else 'open',talk=h>b,hands=((-250,900),(330,900))),t,'noon',(1500,-200)); return post(im,lambda c:(bagp(c,x+330*s,y-(1290-1010)*s,s*1.1,8*math.sin(t*16)),t>b and bub(c,'8 saal jawan|ho jaunga!',X(1450,760),X(300,640) if not VERT else 700,X(110,96),(X(-300,-120),X(140,130)),Y6,pop(t,b,.2)))),C5+(1.02,)
# 33 par pehle kiraya
def s33(t,d):
    h=hold(t); b=D2(371,369)-.05; im=BP('rd',1200,594); y=X(1370,1850); s=X(.92,.72); mx=X(1560,880)+X(800,600)*(1-eo(h/.25)); im=Fg(im,lambda c:(Q(c,'raju',X(620,320),y,s,h,tilt=-7,eyes='big',look=(.9,0),brow=-1.,mouth='O',hands=((-280,820),(280,820)),blink=False),Q(c,'malik',mx,y,s,h,eyes='dot',look=(-.9,0),brow=1.,mouth='open' if h>b else 'flat',hands=((-420,850),(250,1080)))),t,'noon'); return shake(post(im,lambda c:bt(c,'KIRAYA!',CW/2,X(200,650),X(220,190),RDT,23,pop(t,b,.18),-3)),.8*math.exp(-6*max(0,t-b))*(t>b),t),C5+(1.02,)
# 34 21 din ka dunga
def s34(t,d):
    h=hold(t); b=D2(375,372)-.05; e=D2(378,372)-.05; im=room(); rx,ry,rs=PR_(); mx,my,ms=PM_(); im=Fg(im,lambda c:(Q(c,'raju',rx,ry,rs,h,tilt=2,eyes='dot',look=(.8,-.1),brow=.7,mouth='open' if h>b else 'flat',talk=h>b,hands=((-250,1080),(330,660+20*math.sin(h*9)))),Q(c,'malik',mx,my,ms,h,eyes='dot',look=(-.8,0),brow=.3,mouth='flat',hands=((200,900),(-200,930)))),t); return post(im,lambda c:(b<t<e+.03 and bub(c,'21 din raha...',X(800,480),X(210,730),X(100,90),(X(-150,-90),X(130,130)),W3,pop(t,b,.2)),t>e and bub(c,'21 din ka dunga!',X(860,560),X(210,730),X(100,90),(X(-200,-150),X(130,130)),Y6,pop(t,e,.2)))),C5+(1.0+.01*t,)
# 35 february mein to
def s35(t,d):
    h=hold(t); b=D2(385,382)-.05; e=D2(387,382)-.05; im=room(1300,1.1,7); im=Fg(im,lambda c:Q(c,'malik',X(1420,594),X(1370,1880),X(1.02,.94),h,tilt=4*math.sin(h*2),eyes='dot',look=(-.6,0),brow=.4 if h<b else -.2,mouth='smile' if h<b else 'open' if h>e else 'grin',talk=h>e,hands=((-330,720) if h>e else (-250,1080),(250,1080))),t); return post(im,lambda c:(b<t<e+.03 and bub(c,'Theek hai.',X(720,540),X(300,640),X(120,110),(X(330,40),X(110,130)),W3,pop(t,b,.2)),t>e and bub(c,'February mein|to poora dete|ho na?',X(650,594),X(400,640) if not VERT else 660,X(110,90),(X(360,40),X(60,150)),Y6,pop(t,e,.2)))),C5+(1.0+.012*t,)
# 36 raju chup
def s36(t,d):
    h=hold(t); im=BP('dk'); im=Fg(im,lambda c:Q(c,'raju',CW/2,X(1440,1960),X(1.12,1.06),h,eyes='big',look=(0,0),brow=-1.,mouth='flat',hands=((-250,1090),(250,1090)),blink=.75<h<.88),t); return post(im,lambda c:(c.drawOval(R(CW/2+X(230,220),X(560,1020)+90*(t%1.2),30,50),P((150,220,255))),bt(c,'...',CW/2,X(170,700),X(190,220),W3,20,pop(t,.2)))),C5+(1.0+.10*t,)
# 37 hisaab
def s37(t,d):
    a=D2(400,397)-.05; b=D2(404,397)-.05; e=D2(413,397)-.05; f_=D2(416,397)-.05; g=D2(419,397)-.05; im=BP('sy'); xa,xb=X((680,1430),(330,858)); y=X(560,980); by=X(1010,1430)
    def o(c):
        if t<b: card(c,CW/2,X(620,1060),X(1000,860),X(420,380),(40,150,90),'',10,W3,pop(t,.05)); bt(c,'KIRAYA',CW/2,X(520,960),X(130,120),W3,16,pop(t,.1)); bt(c,'₹8,400',CW/2,X(690,1120),X(230,190),Y6,20,pop(t,a,.2)); return
        bt(c,'KIRAYA ₹8,400',CW/2,X(140,560),X(100,90),W3,14); cal(c,xa,y-X(120,100),X(1.12,1.15),-2,'31 DIN','',None,1.); T_('JAN',xa,y-X(70,30),X(100,96),DK_); t>f_ and (cal(c,xb,y-X(120,100),X(1.12,1.15),2,'28 DIN','',None,pop(t,f_,.2),(230,110,40)),T_('FEB',xb,y-X(70,30),X(100,96),DK_))
        t>e and (bt(c,'₹271',xa,X(870,1270),X(200,170),W3,20,pop(t,e,.2)),bt(c,'EK DIN',xa,X(985,1370),X(70,64),W3,11,pop(t,e+.1))); t>g and (rays(c,xb,X(840,1240),t,(255,250,200),60),bt(c,'₹300',xb,X(870,1270),X(230,190),RDT,22,pop(t,g,.2)),bt(c,'EK DIN',xb,X(985,1370),X(70,64),W3,11,pop(t,g+.1)))
    return shake(post(im,o),.5*math.exp(-7*max(0,t-g))*(t>g),t),C5+(1.0+.004*t,)
# 38 sabse chhota sabse mehnga
def crown(c,x,y,s): G(c,x,y,s); TW.shp(TW.poly((-110,50),(-130,-60),(-60,-10),(0,-90),(60,-10),(130,-60),(110,50)),(255,206,50),12,-8,-8); [c.drawCircle(q*70,24,12,P((230,60,80))) for q in(-1,0,1)]; c.restore()
def s38(t,d):
    h=hold(t); b=D2(424,421)-.05; e=D2(427,421)-.05
    if t<e:
        L=X([(330,'JAN',31),(700,'MAR',31),(1420,'APR',30),(1790,'MAY',31)],[(180,'JAN',31),(420,'MAR',31),(780,'APR',30),(1010,'MAY',31)]); return post(BP('so'),lambda c:([cal(c,x,X(650,1180)-0,X(1.05,.70),0,n,str(k),None,1.) for x,n,k in L],cal(c,X(1060,600),X(700,1010)-X(30,0)*eo((t-b)/.3)*(t>b),X(.78,.9)*(1+(.45*eo((t-b)/.3) if t>b else 0)),3*math.sin(t*6),'FEB','28',None,1.,(230,110,40)),bt(c,'SABSE CHHOTA',CW/2,X(200,600),X(140,120),W3,17,pop(t,.05) if t<b else 0),t>b and (crown(c,X(1060,600),X(420,740)-0,X(1.1,1.)*pop(t,b+.15)),bt(c,'SABSE MEHNGA DIN!',CW/2,X(190,570),X(140,110),Y6,17,pop(t,b,.2))))),C5+(1.0+.01*t,)
    im=BP('rd',900,594); im=Fg(im,lambda c:[Q(c,k,x,y,s,h+i,eyes='dot',look=((.8,-.8,.6)[i],-.6),brow=.4,mouth='smile',hands=((-250,1080),(250,1080))) for i,(k,x,y,s) in enumerate(X((('raju',420,1350,.80),('girl',1056,1350,.80),('uncle',1690,1350,.80)),(('raju',230,1780,.60),('uncle',950,1780,.60),('girl',594,1840,.66))))],t,'noon'); return post(im,lambda c:bt(c,'SHIKAYAT: 0',CW/2,X(200,640),X(170,150),Y6,20,pop(t,e+.1,.2))),C5+(1.0+.01*(t-e),)
# 39 10 din wapas
def s39(t,d):
    h=hold(t); b=D2(439,432)-.05; e=D2(441,432)-.05; im=BP('sb'); im=Fg(im,lambda c:Q(c,'raju',X(560,CW/2),X(1370,1850),X(.98,.78),h,eyes='big' if h<e else 'dot',look=(.8*math.sin(h*4),-.7) if h<e else (0,0),brow=.2,mouth='grin' if h<e else 'open',talk=h>e,hands=((-330,520+30*math.sin(h*9)),(330,520+30*math.cos(h*9))) if h<e else ((-250,1090),(330,640))),t)
    def o(c):
        cx,cy=X((1480,640),(594,810)); t<e and [ (lambda a:page(c,cx+X(480,430)*math.cos(a),cy+X(330,130)*math.sin(a),X(1.05,.85)*pop(t,.05+i*.06),12*math.sin(t*4+i),5+i))(t*.7+i*math.pi/5) for i in range(10)]
        t<e and bt(c,'10 DIN WAPAS!' if t<b else 'KYA KAROGE?',cx,X(660,600) if not VERT else 610,X(88,120),Y6,15,pop(t,.35) if t<b else pop(t,b,.2))
        if t>=e: G(c,cx,X(600,680),pop(t,e,.2)*(1+.04*math.sin(t*9)),-3); TW.box(-430,-120,860,240,(230,60,70),15,40); T_('COMMENT KARO',0,42,104,W3,800); c.restore()
    return post(im,o),C5+(1.0+.01*t,)
# 40 aaj raat tareekh
def s40(t,d):
    h=hold(t); b=D2(449,443)-.05; e=VEND-A(443); im=room(1056,1.05,5,'bedn'); x,y,s=X((520,1440,.82),(360,1850,.80)); sl=h>e+.1; u=cl((t-e-.2)/2.2); tx=lerp(X(2300,1350),X(1560,880),eo(u*1.4)); cx,cy=X((1240,650),(890,960))
    im=Fg(im,lambda c:Q(c,'nit',x,y,s,h,nightcap,tilt=-2 if not sl else 9,blink=True if sl else None,eyes='dot' if h<b else 'big',look=(.8,-.4) if not sl else (0,0),brow=.2 if h<b else -.6,mouth='flat',hands=((-240,1090),(240,1090))),t,'dim')
    def o(c):
        t<e+.5 and cal(c,cx,cy,X(1.55,1.08),3*math.sin(t*2),'AAJ','?',None,1.); t>e and thief(c,tx,X(800,1290),X(.80,.62),t*1.6,-1,False,0,(.8,0)); bed(c,CW,y-X(370,300)) if not VERT else bed(c,X(1100,760),y-300); sl and zzz(c,x+220,y-X(960,900),t); b<t<e+.3 and bt(c,'TAREEKH DEKH LENA!',X(1300,594),X(170,640),X(120,110),Y6,17,pop(t,b,.2))
        if t>=e+.5: G(c,X(1420,594),X(260,680),pop(t,e+.5)); TW.box(-470,-140,940,280,Y6,15,34); T_('10 din mile to kya karoge?',0,-22,72,DK_,880); T_('Comment karo',0,80,82,RED); c.restore()
    return post(im,o),C5+(1.0+.008*t,)
ST=[0,12,17,27,36,56,61,65,70,82,92,106,118,137,145,155,169,174,188,199,217,222,229,242,267,277,286,298,304,320,335,344,359,369,372,382,395,397,421,432,443]
FS=[globals()[f's{i:02d}'] for i in range(41)]; assert len(ST)==41
SC=[(0 if i==0 else MD(w,-.10),f) for i,(w,f) in enumerate(zip(ST,FS))]
SOFT={4,8,13,16,20,24,27,30,34,39,40}
TAGS={15:'Rome, 1582',18:'Britain',19:'Britain, 1752',24:'Sweden',26:'Sweden',30:'Ethiopia'}; TAGD={}
EXA={37}
CAP=[(0,'Raju |4 October| ki raat soya.'),(6,'Subah utha, to |15 October| thi.'),(12,'Beech ke |10 din gayab!'),(17,'Aur darwaze par |makan malik.'),(22,'"Kiraya do. |Poore mahine ka."'),(27,'Raju bola, |"Par mahina to 21 din ka tha!"'),(36,'Ye |mazaak nahi| hai.'),(40,'1582 mein |Italy, Spain aur Portugal| ke log'),(50,'sach mein |aise hi uthe the.'),(56,'To 10 din |kisne churaye?'),(61,'Raju |chor pakadne| nikla.'),(65,'Pehla shak, |Julius Caesar| par.'),(70,'Usne saal banaya tha, |365 din aur 6 ghante| ka.'),(82,'Har 4 saal mein |ek din jod do,'),(90,'hisaab |barabar.'),(92,'Par dharti ko suraj ka chakkar lagane mein'),(100,'isse |11 minute kam| lagte hain.'),(106,'|11 minute!'),(108,'Itne mein to Raju ki |chai bhi thandi nahi| hoti.'),(118,'Par ye |har saal| judte rahe.'),(124,'128 saal mein, |poora ek din.'),(132,'Sadiyon baad, |poore 10 din.'),(137,'Mausam |aage| nikal gaya,'),(141,'calendar |peeche| reh gaya.'),(145,'Yaani chor koi |aadmi nahi| tha.'),(151,'Chor the, |11 minute.'),(155,'Rome ke |Pope Gregory| ne seedha ilaaj kiya.'),(163,'|10 din| calendar se kaat diye.'),(169,'4 ke baad |seedhe 15.'),(174,'|iPhone| mein October 1582 kholo.'),(181,'Wo 10 din |aaj bhi gayab| milenge.'),(188,'Par |Britain| nahi maana.'),(192,'|170 saal| tak ada raha.'),(199,'Jab maana, tab tak |11 din| kaatne pade.'),(207,'Log |2 September| ko soye,'),(212,'aur |14 September| ko uthe.'),(217,'Ab sabse bada dar, |paisa.'),(222,'Kya kiraya |11 din pehle| dena padega?'),(229,'Sarkar ne kanoon mein likh diya, |nahi.'),(236,'Har tareekh |11 din aage| khiskegi.'),(242,'Uska nishaan |aaj bhi| hai.'),(247,'Britain ka |tax wala saal| 5 April ko khatm hota hai.'),(258,'25 March mein |11 din jodo,'),(264,'|yahi tareekh| aayegi.'),(267,'|Sweden| ne socha, hum dheere-dheere karenge.'),(273,'Aur |aisa uljha,'),(276,'ki 1712 mein wahan |30 February| aa gayi!'),(286,'Us din |ek shaadi| bhi hui.'),(292,'Unki saalgirah |aaj tak nahi aayi.'),(298,'Gadbad |aapke Excel| mein bhi hai.'),(304,'1900 mein |29 February| thi hi nahi.'),(312,'Par Excel |aaj bhi maanta hai| ki thi.'),(320,'Galti ek |purane software| ki thi.'),(326,'Microsoft ne |jaanboojhkar| rakhi,'),(330,'taaki |purani files| chalti rahen.'),(335,'Aur Ethiopia mein saal |13 mahine| ka hota hai.'),(344,'Duniya |2027| mein aa gayi.'),(351,'Wahan abhi |2019| chal raha hai.'),(359,'Raju ne |bag utha liya.'),(364,'"|8 saal jawan| ho jaunga!"'),(369,'Par pehle, |kiraya.'),(372,'Raju ne kaha,'),(375,'"21 din raha, |21 din ka dunga."'),(382,'Makan malik |muskuraya.'),(385,'"Theek hai. Par |February mein to poora| dete ho na?"'),(395,'Raju |chup.'),(397,'Maan lo kiraya |₹8,400| hai.'),(404,'31 din ke mahine mein, ek din ke |kareeb ₹271.'),(416,'February mein, |poore ₹300.'),(421,'Sabse chhota mahina, |sabse mehnga din.'),(427,'Aur shikayat |koi nahi| karta.'),(432,'Aapko 10 din wapas mil jaayein, |to kya karoge?'),(441,'|Comment karo.'),(443,'Aur aaj raat sone se pehle, |tareekh dekh lena.')]
CT=[A(i)-.04 for i,_ in CAP]+[VEND+.35]
_M=open('/home/claude/studio/projects/map-ink/film_m.py').read(); i_=_M.index('def idx(t)'); _o="if i==0: out2(c,'m3',650,214,100,WH3,10); out2(c,'m4',650,368,138,(255,216,40),13)"; assert _o in _M; FR=_M[i_:].replace(_o,"if t<2.45: out2(c,'d1',620,190,120,WH3,12); out2(c,'d2',620,366,140,(255,216,40),14)")
exec(open('cuts.py').read())
if ARG[0].endswith('film_d.py') or ARG[1:2]==['none']: exec(FR if ARG[1:2]!=['none'] else FR.split("if __name__=='__main__':")[0])
