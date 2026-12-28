import sys; sys.path.insert(0,'../plane')
import numpy as np,soundfile as sf,audiokit as K,math
SR=48000; D=15.6; b=np.zeros((int(D*SR)+SR,2)); rng=np.random.default_rng(3)
def E(s,t,g,p=0.):
    i=int(t*SR); s=np.asarray(s); s=s if s.ndim==2 else np.stack([s*(1-max(0,p)),s*(1+min(0,p))],1); n=min(len(s),len(b)-i); b[i:i+n]+=s[:n]*g
def paper_(d=.09): m=K.tt(d); return K.hp(rng.standard_normal(len(m)),2500)*np.exp(-m*45)
# night: soft crickets, far air
t=K.tt(D); cr=np.sin(2*np.pi*4300*t)*(np.sin(2*np.pi*28*t)>0)*np.clip(np.sin(2*np.pi*.9*t)*3,0,1); air=K.lp(rng.standard_normal(len(t)),260); env=np.clip(t/.5,0,1)*np.clip((D-t)/.5,0,1); E(K.lp(cr,6000)*env,0,.012,-.4); E(air*env,0,.05)
for k in range(17): x=.1+k*.217; E(K.thump()*.6+0,x,.16+.012*k*.6,-.5+k*.05); E(paper_(),x+.05,.05,-.4+k*.05)
E(K.whoosh(.4),3.62,.22,-.4); E(K.boing(),3.85,.06,-.4); [E(paper_(),4.0+i*.09,.10) for i in range(4)]; E(K.ding(2093),4.45,.22)
E(K.whoosh(.25),7.05,.12); [E(K.tick(),7.75+i*.13,.10) for i in range(4)]; E(K.whoosh(.32),8.2,.35); E(K.thump(),8.58,.9); E(K.boom(1.2),8.58,.40); E(K.ding(1568),8.72,.32)
E(K.womp(),11.75,.24); [E(K.thump(),12.75+i*.12,.34-.02*i,-.4+.08*i) for i in range(9)]; [E(paper_(),12.5+i*.11,.14,-.4+.08*i) for i in range(9)]
E(K.whoosh(1.2)*.6,13.1,.10,.3)
b=b[:int(D*SR)]; b/=abs(b).max()/.7; sf.write('act.wav',b,SR)
