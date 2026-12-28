K=CW/W; RDS=(214,44,56); ART['tee']=lambda c,w,h,a:fillp(c,poly(*[(w/2+x*w*.47,h/2-(y-.0)*h*.62) for x,y in((-.5,-.7),(.5,-.7),(.5,.22),(.74,0),(.98,.22),(.56,.6),(.22,.66),(0,.52),(-.22,.66),(-.56,.6),(-.98,.22),(-.74,0),(-.5,.22))]),a,4); STR=(('BRAND',(150,206,236)),('DELIVERY',(255,196,86)),('ADS',(240,150,170)),('SALE',(150,206,140)))
def scr(out,n,cx,cy,s,t,rot,lines,bg=(250,244,226)):
    """phone cut-out with a live screen"""
    q=spr('phone'); r,a=q.cut[V(t)]; r=r.copy(); y0,_,x0,_=q.bb; D_=np.float32([(p[0]-x0,p[1]-y0) for p in q.j['q_s']]); rr_,aa=card(620,1280,lines,None); M=cv2.getPerspectiveTransform(np.float32([[0,0],[620,0],[620,1280],[0,1280]]),D_); w=(a.shape[1],a.shape[0]); c_=cv2.warpPerspective(rr_,M,w,flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE); m=cv2.warpPerspective(aa,M,w,flags=cv2.INTER_AREA).astype(np.float32)/255; r=cv2.blendLinear(c_,r,m,1-m); put(out,(r,a),cx,cy,rot,s)
def a0(t):
    o=lay('street'); out=base('street',t); sign(out,o,'s',900,170,'ZUDIO',z=140); folk(out,o,t,(('g4',4,.0,'stand'),('g1',1,-.16,'walk'),('g5',3,.0,'stand'))); n=T(42)-.1; big(out,CW*.25,CH*.715,700,6,0,1,'hold','phone'); g=t>=n
    L=(('ZUDIO',130,190,RDS,'Bold'),)+((('NAHI',150,810,ORG,'Bold'),('MILEGA',130,930,ORG,'Bold')) if g else (('T-shirt',84,800,INK,'Medium'),('ORDER',130,960,GRN,'Bold'))); sh=5*math.sin(t*46)*(1-pr(t,n,.4))*g; scr(out,'phone',CW*.665+sh,CH*.565,.44,t,-3+2*math.sin(t*1.5),L); r_=art('tee',150,150,(238,120,90)); put(out,r_,CW*.665+sh,CH*.532,-3+2*math.sin(t*1.5)); cm=cam(t,(0,.5,.5,1.02),(6,.52,.52,1.10))
    def ov(c,cm): birds(c,t,4,300,700,-50); title(c,'za','zb',t); tick(c,False,722,1015,t,n,80); hand(c,'Online bechta hi nahi',540,1305,t,T(46)-.1,60,ORG,-1.5)
    return out,cm,ov
def tagcol(out,t,vis,cutt=None,cx=.665,y0=.335,W_=430,H_=118):
    X=CW*cx; Y=CH*y0; put(out,art('tag',W_,190,('KAPDA',(253,247,230))),X,Y+95,1.2*math.sin(t*1.3))
    for i,(n,c) in enumerate(STR):
        k=back(pr(t,vis+i*.17,.28))
        if t<vis+i*.17: continue
        y=Y+190+H_*(i+.5)-4; ra=art('strip',W_,H_,(n,c))
        if cutt is None: put(out,ra,X,y+(1-k)*60,1.2*math.sin(t*1.3),max(.05,min(1,k)))
        else:
            z=cutt+(3-i)*.16; u=max(0,t-z); y<CH+900*u and put(out,ra,X+(-1)**i*160*u,y+1700*u*u,(1 if i%2 else -1)*120*u)
