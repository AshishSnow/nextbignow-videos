import sys,json,math; sys.path.insert(0,'../plane')
import numpy as np,soundfile as sf,audiokit as K
AL=json.load(open('work/align.json')); A=lambda i:AL[i][1]; SC={i:a for i,a,_ in json.load(open('work/sc.json'))}; VEND=169.16; DUR=VEND+3.; SR=48000; rng=np.random.default_rng(3); ev=[]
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
# cuts
[wh(S(k),.035,.25,(-1)**k*.3) for k in SC if k>0 and k not in(3,5,6,20,28,31,35,40,44)]; [E(K.whoosh(.6),S(k)-.05,.09) for k in(3,5,6,20,28,31,35,40,44)]
# ambience
E(air(2.9),0,.02); [E(air(b-a),a,.022) for a,b in((S(3),S(5)),(S(6),S(7)),(S(8),S(14)),(S(16),S(20)),(S(22),S(26)))]; [E(crick(b-a),a,.010,-.3) for a,b in((S(5),S(6)),(S(20),S(21)),(S(26),S(28)),(S(31),S(35)),(S(35),S(39)))]; [E(fire(b-a),a,.035,.3) for a,b in((S(42),S(43)),(A(424),S(44)),(A(461),DUR))]
[E(bird(),t,.035,p) for t,p in((S(3)+.3,-.5),(S(3)+1.9,.5),(S(8)+.4,.4),(S(6)+.5,-.5),(S(40)+.3,-.4),(S(40)+1.5,.4),(S(40)+2.4,-.5),(S(41)+1.,.5),(S(44)+.4,.5),(S(46)+.2,-.4))]
# 0-5
cash(.05,8,.05); [E(paper(),.3+i*.21,.03,(-1)**i*.5) for i in range(10)]; [thud(.35+i*.6,.05) for i in range(4)]; E(mach(S(3)-S(1)),S(1),.05); thud(S(1),.16); [E(paper(),S(1)+.1+i*.09,.04,(-1)**i*.4) for i in range(22)]; wh(S(2)+.35,.08); pop(S(2)+1.05,.12); ding(S(2)+1.1,.08); pop(S(2)+1.35)
[(E(K.ding(1568+120*i),S(3)+.10+i*.21,.045,-.6+i*.17)) for i in range(8)]; E(K.buzz(),S(4)+.35,.05,.2); ding(S(4)+.4,.08); E(K.boing(),S(4)+.92,.05); E(K.ding(2093),S(4)+1.5,.07); cash(S(4)+1.7,10,.04); [thud(S(4)+1.95+i*.39,.10) for i in range(3)]
E(growl(),S(5)+1.0,.16,.2); E(growl(.5),S(5)+1.65,.12,.2)
E(air(1.6,1800),S(6)+.1,.02,.4); wh(S(6)+1.2,.05); E(K.pop(1400,700),S(6)+2.0,.10,.1); pop(S(6)+2.0,.07,.4)
[E(snore(),S(7)+t,.10,-.3) for t in(.05,)]; E(alarm(),S(7)+.9,.045,.4); E(moo(),S(7)+2.05,.13,.4)
steps(S(8)+.1,S(9)-.1,.29); [pop(S(9)+.55+i*.10,.06,-.4+.09*i) for i in range(10)]; ding(S(9)+1.55,.08); wh(S(10)+.2,.05,.9); thud(S(10)+.75,.16)
[(thud(t,.13),pop(t+.05,.10)) for t in(S(11),A(88),A(90))]; flip(S(12)+.55); E(K.womp(),S(13)+1.2,.10)
[E(paper(),S(14)+.3+i*.05,.05,-.4) for i in range(22)]; pop(S(14)+.9); pop(A(112)-.05,.08,.4); thud(A(112)+.5,.12)
wh(A(119)-.15,.08); E(coin(),A(119)+.15,.09); wh(A(121)-.1,.05,.3,-.3); E(coin(),A(121)+.3,.05); wh(A(123)-.05,.05,.3,.3); pop(A(123)+.35,.07,.3)
E(crunch(),S(16)+.56,.15); E(K.thump(),S(16)+.56,.22); E(coin(),S(16)+.58,.08); E(K.womp(),S(16)+1.1,.07)
ding(S(17)+1.3,.10); E(K.ding(2093),S(17)+1.38,.06); [pop(A(140)-.1+i*.26,.10,.3) for i in range(3)]
E(wheel(S(19)-S(18)),S(18),.10,-.2); steps(S(18)+.1,S(19)-.1,.25,.05); steps(S(19)+.05,S(19)+1.1,.27,.05,.1,.5); [E(K.tick(),S(19)+1.05+i*.12,.04,-.5) for i in range(6)]; cash(A(159)-.1,9,.05,-.2); E(K.boing(),A(159)+.45,.05); thud(A(164),.22)
E(wheel(4.),S(20)+.2,.13,0); steps(S(20)+.2,S(20)+4.,.19,.05,-.5,.6); [E(K.tick(),S(21)+.2+i*.10,.05) for i in range(11)]; thud(S(21)+1.25,.20); ding(S(21)+1.3,.06); wh(A(189)-.05,.07); pop(A(189)+.6,.06,.3)
pop(A(201)-.05,.12); thud(A(201),.10); wh(S(23)+.1,.10); [E(K.tick(),A(211)-.1+i*.071,.06,-.5+i*.07) for i in range(14)]; thud(A(214),.24); E(K.ding(2093),A(214)+.1,.07)
wh(S(24)+.7,.05); wh(A(228)-.35,.08); [E(coin(),A(228)+.30+i*.28+.28,.10,-.2+.2*i) for i in range(3)]; pop(A(232),.10,.4); pop(S(25)+.1); E(K.womp(),A(238)-.05,.09); pop(A(238)-.1,.09,.4)
pop(A(247),.10,.2); E(K.boom(1.6,70,30),S(27)+.2,.12); E(K.riser(1.6),S(27)+.3,.05)
[E(K.tick(),S(28)+i*.25,.05,-.3) for i in range(17)]; [(thud(t,.18),ding(t+.05,.07)) for t in(A(259)+15/13,A(259)+30/13)]; ding(S(29)+.9,.06); E(K.whoosh(.7),A(273),.07); thud(A(277)-.1,.16); [(thud(S(30)+.35+(i+1)*(A(285)-A(279)-.35)/7,.07+.02*i),E(K.ding(900+150*i),S(30)+.35+(i+1)*(A(285)-A(279)-.35)/7,.04)) for i in range(7)]; thud(A(285),.24)
steps(S(31)+.1,S(32)-.05,.19,.085,-.4,0); wh(S(32)+.05,.10,.35,-.4); cash(S(32)+.2); E(K.ding(2093),S(32)+.5,.06); [E(K.tick(),S(33)+.05+i*.13,.05) for i in range(5)]; flip(A(304)-.12)
E(K.womp(),S(34)+.7,.12); [(E(K.thump(),S(34)+1.75+i*.1,.10-.005*i,-.4+.08*i),E(paper(),S(34)+1.5+i*.1,.05,-.4)) for i in range(9)]
wh(S(35)+.3,.06,.5,.3); E(K.click(),S(35)+.5,.08,.3); E(K.click(),S(37)+.15,.14,-.4); pop(A(343),.06); E(K.fall_whistle(1.6),A(346)+.3,.035); [E(K.tick(3200-80*k),A(346)+.3+k*.15,.035,.2) for k in range(17)]; pop(A(351),.10,.4)
E(K.whoosh(.8),S(38)+.05,.12,.4); E(K.boom(1.4,60,30),A(363),.16); pop(A(363),.10); E(K.click(),A(364),.12,-.4); wh(A(364)+.3,.05,.8); E(K.ding(2400),S(38)+3.1,.05)
E(mach(A(376)-S(39)),S(39),.03); [E(paper(),S(39)+.6+i*.32,.07,-.3) for i in range(7)]; E(paper(.25)*1.2,A(376)+.35,.14); ding(A(378),.09); [pop(A(380)+.35+i*.12,.08,-.3) for i in range(3)]; pop(A(383),.08,.3)
steps(S(40)+.1,S(40)+2.4,.3,.05); pop(A(398),.06,.3); E(K.buzz(),A(398)+.45,.05,.3); pop(A(404),.11,.2); wh(A(404)+.9,.05)
[E(K.thump(),S(42)+.1+i*.35,.10,(-1)**i*.3) for i in range(9)]; n0=S(42)+.3; [pop(n0+i*(A(415)-A(408)+.2)/20,.045,-.4+.04*i) for i in range(20)]; ding(A(415)+.1,.09); flip(A(419)-.1+.55); [E(crunch(),A(424)+t,.13) for t in(.40,.85,1.3)]
[E(K.pop(700+30*i,400),S(44)+.3+i*.13,.05,-.4+.04*i) for i in range(18)]; E(rise(.8),A(436)-.25,.12); ding(A(438),.09); pop(S(45)+1.0,.08,.4); pop(A(455)-.05,.13,-.4); pop(A(457)-.05,.13,.4)
steps(S(46)+.1,A(461)-.1,.28,.05); cash(A(461),4); E(K.buzz(),A(466),.05,-.3); pop(A(468)+.1,.08,.4); E(crunch(),A(468)+1.2,.12); ding(A(472),.11); E(K.ding(2093),A(472)+.12,.08); pop(VEND+.5,.10,-.3)
K.set_duration(DUR); fx=np.zeros((K.N,2)); [K.place(fx,s,t,g,p) for t,s,g,p in ev]
v,_=sf.read('work/vo.wav'); v=np.concatenate([v,np.zeros(max(0,int(DUR*SR)-len(v)))])[:int(DUR*SR)]; sf.write('work/vo_full.wav',v.astype(np.float32),SR); print(K.mixdown('work',np.zeros((K.N,2)),fx,'work/vo_full.wav',None),len(ev))
