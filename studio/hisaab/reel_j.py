"""Job + business video. V=1 vertical clips. reel_j.py <long|A|B|C> still out t.. | range f0 f1 out | nframes"""
import sys,os,json,math,subprocess,numpy as np,cv2,skia,soundfile as sf
MODE=sys.argv[1] if len(sys.argv)>1 and sys.argv[1] in('long','A','B','C') else 'long'; V=MODE!='long'; W,H=(1080,1920) if V else (1920,1080); L=lambda h,v:v if V else h
OD=os.environ.get('OD','o/'); w1=json.load(open('work/align1.json')); w2=json.load(open('work/align2.json')); N1=sf.info('work/vo1.wav').duration; OFF=N1+.28
A=lambda i:w1[i][1]; B=lambda i:OFF+w2[i][1]; VEND=OFF+101.55; DUR=VEND+2.6
PF='/usr/share/fonts/truetype/google-fonts/Poppins-%s.ttf'; TF={n:skia.Typeface.MakeFromFile(PF%n) for n in('Light','Medium','Bold')}; F=lambda n,s:skia.Font(TF[n],s)
cl=lambda x:min(1,max(0,x)); eo=lambda x:1-(1-cl(x))**3; eio=lambda x:cl(x)**2*(3-2*cl(x)); pr=lambda t,a,d:cl((t-a)/d); lerp=lambda a,b,u:a+(b-a)*u
back=lambda x:1+2.2*(cl(x)-1)**3+1.2*(cl(x)-1)**2
MIP=skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear); P=lambda c,a=1:skia.Paint(AntiAlias=True,Color=skia.Color(*c[:3],int(255*cl(a))))
CREAM=(255,244,222); GO=(255,206,92); DK=(58,31,8); RED=(170,20,22); GRN=(20,96,56); INK=(38,24,14)
LT=dict(ind=(217,214,255),teal=(207,238,238),och=(255,232,196),green=(210,238,222),plum=(240,216,232),rust=(255,224,200),navy=(208,230,244),night=(204,208,244))
BO=dict(); PL=dict(ind=(29,23,80),teal=(7,68,77),och=CREAM,green=(14,60,44),plum=(74,22,54),rust=(96,24,10),navy=(12,46,80),night=(16,18,52)); PL['och']=(96,44,6)
_c={}
def load(n):
    if n not in _c:
        i=cv2.imread(OD+n+'.png',-1); a=i[...,3].astype(np.float32); dark=i[...,:3].max(2)<10; a0=np.zeros((a.shape[0],1),np.float32) if n.startswith(('spin','t1','t2','t3','tk','th','tp')) else cv2.GaussianBlur(np.median(a[:,:max(8,a.shape[1]//50)],axis=1).astype(np.float32)[:,None],(1,9),0)
        a=np.where(dark&(a<250),np.clip((a-a0-3)/(252-a0)*255*1.05,0,255),a); 
        if not n.startswith('spin'): m=30; r=np.linspace(0,1,m); e=np.ones(a.shape,np.float32); e[:m]*=r[:,None]; e[-m:]*=r[::-1][:,None]; e[:,:m]*=r; e[:,-m:]*=r[::-1]; a=np.where(dark,a*e,a)
        f=a[...,None]/255; p=np.dstack([(i[...,:3]*f).astype(np.uint8),a.astype(np.uint8)]); im=skia.Image.frombytes(cv2.cvtColor(p,cv2.COLOR_BGRA2RGBA).tobytes(),(i.shape[1],i.shape[0]),skia.kRGBA_8888_ColorType,skia.kPremul_AlphaType).withDefaultMipmaps()
        j=json.load(open(OD+n+'.json')) if os.path.exists(OD+n+'.json') else {'o':(.5,.5)}; _c[n]=(im,j)
    return _c[n]
def bg(c,n,t):
    k='bg'+n
    if k not in _c: i=cv2.imread(f'{OD}bg_{n}_{"v" if V else "h"}.png')[:,:,:3]; i=cv2.GaussianBlur(cv2.resize(i,(int(W*1.12),int(H*1.12)),interpolation=cv2.INTER_CUBIC),(0,0),7); q=(i/255.)**dict(och=2.05,rust=1.35).get(n,1.22); m=q.mean(2,keepdims=True); i=np.clip((m+(q-m)*1.22)*255+np.random.default_rng(1).random(i.shape)-.5,0,255).astype(np.uint8); _c[k]=skia.Image.fromarray(cv2.cvtColor(i,cv2.COLOR_BGR2RGBA),skia.kRGBA_8888_ColorType)
    c.drawImage(_c[k],-W*.06+W*.05*math.sin(t*.55),-H*.06+H*.04*math.sin(t*.41+1))
_j={}
def js(n):
    if n not in _j: _j[n]=json.load(open(OD+n+'.json'))
    return _j[n]
def J(n,k='o'): return js(n)[k]
def spr(c,n,x,y,w,rot=0,a=1,key='o',ref=None,sx=1,sy=1,tint=None):
    if n.startswith('chai'): ref='chai'
    im,j=load(n); k=(js(ref) if ref else j)[key]; c.save(); c.translate(x,y); c.rotate(rot); c.scale(sx,sy); q=skia.Paint(Alphaf=cl(a),AntiAlias=True)
    c.drawImageRect(im,skia.Rect.MakeXYWH(-k[0]*w,-k[1]*w,w,w),MIP,q); c.restore()
def anc(n,k,x,y,w,ref=None): j=js(ref or n); return x+(j[k][0]-j['o'][0])*w,y+(j[k][1]-j['o'][1])*w
def drop(c,n,x,y,w,t,a,rot=0,al=1,**k):
    u=t-a
    if u<0: return
    d=.28; hh=H*.9; yy=y-hh*(1-(u/d)**2) if u<d else y-55*abs(math.sin((u-d)*11))*math.exp(-(u-d)*7); s=1-.07*math.exp(-(u-d)*9)*math.cos((u-d)*22) if u>=d else 1; spr(c,n,x,yy,w,rot+(8*(1-u/d) if u<d else 0),sy=s,sx=2-s,a=al,**k)
def tagf(c,n,x,y,w,t,a,rot=0):
    u=t-a
    if u<0: return
    d=.28; yy=y-H*(1-(u/d)**2) if u<d else y-40*abs(math.sin((u-d)*12))*math.exp(-(u-d)*7); r=rot+(14*(1-u/d) if u<d else 6*math.sin((u-d)*10)*math.exp(-(u-d)*3.5))+.8*math.sin(t*1.7+x)
    c.save(); c.translate(x+14,yy+16); c.rotate(r); q=skia.Paint(AntiAlias=True,Color=skia.Color(10,8,6,90),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,w*.03)); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w*.29,-w*.42,w*.58,w*.86),w*.05,w*.05),q); c.restore(); spr(c,n,x,yy,w,r)
def T(c,s,x,y,t,a,sz,col,f='Bold',out=9e9,al='l',mw=9e9):
    k=pr(t,a+.07,.26); q=pr(t,out,.13)
    if k<=0 or q>=1: return
    fo=F(f,sz); wd=fo.measureText(s)
    if wd>mw: fo.setSize(sz*mw/wd); wd=fo.measureText(s)
    X=x-(wd/2 if al=='c' else wd if al=='r' else 0); e=eo(k); c.save(); c.clipRect(skia.Rect.MakeXYWH(-50,y-sz*1.15,W+100,sz*1.6)); c.drawString(s,X,y+(1-e)*sz*.9-q*sz*.4,fo,P(col,e*(1-q))); c.restore()
