import sys,json,math; sys.path.insert(0,'../plane')
import numpy as np,soundfile as sf,audiokit as K
AL=json.load(open('work/align.json')); A=lambda i:AL[i][1]; SC={i:a for i,a,_ in json.load(open('work/sc.json'))}; VEND=179.10; DUR=VEND+3.; SR=48000; rng=np.random.default_rng(3); ev=[]
E=lambda s,t,g,p=0.:ev.append((max(0,t),s,g,p))
def paper(d=.09): m=K.tt(d); return K.hp(rng.standard_normal(len(m)),2500)*np.exp(-m*45)
def step(): m=K.tt(.07); return K.bp(rng.standard_normal(len(m)),180,1300)*np.exp(-m*70)
def ring(f=1900,d=.5): t=K.tt(d); return sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t*k) for r,a,k in((1,.5,9),(1.5,.35,13),(2.4,.25,20),(3.7,.12,32)))*np.minimum(1,t/.001)
def alarm(d=1.4): t=K.tt(d); return (np.sin(2*np.pi*2350*t)+.5*np.sin(2*np.pi*3120*t))*(np.sin(2*np.pi*24*t)>0)*np.clip((d-t)/.04,0,1)*.4
def snore(d=.8): t=K.tt(d); return K.lp(rng.standard_normal(len(t)),380)*(.5+.5*np.sin(2*np.pi*27*t))*np.sin(math.pi*t/d)**2*1.6
def moo(d=.9): t=K.tt(d); f=170-40*t/d+8*np.sin(2*np.pi*5*t); p=2*np.pi*np.cumsum(f)/SR; return K.lp(sum(np.sin(p*k)/k for k in range(1,9)),900)*np.sin(math.pi*np.clip(t/d,0,1))**.7*.4
def growl(d=.7): t=K.tt(d); return K.bp(rng.standard_normal(len(t)),60,320)*(.5+.5*np.sin(2*np.pi*(19+14*t)*t))*np.sin(math.pi*t/d)*1.6
def bird(): t=K.tt(.34); return np.sin(2*np.pi*np.cumsum(2700+700*np.sin(2*np.pi*13*t))/SR)*np.sin(math.pi*t/.34)**2*.35
def mach(d): t=K.tt(d); return (K.lp(rng.standard_normal(len(t)),500)*.5+K.bp(rng.standard_normal(len(t)),900,2600)*.5*(np.sin(2*np.pi*7*t)>.3))*np.minimum(1,t/.1)*np.clip((d-t)/.15,0,1)
def crick(d): t=K.tt(d); return K.lp(np.sin(2*np.pi*4300*t)*(np.sin(2*np.pi*28*t)>0)*np.clip(np.sin(2*np.pi*.9*t)*3,0,1),6000)*np.clip(t/.3,0,1)*np.clip((d-t)/.3,0,1)
def air(d,fc=260): t=K.tt(d); return K.lp(rng.standard_normal(len(t)),fc)*np.clip(t/.3,0,1)*np.clip((d-t)/.3,0,1)
def fire(d): t=K.tt(d); x=K.lp(rng.standard_normal(len(t)),420)*.5; [x.__setitem__(slice(i,i+300),x[i:i+300]+rng.standard_normal(300)*np.exp(-np.arange(300)/50)*.8) for i in rng.integers(0,len(t)-400,int(d*9))]; return x*np.clip(t/.3,0,1)*np.clip((d-t)/.3,0,1)
def wheel(d): t=K.tt(d); return (K.bp(rng.standard_normal(len(t)),120,700)*(.6+.4*np.sin(2*np.pi*6*t))+.10*np.sin(2*np.pi*1500*t)*(np.sin(2*np.pi*3*t)>.85))*np.clip(t/.1,0,1)*np.clip((d-t)/.2,0,1)
def coin(): return ring(2600,.45)
def crunch(): t=K.tt(.16); return K.bp(rng.standard_normal(len(t)),900,5000)*(rng.random(len(t))>.55)*np.exp(-t*16)
def rise(d): t=K.tt(d); return np.sin(2*np.pi*np.cumsum(300+900*(t/d)**1.5)/SR)*np.sin(math.pi*t/d)*.3
pop=lambda t,g=.09,p=0:E(K.pop(800,400),t,g,p); wh=lambda t,g=.06,d=.32,p=0:E(K.whoosh(d),t-.05,g,p); thud=lambda t,g=.20:(E(K.thump(),t,g),E(K.boom(.9,62,28),t,g*.4)); ding=lambda t,g=.07:E(K.ding(),t,g)
def cash(t,n=5,g=.045,p=0): [E(paper(),t+i*.05,g,p) for i in range(n)]
def steps(a,b,p=.27,g=.06,x0=-.3,x1=.2):
    t=a
    while t<b: E(step(),t,g,x0+(x1-x0)*(t-a)/(b-a)); t+=p
