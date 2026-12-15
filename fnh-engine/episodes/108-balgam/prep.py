import numpy as np, soundfile as sf, json
a,sr=sf.read('vo48.wav',dtype='float32'); hop=int(sr*.01)
rms=np.array([np.sqrt(np.mean(a[i:i+hop]**2)) for i in range(0,len(a)-hop,hop)])
q=rms<0.02; segs=[];i=0
while i<len(q):
    if q[i]:
        j=i
        while j<len(q) and q[j]: j+=1
        if (j-i)*.01>=.22: segs.append((i*.01,j*.01))
        i=j
    else: i+=1
out=[];prev=0;M=[(0,0)];t_out=0
for s,e in segs:
    d=e-s
    keep=d if d<=.45 else (.46 if d>.9 else .34)
    if s==0: keep=min(d,.05)
    out.append(a[int(prev*sr):int(s*sr)]); t_out+=s-prev; M.append((s,t_out))
    out.append(a[int(s*sr):int(s*sr)+int(keep*sr)]); t_out+=keep; M.append((e,t_out)); prev=e
out.append(a[int(prev*sr):]); b=np.concatenate(out)
sf.write('vo48_tight.wav',b,sr); json.dump(M,open('map.json','w'))
print(len(a)/sr,len(b)/sr)
