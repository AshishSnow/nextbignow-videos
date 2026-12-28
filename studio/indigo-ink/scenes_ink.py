def B3(o,out,n,a,b=None,ca=INK,cb=ORG,bg=None): onq(out,o,n,1000,520,((a,150,205 if b else 320,ca,'Bold'),)+(((b,190,420,cb,'Bold'),) if b else ()),bg)
def z1(t):
    o=lay('gate'); out=base('gate',t); ramped(out,o,t+20,8,.05); man(out,o,'g4',2,t*1.2,-1,True,'walk'); w=lambda k,kd,v,f:man(out,o,[(p[0]+v*t*K,p[1],p[2]) for p in o.j[k]],kd,t*1.15+kd*.2,f,True,'walk'); w('g1',5,-20,-1); w('g6',1,26,1); w('g7',6,-24,-1); man(out,o,'g0',3); s=('NAYA','PLANE') if t<A(9)-.05 else ('BECHNA','HAI') if t<A(16)-.05 else ('KIRAYE','PAR'); B3(o,out,'b',*s); cm=cam(t,(0,.515,.5,1.03),(7,.56,.53,1.10))
    def ov(c,cm): x,y=cm.at((1104*K,206*K)); birds(c,t,5,330,-40,60); c.save(); c.translate(x,y); c.scale(cm.z,cm.z); tt(c,'1a',0,-48,56,INK); tt(c,'1b',0,50,84,ORG); c.restore(); label(c,'Delhi Airport, 2026',t,0); hand(c,'Naya plane khareeda',1490,880,t,A(7)-.6,50,BLU,-1.5,A(9)-.12); hand(c,'Bech diya',1490,880,t,A(9)-.06,60,ORG,1.5,A(16)-.12); hand(c,'Ab kiraya bharo',1490,880,t,A(16)-.06,56,ORG,-1.5)
    return out,cm,ov
def fieldc(n,gold,seed=0):
    """airfield with 'gold' planes painted, the rest left as pencil"""
    o=lay('field'); key=(n,gold)
    if getattr(o,'fk',None)==key: return o.fv
    ix=o.ix.astype(int)-1000; r=getattr(o,'rk',None)
    if r is None: o.rk=r=np.random.default_rng(4).permutation(443); o.mx=cv2.dilate((ix*((ix>0)&(ix<=442))).astype(np.float32),np.ones((5,5))).astype(int)
    m=o.mx; G0=234; on=(m>0)&(m<=n); C=np.full((CH,CW,3),255,np.uint8); g=on&(m>G0)&(m<=G0+gold); 
    if gold>0: C[g]=(255,140,36)
    C=cv2.GaussianBlur(C,(0,0),1.6); hid=((m>n)&(m>0)).astype(np.float32); o.fk=key; o.fv=(C,cv2.GaussianBlur(hid,(0,0),1)); return o.fv
def fieldp(t,n,gold,pale=0.):
    C,h=fieldc(n,gold); out=base('field',t); 
    if pale>0: out=cv2.addWeighted(out,1-pale,lay('field').S[V(t)],pale,0)
    out=cv2.multiply(out,C,scale=1/255)
    if h.max()>.01: out=cv2.blendLinear(np.full_like(out,(232,220,196)),out,h*.86,1-h*.86)
    return out
def z2(t):
    a=A(20)-.1; g=A(31)-.06; n=int(442*max(.02,eio(pr(t,a+.5,1.6)))); u=eo(pr(t,g,.6)); out=fieldp(t,n,int(41*u) if t>g else 0,.62*u); cm=cam(t,(a,.5,.55,1.04),(A(36),.5,.60,1.16))
    def ov(c,cm): birds(c,t,4,130,200,70); hand(c,'%d plane'%n,960,150,t,A(23)-.1,84,BLU,-1.5,g-.02,sub='IndiGo ke paas'); hand(c,'Sirf 41',960,150,t,g,92,ORG,-2,sub='Poori tarah apne'); label(c,'30 September 2026',t,a)
    return out,cm,ov
def z3(t):
    a=A(36)-.1; o=lay('factory'); out=base('factory',t); [man(out,o,[(p[0]+v*(t-a),p[1],p[2]) for p in o.j[f'g{i}']],20+i%7,(t*1.1+i*.3) if v else 0,1 if v>=0 else -1,False,'walk' if v else ps_,it) for i,(v,ps_,it) in enumerate(((46,'',None),(0,'up',None),(-40,'',None),(34,'',None),(0,'hold','paper'),(-30,'',None),(0,'up',None),(0,'stand','paper')))]; cm=cam(t,(a,.5,.55,1.12),(A(53),.5,.52,1.03))
    def ov(c,cm): label(c,'Plane factory',t,a); hand(c,'Ek saath sainkdon plane',960,190,t,A(39)-.1,62,BLU,-1.5,A(44)-.1,sub='Order'); hand(c,'Bhaari discount',960,195,t,A(49)-.1,84,ORG,-2.5,sub='Bada order')
    return out,cm,ov
def z4(t):
    a=A(53)-.1; o=lay('side'); out=base('side',t); man(out,o,'g0',2,t,1,False,'up'); man(out,o,'g1',5); man(out,o,[(p[0]-30*(t-a),p[1],p[2]) for p in o.j['g3']],21,t*1.1,-1,False,'walk'); cm=cam(t,(a,.45,.55,1.10),(A(63),.47,.54,1.06),(A(72),.55,.53,1.10))
    def ov(c,cm): x,y=cm.at(o.j['tag1'][0]); hand(c,'₹400 crore',620,330,t,A(58)-.1,78,GRN,-3,sub='IndiGo ko pada'); hand(c,'₹450 crore',1300,320,t,A(67)-.1,78,ORG,2.5,sub='Bazaar mein daam'); label(c,'Example hisaab',t,a)
    return out,cm,ov
def z5(t):
    a=A(72)-.1; g=A(81)-.1; o=lay('office'); out=base('office',t); sh=2.2*math.sin(t*9)*(a+1<t<a+2.6); p=lambda k,d:[(q[0]+d,q[1]+sh*(i),q[2]) for i,q in enumerate(o.j[k])]; u=eio(pr(t,a+.2,.9)); X=o.j['a'][0][0]; Y=o.j['b'][0][0]; m=(X+Y)/2; h=(o.j['a'][0][1]-o.j['a'][1][1]); gp=h*.235; man(out,o,p('a',(m-gp-X)*u),0,t*1.2 if u<1 else 0,1,False,'walk' if u<1 else 'shake'); man(out,o,p('b',(m+gp-Y)*u),3,t*1.2 if u<1 else 0,-1,False,'walk' if u<1 else 'shake'); man(out,o,'c',5,0,-1,False,'stand','paper'); onq(out,o,'p',400,170,(('LEASING CO.',56,105,INK,'Bold'),)); cm=cam(t,(a,.5,.56,1.05),(g,.5,.58,1.18),(A(92),.5,.57,1.12))
    def ov(c,cm):
        label(c,'Leasing company ka office',t,a,A(86)-.2); f=lambda s,p,al:(c.drawString(s,p[0]-F('Medium',30).measureText(s)/2,p[1],F('Medium',30),P(INK,al))); hand(c,'Bech diya!',960,170,t,A(78)-.05,76,ORG,-2,g-.03); hand(c,'+ ₹50 crore',640,190,t,A(81)-.05,72,GRN,-2.5,sub='Upar mile'); hand(c,'₹400 crore',1290,190,t,A(86)-.05,72,BLU,2,sub='Wapas haath mein')
    return out,cm,ov
