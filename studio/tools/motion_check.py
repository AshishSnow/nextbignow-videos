import cv2,sys,numpy as np
def m(p):
    c=cv2.VideoCapture(p); fps=c.get(5); st=max(1,round(fps/5)); prev=None; ph=None; d=[]; cut=[]; i=0
    while True:
        if not c.grab(): break
        if i%st==0:
            _,f=c.retrieve(); f=cv2.resize(f,(160,90)).astype(np.float32); h=cv2.calcHist([f.astype(np.uint8)],[0,1,2],None,[8,8,8],[0,256]*3); h/=h.sum()
            if prev is not None: d.append(np.abs(f-prev).mean()); cut.append(np.abs(h-ph).sum())
            prev,ph=f,h
        i+=1
    r=fps/st; d=np.array(d); cut=np.array(cut); L=len(d)/r; ev=[k/r for k in range(1,len(cut)) if cut[k]>.55 and d[k]>12 and cut[k]>=cut[max(0,k-2):k+3].max()]
    run=0; best=[]; 
    for k,v in enumerate(d):
        if v<1.6: run+=1
        else:
            if run/r>=1.5: best.append((round((k-run)/r,1),round(run/r,1)))
            run=0
    g=np.diff([0]+ev+[L]); print(p.split('/')[-1],'len %.0f'%L,'scene changes',len(ev),'median shot %.1f'%np.median(g),'longest',np.round(sorted(g)[-4:],1),'mean motion %.2f'%d.mean(),'low-motion share %.0f%%'%(100*(d<1.6).mean()),'longest still',sorted(best,key=lambda x:-x[1])[:6])
for p in sys.argv[1:]: m(p)
