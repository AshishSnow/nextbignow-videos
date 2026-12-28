"""python3 audio_a.py long|C1..C6 : clean voice + effects made in code. No music."""
import sys,os,math,numpy as np,soundfile as sf
M=sys.argv[1]; import reel_a as R, audiokit as K
A,B,OFF=R.A,R.B,R.OFF; SR=48000; ev=[]; E=lambda s,t,g,pan=0:ev.append((t,s,g,pan)); rng=np.random.default_rng(2)
def ring(f=1900,d=.5): t=K.tt(d); return sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t*k) for r,a,k in((1,.5,9),(1.5,.35,13),(2.4,.25,20),(3.7,.12,32)))*np.minimum(1,t/.001)
def wood(f=520): t=K.tt(.14); return (sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t*k) for r,a,k in((1,.6,42),(2.7,.3,70),(4.9,.15,110)))+K.hp(rng.standard_normal(len(t)),2200)*np.exp(-t/.004)*.2)*np.minimum(1,t/.0008)
def clank(): t=K.tt(.7); return sum(a*np.sin(2*np.pi*f*t+p)*np.exp(-t*k) for f,a,k,p in((311,.5,7,0),(742,.4,9,1),(1187,.3,12,2),(2093,.2,18,3),(3331,.12,26,1)))*np.minimum(1,t/.001)
def alarm(d=.6): t=K.tt(d); return (np.sin(2*np.pi*2350*t)+.5*np.sin(2*np.pi*3120*t))*(np.sin(2*np.pi*24*t)>0)*np.minimum(1,t/.01)*np.clip((d-t)/.04,0,1)*.4
def snore(d=1.5): t=K.tt(d); return K.lp(rng.standard_normal(len(t)),380)*(.5+.5*np.sin(2*np.pi*27*t))*np.sin(math.pi*t/d)**2*1.6
def belt(d): t=K.tt(d); return K.bp(rng.standard_normal(len(t)),90,420)*(.7+.3*np.sin(2*np.pi*4*t))*np.minimum(1,t/.3)*np.clip((d-t)/.3,0,1)*.7
def strike(): t=K.tt(.3); return K.bp(rng.standard_normal(len(t)),1500,5000)*np.minimum(1,t/.03)*np.clip((.3-t)/.08,0,1)*.4
thud=lambda t,g=.11:(E(K.thump(),t,g),E(K.boom(.9,62,28),t,g*.45)); pop=lambda t,g=.06:E(K.pop(800,400),t,g); wh=lambda t,g=.05,d=.32:E(K.whoosh(d),t,g); ding=lambda t,g=.05,f=None:E(K.ding(f) if f else K.ding(),t,g)
def pour(n,a,d,g=.05,step=2):
    for i in range(0,n,step): E(wood(430+260*rng.random()),a+d*i/n+rng.uniform(-.01,.01),g*rng.uniform(.6,1),rng.uniform(-.6,.6))
def tick(a,b,p=.5,g=.026):
    while a<b: E(K.tick(),a,g,.3); a+=p

def car(d=1.6): t=K.tt(d); return (K.lp(rng.standard_normal(len(t)),300)*.9+.35*np.sin(2*np.pi*(62-14*t/d)*t))*np.minimum(1,t/.15)*np.clip((d-t)/.7,0,1)**1.3
def flow(d): t=K.tt(d); x=K.bp(rng.standard_normal(len(t)),350,1900); return x*(.65+.35*np.sin(2*np.pi*7*t+2*np.sin(2*np.pi*1.7*t)))*np.minimum(1,t/.12)*np.clip((d-t)/.2,0,1)*.45
def beep(f=1650): t=K.tt(.09); return np.sin(2*np.pi*f*t)*np.minimum(1,t/.004)*np.clip((.09-t)/.02,0,1)*.4
def count(a,d,g=.022,s=.07):
    t=a
    while t<a+d: E(beep(1250+500*(t-a)/d),t,g,.25); t+=s
def drip(): t=K.tt(.16); return np.sin(2*np.pi*np.cumsum(520+1300*np.clip(t/.09,0,1)**2)/SR)*np.exp(-t*22)*np.minimum(1,t/.002)
flip=lambda t,g=.07:(E(K.tick(),t,g),E(wood(300),t+.03,g*.8),E(wood(420),t+.14,g*.6))
_steam=lambda d:K.hp(rng.standard_normal(len(K.tt(d))),1500)*np.sin(math.pi*K.tt(d)/d)*.35

