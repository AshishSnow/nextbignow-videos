import skia,cv2,numpy as np,json,sys
PF='/usr/share/fonts/truetype/google-fonts/Poppins-%s.ttf'; HF=sys.argv[1]
F=lambda n,s:skia.Font(skia.Typeface.MakeFromFile(PF%n),s)
def ct(c,s,f,y,col,x=540,mw=900,al='c'):
    w=f.measureText(s)
    if w>mw: f.setSize(f.getSize()*mw/w); w=f.measureText(s)
    c.drawString(s,x-(w/2 if al=='c' else w if al=='r' else 0),y,f,skia.Paint(AntiAlias=True,Color=skia.Color(*col))); return w
def line(c,a,b,col):
    p=skia.Paint(AntiAlias=True,Color=skia.Color(*col),Style=skia.Paint.kStroke_Style,StrokeWidth=3); c.drawLine(*a,*b,p); c.drawCircle(*b,8,skia.Paint(AntiAlias=True,Color=skia.Color(*col)))
def base(n):
    im=cv2.imread(n+'.png')[:,:,:3].astype(np.float32); g=np.random.default_rng(3).normal(0,4.2,im.shape[:2]).astype(np.float32); g=cv2.GaussianBlur(g,(0,0),.7)*1.6; im=np.clip(im+g[...,None],0,255).astype(np.uint8)
    sf=skia.Surface(1080,1920); c=sf.getCanvas(); c.drawImage(skia.Image.fromarray(cv2.cvtColor(im,cv2.COLOR_BGR2RGBA),skia.kRGBA_8888_ColorType),0,0); return sf,c
def fin(sf,c,n,col): ct(c,'OOPS MY BUSINESS',F('SemiBold' if 0 else 'Bold',24),1500,col); sf.makeImageSnapshot().save(f'EMI-{n}.png',skia.kPNG)
sf,c=base('e1'); ct(c,'“No cost” likha hai.',F('Light',76),360,(255,226,196)); ct(c,'Phir ye bhaari kyun?',F('Bold',84),462,(255,240,220)); ct(c,'₹60,000 ka phone. 12 mahine ki EMI.',F('Regular',40),1450,(74,34,14)); fin(sf,c,1,(74,34,14))
sf,c=base('e2'); DK=(50,34,18); J=json.load(open('e2.json')); ct(c,'Byaj gaya nahi.',F('Light',80),340,DK); ct(c,'Andar chhupa hai.',F('Bold',86),444,(150,18,20))
H=lambda s:skia.Font(skia.Typeface.MakeFromFile(HF),s)
line(c,(250,640),J['BYAJL'],(50,34,18)); ct(c,'BYAJ ₹4,603',F('Bold',40),570,DK,70,900,'l'); ct(c,'discount se kata',F('Regular',34),616,DK,70,900,'l')
line(c,(860,640),J['GSTR'],(50,34,18)); ct(c,'USPE GST ₹829',F('Bold',40),570,DK,960,900,'r'); ct(c,'tum doge',F('Regular',34),616,DK,960,900,'r')
line(c,(540,1300),J['FEEL'],(50,34,18)); ct(c,'BANK FEE ₹235',F('Bold',40),1346,DK); ct(c,'tum doge',F('Regular',34),1390,DK)
ct(c,'Example: 15% byaj, ₹199 fee + GST',F('Regular',34),1452,DK); fin(sf,c,2,DK)
sf,c=base('e3'); J=json.load(open('e3.json')); ct(c,'12 kadi.',F('Light',80),330,(236,240,226)); ct(c,'12 mahine.',F('Bold',90),434,(255,255,250))
for i in range(12):
    x,y=J['m%d'%(i+1)]; c.drawCircle(x,y,25,skia.Paint(AntiAlias=True,Color=skia.Color(248,196,60))); f=F('Bold',28); s=str(i+1); c.drawString(s,x-f.measureText(s)/2,y+10,f,skia.Paint(AntiAlias=True,Color=skia.Color(30,30,26)))
G=(34,42,30); ct(c,'Har kadi',F('Regular',42),1290,G,80,300,'l'); ct(c,'₹5,000',F('Bold',60),1354,G,80,300,'l'); ct(c,'ki ek EMI',F('Regular',42),1408,G,80,300,'l'); ct(c,'OOPS MY BUSINESS',F('Bold',24),1500,G,80,300,'l'); sf.makeImageSnapshot().save('EMI-3.png',skia.kPNG)
ims=[cv2.imread(f'EMI-{n}.png') for n in(1,2,3)]; cv2.imwrite('EMI-Style-Frames.jpg',np.hstack(ims),[1,94]); cv2.imwrite('/tmp/m.jpg',cv2.resize(np.hstack(ims),(1890,1120),interpolation=cv2.INTER_AREA))
