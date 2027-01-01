"""second edit: a close-up with a reaction wherever a shot was long or had only a word on it (same voice, same times)"""
HAND=dict(shock=((-300,800),(300,800)),down=((-250,1090),(250,1090)),point=((-250,1090),(350,640)),head=((-220,540),(220,540)),arms=((200,900),(-200,930)),up=((-330,520),(330,520)))
def CU(t,bg,kind,hat=None,txt=(),prop=None,side=0,hands='shock',s=1.,bl=None,front=None,back=None,wob=0.,L='day',**k):
    """huge face on one side, 1-3 big words and one prop on the other. txt=[(words,colour,delay,size)]"""
    h=hold(t); q=math.exp(-10*t); fx,tx=((620,1500),(1490,610))[side]; has=prop is not None or back is not None
    if VERT: x,y,z=((400,790)[side] if has else 594),(1900 if has else 1930),(1.02 if has else 1.16)
    else: x,y,z=fx,1560,1.28
    z*=s*(1+.07*q); im=bg if isinstance(bg,np.ndarray) else BP(bg); kw={**dict(eyes='big',look=((.8,-.8)[side],-.1),brow=-.8,mouth='O',blink=bl),**k}
    if back: im=post(im,lambda c:back(c,0,0,1,t))
    if kw['eyes']=='big' and bl is None: kw['blink']=False
    im=Fg(im,lambda c:(Q(c,kind,x,y+50*q,z,h,hat,tilt=(4,-4)[side]*.6+wob*math.sin(h*9),hands=HAND[hands] if isinstance(hands,str) else hands,**({'front':front} if front else {}),**kw)),t,L,e=(round(q,2),))
    def o(c):
        if prop: prop(c,*(((880,300)[side],1120,.80) if VERT else (tx,720 if txt else 600,1.45)),t)
        n=len(txt)
        for i,(w,col,dl,sz) in enumerate(txt):
            if VERT: bt(c,w,594,(655 if n==1 else 565+i*160),min(235 if len(w)<6 and n==1 else 165,sz*.86),col,18,pop(t,dl,.16),(-2,2)[i%2])
            else: bt(c,w,tx,(260 if has else 620 if n==1 else 480+i*240)+(i*190 if has else 0)+(50 if w=='0' else 0),min(sz,1010/(.7*len(w))),col,20,pop(t,dl,.16),(-2,2)[i%2])
    return shake(post(im,o),.5*q,t),C5+(1.0+.03*t,)
pc=lambda top,main,col=None,r=4:lambda c,x,y,k,t:cal(c,x,y,k*1.12,r+2*math.sin(t*5),top,main,None,1.,*((col,) if col else ()))
def px(c,x,y,k,t): pc('FEB 1900','29')(c,x,y,k,0); cross(c,x,y+30*k,150*k,1.,46)
def prain(n0,n,seed=7):
    def f(c,x,y,k,t): r=np.random.default_rng(seed); [page(c,r.uniform(.06,.94)*CW,((r.uniform(0,1)*CH+t*620)%(CH+300))-150,X(.95,.85),t*120*(-1)**i+i*40,n0+i%n) for i in range(12)]
    return f
def sip(c,x,y,k,t): steamcup(c,x,y+X(200,120),k*.9,t)
def lns(c,x,y,k,t): lens(c,X(560,520)+20*math.sin(t*4),X(620,1000),X(1.9,1.5),-12)
def num(s,col=Y6,top=None): return lambda c,x,y,k,t:0
def boardx(top,n,col):
    def f(c,x,y,k,t): card(c,x if not VERT else 594,y-X(60,0) if not VERT else 660,X(900,980),X(620,330),col,'',10,W3,pop(t,.02,.2)); xx,yy_=(x,y) if not VERT else (594,690); bt(c,top,xx,yy_-X(190,90),X(120,90),W3,15,pop(t,.06)); bt(c,n,xx,yy_+X(120,80),X(270,190),Y6,22,pop(t,.18,.18))
    return f