def airsky(t,mode='day',seed=21,sp=26,hz=.95): S=skyl(mode,hz,seed); d=int((t*sp)%200); return S[:,20+d:20+d+CW].copy()
def z6(t):
    a=A(92)-.1; g=A(101)+.1; out=airsky(t,'day',21,18); fly(out,'jetair',CW*.46+14*math.sin(t*.7),CH*.46+9*math.sin(t*1.1),1.02,t,1.2*math.sin(t*.6)); puffs(out,CW*.86,CH*.44,t,5,46,2,1.0,(255,255,255),.8); cm=cam(t,(a,.5,.5,1.04),(A(106),.48,.5,1.12))
    def ov(c,cm):
        birds(c,t,4,250,900,-60); 
        for i,(s_,k) in enumerate((('Wahi rang',96),('Wahi staff',98),('Wahi flight',100))): hand(c,s_,430+i*530,880,t,A(k)-.08,50,GRN,(-2,1.5,-1)[i],g-.02)
        q=eo(pr(t,g,.35))
        if q>0:
            c.save(); c.translate(960,850+(1-q)*160); c.rotate(-1.5); r=skia.Rect.MakeXYWH(-360,-120,720,214); c.drawRect(r.makeOffset(6,10),skia.Paint(AntiAlias=True,Color=skia.Color(70,50,90,95),MaskFilter=BL(6))); c.drawRect(r,P(CRM)); p=P(INK); p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(3); c.drawRect(r,p); c.drawString('MAALIK',-320,-66,F('Medium',36),P(INK)); f=F('Bold',62); c.drawString('IndiGo',-320,-2,f,P(INK,.75)); u=eo(pr(t,A(103)-.08,.2)); u>0 and c.drawLine(-330,-20,-330+250*u,-28,skia.Paint(AntiAlias=True,Color=skia.Color(*ORG),StrokeWidth=9,StrokeCap=skia.Paint.kRound_Cap)); s_='Leasing company'; k=int(len(s_)*pr(t,A(103)+.12,.35)); c.drawString(s_[:k],-320,68,f,P(ORG)); c.restore()
    return out,cm,ov
CTY=['Mumbai','Jaipur','Bengaluru','Kolkata','Patna','Hyderabad','Ahmedabad','Chennai']
def z7(t):
    a=A(106)-.1; g=A(112)-.1; o=lay('land'); out=base('land',t); D0=o.j['c_Delhi'][0]; cm=cam(t,(a,.48,.40,1.22),(g,.48,.42,1.18),(CUT[0],.5,.5,1.0)); L=[('Delhi',c,a+.35+i*.5 if i<2 else g+.15+(i-2)*.36) for i,c in enumerate(CTY)]+[('Mumbai','Bengaluru',g+2.4),('Kolkata','Hyderabad',g+2.7),('Ahmedabad','Kolkata',g+3.0),('Mumbai','Chennai',g+3.2),('Jaipur','Hyderabad',g+3.4)]
    def ov(c,cm):
        pt=lambda n:cm.at(o.j['c_'+n][0]); pn=skia.Paint(AntiAlias=True,Color=skia.Color(*ORG),Style=skia.Paint.kStroke_Style,StrokeWidth=4.5,StrokeCap=skia.Paint.kRound_Cap)
        for x,y,s in L:
            u=eio(pr(t,s,.75)); 
            if u<=0: continue
            p0,p1=pt(x),pt(y); mx,my=(p0[0]+p1[0])/2,(p0[1]+p1[1])/2-.20*math.dist(p0,p1); q=lambda v:((1-v)**2*p0[0]+2*v*(1-v)*mx+v*v*p1[0],(1-v)**2*p0[1]+2*v*(1-v)*my+v*v*p1[1]); N=26
            for i in range(int(N*u)): i%2==0 and c.drawLine(*q(i/N),*q((i+1)/N),pn)
            v=u if u<1 else ((t-s)*.16)%1; X,Y=q(v); X2,Y2=q(min(1,v+.02)); c.save(); c.translate(X,Y); c.rotate(math.degrees(math.atan2(Y2-Y,X2-X))+90); pl_=skia.Path(); [pl_.moveTo(*z) if i==0 else pl_.lineTo(*z) for i,z in enumerate(((0,-19),(4,-8),(20,3),(20,8),(4,4),(3,14),(9,19),(9,22),(0,20),(-9,22),(-9,19),(-3,14),(-4,4),(-20,8),(-20,3),(-4,-8)))]; pl_.close(); c.drawPath(pl_,P(CRM)); ip=P(INK); ip.setStyle(skia.Paint.kStroke_Style); ip.setStrokeWidth(2.6); c.drawPath(pl_,ip); c.restore()
        for n,s in [('Delhi',a+.2)]+[(y,s+.6) for x,y,s in L[:8]]: x,y=pt(n); hand(c,n,min(max(x,130),W-150),y-(64 if n in('Bengaluru','Chennai') else -46),t,s,27,INK,0,f='Medium')
        hand(c,'Agla plane',1530,700,t,A(110)-.1,64,ORG,-2,g-.02,sub='Usi paise se'); hand(c,'Desh ki sabse badi airline',1500,720,t,A(119)-.1,46,ORG,-1.5,sub='Ek plane se shuru')
    return out,cm,ov
def mt(out,o,top,s,col=ORG): onq(out,o,'m',1000,600,((top,92,170,INK,'Medium'),(s,205,420,col,'Bold')))
def z8(t):
    a=CUT[0]; o=lay('hangar'); out=base('hangar',t); [man(out,o,[(p[0]+v*(t-a),p[1],p[2]) for p in o.j[f'g{i}']],20+i,t*1.1+i*.3 if v else 0,1 if v>=0 else -1,False,'walk' if v else q,it) for i,v,q,it in((0,-34,'',None),(1,0,'up',None),(2,28,'',None),(3,0,'stand','paper'))]; s='₹ ?' if t<A(139)-.05 else '₹10 lakh' if t<A(141)-.05 else '₹1 crore'; mt(out,o,'KIRAYA / MAHINA',s); cm=cam(t,(a,.5,.5,1.03),(A(139),.46,.53,1.10),(A(143),.38,.55,1.28))
    def ov(c,cm): chap(c,'2',t,a,A(139)-.15); label(c,'Hangar',t,a); hand(c,'₹10 lakh?',1150,190,t,A(139)-.05,84,BLU,-2,A(141)-.1); tick(c,False,1440,190,t,A(140)+.25,44,A(141)-.1); hand(c,'₹1 crore?',1150,190,t,A(141)-.05,84,BLU,2); tick(c,False,1440,190,t,A(142)+.15,44)
    return out,cm,ov
