"""voice + gold/coin/metal effects made in code. No music."""
import numpy as np, audiokit as A, reel_r as R, math
A.set_duration(R.DUR); fx=np.zeros((A.N,2)); w=R.w; C=R.CUT; rng=np.random.default_rng(2); P=lambda s,t,g,pan=0:A.place(fx,s,max(0,t),g,pan)
def ring(f=1900,d=.5,g=1): t=A.tt(d); return g*sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t*k) for r,a,k in((1,.5,9),(1.5,.35,13),(2.4,.25,20),(3.7,.12,32)))*np.minimum(1,t/.001)
def plop(d=.16): t=A.tt(d); return np.sin(2*np.pi*(260*t+900*t*t))*np.exp(-t*24)*np.minimum(1,t/.004)
pop=lambda t,g=.07:P(A.pop(800,400),t,g); thud=lambda t,g=.12:(P(A.thump(),t,g),P(A.boom(1.0,62,28),t,g*.55))
for t in C[1:]: P(A.whoosh(.34),t-.14,.06)
P(ring(1700,.9),.02,.05); thud(.03,.12); b=w(17)-.15; P(A.whoosh(.3),b,.09); thud(b+.32,.10); P(A.ding(),b+.34,.05)
pop(w(24)-.1); o=w(31)-.05; P(ring(1200,.8),o,.10); P(ring(2300,.6),o+.05,.06,.3); thud(o,.12); P(A.whoosh(.4),o,.08)
pop(w(33)-.1); P(ring(2100,.4),w(39)-.05,.05,.3); pop(w(42)-.1,.05); P(ring(2600,.4),w(48)-.05,.05,.3)
b=w(51)-.05; P(A.whoosh(.4),b+.25,.08); P(ring(1200,.7),b+.72,.09); thud(b+.72,.10); thud(w(56)-.12,.10)
a=C[2]+.10; thud(a+.3,.12); P(ring(1500,.9),a+.3,.09,-.3)
for i,t in enumerate((.62,.95,1.25)): P(ring(1100+i*90,.3),a+t,.025,(-1)**i*.3)
for k,z in((65,67),(68,70)): P(A.whoosh(.25),w(k)-.3,.05); thud(w(k)+.0,.10); P(A.thump(),w(z)-.08,.13); P(A.buzz(),w(z)-.04,.03)
t=C[3]+(20-4+17)/24-20/24
while t<C[4]-.1: P(plop(),t,.07); t+=20/24
pop(w(78)-.1,.08); a=w(91)-.25
for i,t in enumerate((8/30,17/30)): P(ring(1800+300*i,.6),a+t,.11,.3); P(A.thump(),a+t,.09)
P(A.ding(),a+.66,.06); pop(w(96)-.15)
for k,d in((107,.40),(111,.35)): P(A.whoosh(.28),w(k)-d,.06); thud(w(k)-d+.3,.12)
pop(w(104)-.1); pop(w(120)-.1); P(ring(2200,.5),w(120),.05,.3); P(A.ding(),w(124)-.05,.05)
print(A.mixdown('work',np.zeros((A.N,2)),fx,'work/vo1.wav',None))