def a1(t):
    a=SA[1][0]; o=lay('rail'); out=base('rail',t); g=T(340)-.15; tagcol(out,t,g); cm=cam(t,(a,.5,.46,1.12),(T(345),.52,.5,1.02))
    def ov(c,cm):
        p=skia.Path(); x0,y0=cm.at((CW*.52,CH*.28)); x1,y1=cm.at((CW*.665,CH*.335+30)); p.moveTo(x0,y0); p.quadTo((x0+x1)/2,y0-30,x1,y1); k=P(INK); k.setStyle(skia.Paint.kStroke_Style); k.setStrokeWidth(4); c.drawPath(p,k); hand(c,'Price tag dekho',540,330,t,T(336)-.1,72,BLU,-2,g-.02); hand(c,'Sirf kapde ka paisa nahi',540,330,t,g+.02,62,ORG,-1.5)
    return out,cm,ov
def a2(t):
    a=SA[2][0]; o=lay('gali'); out=base('gali',t); qs=o.j['q_s']; o.j['q_d']=[mix(qs[0],qs[1],.20),qs[1],qs[2],mix(qs[3],qs[2],.20)]; sign(out,o,'d',760,190,'DUKAAN',z=140); man(out,o,'g0',4,0,-1,False,'up' if T(374)<t<T(380) else 'stand'); man(out,o,'g1',26,0,1,False,'stand'); m=T(376); u=eio(pr(t,a+.15,1.3)); v=eio(pr(t,m,1.7)); q=o.j['sc'][0]; h=(o.j['sc'][0][1]-o.j['sc'][1][1]); x=lerp(-.10,.60,u)-.78*v; x*=CW; f=-1 if t>m-.1 else 1; y=q[1]+3*math.sin(t*26)*(0<u<1 or 0<v<1); s=(h/1.7)/341
    fly(out,'scoot',x-f*.15*h/1.7,y-.80*h/1.7,s,t,f*1.5*math.sin(t*9),flip=f<0); big(out,x-f*.42*h/1.7,y-.42*h/1.7,h*.92,26,0,f,'sit'); puffs(out,x-f*h*.8,y-20,t,4,-f*30,-14,.6,(230,226,226),.5)
    for i in range(12):
        z=a+.7+i*.38; w=t-z
        if 0<w<1.0: put(out,art('coin',84,84,'₹'),x-f*30+(i*97%200-100)*w,y-h*.75-430*w+1150*w*w,w*200)
    cm=cam(t,(a,.5,.5,1.04),(m,.51,.5,1.09),(SA[3][0],.46,.5,1.06))
    def ov(c,cm): label(c,'Example hisaab',t,a); hand(c,'₹300 ki T-shirt',540,410,t,a+.12,74,BLU,-2,m-.8,sub='Ghar bhejo'); hand(c,'Size galat? Wapas!',540,410,t,T(374)-.05,68,ORG,1.5,T(380)-.1); hand(c,'Kamai gaadi mein khatam',540,410,t,T(380)-.05,62,ORG,-1.5)
    return out,cm,ov
def a3(t):
    a=SA[3][0]; o=lay('desk'); out=base('desk',t); h=pr(t,T(391)-.1,.8)
    r,al=card(700,1010,(('TRENT LTD',74,170,INK,'Bold'),('Annual Report',46,240,(110,90,90),'Medium'),('online:',48,520,INK,'Medium'),('"unattractive',70,610,INK,'Bold'),('economics"',70,694,INK,'Bold'))); hl=np.full((1010,700,3),(255,214,60),np.uint8); ha=np.zeros((1010,700),np.uint8); w1=int(600*cl(h*2)); w2=int(480*cl(h*2-1)); ha[552:632,60:60+w1]=190; ha[640:716,120:120+w2]=190
    D_=np.float32([p[:2] for p in o.j['q_p']]); M=cv2.getPerspectiveTransform(np.float32([[0,0],[700,0],[700,1010],[0,1010]]),D_); m=cv2.GaussianBlur(cv2.warpPerspective(ha,M,(CW,CH)),(0,0),1.5); blend(out,(255,214,60),m,0,0,mul=True); ln=np.zeros((1010,700),np.uint8); [cv2.line(ln,(70,y),(70+w,y),150,7,cv2.LINE_AA) for y,w in((320,560),(370,520),(420,300),(790,560),(840,500),(890,560))]; blend(out,(150,130,130),cv2.warpPerspective(ln,M,(CW,CH)),0,0,mul=True); onq(out,o,'p',700,1010,(('TRENT LTD',74,170,INK,'Bold'),('Annual Report',46,240,(110,90,90),'Medium'),('online:',48,520,INK,'Medium'),('"unattractive',70,610,INK,'Bold'),('economics"',70,694,INK,'Bold')))
    cm=cam(t,(a,.5,.5,1.02),(T(390),.5,.50,1.10),(SA[4][0],.5,.51,1.20))
    def ov(c,cm): hand(c,'Company khud likhti hai',540,330,t,T(386)-.1,62,BLU,-2,T(393)-.12); hand(c,'Online fayde ka nahi',540,330,t,T(393)-.1,70,ORG,1.5)
    return out,cm,ov
