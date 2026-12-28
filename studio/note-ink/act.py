"""acted scene test: act.py still out t.. | range a b out"""
import paint,functools; paint.noise=functools.lru_cache(maxsize=60)(paint.noise)
import sys; ARG=sys.argv[:]; exec(open('close.py').read().split("if __name__=='__main__':\n    class")[0]); import subprocess
for g_ in (globals(),): g_['noise']=paint.noise
FPS=24; DUR=15.6; R=skia.Rect.MakeXYWH; spring=lambda x,f=2.2,d=4.5:1-math.exp(-d*max(0,x))*math.cos(2*math.pi*f*max(0,x)) if x>0 else 0.
def plate():
    o=lay('gullyk'); out=base('gullyk',0.); b0=out.copy(); out=ambient(out,o,b0,amb=(.40,.38,.74),sky=(.50,.36,.72)); onq(out,o,'s',1000,190,(('CHACHA BREAD WALE',116,136,(96,8,20),'Bold','c',.97),)); return out,o
PL_,O_=plate()
def withboard(s1,s2,col,k=1.):
    q=B0_.copy(); onq(q,O_,'b',540,250,((s1,96,102,(40,14,24),'Bold'),(s2,140,224,col,'Bold'))); return q
def crop(im,cx,cy,z,blur=0):
    w,h=CW/z,CH/z; M=np.float32([[z,0,CW/2-cx*z],[0,z,CH/2-cy*z]]); r=cv2.warpAffine(im,M,(CW,CH),flags=cv2.INTER_CUBIC if z>1.3 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); return cv2.GaussianBlur(r,(0,0),blur) if blur else r
