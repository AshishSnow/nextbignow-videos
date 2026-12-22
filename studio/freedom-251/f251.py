"""Objects for the Freedom 251 film."""
import math, os
import numpy as np, skia
import doc_kit as K
from doc_kit import *
from objects import *
from objects import grad_paint, smartphone, tilt
HERE=os.path.dirname(os.path.abspath(__file__))
SAF=hx('#FF7A1A'); GRN=hx('#22C55E'); CREAM=hx('#FFF6E5'); NAVY=hx('#0B1437'); VIO=hx('#7C3AED'); CYN=hx('#22D3EE'); PINK=hx('#F43F7F')
_ST={}
def stage(c,t,col=(30,60,170),bok=(255,200,120),floor=True):
    W,H=K.W,K.H; key=(col,W,H,floor)
    if key not in _ST:
        s=skia.Surface(W,H); x=s.getCanvas(); dk=tuple(int(v*.34) for v in col)
        p=skia.Paint(); p.setShader(skia.GradientShader.MakeRadial(skia.Point(W/2,H*.42),max(W,H)*.72,[skia.Color(*tuple(min(255,int(v*1.18+14)) for v in col)),skia.Color(*tuple(int(v*.80) for v in col)),skia.Color(*dk)],[0,.45,1])); x.drawPaint(p)
        for i in range(12):                                   # soft light rays
            a=i*math.pi/6+.2; q=skia.Path(); q.moveTo(W/2,H*.42)
            q.lineTo(W/2+2400*math.cos(a-.09),H*.42+2400*math.sin(a-.09)); q.lineTo(W/2+2400*math.cos(a+.09),H*.42+2400*math.sin(a+.09)); q.close(); x.drawPath(q,P(WHITE,.028))
        if floor:
            fy=H*.83; x.drawRect(skia.Rect.MakeXYWH(0,fy,W,H-fy),grad_paint(0,fy,0,H,[(255,255,255,26),(0,0,0,110)]))
        _ST[key]=s.makeImageSnapshot()
    c.drawImage(_ST[key],0,0); bokeh(c,t,bok,.75)
def img(n): return still(os.path.join(HERE,'img',n+'_up.png'))
def photo(c,n,cx,cy,w,k,rot=0,crop=None,label='FILE PHOTO · 2016',z=1.0):
    """white-bordered print; crop=(x0,y0,x1,y1) fractions"""
    if k<=0: return
    im=img(n); iw,ih=im.width(),im.height(); cr=crop or (0,0,1,1); src=skia.Rect.MakeLTRB(cr[0]*iw,cr[1]*ih,cr[2]*iw,cr[3]*ih)
    if z!=1: mx,my=src.centerX(),src.centerY(); src=skia.Rect.MakeXYWH(mx-src.width()/2/z,my-src.height()/2/z,src.width()/z,src.height()/z)
    h=w*src.height()/src.width(); e=eo(k)
    c.save(); c.translate(cx,cy+(1-e)*90); c.rotate(rot+(1-e)*6)
    p=rrect(-w/2-16,-h/2-16,w+32,h+(62 if label else 32),8); shadow(c,p,28,22,.55*e); c.drawPath(p,P(WHITE,e))
    q=skia.Paint(); q.setAlphaf(e); c.drawImageRect(im,src,skia.Rect.MakeXYWH(-w/2,-h/2,w,h),skia.SamplingOptions(skia.CubicResampler.Mitchell()),q)
    if label: text(c,label,0,h/2+31,'b',19,(90,90,100),a=e,track=3)
    c.restore()
def diya(c,sx,sy,sw,sh):
    im=img('banner'); c.drawImageRect(im,skia.Rect.MakeLTRB(.094*im.width(),.235*im.height(),.311*im.width(),.825*im.height()),skia.Rect.MakeXYWH(sx,sy,sw,sh),skia.SamplingOptions(skia.FilterMode.kLinear))
