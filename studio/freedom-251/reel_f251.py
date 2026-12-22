"""Vertical reels A (whitener) and B (the maths) cut from the same voice. usage: A|B audio out|still out t..|range f0 f1 out|nframes"""
import sys; import doc_kit as K; K.W,K.H=1080,1920
from f251 import *
import json,subprocess,unicodedata
W,H=1080,1920; REEL=sys.argv[1]; WORDS=json.load(open('work/align.json'))
def nm(s): return unicodedata.normalize('NFC',s.strip('.,।?!"…:;\'').lower())
NW=[nm(w[0]) for w in WORDS]
def ix(tok,a=0): return next(i for i in range(a,len(NW)) if NW[i].startswith(nm(tok)))
if REEL=='A':
    r0=ix('reporters',ix('reporters')+1); ad=ix('adcom',r0); v0=ix('वो',ad); h0=ix('adcom',ix('पलट',ad)); ru=ix('रुको')
    SP=[(0,ix('जाओ')),(r0,ad),(v0,ix('थे',v0)),(h0,ix('रुपये',h0)),(ru,ix('इक्यावन',ru))]
else:
    q=ix('सात',ix('असली')); j=ix('जुलाई'); pa=ix('तो',j); l=ix('लेकिन',pa); m=ix('अब',l); bz=ix('business',m)
    SP=[(q,ix('था',ix('plan',q))),(j,ix('घाटा',j)),(pa,ix('से',ix('ads',pa))),(l,ix('था',ix('बचता',l))),(m,ix('गड्ढा',m)),(bz,ix('है',ix('ख़तरा',bz)))]
SEG=[];o=0
for i,j_ in SP: a=max(0,WORDS[i][1]-.08); b=min(WORDS[j_][2]+.16,WORDS[j_+1][1]-.02); b=max(b,a+.3); SEG.append((a,b,o)); o+=b-a+.1
DUR=o+1.6
def T(k,tok,n=1):
    c=0
    for x in range(SP[k][0],SP[k][1]+1):
        if NW[x].startswith(nm(tok)):
            c+=1
            if c==n: return WORDS[x][1]-SEG[k][0]+SEG[k][2]
    raise KeyError(tok)
BLU=(38,84,220);ORG=(214,96,20);RDD=(176,30,44);GRD=(14,120,74);VIOL=(98,48,190);TEA=(10,120,140);NIG=(24,34,92)
X=W/2
def two(c,a,b,k,y=360,sz=78): text(c,a,X,y,'xb',sz,WHITE,a=eo(k),maxw=900); text(c,b,X,y+sz*1.15,'xb',sz,YEL,a=eo(k),maxw=900,glow=YEL)
def end(c,t,t0): 
    k=pr(t,t0,.35)
    if k>0: c.drawRect(skia.Rect.MakeXYWH(0,0,W,H),P((20,10,60),.88*eo(k))); text(c,'OOPS',X,860,'xb',200,WHITE,a=k,glow=YEL); text(c,'MY BUSINESS',X,980,'xb',84,YEL,a=k); chip(c,'POORI KAHANI YOUTUBE PAR',X,1130,k,WHITE,INK,42)
