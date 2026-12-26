import cv2,numpy as np,skia,json,sys,os,subprocess,math
AL=json.load(open('/home/claude/tts/align.json')); W_=[tuple(w) for w in AL['W']]; W,H=1080,1920; N=round(46.36*30)
CUT=[0,90,231,362,449,729,939,1095,1268,N]
cl=lambda x:min(1,max(0,x)); eo=lambda x:1-(1-cl(x))**3; TF={k:skia.Typeface.MakeFromFile('f/%s.ttf'%v) for k,v in dict(S='InstrumentSerif-Regular',I='InstrumentSerif-Italic',B='AX',M='AM').items()}
def F(k,s): f=skia.Font(TF[k],s); f.setSubpixel(True); f.setEdging(skia.Font.Edging.kAntiAlias); return f
# (start,end,line1,line2,line3)
HD=[(0,3.0,'New York just','PULLED THE PLUG','on new AI data centers'),(3.75,7.7,'One giant AI site can use as much as','TENS OF THOUSANDS','of homes'),(8.0,10.75,'And there’s a','LONG LINE','of them'),(10.9,12.05,'Waiting to plug in','#GW','of new projects'),(12.2,14.95,'More than the peak use of','NEW YORK CITY',''),(15.2,17.3,'This week, the governor','SIGNED A LAW',''),(17.4,20.5,'No new state permits','FOR ONE YEAR','for big data centers'),(20.7,24.3,'Already running or being built?','IT STAYS ON',''),(24.5,28.6,'The part tech companies','WON’T LOVE',''),(28.85,31.3,'January deal: for every megawatt','$1 MILLION',''),(31.45,33.55,'So, for a site using','300 MEGAWATTS',''),(33.6,36.5,'That adds up to','#USD','for the local community'),(36.75,39.55,'The governor says Big Tech should','PAY ITS OWN BILL',''),(39.65,42.25,'Business groups say companies will','STAY AWAY',''),(42.45,46.4,'Would you let one plug in','NEXT TO YOUR TOWN?','')]
def val(s,t):
    if s=='#GW': return '%d GIGAWATTS'%round(1+11*eo((t-10.9)/.5))
    if s=='#USD': n=sum(1 for c in range(12) for i in range(25) if t>=33.62+c*.125+i*.017+.2); return '$%s,000,000'%n if n else '$0'
    return s
def word(c,k,s,sz,x,y,a,dy=0,col=(255,255,255)):
    if a<=.01: return
    f=F(k,sz); c.drawString(s,x,y+dy+3,f,skia.Paint(AntiAlias=True,Color=skia.Color(0,0,0,int(90*a)),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,9))); c.drawString(s,x,y+dy,f,skia.Paint(AntiAlias=True,Color=skia.Color(*col,int(255*a))))
def line(c,k,s,sz,y,t,mw=900,stag=.05,inst=False):
    f=F(k,sz); w=f.measureText(s); sz=min(sz,sz*mw/w); f=F(k,sz); w=f.measureText(s); x=(W-w)/2
    for i,q in enumerate(s.split(' ')):
        u=1 if inst else eo((t-i*stag)/.32); c.save(); c.clipRect(skia.Rect.MakeLTRB(0,y-sz*1.0,W,y+sz*.32)); word(c,k,q,sz,x,y,u,(1-u)*sz*.9); c.restore(); x+=f.measureText(q+' ')
def head(c,t):
    for a,b,l1,l2,l3 in HD:
        if a<=t<b:
            i0=a==0; d=t-a+(.5 if i0 else 0); o=cl((b-t)/.12) if b not in(3.0,7.7,12.05,14.95,24.3,31.3,36.5,42.25,46.4) else 1
            if o<1: c.saveLayerAlpha(None,int(255*o))
            line(c,'S',l1,66,338,d,860,.03); v=val(l2,t); line(c,'B',v,122,452,d-.08,880,.06,inst=l2[0]=='#' and d>.6)
            if l3: line(c,'I',l3,60,524,d-.22,860,.03)
            if o<1: c.restore()
# subtitles: short phrases, spoken word bright
FX={"project's":'projects',}
SP={1:[2],2:[5,3,3,3],3:[4,3],4:[3,4,4],5:[3,5,3],6:[3,5],7:[3,4,4],8:[3,3,4,4],9:[5,3],10:[3,3,4,3,3],11:[5],12:[3,4],13:[3,4,4],14:[4,3,2],15:[4,3,4]}
def chunks():
    o=[]
    for i in range(1,16):
        p=[(q[0],FX.get(q[1],q[1]),q[2]+.08,q[3]+.08) for q in W_ if q[0]==i]
        if i==13: p=[(a,'Big' if b=='big' else 'Tech' if b=='tech' else b,c,d) for a,b,c,d in p]
        if i==11: p[-1]=(11,'site?',*p[-1][2:])
        k=0
        for n in SP[i]: o.append(p[k:k+n]); k+=n
        if p[k:]: o[-1]+=p[k:]
    return o
CH=chunks()
for c_ in CH:
    for k,(i,s,a,b) in enumerate(c_):
        s=s.replace('big tech','Big Tech'); c_[k]=(i,s,a,b)
    for k in range(len(c_)-1):
        if c_[k][1]=='big' and c_[k+1][1]=='tech': c_[k]=(c_[k][0],'Big',*c_[k][2:]); c_[k+1]=(c_[k+1][0],'Tech',*c_[k+1][2:])