def z9(t):
    a=A(143)-.1; o=lay('trolley'); out=base('trolley',t); H_=o.j['hz'][0]; s='$4 lakh' if t<A(155)-.1 else '₹3.75 crore'; mt(out,o,'KIRAYA / MAHINA',s,BLU if s[0]=='$' else ORG); h=560*K; x=1500*K+3*math.sin(t*3); y=1010*K; man(out,o,[(x,y,1),(x,y-h,1)],22,0,-1,False,'push',None,True,1,.25,.5); cm=cam(t,(a,.56,.55,1.16),(A(152),.46,.53,1.06),(A(159),.40,.52,1.10))
    def ov(c,cm): label(c,'Naya Airbus A320',t,a,A(149)-.2); hand(c,'$4 lakh',1290,190,t,A(149)-.1,92,BLU,-2,A(152)-.05,sub='Har mahine, kareeb'); hand(c,'₹3.75 crore',1290,190,t,A(155)-.1,92,ORG,-2,sub='Yaani har mahine')
    return out,cm,ov
def z10(t):
    a=A(159)-.1; o=lay('rain'); out=base('rain',t,drift=16); mt(out,o,'KIRAYA CHALU','₹3.75 cr'); cm=cam(t,(a,.5,.5,1.05),(A(168),.42,.53,1.15))
    def ov(c,cm): rainf(c,t,190,.75); splash(c,t); hand(c,'Kiraya dena hi hai',1130,170,t,A(164)-.1,72,ORG,-2,sub='Plane ude ya khada rahe'); label(c,'Mumbai, baarish',t,a)
    return out,cm,ov
def z11(t):
    a=A(168)-.1; o=lay('vault'); out=base('vault',t); man(out,o,'a',0,0,-1,False,'up' if t>A(182) else 'stand'); cm=cam(t,(a,.45,.55,1.04),(A(182),.45,.56,1.12),(A(193),.62,.60,1.24))
    def ov(c,cm): hand(c,'Phir fayda kya?',960,160,t,A(168)-.02,72,INK,-1.5,A(171)-.1); hand(c,'₹500 crore phas jaate',960,170,t,A(173)-.1,76,ORG,-2,A(182)-.1,sub='Khareedte to ek hi plane mein'); hand(c,'Bechne ka sardard',900,170,t,A(188)-.1,72,ORG,-2,sub='Purana plane')
    return out,cm,ov
def scalep(t,ang,cd='$',cr='₹'):
    o=lay('scale0'); out=base('scale0',t); px,py,_=o.j['piv'][0]; un=(o.j['un'][1][0]-o.j['un'][0][0]); th=math.radians(ang); r=un*3.0; e=[(px-r*math.cos(th),py-r*math.sin(th)),(px+r*math.cos(th),py+r*math.sin(th))]
    for n,(x,y),s in(('pand',e[0],cd),('panr',e[1],cr)):
        q=spr(n); r_,a_=q.cut[V(t)]; h,w=a_.shape; top=q.bb[0]; cx=(q.bb[2]+q.bb[3])/2; dx=5*math.sin(t*1.9+(n=='panr')); blend(out,r_,a_,x-w/2+dx,y-12); f,m=card(300,300,((s,235,235,CRM,'Bold'),)); g=q.j['coin']; cyy=g[0][1]-top+y-12; blend(out,f,m,x-150+dx,cyy-150+3)
    fly(out,'beam',px,py,un/ (lay('beam').j['hz'][0][2]*0+1) if False else 1.0*un*6.4/ (spr('beam').bb[3]-spr('beam').bb[2])*1.06,t,-ang); return o,out
def z12(t):
    a=A(193)-.1; g=A(208)-.08; ang=1.6*math.sin((t-a)*1.7)*math.exp(-(t-a)*.12) if t<A(212)-.1 else lerp(0,-13,back(pr(t,A(212)-.1,.7))); o,out=scalep(t,ang); cm=cam(t,(a,.5,.5,1.03),(g,.5,.51,1.08),(A(226),.5,.5,1.14),)
    def ov(c,cm): hand(c,'Ek khatra',960,150,t,A(194)-.05,76,ORG,-2,A(197)-.1); hand(c,'Kiraya dollar mein',560,160,t,A(198)-.1,54,GRN,-2,g-.02); hand(c,'Ticket rupaye mein',1330,160,t,A(204)-.1,54,ORG,2,g-.02); hand(c,'Dollar ₹1 mehnga',1390,800,t,A(210)-.1,60,GRN,-1.5,A(216)-.08); hand(c,'₹900 crore ka asar',1390,800,t,A(219)-.12,72,ORG,-2,sub='IndiGo par kareeb')
    return out,cm,ov
def z13(t):
    a=A(226)-.1; g=A(239)-.1; out=fieldp(t,442,107+int(70*eio(pr(t,g,1.3))),.55); cm=cam(t,(a,.5,.58,1.12),(CUT[1],.5,.54,1.04))
    def ov(c,cm): birds(c,t,4,130,100,70,3); hand(c,'Tareeka badal raha hai',960,190,t,A(231)-.1,64,BLU,-1.5,A(235)-.1,sub='Isliye ab IndiGo'); hand(c,'100 mein se 40 plane',960,150,t,A(242)-.1,70,ORG,-1.5,sub='2030 tak, apne ya finance lease par'); label(c,'Plan: 2030',t,a)
    return out,cm,ov
def z14(t):
    a=CUT[1]; o=lay('gate'); out=base('gate',t); ramped(out,o,t,8,.055,'',False,.2); [man(out,o,[(p[0]-22*(t-a),p[1],p[2]) for p in o.j[k]],kd,t*1.15+kd*.2,-1,True,'walk') for k,kd in(('g0',5),('g1',2),('g7',6))]; man(out,o,'g4',21,0,1,False,'up'); B3(o,out,'b','RAMP','KYUN?'); cm=cam(t,(a,.36,.60,1.18),(A(264),.33,.62,1.34))
    def ov(c,cm): birds(c,t,4,260,1200,-60); chap(c,'3',t,a,A(264)-.1)
    return out,cm,ov
