import json, subprocess, numpy as np, difflib, re
from faster_whisper import WhisperModel
raw = subprocess.run(['ffmpeg','-v','error','-i','work/voice.mp3','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout
a = np.frombuffer(raw, np.float32)
m = WhisperModel('small', compute_type='int8')
A=[]; sr=16000; step=7.0; t0=0.0
while t0 < len(a)/sr:
    seg=a[int(t0*sr):int((t0+step+0.6)*sr)]
    segs,_ = m.transcribe(seg, word_timestamps=True, language='hi', vad_filter=False, condition_on_previous_text=False)
    for s_ in segs:
        for w in s_.words:
            st=w.start+t0
            if st < t0+step and (not A or st > A[-1][1]): A.append([w.word.strip(), round(st,3), round(w.end+t0,3)])
    t0+=step
json.dump(A, open('work/whisper.json','w'), ensure_ascii=False)
S=open('work/script.txt').read().split()
norm=lambda s: re.sub(r'[^\u0900-\u097F0-9a-z]','',s.lower()).replace('़','').replace('ं','').replace('ँ','')
n,mm=len(S),len(A)
D=np.zeros((n+1,mm+1)); B=np.zeros((n+1,mm+1),int)
for i in range(1,n+1): D[i][0]=i*0.6
for j in range(1,mm+1): D[0][j]=j*0.6
sim=lambda i,j: difflib.SequenceMatcher(None,norm(S[i]),norm(A[j][0])).ratio()
for i in range(1,n+1):
  for j in range(1,mm+1):
    o=[D[i-1][j-1]+(1-sim(i-1,j-1)),D[i-1][j]+0.6,D[i][j-1]+0.6]; k=int(np.argmin(o)); D[i][j]=o[k]; B[i][j]=k
i,j=n,mm; match={}
while i>0 and j>0:
  k=B[i][j]
  if k==0:
    if sim(i-1,j-1)>0.3: match[i-1]=A[j-1]
    i-=1;j-=1
  elif k==1: i-=1
  else: j-=1
out=[[w,match[x][1],match[x][2]] if x in match else [w,None,None] for x,w in enumerate(S)]
for x in range(len(out)):
  if out[x][1] is None:
    p=max([k for k in range(x) if out[k][1] is not None],default=None); q=min([k for k in range(x+1,len(out)) if out[k][1] is not None],default=None)
    t0=out[p][2] if p is not None else 0.0; t1=out[q][1] if q is not None else t0+0.5
    gap=(q if q is not None else x+1)-(p if p is not None else -1); pos=x-(p if p is not None else -1)
    st=t0+(t1-t0)*(pos-1)/gap+(t1-t0)/gap*0.1; out[x][1]=round(st,3); out[x][2]=round(st+(t1-t0)/gap*0.8,3)
json.dump(out,open('work/align.json','w'),ensure_ascii=False)
print(n,mm,len(match)); print(' '.join(f"{w}@{a}" for w,a,b in out))
