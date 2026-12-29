import sys,json,math; sys.path.insert(0,'../plane')
import numpy as np,soundfile as sf,audiokit as K
AL=json.load(open('work/align.json')); A=lambda i:AL[i][1]; SC={i:a for i,a,_ in json.load(open('work/sc.json'))}; VEND=169.35; DUR=VEND+3.; SR=48000; rng=np.random.default_rng(3); ev=[]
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

def sea(d): t=K.tt(d); return K.lp(rng.standard_normal(len(t)),420)*(.55+.45*np.sin(2*np.pi*.22*t))*np.clip(t/.3,0,1)*np.clip((d-t)/.3,0,1)
def deep(d): t=K.tt(d); return (K.lp(rng.standard_normal(len(t)),150)*1.6+.05*np.sin(2*np.pi*58*t))*np.clip(t/.3,0,1)*np.clip((d-t)/.3,0,1)
def bub(f=500): t=K.tt(.12); return np.sin(2*np.pi*np.cumsum(f*(1+5*t))/SR)*np.exp(-t*24)*np.minimum(1,t/.004)
def zap(d=.35): t=K.tt(d); return (K.hp(rng.standard_normal(len(t)),1800)*(rng.random(len(t))>.8)+.4*np.sign(np.sin(2*np.pi*110*t)))*np.exp(-t*9)*.7
def chn(d): t=K.tt(d); x=np.zeros(len(t)); r=ring(2100,.12); [x.__setitem__(slice(i,i+len(r)),x[i:i+len(r)]+r*rng.uniform(.4,1)) for i in range(0,len(t)-len(r)-1,int(SR*.075))]; return x*np.clip((d-t)/.1,0,1)
def slap(): t=K.tt(.16); return K.bp(rng.standard_normal(len(t)),700,5200)*np.exp(-t*42)*1.7
def shorn(): t=K.tt(1.1); return K.lp(sum(np.sin(2*np.pi*f*t)+.5*np.sin(4*np.pi*f*t) for f in(98,123,147)),700)*np.clip(t/.12,0,1)*np.clip((1.1-t)/.3,0,1)*.22
def roar(d): t=K.tt(d); return K.lp(rng.standard_normal(len(t)),240)*3*np.exp(-t*1.1)*np.minimum(1,t/.03)
def drag(d): t=K.tt(d); return K.bp(rng.standard_normal(len(t)),120,900)*(.5+.5*np.sin(2*np.pi*9*t))*np.clip(t/.1,0,1)*np.clip((d-t)/.2,0,1)
def bubs(a,n=6,g=.06): [E(bub(rng.uniform(330,900)),a+i*rng.uniform(.07,.16),g,rng.uniform(-.5,.5)) for i in range(n)]
def freeze(): t=K.tt(.5); return np.sign(np.sin(2*np.pi*(180-120*(t>.16))*t))*((t*26%1)<.55)*np.exp(-t*4)*.35
SOFT=(4,8,13,17,23,28,31,34,38,41); W=lambda i,o=0.:A(i)+o
[wh(S(k),.035,.25,(-1)**k*.3) for k in SC if k>0 and k not in SOFT]; [E(K.whoosh(.6),S(k)-.05,.09) for k in SOFT]
[E(sea(b-a),a,.040) for a,b in((0,S(1)),(S(10),S(13)),(S(23),S(24)),(S(26),S(27)),(S(31),S(36)),(S(37),S(38)),(S(39),S(40)),(S(46),DUR))]
[E(deep(b-a),a,.055) for a,b in((S(1),S(4)),(S(16),S(17)),(S(18),S(20)),(S(22),S(23)),(S(24),S(25)),(S(28),S(29)),(S(38),S(39)))]; [E(air(b-a),a,.016) for a,b in((S(4),S(8)),(S(41)+1.4,S(46)))]; [E(bird(),t,.03,p) for t,p in((.9,-.5),(S(10)+.5,.4),(S(31)+.7,-.4),(S(36)+.5,.4))]
wh(.05,.10,.5); pop(W(6),.10,.2); [E(blip(1500+200*i),W(6)+.12*i,.05,.4) for i in range(3)]
thud(W(8)-.05,.20); E(splash(),S(1)+.25,.22); bubs(S(1)+.3,12,.07); pop(W(9),.10)
pop(S(2)+.05,.08,-.3); wh(W(16),.10,.4); pop(W(16)+.2,.09,.3); ding(W(19),.06)
[E(K.tick(),W(26)-.5+i*.16,.10) for i in range(3)]; thud(W(26)-.05,.42); E(zap(.6),W(26)-.03,.20); E(zap(.3),W(26)+.55,.08); bubs(W(26)+.2,6)
pop(S(4)+.35,.09,-.4); [E(K.ding(k),W(37)+i*.09,.05) for i,k in enumerate((1046,1318,1568))]; pop(W(43)-.1,.10)
E(freeze(),W(48),.16); thud(W(48),.16); E(freeze(),W(48)+.45,.08)
[E(K.thump(),t,.10,.2) for t in np.arange(S(7)+.45,W(58)-.2,.224)]; wh(W(58)-.22,.12); E(slap(),W(58)-.05,.42); thud(W(58)-.04,.26); E(K.boing(),W(58)+.05,.06); E(K.womp(),W(60)+.05,.08)
steps(S(8)+.1,S(9),.24,.10); steps(S(9),W(79)-.1,.18,.10); [pop(W(k)-.05,.09) for k in(73,77)]; thud(W(79),.15); E(splash(),W(79)+.1,.12)
[E(K.pop(500+i*60,900),S(10)+.25+i*.09,.05,.3) for i in range(7)]; pop(W(86),.11,.3); ding(W(86)+.1,.05)
[E(K.tick(),W(92)-.35+i*.035,.06,-.4+i*.045) for i in range(18)]; [E(K.pop(600+i*40,1000),W(98)+i*.045,.05,-.4+i*.05) for i in range(13)]; ding(W(98)+.6,.09)
[E(crunch(),S(12)+.5+i*.42,.09,(-1)**i*.4) for i in range(5)]; [E(blip(900+150*(i%3)),W(110)+.1+i*.42,.045,(-1)**i*.4) for i in range(7)]; pop(W(110)-.1,.09)
[E(blip(1700),S(13)+.3+i*.9,.04,.2) for i in range(4)]; E(K.womp(),W(128),.07)
E(rise(.8),W(136),.09); thud(W(136)+.75,.24); ding(W(136)+.8,.09); [E(blip(1100+90*i),W(141)+i*.12,.03,-.4+i*.1) for i in range(9)]
[E(K.pop(700+i*30,1200),S(15)+.1+i*.04,.04,-.4+i*.04) for i in range(19)]; E(rise(1.2),W(157)-.1,.08); [E(K.ding(k),W(157)+i*.16,.04) for i,k in enumerate((1046,1318,1568,2093))]
pop(W(161)-.05,.09,-.5); E(rise(1.),W(161)+.2,.07); pop(W(164)+.35,.10,.5); ding(W(164)+.4,.07)
wh(S(17)+.1,.06); E(K.thump(),S(17)+.5,.12); pop(S(17)+.55,.07); wh(W(172)-.1,.10,.6); E(splash(),W(172)+.45,.55); thud(W(172)+.45,.16); bubs(W(172)+.7,12,.09)
E(zap(.3),S(18)+.8,.06); bubs(S(18)+.4,7); thud(W(180)-.1,.36); E(growl(.9),W(180),.13,.3)
bubs(W(185),6,.05); pop(W(185),.10,-.3); [E(bub(300),W(189)+.1+i*.2,.10,.4) for i in range(3)]
[ (E(paper(),t,.18,p),E(K.thump(),t,.14,p)) for t,p in((S(20)+.1,-.4),(W(197)-.1,0),(W(197)+.05,.4))]
pop(S(21)+.35,.09,.3); thud(W(214)-.05,.22); [E(K.ding(k),W(214)+.35+i*.08,.05,-.3) for i,k in enumerate((1318,1568,2093))]
[pop(S(22)+.1+i*.15,.09,-.4+i*.4) for i in range(3)]; E(K.riser(1.),W(224)-1.1,.06)
E(shorn(),W(229)-.1,.34,.3); E(chn(1.4),W(229)+.1,.10,.2); E(drag(max(.5,S(24)-W(234))),W(234),.13,.1); E(chn(max(.5,S(24)-W(234))),W(234),.06)
thud(S(24)+.10,.50); E(ring(420,.8),S(24)+.1,.16)
[(E(zap(.12),W(247)-.05+i*.07,.06,-.4+(i%5)*.2),E(K.pop(500,250),W(247)-.05+i*.07,.05)) for i in range(7)]; thud(W(247)+.5,.20); pop(W(250),.09,-.3); E(splash(),W(250)+.05,.07); thud(W(254)-.05,.18); E(ring(900,.4),W(254),.07,.3)
E(shorn(),S(26)+.1,.18,.3); thud(W(269)-.05,.34); E(zap(.5),W(269),.13); pop(W(271),.10,-.3)
[E(K.tick(),S(27)+.3+i*.32,.05,.3) for i in range(5)]; E(K.womp(),S(27)+.3,.06); bubs(S(28)+.3,5,.05); pop(S(28)+.1,.09,.3); pop(W(288),.11,.3)
thud(W(297)-.05,.26); E(zap(.3),W(297),.10); E(rise(.9),W(301),.08); [E(blip(1100+100*(i%5)),W(301)+.1+i*.16,.035,-.4+(i%8)*.1) for i in range(14)]; ding(W(301)+.9,.06)
pop(S(30)+.3,.09,-.3); thud(W(314)-.05,.24); E(K.buzz(),W(314),.07)
pop(S(31)+.1,.09); pop(W(325),.09); E(drag(max(.4,W(336)-S(32))),S(32),.05); thud(W(336)-.05,.55); E(roar(3.),W(336)-.05,.42); thud(W(339)-.03,.26); E(zap(.5),W(339),.13)
[E(K.tick(),S(33)+.05+i*.05,.07) for i in range(20)]; ding(S(33)+1.05,.08); thud(W(348)-.05,.24)
E(shorn(),W(354)-.2,.26,.3); pop(S(34)+.1,.08); E(chn(1.5),W(362),.08,.3); E(bub(420),W(366)+.3,.14,-.2); bubs(W(366)+.2,4); thud(W(370),.20); E(rise(.8),W(370)+.1,.08)
E(slap(),W(375),.12); wh(W(376)-.05,.10); thud(W(376)+.22,.22); E(zap(.25),W(376)+.28,.08); E(splash(),W(378)+.45,.32)
pop(S(37)+.4,.07); thud(W(389)-.05,.30); E(K.womp(),W(389)+.1,.06); E(shorn(),W(394)+.2,.20,.3)
pop(S(38)+.1,.10); pop(S(39)+.1,.08); [E(blip(1500),S(39)+.4+i*.5,.04) for i in range(3)]; thud(W(411)-.05,.18); thud(W(413)-.05,.18); E(drag(1.6),W(415),.05)
pop(S(40)+.4,.09); E(rise(.7),W(427)-.05,.08); ding(W(427)+.5,.08)
thud(S(41)+.05,.20); [E(K.ding(k),S(41)+.1+i*.08,.06) for i,k in enumerate((1046,1318,1568,2093))]; steps(W(433),W(439)-.1,.16,.12); [E(bub(300),W(433)+.1+i*.32,.06) for i in range(5)]; [E(blip(1300+300*(i%2)),W(439)+i*.13,.08) for i in range(4)]
pop(W(444),.09); pop(W(446),.10); [E(bub(700),S(43)+.2+i*.45,.05) for i in range(4)]; wh(W(457)-.15,.09); E(splash(),W(457)+.45,.10,.2); E(K.pop(300,120),W(457)+.45,.14,.2); pop(W(458)+.25,.10,.3)
[E(K.tick(),S(44)+.2+i*.3,.05,.4) for i in range(6)]; pop(W(470),.08,.3); thud(W(475)-.05,.20); ding(W(475)+.2,.09)
wh(S(45)+.2,.07); E(K.buzz(),W(484)-.05,.06); [E(blip(1200+200*i),W(484)+.35+i*.07,.05,.3) for i in range(5)]
E(shorn(),S(46)+.1,.20,.2); E(chn(.95),W(493)-.05,.16); thud(W(493)+.85,.50); E(zap(.6),W(493)+.87,.18); E(K.womp(),W(493)+1.2,.08); pop(VEND+.6,.11); ding(VEND+.65,.06)
K.set_duration(DUR); fx=np.zeros((K.N,2)); [K.place(fx,s,t,g,p) for t,s,g,p in ev]
v,_=sf.read('work/vo.wav'); v=np.concatenate([v,np.zeros(max(0,int(DUR*SR)-len(v)))])[:int(DUR*SR)]; sf.write('work/vo_full.wav',v.astype(np.float32),SR); print(K.mixdown('work',np.zeros((K.N,2)),fx,'work/vo_full.wav',None),len(ev))
