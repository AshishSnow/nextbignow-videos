import sys,json,math; sys.path.insert(0,'../plane')
import numpy as np,soundfile as sf,audiokit as K
AL=json.load(open('work/align.json')); A=lambda i:AL[i][1]; SC={i:a for i,a,_ in json.load(open('work/sc.json'))}; VEND=165.03; DUR=VEND+3.; SR=48000; rng=np.random.default_rng(3); ev=[]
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

def tear(d=.5): t=K.tt(d); return K.bp(rng.standard_normal(len(t)),900,7000)*(.4+.6*(rng.random(len(t))>.55))*np.clip(t/.02,0,1)*np.exp(-t*4)
def alarm(d=.7): t=K.tt(d); return (np.sin(2*np.pi*1900*t)+.6*np.sin(2*np.pi*2350*t))*((t*22%1)<.5)*np.clip((d-t)/.15,0,1)*.35
def snore(): t=K.tt(1.1); return K.bp(rng.standard_normal(len(t)),80,480)*(.5+.5*np.sin(2*np.pi*24*t))*np.sin(np.pi*t/1.1)**2*2
def snip(): t=K.tt(.09); return K.hp(rng.standard_normal(len(t)),3200)*np.exp(-t*55)*1.3+.3*np.sin(2*np.pi*3400*t)*np.exp(-t*60)
def knock(): t=K.tt(.14); return (np.sin(2*np.pi*190*t)+.5*np.sin(2*np.pi*430*t))*np.exp(-t*34)*1.2
def tick_(f=2400): t=K.tt(.04); return np.sin(2*np.pi*f*t)*np.exp(-t*120)+.5*rng.standard_normal(len(t))*np.exp(-t*200)
def bell(f=660,d=1.6): t=K.tt(d); return sum(a*np.sin(2*np.pi*f*k*t)*np.exp(-t*(2+k)) for k,a in((1,1),(2.0,.5),(2.76,.35),(5.4,.15)))*.5
def cric(d): t=K.tt(d); return np.sin(2*np.pi*4300*t)*((t*3%1)<.35)*((t*36%1)<.5)*.4*np.clip(t/.3,0,1)*np.clip((d-t)/.3,0,1)
SOFT=(4,8,13,16,20,24,27,30,34,39,40); W=lambda i,o=0.:A(i)+o; chime=lambda t,g=.05,p=0.:[E(K.ding(k),t+i*.08,g,p) for i,k in enumerate((1046,1318,1568,2093))]
clk=lambda a,b,g=.05,st=.25:[E(tick_(2400 if i%2 else 1900),x,g,(-1)**i*.3) for i,x in enumerate(np.arange(a,b,st))]
[wh(S(k),.035,.25,(-1)**k*.3) for k in SC if k>0 and k not in SOFT]; [E(K.whoosh(.6),S(k)-.05,.09) for k in SOFT]
[E(air(b-a),a,.016) for a,b in((S(2),S(4)),(S(11)+1.2,S(12)),(S(33),S(36)))]; E(cric(2.3),0,.05); E(cric(DUR-S(40)),S(40),.05); E(snore(),.7,.10,-.3)
E(alarm(.55),W(6)-.05,.10); E(bird(),W(6)+.1,.05,.4); thud(W(9)-.05,.26); wh(W(9)-.15,.08)
E(tear(.6),W(14)-.05,.30); thud(W(14)-.03,.26); [E(paper(),W(14)+.05*i,.08,rng.uniform(-.6,.6)) for i in range(8)]; pop(W(16)-.05,.12)
[E(knock(),S(2)+.22+i*.16,.34,.5) for i in range(3)]; wh(W(20)-.2,.09,.5); pop(W(22),.10,.4); pop(W(24),.11,.4); pop(W(29),.11,-.3); E(K.boing(),W(32),.05)
pop(S(4)+.05,.10); thud(W(40)-.05,.34); [pop(W(k)-.05,.10,p) for k,p in((44,-.4),(45,0),(47,.4))]; E(K.boing(),W(52),.05)
steps(S(5),S(5)+1.2,.14,.10); clk(S(5),S(6),.09,.2); E(growl(.8),S(5)+.1,.08); pop(W(59),.12)
steps(S(6)+.1,S(7),.21,.10); E(blip(1400),S(6)+.6,.05); thud(W(67)-.05,.30); E(paper(),S(7)+.05,.18,.3)
pop(S(8)+.2,.08); pop(W(74),.10); pop(W(79),.10,.4); clk(W(79)+.1,S(9),.07); [pop(S(9)+.05+i*.1,.06,-.4+i*.2) for i in range(4)]; [E(blip(1200+120*i),S(9)+.3+i*.12,.04) for i in range(4)]; pop(W(86),.12,.4); ding(W(86)+.1,.05); chime(W(90),.05)
E(rise(2.4),S(10)+.1,.06); [E(blip(700+60*i),S(10)+.2+i*.2,.03,math.sin(i*.6)*.5) for i in range(11)]; thud(W(101)-.05,.20); E(alarm(.4),W(101),.09,.4)
thud(W(106)-.05,.32); E(alarm(.6),W(106),.10); clk(W(106)+.5,W(108),.09,.2); pop(W(108)+.6,.08,.3)
clk(S(12),W(129),.08,.11); [E(K.pop(500+i*30,900),S(12)+.1+i*.14,.05,-.4+i*.05) for i in range(17)]; E(rise(1.3),W(129)-1.35,.07); ding(W(129),.09); thud(W(129)-.05,.16); [E(paper(),W(132)+i*.12,.10,-.4+(i%5)*.2) for i in range(10)]; thud(W(134)-.05,.24)
steps(S(13)+.1,S(14),.17,.10); E(growl(.6),W(141)+.2,.04,-.4); E(K.womp(),W(141)+.3,.06)
wh(W(149)-.1,.10); wh(W(149)+.05,.10); E(K.buzz(),W(149),.06); thud(W(151)-.05,.26); E(growl(.8),W(151),.12); thud(W(153)-.05,.46); E(alarm(.7),W(153),.12)
E(bell(520),S(15)+.1,.16); [E(snip(),t,.22,.3) for t in np.arange(W(163),W(167)+.1,.22)]; E(tear(.5),W(167)-.05,.24,.3); thud(W(167)-.03,.26); pop(W(168),.10,.3)
pop(S(16)+.05,.10,-.4); wh(W(172)-.05,.12); E(K.boing(),W(172),.07); pop(W(172)+.2,.13,.4)
E(blip(1600),S(17)+.1,.06,.3); [E(blip(1500+60*i),S(17)+.6+i*.25,.035,.3) for i in range(5)]; ding(W(181),.06); pop(W(186),.11)
E(K.buzz(),W(190)-.05,.08); thud(W(190)-.05,.30); [E(K.tick(),W(192)+i*.05,.07) for i in range(18)]; ding(W(192)+.92,.07); pop(W(195),.10)
pop(S(19)+.05,.07); thud(W(203)-.05,.24); E(tear(.5),W(203)+.2,.22); [E(paper(),W(203)+.25+i*.05,.07,rng.uniform(-.6,.6)) for i in range(8)]; E(snore(),W(207)+.25,.10,-.3); E(alarm(.5),W(212),.10); thud(W(213)-.05,.22)
E(heart_(1.4) if 'heart_' in globals() else K.womp(),S(20)+.1,.08); thud(W(221)-.05,.34); [E(coin(),W(221)+.05+i*.07,.09,-.5+i*.2) for i in range(6)]
steps(S(21)+.05,S(22),.14,.11); E(paper(),S(21)+.2,.12,-.3); pop(W(224),.11)
E(paper(),S(22)+.05,.20); [E(scrib() if 'scrib' in globals() else tick_(3000),S(22)+.4+i*.12,.05) for i in range(11)]; thud(W(235)-.03,.48); wh(W(236)+.2,.10); [E(K.tick(),W(236)+.3+i*.08,.07) for i in range(11)]; ding(W(236)+1.2,.07); pop(W(238),.09)
pop(S(23)+.1,.08); pop(W(247),.09,-.3); pop(W(252),.12,.3); E(K.womp(),W(255),.05); pop(W(258)-.05,.08,-.4); pop(W(261),.11); pop(W(264),.12,.4); chime(W(264)+.1,.05)
pop(W(270),.10,.3); E(K.womp(),W(273)+.1,.09); [wh(W(273)+.1+i*.22,.06,.2,(-1)**i*.5) for i in range(4)]; thud(W(277)-.05,.28); E(rise(.8),W(282)-.8,.07); thud(W(282)-.05,.44); chime(W(282)+.1,.06); [E(K.pop(600+i*50,1100),W(283)+i*.06,.05,rng.uniform(-.6,.6)) for i in range(8)]
E(bell(784),S(26)+.05,.14); E(bell(988),S(26)+.45,.12); [E(K.tick(),W(292)+i*.09,.05) for i in range(16)]; E(K.womp(),W(296),.10)
[E(tick_(3000),S(27)+.2+i*.11,.09,.3) for i in range(11)]; pop(W(300),.10); pop(S(28)+.05,.10); wh(W(309)-.05,.10); wh(W(309)+.1,.10); thud(W(309)+.1,.22); E(K.buzz(),W(309)+.1,.06); [E(tick_(3000),W(312)+.1+i*.1,.09) for i in range(6)]; ding(W(316),.10)
E(freezeb() if 'freezeb' in globals() else blip(500),S(29)+.15,.08); [E(blip(500+90*(i%4)),S(29)+.3+i*.14,.035) for i in range(9)]; pop(W(326),.11); thud(W(328)-.05,.26); [wh(W(330)+.1+i*.5,.07,.3,(-1)**i*.4) for i in range(3)]; pop(W(330),.08)
[E(K.pop(420+i*45,900),S(30)+.2+i*.05,.05,-.3+i*.05) for i in range(12)]; thud(W(339)-.05,.22); chime(W(339)+.05,.05); pop(S(31)+.05,.08,-.4); thud(W(345)-.05,.20); pop(W(351),.09,.4); thud(W(353)-.05,.24); E(K.boing(),W(353)+.1,.05)
steps(S(32)+.05,S(33),.17,.11); E(K.pop(300,1300),W(366),.13); pop(W(364),.10,.3); E(rise(.5),W(366)-.1,.05)
wh(S(33)+.02,.12,.4); steps(S(33)+.02,S(33)+.3,.1,.12); thud(W(371)-.05,.42); pop(W(375),.10,-.3); pop(W(378),.11,-.3); pop(W(385),.10,-.3); ding(W(385)+.1,.05); pop(W(387),.12,-.3)
E(cric(S(37)-S(36)),S(36),.16); E(K.womp(),S(36)+.15,.08)
pop(S(37)+.05,.09); [E(coin(),W(400)+.05*i,.07,-.3+i*.12) for i in range(5)]; pop(W(404),.09,-.3); [E(K.tick(),W(409)+i*.09,.05,-.3) for i in range(9)]; thud(W(413)-.05,.18); pop(W(416),.10,.3); thud(W(419)-.05,.36); [E(coin(),W(419)+.04*i,.10,.3) for i in range(5)]
pop(S(38)+.05,.08); E(rise(.6),W(424)-.5,.06); thud(W(424)-.05,.22); chime(W(424)+.1,.06); E(cric(1.3),W(427)+.1,.12); pop(W(427)+.1,.09)
[E(K.pop(500+i*50,1000),S(39)+.05+i*.06,.05,-.4+i*.08) for i in range(10)]; pop(W(439),.10); thud(W(441)-.05,.22); ding(W(441)+.1,.09)
pop(W(449),.10); E(snore(),VEND+.2,.08,-.3); steps(VEND+.3,VEND+1.7,.24,.10); clk(VEND+.3,DUR-.2,.09,.24); pop(VEND+.5,.12); ding(VEND+.55,.06)
CUTT=json.load(open('work/cutt.json')); [(wh(t,.05,.16,(-1)**i*.35),pop(t+.03,.06,(-1)**i*.3)) for i,t in enumerate(CUTT)]
K.set_duration(DUR); fx=np.zeros((K.N,2)); [K.place(fx,s,t,g,p) for t,s,g,p in ev]
v,_=sf.read('work/vo.wav'); v=np.concatenate([v,np.zeros(max(0,int(DUR*SR)-len(v)))])[:int(DUR*SR)]; sf.write('work/vo_full.wav',v.astype(np.float32),SR); print(K.mixdown('work',np.zeros((K.N,2)),fx,'work/vo_full.wav',None),len(ev))
