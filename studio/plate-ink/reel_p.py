"""vertical reels for the cable film: reel_d.py S1|S2 mids|still|render"""
import sys; RN=sys.argv[1]; CMD=sys.argv[2:]; sys.argv=['x','none']; exec(open('film_p.py').read())
WAV='work/mix.wav'; SCT=[(q,i) for i,(q,_) in enumerate(SC)]
VERT=True; CW,CH=1188,2112; yy,xx=np.mgrid[0:CH,0:CW].astype(np.float32); WO,HO=1080,1920; _F.clear()
RO=lambda a:cv2.resize(np.ascontiguousarray(np.rot90(a)),(WO,HO))
EMV=RO(EM2); EDV=RO(ED2); PAV=RO(PA2); WHV=np.full((HO,WO,3),255,np.uint8); V={i:f for i,(_,f) in enumerate(SC)}
SC_=dict(zip(SL,[a for a,_ in SC])); A0=lambda l:SC_[l]
SG=dict(S1=lambda:[(0,A0('2c')),(A0('2g'),A0('m1')),(A0('3a'),B('b9')+.45)],S2=lambda:[(A0('5m'),A0('6a')),(A0('5a'),A0('6a')),(A0('7a'),VEND+2.6)])[RN]()
TT=dict(S1=('r1','r2'),S2=('u1','u2'))[RN]; LEN=[b-a for a,b in SG]; RD=sum(LEN)
def src(t):
    for (a,b),l in zip(SG,LEN):
        if t<l-1e-6: return a+t
        t-=l
    return SG[-1][1]-.002
def tw(n,h): i=cv2.imread(f'o/tt_{n}.png',-1); return i.shape[1]*h/160
def wrap(c_):
    f=F('Bold',52); W_=[(w,q%2) for q,s in enumerate(c_.split('|')) for w in s.split()]; tot=f.measureText(' '.join(w for w,_ in W_)); n=1 if tot<880 else 2 if tot<1700 else 3; L=[[]]; x=0
    for w in W_:
        m=f.measureText(w[0]+' ')
        if x+m*.5>tot/n and len(L)<n: L.append([]); x=0
        L[-1].append(w); x+=m
    return f,L
TD=dict(S1=1.6,S2=2.2)[RN]
def vframe(t):
    t=min(t,RD-.002); T=src(t); i=[k for a,k in SCT if T>=a-1e-6][-1]; 
    if i not in V: i=min(V,key=lambda k:abs(dict((k_,a_) for a_,k_ in SCT)[k]-T))
    st=dict((k,a) for a,k in SCT); a=st[i]; b=st.get(i+1,DUR); N[0]=i; im,(cx,cy,z)=V[i](T-a,b-a); z=max(1.,z); cx=min(max(cx,.5/z),1-.5/z); cy=min(max(cy,.5/z),1-.5/z); s=WO/CW*z; im=cv2.warpAffine(im,np.float32([[s,0,WO/2-cx*CW*s],[0,s,HO/2-cy*CH*s]]),(WO,HO),flags=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    im=cv2.multiply(im,EDV,scale=1/255); im=cv2.blendLinear(im,WHV,EMV,1-EMV); im=cv2.multiply(im,PAV,scale=1/255); s_,s,c=sk(im); TW.use(c)
    if t<TD:
        c.drawRect(R(0,0,WO,760),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,0),(0,760)],[skia.Color(14,20,60,190),skia.Color(14,20,60,0)]))); h1=min(150,900/tw(TT[0],1)); h2=min(180,900/tw(TT[1],1)); out2(c,TT[0],540,500,h1,WH3,13); out2(c,TT[1],540,500+h2*1.32,h2,(255,216,40),15)
    tg=TAGS.get(i) if t>=TD else None; f=F('Bold',26); q='OOPS MY BUSINESS'; w=f.measureText(q); c.drawRRect(skia.RRect.MakeRectXY(R(540-w/2-24,262,w+48,50),25,25),P(INK)); c.drawString(q,540-w/2,296,f,P(CRM))
    if tg: f=F('Bold',40); w=f.measureText(tg); c.save(); c.translate(540,362); c.rotate(-1.2); c.drawRect(R(-w/2-22+5,-30+7,w+44,66),P((18,12,28),.6)); c.drawRect(R(-w/2-22,-30,w+44,66),P(YEL)); c.drawRect(R(-w/2-22,-30,w+44,66),TW.ln(5)); c.drawString(tg,-w/2,17,f,P(DK_)); c.restore()
    if i in EXA: f=F('Bold',24); c.drawString('Example',72,300,f,P((255,255,255)))
    j=max([q for q in range(len(CAP)) if T+.03>=CT[q]],default=-1)
    if j>=0 and CAP[j][1] and T<min(CT[j+1]-.02,CE[j]):
        f,L=wrap(CAP[j][1]); k=eo((T-CT[j])/.12); mw=max(f.measureText(' '.join(w for w,_ in l)) for l in L); hh=len(L)*66+34; y0=1490-hh; c.drawRoundRect(R(540-mw/2-32,y0+(1-k)*14,mw+64,hh),20,20,P((18,12,28),k))
        for n,l in enumerate(L):
            x=540-f.measureText(' '.join(w for w,_ in l))/2
            for w,q in l: c.drawString(w,x,y0+66*n+66+(1-k)*14,f,P(YEL if q else WH3,k)); x+=f.measureText(w+' ')
    s.flushAndSubmit(); s_[...,3]=255; return s_