def subs(c,t):
    for n,q in enumerate(CH):
        a=q[0][2]-.06; e=min(q[-1][3]+.35,CH[n+1][0][2]-.06 if n+1<len(CH) else 99); e=min([e]+[k/30 for k in CUT if k/30>q[-1][3]-.15])
        if a<=t<e:
            f=F('M',44); s=' '.join(x[1] for x in q); w=f.measureText(s); x=(W-w)/2; y=1476; u=eo((t-a)/.12)
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x-26,y-46,x+w+26,y+20),18,18),skia.Paint(AntiAlias=True,Color=skia.Color(8,8,12,int(118*u))))
            for i,wd,s0,s1 in q: c.drawString(wd,x,y,f,skia.Paint(AntiAlias=True,Color=skia.Color(255,255,255,int((255 if t>=s0-.04 else 130)*u)))); x+=f.measureText(wd+' ')
def brand(c,a=.85): f=F('M',30); s='NextBigNow'; c.drawString(s,(W-f.measureText(s))/2,262,f,skia.Paint(AntiAlias=True,Color=skia.Color(255,255,255,int(255*a))))
P={}
def raw(i):
    if i not in P:
        if len(P)>6: P.pop(next(iter(P)))
        P[i]=cv2.imread('fr/%05d.jpg'%i)
    return P[i]
dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); GX,GY=np.meshgrid(np.arange(720,dtype=np.float32),np.arange(1280,dtype=np.float32))
def src(i):
    if os.path.exists('fr/%05d.jpg'%i): return raw(i)
    a,b=raw(i-1),raw(i+1); ga,gb=[cv2.cvtColor(q,cv2.COLOR_BGR2GRAY) for q in(a,b)]; f=dis.calc(ga,gb,None); g=dis.calc(gb,ga,None)
    A=cv2.remap(a,GX-f[...,0]*.5,GY-f[...,1]*.5,1,borderMode=cv2.BORDER_REPLICATE); B=cv2.remap(b,GX-g[...,0]*.5,GY-g[...,1]*.5,1,borderMode=cv2.BORDER_REPLICATE); return cv2.addWeighted(A,.5,B,.5,0)
x=np.arange(256)/255; LUT=np.clip((x*1.06+.10*np.sin((x-.5)*2*np.pi)*-.0+.06*(3*x*x-2*x**3-x)*2)*255,0,255).astype(np.uint8)
top=np.ones((H,1),np.float32); yy=np.arange(H); top[:,0]=1-.34*np.clip(1-yy/760,0,1)**.9-.22*np.clip((yy-1250)/670,0,1); TOP=(np.repeat(np.repeat(top,W,1)[...,None],3,2)*255).astype(np.uint8)
tb=top.copy(); tb[:,0]*=1-.72*np.clip((640-yy)/140,0,1); TB=(np.repeat(np.repeat(tb,W,1)[...,None],3,2)*255).astype(np.uint8)
rg=np.random.default_rng(1); GR=[rg.normal(0,1.15,(H,W)).astype(np.float32) for _ in range(4)]; GP=[cv2.merge([np.clip(g,0,255).astype(np.uint8)]*3) for g in GR]; GM=[cv2.merge([np.clip(-g,0,255).astype(np.uint8)]*3) for g in GR]
def frame(i,typ=True):
    t=i/30; m=cv2.resize(src(i),(W,H),interpolation=cv2.INTER_LANCZOS4); m=cv2.addWeighted(m,1.45,cv2.GaussianBlur(m,(0,0),1.6),-.45,0); g=cv2.cvtColor(cv2.cvtColor(m,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR); m=cv2.addWeighted(m,1.26,g,-.26,0); m=cv2.LUT(m,LUT); 
    if typ: m=cv2.multiply(m,TB if 100<=i<231 else TOP,scale=1/255)
    m=cv2.subtract(cv2.add(m,GP[i%4]),GM[i%4])
    fl=1-(t-1.13)/.12 if 1.13<=t<1.25 else 0
    if fl>0: m=cv2.addWeighted(m,1,np.full_like(m,255),.35*fl,0)
    r=cv2.cvtColor(m,cv2.COLOR_BGR2RGBA); r=np.ascontiguousarray(r)
    if typ: s=skia.Surface(r); c=s.getCanvas(); head(c,t); subs(c,t); brand(c); s.flushAndSubmit()
    return r[...,:3]
if __name__=='__main__':
    if sys.argv[1]=='s':
        for q in sys.argv[2].split(','): cv2.imwrite('r/c_%s.jpg'%q,frame(round(float(q)*30))[...,::-1])
    else:
        a,b=int(sys.argv[2]),int(sys.argv[3]); o=f'seg/{a:05d}.mp4'; os.makedirs('seg',exist_ok=True)
        p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-preset','medium','-crf','15','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709','-g','60',o+'.tmp.mp4'],stdin=subprocess.PIPE)
        for i in range(a,b): p.stdin.write(np.ascontiguousarray(frame(i)).tobytes())
        p.stdin.close(); p.wait()==0 and os.replace(o+'.tmp.mp4',o)