def mscard(c,x,y,k,t): card(c,x if not VERT else 594,(y-190) if not VERT else 640,X(880,980),X(300,230),W3,'MICROSOFT',X(140,140),(60,70,90),pop(t,.02,.18),-2); oldpc(c,x,y+X(250,40),X(.72,.55),t)
def spin(c,x,y,k,t): cx,cy=X((620,470),(594,1000)); [page(c,cx+X(520,450)*math.cos(a),cy+X(300,300)*math.sin(a)-X(20,0),X(1.05,.85),t*180+i*50,(28,29,30,1,2,31)[i]) for i in range(6) for a in(t*3.4+i*math.pi/3,)]
def clk6(c,x,y,k,t): clock(c,x,y+X(20,0),X(290,210)*pop(t,.05,.2),6,0)
def crownf(c,x,y,k,t): cal(c,x,y+X(40,40),k*1.1,3*math.sin(t*6),'FEB','28',None,1.,(230,110,40)); crown(c,x,y-X(330,190),X(1.25,.8)*pop(t,.15))
def coinsr(c,x,y,k,t): [coinp(c,x+(i%3-1)*X(250,150),y+X(-60,-30)+(i//3)*X(220,150)+18*math.sin(t*7+i),X(.62,.42)*pop(t,.05+i*.06),t*5+i) for i in range(6)]
def scp(c,x,y,k,t): scis(c,x,y+X(0,-60),X(1.25,.8),16*abs(math.sin(t*13)),20)
def lapx(c,x,y,k,t): laptop(c,x,y+X(10,0),X(.95,.46),t,lambda c:grid(c,hot='29-02-1900'))
def planet(c,x,y,k,t): dharti(c,x,y,X(2.5,1.9),(.7,0)); [c.drawOval(R(x+q*X(230,150)-14,y-X(170,110),28,46),P((150,220,255))) for q in(-1,1)]
def rupee(c,x,y,k,t): TWc(c,x,y,k,t)
def TWc(c,x,y,k,t): card(c,x if not VERT else 594,y-X(60,0) if not VERT else 650,X(920,980),X(560,340),(40,150,90),'',10,W3,pop(t,.02)); xx,y0=(x,y-60) if not VERT else (594,650); bt(c,'KIRAYA',xx,y0-X(100,60),X(120,96),W3,15,pop(t,.06)); bt(c,'₹8,400',xx,y0+X(170,120),X(220,180),Y6,20,pop(t,A(400)-A(397),.2))
V_=lambda wide,tall:(lambda c,h:0)
B8=lambda n='bed':room(1056,1.15,9,n)
LAU=lambda c:laurel(c)
INS={
0:[(9,12,lambda t,d:CU(t,B8(),'nit',nightcap,[('15?!',Y6,.0,260)],pc('OCTOBER','15')))],
2:[(24,27,lambda t,d:CU(t,B8(),'malik',None,[('POORE',W3,0,190),('MAHINE KA!',Y6,.24,170)],side=1,hands='point',mouth='open',talk=True,eyes='dot',brow=1.))],
3:[(32,36,lambda t,d:CU(t,B8(),'malik',None,[('21 DIN?!',Y6,0,230)],side=1,hands='shock'))],
4:[(36,40,lambda t,d:CU(t,'sy','raju',None,[('MAZAAK',W3,0,210),('NAHI HAI!',Y6,.2,200)],hands='arms',mouth='flat',eyes='dot',brow=.9)),(40,44,lambda t,d:CU(t,'so','raju',None,[('1582',Y6,0,430)],hands='shock',look=(.8,-.6))),(50,56,lambda t,d:CU(t,'sy','ny',nightcap,[('SACH',W3,0,230),('MEIN!',Y6,.19,230)],side=1,hands='head'))],
8:[(79,82,lambda t,d:CU(t,'sr','caes',LAU,[('+6 GHANTE',Y6,0,200)],clk6,hands='down',front=toga,mouth='grin',eyes='dot',brow=.3))],
9:[(90,92,lambda t,d:CU(t,'so','caes',LAU,[('HISAAB',W3,0,210),('BARABAR!',Y6,.2,190)],side=1,hands='up',front=toga,mouth='grin',eyes='dot',brow=.3))],
10:[(101,106,lambda t,d:(lambda b:(shake(post(BP('night'),lambda c:(planet(c,X(560,300),X(640,1100),1,t),thief(c,X(1500,820),X(720,1100),X(1.35,1.15),t*1.5,1,False,6*math.sin(t*12),(-.8,0)),bt(c,'11 MINUTE KAM!',CW/2,X(230,620),X(190,150),Y6,20,pop(t,0,.18),-2))),math.exp(-9*t),t),C5+(1.0+.02*t,)))(0))],
11:[(115,118,lambda t,d:CU(t,BP('chai',1000,594,1.2,8),'raju',None,[('GARAM HAI!',W3,0,170)],sip,hands='down',mouth='smile',eyes='dot',brow=.3))],
12:[(129,132,lambda t,d:CU(t,'sg','raju',None,[('POORA 1 DIN!',Y6,0,180)],lambda c,x,y,k,t:page(c,x,y,X(3.4,2.2)*pop(t,.05,.2),6*math.sin(t*5),1))),(134,137,lambda t,d:CU(t,'sr','raju',None,[('10 DIN!',Y6,.0,250)],back=prain(5,10),hands='head') if not VERT else CU(t,'sr','raju',None,[('10 DIN!',Y6,.0,250)],back=prain(5,10),hands='head'))],
15:[(160,163,lambda t,d:CU(t,'sy','greg',zuch,[('SEEDHA ILAAJ!',Y6,0,160)],scp,hands='down',front=cape,mouth='grin',eyes='dot',brow=.5))],
17:[(186,188,lambda t,d:CU(t,'sr','raju',None,[('GAYAB!',Y6,0,260)],lambda c,x,y,k,t:pcal(c,x,y+X(100,40),k*.62,5,True,1.,t),hands='head'))],
18:[(196,199,lambda t,d:CU(t,'sp','brit',bowl,[('170',Y6,0,330),('SAAL!',W3,.0,210)],side=1,hands='arms',mouth='flat',eyes='dot',brow=1.,look=(0,-.7)))],
19:[(203,207,lambda t,d:CU(t,'sr','brit',bowl,[('11 DIN!',Y6,0,250)],back=prain(3,11,5),hands='head')),(213,217,lambda t,d:CU(t,B8(),'ngu',nightcap,[('14?!',Y6,0,260)],pc('SEPT','14')))],
22:[(240,242,lambda t,d:CU(t,'sg','brit',bowl,[('BACH GAYE!',Y6,0,180)],side=1,hands='up',mouth='grin',eyes='dot',brow=.3))],
23:[(242,247,lambda t,d:CU(t,'sb','raju',None,[('NISHAAN',W3,A(243)-A(242),190),('AAJ BHI!',Y6,A(244)-A(242),190)],hands='down',mouth='flat',brow=.7)),(252,258,lambda t,d:CU(t,'sr','brit',bowl,[('TAX!',Y6,.9,260)],pc('APRIL','5'),hands='head',mouth='sad',brow=-1.)),(264,267,lambda t,d:CU(t,'sg','raju',None,[('WAHI TAREEKH!',Y6,0,160)],pc('APRIL','5',None,-4),hands='point'))],
24:[(273,277,lambda t,d:CU(t,'sp','swed',None,[('ULAJH',W3,0,220),('GAYA!',RDT,.22,220)],back=spin,hands='head',wob=7.,look=(.9*math.sin(t*9),.7*math.cos(t*9))))],
25:[(277,282,lambda t,d:CU(t,'sb','swed',None,[('1712',W3,0,420)],hands='down',mouth='flat',look=(.8,-.5)))],
26:[(296,298,lambda t,d:CU(t,'sb','brid',veil,[('SAALGIRAH: 0',RDT,0,170)] if VERT else [('SAALGIRAH',W3,0,170),('0',RDT,.15,330)],side=1,hands='down',mouth='sad',brow=-1.))],
28:[(309,312,lambda t,d:CU(t,'sr','raju',None,[('THI HI NAHI!',W3,0,180)],px,hands='arms',mouth='flat',brow=.9,eyes='dot')),(316,320,lambda t,d:CU(t,B8(),'raju',None,[('HAAN, THI?!',GRT,0,190)],lapx))],
29:[(326,328,lambda t,d:CU(t,'sb','raju',None,(),mscard,hands='down',mouth='flat',brow=.6,look=(.8,-.5))),(328,330,lambda t,d:CU(t,'sr','raju',None,[('JAAN-',W3,0,230),('BOOJHKAR?!',Y6,.2,170)],hands='shock'))],
31:[(344,351,lambda t,d:CU(t,'sp','raju',None,(),boardx('DUNIYA','2027',(40,90,180)),hands='up',mouth='grin',eyes='dot',brow=.3)),(351,356,lambda t,d:CU(t,'so','eth',None,(),boardx('ETHIOPIA','2019',(40,150,90)),side=1,hands='up',mouth='grin',eyes='dot',brow=.3))],
34:[(378,382,lambda t,d:CU(t,B8(),'raju',None,[('21 DIN KA',W3,0,190),('DUNGA!',Y6,.4,230)],hands='point',mouth='open',talk=True,eyes='dot',brow=.7))],
35:[(391,395,lambda t,d:CU(t,B8(),'malik',None,[('FEBRUARY',Y6,0,180),('MEIN?',W3,.2,210)],side=1,hands='point',mouth='grin',eyes='dot',brow=.3))],
37:[(397,404,lambda t,d:CU(t,'sy','malik',None,(),TWc,hands='down',mouth='smile',eyes='dot',brow=.3))],
38:[(424,427,lambda t,d:CU(t,'so','raju',None,[('SABSE MEHNGA!',Y6,0,160)],crownf,hands='head'))],
39:[(438,441,lambda t,d:CU(t,'sg','raju',None,[('KYA',W3,0,230),('KAROGE?',Y6,.2,210)],hands='point',mouth='open',talk=True,eyes='dot',brow=.4,look=(0,0)))],
40:[(449,-1,lambda t,d:CU(t,B8('bedn'),'nit',nightcap,[('TAREEKH?',Y6,0,190)],pc('AAJ','?'),hands='down',mouth='flat',look=(.9,-.1),L='dim'))],
}
CAM={2:[(20,24,(.60,.50,1.22),(.5,.5,1.05))],12:[(124,129,(.5,.44,1.1),(.5,.46,1.08))],17:[(177,182,(.64,.55,1.2),(.56,.48,1.12))],32:[(364,369,(.52,.46,1.18),(.5,.5,1.0))]}
TE=lambda w:VEND+.1 if w<0 else A(w)-.05
INSF=[0]
class TG_(dict):
    def get(self,k,d=None): return None if INSF[0] else dict.get(self,k,d)
TAGS=TG_(TAGS)
def wrapc(i,f):
    I,M=INS.get(i,()),CAM.get(i,())
    def g(t,d):
        T=t+max(0,(0 if i==0 else MD(ST[i],-.10)))
        INSF[0]=0
        for n,(a,b,fn) in enumerate(I):
            if (TE(a)<=T or a==ST[i]) and T<TE(b): INSF[0]=1; o=N[0]; N[0]=200+i*4+n; r=fn(max(0,T-TE(a)),TE(b)-TE(a)); N[0]=o; return r
        im,c=f(t,d)
        for a,b,w,v in M:
            if TE(a)<=T<TE(b): c=(v if VERT else w)[:2]+((v if VERT else w)[2]+.02*(T-TE(a)),)
        return im,c
    return g
# shots that had nobody in them: put Raju in
_s16,_s29,_s22=s16,s29,s22
def s16(t,d):
    b=D2(172,169)-.05; im,c=_s16(t,d); h=hold(t); return (Fg(im,lambda c:Q(c,'raju',CW/2,X(1600,1700),X(.92,.50),h,eyes='big',look=((-.9 if t<b else .9),-.3),brow=-.7,mouth='flat' if t<b else 'O',hands=((-250,1090),(250,1090))),t),c)
def s29(t,d):
    b=D2(326,320)-.05; im,c=_s29(t,d); h=hold(t); return (Fg(im,lambda c:Q(c,'raju',X(360,250),X(1400,1790),X(.90,.60),h,eyes='big',look=(.9,-.2),brow=-.5,mouth='O',hands='' or ((-250,1080),(330,760))),t),c) if t<b else (im,c)
_s23,_s37=s23,s37
def s23(t,d):
    im,c=_s23(t,d); h=hold(t); e=D2(258,242)-.05; return (Fg(im,lambda c:Q(c,'raju',X(1640,850),X(1400,1900),X(1.,.66),h,eyes='big',look=(-.9,-.2),brow=.5,mouth='flat',hands=((-250,1090),(200,760))),t),c) if t>e else (im,c)
def s37(t,d):
    im,c=_s37(t,d); h=hold(t); b=D2(404,397)-.05; f_=D2(416,397)-.05; e=D2(413,397)-.05; return (Fg(im,lambda c:Q(c,'raju',X(1560,850),X(1440,1900),X(1.02,.66),h,eyes='big',look=(-.9,-.1),brow=.5 if h<e else -.8,mouth='flat' if h<e else 'O',hands=((-250,1090),(200,760))),t),c) if b<t<f_ else (im,c)
FS[23]=s23; FS[37]=s37; FS[16]=s16; FS[29]=s29
SC=[(a,wrapc(i,f)) for i,(a,f) in enumerate(zip([q for q,_ in SC],FS))]
CUTT=sorted({round(TE(w),3) for L in list(INS.values())+list(CAM.values()) for q in L for w in q[:2] if w>=0})
