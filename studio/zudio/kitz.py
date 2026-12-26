"""Zudio props: T-shirts, racks, shops with flipping signs and shutters, the long price tag, scissors."""
from kit3d import *
import kit3d as Z, pk_kit as Q
TCOL=('red','blue','yel')
def sp(c,n,x,y,w,rot=0,a=1,sh=True):
    if a<=0 or w<1: return
    if sh: i,p=im_sh(n,8,24,18,.40)
    else: i,p=im(n),0
    iw,ih=i.width()-2*p,i.height()-2*p; z=w/iw; put(c,i,x,y,(iw+2*p)*z,(ih+2*p)*z,rot,a)
def tt(c,k,x,y,w,ph,a=1,soft_=False):
    n='tt_%s%02d'%(TCOL[k%3],int(ph)%24)
    if soft_:
        if n+'s' not in Z._I: Z._I[n+'s']=sk(cv2.GaussianBlur(cv2.resize(prem(raw(n)),(210,210),interpolation=cv2.INTER_AREA),(0,0),2.6))
        put(c,Z._I[n+'s'],x,y,w*1.1,w*1.1,0,a); return
    put(c,im(n),x,y,w*1.1,w*1.1,0,a)
def _tum(c,x,y,w,ph,a=1,soft_=False): tt(c,int(w)%3,x,y,w*1.15,ph*.6,a,soft_)
Z.tumble=tumble=_tum
def lt(c,x,y,w,ph,a=1): put(c,im('lt%02d'%(int(ph)%24)),x,y,w,w,0,a)
TEES=('red','white','blue','yel','green','pink')
def tee(c,k,x,y,w,rot=0,a=1,k_=1):
    e=eo(k_)
    if e<=0: return
    sp(c,'tee_'+(k if isinstance(k,str) else TEES[k%6]),x,y,w*e,rot,a)
def rack(c,cx,y,w,n,t,k=1,cols=None,sw=2.5,tw=None,labels=None,lk=1,gone=(),fl=None):
    """clothes rail with n shirts; y = rail height"""
    e=eo(k); tw=tw or w/n*1.55; x0=cx-w/2
    for x in (x0,x0+w): c.drawPath(rrect(x-9,y,18,(fl or H_()-60)-y,9),lin(x-9,0,x+9,0,((90,98,112),(230,236,244))))
    c.drawPath(rrect(x0-30,y-11,(w+60)*e,22,11),lin(0,y-11,0,y+11,((245,248,252),(110,118,132))))
    for i in range(n):
        d=pr(k,.2+.6*i/n,.3)
        if d<=0: continue
        x=x0+w*(i+.5)/n; r=sw*math.sin(t*1.7+i*.9); c.save(); c.translate(x,y); c.rotate(r); c.translate(0,-(1-eo(d))*260)
        p=skia.Path(); p.moveTo(0,0); p.lineTo(0,26); c.drawPath(p,S((190,196,206),7)); g=gone[i] if i<len(gone) else 0
        if g<1: tee(c,(cols[i%len(cols)] if cols else i),0,tw*.47,tw,0,1-g)
        if labels and g<1:
            z=eo(cl(lk)); 
            if z>0: c.save(); c.translate(0,tw*.50); c.scale(z,z); chip(c,labels[i%len(labels)],0,0,1,INK if labels[i%len(labels)]!='APNA' else (12,150,92),WHITE,max(22,int(tw*.075))); c.restore()
        c.restore()