def z15(t):
    a=A(264)-.1; g=A(273)-.12; o=lay('runway'); out=base('runway',t); u=pr(t,g-.1,A(278)-g+.2); x=CW*(.50-.10*u-.52*u**2.2); yb=.660*CH; yv=yb-CH*.42*max(0,u-.12)**1.6; rot=0 if u<.12 else 13*min(1,(u-.12)/.25); s=.78
    if u<.25: blend(out,(170,164,216),card(900,40,())[1]*0+cv2.GaussianBlur(cv2.ellipse(np.zeros((40,900),np.uint8),(450,20),(420,12),0,0,360,200,-1),(0,0),3),x-430,yb+CH*.098,op=1-u*4,mul=True)
    if u>0: puffs(out,x+CW*.17,yv+CH*.055,t,6,70,14,.9,(236,232,230),.6)
    fly(out,'jetside',x,yv,s,t,-rot); cm=cam(t,(a,.5,.55,1.12),(g,.5,.54,1.06),(A(278),.42,.48,1.04))
    def ov(c,cm): birds(c,t,5,240,300,60); label(c,'Bengaluru runway',t,a); hand(c,'Kamai ₹0',960,190,t,A(269)-.1,84,ORG,-2,g-.02,sub='Zameen par khada plane'); hand(c,'Kamai sirf hawa mein',1180,840,t,A(274)-.1,66,GRN,-1.5)
    return out,cm,ov
def PW(p,w): q=skia.Paint(p); q.setStrokeWidth(w); return q
def wheel(out,o,k,off,t,face):
    """wheelchair passenger with a helper"""
    p=k; face=1 if o.j['r1_20'][0][0]>o.j['r1_0'][0][0] else -1; h=p[0][1]-p[1][1]; man(out,o,[(q[0]-face*h*.44,q[1],q[2]) for q in p],21,t*1.0,face,False,'push'); man(out,o,[(q[0],q[1]-h*.045,q[2]) for q in p],3,0,face,False,'sit',None,False); x,y,z=p[0]; r=h*.17; S=int(r*4); a=np.zeros((S,S,4),np.uint8); s=skia.Surface(a); c=s.getCanvas(); c.clear(skia.Color(0,0,0,0)); q=S/2; pn=skia.Paint(AntiAlias=True,Color=skia.Color(62,38,30),Style=skia.Paint.kStroke_Style,StrokeWidth=max(2,h*.016)); X=q-face*r*.25; c.drawCircle(X,q,r,pn); [c.drawLine(X,q,X+r*math.cos(b+t*2*face),q+r*math.sin(b+t*2*face),PW(pn,1.4)) for b in np.linspace(0,2*math.pi,9)[:-1]]; c.drawCircle(X+face*r*1.75,q+r*.55,r*.42,pn); pn2=skia.Paint(pn); pn2.setColor(skia.Color(40,80,168)); pn2.setStrokeWidth(h*.03); c.drawLine(X-face*r*.4,q-r*1.0,X+face*r*1.5,q-r*.95,pn2); c.drawLine(X-face*r*.5,q-r*1.9,X-face*r*.4,q-r*.9,pn2); s.flushAndSubmit(); blend(out,np.where(a[...,3:]>0,a[...,:3]*255./np.maximum(a[...,3:],1),0).clip(0,255).astype(np.uint8),a[...,3],x-q,y-r-q+0,z,o.z)
def z16(t):
    a=A(278)-.1; o=lay('rampc'); out=base('rampc',t); g=A(287)-.1; ramped(out,o,t-a,5,.045,'',False,.165); wheel(out,o,along(o,[f'r1_{i}' for i in range(20,-1,-1)] if o.j['r1_0'][0][0]>o.j['r1_20'][0][0] else [f'r1_{i}' for i in range(21)],((t-a)*.045+.065)*2),0,t,0); cm=cam(t,(a,.40,.55,1.12),(g,.42,.56,1.18),(A(294),.48,.62,1.40))
    def ov(c,cm): hand(c,'Bag kheencho, seedha chalo',900,160,t,A(281)-.1,62,BLU,-1.5,g); hand(c,'Wheelchair bhi yahin se',960,160,t,g+.1,64,GRN,-1.5)
    return out,cm,ov
def clk(c,x,y,r,mn,t,a):
    k=back(pr(t,a,.3))
    if k<=0: return
    c.save(); c.translate(x,y); c.scale(k,k); c.drawCircle(5,9,r,skia.Paint(AntiAlias=True,Color=skia.Color(70,50,90,95),MaskFilter=BL(8))); c.drawCircle(0,0,r,P(CRM)); p=P(INK); p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(6); c.drawCircle(0,0,r,p); c.drawArc(skia.Rect.MakeLTRB(-r*.80,-r*.80,r*.80,r*.80),-90,24*mn,True,P((255,170,70) if mn>7.5 else (120,190,120),.85)); [c.drawLine(r*.86*math.sin(i*math.pi/6),-r*.86*math.cos(i*math.pi/6),r*.95*math.sin(i*math.pi/6),-r*.95*math.cos(i*math.pi/6),PW(p,4)) for i in range(12)]; f=F('Bold',r*.72); s='%d'%round(mn); w=f.measureText(s); c.drawString(s,-w/2,r*.20,f,P(INK)); f=F('Medium',r*.23); w=f.measureText('minute'); c.drawString('minute',-w/2,r*.50,f,P(INK)); c.restore()
def z17(t):
    a=A(294)-.1; g=A(304)-.1; o=lay('three'); out=base('three',t); ramped(out,o,t,7,.075,'',True); ramped(out,o,t,5,.075,'B',True,.1); t>g+.6 and ramped(out,o,t,7,.075,'R',True,.3); [man(out,o,[(p[0]-24*(t-a),p[1]+8*(t-a),p[2]) for p in o.j[f'g{i}']],i+1,t*1.15+i*.2,-1,True,'walk') for i in range(3)]; cm=cam(t,(a,.52,.55,1.10),(g,.50,.54,1.18),(A(325),.54,.52,1.08)); v=13-6*eio(pr(t,A(315)-.15,.8))
    def ov(c,cm): clk(c,1560,400,150,v,t,A(300)-.15); hand(c,'2 darwaaze se',700,150,t,A(296)-.1,62,BLU,-1.5,g-.02); hand(c,'Teesra darwaaza khula',700,150,t,A(307)-.1,62,ORG,-1.5,A(314)-.1); hand(c,'6 minute bache',700,150,t,A(318)-.1,72,GRN,-1.5)
    return out,cm,ov
def z18(t):
    a=A(325)-.1; g=A(336)-.1; e=A(348)-.1; o=lay('hillsc'); u=pr(t,a,A(355)-a); S=o.sky; out=base('hillsc',t); sx,sy=lerp(260,1700,u)*K,(560-330*math.sin(math.pi*(.12+.76*u)))*K; m=np.zeros((420,420),np.uint8); cv2.circle(m,(210,210),66,255,-1,cv2.LINE_AA); m=cv2.max(m,(cv2.GaussianBlur(m,(0,0),46)*.9).astype(np.uint8)); blend(out,np.full((420,420,3),(255,206,96),np.uint8),m,sx-210,sy-210,op=.95)
    for i in range(5):
        s=A(331)-.3+i*.42; v=(t-s)/2.3
        if 0<v<1: fly(out,'jetair',lerp(CW+260,-260,v),(210+i*66)*K-60*math.sin(math.pi*v),.36,t,3-6*v)
    cm=cam(t,(a,.5,.5,1.04),(A(355),.5,.5,1.10))
    def ov(c,cm):
        birds(c,t,5,420,0,50); hand(c,'Din mein ausat 5 udaan',960,820,t,A(332)-.1,66,BLU,-1.5,g-.02); hand(c,'30 minute roz bache',960,820,t,A(346)-.1,72,GRN,-1.5,e-.02,sub='5 baar × 6 minute'); hand(c,'400 se zyada plane',960,820,t,e+.1,72,ORG,-1.5); label(c,'Subah se raat tak',t,a)
        for i in range(5): hand(c,str(i+1),700+i*130,680,t,A(331)+.2+i*.42,46,ORG,(-4,3,-2,4,-3)[i],e)
    return out,cm,ov
