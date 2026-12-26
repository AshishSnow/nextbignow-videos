import re; s=open('/home/claude/studio/projects/metaphor/etype.py').read(); s=s[:s.index("sf,c=base('e1')")].replace("sys.argv[1]","''"); exec(s)
import json
def base(n):
    im=cv2.imread('q/'+n+'.png')[:,:,:3].astype(np.float32); g=np.random.default_rng(3).normal(0,4,im.shape[:2]).astype(np.float32); im=np.clip(im+g[...,None],0,255).astype(np.uint8); sf=skia.Surface(1080,1920); c=sf.getCanvas(); c.drawImage(skia.Image.fromarray(cv2.cvtColor(im,cv2.COLOR_BGR2RGBA),skia.kRGBA_8888_ColorType),0,0); return sf,c
def fin(sf,c,n,bg,fg): f=F('Bold',26); st='OOPS MY BUSINESS'; w=f.measureText(st); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(518-w/2,1452,w+44,48),24,24),skia.Paint(AntiAlias=True,Color=skia.Color(*bg))); ct(c,st,f,1485,fg); sf.makeImageSnapshot().save(f'Ring-{n}.png',skia.kPNG)
CR=(255,244,222); GO=(255,206,92)
sf,c=base('r1'); ct(c,'₹1 lakh ki sone ki ring.',F('Light',72),350,(214,238,224)); ct(c,'Bechoge to kitna?',F('Bold',96),462,CR); fin(sf,c,1,CR,(16,66,48))
sf,c=base('r2'); J=json.load(open('q/r2.json')); ct(c,'₹1 lakh mein',F('Light',76),340,(240,216,232)); ct(c,'sona kitna tha?',F('Bold',96),450,CR)
f1,f2=F('Bold',42),F('Regular',34)
def lb(x,y,a,b,p,al,col=CR,ly=0): line(c,(x+(60 if al=='l' else -60),y+(66 if p[1]>y else -56)),p,(255,244,222)); ct(c,a,F('Bold',42),y,col,x,900,al); ct(c,b,F('Regular',34),y+46,CR,x,900,al)
lb(960,590,'MAKING ₹10,402','wapas nahi milta',J['m'],'r'); lb(960,1330,'GST ₹2,913','wapas nahi milta',J['t'],'r'); lb(80,1330,'SONA ₹86,685','bas iska daam milega',J['g'],'l',GO); fin(sf,c,2,CR,(70,24,54))
sf,c=base('r3'); J=json.load(open('q/r3.json')); DK=(58,38,18); ct(c,'Dukaandaar sirf',F('Light',76),340,DK); ct(c,'sona tolta hai.',F('Bold',100),452,(140,74,8)); x,y=J['w']; f=F('Bold',29); ct(c,'₹86,685',f,y+10,(52,30,10),x); fin(sf,c,3,DK,CR)
ims=[cv2.imread(f'Ring-{n}.png') for n in(1,2,3)]; cv2.imwrite('Gold-Ring-Style-Frames.jpg',np.hstack(ims),[1,94]); cv2.imwrite('/tmp/m.jpg',cv2.resize(np.hstack(ims),(1890,1120),interpolation=cv2.INTER_AREA))
