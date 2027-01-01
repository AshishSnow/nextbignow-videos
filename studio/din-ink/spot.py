import sys; O=sys.argv[1]; T=[float(x) for x in sys.argv[2:]]; sys.argv=['x','none']; exec(open('film_d.py').read()); json.dump(CUTT,open('work/cutt.json','w'))
L=[cv2.resize(cv2.cvtColor(frame(t),cv2.COLOR_RGBA2BGR),(640,360),interpolation=cv2.INTER_AREA) for t in T]
while len(L)%4: L.append(L[0]*0)
cv2.imwrite(O,np.vstack([np.hstack(L[i:i+4]) for i in range(0,len(L),4)]),[1,88])