def HD(c,bgn,l1,l2,t,a,a2=None,out=9e9,y=None,x=None,al=None,s1=None,s2=None,hi=None,mw=None):
    """two tier headline, left on wide, centred on tall"""
    al=al or L('l','c'); x=x if x is not None else (W/2 if al=='c' else 110); y=y or L(300,360); s1=s1 or L(78,72); s2=s2 or L(104,96); mw=mw or L(W-220 if al=='c' else 740,930)
    T(c,l1,x,y,t,a,s1,LT[bgn],'Light',out,al,mw); T(c,l2,x,y+s2*1.16,t,a2 if a2 is not None else a+.12,s2,hi or BO.get(bgn,CREAM),'Bold',out,al,mw)
def lab(c,p,q,s1,s2,t,a,col,al='l',out=9e9,c2=None,z=1):
    k=pr(t,a,.32)*(1-pr(t,out,.14))
    if k<=0: return
    x,y=p; f1,f2=F('Bold',L(44,45)*z),F('Medium',L(38,39)*z); wt=max(f1.measureText(s1),f2.measureText(s2)); xs=(x-16 if q[0]<x else x+f1.measureText(s1)+16) if al=='l' else (x+16 if q[0]>x else x-f1.measureText(s1)-16); ys=y-14; u=eo(k); e=(lerp(xs,q[0],u),lerp(ys,q[1],u)); c.drawLine(xs,ys,*e,skia.Paint(AntiAlias=True,Color=skia.Color(*col),StrokeWidth=3)); c.drawCircle(*e,8,P(col))
    for s,f,dy,cc in((s1,f1,0,col),(s2,f2,L(43,46)*z,c2 or col)): wd=f.measureText(s); c.drawString(s,x-(wd if al=='r' else 0),y+dy,f,P(cc,k))
def pill(c,s,x,y,t,a,col=RED,fg=(255,250,240),sz=54,rot=-3,out=9e9):
    k=pr(t,a,.2)*(1-pr(t,out,.14))
    if k<=0: return
    e=eo(k); z=1+.7*(1-e); f=F('Bold',sz); wd=f.measureText(s)+sz*.9; c.save(); c.translate(x,y); c.rotate(rot); c.scale(z,z); r=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-wd/2,-sz*.78,wd,sz*1.5),sz*.28,sz*.28); c.save(); c.translate(8,10); c.drawRRect(r,skia.Paint(AntiAlias=True,Color=skia.Color(20,12,8,int(100*e)),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,12))); c.restore(); c.drawRRect(r,P(col,e)); c.drawString(s,-f.measureText(s)/2,sz*.35,f,P(fg,e)); c.restore()
def mark(c,ok,x,y,t,a,r=52):
    k=pr(t,a,.22)
    if k<=0: return
    z=back(k); c.save(); c.translate(x,y); c.scale(z,z); c.drawCircle(4,7,r,skia.Paint(AntiAlias=True,Color=skia.Color(10,8,6,90),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,9))); c.drawCircle(0,0,r,P(GRN if ok else RED)); q=skia.Paint(AntiAlias=True,Color=skia.Color(*CREAM),Style=skia.Paint.kStroke_Style,StrokeWidth=r*.2,StrokeCap=skia.Paint.kRound_Cap); p=skia.Path()
    if ok: p.moveTo(-r*.42,r*.03); p.lineTo(-r*.10,r*.36); p.lineTo(r*.45,-r*.32)
    else: p.moveTo(-r*.34,-r*.34); p.lineTo(r*.34,r*.34); p.moveTo(r*.34,-r*.34); p.lineTo(-r*.34,r*.34)
    q.setStrokeJoin(skia.Paint.kRound_Join); c.drawPath(p,q); c.restore()
def cam(c,t,a=0,z0=1.0,z1=1.05,d=5,sh=()):
    z=lerp(z0,z1+.03,eio(pr(t,a,d)))+.028; m=max([9*(1-pr(t,s,.24)) for s in sh if s<t<s+.24]+[0]); c.translate(W/2+15*math.sin(t*1.7)+m*math.sin(t*95),H/2+11*math.sin(t*2.1+1)+m*math.cos(t*83)); c.rotate(.55*math.sin(t*1.25)); c.scale(z,z); c.translate(-W/2,-H/2)
def tt(c,n,x,y,h,t,a,col,al='l',mw=9e9,out=9e9):
    """Devanagari title image; h = font size; y = baseline"""
    k=pr(t,a,.28)*(1-pr(t,out,.14))
    if k<=0: return
    if 'tt'+n not in _c: i=cv2.imread(f'o/tt_{n}.png',-1)[...,3]; _c['tt'+n]=skia.Image.fromarray(np.dstack([np.zeros(i.shape+(3,),np.uint8),i]),skia.kRGBA_8888_ColorType,skia.kUnpremul_AlphaType)
    im=_c['tt'+n]; z=h/160; z=min(z,mw/im.width()); X=x-(im.width()*z/2 if al=='c' else 0); e=eo(k); q=skia.Paint(Alphaf=e,ColorFilter=skia.ColorFilters.Blend(skia.Color(*col),skia.BlendMode.kSrcIn)); c.drawImageRect(im,skia.Rect.MakeXYWH(X,y-206*z+(1-e)*h*.6,im.width()*z,300*z),MIP,q)
def ck(c,x,y,w,wo=0,hr=6,mn=0,hl=0):
    """clock centred at x,y. wo wedge offset 0..1, hr hour hand (float), mn minutes"""
    spr(c,'clock',x,y,w,key='c'); d=.055*w*back(wo) if wo>0 else 0; spr(c,'ck_wedge',x-d*.70,y+d*.70,w*(1+.05*hl),key='c')
    if wo<0: return
    spr(c,'ck_hour',x,y,w,hr*30,key='c'); spr(c,'ck_minute',x,y,w,mn*6,key='c'); spr(c,'ck_hub',x,y,w,key='c')
TK=('tum','food','box','gst','app')
def tif(c,x,y,w,pf,gaps,lid=0,la=1,dy=None,up=None):
    """tiers bottom to top. gaps: 5 gaps under each tier (px). returns side anchors"""
    out={}; Y=y
    for n,g in zip(TK,gaps):
        s=pf+'_'+n; Y-=g; spr(c,s,x,Y,w); out[n]=anc(s,'side',x,Y,w); o,tp=J(s),J(s,'top'); Y+=(tp[1]-o[1])*w
    if la>0: spr(c,'T_lid',x,Y-lid,w,a=la)
    out['y']=Y; return out
def mini():
    if 'mini' not in _c: s=skia.Surface(300,420); tif(s.getCanvas(),150,360,300,'T',[0,3,3,3,3]); _c['mini']=s.makeImageSnapshot().withDefaultMipmaps()
    return _c['mini']