def fphone(c,cx,cy,h,t,screen=None,a=1.0,deg=0,glow=None):
    """white budget phone with a round home button"""
    w=h*.5; x,y=cx-w/2,cy-h/2; c.save()
    if deg: tilt(c,cx,cy,deg)
    if a<1: c.saveLayerAlpha(None,int(255*max(0,a)))
    b=rrect(x,y,w,h,w*.13)
    if glow: g=P(glow,.6); g.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,45)); c.drawPath(b,g)
    shadow(c,b,28,24,.5); c.drawPath(b,grad_paint(x,y,x+w,y+h,[WHITE,(222,226,234),WHITE])); c.drawPath(rrect(x+3,y+3,w-6,h-6,w*.12),S((190,196,208),2))
    sx,sy,sw,sh=x+w*.07,y+h*.13,w*.86,h*.71; r=skia.Rect.MakeXYWH(sx,sy,sw,sh); c.drawRect(r,P((14,18,40)))
    c.save(); c.clipRect(r); (screen or diya)(c,sx,sy,sw,sh); c.restore()
    c.drawPath(rrect(cx-w*.1,y+h*.06,w*.2,h*.012,4),P((60,60,70))); c.drawCircle(cx+w*.2,y+h*.066,w*.022,P((40,40,50)))
    c.drawCircle(cx,y+h*.92,w*.07,S((170,176,190),4)); light_sweep(c,x,y,w,h,t,5)
    if a<1: c.restore()
    c.restore()
_DP={}
def dissolve(c,cx,cy,h,k,t):
    """phone breaks into drifting dust from right to left"""
    key=int(h)
    if key not in _DP:
        s=skia.Surface(int(h*.7),int(h*1.12)); fphone(s.getCanvas(),h*.35,h*.56,h,0); _DP[key]=s.makeImageSnapshot()
    im=_DP[key]; iw,ih=im.width(),im.height(); n=36; m=int(n*ih/iw); d=iw/n; x0,y0=cx-iw/2,cy-ih/2
    if k<=0: c.drawImage(im,x0,y0); return
    xf=[];tx=[];co=[]
    for j in range(m):
        for i in range(n):
            r=((i*73+j*151)%97)/97; kk=cl((k*1.7-(1-i/n)*.5-r*.25)/.75); s=1-.75*kk
            if kk>=1: continue
            xf.append(skia.RSXform(s,0,x0+i*d+kk*kk*(260+300*r),y0+j*d-kk*(80+260*r)+30*math.sin(r*20+t*2)*kk)); tx.append(skia.Rect.MakeXYWH(i*d,j*d,d+.6,d+.6)); co.append(skia.Color(255,255,255,int(255*(1-kk)**1.3)))
    if xf: c.drawAtlas(im,xf,tx,co,skia.BlendMode.kModulate,skia.SamplingOptions(skia.FilterMode.kLinear))
def pizza(c,x,y,r,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); shadow(c,rrect(-r,-r,2*r,2*r,r),26,24,.5)
    c.drawCircle(0,0,r,grad_paint(-r,-r,r,r,[(236,170,84),(190,110,40)])); c.drawCircle(0,0,r*.86,P((214,60,36))); c.drawCircle(0,0,r*.82,grad_paint(-r,-r,r,r,[(255,222,120),(248,184,66)]))
    for i in range(11):
        a=i*2.4; q=r*(.2+.55*((i*37)%10)/10); c.drawCircle(q*math.cos(a),q*math.sin(a),r*.105,P((190,40,34))); c.drawCircle(q*math.cos(a)-3,q*math.sin(a)-3,r*.07,P((222,74,58)))
        c.drawCircle(q*.8*math.cos(a+1),q*.8*math.sin(a+1),r*.035,P((60,140,60)))
    for i in range(4): a=i*math.pi/4; c.drawLine(-r*.86*math.cos(a),-r*.86*math.sin(a),r*.86*math.cos(a),r*.86*math.sin(a),S((170,90,30),3,.6))
    c.restore()
def tag(c,s,x,y,w,k,col=YEL,fg=INK,rot=-6,sub=None):
    if k<=0: return
    e=eo(k); h=w*.42; z=lerp(1.5,1,e); c.save(); c.translate(x,y); c.rotate(rot+4*(1-e)); c.scale(z,z)
    p=skia.Path.Polygon([skia.Point(-w/2,0),skia.Point(-w/2+h*.42,-h/2),skia.Point(w/2,-h/2),skia.Point(w/2,h/2),skia.Point(-w/2+h*.42,h/2)],True); shadow(c,p,18,14,.45*e); c.drawPath(p,P(col,e)); c.drawCircle(-w/2+h*.36,0,h*.08,P((20,20,30),e))
    text(c,s,w*.08,h*(.17 if not sub else .1),'xb',h*.5,fg,a=e,maxw=w*.68)
    if sub: text(c,sub,w*.08,h*.36,'b',h*.15,fg,a=e,maxw=w*.68)
    c.restore()
