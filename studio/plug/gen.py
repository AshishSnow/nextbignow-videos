import ptts,json,os,sys,numpy as np,soundfile as sf,re,parselmouth
from utm import score
from faster_whisper import WhisperModel as W
t=ptts.TTS("hf://gradium/phonon-31m-en",lang="en",quant="q8"); w=W('small.en',device='cpu',compute_type='int8'); sr=t.sample_rate
from scipy import signal
rd=lambda f:signal.resample_poly(sf.read(f,dtype='float32')[0],16000,sr).astype('float32')
S=json.load(open('sent.json')); os.makedirs('g',exist_ok=True); norm=lambda s:re.sub('[^a-z0-9 ]','',s.lower().replace('a.i.','ai').replace('-',' ')).split(); out=[]
NUM={'one':'1','twelve':'12','three hundred':'300'}
for i,s in enumerate(S):
    best=[]
    for k in range(10):
        a=t.synth(s,voice=sys.argv[1],temperature=[.3,.5,.65,.75][k%4],seed=1000*k+i); a=np.asarray(a); f=f'g/{i}_{k}.wav'; sf.write(f,a,sr); u=score(f) if len(a)>sr*.8 else 4
        p=parselmouth.Sound(f).to_pitch(.01,70,350).selected_array['frequency']; p=p[p>0]; r=12*np.log2(np.percentile(p,95)/np.percentile(p,5)); best.append((u+.012*min(r,16),u,r,len(a)/sr,k))
    best.sort(reverse=True); pick=None
    for b in best[:5]:
        tx=' '.join(x.text for x in w.transcribe(rd(f'g/{i}_{b[4]}.wav'),language='en')[0]); ok=len(set(norm(s))^set(norm(tx))); 
        if pick is None or ok<pick[1]-1: pick=(b,ok,tx)
    print(i,'k',pick[0][4],'u%.2f r%.1f d%.2f'%pick[0][1:4],'|',pick[2].strip(),flush=True); out.append(pick[0][4])
json.dump(out,open('pick.json','w'))
