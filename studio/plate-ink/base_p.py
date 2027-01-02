def night_(w,h):
    s=skia.Surface(w,h); c=s.getCanvas(); TW.use(c); grad(c,w,h,[(26,26,84),(44,52,140),(84,70,170)]); r=np.random.default_rng(1); [c.drawCircle(x,y,q,P((255,250,214))) for x,y,q in zip(r.uniform(0,w,80),r.uniform(0,h,80),r.uniform(2,8,80))]; return finish(s)
PR.update(dk=lambda w,h:studio((58,48,110),w,h),sp=lambda w,h:studio((168,110,214),w,h),so=lambda w,h:studio((255,170,60),w,h),night=night_)
Y6=(255,216,40); MD=lambda i,o=0:max(0,A(i)+o)
def bt(c,s,x,y,z,col=Y6,e=16,k=1.,r=0):
    m=2*min(x,CW-x)-X(60,70); z=min(z,m/(.70*len(s)))
    if not VERT: y=max(y,.92*z+62+(64 if x-.35*z*len(s)<380 else 0))
    big(c,s,x,y,z,col,e,k,r)
_cal=cal
def cal(c,x,y,s,r,top,main,sub=None,k=1.,col=RED,red=False):
    _cal(c,x,y,s,r,top,'',sub,k,col,red)
    if main and k>.02: G(c,x,y,s*k,r); T_(main,0,110,176,DK_,250); c.restore()
def Q(c,kind,x,y,s,h,hat=None,tilt=0,**k): P1(kind,x,y,s,h,**{**dict(legs=False,tilt=tilt),**k}); hat and hd(c,kind,x,y,s,h,tilt,hat)
def room(cx=1056,z=1.05,blur=5,n='bed',dim=1.): return BP(n,cx,594,z,blur,dim)
def zzz(c,x,y,t): [T_('Z',x+i*46+10*math.sin(t*2+i),y-i*62-((t*40)%30),50+i*20,W3) for i in range(3)]
def Fg(im,f,t,L='day',src=(1500,200),e=()): return fig(im,f,K_(t)+tuple(e),L,src,1700)
def lay_(c,al=1.,col=None): c.saveLayer(None,skia.Paint(ColorFilter=skia.ColorFilters.Blend(skia.Color(*col),skia.BlendMode.kSrcIn)) if col else skia.Paint(Alphaf=al))
def fly(c,t0,x,y,n,seed,s=.9):
    if t0<=0: return
    r=np.random.default_rng(seed); vx=r.uniform(-700,700); vy=r.uniform(-900,-400); page(c,x+vx*t0,y+vy*t0+700*t0*t0,s,r.uniform(-300,300)*t0,n)
def mini(c,x,y,s,t,look=(0,0),r=0): thief(c,x,y,s,t,1,False,r,look)
def face_(c,x,y,s,look=(0,0),m=1): [(c.drawCircle(x+q*34*s,y,24*s,P(W3)),c.drawCircle(x+q*34*s,y,24*s,TW.ln(6*s)),c.drawCircle(x+q*34*s+9*s*look[0],y+9*s*look[1],10*s,P(DK_))) for q in(-1,1)]; c.drawPath(TW.sm([(x-26*s,y+48*s),(x,y+(66 if m>0 else 36)*s),(x+26*s,y+48*s)],False),TW.ln(9*s))
def runl(c,x,y,s,ph,col=(60,50,80)): a=math.sin(ph*2*math.pi); [TW.limb([(x+q*44*s,y),(x+q*50*s+q*a*50*s,y+60*s),(x+q*44*s+q*a*90*s,y+120*s-20*s*max(0,q*a))],26*s,col,8*s) for q in(-1,1)]
def suraj(c,x,y,s,t,face=True): [c.drawLine(x+130*s*math.cos(a+t*.5),y+130*s*math.sin(a+t*.5),x+180*s*math.cos(a+t*.5),y+180*s*math.sin(a+t*.5),TW.ln(26*s,(200,110,20))) or c.drawLine(x+130*s*math.cos(a+t*.5),y+130*s*math.sin(a+t*.5),x+180*s*math.cos(a+t*.5),y+180*s*math.sin(a+t*.5),TW.ln(14*s,(255,214,60))) for a in np.arange(12)*math.pi/6]; c.drawCircle(x,y,112*s,P((255,200,50))); c.drawCircle(x,y,112*s,TW.ln(12*s)); face and face_(c,x,y-14*s,s,(.6,0))
def dharti(c,x,y,s,look=(0,0)): c.save(); c.clipPath(skia.Path().addCircle(x,y,90*s),True); c.drawCircle(x,y,90*s,P((50,150,224))); [c.drawPath(TW.sm([(x+a*s,y+b*s),(x+(a+50)*s,y+(b-26)*s),(x+(a+70)*s,y+(b+24)*s),(x+(a+20)*s,y+(b+44)*s)]),P((100,200,110))) for a,b in((-90,-40),(-10,-80),(10,30),(-60,50))]; c.restore(); c.drawCircle(x,y,90*s,TW.ln(11*s)); face_(c,x,y-8*s,.8*s,look)
def card(c,x,y,w,h,col,s,z,tc=W3,k=1.,r=0): 
    if k<.02: return
    G(c,x,y,k,r); TW.box(-w/2,-h/2,w,h,col,14,26); T_(s,0,z*.36,z,tc,w-50); c.restore()
def scis(c,x,y,s,op,r=0):
    G(c,x,y,s,r); [ (c.save(),c.rotate(q*op),c.drawPath(TW.poly((-20,0),(-10,-330),(20,-350),(24,0)),P((214,220,230))),c.drawPath(TW.poly((-20,0),(-10,-330),(20,-350),(24,0)),TW.ln(12)),TW.limb([(0,0),(-q*60,120)],36,(214,40,60),11),c.drawCircle(-q*74,180,54,TW.ln(44)),c.drawCircle(-q*74,180,54,TW.ln(26,(214,40,60))),c.restore()) for q in(-1,1)]; c.drawCircle(0,0,16,P(DK_)); c.restore()
def heart(c,x,y,s,col=(240,70,100)): G(c,x,y,s); TW.shp(TW.sm([(0,60),(-70,-6),(-60,-60),(-20,-64),(0,-34),(20,-64),(60,-60),(70,-6)]),col,9,-6,-6); c.restore()
