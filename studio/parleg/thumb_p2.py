"""Covers v2: one idea each, 3D rendered hero, max 3 words. python3 thumb_p2.py"""
import skia,math,cv2,numpy as np
W,H=1920,1080; BL='t3d/xb.ttf'; AN='/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'; Pt=skia.Point
def P(c,a=1): p=skia.Paint(AntiAlias=True); p.setColor(skia.Color(*c,int(a*255))); return p
def ft(path,s): return skia.Font(skia.Typeface.MakeFromFile(path),s)
def rad(c,cx,cy,r,cols,pos): p=skia.Paint(); p.setShader(skia.GradientShader.MakeRadial(Pt(cx,cy),r,[skia.Color(*x) for x in cols],pos)); c.drawPaint(p)
def word(c,t,x,y,w,col,h=None,font=AN,ol=26,al='l',rot=0,sh=True,col2=None):
    """text fitted to width w, thick dark outline, hard drop"""
    f=ft(font,300); s=300*w/f.measureText(t); f=ft(font,s); 
    if al=='c': x-=w/2
    pa=skia.Path(); g=f.textToGlyphs(t); xs=0
    for gi,ad in zip(g,f.getWidths(g)):
        q=f.getPath(gi)
        if q: q.offset(xs,0); pa.addPath(q)
        xs+=ad
    c.save(); c.translate(x,y); c.rotate(rot)
    st=P((10,12,24)); st.setStyle(skia.Paint.kStroke_Style); st.setStrokeWidth(ol*2); st.setStrokeJoin(skia.Paint.kRound_Join)
    if sh:
        b=P((0,0,0),.45); b.setStyle(skia.Paint.kStrokeAndFill_Style); b.setStrokeWidth(ol*2); b.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,18)); c.save(); c.translate(6,22); c.drawPath(pa,b); c.restore()
    for i in range(0,15,3): c.save(); c.translate(i*.35,i); c.drawPath(pa,st); c.restore()
    c.drawPath(pa,st); fl=P(col); bd=pa.getBounds()
    if col2: fl.setShader(skia.GradientShader.MakeLinear([Pt(0,bd.top()),Pt(0,bd.bottom())],[skia.Color(*col),skia.Color(*col2)]))
    c.drawPath(pa,fl); c.restore(); return bd
def badge(c,x,y,k=1.0):
    c.save(); c.translate(x,y); c.scale(k,k); c.drawRoundRect(skia.Rect.MakeWH(250,78),14,14,P((10,10,18)))
    for t,s,yy,co in (('OOPS',32,38,(255,214,40)),('MY BUSINESS',20,64,(255,255,255))): f=ft(BL,s); c.drawString(t,125-f.measureText(t)/2,yy,f,P(co))
    c.restore()
def layer(path,con=1.06,sat=1.08,br=1.0,fade=0):
    i=cv2.imread(path,-1).astype(np.float32)
    if fade: x=np.arange(W); i[...,3]*=np.clip(np.minimum(x,W-1-x)/fade,0,1)[None,:]
    a=i[...,3:]/255; g=i[...,:3]; m=g.mean(2,keepdims=True); g=(m+(g-m)*sat-128)*con+128; g=np.clip(g*br,0,255); solid=a>0
    o=np.dstack([g*a*solid,i[...,3]]).clip(0,255).astype(np.uint8).copy(); return skia.Image.fromarray(o,skia.kBGRA_8888_ColorType,skia.kPremul_AlphaType)
def glow(c,x,y,r,col,a): p=P(col,a); p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,r*.45)); c.drawCircle(x,y,r,p)
def save(s,n):
    im=s.makeImageSnapshot(); im.save(f'final/{n}.png',skia.kPNG); a=im.toarray(colorType=skia.kBGRA_8888_ColorType)[:,:,:3]; cv2.imwrite(f'final/{n}.jpg',a,[cv2.IMWRITE_JPEG_QUALITY,94])
def A():
    s=skia.Surface(W,H); c=s.getCanvas(); rad(c,820,520,1350,[(40,190,255),(0,110,235),(4,48,150)],[0,.5,1])
    d=skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=10); d.setColor(skia.Color(255,255,255,235)); d.setPathEffect(skia.DashPathEffect.Make([38,24],0))
    c.drawImage(layer('t3d/a_f.png'),0,0)
    word(c,'AADHA',1010,455,790,(255,255,255),ol=24); word(c,'GAYAB',1010,850,790,(255,226,20),ol=24)
    badge(c,48,40,1.0); save(s,'ParleG-Cover-1')
def B():
    s=skia.Surface(W,H); c=s.getCanvas(); rad(c,960,430,1300,[(255,74,62),(222,20,36),(120,0,20)],[0,.5,1])
    c.save(); c.translate(960,1080); c.scale(.93,.93); c.translate(-960,-1050); c.drawImage(layer('t3d/b_f.png',fade=110),0,0); c.restore()
    word(c,'100g',510,262,430,(255,255,255),ol=22,al='c'); word(c,'55g',1370,520,460,(255,226,20),ol=24,al='c')
    badge(c,1622,40,1.0); save(s,'ParleG-Cover-2')
def C():
    s=skia.Surface(W,H); c=s.getCanvas(); rad(c,1300,520,1400,[(20,205,130),(0,140,90),(0,60,48)],[0,.5,1])
    c.drawImage(layer('t3d/c_f.png'),0,0)
    word(c,'BAS',80,335,430,(255,255,255),ol=24); word(c,'ITNA?',80,690,600,(255,226,20),ol=24)
    badge(c,48,968,1.0); save(s,'ParleG-Cover-3')
def sheet():
    o=[]
    for bg in ((255,255,255),(15,15,15)):
        r=np.full((430,1500,3),bg,np.uint8); x=20
        for n in ('ParleG-Cover','ParleG-Cover-1','ParleG-Cover-2','ParleG-Cover-3'):
            i=cv2.imread(f'final/{n}.png')[:,:,:3]; r[20:220,x:x+356]=cv2.resize(i,(356,200),interpolation=cv2.INTER_AREA); cv2.rectangle(r,(x+308,194),(x+350,214),(0,0,0),-1); cv2.putText(r,'4:29',(x+312,209),0,.45,(255,255,255),1); r[270:338,x:x+120]=cv2.resize(i,(120,68),interpolation=cv2.INTER_AREA); x+=368
        o.append(r)
    cv2.imwrite('tw/sheet.png',np.vstack(o))
if __name__=='__main__': A();B();C();sheet()