def A_(c,t,k,o):
    if k==0:
        stage(c,t,ORG); two(c,'₹251 KE PHONE PAR','WHITENER KYUN LAGA THA?',1,370,64); f=T(0,'पूरा')-.2; p=pr(t,T(0,'pizza')-.3,.4)
        fphone(c,X,960,800,t,deg=7*math.sin(t),glow=YEL); tag(c,'₹251',330,690,430,1,YEL)
        if 0<p and t<f: pizza(c,800,1230,190*eo(p),t*12)
        if t>f: chip(c,'POORA SMARTPHONE',X,1380,pr(t,f,.35),WHITE,INK,50)
    elif k==1:
        stage(c,t,TEA,(160,240,255)); a=T(1,'सफ़ेद')-.3; b=T(1,'खुरचा')-.35; n=T(1,'नीचे'); d=T(1,'adcom')-.45; two(c,'PHONE KE UPAR','EK SAFED DHABBA',pr(t,o,.3)); whitener_photo(c,X,880,900,t,pr(t,a,1.2),pr(t,b,max(.8,n-b+.4))); chip(c,'ADCOM',X,1330,pr(t,d,.25),RED,WHITE,100)
    elif k==2:
        stage(c,t,VIOL); two(c,'WO SAFED CHEEZ?','WHITENER',pr(t,T(2,'whitener')-.2,.3)); bottle(c,300,950,2.4); q=pr(t,T(2,'school')-.3,.4); e=panel(c,500,720,480,420,q,CREAM)
        if q>0:
            for i in range(5): c.drawLine(520,790+i*70,960,790+i*70,S((160,190,240),3,e))
            text(c,'2+2=5',720,960,'xb',110,INK,a=e); z=eo(pr(t,T(2,'मिटाने')-.3,.4)); c.drawPath(rrect(822,860,100,120,26),P(WHITE,z)); text(c,'4',872,960,'xb',110,BLUE,a=eo(pr(t,T(2,'मिटाने')+.3,.3)))
    elif k==3:
        stage(c,t,RDD); e=panel(c,110,480,860,830,pr(t,o,.4),CREAM,r=10); text(c,'ADCOM KA BAYAAN',X,590,'xb',62,INK,a=e); c.drawLine(170,630,910,630,S(INK,4,e))
        for i,(l,v,tt) in enumerate((('KISKO BECHE','RINGING BELLS',o+.4),('KITNE','~1,000 PHONE',T(3,'एक')-.2),('EK KI KEEMAT','₹3,600',T(3,'तीन')-.2))): q=eo(pr(t,tt,.35)); text(c,l,160,740+i*180,'b',34,(110,100,90),a=q,align='l'); text(c,v,920,(812 if i<2 else 872)+i*180,'xb',66 if i<2 else 140,INK if i<2 else RED,a=q,align='r')
    else:
        stage(c,t,ORG); a=T(4,'तीन')-.2; b=T(4,'दो')-.25
        if t<a: text(c,'RUKO.',X,900,'xb',250,WHITE,a=eo(pr(t,o,.2)),glow=YEL)
        else: fphone(c,X,930,620,t); tag(c,'₹3,600',330,620,560,pr(t,a,.3),WHITE,sub='MEIN KHAREEDA'); tag(c,'₹251',760,1270,560,pr(t,b,.3),YEL,rot=6,sub='MEIN BECHENGE')