def a4(t):
    a=SA[4][0]; o=lay('billb'); out=base('billb',t); onq(out,o,'b',900,480,(('BHAARI',150,215,INK,'Bold'),('ADS?',190,400,ORG,'Bold'))); folk(out,o,t,(('g0',5,.0,'up'),('g1',2,-.22,'walk'),('g3',4,-.2,'walk'))); cm=cam(t,(a,.5,.5,1.04),(SA[5][0],.5,.44,1.14))
    def ov(c,cm): x,y=cm.at([sum(p[i] for p in o.j['q_b'])/4 for i in(0,1)]); tick(c,False,x,y,t,T(401)-.1,150); hand(c,'Zudio bachta hai',540,1060,t,T(401)+.05,72,GRN,-2)
    return out,cm,ov
def a5(t):
    a=SA[5][0]; o=lay('walk'); out=base('walk',t); folk(out,o,t,(('g2',3,-.1,'walk'),('g0',1,0,'stand'),('g1',5,0,'stand'))); p=o.j['d']; h=(p[0][1]-p[1][1])*1.08; x=lerp(.16,.50,eio(pr(t,a-.1,3.4)))*CW; y=p[0][1]; bob=6*abs(math.sin(t*1.25*2*math.pi)); big(out,x,y-bob,h,2,t*1.25,1,'walk'); s=h/100; put(out,art('thaili',300,340,'ZUDIO'),x+18*s,y-bob-49*s+112,5*math.sin(t*7),.68); cm=cam(t,(a,.5,.5,1.05),(SA[6][0],.5,.53,1.14))
    def ov(c,cm): hand(c,'Dost ki thaili',540,400,t,T(405)-.1,76,BLU,-2,T(411)-.1); hand(c,'Yahi uska ad hai',540,400,t,T(411)-.05,84,ORG,2)
    return out,cm,ov
def a6(t):
    a=SA[6][0]; o=lay('mall'); out=base('mall',t); onq(out,o,'b',900,380,(('SALE KAB?',190,255,RDS,'Bold'),)); [man(out,o,f's{i}',k,0,f,False,'sit','phone' if i else None,False,1.08) for i,(k,f) in enumerate(((1,1),(3,-1)))]; man(out,o,'g1',5,0,-1,False,'stand'); cm=cam(t,(a,.5,.5,1.03),(SA[7][0],.5,.48,1.08))
    def ov(c,cm):
        x,y=cm.at(o.j['ck'][0]); r=(o.j['ck'][0][1]-o.j['ck'][1][1])*cm.z/K
        for sp,l,w in((t*5,.74,6),(t*.6,.5,8)): c.drawLine(x,y,x+r*l*math.sin(sp),y-r*l*math.cos(sp),skia.Paint(AntiAlias=True,Color=skia.Color(*INK),StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap))
        hand(c,'Hum rukte hain',540,860,t,T(420)-.1,64,BLU,-2,T(424)-.12); hand(c,'"Sale lagegi, tab lenge"',540,860,t,T(424)-.1,60,ORG,1.5)
    return out,cm,ov
