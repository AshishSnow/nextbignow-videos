"""vertical watercolour Zudio clips. film_v.py A|B still out t.. | range f0 f1 out | nframes"""
import sys; sys.path.insert(0,'/home/claude/studio/projects/indigo-ink'); src=open('/home/claude/studio/projects/indigo-ink/film.py').read(); REEL=sys.argv[1]
head=src[:src.index("exec(open(D+'scenes_ink.py')")]
for a,b in (("W,H=1920,1080; CW,CH=2112,1188","W,H=1080,1920; CW,CH=1188,2112"),("projects/indigo-ink/'","projects/zudio-ink/'"),("PL+f'o/tt_{n}.png'","D+f'o/tt_{n}.png'"),("mw=9e9):","mw=800):"),("c.translate(W-84-w+(1-k)*60,84); c.rotate(1.6)","c.translate(84-(1-k)*60,252); c.rotate(-1.4)")):
    assert a in head,a; head=head.replace(a,b)
i=head.index("w1=json.load"); j=head.index("cl=lambda x"); head=head[:i]+head[j:]
exec(head)
WORDS=json.load(open('/home/claude/studio/projects/zudio/work/align.json')); SEGS={'A':[(34,49),(332,345),(367,395),(398,414),(417,444)],'B':[(67,95),(96,134),(170,188),(305,312),(593,622)]}[REEL]
TL=[]; o_=0
for a,b in SEGS: s_=max(0,WORDS[a][1]-.06); e_=min(WORDS[b][2]+.14,(WORDS[b+1][1]-.02) if b+1<len(WORDS) else 1e9); TL.append((a,b,s_,e_,o_)); o_+=e_-s_+.06
VEND=o_; DUR=VEND+2.0
def T(i):
    for a,b,s,e,o in TL:
        if a<=i<=b: return WORDS[i][1]-s+o
    raise KeyError(i)
# ---------------- drawn props: same ink + wash as the people
def fillp(c,p,col,lw=5,shade=True,off=.10):
    c.drawPath(p,P(col))
    if shade: c.save(); c.clipPath(p,True); b=p.getBounds(); q=skia.Path(p); q.offset(-b.width()*off,-b.height()*off*.5); c.saveLayer(None,None); c.drawPath(p,P((int(col[0]*.66+16),int(col[1]*.66+14),int(col[2]*.80+38)))); c.drawPath(q,skia.Paint(AntiAlias=True,BlendMode=skia.BlendMode.kClear)); c.restore(); c.restore()
    k=P((62,38,30)); k.setStyle(skia.Paint.kStroke_Style); k.setStrokeWidth(lw); k.setStrokeJoin(skia.Paint.kRound_Join); c.drawPath(p,k)
@functools.lru_cache(maxsize=200)
def art(name,w,h,arg=None,v=0):
    a=np.zeros((h,w,4),np.uint8); s=skia.Surface(a); c=s.getCanvas(); c.clear(skia.Color(0,0,0,0)); ART[name](c,w,h,arg); s.flushAndSubmit(); al=a[...,3:].astype(np.float32); f=np.dstack([np.where(al>0,a[...,:3]*255./np.maximum(al,1),255).clip(0,255),al[...,0]]).astype(np.float32); return wash(f)
def txt(c,s,x,y,z,col,mw=9e9,f='Bold'): q=F(f,z); m=q.measureText(s); m>mw and q.setSize(z*mw/m); m=q.measureText(s); c.drawString(s,x-m/2,y,q,P(col))
def rr(x,y,w,h,r): return skia.Path().addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x,y,w,h),r,r))
def poly(*q): p=skia.Path(); p.moveTo(*q[0]); [p.lineTo(*z) for z in q[1:]]; p.close(); return p
def a_strip(c,w,h,arg): t,col=arg; fillp(c,rr(5,5,w-10,h-10,6),col,5,True,.03); txt(c,t,w/2,h*.67,h*.46,INK if sum(col)>420 else CRM,w*.84)
def a_tag(c,w,h,arg): t,col=arg; fillp(c,poly((w*.22,5),(w*.78,5),(w-5,h*.34),(w-5,h-5),(5,h-5),(5,h*.34)),col,5,True,.03); c.drawCircle(w/2,h*.17,h*.07,P(CRM)); k=P((62,38,30)); k.setStyle(skia.Paint.kStroke_Style); k.setStrokeWidth(5); c.drawCircle(w/2,h*.17,h*.07,k); txt(c,t,w/2,h*.78,h*.32,INK,w*.84)
def a_coin(c,w,h,arg): fillp(c,skia.Path().addCircle(w/2,h/2,w/2-4),(250,196,60),4); txt(c,arg,w/2,h*.68,h*.50,(120,70,30))
def a_thaili(c,w,h,arg):
    k=P((62,38,30)); k.setStyle(skia.Paint.kStroke_Style); k.setStrokeWidth(6); c.drawArc(skia.Rect.MakeXYWH(w*.28,6,w*.44,h*.42),180,180,False,k); fillp(c,poly((w*.06,h*.22),(w*.94,h*.22),(w*.99,h-6),(w*.01+4,h-6)),(253,247,230),6,True,.08); txt(c,arg,w/2,h*.70,h*.24,(214,44,56),w*.80)