def fig(im,draw,seed,sx,sy,dx=0,dy=0,fl=1.,sh=True,R_=900,amb=(.60,.54,.84),warm=(1.12,.74,.36)):
    rgb,al=paintfig(draw,5+seed%3); r=light(rgb,al,sx,sy,amb,tuple(q*fl for q in warm),R_)
    if dx or dy: M=np.float32([[1,0,dx],[0,1,dy]]); r=cv2.warpAffine(r.astype(np.float32),M,(CW,CH)); al=cv2.warpAffine(al.astype(np.float32),M,(CW,CH))
    a=al[...,None]
    if sh: s=cv2.resize(cv2.GaussianBlur(cv2.resize(np.roll(al,18,1).astype(np.float32),(CW//4,CH//4)),(0,0),6),(CW,CH))[...,None]*.38; im=im*(1-s)
    return np.clip(im*(1-a)+r*a,0,255).astype(np.uint8)
_f=fig(PL_.copy(),lambda c:toon.person('chacha',1600,888,.205,1.,'dot',(-.8,0),.2,'smile',legs=False,blink=False),0,1500,480,sh=False,R_=500,amb=(.8,.7,.7)); B0_=PL_.copy(); B0_[:778,1440:1770]=_f[:778,1440:1770]
B9=withboard('1 BREAD','₹10 LAKH',(176,8,20)); BN=withboard('1 BREAD','₹1,00,00,001',(176,8,20)); RAJU=crop(B9,1345,597,1.64,6); RAJ2=crop(BN,1345,597,1.64,6); CHA=crop(PL_,1560,640,3.0,8)
hold=lambda t:int(t*12)/12
def cash(c0,t,fall=None):
    for i in range(9):
        x,y,r=-190+(i%4)*120+(i//4)*40,1120-(i//4)*66,(-1)**i*5
        if fall is not None:
            u=fall-(8-i)*.10
            if u>0: x+=(-1)**i*(60+22*i)*u*1.6; y+=-190*u+1500*u*u; r+=(-1)**i*260*u
        if y<1900: toon.bundle(x,y,r,1.25)
def squash(c,x,y,k): c.translate(x,y); c.scale(1+k*.6,1-k); c.translate(-x,-y)
def s1(t):
    """lonely lane, Raju hurries to the only lit shop"""
    u=eio(t/3.7); z=1.02+.62*u; cx,cy=lerp(1056,1290,u),lerp(594,700,u); im=crop(B9,cx,cy,z); h=hold(t); wx=lerp(330,1050,cl(t/3.7)); X=(wx-cx)*z+CW/2; Y=(845-cy)*z+CH/2; k=.185*z; w=h*2.3
    def d(c): c.save(); c.translate(X,Y); c.rotate(5); c.translate(-X,-Y); toon.person('raju',X,Y,k,h,'big',(.9,0),-.3,'open',((-190,1040),(210,1030)),walk=w,front=lambda:cash(c,h),blink=False,sweat=True,tilt=4); c.restore()
    c_=np.zeros((CH,CW),np.uint8); cv2.ellipse(c_,(int(X+10),int(Y+4)),(int(300*k*1.2),int(46*k*1.2)),0,0,360,255,-1); c_=cv2.GaussianBlur(c_,(0,0),7).astype(np.float32)[...,None]/255*.45; im=(im*(1-c_)+c_*np.float32([30,18,50])).astype(np.uint8)
    return fig(im,d,int(h*6),(1450-cx)*z+CW/2,(600-cy)*z+CH/2,fl=1+.05*math.sin(t*9),sh=False,R_=700)
def s2(t):
    """proud close-up"""
    h=hold(t); e=spring(h-.05,1.5,4.2); im=crop(RAJU,CW/2+14*t,CH/2,1.03+.012*t); x=lerp(-420,560,min(1.08,e)); q=.05*math.sin(min(1,max(0,(h-1.9)/.35))*math.pi)
    lk=(.85,-.1) if h<1.5 else (.25,.05) if h<2.6 else (.9,-.05); g=h>.7
    def d(c): c.save(); squash(c,x,CH+120,q+.04*math.exp(-6*abs(h-.45))); toon.person('raju',x,CH+120,1.0,h,'big' if h<1.0 or h>2.7 else 'dot',lk,.12 if g else -.2,'grin' if g else 'open',((-210,1090),(230,1080)),legs=False,front=lambda:cash(c,h),tilt=-3+5*eio((h-2.4)/.5)+2*math.sin(h*5)*(1.4<h<2.4),blink=(1.44<h<1.6) or (2.55<h<2.68)); c.restore()
    return fig(im,d,int(h*6),1500,520,fl=1+.04*math.sin(t*9))
def s3(t):
    """Chacha turns the board over"""
    h=hold(t); im=crop(CHA,CW/2,CH/2,1.02+.04*eio(t/3.4)); F0=1.15; u=cl((h-F0)/.34); sc=math.cos(math.pi*u); new=u>=.5; hit=math.exp(-9*max(0,t-F0-.34))*(t>F0+.34); sy=max(.04,abs(sc))
    an=-24*math.sin(math.pi*cl((h-.80)/.35)); dn=20*math.exp(-7*max(0,h-F0-.34))*math.sin((h-F0-.34)*26) if h>F0+.34 else 0; Y=1010+an+dn
    r=fig(im,lambda c:toon.person('chacha',1056,Y,.86,h,'dot',(-.55 if h<.8 or h>2.2 else 0,.2 if .8<h<1.5 else 0),.55 if new else .2,'grin' if new else 'smile',((-625,978),(625,978)),legs=False,tilt=(4*math.sin(h*4) if new else 0),blink=(.55<h<.68) or (2.3<h<2.42)),int(h*6),1056,60,fl=1+.04*math.sin(t*9),R_=1300,amb=(.70,.60,.78),warm=(.95,.66,.34))
    a_,s_,c=sk(r); toon.use(c); c.drawRect(R(-10,905,CW+20,300),P((150,84,52))); c.drawRect(R(-10,880,CW+20,56),P((216,140,84))); toon.IN=(58,30,30); [c.drawLine(-10,q,CW+10,q,toon.ln(11)) for q in(880,936)]; [c.drawLine(q,940,q,CH,toon.ln(7,(104,56,38))) for q in range(130,CW,330)]
    c.save(); c.translate(1056,742+an+dn); c.scale(1.,sy); c.drawRRect(skia.RRect.MakeRectXY(R(-540+8,-150+14,1080,316),18,18),P((40,14,24),.35)); toon.box(-540,-158,1080,316,(255,248,226),12,18); toon.text('1 BREAD',0,-62,84,(60,20,30)); ft=toon.F('Bold',142); q='₹1,00,00,00'; A_=ft.measureText(q); b_=ft.measureText('1'); z_=ft.measureText('0'); x=-(A_+z_)/2; c.drawString(q,x,92,ft,P((60,20,30) if new else (190,16,28)))
    if new: k=1+.55*math.exp(-6*max(0,h-F0-.3)); c.save(); c.translate(x+A_+b_*.62+30,40); c.scale(k,k); c.drawCircle(0,0,64,P((255,206,40))); c.drawCircle(0,0,64,toon.ln(8)); c.drawString('1',-b_/2-4,53,ft,P((190,16,28))); c.restore()
    else: c.drawString('0',x+A_,92,ft,P((190,16,28)))
    c.restore()
    for q in(-1,1): hx,hy=1056+q*540,742+an+dn; toon.shp(toon.sm([(hx-38,hy-30),(hx-10,hy-46),(hx+26,hy-42),(hx+42,hy-8),(hx+32,hy+32),(hx-6,hy+44),(hx-36,hy+26)]),(236,170,122),10,-8,-8); [c.drawLine(hx-20,hy-12+i*18,hx+16,hy-12+i*18,toon.ln(6)) for i in(0,1)]
    r=unsk(a_,s_)
    if hit>.03: M=np.float32([[1,0,12*hit*math.sin(t*90)],[0,1,16*hit*math.cos(t*80)]]); r=cv2.warpAffine(r,M,(CW,CH),borderMode=cv2.BORDER_REPLICATE)
    return r
def s4(t):
    """the smile falls, then the money"""
    h=hold(t); im=crop(RAJ2,CW/2+lerp(0,60,eio(t/4.6)),CH/2,1.04+.10*eio(t/4.6)); a=h>.55; b=h>1.05; fa=h-1.75; s=spring(h-1.05,1.3,4); y=CH+120+58*s*(b); dim=1-.30*eio((t-1.0)/1.6)
    lk=(.9,-.05) if h<1.35 else (.1,.75) if h<2.7 else (0,0); mo='grin' if not a else 'flat' if not b else 'sad'; hd=((-210,1090),(230,1080)) if fa<.15 else ((-268,1130),(268,1130))
    def d(c): toon.person('raju',560,y,1.0,h,'big' if a else 'dot',lk,.12 if not a else -.35 if not b else -1.0,mo,hd,legs=False,front=lambda:cash(c,h,fa if fa>0 else None),tilt=-3-7*s*b,blink=(.42<h<.55) or (2.55<h<2.7) or (3.55<h<3.7),sweat=b and h<2.7,bob=.6)
    r=fig(im,d,int(h*6),1500,520,fl=(1+.04*math.sin(t*9))*dim,amb=tuple(q*lerp(1,.80,eio((t-1.0)/1.6)) for q in(.60,.54,.84)))
    if t>2.2:
        v=t-2.2; nx=1180-120*math.sin(v*2.3); ny=-60+390*v; n,al=art('note',150,84)[:2]; put(r,art('note',150,84),nx,ny,28*math.sin(v*2.3+.6),1.25)
    return r
SC=((s1,3.7),(s2,3.4),(s3,3.6),(s4,4.9)); CAPS=((0,3.7,'Raat 9 baje. |Raju aakhri baar bhaaga.'),(3.9,7.1,'Jeb mein |poore ek crore.'),(8.6,10.7,'Ek bread, |ek crore EK rupaya!'),(12.0,15.6,'Raju |ek rupaye se |gareeb reh gaya.'))
class L1: j={'L_x':[(1700,420,1)]}
def frame(t):
    o=0
    for i,(f,d) in enumerate(SC):
        if t<o+d or i==len(SC)-1: im=f(min(t-o,d)); break
        o+=d
    cp=next((s for a,b,s in CAPS if a<=t<b),None); return fin(im,L1,t,None,cp or '',None if t>3.7 else 'Raat 9 baje',22) if cp else fin0(im,t)
def fin0(out,t):
    im=cv2.resize(out,(W,H),interpolation=cv2.INTER_AREA); im=cv2.multiply(im,EDG,scale=1/255); im=cv2.blendLinear(im,WHT,EM,EM1); im=cv2.multiply(im,PAP,scale=1/255); a,s,c=sk(im); moths(c,t,[(1700/K,420/K)],22); c.drawRRect(skia.RRect.MakeRectXY(R(63,59,F('Bold',22).measureText('OOPS MY BUSINESS')+44,48),24,24),P(CRM)); brand(c); s.flushAndSubmit(); return a
if ARG[1]=='still':
    L=[cv2.resize(cv2.cvtColor(frame(float(a)),cv2.COLOR_RGBA2BGR),(960,540),interpolation=cv2.INTER_AREA) for a in ARG[3:]]; len(L)%2 and L.append(L[0]*0); cv2.imwrite(ARG[2],np.vstack([np.hstack(L[i:i+2]) for i in range(0,len(L),2)]),[1,93])
else:
    a,b=int(ARG[2]),int(ARG[3]); p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgba','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','medium','-crf','16','-g','48','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',ARG[4]],stdin=subprocess.PIPE)
    for i in range(a,b): p.stdin.write(frame(i/FPS)[...,:4].tobytes())
    p.stdin.close(); p.wait()