def a7(t):
    a=SA[7][0]; o=lay('street'); out=base('street',t); sign(out,o,'s',900,170,'ZUDIO',z=140); u=t-a
    for k,kd,dx,sp in(('g2',0,-.55,.55),('g0',4,-.3,.30),('g3',6,.75,-.55),('g1',5,.3,-.22)): p=o.j[k]; h=p[0][1]-p[1][1]; man(out,o,[(q[0]+(dx+sp*u)*h*1.6,q[1],q[2]) for q in p],kd,t*2.1+kd*.2,1 if sp>0 else -1,False,'run')
    man(out,o,'g4',2,0,1,False,'up'); cm=cam(t,(a,.5,.5,1.06),(SA[8][0],.5,.52,1.20))
    def ov(c,cm): birds(c,t,4,300,200,50); hand(c,'Rukne ka mauka nahi',540,400,t,T(429)-.1,68,ORG,-2,sub='Koi sale nahi, isliye')
    return out,cm,ov
def a8(t):
    a=SA[8][0]; o=lay('rail'); out=base('rail',t); z=T(436)-.1; tagcol(out,t,0,z); u=pr(t,z-.35,.8)
    if t<z+.7: put(out,art('sciss',420,300,int(5+5*math.sin(t*22))),lerp(1.12,.80,eo(u))*CW,CH*.425,180-8)
    cm=cam(t,(a,.52,.5,1.02),(DUR,.53,.45,1.13))
    def ov(c,cm):
        p=skia.Path(); x0,y0=cm.at((CW*.52,CH*.28)); x1,y1=cm.at((CW*.665,CH*.335+30)); p.moveTo(x0,y0); p.quadTo((x0+x1)/2,y0-30,x1,y1); k=P(INK); k.setStyle(skia.Paint.kStroke_Style); k.setStrokeWidth(4); c.drawPath(p,k)
        hand(c,'Pehle din se sasta',540,330,t,T(436)-.05,74,GRN,-2,T(441)-.12); hand(c,'To intezaar kyun?',540,330,t,T(441)-.1,78,ORG,1.5,VEND+.02); hand(c,'Poori kahani YouTube par',540,330,t,VEND+.1,60,BLU,-1.5); hand(c,'Zudio se kya liya?',540,1010,t,VEND+.3,54,ORG,1.5)
    return out,cm,ov
SA=[(0,a0,'street',.6,.6),(T(332)-.12,a1,'rail',.5,.45,.8),(T(367)-.12,a2,'gali',.5,.5,.7),(T(385)-.12,a3,'desk',.5,.5,.7),(T(398)-.12,a4,'billb',.5,.4,.8),(T(404)-.12,a5,'walk',.4,.6,.7),(T(417)-.12,a6,'mall',.5,.5,.7),(T(428)-.12,a7,'street',.5,.45,.6),(T(435)-.12,a8,'rail',.6,.5,.5)] if REEL=='A' else []
RA=[(34,'Tumne Zudio se kabhi online'),(39,'order kiya hai?'),(42,'Nahi kiya, kyunki Zudio'),(46,'online bechta hi nahi.'),(332,'Kisi bhi shirt ka price tag dekho.'),(339,'Usme sirf kapde ka paisa nahi hota.'),(367,'Teen sau ki T-shirt ghar bhejo,'),(373,'phir size galat nikle to wapas mangao.'),(380,'Kamai gaadi mein hi khatam.'),(385,'Isliye company saaf likhti hai,'),(390,'online hamare liye fayde ka nahi.'),(398,'Zudio bhaari marketing se bachta hai.'),(404,'Tumhara dost jo thaili lekar'),(409,'ghoomta hai, wahi uska ad hai.'),(417,'Zyadatar dukaanon mein hum rukte hain,'),(423,'ki sale lagegi tab lenge.'),(428,'Zudio rukne ka mauka hi nahi deta.'),(435,'Daam pehle din se kam,'),(440,'to intezaar kis baat ka?')]
# ================= B
def sparkle(c,t,x,y,R,n=6,col=(255,250,236)):
    for i in range(n):
        u=(t*.8+i*.37)%1; a=i*2.4; q=R*(.55+.5*((i*7)%5)/5); s=16*math.sin(math.pi*u); X,Y=x+q*math.cos(a),y+q*1.3*math.sin(a); p=skia.Path(); [p.moveTo(X+r*math.sin(b),Y-r*math.cos(b)) if k==0 else p.lineTo(X+r*math.sin(b),Y-r*math.cos(b)) for k in range(8) for b,r in((k*math.pi/4,s if k%2==0 else s*.3),)]; p.close(); c.drawPath(p,P(col)); k=P(INK); k.setStyle(skia.Paint.kStroke_Style); k.setStrokeWidth(2); c.drawPath(p,k)