def z19(t):
    a=A(355)-.1; g=A(363)-.1; out=airsky(t,'morn',33,34); fly(out,'jetair',CW*.50,CH*.47+10*math.sin(t*1.2),.94,t,1.5*math.sin(t*.8)); puffs(out,CW*.88,CH*.45,t,5,56,2,1.,(255,255,255),.8); cm=cam(t,(a,.5,.5,1.04),(OFF,.5,.5,1.12))
    def ov(c,cm): birds(c,t,4,240,300,50); hand(c,'Kiraya utna hi',960,150,t,A(356)-.1,70,INK,-1.5,A(359)-.1); hand(c,'Jitna zyada udega,',960,150,t,A(360)-.1,66,BLU,-1.5); hand(c,'har seat par bojh utna kam',960,880,t,g+.1,66,GRN,1.2)
    return out,cm,ov
# ---- 4
def cabinp(t,it=None,md=(0,0,0,0,0,0,0,0,0)):
    o=lay('cabinf'); out=base('cabinf',t)
    for i in(7,8,4,5,6,0,1,2,3): bust(out,o,f's{i}',(0,1,3,5,2,4,6,3,1)[i],md[i],(0,0,0,0,0,0,0,0,0)[i],(it or {}).get(i),t,1.18)
    return o,out
def z20(t):
    a=OFF-.06; o,out=cabinp(t,{0:'₹6,800',1:'₹3,200' if t>B(8)-.2 else None},(1 if t>B(12) else 0,0,0,0,0,0,0,0,0)); cm=cam(t,(a,.40,.52,1.14),(B(8),.33,.545,1.34),(B(17),.33,.56,1.42),(B(23),.35,.55,1.34))
    def ov(c,cm): chap(c,'4',t,a,B(20)-.1); hand(c,'Dhokha hua?',1180,170,t,B(21)-.05,84,ORG,-2,sub='Seat same, flight same'); label(c,'Example fare',t,a)
    return out,cm,ov
def order(n,seed=3,_c={}):
    if (n,seed) not in _c: _c[(n,seed)]=np.random.default_rng(seed).permutation(n)
    return _c[(n,seed)]
SCOL=np.float32([(140,214,130),(255,190,90),(240,104,84)])
def seatp(t,fn):
    o=lay('seatmap'); ix=o.ix.astype(int)-2000; ok=(ix>0)&(ix<=180); C=np.full((181,3),255,np.float32); C[1:]=fn(np.arange(180)); m=np.full((CH,CW,3),255,np.float32); m[ok]=C[ix[ok]]; return cv2.multiply(base('seatmap',t),cv2.GaussianBlur(m,(0,0),1.8).astype(np.uint8),scale=1/255)
def sold(fr):
    o=order(180); k=[int(60*x) for x in fr]
    def f(i):
        r=o[i]; C=np.full((len(i),3),252,np.float32)
        for b in range(3): C[(r>=60*b)&(r<60*b+k[b])]=SCOL[b]
        return C
    return f
def z21(t):
    a=B(23)-.1; out=seatp(t,sold((eio(pr(t,B(45)-.1,1.1)),eio(pr(t,B(50),1.1)),.8*eio(pr(t,B(57),1.0))))); cm=cam(t,(a,.47,.5,1.03),(B(60),.50,.5,1.13))
    def ov(c,cm):
        hand(c,'Saari seat ek daam par nahi',960,140,t,B(27)-.1,60,ORG,-1.2,B(33)-.1); hand(c,'180 seat',960,140,t,B(37)-.1,72,BLU,-1.5,B(42)-.1)
        for i,(s_,k,col) in enumerate((('₹3,200',45,GRN),('₹4,900',50,(196,112,10)),('₹6,800',57,ORG))): hand(c,s_,520+i*440,870,t,B(k)-.02,64,col,(-2,1.5,-1.5)[i],sub=('Pehle','Phir','Aakhir mein')[i])
        label(c,'Example fare',t,a)
    return out,cm,ov
def z22(t):
    a=B(60)-.1; o=lay('counter'); out=base('counter',t); onq(out,o,'b',1000,190,(('AAKHRI DIN: ₹6,800',118,136,CRM,'Bold'),),BLU); [man(out,o,f'd{i}',(5,1,4,0)[i],0,(1,1,-1,-1)[i],False,'stand',None,False) for i in range(4)]; u=t-a; rn=lambda k,kd,x0,v,bag,s=1.0:man(out,o,[(p[0]+x0+v*u,p[1],p[2]) for p in o.j[k]],kd,t*2.3+kd*.2,1 if v>0 else -1,bag,'run',None,True,s); rn('g0',0,-160,250,False,1.1); rn('g2',5,320,-230,True,1.1); rn('g1',6,-760,210,True,1.15); rn('g3',2,560,-150,False); cm=cam(t,(a,.5,.52,1.04),(B(76),.5,.54,1.13))
    def ov(c,cm):
        label(c,'Airport counter',t,a); hand(c,'Jise jaana hi hai',960,480,t,B(66)-.1,64,ORG,-1.5,B(69)-.1); [hand(c,s_,500+i*460,480,t,B(k)-.08,58,BLU,(-2,1.5,-1.5)[i],B(72)-.1) for i,(s_,k) in enumerate((('Shaadi',69),('Interview',70),('Emergency',71)))]; hand(c,'Wo daam nahi dekhta',960,480,t,B(73)-.1,64,ORG,-1.5)
    return out,cm,ov
def z23(t):
    a=B(76)-.1; g=B(83)-.1; o=lay('window'); u=pr(t,g-.4,3.2); S=skyl('day',.95,21)[:,40:].copy(); hy=int(CH*(.33+.20*u**1.3)); 
    if hy<CH: G=np.zeros((CH-hy,S.shape[1],3),np.uint8); G[:]=(142,192,112); k=max(6,int(60*(1-u))); [cv2.rectangle(G,(int((i*160*(1-.5*u)-t*90)%2400)-120,int((8+(i*29)%120)*(1-.5*u))),(int((i*160*(1-.5*u)-t*90)%2400)-120+k*2,int((8+(i*29)%120)*(1-.5*u))+k),[(204,192,120),(98,152,88),(236,214,170),(210,110,84)][i%4],-1) for i in range(26)]; S[hy:]=G
    out=base('window',t,S,0); [bust(out,o,f's{i}',(5,3)[i],0,0,None,t,1.0) for i in(0,1)];  cm=cam(t,(a,.5,.5,1.02),(B(92),.5,.5,1.13))
    def ov(c,cm): X,Y=cm.at((CW/2,CH*.735)); hand(c,'Khaali seat',X,Y,t,B(78)-.1,48,ORG,-2,B(90)-.08); hand(c,'₹0',X,Y,t,B(90)-.05,110,ORG,-3); hand(c,'Airline ka darr',960,150,t,B(80)-.1,72,ORG,-1.5,g); hand(c,'Plane ud gaya, to seat ki keemat zero',960,150,t,B(87)-.1,56,INK,-1)
    return out,cm,ov