def a_sciss(c,w,h,arg):
    u=arg/10.; c.translate(w*.40,h*.5); k=P((62,38,30)); k.setStyle(skia.Paint.kStroke_Style); k.setStrokeWidth(6)
    for q in(-1,1):
        c.save(); c.rotate(q*(4+20*u)); fillp(c,poly((-10,-13*q),(w*.52,-3*q),(w*.52,2*q),(-10,13*q)),(206,214,226),5); r=skia.Path(); r.addOval(skia.Rect.MakeXYWH(-w*.36,(8 if q<0 else -8-h*.30),w*.30,h*.30)); z=P((214,60,52)); z.setStyle(skia.Paint.kStroke_Style); z.setStrokeWidth(26); y=P((62,38,30)); y.setStyle(skia.Paint.kStroke_Style); y.setStrokeWidth(36); c.drawPath(r,y); c.drawPath(r,z); c.restore()
    c.drawCircle(0,0,9,P((250,196,60))); c.drawCircle(0,0,9,k)
ART=dict(strip=a_strip,tag=a_tag,coin=a_coin,thaili=a_thaili,sciss=a_sciss)
def put(out,ra,cx,cy,rot=0.,s=1.,op=1.,z=None,o=None):
    r,a=ra; h,w=a.shape
    if rot or s!=1:
        R=int(math.hypot(h,w)*s)+6; M=cv2.getRotationMatrix2D((w/2,h/2),rot,s); M[0,2]+=R/2-w/2; M[1,2]+=R/2-h/2; r=cv2.warpAffine(r,M,(R,R),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); a=cv2.warpAffine(a,M,(R,R),flags=cv2.INTER_LINEAR); h=w=R
    blend(out,r,a,cx-w/2,cy-h/2,z,o.z if o is not None else None,op=op)
def place(out,n,cx,by,h,t,z=None,o=None,k=1.,sh=True):
    """cut-out standing on by, h px tall"""
    q=spr(n); r,a=q.cut[V(t)]; s=h/a.shape[0]; w=int(a.shape[1]*s); h2=max(2,int(h*k)); r=cv2.resize(r,(max(2,w),h2),interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_LINEAR); a=cv2.resize(a,(max(2,w),h2),interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_LINEAR)
    if sh: m=np.zeros((60,w*2),np.uint8); cv2.ellipse(m,(w,30),(int(w*.62),14),0,0,360,150,-1); blend(out,(150,140,200),cv2.GaussianBlur(m,(0,0),5),cx-w+w*.12,by-34,mul=True)
    blend(out,r,a,cx-w/2,by-h2,z,o.z if o is not None else None,.4)
def big(out,x,y,h,kind,ph,face,pose,item=None,bag=False):
    r,a,ox,oy=ps(int(h/4)*4,kind,round((ph%1)*20)/20,face,bag,pose,item); m,mx,my=shd(int(h/4)*4,kind,round((ph%1)*20)/20,face,bag,pose,item); blend(out,(168,160,214),m,x-mx,y-my,mul=True); blend(out,r,a,x-ox,y-oy)
