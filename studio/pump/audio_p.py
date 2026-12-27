"""python3 audio_p.py long|C1..C6 : clean voice + effects made in code. No music."""
import sys,os,math,numpy as np,soundfile as sf
M=sys.argv[1]; import reel_p as R, audiokit as K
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
for t,_ in R.SC[1:]: wh(t-.10,.045)
E(car(),.0,.10,.4); E(flow(2.5),.5,.075,-.2); count(.55,2.4,.014,.12); thud(A(12)-.05,.07); E(K.buzz(),A(13)+.28,.03); thud(A(14),.07); E(K.buzz(),A(15)-.05,.03); thud(A(17),.13); ding(A(17)+.03,.05); E(drip(),A(17)+.2,.07)
pop(A(22)-.1); E(flow(A(35)-A(28)),A(28)-.1,.08,.3); count(A(28),A(35)-A(28)-.1,.014,.12); ding(A(35),.04); thud(A(46)-.08,.09); pop(A(53)-.1); E(car(),A(58)-.3,.11,.5); thud(A(60)-.08,.08); pop(A(66)-.1); [pop(A(k)-.05) for k in(69,74)]; thud(A(84)-.08,.09)
flip(A(91)-.05,.09); thud(A(91),.10); thud(A(102)-.05,.07); E(K.buzz(),A(103)+.02,.03); thud(A(104),.07); E(K.buzz(),A(105)+.35,.03); thud(A(108)-.08,.12); E(ring(2300,.5),A(108),.05); pop(A(114)-.1); E(wood(220),A(116),.09); ding(A(118),.045); [E(K.tick(),A(125)+i*.23,.03,.3) for i in range(9)]; thud(A(129)-.1,.08); pop(A(141)-.1)
[E(ring(1500+70*i,.35),A(149)+i*.13+.8,.035,.2) for i in range(10)]; E(K.womp(),A(157)-.05,.06); E(car(),A(162),.10,.4); thud(A(174)-.1,.08)
E(car(),62.7,.08,.4); E(flow(2.3),63.4,.06,-.2); E(flow(1.3),A(189)-.1,.11); thud(A(193)-.1,.09); g=A(209)-.03; flip(g,.09); thud(g+.05,.15); E(K.womp(),g+.25,.05); E(K.shimmer(),A(213)-.1,.025); pop(A(219)-.1); pop(A(221)-.1); g=A(229)-.05; thud(g,.16); E(K.womp(),g+.2,.07); pop(A(235)-.1); thud(A(243)-.08,.09); thud(A(256)-.08,.10); flip(A(264)-.05,.08); ding(A(266)-.05,.04); E(car(),A(271)-.2,.09,.4); pop(A(274)-.1)
E(flow(2.0),OFF,.07,-.2); pop(B(11)-.1); pop(B(18)-.1); count(B(23)-.1,.3,.03); count(B(26)-.1,.3,.03); count(B(31),B(35)-B(31)+.3,.016,.06); thud(B(35),.11); ding(B(35)+.02,.045); thud(B(47)-.08,.12); thud(B(51)-.1,.08)
for k in(56,63,66,88): thud(B(k)-.08,.10); E(ring(1500+k*6,.5),B(k),.04)
steamn=lambda d:K.hp(rng.standard_normal(len(K.tt(d))),3000)*np.sin(math.pi*K.tt(d)/d)*.35
E(steamn(3.4),B(70),.05); thud(B(93)-.08,.10); thud(B(98)-.08,.13); ding(B(98),.055); pop(B(105)-.1); thud(B(116)-.08,.11); E(ring(2400,.5),B(116),.04); pop(B(122)-.1); thud(B(128)-.08,.10); pop(B(132)-.1); thud(B(134)+.05,.09); [E(K.tick(),B(138)+i*(B(145)-B(138))/10,.05,-.4+.09*i) for i in range(10)]; thud(B(143)-.05,.09)
pop(B(148)-.1); thud(B(156)-.08,.15); [E(car(1.4),B(157)+i*2.1,.035,-.5+.5*(i%3)) for i in range(5)]; pop(B(160)-.1); thud(B(169)-.08,.12); ding(B(169),.045); pop(B(176)-.1); thud(B(181)-.1,.08); pop(B(191)-.1); thud(B(194),.13); E(K.womp(),B(204)-.05,.06); pop(B(210)-.1); thud(B(218)-.1,.09); pour(110,B(222)-.05,1.6,.06,1); thud(B(224)+.4,.10); pop(B(231)-.1); E(steamn(.5),B(235)-.1,.06,-.4); [E(beep(f),B(236)-.05+i*.09,.06) for i,f in enumerate((900,1200,1600))]; ding(B(238)-.05,.05); thud(B(245)-.1,.09)
S5,S6,S7=R.S5,R.S6,R.S7
count(S5+.3,.25,.03); count(B(258)-.05,.25,.03); pop(B(269)-.1); thud(B(273)-.08,.09)
for i,k in enumerate((280,281,283)): E(beep(900+250*i),B(k)-.03,.09,.3); E(K.tick(),B(k)-.03,.06,.3)
E(beep(1600),B(294)+.02,.09); E(K.thump(),B(294)+.02,.07); E(flow(1.4),B(294)+.05,.08,.3); pop(B(303)-.1); E(flow(1.3),B(306)-.1,.09,.3); count(B(311)-.1,.9,.03,.07); thud(B(323)-.1,.08); pop(B(331)-.1); z=B(341)-.05; count(z-.35,.3,.03,.05); thud(z,.12); ding(z+.03,.055); thud(B(350)-.08,.14)
air=lambda d=.8:K.bp(rng.standard_normal(len(K.tt(d))),1800,7000)*np.minimum(1,K.tt(d)/.03)*np.clip((d-K.tt(d))/.3,0,1)*.5
pop(B(357)-.1); E(air(),B(367)-.05,.06,-.4); ding(B(368)+.12,.05); [E(drip(),B(369)+i*.16,.05) for i in range(3)]; ding(B(372)+.12,.05); thud(B(382)-.1,.08); pop(B(387)-.1); E(clank(),B(391)-.1,.08,-.3); thud(B(402)-.05,.11); ding(B(402),.05); pop(B(408)-.1); E(flow(1.6),B(408),.06,-.3); thud(B(414)-.1,.10); pop(B(427)-.1); E(steamn(.35),B(429)+.05,.05); E(drip(),B(432)+.50,.13); [E(K.tick(),B(435)+i*(B(438)-B(435))/8,.05) for i in range(8)]; E(K.womp(),B(442)-.05,.06); pop(B(448)-.1)
E(car(),S7-.2,.09,.4); E(flow(2.1),S7+.3,.06,-.2); thud(B(471)-.08,.12); ding(B(471),.055); pop(B(478)-.1); thud(B(486)-.1,.09); ding(B(488)+.45,.045)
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