def img(c,im,x,y,w,a=1): h=w*im.height()/im.width(); c.drawImageRect(im,skia.Rect.MakeXYWH(x-w/2,y-h*.857,w,h),MIP,skia.Paint(Alphaf=cl(a)))
def grid(c,kind,n,cols,x0,y0,dx,dy,w,t,a,d,hi0=9e9):
    for i in range(n):
        u=(t-a-d*i/max(1,n))/.16
        if u<=0: break
        z=back(u); x=x0+(i%cols)*dx; y=y0+(i//cols)*dy; bob=2.5*math.sin(t*3+i*.7)
        if kind=='mini': img(c,mini(),x,y+bob,w*z)
        else: spr(c,kind if i<hi0 else 'chai21',x,y+bob,w*z)
def ex(c,b,s='Example hisaab'): 
    f=F('Medium',L(31,30)); wd=f.measureText(s); c.drawString(s,L(440,540-wd/2),L(H-54,1500),f,P(CREAM,1))
# ---------------------------------------------------------------- scenes, t = time in the full video
def s1(c,t):
    bg(c,'ind',t); u=eio(pr(t,-.1,1.7)); c.save(); cam(c,t,0,1.0,1.07,3.4,(.5,)); hr=lerp(9,18,u); ck(c,1420,545,1130,pr(t,.45,.35),hr,(hr%1)*60*1 if u<1 else 0); c.restore()
    k=pr(t,.55,.3); T(c,'3 ghante',1176,745,t,.6,46,INK,al='c'); T(c,'tumhare',1176,788,t,.7,36,INK,'Medium',al='c'); T(c,'9 se 6',1560,420,t,.35,40,(255,255,255),al='c'); T(c,'office',1560,463,t,.42,32,(255,255,255),'Medium',al='c')
    tt(c,'d1',110,430,112,t+.4,0,LT['ind']); tt(c,'d2',110,565,118,t+.4,0,CREAM); tt(c,'d3',110,668,58,t,A(4)-.1,GO)
def three(c,t,b,xs,y,names,ts,sub=None,tl=None):
    for i,(x,n,a) in enumerate(zip(xs,('chai','tif','wash'),ts)):
        u=t-a
        if u<0: continue
        if n=='chai': drop(c,'cup',x,y,470,t,a)
        elif n=='tif':
            d=.28; yy=y-H*.9*(1-(u/d)**2) if u<d else y; g=14*math.exp(-max(0,u-d)*6)*abs(math.sin(max(0,u-d)*14)); tif(c,x,yy,400,'T',[0,3+g,3+g,3+g,3+g],2+g)
        else: drop(c,'wash',x,y,600,t,a); u2=t-a; (u2>.45) and spr(c,'spin%02d'%(int(t*18)%12),x,y,600,ref='wash')
        T(c,names[i],x,y+80,t,(tl or ts)[i]+.15,44,CREAM,al='c'); sub and T(c,sub[i],x,y+126,t,(tl or ts)[i]+.25,34,LT[b],'Medium',al='c')
def s2(c,t):
    bg(c,'green',t); c.save(); cam(c,t,A(8),1,1.04,4,(A(11)+.2,A(12)+.2,A(15)+.2)); three(c,t,'green',(460,960,1460),850,('Chai','Cloud kitchen','Laundry'),(A(11)-.2,A(12)-.2,A(15)-.2)); c.restore(); T(c,'3 business',960,170,t,A(8)-.05,96,CREAM,al='c')
def s3(c,t):
    bg(c,'plum',t); p=eio(pr(t,A(28)-.30,.45))+eio(pr(t,A(36)-.30,.45)); q=[(A(16),A(22)),(A(28),A(28)),(A(36),A(36))]
    for i,(a0,a) in enumerate(q):
        X=(i-p)*W
        if abs(X)>W: continue
        c.save(); c.translate(X,0); c.save(); cam(c,t,a,1,1.05,5)
        if i==0:
            u=t-A(22); 
            for k in range(3): x=1220+k*230; y=800-40*abs(math.sin(t*3.2+k*.9)); spr(c,'coin',x,y,560,6*math.sin(t*2+k))
        elif i==1: grid(c,'cup',15,5,1080,400,165,205,215,t,A(30),1.2)
        else: ck(c,1420,545,1000,pr(t,A(39),.3),18+(t-A(36))*.5,(t*40)%60)
        c.restore(); f=F('Light',330); c.drawString(str(i+1),104,470,f,P(GO,eo(pr(t,a-.1,.3)))); c.restore()
    for (i,a,o,l1,l2) in((0,A(22)-.05,A(28)-.35,'Ek bikri par','kitna bachta hai?'),(1,A(28)-.05,A(36)-.35,'Roz kitni','bikri chahiye?'),(2,A(36)-.05,9e9,'Tum office mein,','kaam kaun karega?')): HD(c,'plum',l1,l2,t,a,a+.5,o,y=640)
    T(c,'3 sawaal',110,640,t,A(16),104,CREAM,out=A(22)-.15)
def s4(c,t):
    bg(c,'teal',t); X,Y,w=L(1420,660),L(965,1380),L(960,880); c.save(); cam(c,t,A(46),1,1.06,11,(A(49)+.28,)); f1=9*(pr(t,A(54)-.1,A(61)-A(54)-.2)); f2=12*eio(pr(t,A(66)-.1,1.9)); f=int(round(f1+f2)) if f2>0 else int(f1); spr(c,'chai%02d'%min(21,f),X,Y,w,ref='chai',)
    lo=anc('chai','low',X,Y,w); up=anc('chai','up',X,Y,w); c.restore()
    if not V: tagf(c,'t15',1000,450,400,t,A(49)-.1,-5); HD(c,'teal','Business 1','Chai',t,A(46)-.05,A(48)-.1,A(54)-.2)
    HD(c,'teal','₹15 ki chai mein','kharcha kitna?',t,A(54)-.1,out=A(66)-.2); HD(c,'teal','₹15 ki chai mein','bacha kitna?',t,A(66)-.1,A(68)-.1)
    for i,(s,k) in enumerate((('Doodh',54),('Patti',55),('Cheeni',56),('Cup',57),('Gas',59))): T(c,s,L(110+[0,180,320,500,630][i],[90,290,470,680,830][i]),L(530,560),t,A(k)-.05,L(38,42),GO,'Medium',A(66)-.2)
    lab(c,L((620,860),(70,1290)),lo,'KHARCHA ₹6.60','sab milakar',t,A(62)-.1,CREAM,'l'); lab(c,L((620,690),(70,850)),up,'BACHE ₹8.40','tumhare paas',t,A(69)-.1,GO,'l',c2=CREAM); ex(c,'teal')
def s5(c,t):
    bg(c,'green',t); X,Y=L(1425,540),L(945,1210); c.save(); cam(c,t,A(73),1,1.05,8,(A(77)+.2,A(80)+.2,A(83)+.2)); spr(c,'stall',X,Y,L(1030,1050)); c.restore()
    HD(c,'green','Dukaan ka','mahine ka kharcha',t,A(73)-.05,A(76)-.1,s2=L(88,92))
    for n,k,(x,y),r in(('tkir',77,L((250,720),(210,1180)),-6),('thel',80,L((530,745),(545,1210)),3),('tpan',83,L((810,720),(875,1180)),7)): tagf(c,n,x,y,L(400,430),t,A(k)-.15,r)
    pill(c,'= ₹25,000',L(530,540),L(912,620),t,A(91)-.1,GO,INK,L(76,84)); ex(c,'green')
def s6(c,t):
    bg(c,'rust',t); g=A(114)-.1; z=eio(pr(t,g-.2,.5)); c.save(); cam(c,t,A(93),1,1.03,9)
    if V: s=lerp(1,.55,z); c.translate(540,640); c.scale(s,s); c.translate(-540,-640); grid(c,'cup',180 if t>g else 100,10,120,720,93,76 if 1 else 0,120,t,A(94)-.1 if t<g else A(94)-9,A(97)-A(94)+.5 if t<g else .01,100) if t<g else (grid(c,'cup',100,10,120,720,93,76,120,t,0,.01),[spr(c,'chai21',120+(i%10)*93,720+(i//10)*76,120*back((t-g-(i-100)*.016)/.16)) for i in range(100,180) if t>g+(i-100)*.016])
    else:
        s=lerp(1,.68,z); c.translate(960,lerp(0,85,z)); c.scale(s,s); c.translate(-960,0)
        for i in range(180):
            a=A(94)-.1+i*.0095 if i<100 else g+(i-100)*.016
            if t<a: continue
            spr(c,'cup' if i<100 else 'chai21',105+(i%20)*90,560+(i//20)*88+2.5*math.sin(t*3+i*.7),118*back((t-a)/.16))
    c.restore()
    HD(c,'rust','Roz 100 cup:','kharcha barabar.',t,A(94)-.1,A(98)-.1,A(102)-.1,y=L(200,330),al='c'); HD(c,'rust','100 cup tak','tumhari kamai ₹0.',t,A(102)-.05,A(105)-.1,A(108)-.1,y=L(200,330),al='c',hi=GO); HD(c,'rust','Khud ke liye ₹20,000?','Roz 180 cup.',t,A(108)-.05,A(116)-.1,y=L(200,330),al='c',hi=GO); ex(c,'rust')
def s7(c,t):
    bg(c,'ind',t); X,Y=L(1420,540),L(545,980); w=L(1130,1060); c.save(); cam(c,t,A(123),1,1.06,5.5,(A(134),)); u=eio(pr(t,A(126)-.1,1.0)); hr=lerp(9,18,u)+3*eio(pr(t,A(134),1.1)); ck(c,X,Y,w,pr(t,A(133),.35),hr,(hr%1)*60 if u<1 else 0,.5+.5*math.sin(t*5) if t>A(134) else 0); c.restore()
    T(c,'9 se 6',X+w*.125,Y-w*.11,t,A(126)-.05,L(42,44),(255,255,255),al='c'); T(c,'office',X+w*.125,Y-w*.07,t,A(129)-.05,L(32,36),(255,255,255),'Medium',al='c'); T(c,'3 ghante',X-w*.215,Y+w*.19,t,A(135)-.05,L(46,46),INK,al='c')
    HD(c,'ind','Ab','ghadi dekho.',t,A(123)-.05,A(124)-.05,A(130)-.1); HD(c,'ind','Office ke baad','sirf 3 ghante.',t,A(130)-.05,A(134),hi=GO)
def belt(c,t,kind,y,w,gap,per,x0=None):
    sp=gap/per; o=(t*sp)%gap; c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-60,y+w*.03,W+120,w*.13),20,20),P((10,30,34),.55)); 
    for i in range(int(W/gap)+3): 
        x=-gap+i*gap-((o))+gap; 
        for q in(0,): (img(c,mini(),x,y+w*.07,w) if kind=='mini' else spr(c,kind,x,y+w*.05,w))
def s8(c,t):
    bg(c,'teal',t); c.save(); cam(c,t,A(137),1,1.03,5); belt(c,t,'cup',L(930,1330),L(440,470),L(380,400),.62); X,Y,w=L((1480,350,560),(540,700,450)); ck(c,X,Y,w,1,19,(t-A(137))*32); c.restore()
    HD(c,'teal','3 ghante mein 100 cup:','har 2 minute mein 1.',t,A(137)-.05,A(142)-.1,A(149)-.1,y=L(250,340),hi=GO); HD(c,'teal','Akele','nahi hoga.',t,A(149)-.05,A(150)-.1,y=L(250,340))
def s9(c,t):
    bg(c,'green',t); X,Y=L(1420,540),L(945,1300); c.save(); cam(c,t,A(152),1.0,1.07,6,(A(158)+.2,)); spr(c,'stall',X,Y,L(1040,1080)); c.restore(); tagf(c,'thel',X+L(-20,0),Y-L(60,70),L(330,330),t,A(158)-.1,-4)
    HD(c,'green','Dukaan tum nahi,','helper chalayega.',t,A(152)-.05,A(158)-.1,A(161)-.1); HD(c,'green','Helper achha mila,','to hi ye business.',t,A(161)-.05,A(164)-.1,hi=GO)
def phoneui(c,x,y,w,t):
    spr(c,'phone',x,y,w); a,b,d=[anc('phone',k,x,y,w) for k in 'abd']; ww=b[0]-a[0]; hh=d[1]-a[1]; c.save(); c.translate(*a); c.scale(ww/420,ww/420); hh=hh*420/ww; r=skia.RRect.MakeRectXY(skia.Rect.MakeWH(420,hh),62,62); c.clipRRect(r,True); c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,0),(0,hh)],[skia.Color(120,40,6),skia.Color(70,18,4)])))
    f=F('Bold',30); s='NAYA ORDER'; c.drawString(s,210-f.measureText(s)/2,110,f,P(GO)); u=t-A(182)+.1
    for i,(s,v) in enumerate((('Dal chawal','₹180'),('Paneer roti','₹170'))):
        k=eo(pr(t,A(177)+.15+i*.3,.3)); yy=170+i*130; c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(30,yy+60*(1-k),360,106),24,24),P(CREAM,k)); c.drawString(s,54,yy+64+60*(1-k),F('Medium',32),P(INK,k)); f=F('Bold',32); c.drawString(v,366-f.measureText(v),yy+64+60*(1-k),f,P(RED,k))
    k=eo(pr(u,0,.25)); f=F('Bold',104); s='₹350'; z=lerp(1.5,1,k); c.save(); c.translate(210,600); c.scale(z,z); c.drawString(s,-f.measureText(s)/2,30,f,P(CREAM,k)); c.restore(); q=.5+.5*math.sin(t*6); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(40,hh-150,340,90),45,45),P(GO,k*(.75+.25*q))); f=F('Bold',34); s='ACCEPT'; c.drawString(s,210-f.measureText(s)/2,hh-93,f,P(INK,k)); c.restore()