def jet_(d=2.4,up=True): t=K.tt(d); e=np.sin(math.pi*np.clip(t/d,0,1))**1.3; n=rng.standard_normal(len(t)); f=(420+520*t/d) if up else (900-420*t/d); return (K.lp(n,520)*.9+K.bp(n,700,2600)*.35+.07*np.sin(2*np.pi*np.cumsum(f)/SR))*e
def flap(n=7): t=K.tt(.42); x=np.zeros(len(t)); [x.__setitem__(slice(int(k*.05*SR),int(k*.05*SR)+900),x[int(k*.05*SR):int(k*.05*SR)+900]+rng.standard_normal(900)*np.exp(-np.arange(900)/120)) for k in range(n)]; return K.bp(x,900,5200)*.9
def chime(): t=K.tt(1.3); return sum(np.where(t>=s,np.sin(2*np.pi*f*(t-s))*np.exp(-(t-s)*4.5),0) for s,f in((0,659),(.32,523)))*.4*np.minimum(1,t/.004)
def ching(t,g=.05): E(ring(2100,.5),t,g); E(ring(2600,.4),t+.07,g*.7)
def coinsfx(a,n=8,st=.12,g=.03): [E(ring(1500+80*i,.32),a+i*st,g,.4-.1*i) for i in range(n)]
from reel_a import CUT as C
for t,_ in R.SC[1:]: wh(t-.10,.045)
E(jet_(2.2,False),0,.10,.3); flip(A(9)-.05,.09); thud(A(9),.09); flip(A(16)-.05,.09); ding(A(17),.04)
count(A(20),1.6,.016,.06); thud(A(25),.09); pop(A(30)-.1); thud(A(31)-.05,.14); ding(A(31),.045); pop(A(35)-.1); count(A(39)-.4,1.7,.016,.05); thud(A(50)-.05,.13)
thud(A(58)-.08,.10); thud(A(67)-.08,.10); ding(A(67),.04); wh(A(78)-.2,.07,.7); thud(A(80),.08); coinsfx(A(81)+.6,14,.12,.034); ching(A(85),.05); [ (E(wood(500+60*i),A(k)-.06,.09),ding(A(k),.03)) for i,k in enumerate((96,98,100))]; E(jet_(3.2),A(92),.05); thud(A(104)-.08,.12); [E(beep(1100+90*i),A(106)+.35+i*.24,.05) for i in range(6)]; count(A(112),3.4,.018,.06); thud(A(119)-.08,.13); ding(A(119),.045)
thud(C[0]+.05,.08); thud(A(139)-.05,.08); E(K.buzz(),A(140)+.25,.03); thud(A(141)-.05,.08); E(K.buzz(),A(142)+.2,.03); ching(A(149)-.05,.04); flip(A(152)+.65,.07); thud(A(155)-.08,.13); ching(A(155),.05)
E(jet_(1.6),A(159)-.1,.13); thud(A(163)-.02,.15); thud(A(164)-.06,.07); pop(A(169)-.1); thud(A(173)-.08,.13); pop(A(190)-.1); thud(A(195)-.08,.10); E(K.womp(),A(195),.05); ding(A(198)-.05,.035); ding(A(204)-.05,.035,700); thud(A(210)-.08,.09); wh(A(212)-.1,.06); E(wood(300),A(212)+.42,.12); thud(A(219)-.1,.17); E(K.womp(),A(219)+.12,.07); pop(A(231)-.1); count(A(239)-.1,1.3,.018,.06); thud(A(242)-.08,.12); ding(A(242),.045)
[E(wood(420+40*i),C[1]-.1+i*.24,.06,-.5+.1*i) for i in range(11)]; thud(A(269)-.08,.10); E(K.womp(),A(270),.05); E(jet_(2.6),A(273)-.3,.13); thud(A(275)-.1,.08); E(belt(2.6),A(280),.09); pop(A(283)-.1); E(belt(1.8),A(287),.07); pop(A(289)-.1); tick(A(294),A(311),.5,.04); thud(A(300)-.08,.10); thud(A(307)-.08,.12); E(wood(240),A(308),.13); count(A(315)-.15,.8,.03,.08); thud(A(316),.13); ding(A(316),.05); pop(A(321)-.1)
[(E(wood(480+50*i),A(332)-.1+i*.17,.08),E(K.tick(),A(332)-.1+i*.17,.04)) for i in range(5)]; [E(beep(1000+110*i),A(340)-.1+i*.12,.05) for i in range(5)]; thud(A(346)-.08,.12); ding(A(346),.045); pop(A(351)-.1); thud(A(356)-.08,.08); E(jet_(2.2),A(359),.08); thud(A(369)-.08,.12); ding(A(369),.045)
O=OFF; count(O,1.2,.018,.06); thud(O+1.2,.09); count(B(12)-.15,.7,.02,.06); ching(B(14),.05); thud(B(21),.09); E(K.womp(),B(22),.05); thud(B(27)-.08,.09); thud(B(37)-.08,.10); 
for a_,g_ in((B(45)-.1,.05),(B(50),.05),(B(57),.05)): [E(wood(420+300*rng.random()),a_+i*.07,.045,rng.uniform(-.6,.6)) for i in range(14)]; ching(a_+.05,.04)
thud(B(62)-.08,.10); thud(B(66)-.08,.11); [E(wood(520+70*i),B(k)-.06,.10) for i,k in enumerate((69,70,71))]; pop(B(74)-.1); E(K.womp(),B(79)-.05,.06); thud(B(79)-.08,.09); E(jet_(2.6),B(83)-.2,.16,-.5); thud(B(91)-.08,.16); E(K.womp(),B(91)+.1,.07); [E(K.pop(700,350),B(101)-.2+i*.05,.035,rng.uniform(-.5,.5)) for i in range(20)]; thud(B(102)-.08,.12); [E(wood(420+300*rng.random()),B(109)-.2+i*.06,.045,rng.uniform(-.6,.6)) for i in range(16)]; ding(B(110),.04); [E(wood(420+300*rng.random()),B(116)-.2+i*.06,.045,rng.uniform(-.6,.6)) for i in range(13)]; ching(B(117),.05)
coinsfx(C[2],16,.11,.034); thud(B(134)-.05,.09); E(_steam(1.5),B(143)-.2,.10); count(B(143)-.2,1.1,.018,.06); thud(B(146),.14); [E(wood(400+50*i),B(k)-.06,.09) for i,k in enumerate((151,152,153,154,156))]; count(B(160)-.1,.7,.03,.09); thud(B(166)-.08,.12); thud(B(168),.17); E(K.womp(),B(168)+.15,.07); thud(B(174)-.08,.14)
pop(B(186)-.1); E(K.womp(),B(188)-.05,.07); thud(B(188)-.08,.12); count(B(197)-.3,1.0,.02,.06); thud(B(199),.11); ding(B(199),.05); wh(B(208)-.1,.06); E(wood(300),B(208)+.42,.12); thud(B(211)-.08,.09); [ching(B(k)-.06,.04) for k in(218,222,225)]; thud(B(236)-.08,.12); ching(B(237),.055); thud(B(249)-.08,.12); [E(K.pop(900,500),B(251)-.15+i*.05,.035,rng.uniform(-.5,.5)) for i in range(20)]; ding(B(254),.05); [E(beep(1300),B(260)+i*.7,.035) for i in range(2)]
ding(C[3]+.15,.05); E(beep(1200),C[3]+.1,.05); E(K.buzz(),B(270)-.1,.05); thud(B(271),.11); thud(B(276)-.05,.13); ding(B(276),.05); pop(B(278)-.1); count(B(280)-.1,.4,.03); thud(B(288)-.08,.12); ding(B(288),.05); thud(B(294)-.1,.10); [(E(wood(520),B(k)-.08,.10),ding(B(k)+.02,.04)) for k in(297,306)]; E(K.buzz(),B(321)-.1,.045); thud(B(321)-.08,.08); [E(K.tick(),B(327)+i*.09,.07) for i in range(5)]; ding(B(329),.055); thud(B(329)-.05,.09)
E(chime(),B(333)-.15,.14); E(flap(),B(334)-.12,.10); thud(B(339)-.08,.10); E(flap(),B(351)-.12,.11); E(K.womp(),B(351)+.1,.05); thud(B(355)-.08,.09); ching(B(358),.05); thud(B(372)-.08,.11); [E(K.pop(700,380),B(375)+.15+i*.22,.06) for i in range(4)]; pop(B(380)-.1); t0=B(385)+.0; E(strike(),t0,.20); E(K.tick(),t0,.10); E(K.tick(),t0+.09,.08)
E(jet_(2.2,False),C[4],.07,.3); pop(B(396)-.1); flip(B(401)-.1,.09); thud(B(404)-.08,.13); pop(B(412)-.1); thud(B(416)-.05,.11); ding(B(416),.05); ding(B(418)+.4,.045)
def rd(p): v,_=sf.read(p); return v if v.ndim==1 else v[:,0]
v1,v2=rd('work/vo1.wav'),rd('work/vo2.wav'); v=np.concatenate([v1,np.zeros(int(round(OFF*SR))-len(v1)),v2,np.zeros(SR)])
def cut(a,b,n=300): x=v[int(a*SR):int(b*SR)].copy(); x[:n]*=np.linspace(0,1,n); x[-n:]*=np.linspace(1,0,n); return x
vo=np.concatenate([cut(a,b) for a,b in R.SEG]+[np.zeros(int(R.TAIL*SR))]); K.set_duration(R.DUR); fx=np.zeros((K.N,2)); off=0
for a,b in R.SEG:
    for t,s,g,p in ev:
        if a-.12<=t<(b-.02 if M!='long' else 1e9): K.place(fx,s,max(0,t-a+off),g,p)
    off+=b-a
if M!='long': P=lambda s,t,g,p=0:K.place(fx,s,t,g,p); P(K.whoosh(.32),off-.1,.05); P(K.thump(),off+.2,.09); P(K.ding(),off+.22,.05)
sf.write(f'work/vo_{M}.wav',vo.astype(np.float32),SR); os.makedirs(f'work/{M}',exist_ok=True); print(K.mixdown(f'work/{M}',np.zeros((K.N,2)),fx,f'work/vo_{M}.wav',None),R.DUR)