def B_(c,t,k,o):
    if k==0: stage(c,t,VIOL); two(c,'₹251 KA PHONE:','COMPANY KA ASLI PLAN?',1,370,68); fphone(c,X,930,740,t,deg=7*math.sin(t),glow=YEL); tag(c,'₹251',330,680,430,1,YEL); crowd(c,t,1330,1800,1)
    elif k==1:
        stage(c,t,BLU); two(c,'CEO KA APNA HISAAB','EK PHONE KI LAAGAT',pr(t,o,.4)); a=T(1,'ग्यारह')-.2; b=T(1,'दो')-.2; g=T(1,'नौ')-.2; ba=1320; e=eio(pr(t,a,.8)); c.drawRect(skia.Rect.MakeXYWH(180,ba-680*e,300,680*e),grad_paint(0,640,0,ba,[(255,120,120),(190,30,50)])); text(c,'₹1,180',330,ba-680*e-26,'xb',74,WHITE,a=e); text(c,'LAAGAT',330,1380,'b',36,WHITE,a=e)
        e=eio(pr(t,b,.6)); c.drawRect(skia.Rect.MakeXYWH(600,ba-145*e,300,145*e),P(GRN)); text(c,'₹251',750,ba-45,'xb',74,INK,a=e); text(c,'BIKRI',750,1380,'b',36,WHITE,a=e); q=pr(t,g,.4)
        if q>0: r=rrect(600,640,300,535,8); c.drawPath(r,P(RED,.25*eo(q))); s=S(YEL,5,eo(q)); s.setPathEffect(skia.DashPathEffect.Make([18,14],t*30)); c.drawPath(r,s); text(c,'−₹930',750,930,'xb',84,YEL,a=eo(q),glow=RED)
    elif k==2:
        stage(c,t,GRD); two(c,'TO PAISA AAYEGA','KAHAN SE?',pr(t,o,.3)); fphone(c,X,920,620,t,lambda c,x,y,w,h:(c.drawRect(skia.Rect.MakeXYWH(x,y,w,h),P((30,40,90))),[c.drawPath(rrect(x+w*.09+(i%3)*w*.29,y+h*.08+(i//3)*h*.18,w*.23,w*.23,14),P(PCOL[i%8])) for i in range(12)]))
        for i,(l,tk) in enumerate((('APP WALE','app'),('WEBSITE ADS','website'))): chip(c,l,290+i*480,1340,pr(t,T(2,tk)-.2,.3),YEL if i else WHITE,INK,48)
        for j in range(8): u=(t*.6+j/8)%1; coin(c,lerp(100 if j%2 else 980,X,u),900-200*math.sin(u*3.14),30)
    elif k==3:
        stage(c,t,NIG,(140,170,255),False); two(c,'SAB JODNE KE BAAD BHI','GHATA',pr(t,o,.4)); y0=640; sc=560/1180; x=380
        for v,off,l,col,tt in ((251,0,'₹251 BIKRI',GRN,o+.4),(700,251,'₹700 APPS + ADS',CYN,o+1)): e=eio(pr(t,tt,.5)); c.drawRect(skia.Rect.MakeXYWH(170,y0+off*sc,740,v*sc*e),P(col)); text(c,l,540,y0+(off+v/2)*sc+16,'xb',50,INK,a=cl(e*3-2))
        q=pr(t,T(3,'एक')-.2,.3)
        if q>0: c.drawRect(skia.Rect.MakeXYWH(170,y0+951*sc,740,229*sc),P(RED,.6+.4*math.sin(t*7)**2)); big_number(c,'−₹180-270',X,1360,q,YEL,120)
    else:
        d=T(5,'business')-.1 if k==5 else 1e9
        if k==4 and t<T(4,'जितने')-.2:
            stage(c,t,ORG); a=T(4,'बारह')-.4; calc(c,X,830,560,'180' if t<T(4,'सात')-.1 else ('× 7 CRORE' if t<a else '−1,260 CR'),1,t,GREEN if t<a else RED); big_number(c,'₹1,260 CRORE',X,1370,pr(t,a,.35),YEL,110)
        else:
            stage(c,t,NIG,(140,170,255),False); t4=T(4,'जितने')-.2; u=eio(pr(t,t4,2.2)); w=240+560*u; h=80+260*u; gy=1000; c.drawRect(skia.Rect.MakeXYWH(0,gy-50,W,H),grad_paint(0,gy,0,H,[(70,150,90),(26,70,50)])); r=skia.Rect.MakeXYWH(X-w/2,gy+170-h/2,w,h); c.drawOval(r,grad_paint(0,gy,0,gy+340,[(6,6,14),(60,20,30)])); c.drawOval(r,S((30,50,40),10))
            for i in range(22):
                sd=-1 if i%2 else 1; sp=(t*.18+i/22)%1; xx=X+sd*lerp(620,30,sp); yy=gy+110+(i*37)%120; fl=max(0,(w/2-abs(xx-X))/130)
                if fl<1.6: c.save(); c.clipRect(skia.Rect.MakeXYWH(0,0,W,gy+170+h*.42)); person(c,xx,yy+fl**2*170-abs(math.sin(t*8+i))*8,72,PCOL[i%8]); c.restore()
            if k==4: two(c,'JITNE CUSTOMER','UTNA BADA GADDHA',pr(t,t4,.4),480,84)
            else: two(c,'HAR BIKRI PAR NUKSAAN?','TO BHEED HI KHATRA',pr(t,o+.3,.4),480,76)
def frame(t):
    s=skia.Surface(W,H); c=s.getCanvas(); k=max(i for i,q in enumerate(SEG) if t>=q[2]); o=SEG[k][2]; (A_ if REEL=='A' else B_)(c,t,k,o); u=(t-o)/.2
    if k and u<1: c.drawRect(skia.Rect.MakeXYWH(0,0,W,H),P(WHITE,.35*(1-u)))
    grain(c); L=SEG[-1]; tl=L[2]+L[1]-L[0]
    c.drawPath(rrect(X-120,1440,240,58,14),P((10,12,28),.6)); text(c,'OOPS MY BUSINESS',X,1477,'xb',19,YEL,track=1); end(c,t,tl+.05); return s.makeImageSnapshot()
m=sys.argv[2]
if m=='nframes': print(int(DUR*30))
elif m=='audio':
    import soundfile as sf
    x,sr=sf.read('work/mix.wav'); ps=[]
    for a,b,_ in SEG: z=x[int(a*sr):int(b*sr)].copy(); f=int(.02*sr); z[:f]*=np.linspace(0,1,f)[:,None]; z[-f:]*=np.linspace(1,0,f)[:,None]; ps+=[z,np.zeros((int(.1*sr),2))]
    ps.append(np.zeros((int(1.6*sr),2))); sf.write(sys.argv[3],np.concatenate(ps),sr); print(DUR)
elif m=='still':
    import cv2; L=[]
    for k,(a,b,o) in enumerate(SEG): L+=[o+.45*(b-a),o+.93*(b-a)]
    L=[0]+L+[DUR-.3]; ims=[cv2.resize(frame(v).toarray()[...,:3],(300,533),interpolation=cv2.INTER_AREA) for v in L]
    while len(ims)%7: ims.append(ims[0]*0)
    cv2.imwrite(sys.argv[3],np.vstack([np.hstack(ims[i:i+7]) for i in range(0,len(ims),7)]))
else:
    f0,f1,out=int(sys.argv[3]),int(sys.argv[4]),sys.argv[5]; p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgra','-s','1080x1920','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','medium','-crf','16','-threads','1','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',out],stdin=subprocess.PIPE)
    for f in range(f0,f1): p.stdin.write(frame(f/30).toarray().tobytes())
    p.stdin.close(); p.wait(); print('done',p.returncode)
