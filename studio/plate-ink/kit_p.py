exec(open('kit_s.py').read()); exec(open('frames_d.py').read().split("exec(open('frames_s.py').read().split(\"if __name__=='__main__':\")[0])")[1].split("if __name__=='__main__':")[0])
cv('boss','uncle',top=(44,58,120),leg=(40,46,90),hc=(34,26,34),hair='none',sk=(236,180,138)); cv('boss2','uncle',top=(150,60,140),leg=(90,40,90),hc=(96,50,36),hair='none',sk=(222,156,112)); cv('boss3','uncle',top=(30,140,140),leg=(20,80,90),hc=(150,152,166),hair='none',sk=(242,196,160))
cv('gr','uncle',top=(70,170,110),leg=(70,82,120),hc=(196,88,36),hair='none',sk=(246,198,160)); cv('mgr','uncle',top=(232,236,246),leg=(70,74,96),hc=(110,92,84),sk=(224,164,120)); cv('wt','boy',top=(226,64,60),cap=(250,248,240),leg=(50,46,60),sk=(222,160,112),apron=1)
for q in('boss','boss2','boss3','mgr'): C_[q].pop('mous',None)
GRS=[('gr',),('gr2',dict(top=(90,120,226),hc=(60,40,34),sk=(214,150,104))),('gr3',dict(top=(255,160,60),hc=(236,190,90),sk=(250,212,184))),('gr4',dict(top=(210,90,150),hc=(40,30,36),sk=(160,104,72))),('gr5',dict(top=(120,200,210),hc=(150,140,140),sk=(240,186,140)))]
for g in GRS[1:]: cv(g[0],'gr',**g[1])
def slick(c): TW.shp(TW.sm([(-224,580),(-240,430),(-170,310),(0,262),(176,300),(244,420),(226,580),(204,480),(150,404),(20,372),(-130,410),(-200,490)]),(34,26,34),11,-16,-14); c.drawPath(TW.sm([(-120,350),(0,310),(120,340)],False),TW.ln(10,(120,110,150)))
def quiff(c): TW.shp(TW.sm([(-224,560),(-236,410),(-170,300),(-120,196),(40,150),(200,200),(250,330),(226,560),(198,460),(110,396),(-40,410),(-190,470)]),(124,62,40),11,-18,-16); [c.drawPath(TW.sm([(-90+i*80,330),(-60+i*80,250),(0+i*70,214)],False),TW.ln(8,(196,120,80))) for i in range(3)]
def flat(c): TW.shp(TW.sm([(-232,560),(-228,400),(-170,312),(0,284),(170,312),(228,400),(232,560),(198,470),(60,400),(-120,420),(-198,480)]),(150,152,166),11,-16,-14); [c.drawCircle(q*78,574,66,TW.ln(12,(30,24,34))) for q in(-1,1)]; c.drawLine(-12,574,12,574,TW.ln(12,(30,24,34)))
def curls(col):
    def f(c): [ (c.drawCircle(228*math.cos(a),530+236*math.sin(a),62,P(col)),c.drawCircle(228*math.cos(a),530+236*math.sin(a),62,TW.ln(10))) for a in np.linspace(math.pi*1.02,math.pi*1.98,9)]; [c.drawCircle(150*math.cos(a),470+120*math.sin(a),60,P(col)) for a in np.linspace(math.pi*1.1,math.pi*1.9,6)]
    return f
def specs(c): [c.drawCircle(q*78,574,62,TW.ln(11,(40,30,40))) for q in(-1,1)]; c.drawLine(-16,574,16,574,TW.ln(11,(40,30,40)))
def suit(tie,lap=(30,36,80)):
    def f(): c=TW.c; TW.shp(TW.poly((-74,792),(74,792),(0,1040)),(252,252,255),8,sh=False); TW.shp(TW.sm([(-22,806),(22,806),(34,960),(0,1016),(-34,960)]),tie,7,-6,-6); [TW.shp(TW.poly((q*70,786),(q*126,820),(q*20,1090),(0,1050)),lap,8,sh=False) for q in(-1,1)]
    return f
def crabi(c,x,y,s,r=0,col=(232,60,44)):
    G(c,x,y,s,r)
    for q in(-1,1): [TW.limb([(q*70,10+i*18),(q*(130+i*6),-16+i*26),(q*(168+i*2),30+i*30)],15,col,6) for i in range(3)]; TW.limb([(q*70,-30),(q*130,-70),(q*120,-120)],22,col,7); TW.shp(TW.sm([(q*120,-110),(q*84,-170),(q*104,-216),(q*126,-170),(q*154,-210),(q*166,-150)]),col,8,-6,-6)
    TW.shp(TW.sm([(-104,10),(-80,-56),(0,-76),(80,-56),(104,10),(60,60),(0,72),(-60,60)]),col,10,-12,-12)
    for q in(-1,1): TW.limb([(q*28,-60),(q*32,-100)],9,col,5); c.drawCircle(q*33,-108,19,P(WH3)); c.drawCircle(q*33,-108,19,TW.ln(6)); c.drawCircle(q*33+4,-106,8,P(DK_))
    c.drawPath(TW.sm([(-34,16),(0,32),(34,16)],False),TW.ln(7)); c.restore()
def bib():
    c=TW.c; TW.shp(TW.sm([(-112,812),(0,842),(112,812),(142,960),(112,1086),(0,1108),(-112,1086),(-142,960)]),(255,253,244),9,-10,-10); crabi(c,0,980,.52)
