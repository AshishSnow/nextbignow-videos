import soundfile as sf,numpy as np
def trim(a,sr):
    h=int(.01*sr);n=len(a)//h
    r=np.sqrt((a[:n*h].reshape(n,h)**2).mean(1)+1e-12);db=20*np.log10(r);q=db<np.percentile(db,95)-34
    keep=np.ones(n,bool);i=0;cuts=0
    while i<n:
        if q[i]:
            j=i
            while j<n and q[j]:j+=1
            L=j-i
            if i==0: keep[:max(0,j-8)]=0
            elif j==n: keep[i+20:]=0
            elif L>55: keep[i+21:j-21]=0;cuts+=1
            i=j
        else:i+=1
    segs=[];i=0;f=int(.004*sr)
    while i<n:
        if keep[i]:
            j=i
            while j<n and keep[j]:j+=1
            s=a[i*h:j*h].copy();s[:f]*=np.linspace(0,1,f);s[-f:]*=np.linspace(1,0,f);segs.append(s);i=j
        else:i+=1
    return np.concatenate(segs),cuts
out=[]
for k in (1,2):
    a,sr=sf.read(f'work/p{k}.wav',dtype='float32');b,c=trim(a,sr);b=b/np.sqrt((b**2).mean())*0.09;print(k,len(a)/sr,len(b)/sr,c);out+=[b,np.zeros(int(.4*sr),'f4')]
v=np.concatenate(out);v*=min(1,.95/abs(v).max());sf.write('work/vo.wav',v,sr);print(len(v)/sr)