def z24(t):
    a=B(92)-.1; g=B(106)-.1; o=order(180,8); k=int(36*eio(pr(t,B(101)-.2,1.0))); f=(lambda i:np.where((o[i]<k)[:,None],np.float32([[244,110,90]]),np.float32([[150,206,232]]))) if t<g else sold((eio(pr(t,B(109)-.2,1.0)),eio(pr(t,B(111),.7)),eio(pr(t,B(116)-.2,.8)))); out=seatp(t,f); cm=cam(t,(a,.55,.5,1.20),(g,.50,.5,1.10),(CUT[2],.47,.5,1.03))
    def ov(c,cm): label(c,'July se September 2026',t,a,B(116)-.3); hand(c,'100 mein se 20 khaali',960,140,t,B(102)-.12,72,ORG,-1.5,g-.02,sub='IndiGo ki seat, kareeb'); hand(c,'Shuru mein sasti',560,150,t,B(109)-.1,62,GRN,-2,sub='Taaki plane bhare'); hand(c,'Ant mein mehngi',1330,150,t,B(116)-.1,62,ORG,2,sub='Taaki kamai ho')
    return out,cm,ov
# ---- 5
def z26(t):
    a=CUT[2]; o=lay('fuel'); out=base('fuel',t); man(out,o,'w',21,0,-1,False,'hold'); man(out,o,'w2',24,0,1,False,'stand','paper'); g=B(143)-.15; r=int(41*eio(pr(t,g,1.0))); 
    if t<B(131)-.1: B3(o,out,'b','KAMAYE','₹100')
    elif t<g: B3(o,out,'b','JUL SE SEP','2026')
    else: B3(o,out,'b','FUEL','₹%d'%max(1,r))
    puffs(out,o.j['w'][1][0]-420,o.j['w'][1][1]+40,t,4,-30,-26,.7,(214,208,214),.5); cm=cam(t,(a,.5,.52,1.04),(B(140),.42,.56,1.14),(B(150),.36,.58,1.28))
    def ov(c,cm): birds(c,t,4,300,900,-50); chap(c,'5',t,a,B(131)-.1); hand(c,'₹41 sirf fuel',1150,190,t,B(146)-.1,84,ORG,-2,sub='₹100 mein se')
    return out,cm,ov
def z27(t):
    a=B(150)-.1; g=B(163)-.1; o=lay('share'); out=base('share',t); its=((0,151,'Kiraya',1),(1,152,'Staff',1),(2,153,'Airport',-1),(3,154,'Repair',-1)); mv=lambda i:[(p[0]+(150 if i==0 else -150 if i==3 else 0),p[1],p[2]) for p in o.j[f'p{i}']]; [man(out,o,mv(i),(0,4,1,6)[i],0,fc,False,'hold' if t>B(k)-.1 else 'stand','money' if t>B(k)-.1 else None,i in(0,3)) for i,k,s_,fc in(its[1],its[2],its[0],its[3])]; cm=cam(t,(a,.5,.55,1.03),(g,.5,.56,1.09),(B(171),.5,.55,1.05))
    def ov(c,cm):
        for i,k,s_,fc in its: x,y=cm.at(mv(i)[1]); hand(c,s_,x,y-46,t,B(k)-.06,40,BLU,(-2,1.5,-1.5,2)[i])
        hand(c,'Dollar ka asar',960,330,t,B(156)-.1,40,BLU,-1,g); hand(c,'Baaki kareeb ₹67',960,150,t,B(159)-.1,76,ORG,-1.5,g-.02); hand(c,'Kamaye ₹100, kharch ₹108',960,150,t,B(166)-.1,72,ORG,-1.5)
    return out,cm,ov
def pageq(o,n): return np.float32([p[:2] for p in o.j[n]])
def red(out,q,u,col,seed):
    if u<=0: return out
    M=cv2.getPerspectiveTransform(np.float32([[0,0],[1,0],[1,1],[0,1]]),q); Mi=np.linalg.inv(M); x0,y0=q.min(0).astype(int); x1,y1=q.max(0).astype(int); X,Y=np.meshgrid(np.arange(x0,x1),np.arange(y0,y1)); D_=Mi[2,0]*X+Mi[2,1]*Y+Mi[2,2]; U=(Mi[0,0]*X+Mi[0,1]*Y+Mi[0,2])/D_; Vv=(Mi[1,0]*X+Mi[1,1]*Y+Mi[1,2])/D_; d=np.hypot(U-.5,(Vv-.55)*1.1)+FL[y0:y1,x0:x1]*.55; m=np.clip((u*1.05-d)/.05,0,1)*((U>.03)&(U<.97)&(Vv>.03)&(Vv<.97)); ed=np.clip(1-np.abs(u*1.05-d-.04)/.05,0,1)*.35; c=np.float32(col)/255; s=out[y0:y1,x0:x1]; k=m[...,None]*.80; s2=s*(1-k)+k*np.float32([244,236,206]); s[:]=np.clip(s2*(1-m[...,None]*(1-c)*(1+ed[...,None])),0,255).astype(np.uint8); return out
def pgt(out,o,n,lines): o.j['q_'+n]=o.j[n]; onq(out,o,n,700,930,lines)
def z28(t):
    a=B(171)-.1; g=B(180)-.1; e=B(189)-.1; o=lay('ledger'); out=base('ledger',t); out=red(out,pageq(o,'pgR'),eo(pr(t,B(173)-.1,1.5)),(250,150,130),1); out=red(out,pageq(o,'pgL'),eo(pr(t,e+.2,1.5)),(160,220,150),2)
    if t>B(174)-.1: pgt(out,o,'pgR',(('3 MAHINE',62,130,INK,'Medium'),('NUKSAAN',96,250,INK,'Bold'),('₹1,900',170,480,ORG,'Bold'),('CRORE',120,620,ORG,'Bold')))
    if t>B(191)-.1: pgt(out,o,'pgL',(('2024-25',72,130,INK,'Medium'),('MUNAFA',96,250,INK,'Bold'),('₹7,000',170,480,GRN,'Bold'),('CRORE +',120,620,GRN,'Bold')))
    cm=cam(t,(a,.60,.5,1.16),(e,.62,.5,1.22),(e+1.1,.49,.5,1.03),(B(206),.46,.5,1.08))
    def ov(c,cm): label(c,'IndiGo ka khaata',t,a,B(173)); hand(c,'Sabse badi airline, phir bhi ghaata',960,880,t,B(186)-.1,52,ORG,-1,e)
    return out,cm,ov
