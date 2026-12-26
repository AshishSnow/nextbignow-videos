"""python3 audio_j.py long|A|B|C : clean voice + effects made in code. No music."""
import sys,math,numpy as np,soundfile as sf
M=sys.argv[1]; import reel_j as R, audiokit as K
A,B,OFF=R.A,R.B,R.OFF; SR=48000; ev=[]; E=lambda s,t,g,pan=0:ev.append((t,s,g,pan)); rng=np.random.default_rng(2)
def ring(f=1900,d=.5): t=K.tt(d); return sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t*k) for r,a,k in((1,.5,9),(1.5,.35,13),(2.4,.25,20),(3.7,.12,32)))*np.minimum(1,t/.001)
def clink(f=2600): t=K.tt(.16); return sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t*k) for r,a,k in((1,.5,38),(1.47,.3,50),(2.09,.2,70)))*np.minimum(1,t/.001)
def pour(d): n=len(K.tt(d)); x=K.bp(rng.standard_normal(n),500,2600); t=K.tt(d); return x*(.6+.4*np.sin(2*np.pi*9*t+3*np.sin(2*np.pi*2.3*t)))*np.minimum(1,t/.08)*np.clip((d-t)/.15,0,1)*.4
def drum(d): t=K.tt(d); return K.lp(rng.standard_normal(len(t)),420)*(.55+.45*np.sin(2*np.pi*1.5*t))*np.minimum(1,t/.4)*np.clip((d-t)/.4,0,1)*.9
def key(): t=K.tt(.05); return (np.sin(2*np.pi*1500*t)*.4+K.hp(rng.standard_normal(len(t)),2500)*.5)*np.exp(-t/.008)
def bellb(): return np.concatenate([ring(2350,.16),ring(2350,.5)])
def marker(d=.9): t=K.tt(d); return K.bp(rng.standard_normal(len(t)),1500,5000)*(.6+.4*np.sin(2*np.pi*7*t))*np.minimum(1,t/.05)*np.clip((d-t)/.1,0,1)*.35
thud=lambda t,g=.11:(E(K.thump(),t,g),E(K.boom(.9,62,28),t,g*.45)); pop=lambda t,g=.065:E(K.pop(800,400),t,g); wh=lambda t,g=.055,d=.32:E(K.whoosh(d),t,g)
for t,_ in R.SC[1:]: wh(t-.12,.05)
def grid(n,a,d,f=2600,g=.03,step=3):
    for i in range(0,n,step): E(clink(f+180*math.sin(i*1.7)),a+d*i/n,g,-.4+.8*((i%10)/10))
def tick(a,b,p=.5,g=.03):
    while a<b: E(K.tick(),a,g,.3); a+=p
# hook
thud(.02,.10); E(ring(1500,.8),.45,.07,.3); tick(.0,1.4,.09,.022); pop(A(4))
for k in(11,12,15): thud(A(k)+.07,.10)
pop(A(22)); wh(A(28)-.3); wh(A(36)-.3); [E(ring(1800+k*250,.4),A(23)+k*.22,.04,.3) for k in range(3)]; grid(15,A(30),1.2,2500,.03,2); tick(A(37),A(46)-.3,.35)
E(ring(2100,.3),A(49)+.18,.05); E(pour(A(61)-A(54)-.2),A(54)-.1,.11,.2); E(pour(1.7),A(66)-.05,.12,.2); [pop(A(k)-.05,.045) for k in(54,55,56,57,59)]; pop(A(62)-.1); E(K.ding(),A(69),.05)
for k in(77,80,83): thud(A(k)+.13,.10)
thud(A(91)-.05,.12); E(K.ding(1320),A(91),.045)
grid(100,A(94)-.1,.95); E(K.womp(),A(107),.07); grid(80,A(114)-.1,1.28,3000,.032); E(K.ding(),A(119)+.2,.05)
tick(A(124),A(130),.12,.022); E(ring(1500,.9),A(134),.09,.3); thud(A(134),.08)
t=A(137)
while t<A(152)-.2: E(clink(2500),t,.045,rng.uniform(-.5,.5)); E(K.tick(),t,.028,.3); t+=.62
thud(A(150)-.05,.09); thud(A(158)+.18,.11); pop(A(164)-.1); 
E(K.womp(),A(174)+.2,.04); wh(A(174)+.15,.05,.2); wh(A(176)+.15,.05,.2); E(ring(1650,.35),A(177)+.1,.06); E(ring(2200,.45),A(177)+.24,.06); thud(A(182),.11); E(K.ding(),A(182)+.02,.05)
E(ring(1250,.8),A(189),.08); wh(A(189)-.05,.07,.4)
for k,f in((194,1350),(202,1600),(204,1800),(206,1450)): E(ring(f,.5),A(k)-.1,.065,.25); pop(A(k),.04); E(K.thump(),A(k)-.1,.05)
E(K.ding(),A(213),.05); E(ring(2100,.8),A(216),.05); E(K.buzz(),A(220),.02)
for i in range(4): E(ring(1300+i*180,.4),A(235)-.1+i*.05,.05,.25)
E(K.womp(),A(238),.07); E(K.buzz(),A(245)-.02,.035); [thud(A(k)+.08,.11) for k in(247,250,254)]; E(K.ding(),A(256),.055)
grid(31,A(262),1.4,1700,.035,1)
t=A(274)
while t<A(289)-.3: E(ring(1500,.25),t,.03,rng.uniform(-.4,.4)); E(K.tick(),t+.3,.028,.3); t+=1.1
thud(A(289)+.18,.08); thud(A(289)+.34,.08); E(K.buzz(),A(295)+.1,.03)
E(drum(B(36)-OFF),OFF,.035,.25); [thud(B(k)+.08,.10) for k in(3,14,17)]; E(K.ding(),B(17)+.1,.045); [pop(B(k)-.05,.06) for k in(27,28,29,30)]; thud(B(34)-.02,.13)
for i in range(20): E(K.thump(),B(36)-.05+2.2*i/20,.035,-.5+(i%10)/10)
E(K.ding(),B(42),.045); tick(B(45),B(56)-.6,.4); thud(B(56)-.22,.09); thud(OFF+24.08,.09); thud(B(64)-.07,.08)
for a in(B(56)+.15,OFF+24.5): E(K.buzz(),a,.032)
E(K.ding(),B(66),.06); E(ring(2100,.8),B(66)+.06,.04); wh(B(72)-.25,.07); wh(B(76)-.25,.07); E(drum(B(76)-B(72)+.1),B(72)-.1,.06); E(K.thump(),B(68)+.1,.07); E(K.thump(),B(76)+.1,.07)
for q in(B(82)+.38,B(83)+.28,B(85)+.28): thud(q,.09)
for k in(89,93,97): pop(B(k)-.1)
tick(B(99),B(116),.5,.024); E(K.ding(),B(118),.05); thud(B(116)+.28,.08); E(K.ding(1320),B(125),.05)
for q,n in((138,2),(141,4),(143,1),(149,3),(152,4),(157,3),(162,1)):
    for j in range(n): E(key(),B(q)+j*.13-.05,.10,.25)