def b0(t):
    out=base('vanity',t); cm=cam(t,(0,.5,.5,1.01),(2.6,.5,.5,1.09))
    def ov(c,cm): title(c,'zc','zd',t,z1=66,z2=120); x,y=cm.at((CW*.5,CH*.5)); sparkle(c,t,x,y,250)
    return out,cm,ov
def b1(t):
    a=SB[1][0]; out=base('geneva',t,drift=14); puffs(out,CW*.36,CH*.33,t,6,-14,10,1.1,(240,244,248),.75); cm=cam(t,(a,.5,.5,1.12),(SB[2][0],.5,.52,1.04))
    def ov(c,cm): birds(c,t,5,470,200,60); label(c,'Geneva, Switzerland',t,a-.2); hand(c,'Geneva ki ek ladki',540,400,t,T(75)-.1,70,BLU,-2)
    return out,cm,ov
def b2(t):
    a=SB[2][0]; out=base('airport',t); cm=cam(t,(a,.5,.5,1.04),(SB[3][0],.46,.5,1.10))
    def ov(c,cm): birds(c,t,5,330,900,-60); label(c,'India',t,a); hand(c,'India ghoomne aayi',540,430,t,a+.1,68,BLU,-2,T(82)-.1); hand(c,'Simone',540,430,t,T(83)-.08,120,ORG,-2.5,sub='Naam')
    return out,cm,ov
def b3(t):
    a=SB[3][0]; o=lay('mandap'); out=base('mandap',t); r=np.random.default_rng(5); f=o.j['f'][0]; puffs(out,f[0],f[1]-90,t,5,4,-40,.8,(236,214,206),.45); cm=cam(t,(a,.5,.5,1.03),(SB[4][0],.5,.52,1.14))
    def ov(c,cm):
        for i in range(34): x=(r.uniform(0,W)+40*math.sin(t*1.4+i))%W; y=(r.uniform(0,H)+t*r.uniform(110,200))%H; c.save(); c.translate(x,y); c.rotate(t*90+i*50); p=skia.Path().addOval(skia.Rect.MakeXYWH(-11,-6,22,12)); c.drawPath(p,P([(255,150,40),(250,200,70),(224,70,110)][i%3])); k=P(INK,.8); k.setStyle(skia.Paint.kStroke_Style); k.setStrokeWidth(2); c.drawPath(p,k); c.restore()
        hand(c,'Tata parivar mein shaadi',540,400,t,T(85)-.1,60,ORG,-1.5,T(91)-.12); hand(c,'Aur yahin ki ho gayi',540,400,t,T(91)-.1,66,BLU,1.5)
    return out,cm,ov
def b4(t):
    a=SB[4][0]; o=lay('bench'); out=base('bench',t); g=T(107)-.15; sign(out,o,'b',800,330,'MAKEUP','LAKMÉ',t,g-.2,170); cm=cam(t,(a,.5,.5,1.05),(g,.58,.52,1.16),(SB[5][0],.58,.52,1.24))
    def ov(c,cm): x,y=cm.at(o.j['lp'][1]); hand(c,'Tata ki chhoti si company',540,850,t,T(100)-.1,58,BLU,-1.5,g-.05); t>g and sparkle(c,t,x,y+90,120,5)
    return out,cm,ov
