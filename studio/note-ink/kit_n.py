"""plates, cast, props, camera for the note film"""
import paint,functools; paint.noise=functools.lru_cache(maxsize=80)(paint.noise)
import sys,os,json; ARG=sys.argv[:]; exec(open('close.py').read().split("if __name__=='__main__':\n    class")[0]); import subprocess
noise=paint.noise; P=lambda c,a=1:skia.Paint(AntiAlias=True,Color=skia.Color(*[int(q) for q in c[:3]],int(255*min(1.,max(0.,a))))); R=skia.Rect.MakeXYWH; TW=toon; DK_=(40,14,24); RED=(176,8,20); YEL=(255,206,40); WHT_=(255,250,232); GRNN=(26,120,60)
spring=lambda x,f=2.2,d=4.5:1-math.exp(-d*max(0,x))*math.cos(2*math.pi*f*max(0,x)) if x>0 else 0.
hold=lambda t:int(t*12+1e-6)/12
def squash(c,x,y,k): c.translate(x,y); c.scale(1+k*.6,1-k); c.translate(-x,-y)
C_=TW.CAST
def cv(n,o,**k): C_[n]=dict(C_[o],**k)
cv('a2','aunty',top=(60,150,96),leg=(60,150,96)); cv('u2','uncle',top=(120,170,220),leg=(60,64,96)); cv('b2','boy',top=(120,90,190),cap=(230,170,50)); cv('g2','girl',top=(236,120,70),hc=(40,28,30)); cv('k2','kisan',cap=(60,140,170)); cv('clerk','uncle',top=(250,250,246),leg=(50,54,84)); cv('rajuc','raju',apron=1); cv('b3','boy',top=(236,196,70),cap=(200,60,60),sk=(236,186,140)); cv('u3','uncle',top=(214,110,90),sk=(206,146,104)); cv('ger','uncle',top=(86,96,120),leg=(60,58,70),sk=(246,206,170))
# ------------------------------------------------ plates
def seed_sky(mode,hz=.62): return skyl(mode,hz,9)
def day(out,o,tint=(1.04,1.0,.92),sun=None,glow=(1.,.86,.55),g=.30,sat=1.30,con=1.10):
    f=rich(out,sat,con)*np.float32(tint)
    if sun:
        d=((xx-sun[0])**2+(yy-sun[1])**2)/sun[2]**2; h=np.exp(-d)[...,None]*np.float32(glow)*g; f=1-(1-np.clip(f,0,1))*(1-np.clip(h,0,.9))
    v=((xx-CW*.5)/(CW*.62))**2+((yy-CH*.52)/(CH*.70))**2; f=f*(1-.26*np.clip(v-.5,0,1))[...,None]; return np.clip(f*255,0,255).astype(np.uint8)
