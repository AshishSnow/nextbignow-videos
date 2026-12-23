from f251 import *
import f251 as F, subprocess, os
HERE=os.path.dirname(os.path.abspath(__file__)); HQ=skia.SamplingOptions(skia.CubicResampler.Mitchell()); MIP=skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)
def load(n): return skia.Image.MakeFromEncoded(skia.Data.MakeFromFileName(os.path.join(HERE,'img',n))).makeRasterImage()
_I={}
def im(n):
    if n not in _I: _I[n]=load(n+'.png'); _I[n]=_I[n].withDefaultMipmaps() or _I[n]
    return _I[n]
def bt(c,i,cx,cy,h,rot=0,a=1,glow=None):
    if a<=0 or h<=2: return
    g=im(i if isinstance(i,str) else f'b{i%5}'); w=h*g.width()/g.height(); c.save(); c.translate(cx,cy); c.rotate(rot)
    if glow: q=P(glow,.6*a); q.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,60)); c.drawOval(skia.Rect.MakeXYWH(-w*.75,-h*.5,w*1.5,h),q)
    if h>260: q=P(BLACK,.38*a); q.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,16)); c.drawOval(skia.Rect.MakeXYWH(-w*.5,h*.455,w,h*.08),q)
    p=skia.Paint(); p.setAlphaf(a); c.drawImageRect(g,skia.Rect.MakeXYWH(-w/2,-h/2,w,h),MIP,p); c.restore()
def group(c,cx,cy,h,a=1):
    g=im('bottles_cut'); w=h*g.width()/g.height(); p=skia.Paint(); p.setAlphaf(a); c.drawImageRect(g,skia.Rect.MakeXYWH(cx-w/2,cy-h/2,w,h),MIP,p)
def ph(c,n,cx,cy,w,k,r=0,crop=None,label=None):
    if k<=0: return
    g=im(n+'_up'); iw,ih=g.width(),g.height(); q=crop or (0,0,1,1); s=skia.Rect.MakeLTRB(q[0]*iw,q[1]*ih,q[2]*iw,q[3]*ih); h=w*s.height()/s.width(); e=eo(k)
    c.save(); c.translate(cx,cy+(1-e)*110); c.rotate(r+(1-e)*7); p=rrect(-w/2-16,-h/2-16,w+32,h+32,10); shadow(c,p,32,26,.6*e); c.drawPath(p,P(WHITE,e)); z=skia.Paint(); z.setAlphaf(e); c.drawImageRect(g,s,skia.Rect.MakeXYWH(-w/2,-h/2,w,h),HQ,z); c.restore()
_V={}
def vid(c,id,t,t0,ss=0.0,dark=.2,side=None,z=1.0,tint=None):
    """real footage, full frame, read sequentially at 30 fps; loops"""
    W_,H_=K.W,K.H; n=max(0,int(round((t-t0)*30))); key=(id,ss,round(t0,2)); v=_V.get(key)
    if v is None or n<v['n']:
        if v: v['p'].kill()
        for k in list(_V):
            if len(_V)>2: _V.pop(k)['p'].kill()
        f=os.path.join(HERE,'clips',f'v{id}.mp4')
        p=subprocess.Popen(['ffmpeg','-nostdin','-v','error','-threads','1','-stream_loop','-1','-ss',str(ss+n/30),'-i',f,'-vf',f'fps=30,scale={W_}:{H_}:force_original_aspect_ratio=increase:flags=bicubic,crop={W_}:{H_},eq=saturation=1.28:contrast=1.07:brightness=0.02','-f','rawvideo','-pix_fmt','bgra','-'],stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,bufsize=W_*H_*4); v=_V[key]={'p':p,'n':n-1,'im':None}
    while v['n']<n:
        b=v['p'].stdout.read(W_*H_*4)
        if len(b)<W_*H_*4: break
        v['n']+=1
        if v['n']==n: v['im']=skia.Image.fromarray(np.frombuffer(b,np.uint8).reshape(H_,W_,4).copy(),skia.kBGRA_8888_ColorType)
    if v['im'] is None: c.drawColor(skia.Color(16,20,40)); return
    zz=z+.05*cl((t-t0)/6); c.save(); c.translate(W_/2,H_/2); c.scale(zz,zz); c.translate(-W_/2,-H_/2); c.drawImage(v['im'],0,0); c.restore()
    if tint: c.drawRect(skia.Rect.MakeXYWH(0,0,W_,H_),P(tint,.32))
    if dark: c.drawRect(skia.Rect.MakeXYWH(0,0,W_,H_),P((4,6,20),dark))
    if side:
        p=skia.Paint()
        if side in 'lr': a,b=((0,W_*.64) if side=='l' else (W_,W_*.36)); pts=[skia.Point(a,0),skia.Point(b,0)]
        else: pts=[skia.Point(0,H_),skia.Point(0,H_*.35)]
        p.setShader(skia.GradientShader.MakeLinear(pts,[skia.Color(4,6,24,225),skia.Color(4,6,24,0)])); c.drawPaint(p)
def big(c,s,x,y,k,sz,col=WHITE,glow=None,al='c',maxw=1700):
    """word lands with a small scale punch"""
    if k<=0: return
    e=eo(k); z=lerp(1.35,1,e); c.save(); c.translate(x,y); c.scale(z,z)
    c.save(); c.translate(0,5); text(c,s,0,0,'xb',sz,BLACK,a=.35*e,align=al,maxw=maxw); c.restore(); text(c,s,0,0,'xb',sz,col,a=e,align=al,maxw=maxw,glow=glow); c.restore()
def strike(c,x0,x1,y,k,col=RED,w=18):
    if k>0: c.drawLine(x0,y,lerp(x0,x1,eo(k)),y-10*eo(k),S(col,w))
def shelf(c,t,x,y,w,rows,cols,h,frac,k=1,gap=1.22,t_empty=None):
    """store shelf; frac = share of bottles still there"""
    rh=h*gap; n=rows*cols
    for r in range(rows):
        yy=y+r*rh; c.drawRect(skia.Rect.MakeXYWH(x-w/2,yy-h*.56,w,rh),P((20,26,60),.55*k)); 
        for q in range(cols):
            i=r*cols+q; order=((i*37+11)%n)/n; g=cl((frac-order)*n)
            kk=eo(cl(k*2.2-q/cols-.1*r)); 
            if g>0 and kk>0: bt(c,q+r*2,x-w/2+(q+.5)*w/cols,yy-(1-kk)*40-(1-g)*80,h,0,g*kk)
        c.drawPath(rrect(x-w/2-14,yy+h*.5,w+28,h*.07,4),grad_paint(0,yy+h*.5,0,yy+h*.57,[(235,238,248),(150,158,184)]))
def pin(c,s,x,y,k,col=YEL,fg=INK,sz=46): chip(c,s,x,y,k,col,fg,sz)
def qline(c,t,y,s,k,W_=None):
    """people queue walking slowly"""
    W_=W_ or K.W; n=int(W_/(s*.95))+3
    for i in range(n):
        x=-s+((i*s*.95+t*26)%(n*s*.95)); kk=eo(pr(k,i/n*.6,.4)); person(c,x,y+(1-kk)*120-abs(math.sin(t*5+i*1.7))*s*.07,s,PCOL[(i*5+2)%8])
def shopfront(c,cx,base,w,t,label):
    shop(c,cx,base,w,t,label)