def b5(t):
    a=SB[5][0]; o=lay('lipcity'); out=base('lipcity',t); p,q=o.j['lp']; h=p[1]-q[1]; u=back(pr(t,T(112)-.3,1.1)); hh=h*lerp(.15,.84,u); place(out,'lip',p[0],p[1]+4*math.sin(t*40)*(0<pr(t,T(112)-.3,1.1)<1),hh,t,None,None); [man(out,o,k,kd,t if kd==4 else 0,f,False,'up' if t>T(112) else 'stand') for k,kd,f in(('g3',2,-1),('g2',5,1),('g1',4,-1),('g0',0,1))]; sh=.004*math.sin(t*50)*(1-pr(t,T(114),.5))*(t>T(112)); cm=cam(t,(a,.5+sh,.58,1.16),(T(114),.5+sh,.5,1.02),(SB[6][0],.5,.48,1.06))
    def ov(c,cm): birds(c,t,5,330,0,70); hand(c,'Itna bada kar diya',540,340,t,T(112)-.1,66,BLU,-1.5,T(117)-.12); hand(c,'Ghar ghar mein naam',540,340,t,T(117)-.1,66,ORG,1.5)
    return out,cm,ov
def b6(t):
    a=SB[6][0]; o=lay('sold'); z=T(128)-.05; out=base('sold',t); m=(o.j['a'][0][0]+o.j['b'][0][0])/2; h=o.j['a'][0][1]-o.j['a'][1][1]; gp_=h*.235; u=eio(pr(t,a+.1,1.0)); s_=.02*h*math.sin(t*9)*(1.2<t-a<3); [man(out,o,[(lerp(q[0],m+d*gp_,u),q[1]+(s_*i),q[2]) for i,q in enumerate(o.j[k])],kd,t*1.2 if u<1 else 0,-d,False,'walk' if u<1 else 'shake') for k,kd,d in(('a',3,-1),('b',0,1))]; sh=.006*math.sin(t*60)*(1-pr(t,z,.35))*(t>z); cm=cam(t,(a,.5+sh,.5,1.03),(SB[7][0],.5+sh,.53,1.14))
    def ov(c,cm): hand(c,'BECH DI',540,400,t,z,130,ORG,-5,T(131)-.15); hand(c,'₹200 crore',540,410,t,T(131)-.12,108,GRN,-2,sub='Kareeb')
    return out,cm,ov
def b7(t):
    a=SB[7][0]; o=lay('street'); out=base('street',t); g=T(184)+.25; g2=T(312)-.45
    if t<T(305)-.3: sign(out,o,'s',900,170,'ENGLISH STORE','WESTSIDE',t,T(188)-.45,120,BLU if t>T(188)-.2 else INK)
    else: sign(out,o,'s',900,170,'WESTSIDE','ZUDIO',t,g2,130,RDS if t>g2+.25 else BLU)
    folk(out,o,t,(('g0',1,.24,'walk'),('g1',2,-.21,'walk'))); man(out,o,'g4',24,0,1,False,'up' if (T(183)<t<T(188)+.4 or T(305)<t<T(312)+.5) else 'stand'); cm=cam(t,(a,.5,.5,1.02),(T(180),.5,.5,1.08),(T(188),.5,.47,1.26),(T(305),.5,.5,1.06),(SB[8][0],.5,.46,1.32))
    def ov(c,cm): birds(c,t,4,300,0,50); label(c,'Commercial Street, Bengaluru',t,a); hand(c,'Dukaan khareed li',540,420,t,T(180)-.1,72,BLU,-2,T(183)-.12); hand(c,'Board badla',540,420,t,T(183)-.1,84,ORG,2,T(188)+.9); hand(c,'Board phir badla',540,420,t,T(305)-.05,78,ORG,-2,T(308)-.05); hand(c,'Wahi jagah, naya naam',540,420,t,T(308),64,BLU,1.5)
    return out,cm,ov