def flip(t): wh(t-.02,.10); thud(t+.32,.30); ding(t+.44,.08)
S=lambda k:SC[k]

def horn(f=420,d=.22): t=K.tt(d); return (np.sign(np.sin(2*np.pi*f*t))+np.sign(np.sin(2*np.pi*f*1.26*t)))*.18*np.minimum(1,t/.01)*np.clip((d-t)/.03,0,1)
def moto(d,f0=62,f1=62): t=K.tt(d); f=np.linspace(f0,f1,len(t)); p=2*np.pi*np.cumsum(f)/SR; return K.lp(np.tanh(2.2*np.sin(p)+1.1*np.sin(2*p+.4)+.5*rng.standard_normal(len(t))),900)*np.clip(t/.15,0,1)*np.clip((d-t)/.2,0,1)*.5
def passby(d=1.1): t=K.tt(d); e=np.exp(-((t-d*.42)/.20)**2); f=np.interp(t,[0,d*.35,d*.5,d],[150,150,112,105]); p=2*np.pi*np.cumsum(f)/SR; return (K.lp(np.tanh(3*np.sin(p)),1100)*.5+K.bp(rng.standard_normal(len(t)),400,3000)*.5)*e
def splash(): t=K.tt(.5); return (K.lp(rng.standard_normal(len(t)),900)*np.exp(-t*9)+K.bp(rng.standard_normal(len(t)),1200,5000)*.4*np.exp(-((t-.08)/.07)**2))*1.2
def dhol(hi=False): t=K.tt(.28); f=(190 if hi else 88)*np.exp(-t*(3 if hi else 5))+(60 if hi else 38); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*(20 if hi else 12))+.25*K.bp(rng.standard_normal(len(t)),900,3500)*np.exp(-t*60)
def crowd(d): t=K.tt(d); return K.bp(rng.standard_normal(len(t)),350,1500)*(.6+.4*np.sin(2*np.pi*3.1*t+np.sin(2*np.pi*.7*t)*2))*np.clip(t/.4,0,1)*np.clip((d-t)/.4,0,1)
def blip(f=1300): t=K.tt(.09); return np.sin(2*np.pi*f*t)*np.exp(-t*30)
def beat(a,b,g=.13,g2=.09):
    k=0; T=.357
    for n in range(int((b-a)/T*2)+1):
        t=a+n*T/2
        if t>=b: break
        q=n%8
        if q in(0,3,4,6): E(dhol(False),t,g,-.1)
        if q in(1,2,5,7): E(dhol(True),t,g2,.2)