PCOL=[SAF,GRN,BLUE,YEL,PINK,CYN,VIO,CREAM]
def person(c,x,y,s,col):
    c.drawCircle(x,y-s*1.05,s*.34,P((232,180,140))); c.drawPath(rrect(x-s*.42,y-s*.68,s*.84,s*.95,s*.3),P(col))
_CR={}
def crowd(c,t,y0,y1,k,W=None):
    """dense crowd, back rows small, front rows big"""
    W=W or K.W; key=(W,y0,y1)
    if key not in _CR:
        rows=[]
        for r in range(9):
            u=r/8; s=lerp(18,66,u**1.3); y=lerp(y0,y1,u**1.15); sf=skia.Surface(W+200,int(s*1.9)); n=int((W+200)/(s*.95))+1
            for i in range(n): person(sf.getCanvas(),i*s*.95+(r%2)*s*.45,s*1.5,s,tuple(int(v*lerp(.5,1,u)) for v in PCOL[(i*7+r*3)%8]))
            rows.append((sf.makeImageSnapshot(),y-s*1.5,s))
        _CR[key]=rows
    for r,(im,y,s) in enumerate(_CR[key]):
        kk=eo(pr(k,r*.07,.4)); p=skia.Paint(); p.setAlphaf(kk); c.drawImage(im,-100+14*math.sin(t*.8+r),y+(1-kk)*60+abs(math.sin(t*3+r))*s*.09,skia.SamplingOptions(),p)
def browser(c,x,y,w,h,k,body=None,url='freedom251.com',shake=0):
    if k<=0: return
    e=eo(k); c.save(); c.translate(shake,(1-e)*60); p=rrect(x,y,w,h,18); shadow(c,p,30,24,.55*e); c.drawPath(p,P(WHITE,e))
    c.save(); c.clipPath(p,doAntiAlias=True); c.drawRect(skia.Rect.MakeXYWH(x,y,w,60),P((226,230,240),e))
    for i,q in enumerate((RED,YEL,GRN)): c.drawCircle(x+34+i*30,y+30,9,P(q,e))
    c.drawPath(rrect(x+140,y+13,w-180,34,17),P(WHITE,e)); text(c,url,x+165,y+38,'im',22,(90,90,110),a=e,align='l')
    if body: body(c,x,y+60,w,h-60)
    c.restore(); c.restore()
def newspaper(c,cx,cy,w,k,t,im='banner'):
    e=eo(k); h=w*1.02
    if k<=0: return
    c.save(); c.translate(cx,cy+(1-e)*200); c.rotate(-4+(1-e)*24); s=lerp(.6,1,e); c.scale(s,s); p=rrect(-w/2,-h/2,w,h,4); shadow(c,p,36,28,.6); c.drawPath(p,P((246,240,226)))
    text(c,'SUBAH KI KHABAR',0,-h/2+w*.095,'sers',w*.085,INK); c.drawLine(-w*.45,-h/2+w*.12,w*.45,-h/2+w*.12,S(INK,3)); text(c,'18 FEBRUARY 2016',0,-h/2+w*.155,'sb',w*.024,(80,80,80),track=3)
    q=img(im); iw=w*.9; ih=iw*q.height()/q.width(); c.drawImageRect(q,skia.Rect.MakeXYWH(-iw/2,-h/2+w*.18,iw,ih),skia.SamplingOptions(skia.CubicResampler.Mitchell())); c.drawRect(skia.Rect.MakeXYWH(-iw/2,-h/2+w*.18,iw,ih),S(INK,2))
    for j in range(3):
        for i in range(5): c.drawRect(skia.Rect.MakeXYWH(-w*.45+j*w*.31,-h/2+w*.82+i*w*.032,w*(.28 if i<4 else .17),w*.012),P((170,165,155)))
    c.restore()