def z29(t):
    a=B(206)-.1; o,out=scalep(t,lerp(3,-13,back(pr(t,B(208)-.1,.7)))); cm=cam(t,(a,.5,.5,1.05),(B(215),.5,.5,1.16))
    def ov(c,cm): hand(c,'Poora khel badal gaya',1370,800,t,B(211)-.1,60,ORG,-1.5,sub='Fuel aur dollar badla, to')
    return out,cm,ov
def z30(t):
    a=B(215)-.1; g=B(230)-.1; o,out=cabinp(t,None,(1,0,2,0,0,2,0,0,0)); p=mix(o.j['aisle2'][0],o.j['aisle'][0],.25+.25*pr(t,a,6)),mix(o.j['aisle2'][1],o.j['aisle'][1],.25+.25*pr(t,a,6)); man(out,o,p,5,t*1.0,1,False,'hold','paper',True); cm=cam(t,(a,.5,.55,1.06),(B(243),.5,.56,1.18))
    def ov(c,cm):
        label(c,'Har cheez ke paise',t,a); [hand(c,s_,460+i*500,190,t,B(k)-.08,60,BLU,(-2,1.5,-1.5)[i],g-.02) for i,(s_,k) in enumerate((('Seat: ₹',218),('Khaana: ₹',222),('Extra bag: ₹',225)))]; hand(c,'+ ₹590',960,190,t,B(236)-.1,100,ORG,-2,sub='Har yaatri se, ticket ke alaawa')
    return out,cm,ov
def z31(t):
    a=B(243)-.1; o=order(180,5); k=int(36*eio(pr(t,B(251)-.15,1.0))); e=B(260)-.1; gl=.5+.5*math.sin((t-e)*8) if t>e else 0; out=seatp(t,lambda i:np.where((o[i]<k)[:,None],np.float32([[120-50*gl,214,120-50*gl]]),np.float32([[222,214,214]]))); cm=cam(t,(a,.47,.5,1.03),(CUT[3],.53,.5,1.16))
    def ov(c,cm): hand(c,'Seat chunte waqt ruko',960,140,t,B(246)-.1,66,INK,-1.2,B(250)-.1); hand(c,'20% seat free',960,145,t,B(253)-.1,84,GRN,-1.5,sub='Kareeb'); hand(c,'Pehle wahi dhoondho',960,880,t,e+.1,62,ORG,1.2)
    return out,cm,ov
# ---- 6
def z32(t):
    a=CUT[3]; g=B(270)-.1; o=lay('home'); out=base('home',t); p=o.j['s']; bob=2*math.sin(t*1.4); man(out,o,[(p[0][0],p[0][1],1),(p[1][0],p[1][1]+bob,1)],4,0,1,False,'sit','phone',False,1.12,.25,.5); onq(out,o,'ph',400,320,(('GOA',110,150,ORG,'Bold'),('TRIP',90,250,BLU,'Bold'))); cm=cam(t,(a,.5,.5,1.02),(B(277),.55,.53,1.09))
    def ov(c,cm): chap(c,'6',t,a,g-.05); label(c,'Ghar, Delhi',t,a); hand(c,'Plan badal gaya',1230,470,t,g+.02,66,ORG,-2,B(273)-.05); hand(c,'Paise doob gaye?',1230,470,t,B(273)-.03,62,INK,-2,B(276)-.1); hand(c,'Nahi!',1230,470,t,B(276)-.05,110,GRN,-3)
    return out,cm,ov
def scr(out,o,lines): onq(out,o,'s',600,1180,lines)
def z33(t):
    a=B(277)-.1; g=B(280)-.1; e=B(293)-.1; o=lay('phonet'); out=base('phonet',t); 
    if t<g: L=(('NAYA',120,470,ORG,'Bold'),('NIYAM',120,610,INK,'Bold'))
    else: L=(('Booking ke baad',54,250,INK,'Medium'),('48',300,560,BLU,'Bold'),('ghante',84,670,BLU,'Medium'))+((('Cancel charge',54,850,INK,'Medium'),('₹0',200,1050,GRN,'Bold')) if t>B(287)-.05 else ())
    scr(out,o,L); cm=cam(t,(a,.5,.5,1.04),(g,.5,.5,1.12),(e,.5,.5,1.16),(e+.8,.52,.5,1.05),(B(318),.52,.5,1.10))
    def ov(c,cm): hand(c,'2 shart',400,250,t,B(294)-.1,72,ORG,-2.5); hand(c,'Airline ki website ya app',1510,430,t,B(297)-.1,50,BLU,1.5,sub='1. Ticket kahan se'); hand(c,'Kam se kam 7 din door',1510,690,t,B(311)-.1,50,BLU,-1.5,sub='2. Desh ke andar ki flight')
    return out,cm,ov
def z34(t):
    a=B(318)-.1; g=B(324)-.1; o=lay('phonet'); out=base('phonet',t); ok=t>B(329)-.1; n='RAHUL'[:max(1,int(5*pr(t,B(329)-.1,.45)))]; L=(('Ticket par naam',54,280,INK,'Medium'),('RAHLU',150,470,INK,'Bold','c',.94,t>B(321)-.1))+(((n,170,720,GRN,'Bold'),) if ok else ()); scr(out,o,L); cm=cam(t,(a,.5,.42,1.18),(B(333),.5,.46,1.30))
    def ov(c,cm): hand(c,'Spelling galat?',400,250,t,B(320)-.1,58,ORG,-2); hand(c,'24 ghante mein',1510,320,t,g+.02,60,BLU,2,sub='Bata do'); hand(c,'Free mein theek',1510,850,t,B(329)-.1,62,GRN,-2)
    return out,cm,ov
def brd(out,o,rows): onq(out,o,'b',1300,352,(('DEPARTURES',46,62,(150,190,235),'Medium',40),)+tuple(q for i,(l,r,col) in enumerate(rows) for q in((l,62,148+i*88,CRM,'Bold',40,.45),(r,62,148+i*88,col,'Bold',-40,.5))))
def wait(out,o,t,md=0): [man(out,o,f's{i}',k,0,fc,False,'sit','phone' if i%2 else None,False,1.04) for i,(k,fc) in enumerate(((0,1),(1,-1),(4,1),(3,-1),(5,1),(2,-1)))]
def z35(t):
    a=B(333)-.1; g=B(345)-.1; o=lay('lounge'); out=base('lounge',t); G=(130,226,140); Y=(255,204,96); R_=(255,130,104); l=t>B(334)-.1; cx=t>B(351)-.1; brd(out,o,(('BOM  07:10','ON TIME',G),('GOI  08:20','6+ GHANTE LATE' if l else 'ON TIME',Y if l else G),('BLR  09:45','CANCELLED' if cx else 'ON TIME',R_ if cx else G))); wait(out,o,t); man(out,o,[(p[0]+36*(t-a),p[1],p[2]) for p in o.j['g0']],6,t*1.1,1,True,'walk'); man(out,o,'g1',5,0,-1,True,'up' if cx else 'stand'); cm=cam(t,(a,.5,.48,1.04),(g,.5,.46,1.10),(B(367),.5,.46,1.16))
    def ov(c,cm): label(c,'Airport lounge',t,a); hand(c,'Poora refund, ya doosri flight',960,820,t,B(339)-.1,62,GRN,-1.2,g-.02,sub='6 ghante se zyada late?'); hand(c,'₹10,000 tak muaavza',960,820,t,B(358)-.1,70,ORG,-1.2,sub='Samay par bataye bina cancel? Refund +')
    return out,cm,ov