SOFT=(2,7,16,20,24,32,34,38,44)
[wh(S(k),.035,.25,(-1)**k*.3) for k in SC if k>0 and k not in SOFT]; [E(K.whoosh(.6),S(k)-.05,.09) for k in SOFT]
[E(air(b-a),a,.020) for a,b in((0,S(2)),(S(4),S(5)),(S(6),S(7)),(S(16),S(19)),(S(20),S(22)),(S(30),S(34)),(S(35),S(36)),(S(44),S(45)))]; [E(crick(b-a),a,.009,-.3) for a,b in((S(2),S(4)),(S(7),S(9)),(S(23),S(24)),(S(27),S(29)),(S(34),S(35)),(S(38),S(41)))]; [E(bird(),t,.032,p) for t,p in((1.2,-.5),(S(4)+.4,.5),(S(6)+.6,-.4),(S(16)+.5,.5),(S(16)+2.6,-.4),(S(18)+.2,.5),(S(32)+.5,-.5),(S(44)+.3,.5),(S(44)+2.6,-.5))]
[E(moto(b-a,f,f2),a,.030) for a,b,f,f2 in((0,S(1),64,60),(S(7),S(8),58,64),(S(23),S(24),64,64),(S(27),S(28),64,56),(S(28),S(29),60,60),(S(30),A(336),66,80),(S(38),A(434),64,50),(S(45),S(46),46,46))]
E(blip(),.05,.10,.4); E(rise(1.4),1.0,.05,.3); E(K.buzz(),2.6,.05,.4)
pop(S(1)+.05,.08,-.3); E(K.thump(),A(15)+.05,.14,-.3); E(K.thump(),A(15)+.22,.16,-.3); E(K.fall_whistle(.6),A(17)-.1,.035,-.3); pop(A(17)-.05,.10,.3); E(K.thump(),A(20)+.05,.14,.3); E(K.thump(),A(20)+.22,.16,.3)
E(K.riser(1.2),A(30)-1.2,.05); E(K.whoosh(.8),A(30)+.05,.15,.3); ding(A(30)+.35,.09); E(K.ding(2093),A(30)+.5,.06)
n0=S(3)+.25; n1=A(38)-.1; [E(K.pop(620+34*i,380),n0+(i+1)*(n1-n0)/15,.07,-.2+.03*i) for i in range(15)]; thud(n1+.05,.22); ding(n1+.1,.07)
E(wheel(S(5)-S(4)),S(4),.10); steps(S(4)+.1,S(5)-.05,.33,.055); E(wheel(A(53)-S(5)),S(5),.05); E(K.riser(.9),A(53)-.95,.07); thud(A(53)-.05,.36); E(K.buzz(),A(53)+.02,.09)
E(crick(1.6),S(6)+.3,.028); pop(S(6)+.1,.08,.3); pop(A(61),.12,.3); E(K.womp(),A(61)+.1,.06)
pop(A(65)-.05,.12,.2); ding(A(65),.06); E(alarm(.5),A(69)-.05,.025,.2); pop(A(73),.09,.4); E(K.ding(1568),A(73)+.05,.05,.4)
E(K.click(),S(8)+.4,.12,.3); ding(S(8)+.75,.09); E(K.ding(2637),S(8)+.9,.05,.3); thud(A(86)-.05,.26); E(K.womp(),A(83),.08)
wh(S(9)+.1,.09,.4,.3); E(blip(),A(94)-.08,.13,.3); E(blip(1700),A(94)+.02,.11,.3); thud(A(100)-.2,.20); [pop(S(10)+.15+i*.2,.05,(-1)**i*.5) for i in range(4)]
E(K.whoosh(.7),S(11)+.1,.10); pop(S(11)+.55,.10); [E(blip(1500+(i%2)*300),A(108)+.45+i*.42,.045,-.1) for i in range(6)]; pop(A(113)-.05,.10,.2); pop(A(117)-.05,.10,.2); E(blip(900),A(117)+.2,.08,.4)
E(blip(),S(12)+.2,.10); pop(S(12)+.22,.08); [E(blip(900+40*(i%12)),A(133)-.1+i*.035,.035,-.5+i/30) for i in range(30)]; thud(A(133),.12)
wh(S(13)+.0,.10,.5); ding(A(145)-.02,.10); E(passby(1.2),S(13)+.3,.07); E(K.fall_whistle(.7),S(14)+.05,.04); E(K.buzz(),A(154)-.05,.09); thud(A(154)-.05,.28)
E(K.thump(),A(160)+.05,.16,-.4); E(K.thump(),A(160)+.25,.18,-.4); [pop(A(162)-.1+i*.36,.10,.1+.2*i) for i in range(3)]; thud(A(163),.10)
E(crowd(S(17)-S(16)),S(16),.012); [E(K.pop(1400,700),S(16)+t,.04,-.4) for t in(.9,2.2,3.6)]; [pop(A(174)+i*.12,.07,-.5+.2*i) for i in range(3)]; pop(A(179)-.1,.09,.5); pop(A(181)-.1,.10,.1)
E(wheel(A(191)-S(17)),S(17),.09); steps(S(17)+.1,A(191)-.05,.33,.05); E(K.boing(),A(191),.06); pop(A(191),.08); E(K.fall_whistle(.5),A(194)-.2,.035,.3); ding(A(194)+.1,.10); pop(A(194),.08)
E(wheel(S(19)-S(18)),S(18),.05); E(passby(1.3),A(202)-.25,.24); E(K.whoosh(.6),A(202)+.05,.14,.3); ding(A(207)+.5,.11)
E(K.whoosh(1.6),S(19)+.2,.12); [E(blip(800+90*i),S(19)+.2+i*.17,.05,-.5+.09*i) for i in range(11)]; ding(A(216),.11)
[E(horn(*q),A(226)+t,.07,p) for q,t,p in(((420,.18),-.1,-.5),((420,.30),.15,-.5),((350,.25),.62,.5),((500,.14),1.15,-.2),((350,.3),1.5,.5))]; E(moto(1.9,70,130),A(231)-.25,.09); E(passby(1.),A(231)+1.0,.16)
E(K.click(),A(244)-.1,.16,.4); ding(A(244),.09); thud(A(247)-.05,.24); E(moto(1.2,70,100),A(252)-.05,.06,-.4); pop(S(22)+.05,.09,-.3); pop(A(256)-.05,.09,.3); E(horn(350,.2),A(257),.04,.4)
pop(S(23)+.1,.08,.4); [E(blip(700),A(262)+i*.70,.09,.4) for i in range(4)]; pop(A(262),.09); pop(A(269)-.1,.12)
pop(S(24)+.05,.08); [E(paper(),A(276)-.05+i*.10,.10,-.5+.14*i) for i in range(8)]; [E(K.tick(),A(278)-.05+i*.13,.07,-.5+.14*i) for i in range(8)]; thud(A(278)+1.1,.26)
pop(S(25)+.05,.09,-.4); pop(A(291)-.1,.09); pop(A(294)+.3,.08,.2); ding(A(297)-.05,.10); pop(A(297)-.05,.10,.4)
b=A(308)-A(302)-.15; [E(K.tick(),S(26)+.6+i*(b-.1)/97,.035,-.6+1.2*(i%20)/20) for i in range(0,97,2)]; ding(A(308)+.35,.12); [E(K.buzz(),A(308)+.55,.05,.4)]
[(E(K.thump(),A(317)-.1+i*.16,.24,(i-1)*.3),E(K.boing(),A(317)-.1+i*.16,.05,(i-1)*.3)) for i in range(3)]; E(K.womp(),A(318)-.1,.08)
pop(A(321)-.05,.11,.3); ding(A(321),.06); pop(A(323)-.05,.11,.3); wh(S(29)+.4,.10,.5); [E(blip(700+30*i),A(329)-.1+i*.055,.04,-.3+.02*i) for i in range(28)]; pop(A(329),.09,-.2)
E(splash(),A(336)-.05,.34); E(splash(),A(336)+.1,.18,.4); thud(A(336)-.05,.24); [E(K.pop(300,160),A(336)+.35+i*.11,.09,(-1)**i*.3) for i in range(3)]; [E(K.pop(900,500),S(31)+t,.05,.2) for t in(.3,.85)]
[E(horn((420,350,500,380)[i%4],.14),S(32)+.5+i*.52,.030,(-1)**i*.5) for i in range(10)]; thud(A(346)-.05,.16); [E(wheel(.5),A(354)+i*.4,.08,(-1)**i*.3) for i in range(2)]; E(splash(),A(354)+.2,.10)
wh(S(33)+.0,.05); wh(A(362)-.15,.12,.45,.3); pop(A(362)+.05,.10,-.3); E(moto(.8,60,18),S(34)+.0,.10); E(K.womp(),A(365),.06); pop(A(366)-.05,.09,.4); [pop(A(366)+.3+i*.15,.06,.4) for i in range(2)]; ding(A(371),.11)
E(rise(.9),S(35)+.2,.08); ding(S(35)+1.1,.08); [E(coin(),A(379)+.55+i*.17,.06,.1) for i in range(12)]; pop(A(385),.10,.4); E(K.buzz(),A(387)-.05,.05,-.4)
[pop(A(392)-.1+i*.16,.09,-.4+.2*i) for i in range(3)]; pop(A(395),.10,.4); [E(coin(),A(402)+.35+i*.11,.06,.3) for i in range(18) if A(402)+.35+i*.11<S(37)]
E(horn(500,.12),S(37)+.25,.05,-.4); thud(A(411)-.05,.24); [E(coin(),A(411)+.25+i*.10,.045,.3) for i in range(10)]; pop(A(420)-.05,.10,.3); ding(A(420),.11); E(moto(1.2,60,80),A(420),.05,-.3)
pop(S(38)+.15,.07,.4); E(blip(),A(430)-.05,.09,.4); E(K.riser(1.),A(435)-1.,.07); thud(A(435)+.15,.34); E(K.buzz(),A(435)+.2,.07)
steps(S(39)+.05,A(445)+.35,.185,.11,-.4,.3); E(K.whoosh(.4),A(445)+.4,.08); E(K.boing(),A(445)+.45,.04)
beat(S(40)-1.5,S(40),.03,.02); beat(S(40),S(41),.07,.05); beat(S(41),A(470)-.05,.13,.09); beat(A(472)-.05,S(43),.17,.12); beat(S(43),S(44)-.1,.07,.05); E(crowd(S(44)-S(41)),S(41),.022); pop(A(452)-.2,.09)
pop(S(41)+.45,.08,-.4); pop(A(457)-.05,.09,.4); pop(A(464)-.05,.10); [E(K.tick(),A(464)+i*.09,.05,-.5) for i in range(14)]; E(K.thump(),A(470),.2); E(K.thump(),A(470)+.18,.2); thud(A(472)-.05,.40); ding(A(472)+.05,.12); E(K.ding(2093),A(472)+.2,.09)
pop(A(480)-.1,.11,.3); E(K.ding(1568),A(480)+.5,.06); pop(S(44)+.7,.10,.4); E(moo(1.1),A(491)-.05,.20); thud(A(496)-.05,.16); ding(A(496),.08)
[E(horn((420,350)[i%2],.16),S(45)+.2+i*.75,.035,(-1)**i*.5) for i in range(4)]; thud(A(501)+.2,.20); E(blip(1500),S(46)+.35,.10); [E(blip(1500),S(46)+.35+.9*i,.04) for i in(1,)]; E(K.whoosh(.6),A(513)-.05,.12); thud(A(516)-.05,.38); ding(A(516)+.05,.08); pop(VEND+.5,.11)
K.set_duration(DUR); fx=np.zeros((K.N,2)); [K.place(fx,s,t,g,p) for t,s,g,p in ev]
v,_=sf.read('work/vo.wav'); v=np.concatenate([v,np.zeros(max(0,int(DUR*SR)-len(v)))])[:int(DUR*SR)]; sf.write('work/vo_full.wav',v.astype(np.float32),SR); print(K.mixdown('work',np.zeros((K.N,2)),fx,'work/vo_full.wav',None),len(ev))