def calc(c,cx,cy,w,disp,k,t,col=GREEN):
    if k<=0: return
    e=eo(k); h=w*1.35; x,y=cx-w/2,cy-h/2; c.save(); c.translate(0,(1-e)*80); p=rrect(x,y,w,h,w*.08); shadow(c,p,30,26,.55); c.drawPath(p,grad_paint(x,y,x,y+h,[(72,78,100),(34,38,54)]))
    c.drawPath(rrect(x+w*.07,y+w*.07,w*.86,w*.26,12),P((14,34,28))); text(c,disp,x+w*.89,y+w*.255,'xb',w*.145,col,align='r',maxw=w*.78,glow=col)
    ks='789÷456×123−0.=+'
    for i,ch in enumerate(ks):
        bx=x+w*.07+(i%4)*w*.22; by=y+w*.42+(i//4)*w*.22; hot=int(t*5)%16==i
        c.drawPath(rrect(bx,by,w*.2,w*.18,10),P(SAF if i%4==3 else ((130,138,165) if hot else (92,98,122)))); text(c,ch,bx+w*.1,by+w*.125,'b',w*.1,WHITE)
    c.restore()
def cal(c,cx,cy,w,mon,day,k,strike=0,col=RED):
    if k<=0: return
    e=eo(k); h=w*1.05; x,y=cx-w/2,cy-h/2; c.save(); c.translate(0,(1-e)*70); p=rrect(x,y,w,h,20); shadow(c,p,26,22,.5); c.drawPath(p,P(WHITE)); c.save(); c.clipPath(p,doAntiAlias=True); c.drawRect(skia.Rect.MakeXYWH(x,y,w,h*.28),P(col)); c.restore()
    text(c,mon,cx,y+h*.2,'xb',w*.14,WHITE,maxw=w*.9); text(c,day,cx,y+h*.8,'xb',w*.5,INK,maxw=w*.86)
    for q in (.25,.75): c.drawPath(rrect(x+w*q-7,y-18,14,44,7),P((120,126,140)))
    if strike>0: c.drawLine(x+w*.12,y+h*.36,lerp(x+w*.12,x+w*.88,eo(strike)),lerp(y+h*.36,y+h*.92,eo(strike)),S(RED,16))
    c.restore()
def bottle(c,x,y,s,a=1):
    c.save(); c.translate(x,y); c.scale(s,s); p=rrect(-60,-60,120,180,18); shadow(c,p,16,12,.4*a); c.drawPath(p,grad_paint(-60,0,60,0,[(235,240,250),WHITE,(205,214,232)])); c.drawRect(skia.Rect.MakeXYWH(-60,-10,120,80),P(BLUE,a)); text(c,'WHITENER',0,40,'xb',20,WHITE); c.drawPath(rrect(-34,-130,68,74,8),P((30,60,150),a)); c.restore()
def printer(c,x,y,s,t):
    c.save(); c.translate(x,y); c.scale(s,s); u=(t*.35)%1; c.drawRect(skia.Rect.MakeXYWH(-90,40,180,30+110*u),P(WHITE))
    for i in range(int(u*5)): c.drawRect(skia.Rect.MakeXYWH(-70,56+i*20,130-(i%2)*40,7),P((150,155,170)))
    c.drawRect(skia.Rect.MakeXYWH(-80,-170,160,90),P((240,240,246))); p=rrect(-170,-90,340,140,22); shadow(c,p,22,18,.5); c.drawPath(p,grad_paint(0,-90,0,50,[(120,128,150),(60,66,86)])); c.drawRect(skia.Rect.MakeXYWH(-110,34,220,12),P(BLACK)); c.drawCircle(130,-55,9,P(GREEN)); c.restore()
def drop(c,x,y,r,col):
    p=skia.Path(); p.moveTo(x,y-r*1.7); p.cubicTo(x+r*.4,y-r*.9,x+r,y-r*.4,x+r,y); p.arcTo(skia.Rect.MakeXYWH(x-r,y-r,2*r,2*r),0,180,False); p.cubicTo(x-r,y-r*.4,x-r*.4,y-r*.9,x,y-r*1.7); p.close(); c.drawPath(p,P(col)); c.drawCircle(x-r*.35,y-r*.05,r*.18,P(WHITE,.6))
def drum(c,cx,cy,r,t,spin=1):
    for q in (-1,1): c.drawLine(cx+q*r*.5,cy+r*1.35,cx,cy,S((120,126,150),18))
    c.drawCircle(cx,cy,r,P((255,255,255),.14)); c.save(); c.clipPath(skia.Path().addCircle(cx,cy,r*.95),doAntiAlias=True)
    for i in range(60):
        a=t*(2.2+(i%5)*.3)*spin+i*1.7; q=r*(.2+.68*((i*29)%13)/13); x=cx+q*math.cos(a); y=cy+q*math.sin(a*1.1)*.9+r*.1; c.save(); c.translate(x,y); c.rotate(a*60); c.drawRect(skia.Rect.MakeXYWH(-r*.1,-r*.055,r*.2,r*.11),P(PCOL[i%8])); c.restore()
    c.restore(); c.drawCircle(cx,cy,r,S(YEL,14))
    for i in range(12): a=i*math.pi/6+t*spin*1.2; c.drawCircle(cx+r*math.cos(a),cy+r*math.sin(a),9,P(WHITE))
def tv(c,x,y,w,t):
    h=w*.58; p=rrect(x-w/2,y-h,w,h,10); shadow(c,p,24,20,.5); c.drawPath(p,P((20,22,30))); c.drawRect(skia.Rect.MakeXYWH(x-w/2+10,y-h+10,w-20,h-20),grad_paint(x-w/2,y-h,x+w/2,y,[VIO,PINK,SAF])); c.drawRect(skia.Rect.MakeXYWH(x-w*.2,y+14,w*.4,10),P((60,64,80))); c.drawRect(skia.Rect.MakeXYWH(x-8,y,16,16),P((60,64,80)))
def pbank(c,x,y,w):
    p=rrect(x-w/2,y-w*1.7,w,w*1.7,16); shadow(c,p,18,14,.5); c.drawPath(p,grad_paint(x-w/2,0,x+w/2,0,[(70,76,96),(40,44,60)])); 
    for i in range(4): c.drawCircle(x-w*.24+i*w*.16,y-w*.2,6,P(GREEN))
    text(c,'POWER',x,y-w*.85,'xb',w*.17,WHITE)
def gavel(c,x,y,s,t,k):
    a=-50*(1-eo(pr(k,.0,.6))); c.save(); c.translate(x,y); c.scale(s,s); c.drawPath(rrect(-110,60,220,34,8),P((120,70,34))); c.rotate(a); c.drawPath(rrect(-90,-20,180,24,10),P((176,112,60))); c.drawPath(rrect(-120,-60,76,110,12),grad_paint(-120,0,-44,0,[(200,130,74),(140,84,42)])); c.restore()
def siren(c,x,y,s,t):
    on=int(t*5)%2; col=RED if on else BLUE
    for q,cc in ((-1,RED),(1,BLUE)):
        if (cc==col): g=P(cc,.6); g.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,60)); c.drawCircle(x+q*s*.5,y,s*.9,g)
        c.drawPath(rrect(x+(q-1)*s*.5+(4 if q>0 else 0),y-s*.35,s-4,s*.7,s*.3),P(cc if cc==col else tuple(int(v*.45) for v in cc)))
    c.drawPath(rrect(x-s*1.15,y+s*.33,s*2.3,s*.2,8),P((60,64,80)))
