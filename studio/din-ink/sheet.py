import sys; M=sys.argv[1]; a0,a1,st=map(float,sys.argv[2:5]); O=sys.argv[5]; sys.argv=['x','none']; exec(open('film_d.py').read()); json.dump(CUTT,open('work/cutt.json','w'))
L=[]; t=a0
while t<a1: g=cv2.resize(cv2.cvtColor(frame(t),cv2.COLOR_RGBA2BGR),(480,270),interpolation=cv2.INTER_AREA); cv2.putText(g,f'{t:.1f}',(6,262),0,.55,(0,0,255),2); L.append(g); t+=st
while len(L)%7: L.append(L[0]*0)
cv2.imwrite(O,np.vstack([np.hstack(L[i:i+7]) for i in range(0,len(L),7)]),[1,86])
T=sorted(set([a for a,_ in SC]+CUTT)); print(len(T),'cuts',max(np.diff(T+[VEND])),[round(a,1) for a,b in zip(T,T[1:]) if b-a>2.6])
