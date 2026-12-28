"""close-up of thumbnail Raju, painted, lit by the shop"""
exec(open('amb.py').read().split("if __name__=='__main__'")[0])
import toon; from paint import warp
toon.IN=(58,30,30)
def paintfig(draw,seed=5):
    """draw(canvas) with thick-line cast -> watercolour rgb + alpha"""
    s=skia.Surface(CW,CH); c=s.getCanvas(); c.clear(skia.Color(0,0,0,0)); toon.use(c); draw(c); a=s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).astype(np.float32); al=a[...,3]/255
    m=(al>.5).astype(np.float32); rgb=a[...,:3]; k=cv2.GaussianBlur(m,(0,0),6)[...,None]; fill=np.where(al[...,None]>.98,rgb,cv2.GaussianBlur(rgb*m[...,None],(0,0),6)/np.maximum(k,1e-3)); q=np.dstack([fill,al*255]); q=warp(q,2.2,30,seed); return pigment(q[...,:3],seed,1.0,.75),q[...,3]/255
def light(rgb,al,sx,sy,amb=(.62,.55,.80),warm=(1.12,.74,.36),R=900):
    """cool front, warm side facing the lamp, bright rim"""
    f=rich(rgb,1.25,1.1); d=np.exp(-(((xx-sx)**2+(yy-sy)**2)/R**2)); b=cv2.GaussianBlur(al,(0,0),46); gx=cv2.Sobel(b,cv2.CV_32F,1,0,ksize=5); e=np.clip(-gx/(np.abs(gx).max()+1e-6)*1.7,0,1); L=np.float32(amb)[None,None]+(d*.55+e*d*.9)[...,None]*np.float32(warm); r=f*L
    r1=cv2.GaussianBlur(al,(0,0),5); r2=np.roll(r1,-13,1); rim=np.clip(al-r2,0,1)*np.clip(d*1.5,0,1); return np.clip(r+rim[...,None]*np.float32([.75,.46,.16]),0,1)*255
def shot(t):
    o=lay('gully'); out=base('gully',t); b0=out.copy(); [man(out,o,f'g{i}',k,0,1,False,'hold') for i,k in enumerate((6,1,3,5))]; m_=cv2.dilate(((o.ix>=4200)&(o.ix<4300)).astype(np.uint8),np.ones((13,13))); out=cv2.inpaint(out,m_,5,cv2.INPAINT_TELEA); b0=cv2.inpaint(b0,m_,5,cv2.INPAINT_TELEA); o.ix=np.where(m_>0,4100,o.ix).astype(np.int16); out=ambient(out,o,b0,t=t)
    onq(out,o,'s',1000,190,(('CHACHA BREAD WALE',116,136,(96,8,20),'Bold','c',.97),)); onq(out,o,'b',540,250,(('BREAD',96,104,(40,14,24),'Bold'),('KHATAM',132,222,(176,8,20),'Bold')))
    x0,y0,w=700,300,1290; h=int(w*CH/CW); bg=cv2.resize(out[y0:y0+h,x0:x0+w],(CW,CH),interpolation=cv2.INTER_CUBIC); bg=cv2.GaussianBlur(bg,(0,0),5)
    def d(c):
        def cash():
            for i in range(9): toon.bundle(-190+(i%4)*120+(i//4)*40,1120-(i//4)*66,(-1)**i*5,1.25)
        toon.person('raju',560,CH+120,1.0,1.1,'big',(.85,-.1),-.9,'sad',((-210,1090),(230,1080)),legs=False,front=cash,blink=False,tilt=-3)
    rgb,al=paintfig(d); r=light(rgb,al,1500,520); al=al[...,None]; sh=cv2.GaussianBlur(np.roll(al[...,0],18,1),(0,0),22)[...,None]*.35; im=bg*(1-sh); im=im*(1-al)+r*al; return np.clip(im,0,255).astype(np.uint8),o
if __name__=='__main__':
    class L0: j={'L_x':[(1700,420,1)]}
    out,o=shot(0.); a=fin(out,L0,0.,None,'Khaate mein ek crore. |Aur pet khaali.','Raat 9 baje'); cv2.imwrite('Note-Style-Closeup.jpg',cv2.cvtColor(a,cv2.COLOR_RGBA2BGR),[1,95])
