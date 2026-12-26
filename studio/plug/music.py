import sys; sys.path.insert(0,'/dev/shm/m/py')
import numpy as np,soundfile as sf,subprocess,random,tinysoundfont as T
from scipy import signal
SR=48000; D=46.36; bar=D/16; bt=bar/4; n=int(D*SR); R=random.Random(4)
s=T.Synth(gain=-6,samplerate=SR); f=s.sfload('gu.sf2')
for c,p in((0,4),(1,89),(2,32),(3,0)): s.program_select(c,f,0,p)
CH=[(41,[57,60,64,67]),(40,[55,59,62,67]),(38,[53,57,60,64]),(36,[52,55,59,62])]
E=[]
def note(t,d,c,k,v): E.append((t,1,c,k,v)); E.append((t+d,0,c,k,0))
for b in range(16):
    t=b*bar; bs,ch=CH[b%4]
    for i,k in enumerate(ch): note(t+i*.018,bar*.93,0,k,50+R.randint(-4,4)); note(t,bar*.99,1,k,46)
    for i,k in enumerate(ch[1:]): note(t+bt*2.5+i*.014,bt*1.3,0,k,38+R.randint(-4,4))
    note(t,bt*2.3,2,bs,62); note(t+bt*2.5,bt*1.3,2,bs+(7 if b%2 else 0),50)
    if b%2:
        for q,k in((1,ch[3]+12),(1.5,ch[2]+12),(3,ch[1]+12)): note(t+q*bt,bt*1.4,3,k,36+R.randint(-4,4))
E.sort(); out=[]; p=0
def gen(m):
    if m>0: out.append(np.frombuffer(s.generate(m),dtype=np.float32).reshape(-1,2).copy())
for t,on,c,k,v in E:
    q=min(n,int(t*SR)); gen(q-p); p=max(p,q); s.noteon(c,k,v) if on else s.noteoff(c,k)
gen(n-p); m=np.concatenate(out)[:n]; m=np.pad(m,((0,n-len(m)),(0,0)))
m=signal.sosfilt(signal.butter(2,[70,5200],'band',fs=SR,output='sos'),m,axis=0)
r=np.random.default_rng(2); L=int(1.6*SR); ir=r.normal(size=(L,2))*np.exp(-np.arange(L)/SR*4.2)[:,None]; ir=signal.sosfilt(signal.butter(1,3000,fs=SR,output='sos'),ir,axis=0); ir/=np.sqrt((ir**2).sum(0)); w=np.stack([signal.fftconvolve(m[:,i],ir[:,i])[:n] for i in(0,1)],1); m=m+.30*w
m/=np.sqrt((m**2).mean()); m[:int(.25*SR)]*=np.linspace(0,1,int(.25*SR))[:,None]; k=int(.5*SR); m[-k:]*=np.linspace(1,.15,k)[:,None]
vo,_=sf.read('/home/claude/tts/vo.wav',dtype='float32'); vo=np.pad(vo,(0,max(0,n-len(vo))))[:n]; mx,_=sf.read('/home/claude/plug/final.wav',dtype='float32'); mx=np.pad(mx,((0,max(0,n-len(mx))),(0,0)))[:n]
e=(signal.sosfiltfilt(signal.butter(1,8,fs=SR,output='sos'),np.abs(vo))>.012).astype(float); h=int(.12*SR); e=signal.fftconvolve(e,np.hanning(2*h)/np.hanning(2*h).sum(),'same').clip(0,1)
db=-25-8*e; sf.write('p.wav',mx+m*10**(db/20)[:,None],SR,subtype='FLOAT')
subprocess.run('ffmpeg -y -loglevel error -i p.wav -af alimiter=limit=.80:level=false:attack=3:release=60 -ar 48000 f.wav',shell=True)