def H_(): return K.H
def shop(c,cx,base,w,sign,k=1,shut=0,flip=1,sign0=None,fg=INK,bg=None,sh=True):
    """w = shop width. flip 0..1 turns the board from sign0 to sign"""
    if k<=0: return
    e=eo(k); s=w/4.5; iw=s*4.7; ih=iw*900/1100; cy=base-1.52*s; c.save(); c.translate(0,(1-e)*220)
    if e<1: c.saveLayerAlpha(None,int(255*e))
    if sh: soft(c,cx,base,w*.52,s*.12,.5)
    put(c,im('shop'),cx,cy,iw,ih)
    if shut>0: c.save(); c.clipRect(skia.Rect.MakeXYWH(cx-iw/2,cy-.74*s,iw,2.42*s*cl(shut))); put(c,im('shut'),cx,cy,iw,ih); c.restore()
    sy=cy-1.03*s; f=cl(flip); sc_=abs(math.cos(math.pi*f)) if sign0 is not None else 1; tx=sign if (sign0 is None or f>=.5) else sign0; c.save(); c.translate(cx,sy); c.scale(1,max(.03,sc_)); c.drawPath(rrect(-1.98*s,-.36*s,3.96*s,.72*s,.05*s),P(bg or (250,250,248)))
    z=skia.Font(Z._AT,.62*s); wd=z.measureText(tx); z.setSize(min(.62*s,.62*s*3.6*s/max(1,wd))); c.drawString(tx,-z.measureText(tx)/2,z.getSize()*.42,z,P(fg)); c.restore()
    if e<1: c.restore()
    c.restore()
SEG=(('KAPDA',0,.30),('SALE',.30,.475),('ADS',.475,.65),('DELIVERY',.65,.825),('BRAND',.825,1.0))
def ltag(c,cx,cy,w,t,cuts={},lab=1.0,rot=0):
    """long price tag; cuts = {name: time}; pieces fall when cut"""
    i=im('ltag'); W0,H0=i.width(),i.height(); tl=W0*(6.0/6.3); x0=(W0-tl)/2; z=w/tl; h=H0*z; c.save(); c.translate(cx,cy); c.rotate(rot+.8*math.sin(t*1.4))
    for n,a,b in SEG:
        s0=x0+tl*a-(x0 if a==0 else 0); s1=x0+tl*b+(x0 if b==1 else 0); xm=(-w/2+w*(a+b)/2); q=max(0,t-cuts[n]) if n in cuts else 0
        if q>1.4: continue
        c.save(); c.translate(xm+90*q*(1 if q else 0),1500*q*q-120*q); c.rotate(q*46); sw=(s1-s0)*z; ox=((s0+s1)/2-(x0+tl*(a+b)/2))*z
        c.drawImageRect(i,skia.Rect.MakeLTRB(s0,0,s1,H0),skia.Rect.MakeXYWH(ox-sw/2,-h/2,sw,h),MIP,None)
        if lab>0:
            f=skia.Font(Z._AT,h*.34); wd=f.measureText(n); f.setSize(min(h*.34,h*.34*w*(b-a)*(.62 if n=='KAPDA' else .80)/wd)); X_=(w*.022 if n=='KAPDA' else 0); c.drawString(n,X_-f.measureText(n)/2,f.getSize()*.42,f,P((200,16,40) if n!='KAPDA' else INK,cl(lab)))
        if a>0 and q==0: 
            p=skia.Path(); p.moveTo(-w*(b-a)/2,-h*.40); p.lineTo(-w*(b-a)/2,h*.40); d=S(INK,5,.8); d.setPathEffect(skia.DashPathEffect.Make([16,12],0)); c.drawPath(p,d)
        c.restore()
    c.restore()
def scis(c,x,y,h,t,tc,rot=0,a=1):
    """scissors pointing up; snap shut at tc"""
    q=t-tc; n=0 if q<-.12 else (1 if q<-.08 else (2 if q<-.03 else 3)); 
    if q>.35: n=max(0,3-int((q-.35)*20))
    sp(c,'sci%d'%n,x,y,h*700/1100,rot,a)
