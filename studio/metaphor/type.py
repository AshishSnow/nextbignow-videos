import skia,cv2,numpy as np
FD='/home/claude/studio/fonts/docu2/'; F=lambda n,s:skia.Font(skia.Typeface.MakeFromFile(FD+n),s)
AN='/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'
S={'hook':('Ye daam nahi hai.','CHAARA HAI.','₹999 dikhta hai. ₹1,000 lagta hi nahi.',(255,222,40)),'tap':('Sirf ₹199 mahina.','SAAL KE ₹2,388.','Nal khula hai. Tumne band kiya?',(255,214,60)),'emi':('Phone naya.','BOJH 24 MAHINE KA.','Qist chhoti hai. Zanjeer lambi hai.',(255,214,60))}
def ct(c,s,f,y,col,mw=880,tr=0):
    w=f.measureText(s)
    if w>mw: f.setSize(f.getSize()*mw/w); w=f.measureText(s)
    c.drawString(s,540-w/2,y,f,skia.Paint(AntiAlias=True,Color=col))
for n,(a,b,s,ac) in S.items():
    im=cv2.cvtColor(cv2.imread(n+'.png'),cv2.COLOR_BGR2RGBA); sf=skia.Surface(1080,1920); c=sf.getCanvas(); c.drawImage(skia.Image.fromarray(im,skia.kRGBA_8888_ColorType),0,0)
    if n=='emi':
        c.save(); c.translate(715,1215); c.rotate(-3); f=skia.Font(skia.Typeface.MakeFromFile(AN),96); w=f.measureText('EMI'); c.drawString('EMI',-w/2,35,f,skia.Paint(AntiAlias=True,Color=skia.Color(245,245,248,235))); c.restore()
    W=skia.ColorWHITE; ct(c,a,F('Inter-Medium.ttf',74),340,W); ct(c,b,skia.Font(skia.Typeface.MakeFromFile(AN),132),490,skia.Color(*ac)); ct(c,s,F('Inter-Medium.ttf',42),1466,W)
    ct(c,'OOPS MY BUSINESS',F('Montserrat-ExtraBold.ttf',22),1502,skia.Color(255,255,255,190))
    sf.makeImageSnapshot().save(f'Frame-{n}.png',skia.kPNG)
ims=[cv2.imread(f'Frame-{n}.png') for n in S]; cv2.imwrite('Metaphor-Style-Frames.jpg',np.hstack(ims),[1,93]); cv2.imwrite('/tmp/m.jpg',cv2.resize(np.hstack(ims),(1890,1120),interpolation=cv2.INTER_AREA))
