import json,numpy as np,soundfile as sf
from scipy import signal
from pedalboard import Pedalboard as PB,HighpassFilter as HP,PeakFilter as PF,HighShelfFilter as HS,Compressor as C,LowShelfFilter as LS
from faster_whisper import WhisperModel as W
P=json.load(open('pick.json')); G=[.30,.16,.42,.16,.12,.40,.18,.40,.40,.22,.38,.22,.42,.26,.40,1.3]
out=[np.zeros(int(.12*48000))]; T=[]; t=.12
for i,k in enumerate(P):
    a,sr=sf.read(f'g/{i}_{k}.wav',dtype='float32'); e=np.convolve(np.abs(a),np.ones(240)/240,'same'); on=np.where(e>.012*e.max()+.0008)[0]; a=a[max(0,on[0]-480):on[-1]+1400]; n=200; a[:n]*=np.linspace(0,1,n); a[-900:]*=np.linspace(1,0,900)
    a/=np.sqrt(np.mean(a[np.abs(a)>.02]**2))/.12; a=signal.resample_poly(a,48000,sr); T.append([round(t,3),round(t+len(a)/48000,3)]); out+=[a,np.zeros(int(G[i]*48000))]; t+=len(a)/48000+G[i]
y=np.concatenate(out).astype('float32')
y=PB([HP(75),LS(160,1.5,.7),PF(320,-1.5,1),PF(3200,2.0,.8),HS(9000,2.5,.7),C(-20,2,6,90)])(y,48000); y*=.89/np.abs(y).max(); sf.write('vo.wav',y,48000)
w=W('small.en',device='cpu',compute_type='int8'); x=signal.resample_poly(y,1,3).astype('float32'); ws=[]
for i,(a,b) in enumerate(T):
    seg=x[int(max(0,a-.1)*16000):int((b+.1)*16000)]
    for s in w.transcribe(seg,language='en',word_timestamps=True)[0]: ws+=[(i,q.word.strip(),round(max(0,a-.1)+q.start,2),round(max(0,a-.1)+q.end,2)) for q in s.words]
json.dump(dict(T=T,W=ws,dur=t),open('align.json','w')); print(round(t,2),T); print(ws)
