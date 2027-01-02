import sys; O=sys.argv[1]; P_=sys.argv[2:]; sys.argv=['x','none']; exec(open('film_p.py').read()); L=[]
for p in P_:
    l,u=p.split('@'); g=cv2.resize(cv2.cvtColor(frame((0 if l=='1a' else A(l))+float(u)),cv2.COLOR_RGBA2BGR),(700,394),interpolation=cv2.INTER_AREA); cv2.putText(g,p,(8,384),0,.7,(0,0,255),2); L.append(g)
while len(L)%4: L.append(L[0]*0)
cv2.imwrite(O,np.vstack([np.hstack(L[i:i+4]) for i in range(0,len(L),4)]),[1,86])
