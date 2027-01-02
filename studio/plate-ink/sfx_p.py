import sys,json,math; sys.path.insert(0,'../plane')
import numpy as np,soundfile as sf,audiokit as K
TL=json.load(open('work/tl.json')); A=lambda l:TL[l][1]; B=lambda l:TL[l][2]; VEND=max(v[2] for v in TL.values()); DUR=VEND+3.4; SR=48000; rng=np.random.default_rng(3); ev=[]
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

S=lambda l:0 if l=='1a' else A(l)-.07
chime=lambda t,g=.05,p=0.:[E(K.ding(k),t+i*.08,g,p) for i,k in enumerate((1046,1318,1568,2093))]; coins=lambda t,n=4,g=.05:[E(coin(),t+i*.09,g,rng.uniform(-.5,.5)) for i in range(n)]
def drop(t,g=.06): d=K.tt(.7); E(np.sin(2*np.pi*np.cumsum(620*np.exp(-d*2.2))/SR)*np.clip((.7-d)/.2,0,1)*.5,t,g)
L=list(TL); SOFTS=('2a','4a','5a')
for n,l in enumerate(L):
    if n and l!='5m': wh(S(l),.032,.22,(-1)**n*.3)
[E(K.whoosh(.6),S(l)-.05,.09) for l in SOFTS]
for l,o in dict(**{k:0 for k in 'c1 b1 1d 1e 2b b2 2g b3 3a 3c 3e c2 3g b7 m2 3o d1 c3 w1 c4 c4b g1 g1b b8 3u b9 b11 4c c5 c6 5b b13 m4 b14 w4 b15 c8 c9 b16 6h 7a b18 b18b 7e'.split()},**{'2c':.35,'2f':0,'4b':.7,'4j':0,'4k':0,'4l':0,'5j':1.15,'7h':.45,'5k':1.15,'1c':1.5,'1f':1.5,'2e':1.1,'3h':1.35,'6f':1.5,'7d':1.9}).items(): pop(S(l)+o+.03,.09,(-1)**len(l)*.2)
for l,o in {'1b':.95,'1c':1.1,'b1':0,'1g':0,'3e':.1,'b6':0,'3g':0,'3k':.2,'3m':.05,'3q':1.25,'3s':.85,'g1b':0,'5d':1.2,'5e':0,'6a':.95,'6b':.35,'6c':1.45,'6d':.75,'6i':.25,'7d':1.95,'7h':.45,'b18':0}.items(): thud(S(l)+o,.24)
coins(S('1c')+1.1,6); coins(S('3b'),5); coins(S('3d'),1); coins(S('3s'),8,.04); coins(S('6c')+1.35,8,.04); coins(S('6i'),7,.04); coins(S('4n'),5,.035); drop(S('1c')+1.5); drop(S('3s')+.9,.05); drop(S('6c')+1.6,.06); drop(S('6i')+.4,.05)
E(mach(1.5),S('1d'),.035); [E(blip(700+i*45),S('2c')+i*.05,.022,-.5+i*.05) for i in range(20)]; E(splash(),S('2d'),.06); [pop(S('2d')+a,.10,p) for a,p in((.02,-.4),(.7,0),(1.5,.4))]
E(crick(1.8),S('2e'),.025); E(air(1.9),S('2h'),.03); E(snip(),S('3j')+.3,.2); E(tear(.4),S('3j')+.35,.10)
[E(knock(),S('3l')+.05+i*.22,.10,.3) for i in range(7)]; [E(crunch(),S('3m')+x,.24) for x in(.02,.37,.72)]; E(K.boing(),S('3n')+.05,.05); [E(crunch(),S('3o')+x,.16) for x in(.1,.3,.5)]
[E(tick_(2400 if i%2 else 1900),S('3p')+i*.11,.05,(-1)**i*.3) for i in range(14)]; [E(tick_(2400 if i%2 else 1900),S('5i')+i*.13,.05,(-1)**i*.3) for i in range(16)]
for l in('3r','4e','7g'): E(K.bp(rng.standard_normal(int(.45*SR)),200,2200)*(.5+.5*np.sign(np.sin(2*np.pi*34*K.tt(.45)[:int(.45*SR)]))),S(l),.09); thud(S(l)+.42,.30)
for l in('3t','7b'): [E(snip(),S(l)+x,.07,p) for x,p in((.1,-.5),(.45,.4),(.8,-.1),(1.2,.5))]
chime(S('b10')+.9); chime(S('4b')+.75); chime(S('b12'),.04); chime(S('w4')+.5); chime(S('5k')+1.25); chime(S('4h'),.035); E(ring(1500,.8),S('4h')+.1,.03)
for l in('4d','5f','5g','7f'): steps(S(l),B(l)+.05,.085,.09,-.6,.6); E(crowd(1.1),S(l),.05)
E(crowd(1.3),S('5h'),.06); E(crowd(2.0),S('5l'),.07); [E(crunch(),S('5j')+i*.13,.09,rng.uniform(-.4,.4)) for i in range(8)]
E(crick(2.4),B('5l')+.15,.045); E(tick_(1500),B('5l')+1.1,.10); E(tick_(1300),B('5l')+1.9,.10)
[E(blip(900+k*220),S('4i')+.12*k,.04) for k in range(5)]; E(ring(900,.9),S('4i')+.75,.06); [E(tick_(2000),S('4m')+i*.07,.05) for i in range(18)]; ding(S('4m')+1.3)
cash(S('6g'),5); coins(S('6h'),3); E(crowd(1.4),S('7c'),.08); E(K.boing(),S('6e')+.05,.05); [E(blip(1200+i*200),S('b18b')+.1+i*.16,.05) for i in range(4)]
E(air(8.0),0,.014); E(rise(1.1),S('7h')+.9,.05); chime(VEND+.05,.06); pop(VEND+.02,.12)

K.set_duration(DUR); fx=np.zeros((K.N,2)); [K.place(fx,s,t,g,p) for t,s,g,p in ev]
v,_=sf.read('work/vo.wav'); v=np.concatenate([v,np.zeros(max(0,int(DUR*SR)-len(v)))])[:int(DUR*SR)]; sf.write('work/vo_full.wav',v.astype(np.float32),SR); print(K.mixdown('work',np.zeros((K.N,2)),fx,'work/vo_full.wav',None),len(ev))
