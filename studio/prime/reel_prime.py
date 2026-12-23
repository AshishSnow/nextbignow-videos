"""Vertical reels cut from the same voice. usage: A|B audio out|still out|range f0 f1 out|nframes"""
import sys; import doc_kit as K; K.W,K.H=1080,1920
from prime_kit import *
import json,unicodedata
W,H=1080,1920; X=W/2; REEL=sys.argv[1]; WORDS=json.load(open('work/align.json'))
def nm(s): return unicodedata.normalize('NFC',s.strip('.,।?!"…:;\'').lower())
NW=[nm(w[0]) for w in WORDS]
def ix(tok,a=0): return next(i for i in range(a,len(NW)) if NW[i].startswith(nm(tok)))
if REEL=='A': SP=[(0,ix('इतनी',ix('तैंतीस'))-1)]
else:
    a=ix('इसी',ix('आरोप')); b=ix('forbes'); h=ix('hype'); SP=[(a,b-1),(h,ix('आपने',h)-1)]
SEG=[];o=0
for i,j in SP: a=max(0,WORDS[i][1]-.08); b=min(WORDS[j][2]+.2,WORDS[j+1][1]-.02); b=max(b,WORDS[j][1]+.3); SEG.append((a,b,o)); o+=b-a+.12
DUR=o+1.7
def T(tok,n=1,k=0):
    c=0
    for x in range(SP[k][0],SP[k][1]+1):
        if NW[x].startswith(nm(tok)):
            c+=1
            if c==n: return WORDS[x][1]-SEG[k][0]+SEG[k][2]
    raise KeyError(tok)
RED_=(226,28,62);BLU=(24,96,236);PNK=(236,50,140);GRN_=(12,150,92);VIO_=(110,52,214);ORG=(238,112,24)
def B(c,s,y,k,sz,col=WHITE,glow=None,x=X,mw=900): big(c,s,x,y,k,sz,col,glow,maxw=mw)
def A_(c,t):
    m=[0,T('एक')-.2,T('दुकान')-.2,T('दो')-.2,T('जिन')-.2,T('ksi')-.2,T('arsenal')-.25,T('दूसरे')-.25,T('और',4)-.2 if False else T('तैंतीस')-3.0]; k=max(i for i,v in enumerate(m) if t>=v); a=m[k]
    if k==0:
        stage(c,t,RED_); q=pr(t,T('धीरे'),1.6)
        for i,(x,h,o) in enumerate(((210,640,3),(870,640,4),(360,740,1),(720,740,2),(540,860,0))): z=eo(cl(q*2.4-(4-i)*.32)) if i<4 else 0; bt(c,o,x,1010-z*50+8*math.sin(t*2+i),h,(-1)**i*z*5,1-.9*z)
        text(c,'PRIME KAISE',X,390,'xb',118,WHITE,maxw=900); text(c,'GAYAB HO GAYI?',X,510,'xb',104,YEL,maxw=900)
    elif k==1: vid(c,218180,t,a,0,.25,'b'); qline(c,t,1330,150,pr(t,a+.4,.8)); B(c,'PRIME KA CRAZE',420,pr(t,T('prime',2)-.1,.3)*(t<T('लंबी')-.15),100); B(c,'LAMBI-LAMBI LINE',420,pr(t,T('लंबी')-.15,.3),104,YEL,SAF)
    elif k==2: sold=T('ख़त्म')-.35; stage(c,t,BLU); fr=1-eio(pr(t,a+.6,max(.8,sold-a-.5))); shelf(c,t,X,640,940,3,6,270,fr); B(c,'%d MINUTE'%int(30*(1-fr)),420,1,130); B(c,'SOLD OUT',970,pr(t,sold,.3),180,RED,(60,0,0))
    elif k==3: stage(c,t,VIO_); bt(c,0,X,800,700,4*math.sin(t),1,WHITE); tag(c,'₹200',X,400,480,pr(t,a,.3)*(t<T('uk')-.2),WHITE,rot=-4); chip(c,'UK KI EK DUKAAN',X,370,pr(t,T('uk')-.2,.3),WHITE,INK,56); B(c,'₹10,000',1360,pr(t,T('दस')-.25,.3),220,YEL,SAF)
    elif k==4: vid(c,3361,t,a,1,.05,'b'); [bt(c,i,lerp(-150,1230,((t-a)*.16+i*.25)%1),800-240*math.sin(((t-a)*.16+i*.25)%1*3.14),330,-14) for i in range(4)]; B(c,'BAHAR SE',1240,pr(t,T('बाहर',2)-.2,.3),120); B(c,'MANGAKAR BECHTE',1360,pr(t,T('मँगाकर')-.2,.3),96,YEL)
    elif k==5: vid(c,9585,t,a,2,.3); ph(c,'duo',X,830,930,pr(t,a,.4),-2); B(c,'ITNI POPULAR',420,pr(t,T('popular')-.2,.3),112); chip(c,'KSI + LOGAN PAUL',X,1270,pr(t,a+.3,.3),YEL,INK,62)
    elif k==6:
        vid(c,43481,t,a,3,.42)
        for i,(l,tk) in enumerate((('ARSENAL','arsenal'),('BARCELONA','barcelona'),('BAYERN MUNICH','bayern'),('UFC','ufc'))): B(c,l,500+i*190,pr(t,T(tk)-.12,.3),124,WHITE if i<3 else YEL)
        chip(c,'SAB KE SAATH PRIME',X,1300,pr(t,T('सबके')-.1,.3),YEL,INK,56)
    elif k==7: vid(c,45703,t,a,1,.42); q=pr(t,T('दस',2)-.4,1.1); B(c,f'₹{int(10000*eio(q)):,}',820,pr(t,T('दस',2)-.4,.3),220,YEL,SAF); B(c,'CRORE KI SALE',990,pr(t,T('करोड़')-.2,.3),110); chip(c,'DOOSRE HI SAAL',X,560,pr(t,a,.3),WHITE,INK,60)
    else:
        b=T('तैंतीस')-.2; k3=pr(t,b,.3); sh=16*math.sin(t*55)*(1-pr(t,b,.6)) if t>b else 0; c.save(); c.translate(sh,0); stage(c,t,RED_); bt(c,0,X,1090,700,4*math.sin(t),1,WHITE); B(c,'₹10,000',420,1,170); strike(c,190,890,365,pr(t,b-.4,.3),YEL,18); B(c,'₹33',690,k3,300,YEL,SAF); c.restore()
