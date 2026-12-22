import cv2,numpy as np
im=cv2.imread('img/bottles.png'); f=2.4; u=cv2.resize(im,None,fx=f,fy=f,interpolation=cv2.INTER_LANCZOS4)
h,w=u.shape[:2]; m=np.zeros((h+2,w+2),np.uint8)
for p in ((2,2),(w-3,2),(2,h-3),(w-3,h-3),(w//2,2),(w//2,h-3)): cv2.floodFill(u.copy(),m,p,0,(2,)*3,(2,)*3,4|cv2.FLOODFILL_MASK_ONLY|(255<<8))
a=255-m[1:-1,1:-1]; a=cv2.morphologyEx(a,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); a=cv2.morphologyEx(a,cv2.MORPH_OPEN,np.ones((15,15),np.uint8))
for x0,y0,x1,y1 in ((224,16,325,70),(134,54,216,108)): cv2.rectangle(a,(int(x0*f)+8,int(y0*f)+8),(int(x1*f)-8,int(y1*f)-8),255,-1); cv2.rectangle(a,(int(x0*f)+8,int(y0*f)+8),(int(x1*f)-8,int(y1*f)-8),255,16)
n_,lb,st,_=cv2.connectedComponentsWithStats(a); a=np.where(lb==1+np.argmax(st[1:,4]),255,0).astype(np.uint8)
a=cv2.erode(a,np.ones((3,3),np.uint8)); a=cv2.GaussianBlur(a,(0,0),1.2)
cv2.imwrite('img/bottles_cut.png',np.dstack([u,a])); c=np.zeros_like(u); c[:]=(60,30,160); A=a[...,None]/255; cv2.imwrite('work/cutcheck.png',(u*A+c*(1-A)).astype(np.uint8))
for n in ('duo','can'):
    x=cv2.imread(f'img/{n}.png'); x=cv2.resize(x,None,fx=2.6,fy=2.6,interpolation=cv2.INTER_LANCZOS4); cv2.imwrite(f'img/{n}_up.png',x)
