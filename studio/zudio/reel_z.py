"""Vertical Zudio reels cut from the same voice. A|B audio out|still out|range f0 f1 out|nframes"""
import sys; import doc_kit as K; K.W,K.H=1080,1920
import pk_kit
from pk_kit import *
import json
from doc_kit import *
from kit3d import *
from kitz import *
import kitz,kit3d
W,H=1080,1920; X=W/2; G=1290; REEL=sys.argv[1]; WORDS=json.load(open('work/align.json'))
SEGS={'A':[(34,49),(332,345),(367,395),(398,414),(417,444)],'B':[(67,95),(96,134),(170,188),(305,312),(593,622)]}[REEL]
TL=[]; o=0
for a,b in SEGS:
    s=max(0,WORDS[a][1]-.06); e=min(WORDS[b][2]+.14,(WORDS[b+1][1]-.02) if b+1<len(WORDS) else 1e9); TL.append((a,b,s,e,o)); o+=e-s+.06
L=o; DUR=L+2.0
def T(i):
    for a,b,s,e,o in TL:
        if a<=i<=b: return WORDS[i][1]-s+o
    raise KeyError(i)
def D(c,s,y,t,a,sz,col=WHITE,x=X,mw=880): F_(c,s,x,y,pr(t,a,.28),sz,col,'c',maxw=mw)
def pick(t,m): q=max(i for i,v in enumerate(m) if t>=v); return q,m[q]
def fA(c,t):
    m=[0,T(332)-.15,T(367)-.15,T(385)-.2,T(398)-.15,T(404)-.2,T(417)-.15,T(428)-.2,T(435)-.2]; q,a=pick(t,m)
    if q==0:
        R(c,'vio',G); n=T(42)-.2; k=T(47)-.2
        def scr(c,x,y):
            c.drawRect(skia.Rect.MakeXYWH(-x,-y,2*x,y*.30),P((200,16,40))); text(c,'ZUDIO',0,-y*.80,'xb',x*.30,WHITE)
            for i in range(4): c.drawPath(rrect(-x*.88+(i%2)*x*.92,-y*.60+(i//2)*y*.62,x*.84,y*.56,14),P((226,228,236)))
            c.drawPath(rrect(-x*.85,y*.70,x*1.7,y*.20,20),P((20,150,90) if t<n else (150,154,164))); text(c,'ORDER' if t<n else 'NOT AVAILABLE',0,y*.83,'xb',x*.19,WHITE)
        phone(c,X,1010,760,scr,-4+3*math.sin(t*1.6)); cross(c,X,1010,190,pr(t,n,.35)); F_(c,'ZUDIO ONLINE',X,410,1,150,WHITE,'c',maxw=880); F_(c,'KYUN NAHI MILTA?',X,560,1,120,GOLD,'c',maxw=880)
        if t>k: stamp(c,'BECHTA HI NAHI',X,1290,pr(t,k,.22),104)
    elif q==1: R(c,'red',G); tee(c,'white',X,880,820,3*math.sin(t*1.6)); u=eio(pr(t,T(336)-.3,.4)); ltag(c,X,lerp(200,900,u),960,t,lab=pr(t,T(340)-.2,.4)); D(c,'PRICE TAG MEIN',430,t,T(336)-.2,124); D(c,'SIRF KAPDE KA PAISA NAHI',1400,t,T(340)-.2,96,GOLD)
    elif q==2:
        R(c,'teal',G); b=a; mm=T(373); e=T(380)-.2; shop(c,250,1240,400,'DUKAAN',1); person(c,880,1230,170,PCOL[1]); u=eio(pr(t,b+.3,1.5)); v=eio(pr(t,mm+.4,1.5)); x=lerp(400,740,u)-360*v; y=1080+5*math.sin(t*24); c.save(); c.translate(x,y); c.scale(-1 if t>mm+.35 else 1,1); soft(c,0,170,170,16,.45); sp(c,'scoot',0,0,430,2*math.sin(t*9)); c.restore()
        for i in range(14):
            z=b+.4+i*.3
            if z<t<z+1.1: r=t-z; coin(c,X+(i*97)%300-150,900+700*r*r-420*r,56,'₹5',1,False,t*9)
        (D(c,'₹300 KI T-SHIRT',430,t,a,124),D(c,'GHAR BHEJO',570,t,T(371)-.2,130,GOLD)) if t<mm-.1 else (D(c,'SIZE GALAT?',430,t,mm-.1,140),D(c,'WAPAS!',580,t,T(378)-.2,150,GOLD)) if t<e else (D(c,'KAMAI GAADI MEIN',430,t,e,120),D(c,'HI KHATAM',580,t,e+.4,150,GOLD))
    elif q==3:
        R(c,'nig',G); k=eo(pr(t,a,.4)); c.save(); c.translate(X,1010+(1-k)*700); c.rotate(2.5+math.sin(t)); p=rrect(-430,-300,860,640,10); shadow(c,p,34,26,.5); c.drawPath(p,P((252,250,244))); text(c,'TRENT LTD',0,-215,'xb',54,INK); text(c,'ANNUAL REPORT',0,-160,'b',30,(110,110,124))
        for i in range(6):
            if i!=2: c.drawPath(rrect(-350,-100+i*70,(700,660,0,680,610,420)[i],20,8),P((206,206,212)))
        h=pr(t,T(390)-.2,.8); c.drawRect(skia.Rect.MakeXYWH(-360,18,720*h,64),P((255,226,40),.9)); text(c,'online: "unattractive economics"',0,64,'b',42,INK,maxw=690); c.restore(); D(c,'COMPANY KHUD LIKHTI HAI',430,t,T(386)-.2,96); D(c,'ONLINE FAYDE KA NAHI',570,t,T(390)-.2,108,GOLD)
    elif q==4: R(c,'grn',G); cuts={'BRAND':-9,'DELIVERY':T(400)-.6,'ADS':T(400)}; ltag(c,X,880,960,t,cuts); scis(c,X-480+960*.475,1130,520,t,T(400)); D(c,'BHAARI MARKETING?',430,t,a,116); D(c,'NAHI.',590,t,T(401)-.1,150,GOLD)
    elif q==5: R(c,'yel',G); x=lerp(300,470,eio(pr(t,a,2.6))); person(c,x,1230+8*abs(math.sin(t*7)),290,PCOL[1]); bag(c,x+290,1330+8*abs(math.sin(t*7)),300); D(c,'DOST KI THAILI',430,t,T(405)-.2,130); D(c,'= FREE AD',600,t,T(413)-.25,170,(200,16,40))
    elif q==6: vid(c,21326,t,a,1,.2); D(c,'"SALE LAGEGI,',470,t,T(424)-.2,136); D(c,'TAB LENGE"',630,t,T(426)-.2,150,GOLD); D(c,'HUM RUKTE HAIN',1390,t,T(421)-.2,100)
    elif q==7: R(c,'org',G); shop(c,X,1290,840,'ZUDIO'); saleboard(c,X,890,600,t-T(433)+.1); D(c,'RUKNE KA MAUKA',420,t,T(429)-.2,120); D(c,'HI NAHI.',1420,t,T(433)-.2,130,GOLD)
    else: R(c,'red',G); tee(c,'white',X,900,760,3*math.sin(t*1.6)); ltag(c,1010,1010,1300,t,{n:-9 for n in('BRAND','DELIVERY','ADS','SALE')}); D(c,'PEHLE DIN SE',430,t,a,130); D(c,'SASTA',610,t,T(439)-.2,190,GOLD); D(c,'TO INTEZAAR KYUN?',1400,t,T(441)-.2,110)
def fB(c,t):
    m=[0,T(74)-.2,T(84)-.2,T(96)-.15,T(123)-.2,T(170)-.15,T(305)-.15,T(593)-.15,T(604)-.2,T(614)-.2]; q,a=pick(t,m)
    if q==0: R(c,'pnk',G); lt(c,X,1010,860,t*9); F_(c,'EK LIPSTICK',X,400,1,160,WHITE,'c',maxw=880); F_(c,'SE BANA ZUDIO',X,555,1,132,GOLD,'c',maxw=880)
    elif q==1: R(c,'teal',G); u=eio(pr(t,a+.4,T(80)-a)); p=skia.Path(); p.moveTo(170,1020); p.quadTo(540,420,890,1020); d=S(WHITE,9,.85); d.setPathEffect(skia.DashPathEffect.Make([26,20],0)); c.drawPath(p,d); x=(1-u)**2*170+2*u*(1-u)*540+u*u*890; y=(1-u)**2*1020+2*u*(1-u)*420+u*u*1020; c.drawCircle(170,1020,20,P(GOLD)); sp(c,'case',x,y,330,6*math.sin(t*5)*(1-u)); D(c,'GENEVA',1290,t,a,100,x=230); D(c,'INDIA',1290,t,T(78)-.2,100,x=850); D(c,'SIMONE',500,t,T(83)-.2,200,GOLD)
    elif q==2: R(c,'org',G); soft(c,X,1240,360,34,.5); sp(c,'case',X,1000,740,2*math.sin(t*2)); D(c,'TATA PARIVAR',410,t,T(85)-.2,140); D(c,'MEIN SHAADI',550,t,T(88)-.2,140,GOLD); D(c,'YAHIN KI HO GAYI',1400,t,T(92)-.2,110)
    elif q==3: R(c,'blu',G); g=eio(pr(t,T(112)-.2,.9)); h=lerp(lerp(330,440,eo(pr(t,T(107)-.2,.4))),560,g); soft(c,X,1300,h*.26,24,.5); sp(c,'lip',X,1300-h*.47,h*420/900,2*math.sin(t*2)*g); D(c,'CHHOTI SI COMPANY',390,t,a+.25,110); D(c,'LAKMÉ',650,t,T(107)-.2,190,GOLD); D(c,'GHAR GHAR MEIN NAAM',1410,t,T(117)-.2,96)
    elif q==4: R(c,'nig',G); z=T(128)-.15; sh=12*math.sin(t*60)*(1-pr(t,z,.4)) if t>z else 0; c.save(); c.translate(sh,0); soft(c,X,1290,190,24,.5); sp(c,'lip',X,900,370); stamp(c,'BECH DI',X,930,pr(t,z,.22),170); D(c,'PHIR TATA NE',400,t,a,120); D(c,'~₹200 CRORE',1420,t,T(131)-.2,150,GOLD); c.restore()
    elif q==5: b=T(188)-.45; R(c,'teal',G); [shop(c,x,1200,420,'',1) for x in(-60,1140)]; shop(c,X,1230,lerp(680,820,eio(pr(t,T(173)-.4,.9))),'WESTSIDE',1,0,pr(t,b,.45),'ENGLISH STORE'); D(c,'DUKAAN KHAREEDI',420,t,T(180)-.2,116); D(c,'BOARD BADLA',570,t,T(183)-.2,140,GOLD); D(c,'COMMERCIAL STREET, BENGALURU',1400,t,T(173)-.2,80)
    elif q==6: R(c,'red',G); b=T(312)-.4; shop(c,X,1240,880,'ZUDIO',1,0,pr(t,b,.45),'WESTSIDE'); D(c,'BOARD PHIR BADLA',430,t,a,120); D(c,'WAHI JAGAH',580,t,T(308)-.2,130,GOLD)
    elif q==7: R(c,'pnk',G); lt(c,X,1010,860,t*9); D(c,'WO LIPSTICK',420,t,T(595)-.2,150); D(c,'YAAD HAI?',580,t,T(596)-.2,150,GOLD)
    elif q==8: R(c,'blu',G); rack(c,X,760,860,4,t,1,fl=1290); D(c,'KAPDON KE SAATH',420,t,a+.1,116); D(c,'EK CHEEZ AUR',570,t,T(609)-.2,130,GOLD)
    else:
        R(c,'red',G); z=T(622)-.55; soft(c,X,1310,460,26,.5); c.drawPath(rrect(60,1240,960,44,14),lin(0,1240,0,1284,(WHITE,(206,208,216))))
        if t<z+.1: lt(c,X,930,640*max(.01,eo(pr(t,a,.3))*(1-pr(t,z-.1,.2))),t*11)
        for i in range(17):
            k=z+abs(i-8)*.045; d=cl((t-k)/.25); row=i%2
            if t>k: sp(c,'lip',X+(i-8)*52,lerp(300,1130-row*40,d*d),150)
        (D(c,'LIPSTICK!',560,t,a,190)) if t<z else (D(c,'17',560,t,z+.2,330,GOLD),D(c,'HAR MINUTE',740,t,z+.35,120))
BT=[0]+[T(i)-.15 for i in ([332,336,367,373,380,385,390,398,404,411,417,424,428,433,435,440] if REEL=='A' else [74,78,84,92,96,107,112,117,123,128,170,177,183,305,309,593,604,609,614,619])]
def frame(t):
    s=skia.Surface(W,H); c=s.getCanvas(); pk_kit.TM[0]=t; b=max(i for i,v in enumerate(BT) if t>=v); u=(t-BT[b])/((BT[b+1] if b+1<len(BT) else DUR)-BT[b]); z=1.0+.075*(u if b%2==0 else 1-u)+.05*(1-eo(pr(t,BT[b],.3)))*(b>0); c.save(); c.translate(X+16*math.sin(t*1.3)*(z-1)*13,880+9*math.sin(t*1.7)); c.scale(z+.012,z+.012); c.rotate(.35*math.sin(t*.9)); c.translate(-X,-880); (fA if REEL=='A' else fB)(c,t); c.restore(); grain(c)
    c.drawPath(rrect(X-120,1480,240,56,14),P((10,12,28),.6)); text(c,'OOPS MY BUSINESS',X,1516,'xb',19,YEL,track=1); e=eo(pr(t,L+.05,.3))
    if e>0:
        c.drawRect(skia.Rect.MakeXYWH(0,0,W,H),P((10,70,200),.96*e)); [tumble(c,(100+i*260)%1080,520+((i*271+t*40)%900),200,i*7+t*12,.75*e) for i in range(6)]
        F_(c,'OOPS',X,860,e,210,WHITE,'c'); F_(c,'MY BUSINESS',X,990,e,90,GOLD,'c'); chip(c,'POORI KAHANI YOUTUBE PAR',X,1140,e,WHITE,INK,42)
    return s.makeImageSnapshot()
m=sys.argv[2]
if m=='nframes': print(int(DUR*30))
elif m=='audio':
    import soundfile as sf,audiokit as A
    v,sr=sf.read('work/vo.wav'); v=v if v.ndim==1 else v[:,0]; A.set_duration(DUR); out=np.zeros(A.N); fx=np.zeros((A.N,2))
    for a,b,s,e,o in TL:
        z=v[int(s*sr):int(e*sr)].copy(); f=int(.02*sr); z[:f]*=np.linspace(0,1,f); z[-f:]*=np.linspace(1,0,f); i=int(o*sr); out[i:i+len(z)]+=z[:max(0,A.N-i)]
    sf.write(f'work/vo_{REEL}.wav',out,sr); P_=lambda i,g=.07:A.place(fx,A.pop(800,400),T(i)-.12,g); B_=lambda i,g=.11:A.place(fx,A.boom(1.0,60,30),T(i)-.12,g); W_=lambda i:A.place(fx,A.whoosh(.32),T(i)-.25,.05); H_2=lambda i,d=0:A.place(fx,A.thump(),T(i)+d,.14)
    if REEL=='A': [W_(i) for i in(332,367,385,398,404,417,428,435)]; [P_(i) for i in(38,336,340,371,378,390,405,413,424,426,439,441)]; A.place(fx,A.buzz(),T(42)-.1,.05); H_2(47,-.1); B_(380); B_(439); H_2(400); A.place(fx,A.whoosh(.12),T(400)-.08,.14); A.place(fx,A.whoosh(.5),T(433)-.1,.09); [A.place(fx,A.ding(),T(367)+.4+i*.3,.012) for i in range(9)]
    else: [W_(i) for i in(74,84,96,123,170,305,593,604,614)]; [P_(i) for i in(78,85,88,92,103,106,117,131,173,180,308,596,606,609)]; B_(83); B_(107); H_2(128,-.1); B_(188); A.place(fx,A.ding(),T(312),.05); B_(312); B_(614); [A.place(fx,A.pop(600+i*25,300),T(622)-.3+abs(i-8)*.045+.01*i,.035) for i in range(17)]; B_(622,.13)
    A.place(fx,A.boom(1.0,60,30),L+.05,.10); r=A.mixdown('work/'+REEL,np.zeros((A.N,2)),fx,f'work/vo_{REEL}.wav',None); os.replace(r,sys.argv[3]); print(L,DUR)
elif m=='still':
    import cv2; n=20; ims=[cv2.resize(frame(v).toarray()[...,:3],(270,480),interpolation=cv2.INTER_AREA) for v in [0]+[DUR*(i+.6)/n for i in range(n)]]; cv2.imwrite(sys.argv[3],np.vstack([np.hstack(ims[i:i+7]) for i in range(0,21,7)]))
else:
    f0,f1,out=int(sys.argv[3]),int(sys.argv[4]),sys.argv[5]; p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgra','-s','1080x1920','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','17','-threads','1','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',out],stdin=subprocess.PIPE)
    for f in range(f0,f1): p.stdin.write(frame(f/30).toarray().tobytes())
    p.stdin.close(); p.wait(); print('done',p.returncode)
