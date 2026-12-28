exec(open('t.py').read().split("cv2.imwrite")[0])
W2,H2=2560,1440; EM2=cv2.resize(EM,(W2,H2)); ED2=cv2.resize(EDG,(W2,H2)); PA2=np.clip(paper(H2,W2,1),0,255).astype(np.uint8); WH2=np.full((H2,W2,3),255,np.uint8)
def mapphone(c,x,y,s,r=0,jam=True,t=0):
    G(c,x,y,s,r); TW.box(-190,-340,380,680,(40,38,48),16,54,False); p=skia.Path().addRRect(skia.RRect.MakeRectXY(R(-164,-308,328,616),30,30)); c.save(); c.clipPath(p,True); c.drawRect(R(-170,-310,340,620),P((226,238,214)))
    for bx,by,bw,bh,cl in((-150,-290,120,150,(250,232,190)),(60,-300,130,130,(198,226,240)),(-160,-60,110,170,(214,232,190)),(70,-80,120,150,(250,232,190)),(-150,190,130,130,(198,226,240)),(80,170,110,150,(190,224,170))): c.drawRRect(skia.RRect.MakeRectXY(R(bx,by,bw,bh),12,12),P(cl))
    wl=lambda pts,w,col:c.drawPath(TW.sm(pts,False),skia.Paint(AntiAlias=True,Color=skia.Color(*col),Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap))
    wl([(-200,-110),(0,-100),(200,-120)],40,(255,255,255)); wl([(-200,150),(0,140),(200,150)],40,(255,255,255)); M=[(20,330),(10,180),(24,20),(-6,-140),(14,-330)]; wl(M,64,(255,255,255)); wl(M,44,(90,200,110)); jam and wl([(12,150),(24,20),(-2,-110)],46,(214,28,36))
    c.drawCircle(18,96,42,P((255,255,255))); c.drawCircle(18,96,31,P((50,120,240))); c.drawCircle(18,96,42,TW.ln(6)); c.restore(); c.drawPath(p,TW.ln(8)); c.restore()
def pin(c,x,y,s): G(c,x,y,s); TW.shp(TW.sm([(-60,-150),(0,-190),(60,-150),(66,-90),(0,0),(-66,-90)]),(226,50,44),11,-10,-10); c.drawCircle(0,-118,26,P((255,252,240))); c.drawCircle(0,-118,26,TW.ln(8)); c.restore()
def phones(c,x,y,s,rows=(6,5,4)):
    G(c,x,y,s); r=np.random.default_rng(5)
    for j,n in reversed(list(enumerate(rows))):
        for i in range(n):
            xx=-(n-1)*41+i*82-2; yy=-372-j*92; c.save(); c.translate(xx,yy); c.rotate(r.uniform(-9,9)); TW.box(-37,-70,74,140,(40,38,50),7,14,False); c.drawRRect(skia.RRect.MakeRectXY(R(-28,-58,56,116),7,7),P((226,238,214))); c.drawRect(R(-28,-20,56,13),P((255,255,255))); c.drawLine(4,58,-4,-58,skia.Paint(AntiAlias=True,Color=skia.Color(214,28,36),StrokeWidth=13)); c.drawCircle(1,18,9,P((50,120,240))); c.restore()
    c.restore()
def done(im,cap,tag,title=None,edge=True):
    im=cv2.resize(im,(W2,H2),interpolation=cv2.INTER_LANCZOS4)
    if edge: im=cv2.multiply(im,ED2,scale=1/255); im=cv2.blendLinear(im,WH2,EM2,1-EM2); im=cv2.multiply(im,PA2,scale=1/255)
    s_,s,c=sk(im); TW.use(c); c.scale(W2/1920,W2/1920)
    title and title(c); tag and place_(c,tag)
    if cap:
        f=F('Bold',46); S=cap.split('|'); w_=sum(f.measureText(q) for q in S); c.drawRoundRect(R(960-w_/2-34,944,w_+68,84),16,16,P((18,12,28))); x=960-w_/2
        for i,q in enumerate(S): c.drawString(q,x,1002,f,P(YEL if i%2 else (255,255,255))); x+=f.measureText(q)
    c.drawRRect(skia.RRect.MakeRectXY(R(63,59,F('Bold',22).measureText('OOPS MY BUSINESS')+44,48),24,24),P(CRM)); brand(c); s.flushAndSubmit(); return cv2.cvtColor(s_,cv2.COLOR_RGBA2BGR)
def out2(c,n,x,y,h,col,e=9):
    for dx,dy,q in [(e*math.cos(a),e*math.sin(a),0) for a in np.arange(0,6.28,.3)]+[(e*.6,e*1.5,0),(0,0,1)]: tt(c,n,x+dx,y+dy,h,col if q else (24,12,36))
def A_(dy=0,x=690,s=.68):
    k=s/.68; tx,ty,ts=x+420*k,1080+dy,1.18*k; im=shadow(BG('rd'),[(x+10,1070+dy,300),(tx+20,1070+dy,520)],.45); im=post(im,lambda c:phones(c,tx,ty,ts))
    def f(c): P1('raju',x,1075+dy,s,1.3,eyes='big',look=(.8,-.3),brow=-.1,mouth='grin',walk=.12,hands=((130,905),(290,960)),tilt=4,blink=False); thela(c,tx,ty,ts,False)
    return fig(im,f,(1,int(dy)),'noon',(1500,-200),1700)
