import json,re,subprocess,numpy as np,soundfile as sf
subprocess.run('ffmpeg -v error -y -i work/voice.mp3 -ac 1 -ar 48000 work/raw.wav',shell=True); v,sr=sf.read('work/raw.wav')
h=480; r=np.array([np.sqrt((v[i:i+h]**2).mean()) for i in range(0,len(v)-h,h)]); th=max(r.max()*.012,1e-4); q=r<th; out=[];i=0;last=0;P=[]
while i<len(q):
    if q[i]:
        j=i
        while j<len(q) and q[j]: j+=1
        d=(j-i)*.01; P.append(d)
        lim=.62
        if d>lim: a=i*h+int(lim/2*sr); b=j*h-int(lim/2*sr); out.append(v[last:a]); last=b
        i=j
    else: i+=1
out.append(v[last:]); w=np.concatenate(out); w=np.concatenate([np.zeros(int(.12*sr)),w[np.argmax(np.abs(w)>.01)-int(.03*sr):]]); sf.write('work/vo.wav',w,sr); print(len(v)/sr,len(w)/sr,'pauses>.62',sum(d>.62 for d in P),max(P))
from faster_whisper import WhisperModel
from scipy.signal import resample_poly
a=resample_poly(w,1,3).astype(np.float32); m=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=2)
A=[]
for s0 in range(0,int(len(a)/16000),25):
    x=a[s0*16000:(s0+29)*16000]; segs,_=m.transcribe(x,language='hi',word_timestamps=True,beam_size=4,condition_on_previous_text=False)
    for s in segs:
        for k in s.words:
            if k.start<27.2: A.append([k.word.strip(),round(k.start+s0,3),round(k.end+s0,3)])
json.dump(A,open('work/whisper.json','w'),ensure_ascii=False)
s=open('Note-Script-v4.md',encoding='utf8').read().split('## Voice script')[1].split('## Notes')[0]; L=[l.strip() for l in s.split('\n') if l.strip()]; json.dump([l.split() for l in L],open('work/lines.json','w'),ensure_ascii=False); json.dump([t for l in L for t in l.split()],open('work/script_tokens.json','w'),ensure_ascii=False)
