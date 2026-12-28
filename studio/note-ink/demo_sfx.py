import sys; sys.path.insert(0,'../plane')
import numpy as np,soundfile as sf,audiokit as K
SR=48000; b=np.zeros((int(15.4*SR),2)); rng=np.random.default_rng(1)
def E(s,t,g,p=0.):
    i=int(t*SR); s=np.asarray(s); s=s if s.ndim==2 else np.stack([s*(1-max(0,p)),s*(1+min(0,p))],1); n=min(len(s),len(b)-i); b[i:i+n]+=s[:n]*g
def cash(t,g=.10):
    for k in range(5): m=K.tt(.05); E(K.hp(rng.standard_normal(len(m)),2500)*np.exp(-m*90),t+k*.05,g)
for t in(3.6,7.6,11.4): E(K.whoosh(.35),t-.08,.22)
for t in(.38,.62): E(K.buzz(),t,.12)
E(K.ding(),.5,.35); E(K.boing(),.95,.14); E(K.ding(2093),1.72,.35); cash(1.8); cash(2.5,.07)
for t in(4.6,5.35,6.1): E(K.pop(),t-.03,.28,-.3); E(K.tick(),t,.3,.3); E(K.thump(),t+.1,.35,.3)
E(K.boom(1.2),6.2,.35); E(K.whoosh(.3),8.8,.2); E(K.thump(),9.05,.6); cash(9.0,.16); cash(9.25,.12); E(K.whoosh(.7),9.6,.3,.4); E(K.boing(),9.75,.16,-.4)
for k in range(8): E(K.tick(),9.55+k*.11,.14,.5)
for k in range(14): E(K.tick(3200-80*k),12.45+k*.15,.13,.3)
E(K.fall_whistle(1.6),12.5,.09,.2); E(K.pop(),13.1,.28,-.3); E(K.womp(),14.0,.28)
b/=max(1e-9,abs(b).max())/.7; sf.write('demo.wav',b,SR)