def s10(c,t):
    bg(c,'och',t); c.save(); cam(c,t,A(169),1,1.06,7,(A(182),)); e=eo(pr(t,A(171)-.3,.5)); phoneui(c,1420,1010+900*(1-e),1000,t); c.restore()
    HD(c,'och','Business 2','Cloud kitchen',t,A(169)-.05,A(171)-.1,A(182)-.2); HD(c,'och','Ek order aaya:','₹350',t,A(182)-.1,A(183),s2=190)
    for s,x,k in(('Table',110,174),('Waiter',330,176)):
        T(c,s,x,560,t,A(k)-.1,50,CREAM,'Medium',A(182)-.2); q=eo(pr(t,A(k)+.15,.2))*(t<A(182)-.2); q and c.drawLine(x-6,543,x-6+q*(F('Medium',50).measureText(s)+12),543,skia.Paint(AntiAlias=True,Color=skia.Color(*RED),StrokeWidth=7))
    T(c,'Order seedha app se',110,640,t,A(177),44,CREAM,'Bold',A(182)-.2)
def lys(s,ks,gap,up=0):
    """label heights next to each tier, never closer than gap"""
    o=[]; 
    for k in ks: y=s[k][1]+10; o.append(min(y,(o[-1]-gap) if o else 9e9))
    return o
def s11(c,t,hook=0):
    bg(c,'och',t); X,Y,w=L(1340,450),L(975,1385),L(770,690); G=L(44,46); tm=(A(213),A(206),A(204),A(202),A(194)); ts=dict(lid=A(189)-.1)
    op=[0]+[4+G*back(pr(t,a-.12,.3)) if t>a-.12 else 4 for a in (A(206),A(204),A(202),A(194))]
    op=[0]+[o+(7*math.sin(t*2.6+i*.9) if o>20 else 0) for i,o in enumerate(op[1:])]
    lid=L(170,170)*eo(pr(t,A(189)-.05,.5)); la=1-pr(t,A(193),.35); c.save(); cam(c,t,A(189),1,1.03,14); s=tif(c,X,Y,w,'T',op,2+lid,la); c.restore()
    ly=lys(s,TK,L(100,106)); x=L(1660,770); n=(('tum','TUM','₹125',213,CREAM),('food','SAAMAAN','₹112',206,CREAM),('box','DABBA','₹14',204,CREAM),('gst','GST','₹15',202,CREAM),('app','APP','₹84',194,CREAM))
    for (k,a_,b_,i,co),y in zip(n,ly): lab(c,(x,y),s[k],a_,b_,t,A(i)-.05,co,'l')
    HD(c,'och','₹350 ka order.','Tiffin kholo.',t,A(189)-.05,A(190),A(213)-.15); HD(c,'och','Tumhare paas','kareeb ₹125.',t,A(213)-.05,A(216)-.1); T(c,'Kiraya aur salary abhi baaki',L(110,540),L(530,1445),t,A(220)-.05,L(44,42),CREAM,'Bold',al=L('l','c')); ex(c,'och')
