import sys; src=open('frame_n.py').read(); exec(src[:src.index("def scene_")])
_big=np.clip(.035*noise(1000,1200,7,3,3)+.05*noise(1000,1200,120,4,3),-.12,.14).astype(np.float32)
def wash(f):
    h,w=f.shape[:2]; tx=_big[:h,:w,None]; return np.clip(255*(1-(1-f[...,:3]/255)*(1+tx)),0,255).astype(np.uint8),np.clip(f[...,3],0,255).astype(np.uint8)
def O(c,p,lw): k=P((62,38,30)); k.setStyle(skia.Paint.kStroke_Style); k.setStrokeWidth(lw); k.setStrokeJoin(skia.Paint.kRound_Join); k.setStrokeCap(skia.Paint.kRound_Cap); c.drawPath(p,k)
def sm(pts,close=True):
    """smooth closed curve through points"""
    n=len(pts); p=skia.Path(); p.moveTo(*pts[0])
    for i in range(n if close else n-1):
        a,b,c_,d=pts[(i-1)%n],pts[i],pts[(i+1)%n],pts[(i+2)%n]
        if not close and i==0: a=b
        if not close and i==n-2: d=c_
        p.cubicTo(b[0]+(c_[0]-a[0])/6,b[1]+(c_[1]-a[1])/6,c_[0]-(d[0]-b[0])/6,c_[1]-(d[1]-b[1])/6,c_[0],c_[1])
    if close: p.close()
    return p
def a_hero(c,w,h,arg):
    global_=arg
    """shocked shopper, both hands on his cheeks. 800x900 units"""
    c.scale(w/800,h/900); SKN=(240,178,128); SH=arg or (236,92,58); HA=(66,42,38); L=8
    f=lambda p,col,off=.10:fillp(c,p,col,L,True,off)
    f(sm([(60,930),(90,740),(210,655),(400,630),(590,655),(710,740),(740,930)]),SH,.12)
    f(poly((300,650),(400,760),(500,650),(470,600),(330,600)),(253,247,230),.05)
    f(sm([(330,560),(470,560),(478,660),(400,712),(322,660)]),SKN)
    [f(sm([(400+q*212,330),(400+q*262,320),(400+q*262,400),(400+q*214,420)]),SKN) for q in(-1,1)]
    f(sm([(190,300),(205,170),(300,95),(400,80),(500,95),(595,170),(610,300),(590,450),(520,570),(400,622),(280,570),(210,450)]),SKN,.09)
    f(sm([(176,330),(150,200),(200,90),(300,30),(410,48),(520,14),(620,80),(654,200),(624,330),(600,240),(540,190),(440,205),(330,165),(240,205),(204,250)]),HA,.0)
    for q in(-1,1):
        e=skia.Path().addOval(skia.Rect.MakeXYWH(400+q*98-66,268,132,150)); c.drawPath(e,P((255,253,246))); O(c,e,7); c.drawCircle(400+q*98-14,352,27,P((50,30,28))); c.drawCircle(400+q*98-24,341,9,P((255,255,255))); b=sm([(400+q*40,214),(400+q*98,176),(400+q*166,232)],False); k=P(HA); k.setStyle(skia.Paint.kStroke_Style); k.setStrokeWidth(22); k.setStrokeCap(skia.Paint.kRound_Cap); c.drawPath(b,k)
    O(c,sm([(398,386),(372,440),(410,452)],False),8)
    m=sm([(400,474),(462,490),(474,540),(440,592),(400,602),(360,592),(326,540),(338,490)]); c.drawPath(m,P((120,34,40))); c.save(); c.clipPath(m,True); c.drawOval(skia.Rect.MakeXYWH(350,556,100,70),P((230,104,104))); c.drawRect(skia.Rect.MakeXYWH(345,470,110,24),P((255,253,246))); c.restore(); O(c,m,8)
    [c.drawOval(skia.Rect.MakeXYWH(400+q*160-34,424,68,40),P((236,120,96),.45)) for q in(-1,1)]
    for q in(-1,1):
        X=lambda x:400+q*x
        f(sm([(X(300),930),(X(318),760),(X(268),640),(X(196),640),(X(176),700),(X(196),930)]),SH,.10)
        f(sm([(X(282),660),(X(276),560),(X(262),440),(X(236),408),(X(218),430),(X(216),500),(X(196),420),(X(168),404),(X(156),440),(X(166),540),(X(150),510),(X(128),520),(X(140),600),(X(186),668)]),SKN,.06)
        [O(c,sm([(X(a),b),(X(a+4),b+60)],False),6) for a,b in((212,500),(172,520))]
    for x,y,s in((90,250,1.),(712,212,1.2),(735,330,.8)): p=skia.Path(); p.moveTo(x,y-34*s); p.cubicTo(x+30*s,y+8*s,x+20*s,y+34*s,x,y+34*s); p.cubicTo(x-20*s,y+34*s,x-30*s,y+8*s,x,y-34*s); c.drawPath(p,P((120,200,240))); O(c,p,6)
def a_ptag(c,w,h,arg):
    fillp(c,poly((h*.5,6),(w-8,6),(w-8,h-6),(h*.5,h-6),(8,h*.5)),(255,204,64),8,True,.03); c.drawCircle(h*.46,h*.5,h*.09,P((253,247,230))); O(c,skia.Path().addCircle(h*.46,h*.5,h*.09),7)
