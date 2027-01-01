import sys; V_A=sys.argv[1]; O=sys.argv[2]; pick=sys.argv[3:]; sys.argv=['x','none']; exec(open('film_d.py').read())
if V_A=='v':
    VERT=True; CW,CH=1188,2112; yy,xx=np.mgrid[0:CH,0:CW].astype(np.float32); _F.clear()
L=[]
for i in sorted(INS):
    for n,(a,b,f) in enumerate(INS[i]):
        if pick and str(i) not in pick: continue
        N[0]=200+i*4+n; im,_=f((TE(b)-TE(a))*.75,TE(b)-TE(a)); g=cv2.resize(cv2.cvtColor(im,cv2.COLOR_RGB2BGR) if im.shape[2]==3 else cv2.cvtColor(im,cv2.COLOR_RGBA2BGR),(297,528) if V_A=='v' else (528,297),interpolation=cv2.INTER_AREA); cv2.putText(g,f'{i}.{n}',(6,20),0,.6,(0,0,255),2); L.append(g)
k=8 if V_A=='v' else 5
while len(L)%k: L.append(L[0]*0)
cv2.imwrite(O,np.vstack([np.hstack(L[i:i+k]) for i in range(0,len(L),k)]),[1,88])
