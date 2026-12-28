import cv2,numpy as np,sys
d,out=sys.argv[1:3]; R=[]
for n in sys.argv[3:]:
    a=[cv2.imread(f'{d}/{n}_{v}_F.png') for v in 'HV']; a=[np.zeros((432,768 if k==0 else 243,3),np.uint8) if i is None else cv2.resize(i,(768,432) if k==0 else (243,432),interpolation=cv2.INTER_AREA) for k,i in enumerate(a)]; R.append(np.hstack(a))
if len(R)%2: R.append(R[0]*0)
cv2.imwrite(out,np.vstack([np.hstack(R[i:i+2]) for i in range(0,len(R),2)]))