ART.update(hero=a_hero,ptag=a_ptag)
def rays(cx,cy,c1,c2,n=26):
    y,x=np.mgrid[0:CH,0:CW].astype(np.float32); a=np.arctan2(y-cy,x-cx)+.006*noise(CH,CW,90,5,2); u=np.clip((np.sin(a*n/1.)*8)+.5,0,1)[...,None]; b=np.float32(c1)*(1-u)+np.float32(c2)*u; r=np.hypot(x-cx,(y-cy)*1.2)/CW; b=b+(255-b)*np.clip(.62-r*1.5,0,.62)[...,None]; return np.clip(pigment(b,7),0,255).astype(np.uint8)
def otxt(c,n,x,y,h,col,sw=26,out=(253,247,230)):
    """big word with a cream edge and an ink edge"""
    i=cv2.imread(D+f'o/tt_{n}.png',-1)[...,3]; z=h/160; i=cv2.copyMakeBorder(i,60,60,60,60,cv2.BORDER_CONSTANT); i=cv2.resize(i,None,fx=z,fy=z,interpolation=cv2.INTER_CUBIC); e=lambda r:cv2.GaussianBlur(cv2.dilate(i,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,)*2)),(0,0),1.2)
    X,Y=x-i.shape[1]/2,y-206*z-60*z
    for m,cl_,dx,dy in((e(sw+9),(62,38,30),0,0),(e(sw+9),(62,38,30),8,12),(e(sw),out,0,0),(i,col,0,0)): q=np.dstack([np.full(i.shape+(3,),cl_,np.uint8),m]).copy(); c.drawImage(skia.Image.fromarray(q,skia.kRGBA_8888_ColorType,skia.kUnpremul_AlphaType),X+dx,Y+dy)
def fin(out,ov,fn):
    im=cv2.resize(out,(W,H),interpolation=cv2.INTER_AREA); im=cv2.multiply(im,PAP,scale=1/255); im=np.clip((im.astype(np.float32)-128)*1.06+130,0,255).astype(np.uint8); a,s,c=sk(im); ov(c); s.flushAndSubmit(); cv2.imwrite(fn,cv2.cvtColor(a,cv2.COLOR_RGBA2BGR),[1,95])
def fallnotes(out,seed,L):
    for i,(x,y,s,r) in enumerate(L): put(out,art('note',300,168),x*K,y*K,r,s)
def shadow(out,x,y,w,h,k=120): m=np.zeros((int(h*3),int(w*1.4)),np.uint8); cv2.ellipse(m,(m.shape[1]//2,m.shape[0]//2),(int(w*.5),int(h*.5)),0,0,360,k,-1); blend(out,(60,70,130),cv2.GaussianBlur(m,(0,0),12),x-m.shape[1]/2,y-m.shape[0]/2,mul=True)
def pill(c,x,y): f=F('Bold',26); t='OOPS MY BUSINESS'; w=f.measureText(t); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x,y,w+44,50),25,25),P(INK)); c.drawString(t,x+22,y+34,f,P(CRM))
def A_():
    out=rays(CW*.42,CH*.70,(28,168,196),(88,204,214)); fallnotes(out,1,((95,440,.55,24),(1150,120,.55,-20),(1180,440,.5,36),(1865,150,.6,30)))
    shadow(out,CW*.215,CH*.955,900,60); fly(out,'barrow',CW*.222,CH*.745,.55,0); shadow(out,CW*.555,CH*.93,400,40); fly(out,'loaf',CW*.553,CH*.83,.27,0,4,tint=(1.18,1.18,1.25)); put(out,art('ptag',470,180),CW*.548,CH*.655,-7)
    put(out,art('hero',850,956),CW*.812,CH*.60)
    def ov(c): c.save(); c.rotate(-2); otxt(c,'ta',470,236,176,(212,40,36)); otxt(c,'tb',590,440,176,INK); c.restore(); f=F('Bold',190); w=f.measureText('='); q=skia.Paint(AntiAlias=True,Color=skia.Color(*INK),Style=skia.Paint.kStroke_Style,StrokeWidth=34,StrokeJoin=skia.Paint.kRound_Join); c.drawString('=',800-w/2,935,f,q); c.drawString('=',800-w/2,935,f,P(CRM)); c.save(); c.translate(1087,712); c.rotate(7); tt(c,'tc',0,22,72,(180,36,30)); c.restore(); pill(c,40,1004)
    fin(out,ov,'Note-Thumbnail-A.jpg')
def B_():
    out=rays(CW*.36,CH*.62,(238,92,62),(250,138,84)); fallnotes(out,2,((110,520,.6,28),(1120,90,.55,-16),(1200,930,.6,20),(1865,120,.6,30),(300,960,.62,-14),(80,850,.5,60)))
    shadow(out,CW*.33,CH*.90,1050,90); fly(out,'loaf',CW*.33,CH*.66,.82,0,5,tint=(1.18,1.18,1.25))
    put(out,art('hero',850,956,(44,116,190)),CW*.812,CH*.60); put(out,art('ptag',760,300),CW*.40,CH*.80,6)
    def ov(c): c.save(); c.rotate(-2); otxt(c,'td',600,300,225,(24,92,150)); c.restore(); c.save(); c.translate(810,868); c.rotate(-6); tt(c,'te',22,36,106,(190,34,30)); c.restore(); pill(c,40,1004)
    fin(out,ov,'Note-Thumbnail-B.jpg')
A_(); B_()