def cutscene(c,t,name,tc,done,y=410,w=1500):
    """tag + scissors rising for one cut; done = already removed names"""
    cuts={n:-9 for n in done}; cuts[name]=tc; left=[s for s in SEG if s[0] not in done]; r=left[-1][2]; cx=K.W/2+w*(1-r)/2*.9; ltag(c,cx,y,w,t,cuts); s=[s for s in SEG if s[0]==name][0]; X_=cx-w/2+w*s[1]; e=eo(pr(t,tc-.55,.4)); o=eo(pr(t,tc+.45,.4)); scis(c,X_,y+330+(1-e)*700+o*800,620,t,tc)
def bag(c,x,base,w,s='ZUDIO',a=1):
    soft(c,x,base,w*.42,w*.07,.45); sp(c,'bag',x,base-w*.60,w,0,a); f=skia.Font(Z._AT,w*.17); c.drawString(s,x-f.measureText(s)/2,base-w*.30,f,P(INK,a))
def carton(c,x,base,w,a=1): soft(c,x,base,w*.42,w*.06,.4); sp(c,'carton',x,base-w*.36,w,0,a)
def phone(c,cx,cy,h,body,rot=0):
    w=h*560/960; sp(c,'phone',cx,cy,w,rot); s=w/2.5*1.0; c.save(); c.translate(cx,cy); c.rotate(rot); x=1.03*w/2.5/2; y=2.10*w/2.5/2; c.clipPath(rrect(-x,-y,2*x,2*y,w*.02),True); body(c,x,y); c.restore()
def stamp(c,s,x,y,k,sz=120,col=RED,rot=-10):
    if k<=0: return
    e=eo(k); z=1+1.4*(1-e); f=skia.Font(Z._AT,sz); w=f.measureText(s)+sz*.6; c.save(); c.translate(x,y); c.rotate(rot); c.scale(z,z); c.drawPath(rrect(-w/2,-sz*.72,w,sz*1.44,sz*.12),P(WHITE,.94*e)); c.drawPath(rrect(-w/2,-sz*.72,w,sz*1.44,sz*.12),S(col,sz*.08,e)); c.drawString(s,-f.measureText(s)/2,sz*.42,f,P(col,e)); c.restore()
def saleboard(c,x,y,w,q,s='SALE'):
    """hanging board; q>0 = seconds since the rope broke"""
    c.save(); c.translate(x,y+(1300*q*q if q>0 else 0)); c.rotate((3*math.sin(K_T()*2)) if q<=0 else 40*q)
    if q<=0:
        for d in (-1,1): c.drawLine(d*w*.3,-w*.2,d*w*.12,-w*.62,S((210,214,224),6))
    p=rrect(-w/2,-w*.23,w,w*.46,18); shadow(c,p,24,20,.5); c.drawPath(p,lin(0,-w*.23,0,w*.23,((255,60,72),(196,8,36)))); c.drawPath(rrect(-w/2+14,-w*.23+14,w-28,w*.46-28,10),S(WHITE,5,.8)); f=skia.Font(Z._AT,w*.32); c.drawString(s,-f.measureText(s)/2,w*.135,f,P(WHITE)); c.restore()
def K_T(): return Q.TM[0]
def bubble(c,s1,s2,x,y,w,k):
    if k<=0: return
    e=eo(k); c.save(); c.translate(x,y); c.scale(e,e); p=rrect(-w/2,-150,w,280,46); shadow(c,p,24,18,.45); c.drawPath(p,P(WHITE)); c.drawPath(skia.Path.Polygon([skia.Point(-60,120),skia.Point(30,120),skia.Point(-80,210)],True),P(WHITE)); 
    for i,s in enumerate((s1,s2)): f=skia.Font(Z._AT,96); wd=f.measureText(s); f.setSize(min(96,96*w*.86/wd)); c.drawString(s,-f.measureText(s)/2,-28+i*112,f,P(INK if i==0 else RED))
    c.restore()
def mini(c,s,x,y,k,col=WHITE,fg=INK,sz=54): chip(c,s,x,y,k,col,fg,sz)