if CMD[0]=='mids':
    L=[]; print(RN,round(RD,2),[round(q,2) for q in LEN]); ts=[]; t=0
    marks=[float(x) for x in CMD[2].split(',')] if len(CMD)>2 else sorted({0.0}|{round(q,3) for q in np.arange(0,RD,RD/28)})
    for t in marks: g=cv2.resize(cv2.cvtColor(vframe(t+.3 if t else 0),cv2.COLOR_RGBA2BGR),(324,576),interpolation=cv2.INTER_AREA); cv2.putText(g,f'{t:.1f}',(8,566),0,.6,(0,0,255),2); L.append(g)
    while len(L)%10: L.append(L[0]*0)
    cv2.imwrite(CMD[1],np.vstack([np.hstack(L[i:i+10]) for i in range(0,len(L),10)]),[1,88])
elif CMD[0]=='still': cv2.imwrite(CMD[2],cv2.cvtColor(vframe(float(CMD[1])),cv2.COLOR_RGBA2BGR),[1,95])
elif CMD[0]=='render':
    import soundfile as sf
    m,sr=sf.read(WAV); o=[]
    for a,b in SG: q=m[int(round(a*sr)):int(round(b*sr))].copy(); n=int(.012*sr); r=np.linspace(0,1,n)[:,None]; q[:n]*=r; q[-n:]*=r[::-1]; o.append(q)
    o=np.concatenate(o); sf.write(f'work/{RN}.wav',o,sr); n=int(RD*24); tmp=f'seg/{RN}_x.mp4'
    p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgba','-s',f'{WO}x{HO}','-r','24','-i','-','-i',f'work/{RN}.wav','-map','0:v','-map','1:a','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','medium','-crf','15','-g','48','-threads','1','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-c:a','aac','-b:a','256k','-movflags','+faststart','-shortest',tmp],stdin=subprocess.PIPE)
    for q in range(n):
        p.stdin.write(vframe(q/24).tobytes()); q%96==0 and print(q,n,flush=True)
    p.stdin.close(); p.wait(); os.rename(tmp,CMD[1]); print('done',p.returncode)

elif CMD[0]=='patch':
    a,b=int(CMD[1]),int(CMD[2]); p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgba','-s',f'{WO}x{HO}','-r','24','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','medium','-crf','15','-g','48','-threads','1','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',CMD[3]],stdin=subprocess.PIPE)
    for q in range(a,b): p.stdin.write(vframe(q/24).tobytes())
    p.stdin.close(); p.wait()
