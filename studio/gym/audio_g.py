"""python3 audio_g.py long|A|B : clean voice + effects made in code. No music."""
import sys,os,math,numpy as np,soundfile as sf
M=sys.argv[1]; import reel_g as R, audiokit as K
A=R.A; SR=48000; ev=[]; E=lambda s,t,g,pan=0:ev.append((t,s,g,pan)); rng=np.random.default_rng(2)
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
for t,_ in R.SC[1:]:
    if t<127: wh(t-.12)
thud(.02,.09); pour(102,.3,2.75,.055); thud(A(9)-.05,.08)
pop(A(15)-.1); thud(A(24)-.08,.10); thud(A(31)-.08,.12); E(ring(1700,.6),A(35),.05); pop(A(40)-.1); E(clank(),A(43)+.05,.09); wh(A(45),.05,.6)
for k in(57,60,63): thud(A(k)-.02,.09); E(ring(1500+k*8,.5),A(k)+.05,.05)
thud(A(72)-.1,.13); ding(A(72),.05); pop(A(76)-.1); b=A(79)-.15; pour(136,b+.2,A(84)-b+.4,.05); ding(A(82),.04); E(K.womp(),A(90)-.05,.06)
wh(A(97)-.1,.06,.5); a30=A(103)-.05; pour(30,a30+.2,1.56,.075,1); ding(A(108),.045); tick(A(110),A(116),.16,.03); tick(A(117),A(123)-.1,.5,.03); pour(30,A(123)+.2,1.5,.075,1); a1=A(132)-.15; pour(140,a1+.2,1.38,.065); thud(A(134)-.08,.10); pop(A(139)-.1); thud(A(141)-.05,.11)
a=A(148)-.10; [E(alarm(),a+.0+k*1.1,.055,-.5) for k in range(2)]; E(snore(),A(150)-.1,.07,.4); thud(A(156)-.05,.08); pop(A(160)-.1); thud(A(168)-.05,.09)
for m in range(4): x=A(176)-.05+m*.22; E(K.pop(500,180),x,.07,-.4+m*.3); E(wood(300),x+.12,.05)
thud(A(183)+.02,.08); E(ring(1500,.6),A(186)+.05,.06); pour(136,A(189)+.1,1.77,.045)
for k in(199,203,205): thud(A(k)-.08,.08)
E(strike(),A(210)-.05,.12); E(K.womp(),A(210)+.2,.06)
E(belt(A(227)-A(212)+.3),A(212),.06,.4); f0=A(220)-.1; [E(ring(1500+90*i,.35),f0+i*.30+.95,.045,.4) for i in range(9)]; E(snore(1.6),A(224),.05,-.5)
E(K.womp(),A(233),.05); e=A(246)-.12; pour(136,e+.95,2.3,.05); pop(A(250)-.1)
E(ring(1100,.6),A(255),.04); ding(A(265)-.05,.05); r=A(273)-.05; wh(r-.05,.05,.25); E(clank(),r+.24,.13,.4); thud(r+.24,.14); g=A(287)-.08; wh(g-.05,.04,.25); E(clank(),g+.24,.07,-.4); ding(g+.3,.05); E(clank(),A(295),.05); thud(A(296)-.08,.10)
E(strike(),A(303)-.02,.10); pop(A(306)-.1); ding(A(316)-.05,.05)
for m in range(12): E(K.pop(700+m*45,420+m*20),A(309)+m*(A(314)-A(309)+.3)/12,.06,.2)
thud(A(325)-.08,.10); pop(A(334)-.1); rg=A(338)-.1; pour(150,rg,A(345)+.35-rg,.06,1); thud(A(345)+.3,.13); pop(A(352)-.1); pop(A(362)-.1); thud(A(367)-.1,.09); ding(A(369)+.5,.045)
v,_=sf.read('work/vo1.wav')
def cut(a,b,n=360): x=v[int(a*SR):int(b*SR)].copy(); x[:n]*=np.linspace(0,1,n); x[-n:]*=np.linspace(1,0,n); return x
vo=np.concatenate([cut(a,b) for a,b in R.SEG]+[np.zeros(int(R.TAIL*SR))]); K.set_duration(R.DUR); fx=np.zeros((K.N,2)); off=0
for a,b in R.SEG:
    for t,s,g,p in ev:
        if a-.03<=t<(b if len(R.SEG)>1 else 1e9): K.place(fx,s,max(0,t-a+off),g,p)
    off+=b-a
if M!='long': P=lambda s,t,g,p=0:K.place(fx,s,t,g,p); P(K.whoosh(.32),off-.1,.05); P(K.thump(),off+.25,.09); P(K.ding(),off+.28,.05)
if M=='B': P(K.thump(),.02,.10); P(ring(1500,.6),1.75,.05); P(K.whoosh(.32),2.62,.05)
sf.write(f'work/vo_{M}.wav',vo.astype(np.float32),SR); os.makedirs(f'work/{M}',exist_ok=True); print(K.mixdown(f'work/{M}',np.zeros((K.N,2)),fx,f'work/vo_{M}.wav',None),R.DUR)
