"""voice + metal/impact effects made in code. No music."""
import numpy as np, audiokit as A, reel_e as R, math
A.set_duration(R.DUR); fx=np.zeros((A.N,2)); w=R.w; rng=np.random.default_rng(2); P=lambda s,t,g,pan=0:A.place(fx,s,max(0,t),g,pan)
def clink(f=2100,d=.16,g=1):
    t=A.tt(d); return g*sum(a*np.sin(2*np.pi*f*r*t+p)*np.exp(-t*k) for r,a,p,k in((1,.5,0,38),(1.51,.4,1,46),(2.27,.3,2,60),(3.13,.2,.5,80)))*np.minimum(1,t/.001)
def rattle(t0,n,dt,g):
    for i in range(n): P(clink(rng.uniform(1500,2900),.12),t0+i*dt+rng.uniform(0,.02),g*rng.uniform(.5,1),rng.uniform(-.4,.4))
def slam(t,g=.16): P(A.thump(),t,g); P(A.boom(1.0,62,28),t,g*.7); P(clink(700,.35),t,g*.35)
for t in R.CUT[1:]: P(A.whoosh(.34),t-.14,.06)
for base in (0,50/30):                                           # phone tugs on the chain
    P(A.thump(),base+.26,.05); P(A.thump(),base+.60,.07); rattle(base+.10,6,.07,.030); rattle(base+.66,8,.055,.022); slam(base+37/30,.13); rattle(base+1.27,5,.05,.04)
a=w(14)-.1; b=w(19)+.45-w(14)
for i in range(12): P(clink(1500+i*70,.15),a+b*(i*2+1.2)/24,.050,-.3+.05*i); P(A.pop(600+i*30,300),a+b*(i*2+1.2)/24,.028)
P(A.pop(800,400),w(11)-.1,.07); slam(w(20)-.05,.16); P(A.pop(800,400),w(21)-.1,.06)
o=w(28)-.05; P(clink(520,.5),o,.10); P(A.whoosh(.7),o+.02,.10); rattle(o+.05,7,.09,.02); slam(o+.72,.08); P(A.pop(800,400),w(30)-.1,.08); P(A.pop(700,350),w(32)-.1,.06)
P(A.whoosh(.5),w(39)-.15,.09); P(A.ding(),w(39)+.35,.05); cz=w(43)-.05; P(A.whoosh(.55),cz+.1,.08); slam(cz+.72,.12); ro=w(51)-.05; P(clink(520,.5),ro,.09); P(A.whoosh(.5),ro,.09)
P(A.pop(800,400),w(55)-.1,.07); P(A.thump(),w(59)-.1,.13); P(A.buzz(),w(59)-.05,.03); P(A.pop(800,400),w(64)-.1,.07); P(A.thump(),w(70)-.12,.13); P(A.buzz(),w(70)-.07,.03)
slam(R.CUT[3]+.22,.16); slam(w(74)+.09,.15); P(A.pop(800,400),w(76)-.1,.06); slam(w(77)-.18,.14); P(A.ding(),w(77)-.1,.05)
c=w(91)-.1; rattle(R.CUT[4],2,.1,.012); P(A.whoosh(.10),c-.03,.08); P(clink(3000,.08),c,.04); P(A.whoosh(.5),c+.04,.05); slam(c+.75,.07)
for t in (R.CUT[5]+.1,w(102)-.15): P(A.whoosh(.35),t,.07); P(A.pop(500,250),t+.35,.05)
P(A.pop(800,400),w(99)-.1,.06); P(A.ding(),w(106)-.1,.05)
f=R.CUT[6]; rattle(f,5,.05,.03); slam(f+8/30,.15); P(clink(2600,.5),f+8/30,.12); P(A.whoosh(.5),f+.30,.08); rattle(f+.55,6,.07,.035); P(A.thump(),f+23/30,.10)
t=f+34/30
while t<R.DUR-.2: P(A.thump(),t,.05); t+=11/24
P(A.pop(800,400),w(113)-.1,.06); P(A.ding(),w(117)-.05,.05)
print(A.mixdown('work',np.zeros((A.N,2)),fx,'work/vo1.wav',None))