def plate_(c,x,y,s,food='crab'):
    G(c,x,y,s); e=R(-210,-46,420,120); c.drawOval(R(-206,-22,430,124),P((40,16,40),.28)); c.drawOval(e,P((250,250,255))); c.drawOval(e,TW.ln(11)); c.drawOval(R(-150,-26,300,78),TW.ln(5,(150,180,220)))
    c.restore()
    if food=='crab': crabi(c,x,y-26*s,.98*s)
    if food=='shrimp': [shrimp(c,x+(i-2)*66*s,y-(10+30*(i%2))*s,.50*s,(-20,10,-8,16,-14)[i]) for i in range(5)]
def shrimp(c,x,y,s,r=0):
    G(c,x,y,s,r); TW.shp(TW.sm([(-70,60),(-100,-10),(-60,-86),(20,-100),(86,-60),(96,10),(70,16),(40,-30),(-6,-40),(-34,0),(-30,50)]),(255,140,96),11,-10,-10); [c.drawPath(TW.sm([a,b],False),TW.ln(7,(214,80,60))) for a,b in(((-94,-30),(-40,-12)),((-60,-86),(-22,-38)),((10,-100),(8,-44)),((70,-76),(44,-30)))]; TW.shp(TW.poly((-70,50),(-110,92),(-60,84),(-30,100),(-28,48)),(240,90,70),9); c.drawCircle(72,-22,9,P(DK_)); c.restore()
def stack(c,x,y,s,n):
    for i in range(n): e=R(x-190*s+((i*37)%9-4)*3*s,y-i*34*s-40*s,380*s,86*s); c.drawOval(e,P((250,250,255))); c.drawOval(e,TW.ln(9*s+2)); c.drawOval(R(e.left()+60*s,e.top()+18*s,260*s,44*s),TW.ln(4,(150,180,220)))
def cloth(c,w,y,h):
    """red and white table cloth in the front"""
    c.save(); p=TW.poly((-60,y),(w+60,y),(w+60,h+40),(-60,h+40)); c.drawPath(p,P((255,250,240))); c.clipPath(p,True); cx=w/2; n=15; K=[]
    for j in range(7):
        a,b=y+(h+60-y)*(j/7)**1.25,y+(h+60-y)*((j+1)/7)**1.25
        for i in range(-n,n): f=lambda X,Y:cx+X*(150+.34*(Y-y)); ((i+j)%2==0) and c.drawPath(TW.poly((f(i,a),a),(f(i+1,a),a),(f(i+1,b),b),(f(i,b),b)),P((226,54,58)))
    c.restore(); c.drawLine(-60,y,w+60,y,TW.ln(15))
def diner(w,h,day=True,seed=5):
    s=skia.Surface(w,h); c=s.getCanvas(); TW.use(c); f=h*.74; grad(c,w,h,[(30,150,170),(46,176,186),(70,190,190)])
    [c.drawRect(R(x,0,64,f),P((36,160,176))) for x in range(0,w,128)]
    for x in np.arange(w*.5-3*620,w+620,620):
        r=R(x+110,h*.15,400,h*.33); TW.box(r.left()-22,r.top()-22,r.width()+44,r.height()+44,(250,240,214),13,18); c.save(); c.clipRect(r); c.drawRect(r,P((130,210,250) if day else (40,44,110))); c.drawCircle(r.left()+300,r.top()+80,46,P((255,236,140) if day else (250,246,220))); c.drawRect(R(r.left(),r.top()+r.height()*.62,400,300),P((30,110,190) if day else (20,40,90))); [wl(c,[(r.left()+20+i*90,r.top()+r.height()*.74),(r.left()+50+i*90,r.top()+r.height()*.70),(r.left()+80+i*90,r.top()+r.height()*.74)],8,(220,246,255),.9) for i in range(4)]; c.restore(); c.drawRect(r,TW.ln(11)); c.drawLine(r.centerX(),r.top(),r.centerX(),r.bottom(),TW.ln(11))
    TW.box(-40,h*.56,w+80,f-h*.56+10,(190,104,54),13); [c.drawLine(x,h*.56,x,f,TW.ln(6,(120,60,34))) for x in range(0,w,110)]; TW.box(-40,h*.545,w+80,30,(232,150,80),11)
    c.drawRect(R(0,f,w,h),P((120,62,48))); [c.drawPath(TW.poly((w/2+(i)*190,f),(w/2+(i+1)*190,f),(w/2+(i+1)*420,h),(w/2+i*420,h)),P((236,196,140))) for i in range(-8,8,2)]; c.drawLine(0,f,w,f,TW.ln(12))
    for x in np.arange(w*.5-3*620,w+620,620): c.drawLine(x+310 if 0 else x,0,x,h*.10,TW.ln(9)); c.drawCircle(x,h*.17,150,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial((x,h*.17),190,[A8((255,236,150),170),A8((255,236,150),0)]))); TW.shp(TW.poly((x-50,h*.09),(x+50,h*.09),(x+104,h*.165),(x-104,h*.165)),(226,54,58),11,-10,-6); c.drawCircle(x,h*.172,24,P((255,246,190)))
    return finish(s)
def W_(c,kind,x,y,s,t,hat=None,tilt=0,**k): P1(kind,x,y,s,t,**{**dict(legs=False,tilt=tilt,blink=False),**k}); hat and hd(c,kind,x,y,s,t,tilt,hat)
HAT=dict(boss=slick,boss2=quiff,boss3=flat,mgr=specs); SU=dict(boss=suit((226,54,58)),boss2=suit((255,206,60),(108,40,100)),boss3=suit((255,140,60),(18,96,98)))
def boss(c,x,y,s,t,n='boss',tilt=0,**k): W_(c,n,x,y,s,t,HAT[n],tilt,**{**dict(front=SU[n]),**k})
def gra(c,x,y,s,t,n='gr',tilt=0,**k): W_(c,n,x,y,s,t,curls(C_[n]['hc']),tilt,**{**dict(front=bib),**k})