def tick(c,x,y,r,ok=True,k=1):
    if k<=0: return
    r*=eo(k); c.drawCircle(x,y,r,P(GRN if ok else RED))
    if ok: p=skia.Path(); p.moveTo(x-r*.45,y); p.lineTo(x-r*.1,y+r*.35); p.lineTo(x+r*.5,y-r*.35); c.drawPath(p,S(WHITE,r*.2))
    else: c.drawLine(x-r*.35,y-r*.35,x+r*.35,y+r*.35,S(WHITE,r*.2)); c.drawLine(x+r*.35,y-r*.35,x-r*.35,y+r*.35,S(WHITE,r*.2))
def panel(c,x,y,w,h,k,col=WHITE,a=1.0,r=22,dx=0):
    if k<=0: return 0
    e=eo(k); c.save(); c.translate(dx*(1-e),(1-e)*(40 if not dx else 0)); p=rrect(x,y,w,h,r); shadow(c,p,24,18,.4*e); c.drawPath(p,P(col,a*e)); c.restore(); return e
def head(c,s,k,y=130,sz=58,col=WHITE,glow=None): text(c,s,K.W/2,y,'xb',sz,col,a=eo(k),maxw=K.W*.9,glow=glow)
# ---- whitener scene in photo space (original pixel coords of adcom_hand: 621x414)
AX,AY,AR=312.0,64.0,16.0
def whitener_photo(c,cx,cy,w,t,zoom,scr,a=1.0):
    """zoom 0..1 from full photo to the logo; scr 0..1 how much whitener has been scratched off"""
    im=img('adcom_hand'); s0=w/621.0; h=w*414/621; z=lerp(1,5.6,eio(zoom)); e_=eio(zoom); fx=AX-(AX-310.5)*(1-e_)/z; fy=AY+12-(AY+12-207)*(1-e_)/z
    p=rrect(cx-w/2-16,cy-h/2-16,w+32,h+32,8); shadow(c,p,30,24,.6); c.drawPath(p,P(WHITE))
    c.save(); c.clipRect(skia.Rect.MakeXYWH(cx-w/2,cy-h/2,w,h)); c.translate(cx,cy); c.scale(s0*z,s0*z); c.translate(-fx,-fy)
    c.drawImageRect(im,skia.Rect.MakeXYWH(0,0,621,414),skia.SamplingOptions(skia.CubicResampler.Mitchell()))
    if scr<1:
        c.save(); c.translate(AX,AY); c.rotate(AR); c.saveLayer()
        bl=skia.Path(); n=26
        for i in range(n+1):
            q=i/n*2*math.pi; rr=1+.10*math.sin(q*5+1)+.06*math.sin(q*9); X,Y=26*rr*math.cos(q),9.2*rr*math.sin(q); bl.moveTo(X,Y) if i==0 else bl.lineTo(X,Y)
        bl.close(); c.drawPath(bl,P((250,250,246)))
        for i in range(5): c.drawLine(-18+i*3,-5+i*2.4,16-i*2,-4+i*2.4,S((232,234,232),.7))
        if scr>0:
            e=skia.Paint(AntiAlias=True); e.setStyle(skia.Paint.kStroke_Style); e.setStrokeWidth(5.4); e.setStrokeCap(skia.Paint.kRound_Cap); e.setBlendMode(skia.BlendMode.kClear)
            N=9; pts=[(-29+i*58/N, -11 if i%2 else 11) for i in range(N+1)]; L=scr*N; pa=skia.Path(); pa.moveTo(*pts[0])
            for i in range(N):
                f=cl(L-i)
                if f<=0: break
                pa.lineTo(lerp(pts[i][0],pts[i+1][0],f),lerp(pts[i][1],pts[i+1][1],f))
            c.drawPath(pa,e)
            if scr>.75: e.setStyle(skia.Paint.kFill_Style); e.setAlphaf((scr-.75)/.25); e.setBlendMode(skia.BlendMode.kDstOut); c.drawRect(skia.Rect.MakeXYWH(-40,-20,80,40),e)
        c.restore(); c.restore()
        if 0<scr<1:
            i=min(8,int(scr*9)); f=scr*9-i; X=lerp(-29+i*58/9,-29+(i+1)*58/9,f); Y=lerp(-11 if i%2 else 11,11 if i%2 else -11,f)
            c.save(); c.translate(AX,AY); c.rotate(AR); c.translate(X,Y); c.scale(.16,.16); c.drawCircle(60,46,62,P(YEL)); c.drawCircle(60,46,52,S((190,130,30),6)); text(c,'₹1',60,66,'xb',52,(130,84,10)); c.restore()
    c.restore()

def big_number(c,s,x,y,k,col=GREEN,sz=150,label=None,lab_col=WHITE):
    if k<=0: return
    e=eo(k); c.save(); c.translate(0,(1-e)*26); text(c,s,x,y,'xb',sz,col,a=e,glow=col,maxw=K.W*.88)
    if label: text(c,label,x,y+max(66,sz*.36),'b',34,lab_col,a=e,track=3,maxw=K.W*.88)
    c.restore()
def brand(c):
    c.drawPath(rrect(K.W-212,K.H-82,182,62,12),P((10,12,28),.55)); text(c,'OOPS',K.W-46,K.H-54,'xb',20,YEL,align='r',track=3); text(c,'MY BUSINESS',K.W-46,K.H-31,'b',15,WHITE,align='r',track=2)