def B_(c,t,k):
    if k==1: stage(c,t,RED_); B(c,'HYPE',560,1,240); B(c,'CUSTOMER LAATI HAI',690,pr(t,T('customer',1,1)-.2,.3),82); B(c,'PRODUCT',1020,pr(t,T('उसे',1,1)-.2,.3),180,YEL,SAF); B(c,'ROK KAR RAKHTA HAI',1150,pr(t,T('रखता',1,1)-.7,.3),82); return
    m=[0,T('10')-.2,T('ksi')-.2,T('भीड़')-.2,T('fans')-.2,T('लेकिन')-.2,T('youtuber')-.2,T('पर')-.2]; q=max(i for i,v in enumerate(m) if t>=v); a=m[q]
    if q==0: stage(c,t,ORG,(255,220,150),False); india_map(c,X-60,1010,26,1,t,(72.87,19.07),pr(t,T('india')-.2,.4),'MUMBAI',WHITE); bt(c,0,860,1080,520,6*math.sin(t),1,WHITE); text(c,'PRIME INDIA MEIN',X,390,'xb',96,WHITE,maxw=900); text(c,'KYUN NAHI CHALI?',X,510,'xb',100,YEL,maxw=900)
    elif q==1: vid(c,31086,t,a,0,.35); cal(c,X,800,560,'NOVEMBER 2024','10',pr(t,a,.35)); B(c,'JIO WORLD DRIVE',1240,pr(t,T('jio')-.15,.3),96); B(c,'MUMBAI',1370,pr(t,T('mumbai')-.1,.3),120,YEL,SAF)
    elif q==2: vid(c,48509,t,a,2,.35); ph(c,'duo',X,800,930,pr(t,a,.35),-2); chip(c,'KSI + LOGAN',X,1240,pr(t,a+.2,.3)*(t<T('mrbeast')-.15),WHITE,INK,64); chip(c,'+ MRBEAST',X,1240,pr(t,T('mrbeast')-.15,.3),YEL,INK,84)
    elif q==3: f=T('बंद')-.4; stage(c,t,VIO_); crowd(c,t,1060,1890,1); ph(c,'duo',X,500,800,pr(t,a,.3),-2); B(c,'ITNI BHEED',880,pr(t,a,.3)*(t<f),150); B(c,'EVENT BAND',880,pr(t,f,.3),150,YEL,RED)
    elif q==4: stage(c,t,PNK); crowd(c,t,1060,1890,1); [bt(c,i,250+i*290,540+(i!=1)*30,520,(i-1)*8+3*math.sin(t*3+i),eo(pr(t,a+i*.1,.3))) for i in range(3)]; B(c,'PYAAR BAHUT',920,pr(t,T('प्यार')-.2,.3),140)
    elif q==5:
        stage(c,t,BLU); b=T('उसी')-.2; e=eo(pr(t,b,.4)); x=lerp(X,300,e); bt(c,0,x,740,700,3*math.sin(t),1,WHITE); tag(c,'₹399',x,1260,lerp(600,420,e),pr(t,T('तीन')-.2,.3),YEL)
        if e>0: c.drawPath(rrect(680,500,210,580,48),P((250,150,40),e)); c.drawPath(rrect(735,400,100,110,14),P(WHITE,e)); text(c,'SPORTS',785,780,'xb',40,WHITE,a=e); text(c,'DRINK',785,828,'xb',40,WHITE,a=e); tag(c,'~₹50',785,1260,420,pr(t,T('पचास')-.2,.3),WHITE)
    elif q==6: stage(c,t,VIO_); crowd(c,t,1060,1890,1); [bt(c,i+2,250+i*290,480,420,(i-1)*8+3*math.sin(t*3+i)) for i in range(3)]; B(c,'MILNE AAYE:',820,pr(t,T('मिलने',1)-.2,.3),110); B(c,'HAZAARON',960,pr(t,T('हज़ारों')-.2,.3),140,YEL,SAF)
    else: vid(c,49349,t,a,2,.35); B(c,'HAR HAFTE ₹400?',780,pr(t,T('हफ़्ते')-.2,.3),104); B(c,'KITNE',960,pr(t,T('कितने')-.2,.3),150,YEL,SAF); B(c,'KHAREEDENGE?',1090,pr(t,T('कितने')+.2,.3),112,YEL,SAF)
