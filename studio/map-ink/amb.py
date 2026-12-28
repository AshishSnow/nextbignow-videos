"""watercolour + ambient light. amb.py -> style frames"""
import sys; fr=open('frame_n.py').read(); exec(fr[:fr.index('def scene_(t)')]); exec(src[src.index('def brand('):src.index('\n',src.index('def brand('))])
def rich(im,sat=1.38,con=1.16):
    """deeper pigment: more colour, darker darks"""
    f=im.astype(np.float32)/255; g=f@np.float32([.3,.59,.11]); f=g[...,None]+(f-g[...,None])*sat; return np.clip((f-.5)*con+.47,0,1)
def ambient(out,o,b0,amb=(.50,.47,.80),warm=(1.55,1.02,.52),R=2.6,boost=1.,sky=(.86,.52,.80),t=0.):
    """evening light: cool ambient everywhere, warm pools around every lamp, glow in the air"""
    sm=lambda a:cv2.resize(a,(CW//4,CH//4),interpolation=cv2.INTER_AREA); up=lambda a:cv2.resize(a,(CW,CH),interpolation=cv2.INTER_LINEAR)
    X,Y=sm(xx),sm(yy); Z=cv2.resize(o.z,(CW//4,CH//4),interpolation=cv2.INTER_NEAREST); L=np.zeros(X.shape,np.float32); G=np.zeros(X.shape,np.float32); f=33/36*CW
    for k,v in o.j.items():
        if not k.startswith('L_'): continue
        x,y,z=v[0]; q=.30 if k[2]=='b' else 1.; rr_=R*(.55 if q<1 else 1)*f/z; fl=1+.04*math.sin(t*7+x); d2=((X-x)**2+((Y-y)*.92)**2)/rr_**2; dz=np.exp(-((Z-z)/3.6)**2); L+=q*fl*np.exp(-d2*.75)*dz*1.15; G+=q*fl*(np.exp(-d2*2.6)*.34+np.exp(-d2*30)*.55)
    a=np.float32(amb)[None,None]*(1+.0*L[...,None]); lit=a+np.clip(L,0,1.35)[...,None]*np.float32(warm); lit=up(cv2.GaussianBlur(lit,(0,0),2)); f_=rich(out); al=(o.al.astype(np.float32)/255)[...,None]; vg=1-.0*xx
    skm=np.float32(sky)[None,None]*(1-.30*np.clip(1-yy/(CH*.45),0,1))[...,None]; lit=lit*al+skm*(1-al); r=f_*lit
    same=(np.abs(out.astype(np.int16)-b0.astype(np.int16)).max(2)<6); e=(((o.ix==4000)&same).astype(np.float32)); e=cv2.GaussianBlur(e,(0,0),.8)[...,None]; w=(((o.ix>=4100)&(o.ix<4300)&same).astype(np.float32))[...,None]; r=r*(1-e)+e*np.clip(f_*np.float32([1.25,1.05,.72])+.08,0,1); r=r*(1-w)+w*np.clip(f_*np.where((o.ix>=4200)[...,None],np.float32([2.15,1.55,.55]),np.float32([1.42,1.16,.62])),0,1)
    hal=up(cv2.GaussianBlur(cv2.resize(e[...,0],(CW//4,CH//4),interpolation=cv2.INTER_AREA),(0,0),11)); g=(up(G)*boost+hal*.55)[...,None]*np.float32([1.,.66,.26]); r=1-(1-np.clip(r,0,1))*(1-np.clip(g,0,.85))
    d=((xx-CW*.5)/(CW*.62))**2+((yy-CH*.54)/(CH*.68))**2; r*=(1-.42*np.clip(d-.45,0,1))[...,None]; return np.clip(r*255,0,255).astype(np.uint8)
def moths(c,t,pts,n=34,seed=2):
    r=np.random.default_rng(seed)
    for i in range(n): x,y=pts[i%len(pts)]; a=r.uniform(0,6.28); q=r.uniform(20,230); u=t*.25+r.random(); c.drawCircle(x+q*math.cos(a+u*.7),y+q*.7*math.sin(a+u),r.uniform(1.4,3.4),skia.Paint(AntiAlias=True,Color=skia.Color(255,226,150,int(r.uniform(70,190))),MaskFilter=BL(1.2)))
def place_(c,s):
    f=F('Bold',42); w=f.measureText(s)+52; c.save(); c.translate(W-84-w,78); c.rotate(1.4); r=skia.Rect.MakeXYWH(0,0,w,72); c.drawRect(r.makeOffset(6,8),P((18,12,28),.7)); c.drawRect(r,P((255,216,40))); p=P((24,12,36)); p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(5); c.drawRect(r,p); c.drawString(s,26,51,f,P((24,12,36))); c.restore()
def fin(out,o,t,title,cap,tag=None,n=34):
    im=cv2.resize(out,(W,H),interpolation=cv2.INTER_AREA); im=cv2.multiply(im,EDG,scale=1/255); im=cv2.blendLinear(im,WHT,EM,EM1); im=cv2.multiply(im,PAP,scale=1/255); a,s,c=sk(im); moths(c,t,[(v[0][0]/K,v[0][1]/K) for k,v in o.j.items() if k[:2]=='L_' and k[2]!='b'],n)
    title and title(c); tag and place_(c,tag)
    f=F('Bold',46); S=cap.split('|'); w=sum(f.measureText(q) for q in S); r=skia.Rect.MakeXYWH(960-w/2-34,944,w+68,84); c.drawRoundRect(r,16,16,P((18,12,28))); x=960-w/2
    for q_,q in enumerate(S): c.drawString(q,x,1002,f,P((255,216,60) if q_%2 else (255,255,255))); x+=f.measureText(q)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(63,59,F('Bold',22).measureText('OOPS MY BUSINESS')+44,48),24,24),P(CRM)); brand(c); s.flushAndSubmit(); return a
def a_mark(c,w,h,arg):
    fillp(c,poly((5,h*.16),(w*.5,5),(w-5,h*.14),(w-5,h*.88),(w*.5,h-h*.12),(5,h-5)),(160,206,140),4,True,.05); c.drawCircle(w*.5,h*.45,h*.27,P((240,246,214))); txt(c,'M',w*.5,h*.59,h*.38,(40,96,56))
ART['mark']=a_mark
def notesfly(out,L,k='note'):
    for x,y,r,s in L: put(out,art(k,150,84),x,y,r,s)
def title2(c):
    R_=[(9*math.cos(q),9*math.sin(q),0) for q in np.arange(0,6.28,.39)]
    for dx,dy,k in R_+[(6,14,0),(0,0,1)]: (tt(c,'na',800+dx,148+dy,84,(255,255,255) if k else (24,12,36)),tt(c,'nb',800+dx,284+dy,122,(255,216,40) if k else (24,12,36)))
def gully(t):
    o=lay('gully'); out=base('gully',t); b0=out.copy(); b1=out.copy()
    bust(out,o,'ch',3,0,-.6,None,t,1.02)
    for i,(k,ps_,it) in enumerate(((6,'hold',None),(1,'up',None),(3,'up',None),(5,'hold',None),(2,'up',None),(4,'stand',None),(0,'hold',None),(1,'stand',None),(2,'stand',None))): man(out,o,f'g{i}',k,0,1,False,ps_,it)
    notesfly(out,[(o.j[k][0][0]+(o.j[k][0][1]-o.j[k][1][1])*.24,o.j[k][0][1]-(o.j[k][0][1]-o.j[k][1][1])*.66,-12,.36) for k in('g0','g3','g6')]); r=np.random.default_rng(5); notesfly(out,[(o.j[f'g{i%6}'][1][0]+r.uniform(-60,70),o.j[f'g{i%6}'][1][1]-r.uniform(20,190),r.uniform(-50,50),r.uniform(.34,.52)) for i in range(11)])
    out=ambient(out,o,b0,t=t); onq(out,o,'s',1000,190,(('CHACHA BREAD WALE',116,136,(96,8,20),'Bold','c',.97),)); onq(out,o,'b',540,250,(('1 BREAD',96,102,(40,14,24),'Bold'),('₹1,000',148,226,(176,8,20),'Bold'))); return fin(out,o,t,title2,'Note das guna ho gaye. |Bread wahi das.')
def berlin(t):
    o=lay('berlin'); out=base('berlin',t); b0=out.copy(); man(out,o,'w1',4,.2,-1,False,'walk'); man(out,o,'w2',2,.6,1,False,'walk'); man(out,o,'w3',5,0,1,False,'stand'); man(out,o,'ow',0,0,1,False,'up'); man(out,o,'th',2,.2,1,False,'push')
    r=np.random.default_rng(3); x,y,_=o.j['th'][1]; notesfly(out,[(x-330+i*36+r.uniform(-20,20),y+20-75*math.sin(math.pi*(i+.5)/9)+r.uniform(-25,25),r.uniform(-60,60),r.uniform(.36,.6)) for i in range(9)],'mark')
    out=ambient(out,o,b0,amb=(.50,.50,.80),t=t); onq(out,o,'s',900,190,(('BÄCKEREI',138,144,(96,8,20),'Bold'),)); return fin(out,o,t,None,'Chor saare note chhod gaya, |aur thela le gaya!','Germany, 1923')
if __name__=='__main__':
    for n,f in(('A',gully),('B',berlin)): cv2.imwrite(f'Note-Style-Night-{n}.jpg',cv2.cvtColor(f(0.),cv2.COLOR_RGBA2BGR),[1,95])