E(K.ding(),B(143)+.05,.05); E(K.ding(),B(162)+.05,.06); thud(B(162),.07)
t=B(170)
for i in range(14): E(clink(2700),t+i*.1,.03,.2)
wh(B(180)+.25,.08,.4); E(K.thump(),B(180)+.6,.07); E(marker(1.1),B(193)-.1,.07,.3); pop(B(198)-.1)
thud(B(203),.13); pop(B(207)-.1); thud(B(216),.09); E(bellb(),B(224),.05,.1); wh(B(224)-.4,.07,.5); E(bellb(),B(228),.035,.3)
thud(B(232)+.08,.10); thud(B(239)+.03,.10); E(K.ding(),B(239)+.08,.05); E(bellb(),B(243),.04); [E(K.tick(),B(242)+i*.16,.018,-.1) for i in range(int((B(252)-B(242))/.16))]; E(K.ding(),B(251),.045)
thud(B(257)+.05,.09); thud(B(262)-.03,.15); E(ring(1500,1.0),B(262),.07); E(K.shimmer(),B(262),.03); pop(B(269)-.1); thud(B(274)-.05,.09); E(K.ding(),B(276)+.5,.045)
v1,_=sf.read('work/vo1.wav'); v2,_=sf.read('work/vo2.wav'); S=lambda x,a,b:x[int(a*SR):int(b*SR)].copy(); 
def fade(x,n=480): x[:n]*=np.linspace(0,1,n); x[-n:]*=np.linspace(1,0,n); return x
long=np.concatenate([v1,np.zeros(int((OFF-R.N1)*SR)),S(v2,0,101.55)]); K.set_duration(R.DUR); fx=np.zeros((K.N,2))
if M=='long': vo=long; [K.place(fx,s,max(0,t),g,p) for t,s,g,p in ev if t<R.DUR]
else:
    vo=np.concatenate([fade(S(v2,R.h0,R.h1)),np.zeros(int(.12*SR)),fade(S(long,R.c0,min(R.c1,len(long)/SR)))]); d=R.HL-R.c0
    for t,s,g,p in ev:
        if R.c0-.05<t<R.c1-.05 or (M=='C' and t>=R.c0-.05): K.place(fx,s,max(0,t+d),g,p)
    P=lambda s,t,g,p=0:K.place(fx,s,t,g,p); P(K.whoosh(.32),R.HL-.12,.05)
    if M=='A': P(pour(1.6),.0,.12); P(K.thump(),.40,.10); P(ring(2100,.4),.42,.05)
    if M=='B': [P(ring(1300+200*i,.4),i*.46+.02,.06) for i in range(6)]
    if M=='C': [P(key(),i*.13,.10) for i in range(12)]; P(K.ding(),1.7,.05)
    if M!='C': e=R.DUR-R.TAIL; P(K.whoosh(.32),e-.1,.06); P(K.thump(),e+.28,.10); P(K.ding(),e+.3,.05)
sf.write(f'work/vo_{M}.wav',vo.astype(np.float32),SR); import os; os.makedirs(f'work/{M}',exist_ok=True); print(K.mixdown(f'work/{M}',np.zeros((K.N,2)),fx,f'work/vo_{M}.wav',None),R.DUR)
