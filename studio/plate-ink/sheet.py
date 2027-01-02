import sys; a0,a1=sys.argv[1:3]; O=sys.argv[3]; V_=len(sys.argv)>4; sys.argv=['x','none']; exec(open('film_p.py').read())
if V_: VERT=True; CW,CH=1188,2112; yy,xx=np.mgrid[0:CH,0:CW].astype(np.float32); _F.clear()
L=[]; i0,i1=SL.index(a0),SL.index(a1)
for i in range(i0,i1+1):
    a=SC[i][0]; b=SC[i+1][0] if i+1<len(SC) else DUR; t=lerp(a,b,.72)
    try:
        if V_: N[0]=i; im=SC[i][1](t-a,b-a)[0]; g=cv2.cvtColor(im,cv2.COLOR_RGBA2BGR if im.shape[2]==4 else cv2.COLOR_RGB2BGR); g=cv2.resize(g,(261,464),interpolation=cv2.INTER_AREA); cv2.rectangle(g,(30,326),(230,360),(60,60,60),1)
        else: g=cv2.resize(cv2.cvtColor(frame(t),cv2.COLOR_RGBA2BGR),(480,270),interpolation=cv2.INTER_AREA)
    except Exception as e: print(SL[i],repr(e)[:200]); g=np.zeros(L[0].shape if L else (270,480,3),np.uint8)
    cv2.putText(g,SL[i],(6,g.shape[0]-8),0,.55,(0,0,255),2); L.append(g)
k=10 if V_ else 6
while len(L)%k: L.append(L[0]*0)
cv2.imwrite(O,np.vstack([np.hstack(L[i:i+k]) for i in range(0,len(L),k)]),[1,86])