def s12(c,t):
    bg(c,'plum',t); X,Y,w=L(1330,450),L(900,1300),L(860,800); a=A(230)-.1; g=[0]+[L(72,82)*back(pr(t,A(235)-.1+.0*i,.35)) if t>A(235)-.1 else 3 for i in range(4)]; g=[0]+[o+(6*math.sin(t*2.6+i*.9) if o>30 else 0) for i,o in enumerate(g[1:])]; c.save(); cam(c,t,A(227),1,1.05,4.5); s=tif(c,X,Y,w,'S',g,2,1-pr(t,A(235)-.2,.2)); c.restore(); x=L(1625,770); Lq=lys(s,TK,L(94,106))
    for k,a_,b_,y,co in(('tum','TUM','₹26',Lq[0],GO),('food','SAAMAAN','₹32',Lq[1],CREAM),('box','DABBA','₹14',Lq[2],CREAM),('gst','GST','₹4',Lq[3],CREAM),('app','APP','₹24',Lq[4],CREAM)): lab(c,(x,y),s[k],a_,b_,t,A(235)+.15 if k!='tum' else A(237)-.1,co,'l')
    HD(c,'plum','Wahi hisaab,','₹100 ka order.',t,A(227)-.05,A(230)-.1,A(236)-.1); HD(c,'plum','₹100 mein se','bache sirf ₹26.',t,A(236)-.05,A(237),hi=GO); ex(c,'plum')
def s13(c,t):
    bg(c,'rust',t); y=L(810,1240); c.save(); cam(c,t,A(240),1,1.05,7,(A(247)+.2,A(250)+.2,A(254)+.2)); xs=L((470,960,1450),(300,780,540)); ys=L((y,y,y),(1000,1000,1330))
    k=1-eo(pr(t,A(247)-.45,.3))
    if k>0: tif(c,W/2,y+60+H*.6*(1-k),L(640,700),'S',[0]+[10+7*math.sin(t*3+i) for i in range(4)],10); t<A(247)-.42 and mark(c,0,W/2+L(270,290),y-L(150,170),t,A(245)-.05,L(64,70))
    for n,x,yy,k in zip(('roti','sabzi','meetha'),xs,ys,(247,250,254)): drop(c,n,x,yy,L(620,600),t,A(k)-.2); T(c,('Roti','Sabzi','Meetha')[xs.index(x)],x,yy+L(95,105),t,A(k),44,CREAM,al='c')
    c.restore(); HD(c,'rust','Chhota order','mat becho.',t,A(240)-.05,A(245)-.15,A(255)-.15,y=L(200,340),al='c'); HD(c,'rust','Order','bada karo.',t,A(255)-.1,A(256)-.1,y=L(200,340),al='c',hi=GO)
def s14(c,t):
    bg(c,'och',t); c.save(); cam(c,t,A(258),1,1.03,5.5); n=31; cols=L(11,6); dx=L(150,155); x0=(W-dx*(cols-1))/2
    grid(c,'mini',n,cols,x0,L(570,700),dx,L(190,150),L(135,110),t,A(262),1.4); c.restore(); HD(c,'och','Roz 31 order,','sirf kharcha nikaalne ko.',t,A(265)-.15,A(269)-.1,y=L(190,330),al='c'); HD(c,'och','Aisi ek','kitchen ko...',t,A(258)-.05,A(262)-.1,A(265)-.2,y=L(190,330),al='c'); ex(c,'och')
def s15(c,t):
    bg(c,'night',t); h=A(289)-.1
    if t<h:
        c.save(); cam(c,t,A(274),1,1.04,5); belt(c,t,'mini',L(940,1300),L(300,330),L(420,440),1.1); X,Y,w=L((1480,350,560),(540,710,450)); ck(c,X,Y,w,1,19+pr(t,A(274),5)*3,(t-A(274))*50); c.restore()
        HD(c,'night','Sirf raat ke','3 ghante?',t,A(274)-.05,A(279)-.1,A(282)-.1,y=L(250,340)); HD(c,'night','Har 6 minute mein','1 order.',t,A(282)-.05,A(287)-.1,y=L(250,340),hi=GO)
    else:
        c.save(); cam(c,t,h,1,1.05,2.5,(h+.28,h+.45)); X=L((1180,1600),(310,770)); Y=L(870,1230); drop(c,'hat',X[0],Y,L(620,620),t,h); drop(c,'hat',X[1],Y,L(620,620),t,h+.16); c.restore(); HD(c,'night','Ye 2 logon ka kaam hai,','1 ka nahi.',t,h,A(295)-.1,hi=GO,s1=L(66,70))
def wsh(c,x,y,w,t): spr(c,'wash',x,y,w); spr(c,'spin%02d'%(int(t*18)%12),x,y,w,ref='wash')
def s16(c,t):
    bg(c,'navy',t); c.save(); cam(c,t,B(0),1,1.05,8.5,(B(3)+.2,B(8)+.2,B(16)+.2)); wsh(c,1430,985,1130,t); c.restore(); HD(c,'navy','Business 3','Laundry',t,B(0)-.02,B(2)-.1,B(16)-.1); HD(c,'navy','Ek order par','bache ₹150.',t,B(16)-.05,B(17)-.1,hi=GO)
    for n,x,k,r in(('t250',270,3,-6),('t100',570,14,3),('t150',870,17,7)): tagf(c,n,x,740,400,t,B(k)-.2,r)
    for s,x,k in(('−',420,14),('=',720,17)): T(c,s,x,760,t,B(k),90,CREAM,al='c')
    T(c,'Sabun, packing, delivery',570,955,t,B(8)-.05,34,LT['navy'],'Medium',al='c'); 
def s17(c,t):
    bg(c,'navy',t); g=B(36)-.1
    if t<g:
        c.save(); cam(c,t,B(19),1.02,1.08,7.5,(B(34),)); wsh(c,1430,985,1130,t); c.restore(); HD(c,'navy','Mahine ka kharcha','sabse bada.',t,B(19)-.05,B(24)-.1)
        for i,(s,k) in enumerate((('Machine',27),('Jagah',28),('Staff',29),('Bijli',30))): pill(c,s,(230,520,230,520)[i],(560,560,690,690)[i],t,B(k)-.05,CREAM,INK,46,(-2,2,2,-2)[i])
        pill(c,'₹90,000',400,850,t,B(34)-.05,GO,INK,84)
    else:
        c.save(); cam(c,t,g,1,1.04,3.6); grid(c,'bag',20,10,195,650,170,240,235,t,B(36)-.05,2.2); c.restore(); HD(c,'navy','Mahine ke 600 order,','roz ke 20.',t,g+.05,B(42)-.05,y=220,al='c',hi=GO)
    ex(c,'navy')