def z36(t):
    a=B(367)-.1; o=lay('lounge'); fl=max(0,math.sin(t*2.6+1))**24; out=base('lounge',t,skyl('rain',.6,9),14); out=np.clip(out*np.float32([.84,.87,.98])*(1+.35*fl)+fl*16,0,255).astype(np.uint8); G=(130,226,140); brd(out,o,(('BOM  07:10','MAUSAM KHARAB',(255,204,96)),('GOI  08:20','MAUSAM KHARAB',(255,204,96)),('BLR  09:45','CANCELLED',(255,130,104)))); wait(out,o,t); man(out,o,'g1',5,0,-1,True,'stand'); cm=cam(t,(a,.52,.48,1.12),(B(375),.54,.47,1.20))
    def ov(c,cm): c.save(); c.clipRect(skia.Rect.MakeXYWH(20,130,W-40,600)); rainf(c,t,120,.45); c.restore(); hand(c,'Muaavza nahi milta',960,820,t,B(372)-.1,72,ORG,-1.5,sub='Mausam jaisi wajah ho, to')
    return out,cm,ov
def z36b(t):
    a=B(375)-.1; o=lay('phonet'); out=base('phonet',t); its=(('48 ghante','Free cancel'),('24 ghante','Naam theek'),('6+ ghante late','Poora refund'),('Cancel hui','₹10,000 tak')); L=(('MERE HAQ',84,190,ORG,'Bold'),)
    for i,(p,q) in enumerate(its):
        if t>a+.45+i*.24: L+=((p,46,330+i*220,INK,'Medium'),(q,70,410+i*220,GRN,'Bold'))
    scr(out,o,L); f=max(0,1-abs(t-B(385)-.12)/.16); cm=cam(t,(a,.5,.5,1.05),(CUT[4],.5,.5,1.16))
    def ov(c,cm): hand(c,'DGCA ke niyam',400,250,t,B(376)-.1,56,BLU,-2,sub='Har airline ke liye'); hand(c,'Screenshot le lo',1510,300,t,B(384)-.05,56,ORG,2); f>0 and c.drawRect(skia.Rect.MakeWH(W,H),P((255,255,255),.6*f))
    return out,cm,ov
def z37(t):
    a=CUT[4]; g=B(401)-.1; o=lay('dusk'); out=base('dusk',t); ramped(out,o,t,6,.05); man(out,o,'g0',2,0,1,True,'stand'); man(out,o,'g1',5,t,1,True,'walk') if False else None; B3(o,out,'b',*(('NAAM','INDIGO') if t<g else ('MAALIK','KOI AUR')),INK,BLU if t<g else ORG); cm=cam(t,(a,.5,.52,1.04),(B(407),.44,.60,1.26))
    def ov(c,cm): birds(c,t,6,260,200,50); label(c,'Delhi Airport, shaam',t,a)
    return out,cm,ov
def z38(t):
    a=B(407)-.1; o=lay('city'); out=base('city',t); u=(t-a)/9.5; fly(out,'jetair',lerp(CW*.92,CW*.20,u),CH*(.40-.10*u)+8*math.sin(t),.62,t,2,tint=(1.,.93,.93)); cm=cam(t,(a,.5,.5,1.10),(DUR,.5,.47,1.03))
    def ov(c,cm): birds(c,t,5,470,1300,-40); hand(c,'Khareedte, ya kiraye par lete?',960,170,t,B(411)-.1,68,ORG,-1.2,sub='Tum hote to plane'); hand(c,'Comment mein batao',960,860,t,B(416)-.05,62,BLU,1.2); hand(c,'Aise hisaab ke liye subscribe karo',960,760,t,VEND+.2,44,GRN,-1)
    return out,cm,ov
LAYS={'gate','field','factory','side','office','land','hangar','trolley','rain','vault','scale0','runway','rampc','three','hillsc','cabinf','seatmap','counter','window','fuel','share','ledger','home','phonet','lounge','dusk','city'}
SC=[(0,z1,'gate',.5,.5),(A(20)-.1,z2,'field',.5,.5),(A(36)-.1,z3,'factory',.5,.5),(A(53)-.1,z4,'side',.3,.6),(A(72)-.1,z5,'office',.5,.6),(A(92)-.1,z6,'-',.45,.5),(A(106)-.1,z7,'land',.5,.35),(CUT[0]-.01,z8,'hangar',.3,.5),(A(143)-.1,z9,'trolley',.6,.6),(A(159)-.1,z10,'rain',.4,.5),(A(168)-.1,z11,'vault',.3,.6),(A(193)-.1,z12,'scale0',.5,.5),(A(226)-.1,z13,'field',.5,.5),(CUT[1]-.01,z14,'gate',.3,.6),(A(264)-.1,z15,'runway',.5,.6),(A(278)-.1,z16,'rampc',.4,.6),(A(294)-.1,z17,'three',.5,.5),(A(325)-.1,z18,'hillsc',.5,.6),(A(355)-.1,z19,'-',.5,.5),(OFF-.06,z20,'cabinf',.35,.6),(B(23)-.1,z21,'seatmap',.4,.5),(B(60)-.1,z22,'counter',.5,.6),(B(76)-.1,z23,'window',.5,.5),(B(92)-.1,z24,'seatmap',.6,.5),(CUT[2]-.01,z26,'fuel',.4,.6),(B(150)-.1,z27,'share',.5,.6),(B(171)-.1,z28,'ledger',.65,.5),(B(206)-.1,z29,'scale0',.5,.5,.7),(B(215)-.1,z30,'cabinf',.5,.6),(B(243)-.1,z31,'seatmap',.5,.5),(CUT[3]-.01,z32,'home',.45,.6),(B(277)-.1,z33,'phonet',.5,.5),(B(318)-.1,z34,'phonet',.5,.4,.8),(B(333)-.1,z35,'lounge',.5,.4),(B(367)-.1,z36,'lounge',.5,.4,.9),(B(375)-.1,z36b,'phonet',.5,.5,.8),(CUT[4]-.01,z37,'dusk',.5,.6),(B(407)-.1,z38,'city',.5,.6)]
