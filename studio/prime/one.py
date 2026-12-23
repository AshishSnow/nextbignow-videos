import cv2,numpy as np
u=cv2.imread('img/bottles.png'); f=3.0; h,w=u.shape[:2]
r=[(277,20),(326,20),(331,24),(331,68),(325,73),(325,95),(334,110),(346,130),(355,152),(361,178),(364,210),(364,480),(361,503),(352,518),(336,527),(310,531),(277,532)]
l=[(554-x,y) for x,y in r[::-1]]; pts=np.array(r+l,np.float32)
big=cv2.resize(u,None,fx=f,fy=f,interpolation=cv2.INTER_LANCZOS4); m=np.zeros(big.shape[:2],np.uint8); cv2.fillPoly(m,[(pts*f).astype(np.int32)],255); m=cv2.GaussianBlur(m,(0,0),5); m=np.clip((m.astype(np.float32)-110)*6,0,255).astype(np.uint8)
x0,x1,y0,y1=[int(v*f) for v in (184,370,14,540)]; b=big[y0:y1,x0:x1]; a=m[y0:y1,x0:x1]
hsv=cv2.cvtColor(b,cv2.COLOR_BGR2HSV)
out=[]
for i,(sh,name) in enumerate(((0,'b0'),(65,'b1'),(-68,'b2'),(40,'b3'),(-45,'b4'))):
    q=hsv.copy(); q[...,0]=(q[...,0].astype(int)+sh)%180; v=cv2.cvtColor(q,cv2.COLOR_HSV2BGR); o=np.dstack([v,a]); cv2.imwrite(f'img/{name}.png',o); out.append(o)
g=cv2.cvtColor(b,cv2.COLOR_BGR2GRAY).astype(np.float32)/255; g=.12+.88*g; gold=np.dstack([np.clip(g**1.6*110,0,255),np.clip(g*205,0,255),np.clip(g**.7*262,0,255)]).astype(np.uint8); o=np.dstack([gold,a]); cv2.imwrite('img/gold.png',o); out.append(o)
s=np.hstack(out); A=s[...,3:]/255; bg=np.full_like(s[...,:3],(120,40,60)); cv2.imwrite('work/one.png',cv2.resize((s[...,:3]*A+bg*(1-A)).astype(np.uint8),None,fx=.45,fy=.45,interpolation=cv2.INTER_AREA))