def s18(c,t):
    bg(c,'green',t); a2=OFF+24.1; c.save(); cam(c,t,B(45),1,1.05,8); Y=850
    z=1-eo(pr(t,B(56)-.6,.35))
    if z>0: ck(c,960,650+900*(1-z),760,1,18+(t-B(45))*.8,((t-B(45))*48)%60)
    drop(c,'cup',460,Y,470,t,B(56)-.5)
    for k in range(3):
        if t>B(56): q=(t*.8+k/3)%1; c.drawCircle(420+k*40+14*math.sin(t*3+k*2),Y-430-q*110,16+22*q,skia.Paint(AntiAlias=True,Color=skia.Color(255,255,255,int(80*(1-q)*(1-pr(t,B(56),2.5)))),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,12)))
    v=t-(a2-.3)
    if v>0: tif(c,960,Y-H*.9*(1-(min(v,.28)/.28)**2),400,'T',[0,3,3,3,3],2)
    drop(c,'folded',1460,Y,600,t,B(64)-.35); c.restore()
    mark(c,0,590,440,t,B(56)+.15); mark(c,0,1110,440,t,a2+.4); mark(c,1,1620,500,t,B(66)-.05,64)
    T(c,'Chai',460,Y+85,t,B(56)-.2,44,CREAM,al='c'); T(c,'Khaana',960,Y+85,t,a2,44,CREAM,al='c'); T(c,'Kapde',1460,Y+85,t,B(64)-.1,44,GO,al='c')
    HD(c,'green','Naukri waale ke liye','ek badi baat.',t,B(45)-.05,B(52)-.1,B(56)-.15,y=190,al='c'); HD(c,'green','Kaun intezaar','kar sakta hai?',t,B(56)-.1,y=190,al='c',out=B(64)-.1); HD(c,'green','Kapde','intezaar kar lete hain.',t,B(64)-.05,y=190,al='c',hi=GO)
def s19(c,t):
    p=eio(pr(t,B(72)-.25,.4))+eio(pr(t,B(76)-.25,.4))
    for i,(b,n,l1,l2,a) in enumerate((('rust','bag','Shaam ko','kapde uthao.',B(68)),('night','wash','Raat ko','machine chalao.',B(72)),('teal','folded','Subah office se pehle','de do.',B(76)))):
        X=(i-p)*W
        if abs(X)>=W: continue
        c.save(); c.translate(X,0); c.clipRect(skia.Rect.MakeWH(W,H)); bg(c,b,t)
        c.save(); cam(c,t,a,1,1.06,2)
        if n=='wash': wsh(c,1400,985,1130,t)
        else: spr(c,n,1400,900-26*abs(math.sin((t-a)*5))*math.exp(-(t-a)*1.5),1000)
        c.restore(); HD(c,b,l1,l2,t,a-.2,a+.25,y=440); c.restore()
def s20(c,t):
    bg(c,'plum',t); c.save(); cam(c,t,B(82),1,1.05,8); three(c,t,'plum',(460,960,1460),790,('100 cup','31 order','20 order'),(B(82)+.1,B(83),B(85)),('roz','roz','roz'),(B(89)-.3,B(93)-.3,B(97)-.3)); c.restore(); HD(c,'plum','Teeno ko','saath rakho.',t,B(82)-.05,B(85)-.1,y=170,al='c',s1=64,s2=84)
def s21(c,t):
    bg(c,'ind',t); b=B(116)-.1; c.save(); cam(c,t,B(99),1,1.07,9)
    if t<b: hr=9+((t-B(99))*.9)%9; ck(c,1420,545,1090,0,hr,(hr%1)*60)
    else: wsh(c,1210,985,860,t); drop(c,'folded',1640,960,520,t,b+.1)
    c.restore(); HD(c,'ind','Sirf number','mat dekho.',t,B(99)-.05,B(101)-.1,B(105)-.1,y=400); HD(c,'ind','Main office mein hoon.','Kaam ruk sakta hai?',t,B(105)-.05,B(110)-.1,b,y=400,s2=82); HD(c,'ind','Jo kaam ruk sakta hai,','naukri ke saath chalega.',t,b,B(121)-.1,y=400,s1=70,s2=70,hi=GO)
    if t>=b: mark(c,1,1640,480,t,B(125)-.1,70)
KEYS=[]
def s22(c,t):
    bg(c,'plum',t); X,Y,w=L(1420,540),L(985,1440),L(1080,1000); c.save(); cam(c,t,B(128),1,1.05,14); spr(c,'calc',X,Y,w); a_,b_,d_=[anc('calc',k,X,Y,w) for k in 'abd']
    st=[(B(138),'15'),(B(141),'15 − 6.60'),(B(143),'= 8.40'),(B(149),'25,000'),(B(152),'25,000 ÷ 8.40'),(B(157),'÷ 30'),(B(162),'= 99')]; s=''
    for q,v in st:
        if t>=q-.05: s,q0=v,q
    if s:
        f=F('Bold',(b_[0]-a_[0])*.19); ww=f.measureText(s); mx=(b_[0]-a_[0])*.88
        if ww>mw_(mx): f.setSize(f.getSize()*mx/ww); ww=f.measureText(s)
        c.drawString(s,b_[0]-(b_[0]-a_[0])*.06-ww,(a_[1]+d_[1])/2+f.getSize()*.36,f,P(GO if '=' in s else CREAM,eo(pr(t,q0-.05,.15))))
    for q,ks in((B(138),(8,5)),(B(141),(11,6,13,12)),(B(143),(15,)),(B(149),(9,5,12)),(B(152),(3,1,13,4)),(B(157),(3,10,12)),(B(162),(15,))):
        for j,k in enumerate(ks):
            u=pr(t,q+j*.13-.05,.2)
            if 0<u<1: x,y=anc('calc','k%d'%k,X,Y,w); r=w*.052; c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x-r,y-r,2*r,2*r),r*.4,r*.4),P((255,255,255),.55*(1-u)))
    for i,k in enumerate('789÷456×123−0.%='): x,y=anc('calc','k%d'%i,X,Y,w); f=F('Bold',w*.05); c.drawString(k,x-f.measureText(k)/2,y+w*.018,f,P(CREAM if k!='=' else INK))
    c.restore()
    if not V: HD(c,'plum','Koi aur business?','Hisaab yahi hai.',t,B(128)-.05,B(133)-.1,B(138)-.1)
    for i,(l1,l2,a) in enumerate((('Daam − kharcha','= ek bikri ki bachat',B(138)),('Mahine ka kharcha','÷ bachat',B(149)),('Phir ÷ 30','= roz ke grahak',B(157)))):
        if V: o=[B(149),B(157),9e9][i]-.12; HD(c,'plum',l1,l2,t,a-.05,a+.8,o,s2=80,hi=GO if i==2 else None)
        else: y=330+i*210; k=eo(pr(t,a-.05,.25)); k and (c.drawCircle(150,y-16,40,P(GO,k)),c.drawString(str(i+1),150-F('Bold',44).measureText(str(i+1))/2,y,F('Bold',44),P(INK,k))); T(c,l1,225,y-20,t,a-.05,48,LT['plum'],'Light'); T(c,l2,225,y+42,t,a+(.9 if i!=1 else .6),56,GO if i==2 else CREAM)
    if t>B(138)-.1: ex(c,'plum','Example: chai ki dukaan')
mw_=lambda x:x
def s23(c,t):
    bg(c,'green',t); X,Y=L(1420,540),L(945,1300); c.save(); cam(c,t,B(169),1,1.06,4.5); spr(c,'stall',X,Y,L(1040,1080)); c.restore(); n=int(99*eio(pr(t,B(170),1.4))); pill(c,'Grahak roz: %d'%n,X,Y-L(60,60),t,B(169)-.05,CREAM,INK,L(50,54),0)
    HD(c,'green','Pehle utne grahak','laakar dikhao.',t,B(169)-.05,B(172)-.1,B(174)-.1); HD(c,'green','Uske baad','naukri chhodne ki socho.',t,B(174)-.05,B(176)-.1,s2=L(66,76),hi=GO)
