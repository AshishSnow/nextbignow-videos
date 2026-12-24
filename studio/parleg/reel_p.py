"""Vertical reels from the same voice. A|B audio out|still out|range f0 f1 out|nframes"""
import sys; import doc_kit as K; K.W,K.H=1080,1920
from pk_kit import *
import pk_kit,json,unicodedata
from doc_kit import *
W,H=1080,1920; X=W/2; REEL=sys.argv[1]; WORDS=json.load(open('work/align.json'))
def nm(s): return unicodedata.normalize('NFC',s.strip('.,।?!"…:;\'').lower())
NW=[nm(w[0]) for w in WORDS]
def ix(tok,a=0): return next(i for i in range(a,len(NW)) if NW[i].startswith(nm(tok)))
if REEL=='A': SP=(0,ix('साल',ix('ग़लती'))-1)
else: a=ix('2000'); SP=(a,ix('अब',ix('ग्राहक',a))-1)
A0=max(0,WORDS[SP[0]][1]-.08); B0=min(WORDS[SP[1]][2]+.25,WORDS[SP[1]+1][1]-.02); L=B0-A0; DUR=L+1.8
def T(tok,n=1):
    c=0
    for x in range(SP[0],SP[1]+1):
        if NW[x].startswith(nm(tok)):
            c+=1
            if c==n: return WORDS[x][1]-A0
    raise KeyError(tok)