def b8(t):
    a=SB[8][0]; out=base('vanity',t); cm=cam(t,(a,.5,.5,1.02),(SB[9][0],.5,.52,1.12))
    def ov(c,cm): x,y=cm.at((CW*.5,CH*.5)); sparkle(c,t,x,y,250); hand(c,'Wo lipstick yaad hai?',540,390,t,T(594)-.1,68,ORG,-2,T(598)-.1); hand(c,'Isi se bani company',540,390,t,T(598)-.05,68,BLU,1.5)
    return out,cm,ov
def b9(t):
    a=SB[9][0]; o=lay('zin'); out=base('zin',t); onq(out,o,'b',900,250,(('ZUDIO',210,200,RDS,'Bold'),)); z=T(622)-.45; g=T(614)-.1
    R=[k for r in(range(11,17),range(6,11),range(0,6)) for k in r]
    for n,i in enumerate(R):
        s=(g if i==8 else z+.05*n); k=back(pr(t,s,.22))
        if t>s: p,q=o.j[f'k{i}']; place(out,'lip',p[0],p[1],(p[1]-q[1])*1.0*max(.05,k),t,sh=False)
    cm=cam(t,(a,.5,.5,1.02),(z,.5,.53,1.07),(DUR,.5,.5,1.02))
    def ov(c,cm):
        hand(c,'Kapdon ke saath',540,690,t,T(606)-.1,64,BLU,-1.5,T(609)-.1); hand(c,'Ek cheez aur',540,690,t,T(609)-.08,74,BLU,1.5,g-.05); hand(c,'LIPSTICK!',540,690,t,g,110,ORG,-3,z-.05); hand(c,'17 lipstick',540,690,t,z+.1,104,ORG,-2,VEND+.75,sub='Har minute, FY24'); hand(c,'Poori kahani YouTube par',540,690,t,VEND+.85,58,BLU,-1.5)
    return out,cm,ov
SB=[(0,b0,'vanity',.5,.5),(T(74)-.15,b1,'geneva',.5,.5,.5),(T(78)+.1,b2,'airport',.5,.6,.6),(T(84)-.12,b3,'mandap',.5,.5,.8),(T(96)-.12,b4,'bench',.5,.6,.8),(T(108)-.12,b5,'lipcity',.5,.6,.7),(T(123)-.12,b6,'sold',.5,.6,.7),(T(170)-.1,b7,'street',.5,.5,.7),(T(593)-.12,b8,'vanity',.5,.5,.5),(T(604)-.12,b9,'zin',.5,.5,.7)] if REEL=='B' else []
RB=[(67,'Kahani ek lipstick se shuru hoti hai.'),(74,'Geneva ki ek ladki'),(78,'India ghoomne aayi thi.'),(82,'Naam, Simone.'),(84,'Yahan Tata parivar mein shaadi hui,'),(90,'aur wo yahin ki ho gayi.'),(96,'Uske haath mein aayi Tata ki'),(102,'ek chhoti si makeup company, Lakmé.'),(108,'Simone Tata ne use itna bada kar diya'),(116,'ki ghar ghar mein naam ho gaya.'),(123,'Lekin phir Tata ne Lakmé bech di.'),(130,'Kareeb do sau crore mein.'),(170,'To Bengaluru ki Commercial Street par'),(176,'ek angrez company ki dukaan khareed li.'),(183,'Board badla, naya naam laga,'),(188,'Westside.'),(305,'Board phir badla.'),(308,'Is baar likha tha, Zudio.'),(593,'Ab wo lipstick yaad hai?'),(598,'Jise bechkar ye company bani thi?'),(604,'Aaj Zudio kapdon ke saath'),(609,'ek cheez aur bechta hai.'),(614,'Lipstick.'),(615,'Company ki ginti mein,'),(619,'ek minute mein satrah.')]
LAYS={'street','gali','rail','desk','billb','walk','mall','vanity','geneva','airport','mandap','bench','lipcity','sold','zin'}