cv('dulha','kisan',top=(250,226,170),cap=(214,40,60),leg=(250,226,170))
def B_():
    im=BG('jn')
    def f(c):
        ks=['uncle','aunty','boy','girl','u3','a2','u2','g2','b2','k2','a2','b3']; r=np.random.default_rng(7)
        for row,(y,s,n,x0,x1) in enumerate(((760,.26,9,560,1560),(850,.32,8,470,1650),(960,.40,6,560,1800))):
            for i in range(n):
                x=x0+(x1-x0)*i/(n-1)+r.uniform(-20,20); k=ks[(i*5+row*3)%12]; j=abs(math.sin(i*1.9+row))*26; up=(i+row)%2
                P1(k,x,y-j,s,i+row*1.3,eyes='dot',look=(r.uniform(-.6,.6),0),mouth='grin' if i%3 else 'open',hands=((-270,600),(280,560)) if up else ((-250,1000),(300,640)),tilt=(-1)**i*6,blink=False)
                xx=x+(280*s if up else 300*s); yy=y-j-(1290-(560 if up else 640))*s; TW.box(xx-42*s,yy-78*s,84*s,156*s,(44,42,54),5,5,False); TW.box(xx-30*s,yy-63*s,60*s,126*s,(150,220,255),2,3,False)
        def mala():
            for i in range(15): u=-1+2*i/14; c.drawCircle(150*u,850+210*(1-u*u),30,P((255,150,40) if i%2 else (255,206,60))); c.drawCircle(150*u,850+210*(1-u*u),30,TW.ln(6))
        P1('dulha',1130,1080,.62,2.,eyes='dot',look=(0,0),mouth='grin',hands=((-280,560),(280,560)),front=mala,blink=False)
    im=shadow(im,[(1130,1080,240)],.45); im=fig(im,f,(2,0),'dusk',(600,300),1500)
    return fig(im,lambda c:P1('raju',420,1400,.92,1.1,eyes='big',look=(.8,-.1),brow=-.7,mouth='O',hands=((-190,700),(190,700)),legs=False,blink=False),(2,1),'dusk',(1100,300),1100)
if __name__=='__main__':
    im=A_(); a=post(im,lambda c:mapphone(c,1770,640,1.12,6)); cv2.imwrite('Map-Style-Frame-A.jpg',done(a,'Sadak khaali hai. |Phir bhi map laal!',None),[1,95])
    m=post(B_(),lambda c:mapphone(c,1830,660,.92,7)); cv2.imwrite('Map-Style-Frame-B.jpg',done(m,'Wo traffic nahi tha. |Baraat thi!','Raat 8 baje'),[1,95])
    def ti(c): out2(c,'m1',650,186,142,(255,255,255),13); out2(c,'m2',650,412,172,(255,216,40),14)
    a=A_(78,560,.66); a=post(a,lambda c:mapphone(c,1730,620,1.42,6)); brand0=brand; brand=lambda c:None; P0=CRM
    im=cv2.resize(a,(W2,H2),interpolation=cv2.INTER_LANCZOS4); s_,s,c=sk(im); TW.use(c); c.scale(W2/1920,W2/1920); ti(c); f=F('Bold',30); q='OOPS MY BUSINESS'; w=f.measureText(q); c.drawRRect(skia.RRect.MakeRectXY(R(36,1000,w+44,52),26,26),P(INK)); c.drawString(q,58,1037,f,P(CRM)); s.flushAndSubmit(); cv2.imwrite('Map-Thumbnail-YouTube.jpg',cv2.cvtColor(s_,cv2.COLOR_RGBA2BGR),[1,94])
    # vertical cover
    bgv=PLT('rd'); CW,CH=1188,2112; yy,xx=np.mgrid[0:CH,0:CW].astype(np.float32); bg=cv2.resize(bgv[:,722:722+668],(CW,CH),interpolation=cv2.INTER_CUBIC); _F.clear(); bg=(bg*1.0).astype(np.uint8)
    bg=post(bg,lambda c:phones(c,800,1790,1.12)); 
    bg=fig(bg,lambda c:(P1('raju',330,1800,.66,1.3,eyes='big',look=(.7,-.6),brow=-.1,mouth='grin',walk=.12,hands=((130,905),(290,960)),tilt=4,blink=False),thela(c,740,1800,1.12,False)),(9,0),'noon',(900,-200),2400)
    bg=post(bg,lambda c:(mapphone(c,860,1010,.0001),None)); v=cv2.resize(bg,(1080,1920),interpolation=cv2.INTER_AREA); s_,s,c=sk(v); TW.use(c); c.drawRect(R(0,0,1080,900),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,0),(0,900)],[skia.Color(16,40,90,170),skia.Color(16,40,90,0)])))
    out2(c,'m1',540,540,128,(255,255,255),12); out2(c,'m2',540,782,172,(255,216,40),14); f=F('Bold',30); q='OOPS MY BUSINESS'; w=f.measureText(q); c.drawRRect(skia.RRect.MakeRectXY(R(540-w/2-24,1616,w+48,52),26,26),P(INK)); c.drawString(q,540-w/2,1653,f,P(CRM)); s.flushAndSubmit(); cv2.imwrite('Map-Cover-Instagram.jpg',cv2.cvtColor(s_,cv2.COLOR_RGBA2BGR),[1,95])