def frame(t):
    s=skia.Surface(W,H); c=s.getCanvas(); k=max(i for i,q in enumerate(SEG) if t>=q[2]); A_(c,t) if REEL=='A' else B_(c,t,k); grain(c); L=SEG[-1]; tl=L[2]+L[1]-L[0]+.05
    c.drawPath(rrect(X-120,1440,240,58,14),P((10,12,28),.6)); text(c,'OOPS MY BUSINESS',X,1477,'xb',19,YEL,track=1); e=eo(pr(t,tl,.3))
    if e>0: c.drawRect(skia.Rect.MakeXYWH(0,0,W,H),P((150,10,34),.94*e)); text(c,'OOPS',X,860,'xb',200,WHITE,a=e); text(c,'MY BUSINESS',X,980,'xb',84,YEL,a=e); chip(c,'POORI KAHANI YOUTUBE PAR',X,1130,e,WHITE,INK,42)
    return s.makeImageSnapshot()
m=sys.argv[2]
if m=='nframes': print(int(DUR*30))
elif m=='audio':
    import soundfile as sf
    x,sr=sf.read('work/mix.wav'); ps=[]
    for a,b,_ in SEG: z=x[int(a*sr):int(b*sr)].copy(); f=int(.02*sr); z[:f]*=np.linspace(0,1,f)[:,None]; z[-f:]*=np.linspace(1,0,f)[:,None]; ps+=[z,np.zeros((int(.12*sr),2))]
    ps.append(np.zeros((int(1.7*sr),2))); sf.write(sys.argv[3],np.concatenate(ps),sr); print(DUR)
elif m=='still':
    import cv2; n=20; ims=[cv2.resize(frame(v).toarray()[...,:3],(270,480),interpolation=cv2.INTER_AREA) for v in [0]+[DUR*(i+.6)/n for i in range(n)]]; cv2.imwrite(sys.argv[3],np.vstack([np.hstack(ims[i:i+7]) for i in range(0,21,7)]))
else:
    f0,f1,out=int(sys.argv[3]),int(sys.argv[4]),sys.argv[5]; p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgra','-s','1080x1920','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','medium','-crf','17','-threads','1','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',out],stdin=subprocess.PIPE)
    for f in range(f0,f1): p.stdin.write(frame(f/30).toarray().tobytes())
    p.stdin.close(); p.wait(); print('done',p.returncode)