def s24(c,t):
    bg(c,'navy',t); X,Y,w=L(1400,540),L(1030,1400),L(1130,1080); e=eo(pr(t,B(180)+.25,.5)); c.save(); cam(c,t,B(180),1,1.07,8); c.translate(0,H*(1-e)); c.save(); c.translate(X,Y-500); c.rotate(3); c.translate(-X,-(Y-500)); a_,b_,d_=[anc('page',k,X,Y,w) for k in 'abd']; ww=b_[0]-a_[0]; hh=d_[1]-a_[1]; c.drawRect(skia.Rect.MakeXYWH(a_[0]+22,a_[1]+26,ww,hh),skia.Paint(AntiAlias=True,Color=skia.Color(4,10,20,120),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,26))); spr(c,'page',X,Y,w); c.translate(*a_); z=ww/620; c.scale(z,z)
    f=F('Bold',48); c.drawString('OFFER LETTER',60,110,f,P(INK)); g=P((150,140,125))
    for i,l in enumerate((500,460,490,380)): c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(60,165+i*40,l,13),6,6),g)
    k=eo(pr(t,B(193)-.1,1.1)); c.drawRect(skia.Rect.MakeXYWH(52,372,520*k,128),P((255,206,60),.9)); c.drawString('Doosra kaam: pehle',60,425,F('Medium',37),P(INK)); c.drawString('likhit permission',60,478,F('Bold',44),P(RED))
    for i,l in enumerate((500,440,480,300)): c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(60,545+i*40,l,13),6,6),g)
    c.restore(); c.restore(); HD(c,'navy','Ek kaam','aaj hi karo.',t,B(180)-.05,B(183)-.1,B(186)-.1); HD(c,'navy','Apna','offer letter padho.',t,B(186)-.05,B(187)-.1,B(190)-.1,s2=L(84,90)); HD(c,'navy','Kai companiyon mein','permission zaroori.',t,B(190)-.05,B(198)-.1,s2=L(82,88),hi=GO)
def byk(c,x,y,w,ang):
    """x,y = floor under the middle"""
    for k in 'AB': q=anc('bike',k,x,y,w); spr(c,'wheel',q[0],q[1],w*2.4/5.4,ang)
    spr(c,'bike',x,y,w)
def road(c,y,t,v): c.drawRect(skia.Rect.MakeXYWH(-40,y,W+80,6),P((60,14,6),.7)); [c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-160+i*170-(v*t)%170,y+34,90,7),3,3),P((255,224,200),.35)) for i in range(int(W/170)+3)]
def s25(c,t):
    bg(c,'rust',t); b=B(215)-.15; y=L(930,1330)
    if t<b:
        c.save(); cam(c,t,B(203),1,1.08,5.5); f=F('Bold',L(415,360)); s='1969'; e=eo(pr(t,B(203)-.05,.4)); c.drawString(s,L(1370,540)-f.measureText(s)/2,L(690,1080)+80*(1-e),f,P(GO,e*.95)); c.restore(); HD(c,'rust','Gujarat','Karsanbhai Patel',t,B(206)-.1,B(207)-.1,y=L(820,520) if 0 else L(300,360),s2=L(74,88)); T(c,'Sarkari lab mein naukri',L(110,540),L(480,560),t,B(209)-.1,42,GO,'Medium',al=L('l','c'))
    else:
        u=t-b; X=L(1330,540); c.save(); cam(c,t,b,1,1.05,5); road(c,y,t,L(520,480)); x=lerp(-700,X,eo(pr(t,B(224)-.5,.9))); 
        k=pr(t,b,.3); g=1-pr(t,B(224)-.5,.3); 
        if g>0: drop(c,'pouch',X,y,L(820,820),t,B(216)-.3,al=g)
        if t>B(224)-.5: byk(c,x,y+6*math.sin(t*14),L(1000,980),t*300)
        c.restore(); HD(c,'rust','Office ke baad,','ghar par powder.',t,b,B(218)-.1,B(224)-.2); HD(c,'rust','Cycle par,','ghar ghar bechte.',t,B(224)-.1,B(227)-.1,hi=GO)
def s26(c,t):
    bg(c,'och',t); c.save(); cam(c,t,B(230),1,1.05,4.5,(B(232)+.1,B(237)+.1)); drop(c,'pouch',L(1500,540),L(930,1330),L(760,760),t,B(230)-.3); c.restore(); tagf(c,'t13',L(330,290),L(730,1010),L(470,470),t,B(232)-.2,-5); tagf(c,'t3',L(790,790),L(730,1010),L(470,470),t,B(239)-.25,5); HD(c,'och','Surf ₹13 kilo.','Unka kareeb ₹3.',t,B(230)-.05,B(237)-.1)
def s27(c,t):
    bg(c,'ind',t); a=B(242)-.1; y=L(930,1330); d=eio(pr(t,a+.2,B(252)-a-.3)); c.save(); cam(c,t,a,1,1.03,5.5); road(c,y,t,L(300,280)*(d<1)); 
    for i in range(3):
        x=L(1100,1000)+i*L(760,620)-d*L(1520,1240)+L(330,60); c.drawRect(skia.Rect.MakeXYWH(x-5,y-330,10,330),P((230,220,200))); r=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x-105,y-420,210,120),18,18); c.drawRRect(r,P(GO if i==2 else CREAM)); f=F('Bold',52); s='%d saal'%(i+1); c.drawString(s,x-f.measureText(s)/2,y-342,f,P(INK))
    byk(c,L(960,480),y+4*math.sin(t*14)*(d<1),L(800,820),d*2600); c.restore(); HD(c,'ind','Naukri pehle din','nahi chhodi.',t,a+.05,B(246)-.1,B(248)-.1,y=L(230,360)); HD(c,'ind','3 saal baad chhodi,','jab bikri pakki hui.',t,B(248)-.05,B(252)-.1,y=L(230,360),hi=GO)
def s28(c,t):
    bg(c,'teal',t); X,Y,w=L(1380,540),L(1000,1420),L(1150,1100); r=B(262)-.05; c.save(); cam(c,t,B(257),1,1.1,2.5,(r,)); drop(c,'pouch',X,Y,w,t,B(257)-.25); k=pr(t,r,.2)
    if k>0: x,y=anc('pouch','m',X,Y,w); f=F('Bold',w*.105); z=1+.8*(1-eo(k)); c.save(); c.translate(x+4,y); c.rotate(-1); c.scale(z,z); c.drawString('NIRMA',-f.measureText('NIRMA')/2,w*.04,f,P(RED,eo(k))); c.restore()
    c.restore(); HD(c,'teal','Us powder ka naam','Nirma.',t,B(257)-.05,r,s2=L(170,150),hi=GO)
def s29(c,t):
    bg(c,'green',t); c.save(); cam(c,t,B(263),1,1.06,7)
    if not V: three(c,t,'green',(1060,1370,1690),900,('','',''),(B(263)-.3,B(263)-.15,B(263))) if 0 else None
    X,Y,w=L(1420,540),L(985,1455),L(1080,900); spr(c,'calc',X,Y,w); a_,b_,d_=[anc('calc',k,X,Y,w) for k in 'abd']; f=F('Bold',(b_[0]-a_[0])*.2); s='= ?'; q=.6+.4*math.sin(t*6); c.drawString(s,b_[0]-(b_[0]-a_[0])*.08-f.measureText(s),(a_[1]+d_[1])/2+f.getSize()*.36,f,P(GO,q))
    for i,k in enumerate('789÷456×123−0.%='): x,y=anc('calc','k%d'%i,X,Y,w); f=F('Bold',w*.05); c.drawString(k,x-f.measureText(k)/2,y+w*.018,f,P(CREAM if k!='=' else INK))
    c.restore(); HD(c,'green','Tumhara business?','Roz ke kitne grahak?',t,B(263)-.05,B(269)-.1,s2=L(78,86)); pill(c,'NUMBER COMMENT KARO',L(430,540),L(600,605),t,B(274)-.1,GO,INK,L(52,56)); T(c,'Aur aise hisaab ke liye subscribe karo.',110,740,t,B(276)+.45,36,LT['green'],'Medium') if not V else None