def shaft(im,x0,y0,x1,y1,w0,w1,a=.22,col=(255,236,180)):
    m=np.zeros((CH//4,CW//4),np.float32); q=np.int32([[x0/4,y0/4],[(x0+w0)/4,y0/4],[(x1+w1)/4,y1/4],[x1/4,y1/4]]); cv2.fillPoly(m,[q],1.); m=cv2.resize(cv2.GaussianBlur(m,(0,0),12),(CW,CH))[...,None]*a; return np.clip(im*(1-m)+np.float32(col)*m,0,255).astype(np.uint8)
def glass(o,out,col=(150,196,222)):
    m=cv2.GaussianBlur((o.ix==4000).astype(np.float32),(0,0),.7)[...,None]; g=out.astype(np.float32).mean(2,keepdims=True)/215; return np.clip(out*(1-m)+m*np.float32(col)*g,0,255).astype(np.uint8)
def _gully(n,mode):
    o=lay(n)
    if mode in('dusk','night'):
        out=base(n,0.); b0=out.copy(); out=ambient(out,o,b0,**(dict(amb=(.52,.48,.80)) if mode=='dusk' else dict(amb=(.40,.38,.74),sky=(.50,.36,.72))))
    else:
        out=glass(o,base(n,0.,skyl(dict(morn='morn',noon='day',rise='dusk')[mode],.62,9 if mode!='rise' else 14))); q=cv2.GaussianBlur(((o.ix>=4200)&(o.ix<4300)).astype(np.float32),(0,0),1)[...,None]; w=((o.ix==4100).astype(np.float32))[...,None]; out=np.clip(out*(1+q*np.float32([1.0,.55,-.1])+w*np.float32([.42,.24,-.05])),0,255).astype(np.uint8); out=day(out,o,*{'morn':((1.08,1.0,.86),(250,150,900),(1.,.82,.45),.30),'noon':((1.02,1.02,.98),(1000,-300,900),(1.,.95,.8),.22),'rise':((1.14,.94,.80),(700,420,820),(1.,.66,.36),.40)}[mode])
    onq(out,o,'s',1000,190,(('CHACHA BREAD WALE',116,136,(96,8,20),'Bold','c',.97),)); return out
def _room(n,**k): o=lay(n); return day(base(n,0.),o,**k)
def _berlin(mode='dusk'):
    o=lay('berlinb'); out=base('berlinb',0.); b0=out.copy(); out=ambient(out,o,b0,amb=(.50,.50,.80) if mode=='dusk' else (.64,.50,.62),sky=(.86,.52,.80) if mode=='dusk' else (1.,.72,.62)); onq(out,o,'s',900,190,(('BÄCKEREI' if mode=='dusk' else 'KÁVÉHÁZ',138,144,(96,8,20),'Bold'),)); return out
MK=dict(gm=lambda:_gully('gully','morn'),gn=lambda:_gully('gully','noon'),gke=lambda:_gully('gullyk','noon'),gd=lambda:_gully('gully','dusk'),gkn=lambda:_gully('gullyk','night'),gr=lambda:_gully('gully','rise'),berlin=lambda:_berlin(),buda=lambda:_berlin('b'),
 bed=lambda:shaft(_room('bed',tint=(1.08,1.,.88),sun=(1430,480,620),g=.5),1300,380,700,1188,340,620,.26),kit=lambda:shaft(_room('kitchen',tint=(1.05,1.02,.92),sun=(560,500,600),g=.42),440,420,760,1188,300,560,.22),bank=lambda:_room('bank',tint=(1.02,.98,.92),sun=(1056,60,900),g=.34),
 alm=lambda:_room('almari',tint=(.98,.86,.84),sun=(960,60,820),glow=(1.,.72,.40),g=.42),bak=lambda:_room('bakery',tint=(1.06,.96,.84),sun=(1600,700,700),glow=(1.,.58,.24),g=.62),bedn=lambda:_room('bed',tint=(.50,.50,.86),sun=(1430,480,500),glow=(.5,.6,1.),g=.22))
_P={}
def PLT(n):
    if n not in _P:
        f=f'work/pl_{n}.npy'
        if not os.path.exists(f): np.save(f,MK[n]())
        _P[n]=np.load(f)
    return _P[n]
_CR={}
def crop(im,cx,cy,z,blur=0):
    w,h=CW/z,CH/z; cx=min(max(cx,w/2),CW-w/2); cy=min(max(cy,h/2),CH-h/2); M=np.float32([[z,0,CW/2-cx*z],[0,z,CH/2-cy*z]]); r=cv2.warpAffine(im,M,(CW,CH),flags=cv2.INTER_CUBIC if z>1.3 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); return cv2.GaussianBlur(r,(0,0),blur) if blur else r
def BG(n,cx=1056,cy=594,z=1.,blur=0,sign=None):
    sign=sign or dict(gm=('1 BREAD','₹100'),gn=('1 BREAD','₹2 LAKH'),gke=('BREAD','KHATAM'),gd=('1 BREAD','₹5 LAKH'),gkn=('1 BREAD','₹90 LAKH'),gr=('1 BREAD','₹1 CRORE')).get(n); k=(n,cx,cy,z,blur,sign)
    if k not in _CR:
        im=PLT(n)
        if sign: im=im.copy(); onq(im,lay('gully'),'b',540,250,((sign[0],96,102,DK_,'Bold'),(sign[1],140,224,RED,'Bold')))
        if len(_CR)>14: _CR.pop(next(iter(_CR)))
        _CR[k]=crop(im,cx,cy,z,blur)
    return _CR[k]
# ------------------------------------------------ painted figures
LT_=dict(day=((.86,.82,.86),(.42,.30,.14)),noon=((.98,.96,.96),(.16,.12,.06)),dusk=((.64,.58,.86),(.98,.66,.34)),night=((.58,.52,.82),(1.12,.74,.36)),rise=((.84,.70,.78),(.60,.34,.14)),room=((.90,.84,.84),(.32,.22,.10)),lamp=((.74,.62,.72),(.66,.44,.22)),fire=((.78,.62,.66),(.80,.44,.16)),dim=((.44,.42,.72),(.30,.22,.20)))
_F={}
def fig(im,draw,key,L='day',src=(1500,200),R_=1000,sh=.34,fl=1.):
    if _F.get('k')!=key:
        rgb,al=paintfig(draw,5+int(key[-1])%3); a,w=LT_[L] if isinstance(L,str) else L; r=light(rgb,al,src[0],src[1],a,tuple(q*fl for q in w),R_); s=cv2.resize(cv2.GaussianBlur(cv2.resize(np.roll(al,14,1).astype(np.float32),(CW//4,CH//4)),(0,0),5),(CW,CH)); _F.update(k=key,r=r.astype(np.float32),a=al.astype(np.float32)[...,None],s=s[...,None])
    q=im*(1-_F['s']*sh); a=_F['a']; return np.clip(q*(1-a)+_F['r']*a,0,255).astype(np.uint8)
def post(im,f):
    a,s,c=sk(im); TW.use(c); f(c); return unsk(a,s)
def shadow(im,L,op=.42):
    m=np.zeros((CH//2,CW//2),np.uint8); [cv2.ellipse(m,(int(x/2),int(y/2)),(int(w/2),int(w/11)),0,0,360,255,-1) for x,y,w in L]; m=cv2.resize(cv2.GaussianBlur(m,(0,0),4),(CW,CH)).astype(np.float32)[...,None]/255*op; return (im*(1-m)+m*np.float32([44,26,60])).astype(np.uint8)
def P1(kind,x,y,s,t,**k): TW.person(kind,x,y,s,t,**k)
# ------------------------------------------------ props (drawn on toon canvas)
def T_(s,x,y,z,col=DK_,mw=9e9,al='c'): TW.text(s,x,y,z,col,'Bold',mw,al)
def cash(t=0,n=9,s=1.25,fall=None,x0=-190,y0=1120):
    for i in range(n):
        x,y,r=x0+(i%4)*120+(i//4)*40,y0-(i//4)*66,(-1)**i*5
        if fall is not None:
            u=fall-(n-1-i)*.10
            if u>0: x+=(-1)**i*(60+22*i)*u*1.6; y+=-190*u+1500*u*u; r+=(-1)**i*260*u
        if y<1900: TW.bundle(x,y,r,s)
def G(c,x,y,s,r=0,sx=1.): c.save(); c.translate(x,y); c.rotate(r); c.scale(s*sx,s)
def phone(c,x,y,s,r=0,k=1.):
    G(c,x,y,s*max(.01,k),r); TW.box(-120,-210,240,420,(44,42,52),12,34,False); TW.box(-100,-184,200,368,(246,250,244),6,14,False); T_('BANK',0,-116,38,(60,110,190)); T_('+₹1',0,0,92,(20,130,60)); T_('CRORE',0,66,56,(20,130,60)); c.drawCircle(0,132,28,FL((60,170,90))) if 0 else c.drawCircle(0,132,28,P((60,170,90))); q=TW.ln(9,(255,255,255)); c.drawPath(TW.sm([(-13,132),(-3,143),(15,120)],False),q); c.restore()
def cup(c,x,y,s,t=0,lvl=1.):
    G(c,x,y,s); TW.shp(TW.sm([(118,-60),(196,-70),(206,30),(110,50),(112,20),(164,8),(160,-34),(116,-28)]),(236,232,222),10,-6,-6); TW.shp(TW.poly((-130,-110),(130,-110),(98,110),(-98,110)),(250,246,236),12,-26,-6); c.drawOval(R(-128,-134,256,50),P((176,108,60))); c.drawOval(R(-128,-134,256,50),TW.ln(11)); TW.shp(TW.poly((-122,-52),(122,-52),(116,-14),(-116,-14)),(214,70,60),7,sh=False); TW.shp(TW.sm([(-190,120),(0,104),(190,120),(140,150),(-140,150)]),(250,246,236),10,-8,-8); c.restore()
def steam(c,x,y,s,t,a=150):
    for i in(-1,0,1):
        p=skia.Path(); p.moveTo(x+i*56*s,y); q=TW.sm([(x+i*56*s+16*s*math.sin(j*1.2+t*3+i),y-j*30*s) for j in range(7)],False); k=skia.Paint(AntiAlias=True,Color=skia.Color(255,255,255,a),Style=skia.Paint.kStroke_Style,StrokeWidth=13*s,StrokeCap=skia.Paint.kRound_Cap,MaskFilter=BL(5)); c.drawPath(q,k)
def token(c,x,y,s,ph=0.,face='TOKEN'):
    k=math.cos(ph); G(c,x,y,s,0,max(.05,abs(k)))
    c.drawCircle(10,12,150,P((120,70,20))); c.drawCircle(0,0,150,P((255,200,60))); c.drawCircle(0,0,150,TW.ln(12)); c.drawCircle(0,0,116,TW.ln(7,(190,120,30))); T_(face,0,24,64 if len(face)>3 else 110,(120,60,16),190); c.restore()
def bnote(c,x,y,s,r=0,l1='₹500',col=(150,208,140),w=460,h=220,sx=1.,z=110):
    G(c,x,y,s,r,sx); TW.box(-w/2,-h/2,w,h,col,11,10); c.drawRRect(skia.RRect.MakeRectXY(R(-w/2+20,-h/2+20,w-40,h-40),8,8),TW.ln(5,(62,120,70))); T_(l1,0,z*.36,z,(30,86,50),w-70); [c.drawCircle(q*(w/2-46),-h/2+48,14,P((62,120,70))) for q in(-1,1)]; c.restore()
def pboard(c,x,y,s,l1,l2,col=RED,sy=1.,w=560,h=250,r=0,k2=None):
    G(c,x,y,s,r); c.scale(1,max(.04,abs(sy))); c.drawRRect(skia.RRect.MakeRectXY(R(-w/2+8,-h/2+14,w,h),16,16),P((40,14,24),.35)); TW.box(-w/2,-h/2,w,h,WHT_,12,16); T_(l1,0,-h*.14,h*.25,DK_,w-50); T_(l2,0,h*.32,h*.44,col,w-44); c.restore()
def loaf(x,y,s,r=0): TW.bread(x,y,s,r,11)
def bub(c,s,x,y,z=62,tail=(0,90),col=(255,255,255),k=1.): k>.02 and TW.speech(s,x,y,z,tail,col,k=k)
def clock(c,x,y,r,hh,mm,bell=False,t=0):
    c.save(); c.translate(x+(7*math.sin(t*70) if bell else 0),y); 
    if True: [TW.shp(skia.Path().addCircle(q*r*.62,-r*.86,r*.34),(236,90,70),9,-6,-6) for q in(-1,1)]; [TW.limb([(q*r*.5,r*.8),(q*r*.72,r*1.16)],r*.14,(60,56,70),7) for q in(-1,1)]
    TW.shp(skia.Path().addCircle(0,0,r),(236,90,70),11,-r*.12,-r*.1); c.drawCircle(0,0,r*.80,P((255,252,240))); c.drawCircle(0,0,r*.80,TW.ln(7)); [c.drawLine(r*.66*math.sin(a),-r*.66*math.cos(a),r*.74*math.sin(a),-r*.74*math.cos(a),TW.ln(6)) for a in np.arange(0,6.28,math.pi/6)]
    a=(hh%12+mm/60)*math.pi/6; b=mm*math.pi/30; c.drawLine(0,0,r*.40*math.sin(a),-r*.40*math.cos(a),TW.ln(r*.10)); c.drawLine(0,0,r*.60*math.sin(b),-r*.60*math.cos(b),TW.ln(r*.07,(200,40,40))); c.drawCircle(0,0,r*.07,P(DK_)); c.restore()
def cow(c,x,y,s,t):
    G(c,x,y,s,3*math.sin(t*2)); W_=(250,246,238)
    [TW.shp(TW.sm([(q*96,-150),(q*170,-240),(q*150,-150),(q*110,-112)]),(236,214,170),9,-5,-5) for q in(-1,1)]; [TW.shp(TW.sm([(q*120,-90),(q*230,-120),(q*236,-60),(q*140,-34)]),(120,84,70),10,-8,-6) for q in(-1,1)]
    TW.shp(TW.sm([(-130,-140),(0,-170),(130,-140),(126,20),(90,130),(0,160),(-90,130),(-126,20)]),W_,12,-24,-16); TW.shp(TW.sm([(20,-160),(126,-136),(122,-20),(60,-30)]),(120,84,70),0.1,sh=False); TW.shp(TW.sm([(-110,60),(0,30),(110,60),(100,140),(0,176),(-100,140)]),(244,170,160),10,-10,-10)
    for q in(-1,1): c.drawOval(R(q*62-30,-90,60,70),P((255,255,250))); c.drawOval(R(q*62-30,-90,60,70),TW.ln(8)); c.drawCircle(q*62+8,-52+4*math.sin(t*3),12,P(DK_)); c.drawOval(R(q*40-10,80,20,26),P((120,60,60)))
    c.drawPath(TW.sm([(-34,136),(0,146),(34,136)],False),TW.ln(7)); c.restore()
def thela(c,x,y,s,full=True,r=0,w=0,n=4):
    G(c,x,y,s,r); TW.limb([(-430,-250),(-180,-170),(210,-70)],26,(190,126,76),8); TW.limb([(-120,-150),(-140,0)],22,(150,96,60),8)
    if full: [TW.bundle(-150+i*100+(j%2)*30,-330-j*56,(-1)**(i+j)*4,.8) for j in range(n) for i in range(n-j)]
    TW.shp(TW.poly((-260,-320),(250,-320),(150,-140),(-160,-140)),(214,58,50),11); c.drawCircle(225,-62,62,P((60,56,68))); c.drawCircle(225,-62,62,TW.ln(10)); [c.drawLine(225-46*math.cos(w+a),-62-46*math.sin(w+a),225+46*math.cos(w+a),-62+46*math.sin(w+a),TW.ln(8,(200,190,180))) for a in(0,math.pi/2)]; c.restore()
def machine(c,x,y,s,t,speed=1.,calm=False):
    j=(0 if calm else 5)*math.sin(t*46); G(c,x+j,y-abs(j)*.6,s); col=(86,150,170) if not calm else (110,130,190)
    TW.box(-420,-40,840,300,col,13,20); TW.box(-420,-300,170,300,col,12,16); TW.box(250,-300,170,300,col,12,16); TW.box(-440,-350,880,80,(60,96,120),12,14); [TW.box(q,260,90,60,(60,56,70),10,8) for q in(-380,290)]
    for i,yy_ in enumerate((-200,-110)):
        TW.box(-255,yy_-42,510,84,((214,220,226),(236,186,80))[i],11,40); a=t*9*speed*(1 if i else -1); [c.drawLine(-225+((k*64+a*22)%450),yy_-36,-225+((k*64+a*22)%450),yy_+36,TW.ln(6,(120,120,130) if i==0 else (170,110,40))) for k in range(7)]
    TW.box(-200,60,400,120,(44,42,52),11,14); T_('NOTE',0,140,72,(255,214,60)); c.drawCircle(330,60,40,P((236,60,50) if not calm else (60,170,90))); c.drawCircle(330,60,40,TW.ln(10)); a=t*6*speed; TW.limb([(-335,60),(-335+70*math.cos(a),60+70*math.sin(a))],22,(236,186,80),8); c.drawCircle(-335,60,22,P((60,56,70))); c.restore()
def vada(c,x,y,s):
    G(c,x,y,s); TW.shp(TW.sm([(-150,30),(-160,90),(-60,120),(60,120),(160,90),(150,30)]),(232,170,96),11,-14,-16); TW.shp(TW.sm([(-168,10),(-90,-20),(0,14),(90,-20),(168,10),(150,46),(0,54),(-150,46)]),(96,170,70),9,-6,-6); TW.shp(TW.sm([(-128,-6),(-110,-60),(0,-84),(110,-60),(128,-6),(0,26)]),(236,150,50),10,-10,-12); TW.shp(TW.sm([(-160,-40),(-140,-120),(0,-164),(140,-120),(160,-40),(0,-66)]),(240,184,110),12,-20,-20); [c.drawOval(R(a,b,16,9),P((255,240,206))) for a,b in((-70,-122),(-20,-140),(40,-126),(80,-104),(0,-108))]; c.restore()
def ghost(c,x,y,s,t,wink=False):
    G(c,x,y,s,4*math.sin(t*1.6)); q=[(math.sin(t*2.2+i)*14) for i in range(6)]
    TW.shp(TW.sm([(-190,40),(-200,-140),(-120,-270),(0,-310),(120,-270),(200,-140),(190,40),(230+q[0],190),(130,170+q[1]),(80,260+q[2]),(0,190+q[3]),(-80,270+q[4]),(-130,170),(-230+q[5],190)]),(120,86,176),13,-44,-26)
    TW.shp(TW.sm([(-186,-150),(0,-176),(186,-150),(180,-60),(50,-40),(0,-76),(-50,-40),(-180,-60)]),(38,30,58),8,sh=False)
    for e in(-1,1):
        if wink and e>0: c.drawPath(TW.sm([(46,-104),(78,-88),(110,-104)],False),TW.ln(11,(255,250,240))); continue
        c.drawOval(R(e*78-36,-142,72,80),P((255,250,240))); c.drawCircle(e*78+12,-98,14,P(DK_))
    m=TW.sm([(-90,0),(0,24),(90,-4),(64,60),(0,78),(-66,56)]); c.drawPath(m,P((255,253,246))); c.drawPath(m,TW.ln(9)); [c.drawLine(w_,4,w_+4,72,TW.ln(5)) for w_ in(-46,-8,34)]; T_('%',0,170,120,(255,214,60)); c.restore()
def bulb(c,x,y,s,on=1.):
    if on>0: c.drawCircle(x,y,210*s*on,skia.Paint(AntiAlias=True,Color=skia.Color(255,226,110,120),MaskFilter=BL(50*s)))
    G(c,x,y,s); TW.shp(TW.sm([(-80,-20),(-60,-96),(0,-124),(60,-96),(80,-20),(40,50),(36,84),(-36,84),(-40,50)]),(255,226,90) if on>.3 else (226,230,236),11,-14,-12); TW.box(-34,84,68,46,(150,150,160),9,8); c.drawPath(TW.sm([(-24,40),(-14,-10),(0,16),(14,-10),(24,40)],False),TW.ln(7,(214,130,30))); c.restore()
def rain(im,t,n,seed=1,s=(.7,1.4),x=(0,CW),top=-80,v=420,k='note'):
    r=np.random.default_rng(seed)
    for i in range(n): u=r.random()*3.2; q=(t+u)%3.2; X=r.uniform(*x); z=r.uniform(*s); vy=v*z*r.uniform(.8,1.1); put(im,art(k,150,84),X+50*math.sin(t*2+i),top+q*vy,r.uniform(-50,50)+30*math.sin(t*3+i),round(z,1))
    return im
def rays(c,x,y,t,col=(255,236,150),a=70,n=14):
    for i in range(n): b=i*2*math.pi/n+t*.25; p=TW.poly((x,y),(x+2400*math.cos(b),y+2400*math.sin(b)),(x+2400*math.cos(b+.16),y+2400*math.sin(b+.16))); c.drawPath(p,P(col,a/255))
def lac(v):
    s=str(int(v)); 
    if len(s)<=3: return s
    h,t_=s[:-3],s[-3:]; q=[]
    while len(h)>2: q.insert(0,h[-2:]); h=h[:-2]
    return ','.join(([h] if h else [])+q+[t_])