def D(c,s,y,t,a,sz,col=WHITE,x=X,mw=880): F_(c,s,x,y,pr(t,a,.28),sz,col,'c',maxw=mw)
G=1290
def fA(c,t):
    m=[0,T('1994')-.2,T('2021')-.2,T('सत्ताईस')-.2,T('biscuit',2)-.25,T('company')-.2,T('बस')-.2,T('जानिए')-.2,T('पचास')-.25]; q=max(i for i,v in enumerate(m) if t>=v); a=m[q]
    if q==0: R(c,'teal',G); u=eio(pr(t,T('उठाओ')-.3,.5)); sc(c,X,1420,640,'??'); pack(c,X,1015-u*150+6*math.sin(t*2),820,'₹5',-3-u*5); chip(c,'₹5 KA PARLE-G',X,268,1,RED,WHITE,46); F_(c,'PACKET',X,430,1,140,WHITE,'c'); F_(c,'UTHAO.',X,565,1,140,WHITE,'c'); D(c,'WAZAN PADHO.',690,t,T('पीछे')-.2,112,GOLD)
    elif q in(1,2):
        R(c,('org','red')[q-1],G); yr,pr_,g,gt,n=(('1994','₹4','100 GRAM',T('सौ')-.2,12),('2021','₹5','~55 GRAM',T('पचपन')-.2,12))[q-1]; D(c,yr,430,t,a,190,GOLD); k=eio(pr(t,gt-.4,.6)) if q==2 else 0; pack(c,X,650,lerp(860,480,k),pr_,0,eo(pr(t,a,.3)),h=260); D(c,g,930,t,gt,140)
        for i in range(12): d=pr(t,gt-.3+(11-i)*.07,.4) if q==2 and i>6 else 0; e=eo(pr(t,(a+.4)+i*.09,.25)); bis(c,X-300+(i%4)*200,1060+(i//4)*125+d*300,185,d*80,e*(1-d))
    elif q==3: R(c,'blu',G); D(c,'27 SAAL MEIN',440,t,a,120); D(c,'DAAM',640,t,T('दाम')-.2,130); D(c,'+₹1',980,t,T('एक',1)-.2,330,GOLD); pack(c,X,1200,620,'₹5',-3,eo(pr(t,a,.3)),h=190)
    elif q==4:
        R(c,'vio',G); mm=T('आधे')-.2; k=eio(pr(t,mm,.35)); D(c,'AUR BISCUIT?',440,t,a,120)
        for d in (-1,1): c.save(); c.translate(X+d*k*60+(d>0)*k*120,820+(d>0)*k*380); c.rotate(d*k*10+(d>0)*k*30); c.clipRect(skia.Rect.MakeXYWH(-500 if d<0 else 0,-400,500,800)); bis(c,0,0,680,0,1 if d<0 else 1-k*.8); c.restore()
        D(c,'AADHE!',1230,t,mm,200,GOLD)
    elif q in(5,6):
        R(c,'grn',G); b=T('वज़न',2)-.3; pack(c,X-40,740,860,'₹5',-4)
        def ins(z): text(z,'NET WEIGHT',0,-60,'b',46,INK); text(z,'55 g',0,70,'xb',130,RED)
        magn(c,740,900,210,pr(t,b,.4),ins); D(c,'CHHUPAYA NAHI.',440,t,a,112) if t<b else (D(c,'LIKHA HOTA HAI.',440,t,b,108) if q==5 else D(c,'PADHA KISI NE NAHI.',440,t,a,100,GOLD))
    elif q==7: R(c,'org',G); pack(c,X,800,880,'₹5',5*math.sin(t*2)); D(c,'AISA KYUN KIYA?',440,t,T('क्यों')-.3,116)
    else: R(c,'red',G); coin(c,X,780,240,'50p',pr(t,a,.3),True); D(c,'50 PAISE',1160,t,a,180,GOLD); D(c,'KI GALTI',1330,t,T('ग़लती')-.2,150)
def fB(c,t):
    m=[0,T('company')-.2,T('चार')-.2,T('एक')-.2,T('लोगों')-.2,T('पचास',2)-.2,T('company',3)-.2,T('और',2)-.2,T('ग्राहक')-.2]; q=max(i for i,v in enumerate(m) if t>=v); a=m[q]
    if q==0: R(c,'org',G); sack(c,310,1420,440,'AATA',(180,90,20)); sack(c,760,1420,440,'CHEENI',(40,110,200)); arrow(c,X,1330,X,870,pr(t,T('महँगे')-.3,.5),RED,34); chip(c,'PARLE-G KI',X,268,1,RED,WHITE,50); F_(c,'50 PAISE',X,445,1,170,GOLD,'c',maxw=900); F_(c,'KI GALTI',X,600,1,150,WHITE,'c'); D(c,'KHARCHA BADHA',770,t,T('महँगे')-.2,90)
    elif q==1:
        b=T('कितना')-.1
        if t<b: vid(c,46977,t,a,3,.45); D(c,'"THODA SA',760,t,T('थोड़ा')-.2,140); D(c,'DAAM BADHA DO"',920,t,T('दाम')-.2,108,GOLD)
        else: R(c,'vio',G); coin(c,X,780,260,'50p',pr(t,b,.3),True); D(c,'SIRF 50 PAISE',1200,t,T('सिर्फ़')-.2,124,GOLD)
    elif q==2: R(c,'teal',G); pack(c,X,560,860,'',-2); tagp(c,'₹4.00',X,850,560,pr(t,a,.25)); arrow(c,X,990,X,1060,pr(t,a+.5,.3),WHITE,20); tagp(c,'₹4.50',X,1240,640,pr(t,T('साढ़े')-.2,.3),GOLD,-4)
    elif q==3:
        b=T('चालीस')-.25; R(c,'red',G); sh=14*math.sin(t*55)*(1-pr(t,b,.5)) if t>b else 0; c.save(); c.translate(sh,0); chip(c,'BUSINESS CASE STUDY',X,330,pr(t,a,.3),WHITE,INK,44); D(c,'6 MAHINE MEIN SALE',460,t,T('छह')-.2,86); D(c,'−40%',680,t,b,240,GOLD); stack(c,320,1360,8,290,1,.2); k=eio(pr(t,b,.6))
        for i in range(8): d=cl(k*3.2-(7-i)) if i>4 else 0; bis(c,760+7*math.sin(i*2.1)+d*200,1360-290*.28-i*58+d*d*300,290,2*math.sin(i*1.7)+d*90,1-d)
        F_(c,'₹4.00',320,1470,1,70,WHITE,'c'); F_(c,'₹4.50',760,1470,1,70,GOLD,'c'); c.restore()
    elif q==4:
        R(c,'org',G)
        for i in range(12):
            z=pr(t,a+i*.09,.7); x=170+(i%4)*245; y=lerp(-200,640+(i//4)*230+(i*53)%70,eo(z)); c.save(); c.translate(x,y); c.rotate((i*47)%50-25); p=rrect(-115,-74,230,148,8); shadow(c,p,16,12,.45); c.drawPath(p,P((255,250,236))); c.drawPath(skia.Path.Polygon([skia.Point(-115,-74),skia.Point(0,24),skia.Point(115,-74)],False),S((190,170,140),5)); c.restore()
        D(c,'SHIKAYAT KI',400,t,T('शिकायत')-.2,120); D(c,'CHITTHIYAN',520,t,T('चिट्ठियाँ')-.2,130,GOLD)
    elif q==5: c.drawColor(skia.Color(10,10,16)); coin(c,X,740,170,'50p',1,True); D(c,'50 PAISE',1060,t,a,160,GOLD); D(c,'KE LIYE.',1210,t,a+.3,140)
    elif q==6: R(c,'blu',G); pack(c,X,560,820,'',2); tagp(c,'₹4.50',X,850,540,1); strike(c,X-260,X+260,850,pr(t,T('वापस')-.3,.3),RED,24); tagp(c,'₹4.00',X,1190,680,pr(t,T('चार',3)-.2,.3),GOLD,-4)
    elif q==7: black_slide(c,'EK BAAT SAMAJH AA GAYI.',t,a,60)
    else: vid(c,493490,t,a,3,.22); D(c,'DAAM YAAD HAI.',1160,t,T('याद')-.2,120); D(c,'WAZAN NAHI.',1330,t,T('वज़न')-.2,140,GOLD)
def frame(t):
    s=skia.Surface(W,H); c=s.getCanvas(); pk_kit.TM[0]=t; (fA if REEL=='A' else fB)(c,t); grain(c)
    c.drawPath(rrect(X-120,1500-0,240,56,14),P((10,12,28),.6)); text(c,'OOPS MY BUSINESS',X,1536,'xb',19,YEL,track=1); e=eo(pr(t,L+.05,.3))
    if e>0: c.drawRect(skia.Rect.MakeXYWH(0,0,W,H),P((10,70,200),.95*e)); F_(c,'OOPS',X,860,e,210,WHITE,'c'); F_(c,'MY BUSINESS',X,990,e,90,GOLD,'c'); chip(c,'POORI KAHANI YOUTUBE PAR',X,1140,e,WHITE,INK,42)
    return s.makeImageSnapshot()
m=sys.argv[2]
if m=='nframes': print(int(DUR*30))
elif m=='audio':
    import soundfile as sf
    x,sr=sf.read('work/mix.wav'); z=x[int(A0*sr):int(B0*sr)].copy(); f=int(.03*sr); z[:f]*=np.linspace(0,1,f)[:,None]; z[-f:]*=np.linspace(1,0,f)[:,None]; sf.write(sys.argv[3],np.concatenate([z,np.zeros((int(1.8*sr),2))]),sr)
elif m=='still':
    import cv2; n=20; ims=[cv2.resize(frame(v).toarray()[...,:3],(270,480),interpolation=cv2.INTER_AREA) for v in [0]+[DUR*(i+.6)/n for i in range(n)]]; cv2.imwrite(sys.argv[3],np.vstack([np.hstack(ims[i:i+7]) for i in range(0,21,7)]))
else:
    f0,f1,out=int(sys.argv[3]),int(sys.argv[4]),sys.argv[5]; p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgra','-s','1080x1920','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','medium','-crf','17','-threads','1','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',out],stdin=subprocess.PIPE)
    for f in range(f0,f1): p.stdin.write(frame(f/30).toarray().tobytes())
    p.stdin.close(); p.wait(); print('done',p.returncode)