SC=[(0,s1),(A(8)-.10,s2),(A(16)-.12,s3),(A(46)-.12,s4),(A(73)-.12,s5),(A(93)-.12,s6),(A(123)-.12,s7),(A(137)-.10,s8),(A(152)-.10,s9),(A(169)-.12,s10),(A(189)-.12,s11),(A(227)-.12,s12),(A(240)-.12,s13),(A(258)-.12,s14),(A(274)-.12,s15),(OFF-.12,s16),(B(19)-.12,s17),(B(45)-.12,s18),(B(68)-.30,s19),(B(82)-.12,s20),(B(99)-.12,s21),(B(128)-.12,s22),(B(169)-.12,s23),(B(180)-.12,s24),(B(203)-.12,s25),(B(230)-.12,s26),(B(242)-.12,s27),(B(257)-.12,s28),(B(263)-.12,s29)]
PLN={s1:'ind',s2:'green',s3:'plum',s4:'teal',s5:'green',s6:'rust',s7:'ind',s8:'teal',s9:'green',s10:'och',s11:'och',s12:'plum',s13:'rust',s14:'och',s15:'night',s16:'navy',s17:'navy',s18:'green',s19:'night',s20:'plum',s21:'ind',s22:'plum',s23:'green',s24:'navy',s25:'rust',s26:'och',s27:'ind',s28:'teal',s29:'green'}
# ---- clips: hook (own words) + a cut of the full video + end card
def hA(c,t,u):
    bg(c,'teal',u); c.save(); cam(c,u,0,1,1.06,3); f=int(21*eio(pr(u,-.1,1.6))); spr(c,'chai%02d'%f,540,1400,960,ref='chai'); c.restore(); tt(c,'a1',540,360,84,u+.4,0,LT['teal'],'c',930); tt(c,'a2',540,490,104,u+.4,0,GO,'c',930); tagf(c,'t15',850,1240,400,u,.15,6)
def hB(c,t,u):
    bg(c,'och',u); c.save(); cam(c,u,0,1,1.06,3.5); g=30*abs(math.sin(u*3.4)); tif(c,540,1395,680,'T',[0]+[4+g]*4,4+g*1.6); c.restore(); tt(c,'b1',540,360,84,u+.4,0,LT['och'],'c',930); tt(c,'b2',540,490,104,u+.4,0,CREAM,'c',930)
def hC(c,t,u):
    bg(c,'plum',u); c.save(); cam(c,u,0,1,1.06,3); X,Y,w=540,1440,1000; spr(c,'calc',X,Y,w); a_,b_,d_=[anc('calc',k,X,Y,w) for k in 'abd']; f=F('Bold',130); s='= ??'; c.drawString(s,b_[0]-30-f.measureText(s),(a_[1]+d_[1])/2+46,f,P(GO,.6+.4*math.sin(u*8)))
    for i,k in enumerate('789÷456×123−0.%='): x,y=anc('calc','k%d'%i,X,Y,w); f=F('Bold',w*.05); c.drawString(k,x-f.measureText(k)/2,y+w*.018,f,P(CREAM if k!='=' else INK))
    c.restore(); tt(c,'c1',540,360,80,u+.4,0,LT['plum'],'c',930); tt(c,'c2',540,490,100,u+.4,0,GO,'c',930)
CL=dict(A=(102.05,103.92,20.52,64.02,hA,'green'),B=(103.94,106.95,71.50,N1-.02,hB,'night'),C=(107.12,109.62,OFF+52.48,VEND,hC,'green'))
if V: h0,h1,c0,c1,HF,EB=CL[MODE]; HL=h1-h0+.12; TAIL=2.0; DUR=HL+c1-c0+TAIL
_g=[skia.Image.fromarray(np.dstack([np.full((H,W,3),v,np.uint8),a]),skia.kRGBA_8888_ColorType,skia.kUnpremul_AlphaType) for s in range(3) for v,a in [(0,np.clip(np.random.default_rng(s).normal(0,3,(H,W)),0,30).astype(np.uint8)),(255,np.clip(np.random.default_rng(s+9).normal(0,3,(H,W)),0,30).astype(np.uint8))]]
def scene_at(t): return max(k for k,(v,_) in enumerate(SC) if t>=v)
def brand(c,b,k=1):
    f=F('Bold',26); s='OOPS MY BUSINESS'; wd=f.measureText(s); dk=False; x,y=L((110,H-88),(540-wd/2-22,1524)); r=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x,y,wd+44,50),25,25); c.drawRRect(r,P(DK if dk else CREAM,k)); c.drawString(s,x+22,y+34,f,P(CREAM if dk else PL[b],k))
def main(c,t,start=None):
    i=scene_at(t); a=SC[i][0]; q=pr(t,a,.20)
    if i and q<1 and (start is None or a>start+.05):
        SC[i-1][1](c,a-.001); c.saveLayerAlpha(None,int(255*eo(q))); z=1+.08*(1-eo(q)); c.translate(W/2,H/2); c.scale(z,z); c.translate(-W/2,-H/2); SC[i][1](c,t); c.restore()
    else: SC[i][1](c,t)
    return PLN[SC[i][1]]
def frame(t):
    s=skia.Surface(W,H); c=s.getCanvas(); t=min(t,DUR-.001)
    if not V: b=main(c,t)
    elif t<HL: HF(c,0,t); b=dict(A='teal',B='och',C='plum')[MODE]
    elif t<HL+c1-c0: b=main(c,c0+t-HL,c0)
    else:
        u=t-HL-(c1-c0); b=EB; q=eo(pr(u,0,.2))
        if MODE=='C': b=main(c,min(c1+u,VEND+1.9),c0)
        else:
            if q<1: main(c,c1-.001,c0)
            c.saveLayerAlpha(None,int(255*q)); bg(c,b,u+3); c.save(); cam(c,u,0,1,1.08,2.2); xs=(250,560,850); spr(c,'cup',240,1260,380); tif(c,540,1260,340,'T',[0,3,3,3,3],2); wsh(c,850,1260,470,u); c.restore(); T(c,'3 business ka',540,360,u,.02,72,LT[b],'Light',al='c'); T(c,'poora hisaab',540,470,u,.08,96,CREAM,al='c'); pill(c,'YouTube par dekho',540,620,u,.25,GO,INK,56); c.restore()
    n=int(t*30)%3; c.drawImage(_g[n*2],0,0); c.drawImage(_g[n*2+1],0,0); brand(c,b); return s.makeImageSnapshot()
if __name__=='__main__':
    m=sys.argv[2]
    if m=='nframes': print(int(DUR*30),round(DUR,2),round(N1,2),round(VEND,2))
    elif m=='still':
        n=L(4,8); sz=L((480,270),(240,427)); ims=[cv2.resize(cv2.cvtColor(frame(float(v)).toarray()[...,:3],cv2.COLOR_BGR2BGR if 0 else cv2.COLOR_BGR2RGB)[...,::-1],sz,interpolation=cv2.INTER_AREA) for v in sys.argv[4:]]
        while len(ims)%n: ims.append(ims[0]*0)
        cv2.imwrite(sys.argv[3],np.vstack([np.hstack(ims[k:k+n]) for k in range(0,len(ims),n)]))
    elif m=='range':
        f0,f1,out=int(sys.argv[3]),int(sys.argv[4]),sys.argv[5]; p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgra','-s',f'{W}x{H}','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','fast','-crf','20','-threads','1','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',out],stdin=subprocess.PIPE)
        for f in range(f0,f1):
            p.stdin.write(frame(f/30).toarray().tobytes())
            if f%200==0: print(f,flush=True)
        p.stdin.close(); p.wait(); print('done',p.returncode)