def sign(out,o,n,w,h,s1,s2=None,t=0,a=9e9,z=150,col=(204,40,56)):
    u=pr(t,a,.5); s=s1 if u<.5 or s2 is None else s2; f=abs(math.cos(math.pi*u)); q=o.j['q_'+n]
    if f<.04: return
    m=[(p[0],p[1],p[2]) for p in q]
    if u in(0.,1.): onq(out,o,n,w,h,((s,z,h*.5+z*.36,col,'Bold'),)); return
    cy=[(q[0][1]+q[3][1])/2,(q[1][1]+q[2][1])/2]; o.j['q_tmp']=[(p[0],cy[i in(1,2)]+(p[1]-cy[i in(1,2)])*f,p[2]) for i,p in enumerate(q)]; onq(out,o,'tmp',w,h,((s,z,h*.5+z*.36,col,'Bold'),),CRM)
def title(c,a,b,t,out=9e9,y=392,z1=70,z2=100,w=880):
    q=1-pr(t,out,.2)
    if q<=0: return
    c.save(); c.translate(540,y); c.rotate(-.8); r=skia.Rect.MakeXYWH(-w/2,-126,w,262); c.drawRect(r.makeOffset(7,12),skia.Paint(AntiAlias=True,Color=skia.Color(70,50,90,int(100*q)),MaskFilter=BL(7))); c.drawRect(r,P(CRM,q)); p=P(INK,q); p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(4); c.drawRect(r,p); tt(c,a,0,-34,z1,INK,q); tt(c,b,0,92,z2,ORG,q); c.restore()
def folk(out,o,t,L):
    for k,kd,v,ps_ in L: p=o.j[k]; h=p[0][1]-p[1][1]; man(out,o,[(q[0]+v*h*(t-T0[0]),q[1],q[2]) for q in p],kd,t*1.15+kd*.2,1 if v>=0 else -1,False,ps_)
def label2(c,s,t,a): label(c,s,t,a)
exec(open(D+'scenes_z.py').read()); SC=dict(A=SA,B=SB)[REEL]
SUB=[(T(i),x) for i,x in dict(A=RA,B=RB)[REEL]]; SUB=[(a,(SUB[k+1][0] if k+1<len(SUB) else VEND),x) for k,(a,x) in enumerate(SUB)]
def subt(c,t):
    for a,b,s in SUB:
        if a-.04<=t<min(b-.04,a+4.5): k=eo(pr(t,a-.04,.12)); f=F('Medium',40); m=f.measureText(s); m>790 and f.setSize(40*790/m); w=f.measureText(s)+48; c.drawRoundRect(skia.Rect.MakeXYWH(540-w/2,1376,w,66),10,10,P((253,247,230),.94*k)); c.drawString(s,540-w/2+24,1422,f,P(INK,k)); return
def brand(c): f=F('Bold',24); s='OOPS MY BUSINESS'; w=f.measureText(s); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(540-w/2-20,1456,w+40,44),22,22),P(INK)); c.drawString(s,540-w/2,1487,f,P(CRM))
exec(src[src.index("def scene(i,t):"):src.index("if __name__=='__main__'")].replace("(yy/CH-cy)*.62)/.95","(yy/CH-cy)*1.5)/1.35"))
if __name__=='__main__':
    m=sys.argv[2]
    if m=='nframes': print(int(DUR*30))
    elif m=='still':
        Q=[float(v) for v in sys.argv[4:]]; ims=[cv2.resize(cv2.cvtColor(frame(v),cv2.COLOR_RGBA2BGR),(432,768) if len(Q)>1 else (1080,1920),interpolation=cv2.INTER_AREA) for v in Q]; n=min(6,len(ims))
        while len(ims)%n: ims.append(ims[0]*0)
        cv2.imwrite(sys.argv[3],np.vstack([np.hstack(ims[k:k+n]) for k in range(0,len(ims),n)]),[1,92])
    elif m=='cuts': print(json.dumps([[q[0],q[1].__name__] for q in SC]),DUR)
    elif m=='range':
        f0,f1,out=int(sys.argv[3]),int(sys.argv[4]),sys.argv[5]; p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgba','-s',f'{W}x{H}','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','medium','-crf','18','-threads','1','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',out],stdin=subprocess.PIPE)
        for f in range(f0,f1): p.stdin.write(frame(f/30).tobytes())
        p.stdin.close(); p.wait(); print('done',p.returncode)
