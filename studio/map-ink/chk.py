import sys; T=[float(x) for x in sys.argv[2:]]; O=sys.argv[1]; sys.argv=['x','none']; exec(open('film_m.py').read().split("if __name__=='__main__':\n    m=ARG[1]")[0]); import time
L=[]; q=time.time()
for t in T: L.append(cv2.resize(cv2.cvtColor(frame(t),cv2.COLOR_RGBA2BGR),(800,450),interpolation=cv2.INTER_AREA))
print(time.time()-q)
while len(L)%4: L.append(L[0]*0)
cv2.imwrite(O,np.vstack([np.hstack(L[i:i+4]) for i in range(0,len(L),4)]),[1,88])
