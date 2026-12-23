"""Prime, long film (16:9). Real footage + owner's photos + drawn explainers, anchored to spoken words."""
import sys, json, time, unicodedata
from prime_kit import *
WORDS=json.load(open(os.path.join(HERE,'work','align.json')))
DURATION=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',os.path.join(HERE,'work','vo.wav')],capture_output=True,text=True).stdout)+1.2
PUNCT='.,।?!"…:;\'’‘“”'
def norm(s): return unicodedata.normalize('NFC',s.strip(PUNCT).lower())
NW=[norm(w[0]) for w in WORDS]
def find(tok,i0=0,n=1):
    ex=tok.endswith('='); tok=norm(tok.rstrip('=')); k=0
    for i in range(i0,len(NW)):
        if (NW[i]==tok if ex else NW[i].startswith(tok)):
            k+=1
            if k==n: return i
    raise KeyError(f'{tok} after {i0}')
class Sc:
    def __init__(s,idx): s.idx=idx; s.t0=WORDS[idx][1]-.15
    def w(s,tok,n=1): return WORDS[find(tok,s.idx,n)][1]
SCENES=[]
def scene(a,n=1):
    def d(f): SCENES.append((a,n,f)); return f
    return d
RED_=(226,28,62); BLU=(24,96,236); PNK=(236,50,140); GRN_=(12,150,92); VIO_=(110,52,214); ORG=(238,112,24); CYA=(8,150,190); NIG=(26,36,104)
# ==================================================== PART 1
@scene('जानिए')
def s_open(c,t,s):
    stage(c,t,RED_); k=pr(t,s.w('धीरे'),2.0)
    for i,(x,h,o) in enumerate(((430,700,3),(1490,700,4),(690,790,1),(1230,790,2),(960,900,0))):
        q=eo(cl(k*2.4-(4-i)*.32)) if k>0 and i<4 else 0; bt(c,o,x,560-q*50+8*math.sin(t*2+i),h,(-1)**i*q*5,1-.92*q)
    text(c,'PRIME KAISE GAYAB HO GAYI?',W/2,1030,'xb',84,WHITE,glow=(120,0,20))
@scene('एक')
def s_line(c,t,s):
    b=s.w('दुकान')-.2; sold=s.w('ख़त्म')-.35
    if t<b: vid(c,21818,t,s.t0,0,.22,'b'); qline(c,t,930,150,pr(t,s.w('line')-1.0,.9)); big(c,'PRIME KA CRAZE',W/2,250,pr(t,s.w('prime')-.1,.35)*(t<s.w('लंबी')-.15),140); big(c,'LAMBI-LAMBI LINE',W/2,250,pr(t,s.w('लंबी')-.15,.35),140,YEL,SAF)
    else:
        stage(c,t,BLU); fr=1-eio(pr(t,b+.7,max(.8,sold-b-.6))); shelf(c,t,W/2,330,1640,2,11,330,fr); m=int(30*(1-fr)); pin(c,'%d MINUTE'%m,W/2,95,1,WHITE,INK,54); big(c,'SOLD OUT',W/2,640,pr(t,sold,.3),260,RED,(60,0,0)) if t>sold else None
@scene('दो')
def s_price(c,t,s):
    a=s.w('uk')-.2; b=s.w('जिन')-.2; d=s.w('दस')-.25
    if t<b:
        stage(c,t,VIO_); bt(c,0,520,560,880,4*math.sin(t),1,WHITE); tag(c,'₹200',1270,330,560,pr(t,s.t0,.3),WHITE,rot=-4)
        if t>a: arrow_line(c,1270,1270.1,470,0,WHITE); pin(c,'UK KI EK DUKAAN',1270,540,pr(t,a,.35),WHITE,INK,48); big(c,'₹10,000',1270,800,pr(t,d,.35),270,YEL,SAF)
    else: vid(c,3361,t,b,1,.05,'b'); [bt(c,i,lerp(-200,2100,((t-b)*.16+i*.2)%1),470-190*math.sin(((t-b)*.16+i*.2)%1*3.14),260,-14) for i in range(5)]; big(c,'BAHAR SE MANGAKAR BECH RAHE THE',W/2,960,pr(t,s.w('बाहर')-.2,.35),88,WHITE)
@scene('ksi')
def s_fame(c,t,s):
    a=s.w('arsenal')-.3; b=s.w('दूसरे')-.3
    if t<a: vid(c,9585,t,s.t0,2,.28); ph(c,'duo',W/2,470,1180,pr(t,s.t0,.4),-2); pin(c,'KSI + LOGAN PAUL',W/2,955,pr(t,s.w('popular')-.3,.35),YEL,INK,64)
    elif t<b:
        vid(c,43481,t,a,3,.42)
        for i,(l,tk) in enumerate((('ARSENAL','arsenal'),('BARCELONA','barcelona'),('BAYERN MUNICH','bayern'),('UFC','ufc'))): big(c,l,W/2,260+i*170,pr(t,s.w(tk)-.12,.3),140,WHITE if i<3 else YEL)
        pin(c,'SAB KE SAATH PRIME',W/2,960,pr(t,s.w('सबके')-.1,.35),YEL,INK,52)
    else: vid(c,45703,t,b,1,.42); v=10000*eio(pr(t,s.w('दस')-.4,1.1)); big(c,f'₹{int(v):,} CR',W/2,560,pr(t,s.w('दस')-.4,.3),270,YEL,SAF); pin(c,'DOOSRE HI SAAL KI SALE',W/2,740,pr(t,b,.4),WHITE,INK,54)
@scene('और',3)
def s_crash(c,t,s):
    a=s.w('तैंतीस')-.2; k=pr(t,a,.35); sh=16*math.sin(t*55)*(1-pr(t,a,.6)) if t>a else 0; c.save(); c.translate(sh,sh*.6); stage(c,t,RED_); group(c,520,560,960)
    text(c,'₹10,000',1400,390,'xb',210,WHITE); strike(c,1010,1790,320,pr(t,a-.35,.3),YEL,18); big(c,'₹33',1400,800,k,400,YEL,SAF); c.restore()
@scene('इतनी')
def s_how(c,t,s): black_slide(c,'ITNI BADI BRAND KE SAATH AISA HUA KAISE?',t,s.t0,58)
@scene('ksi')
def s_who(c,t,s):
    d=s.w('दुश्मन')-.3; vid(c,40967,t,s.t0,1,.35); ph(c,'duo',520,500,700,pr(t,s.t0,.4),-4,(0,0,.5,1)); ph(c,'duo',1400,500,700,pr(t,s.w('logan')-.1,.4),4,(.5,0,1,1)); big(c,'VS',W/2,570,pr(t,d,.3),210,YEL,RED); pin(c,'DONO YOUTUBER',W/2,985,pr(t,s.w('youtuber')-.2,.35),WHITE,INK,54)
@scene('2018')
def s_box(c,t,s):
    a=s.w('2019')-.2; b=s.w('करोड़ों')-.5
    if t<a: vid(c,40957,t,s.t0,0,.12,'b'); big(c,'2018',W/2,900,pr(t,s.t0,.3),170); big(c,'DRAW',W/2,1020,pr(t,s.w('draw')-.1,.3),110,YEL)
    elif t<b: vid(c,40954,t,a,0,.12,'b'); big(c,'2019',W/2,900,pr(t,a,.3),170); big(c,'KSI JEET GAYA',W/2,1020,pr(t,s.w('ksi')-.1,.3),110,YEL)
    else: vid(c,48509,t,b,1,.25); big(c,'KARODON LOGON NE DEKHA',W/2,570,pr(t,b,.35),120,WHITE,BLUE)
@scene('फिर',2)
def s_live(c,t,s):
    a=s.w('drink')-.6
    if t<a:
        vid(c,42123,t,s.t0,2,.25); pin(c,'JANUARY 2022',W/2,130,pr(t,s.t0,.35),WHITE,INK,54); q=.5+.5*math.sin(t*6); k=pr(t,s.w('live')-.3,.35); chip(c,'  LIVE',W/2,300,k,RED,WHITE,84); c.drawCircle(W/2-112,272,15,P(WHITE,q*eo(k))); big(c,'TEESRI FIGHT?',W/2,900,pr(t,s.w('तीसरी')-.2,.35),150,YEL,RED)
    else: stage(c,t,CYA); k=eo(pr(t,a,.5)); [bt(c,i,960+(i-2)*330*k,560+abs(i-2)*30,lerp(300,820-abs(i-2)*70,k),(i-2)*3,1) for i in (0,4,1,3,2)]; big(c,'PRIME',W/2,1045,pr(t,s.w('prime')-.1,.3),130,WHITE,(0,40,80))
@scene('सोचिए')
def s_fans(c,t,s):
    a=s.w('शुरू')-.2
    if t<a:
        stage(c,t,ORG); crowd(c,t,560,1060,pr(t,s.t0+.3,1.2)); ph(c,'duo',W/2,330,820,pr(t,s.t0,.4),-2); big(c,'KARODON FANS',W/2,750,pr(t,s.w('करोड़ों')-.2,.35),120,WHITE,RED); bt(c,0,210,540,560,-10,eo(pr(t,s.w('चीज़')-.4,.4))); bt(c,1,1710,540,560,10,eo(pr(t,s.w('चीज़')-.4,.4)))
    else:
        b=s.w('हर')-.2; vid(c,22998,t,a,0,.35)
        if t<b: big(c,'AD KI ZAROORAT NAHI',W/2,570,pr(t,s.w('ad')-.2,.35),140,WHITE)
        else: big(c,'HAR VIDEO',W/2,480,pr(t,b,.3),190); big(c,'= AD',W/2,720,pr(t,s.w('ad',2)-.15,.3),260,YEL,SAF)
@scene('पहले')
def s_y1(c,t,s): vid(c,45703,t,s.t0,6,.42); v=2000*eio(pr(t,s.w('दो')-.3,.8)); big(c,f'₹{int(v):,} CR',W/2,560,pr(t,s.w('दो')-.3,.3),280,YEL,SAF); pin(c,'PEHLE SAAL KI SALE',W/2,740,pr(t,s.t0,.35),WHITE,INK,56)
@scene('uk')
def s_rules(c,t,s):
    a=s.w('aldi')-.4; r=s.w('एक')-.2
    if t<a:
        vid(c,49350,t,s.t0,0,.08,'l'); pin(c,'ASDA SUPERMARKET',110,170,pr(t,s.w('asda')-.2,.35)*0,WHITE); chip(c,'ASDA',110,180,pr(t,s.w('asda')-.2,.35),WHITE,INK,60,align='l'); big(c,'EK AADMI KO',110,400,pr(t,r,.3),90,al='l'); big(c,'SIRF 3',110,650,pr(t,s.w('तीन')-.2,.3),270,YEL,SAF,'l'); [bt(c,i,170+i*165,870,300,0,eo(pr(t,s.w('तीन')+i*.12,.3))) for i in range(3)]
    else: vid(c,49349,t,a,0,.08,'r'); chip(c,'ALDI',1500,180,pr(t,a+.2,.35),WHITE,INK,60); big(c,'EK FLAVOUR',1450,420,pr(t,s.w('flavour')-.3,.3),92); big(c,'SIRF 1',1450,640,pr(t,s.w('flavour')+.2,.3),200,YEL,SAF); bt(c,1,1450,880,330,0,eo(pr(t,s.w('flavour')+.3,.3)))
@scene('लोग')
def s_30(c,t,s):
    a=s.w('एक')-.2
    if t<a: vid(c,4000,t,s.t0,0,.15,'b'); qline(c,t,920,170,1); big(c,'DUKAAN KHULNE SE PEHLE',W/2,240,pr(t,s.t0+.2,.35),110,WHITE,BLUE)
    else: stage(c,t,GRN_); f=1-eio(pr(t,a+.2,2.4)); shelf(c,t,W/2,330,1640,2,11,330,f); big(c,'30 MINUTE',W/2,640,pr(t,s.w('तीस')-.15,.3),250,YEL,(0,40,20))
def vendor(c,cx,base,w,lab):
    h=w*.72; x=cx-w/2; y=base-h; p=rrect(x,y,w,h,12); shadow(c,p,26,20,.5); c.drawPath(p,P((250,240,224)))
    for i in range(10): c.drawPath(rrect(x-16+i*(w+32)/10,y+h*.2,(w+32)/10+.5,h*.17,10),P(RED if i%2 else WHITE))
    c.drawRect(skia.Rect.MakeXYWH(x,y,w,h*.2),P(INK)); text(c,lab,cx,y+h*.145,'xb',h*.1,YEL,maxw=w*.92); c.drawRect(skia.Rect.MakeXYWH(x+w*.05,y+h*.42,w*.62,h*.5),P((60,90,150))); c.drawRect(skia.Rect.MakeXYWH(x+w*.73,y+h*.42,w*.21,h*.58),P((120,70,40)))
    for i in range(5): bt(c,i,x+w*(.11+i*.125),y+h*.68,h*.42)
@scene('और')
def s_resale(c,t,s):
    a=s.w('दो')-.2; b=s.w('wakefield')-.3; d=s.w('सौ')-.2; e=s.w('यानी')-.1
    if t<b:
        stage(c,t,BLU)
        if t<a: shelf(c,t,W/2,330,1640,2,11,330,.14); big(c,'MAAL KAM',W/2,430,pr(t,s.t0,.25),170); big(c,'DAAM ZYADA',W/2,1035,pr(t,s.w('दाम')-.2,.35),130,YEL,SAF); pass
        else:
            for i,(l,su,tt,hh,col) in enumerate((('£2','DUKAAN MEIN',a,110,WHITE),('£20','ONLINE',s.w('बीस')-.25,620,YEL))):
                k=eio(pr(t,tt,.3)); x=640+i*640; c.drawRect(skia.Rect.MakeXYWH(x-150,930-hh*k,300,hh*k),P(col)); bt(c,i,x,930-hh*k-70-(0 if i else 60),220 if i else 260,0,k); text(c,su,x,1000,'b',40,WHITE,a=k); text(c,l,x,(930-hh/2+30) if i else 895,'xb',120 if i else 80,INK,a=k)
    else:
        stage(c,t,NIG,(140,180,255)); vendor(c,540,960,820,'WAKEFIELD, UK'); bt(c,0,1420,430,560,5*math.sin(t*1.5),eo(pr(t,b+.4,.4)),YEL)
        if t<e: big(c,'£100',1420,930,pr(t,d,.3),260,WHITE)
        else: big(c,'₹10,000',1450,890,pr(t,e,.3),180,YEL,SAF); pin(c,'EK BOTTLE KE',1420,990,pr(t,s.w('एक',3)-.1,.3),WHITE,INK,46)
@scene('बच्चों')
def s_status(c,t,s):
    a=s.w('ख़ाली')-.2
    if t<a:
        stage(c,t,PNK); 
        for i in range(7): person(c,250+i*240,1000,150,PCOL[i%8]); 
        bt(c,2,960,470,620,6*math.sin(t*2),1,YEL); text(c,'DRINK',420,470,'xb',120,WHITE,a=eo(pr(t,s.t0,.3))); strike(c,210,640,430,pr(t,s.w('नहीं')-.1,.3),INK); big(c,'STATUS',1500,470,pr(t,s.w('status')-.15,.3),160,YEL,SAF)
    else:
        stage(c,t,ORG); e=panel(c,460,140,1000,800,pr(t,a,.4),WHITE); c.drawRect(skia.Rect.MakeXYWH(460,140,1000,80),P((60,90,220),e)); text(c,'ONLINE SALE',500,196,'xb',40,WHITE,a=e,align='l'); bt(c,3,710,590,620,0,e*.55); text(c,'KHAALI',1150,430,'xb',90,INK,a=e); text(c,'BOTTLE',1150,530,'xb',90,INK,a=e); chip(c,'FOR SALE',1150,680,pr(t,s.w('online')-.1,.3),RED,WHITE,60)
@scene('2023')
def s_23(c,t,s): vid(c,48509,t,s.t0,4,.25); big(c,'2023',W/2,560,pr(t,s.t0,.35),360,WHITE,PINK); pin(c,'HAR JAGAH PRIME',W/2,760,pr(t,s.w('हर')-.2,.35),YEL,INK,64)
@scene('ufc')
def s_deals(c,t,s):
    a=s.w('football')-.25; b=s.w('america')-.2
    if t<a: vid(c,40967,t,s.t0,5,.25,'l'); big(c,'UFC',120,560,pr(t,s.t0,.3),330,WHITE,RED,'l'); chip(c,'OFFICIAL DRINK',125,720,pr(t,s.w('official')-.1,.3),YEL,INK,60,align='l'); bt(c,0,1560,560,820,4*math.sin(t),1)
    elif t<b:
        vid(c,9585,t,a,6,.42)
        for i,(l,tk,q) in enumerate((('ARSENAL','arsenal',1),('BARCELONA','barcelona',3),('BAYERN MUNICH','bayern',4))): big(c,l,830,330+i*220,pr(t,s.w(tk)-.12,.3),130); bt(c,q,1640,290+i*220,200,0,eo(pr(t,s.w(tk),.3)))
    else: vid(c,43619,t,b,0,.35); (big(c,'AMERICA',W/2,570,pr(t,b,.3),220) if t<s.w('super')-.25 else None); big(c,'SUPER BOWL',W/2,430,pr(t,s.w('super')-.2,.3),190); big(c,'AD',W/2,680,pr(t,s.w('ad')-.15,.3),260,YEL,SAF); pin(c,'KUCH SECOND = KARODON RUPAYE',W/2,850,pr(t,s.w('second')-.3,.35),WHITE,INK,52)
@scene('एक')
def s_bn(c,t,s):
    a=s.w('सोने')-.4
    if t<a: vid(c,34612,t,s.t0,0,.3); big(c,'100 CRORE',W/2,520,pr(t,s.t0,.3),240,YEL,SAF); big(c,'BOTTLE BIK GAYI',W/2,690,pr(t,s.w('bottle')-.1,.3),110)
    else: vid(c,46317,t,a,0,.25); bt(c,'gold',620,550,900,3*math.sin(t*1.2),eo(pr(t,a,.4)),YEL); light_sweep(c,480,100,290,900,t,3); big(c,'SONE KI BOTTLE',1330,430,pr(t,a+.3,.35),96); big(c,'₹4 CRORE',1330,660,pr(t,s.w('चार')-.2,.3),190,YEL,SAF)
@scene('उस=')
def s_race(c,t,s):
    stage(c,t,BLU); k=eio(pr(t,s.w('पीछे')-.6,1.4))
    for i,(l,tk,col) in enumerate((('GATORADE','gatorade',(255,140,30)),('POWERADE','powerade',(90,150,255)),('PRIME','prime',YEL))):
        q=eo(pr(t,s.t0+i*.1-.15,.25)); y=170+i*270; c.drawPath(rrect(120,y,1680,210,20),P(BLACK,.22*q)); x=(900 if i<2 else 560)+(-60*k if i<2 else 990*k); text(c,l,170,y+130,'xb',70,WHITE,a=q*.9,align='l')
        if i==2: bt(c,0,x,y+100,250,12*k,q,YEL)
        else: p=rrect(x-44,y+22,88,170,20); c.drawPath(p,P(col,q)); c.drawPath(rrect(x-26,y+4,52,24,6),P(WHITE,q))
    for q in range(8): c.drawRect(skia.Rect.MakeXYWH(1740+(q%2)*24,170+q*94,24,49),P(WHITE,.8)); c.drawRect(skia.Rect.MakeXYWH(1764-(q%2)*24,170+q*94+49,24,49),P(WHITE,.8))
# ==================================================== PART 2
@scene('लेकिन')
def s_turn(c,t,s): black_slide(c,'YAHIN SE CHEEZEIN BADALNE LAGI.',t,s.t0,64)
@scene('पहली')
def s_w1(c,t,s):
    stage(c,t,GRN_); a=s.w('लोग')-.2; b=s.w('जब')-.2; chip(c,'WAJAH 1',90,95,pr(t,s.t0,.3),YEL,INK,52,align='l')
    if t<a: shelf(c,t,W/2,370,1700,2,12,320,1,.35+.65*pr(t,s.t0,.9)); 
    elif t<b: bt(c,0,960,520,640,0,.25+.2*math.sin(t*3),WHITE); big(c,'MILTI NAHI THI,',W/2,900,pr(t,a+.4,.35),110); big(c,'ISLIYE CHAHIYE THI',W/2,1010,pr(t,s.w('क्योंकि')-.2,.35),74,YEL)
    else:
        shelf(c,t,W/2,370,1700,2,12,320,1); c.drawRect(skia.Rect.MakeXYWH(0,0,W,H),P((0,30,18),.5*pr(t,s.w('line')-.5,.4)))
        for l,tk,y in (('LINE','line',480),('RESALE','resale',800)): k=pr(t,s.w(tk)-.2,.3); big(c,l,W/2,y,k,230); strike(c,W/2-520,W/2+520,y-75,pr(t,s.w(tk)+.25,.3),RED,26)
@scene('दूसरी')
def s_w2(c,t,s):
    a=s.w('bottle')-.2; b=s.w('हर')-.2; d=s.w('drink')-.3
    if t<a: stage(c,t,VIO_); bt(c,1,620,570,820,4*math.sin(t)); big(c,'SIRF EK BAAR',1320,500,pr(t,s.w('एक')-.2,.3),120); big(c,'TRY',1320,730,pr(t,s.w('try')-.1,.3),260,YEL,SAF)
    elif t<b:
        vid(c,4915,t,a,0,.3)
        def scr(c,x,y,w,h): c.drawRect(skia.Rect.MakeXYWH(x,y,w,h),P(PINK)); bt(c,2,x+w/2,y+h*.46,h*.66,-6); c.drawRect(skia.Rect.MakeXYWH(x,y+h*.86,w,h*.14),P(WHITE)); text(c,'POSTED',x+w/2,y+h*.945,'xb',w*.13,INK)
        smartphone(c,W/2,560,900,t,scr,a=eo(pr(t,s.w('photo')-.4,.35))); fl=1-pr(t,s.w('photo'),.3); c.drawRect(skia.Rect.MakeXYWH(0,0,W,H),P(WHITE,.8*fl if t>s.w('photo') else 0))
    elif t<d:
        stage(c,t,NIG,(140,180,255)); head(c,'HAR HAFTE DOBARA KHAREEDA?',pr(t,b,.35),170,70)
        for i in range(4): k=pr(t,b+.3+i*.22,.35); x=330+i*420; e=panel(c,x-165,330,330,470,k,WHITE); text(c,f'HAFTA {i+1}',x,410,'xb',44,INK,a=e); bt(c,1,x,600,290,0,e*(1 if i==0 else .15)); tick(c,x,850,50,i==0,pr(t,b+.7+i*.22,.3))
    else: vid(c,47013,t,d,2,.3); big(c,'ASLI KAMAI',W/2,430,pr(t,s.w('असली')-.2,.3),130); big(c,'BAAR-BAAR',W/2,680,pr(t,s.w('बार-बार')-.2,.3),230,YEL,SAF)
@scene('तीसरी')
def s_w3(c,t,s):
    a=s.w('उस=')-.2; b=s.w('जबकि')-.2; stage(c,t,PNK); chip(c,'WAJAH 3',90,95,pr(t,s.t0,.3)*(t<a),YEL,INK,52,align='l')
    if t<a: ph(c,'can',500,570,760,pr(t,s.t0-.1,.3),-4); big(c,'PRIME ENERGY',1420,430,pr(t,s.w('prime')-.1,.3)*(t<s.w('energy')-.2),94); big(c,'ENERGY DRINK',1420,430,pr(t,s.w('energy')-.2,.3),94); big(c,'CAFFEINE',1420,620,pr(t,s.w('caffeine')-.2,.3),140,YEL,SAF); pin(c,'KAAFI ZYADA',1390,770,pr(t,s.w('काफ़ी')-.1,.3),WHITE,INK,56)
    elif t<b:
        c.drawPath(skia.Path.Polygon([skia.Point(180,430),skia.Point(620,210),skia.Point(1060,430)],True),P((200,60,50))); c.drawRect(skia.Rect.MakeXYWH(220,430,800,480),P((255,236,206))); text(c,'SCHOOL',620,400,'xb',70,WHITE); c.drawRect(skia.Rect.MakeXYWH(550,680,140,230),P((120,70,40)))
        for i in range(6): c.drawRect(skia.Rect.MakeXYWH(270+(i%3)*(270 if i<3 else 560/2),490 if i<3 else 720,130,110),P((90,170,230))) if not(i==4) else None
        bt(c,2,1430,560,720,0,eo(pr(t,a,.4))); k=pr(t,s.w('रोक')-.25,.3)
        if k>0: e=eo(k); c.drawCircle(1430,560,330*lerp(1.4,1,e),S(RED,40,e)); c.drawLine(1200,330,1660,790,S(RED,40,e)); big(c,'KAI SCHOOLS: ROK',W/2,1030,k,90,YEL)
    else: crowd(c,t,480,1060,1); big(c,'SABSE BADE FANS?',W/2,250,pr(t,b,.3),110); big(c,'BACHCHE',W/2,440,pr(t,s.w('बच्चे')-.15,.3),200,YEL,SAF)
@scene('इसका')
def s_drop(c,t,s):
    a=s.w('2024')-.2
    if t<a: black_slide(c,'ASAR TURANT DIKHA.',t,s.t0,80); return
    vid(c,14991,t,a,0,.55); head(c,'UK SALE · JAN-MARCH',pr(t,a,.35),140,60)
    for x,hh,v,l,col,tt in ((640,620,'£26.8M','2023',GRN,a+.2),(1280,620*12.8/26.8,'£12.8M','2024',RED,s.w('आधी')-.3)): e=eio(pr(t,tt,.6)); c.drawRect(skia.Rect.MakeXYWH(x-160,940-hh*e,320,hh*e),P(col)); text(c,v,x,940-hh*e-26,'xb',86,WHITE,a=e); text(c,l,x,1010,'b',46,WHITE,a=e)
    big(c,'AADHI SE KAM',1330,420,pr(t,s.w('आधी')+.1,.3),100,YEL,RED)
@scene('मार्च')
def s_31p(c,t,s):
    a=s.w('इकतीस')-.25; b=s.w('यानी')-.1; vid(c,25438,t,s.t0,0,.4); sh=14*math.sin(t*55)*(1-pr(t,a,.5)) if t>a else 0; c.save(); c.translate(sh,0); bt(c,0,520,560,880,0,1,WHITE); pin(c,'TESCO KA EK STORE · MARCH 2024',1290,150,pr(t,s.w('tesco')-.2,.35),WHITE,INK,40)
    if t<a: tag(c,'£2.50',1290,480,620,pr(t,s.w('नया')-.3,.35),WHITE,rot=-4)
    else: tag(c,'31p',1290,470,720,pr(t,a,.3),YEL,rot=-4,sub='CLEARANCE'); big(c,'₹33',1290,930,pr(t,b,.3),260,WHITE,RED)
    c.restore()
@scene('जिस=')
def s_bin(c,t,s):
    a=s.w('वो')-.2; stage(c,t,RED_)
    if t<a: bt(c,0,W/2,470,760,4*math.sin(t),1,YEL); big(c,'₹10,000',W/2,1000,pr(t,s.w('दस')-.2,.3),190,YEL,SAF)
    else:
        for i in range(12): k=pr(t,a+i*.09,.45); bt(c,i,520+(i%6)*175+(i//6)*60,lerp(-300,560+(i//6)*90,k*k),420,(-1)**i*(14+i*3))
        p=skia.Path.Polygon([skia.Point(330,640),skia.Point(1590,640),skia.Point(1490,1010),skia.Point(430,1010)],True); shadow(c,p,30,20,.5); c.drawPath(p,P((250,204,40))); text(c,'CLEARANCE',W/2,870,'xb',150,RED)
@scene('साल')
def s_71(c,t,s):
    vid(c,46977,t,s.t0,3,.5); k=pr(t,s.t0+.2,max(1,s.w('इकहत्तर')-s.t0-.2)); pts=[(260,330),(620,300),(900,420),(1180,640),(1500,860),(1640,880)]; pa=skia.Path(); pa.moveTo(*pts[0]); L=k*5
    for i in range(5):
        f=cl(L-i)
        if f>0: pa.lineTo(lerp(pts[i][0],pts[i+1][0],f),lerp(pts[i][1],pts[i+1][1],f))
    c.drawPath(pa,S(BLACK,30,.4)); c.drawPath(pa,S(RED,20)); big(c,'−71%',1330,420,pr(t,s.w('इकहत्तर')-.15,.3),260,YEL,RED); pin(c,'UK KI KAMAI, EK SAAL MEIN',560,940,pr(t,s.w('uk')-.2,.35),WHITE,INK,46)
@scene('उधर')
def s_case(c,t,s):
    a=s.w('case')-.3; b=s.w('उसका')-.2; d=s.w('साढ़े')-.6; e=s.w('prime',3)-.2
    if t<a: vid(c,34612,t,s.t0,2,.2,'b'); big(c,'BOTTLE BHARNE WALI COMPANY',W/2,960,pr(t,s.w('bottle')-.1,.35),84)
    elif t<b: vid(c,46820,t,a,4,.15,'b'); big(c,'CASE KAR DIYA',W/2,960,pr(t,a+.1,.3),140,YEL,RED)
    elif t<d:
        stage(c,t,CYA); c.drawPath(rrect(0,760,W,60,0),P((50,56,76))); [c.drawCircle(((i*110+t*(160 if t<s.w('अब') else 0))%2000)-40,790,20,P((130,138,160))) for i in range(19)]; st=t<s.w('अब')
        for i in range(8): bt(c,i,((i*250+(t if st else s.w('अब'))*160)%2000)-40,600,320,0,1 if st else .3)
        big(c,'PRIME KE LIYE ALAG MACHINE' if st else 'AB ORDER HI NAHI',W/2,300,pr(t,(b+.6) if st else s.w('अब')-.1,.3),100,WHITE if st else YEL); 
    elif t<e: vid(c,45703,t,d,3,.45); big(c,'₹550 CRORE',W/2,570,pr(t,d+.3,.3),240,YEL,SAF); pin(c,'MAANGE',W/2,730,pr(t,s.w('माँगे')-.1,.3),WHITE,INK,60)
    else: vid(c,46820,t,e,10,.4); big(c,'PRIME WALE: AAROP NAHI MAANA',W/2,560,pr(t,e+.1,.3),100)
@scene('और',2)
def s_india(c,t,s):
    a=s.w('10')-.2; b=s.w('ksi')-.2; d=s.w('भीड़')-.2; f=s.w('बंद')-.4
    if t<a: stage(c,t,ORG,(255,220,150),False); india_map(c,680,560,27,pr(t,s.t0,.8),t,(72.87,19.07),pr(t,s.w('india')-.2,.4),'MUMBAI',WHITE); big(c,'PRIME',1430,480,pr(t,s.w('prime')-.1,.3),170); big(c,'INDIA AAYI',1430,650,pr(t,s.w('india')-.1,.3),110,YEL,SAF); bt(c,0,1430,870,340,0,eo(pr(t,s.w('india'),.4)))
    elif t<b: vid(c,31086,t,a,0,.35); cal(c,520,540,520,'NOVEMBER 2024','10',pr(t,a,.35)); big(c,'JIO WORLD DRIVE',1330,520,pr(t,s.w('jio')-.15,.3),88); big(c,'MUMBAI',1330,660,pr(t,s.w('mumbai')-.1,.3),120,YEL,SAF)
    elif t<d: vid(c,48509,t,b,2,.35); ph(c,'duo',W/2,450,1000,pr(t,b,.35),-2); pin(c,'KSI + LOGAN',W/2,930,pr(t,b+.2,.3)*(t<s.w('mrbeast')-.15),WHITE,INK,64); pin(c,'+ MRBEAST',W/2,930,pr(t,s.w('mrbeast')-.15,.3),YEL,INK,84)
    else: stage(c,t,VIO_); crowd(c,t,430,1060,1); big(c,'ITNI BHEED',W/2,260,pr(t,d,.3)*(t<f),150); big(c,'EVENT BAND',W/2,280,pr(t,f,.3),190,YEL,RED) if t>f else None
@scene('fans')
def s_399(c,t,s):
    a=s.w('लेकिन')-.2; b=s.w('उसी=')-.2
    if t<a: stage(c,t,PNK); crowd(c,t,520,1060,1); big(c,'PYAAR BAHUT',W/2,320,pr(t,s.w('प्यार')-.2,.3),180); return
    stage(c,t,BLU); bt(c,0,560,450,640,3*math.sin(t),1,WHITE); tag(c,'₹399',560,910,520,pr(t,s.w('तीन')-.2,.35),YEL)
    k=pr(t,b,.4)
    if k>0: e=eo(k); text(c,'VS',W/2,520,'xb',110,YEL,a=e); c.drawPath(rrect(1280,240,190,480,44),grad_paint(1280,0,1470,0,[(255,170,60),(230,110,10)])); c.drawPath(rrect(1330,150,90,100,14),P(WHITE,e)); text(c,'SPORTS',1375,470,'xb',36,WHITE,a=e); text(c,'DRINK',1375,515,'xb',36,WHITE,a=e); tag(c,'~₹50',1375,910,520,pr(t,s.w('पचास')-.2,.35),WHITE)
@scene('youtuber')
def s_who_buys(c,t,s):
    a=s.w('पर')-.2
    if t<a: stage(c,t,VIO_); crowd(c,t,420,1060,1); big(c,'MILNE AAYE: HAZAARON',W/2,250,pr(t,s.w('हज़ारों')-.3,.3),110)
    else: vid(c,49349,t,a,2,.3); big(c,'HAR HAFTE ₹400?',W/2,430,pr(t,s.w('हफ़्ते')-.2,.3),150); big(c,'KITNE KHAREEDENGE?',W/2,680,pr(t,s.w('कितने')-.2,.3),130,YEL,SAF)
@scene('forbes')
def s_forbes(c,t,s):
    stage(c,t,NIG,(140,180,255)); a=s.w('तीन')-.4; b=s.w('छिहत्तर')-.3; chip(c,'FORBES KE MUTABIK',W/2,110,pr(t,s.t0,.35),WHITE,INK,44)
    for x,hh,v,l,col,tt in ((600,660,'$1.2B','2023',GRN,s.t0+.3),(1240,660*.25,'$300M','2025',RED,a)): e=eio(pr(t,tt,.7)); c.drawRect(skia.Rect.MakeXYWH(x-170,930-hh*e,340,hh*e),P(col)); text(c,v,x,930-hh*e-24,'xb',92,WHITE,a=e); text(c,l,x,1010,'b',48,WHITE,a=e)
    big(c,'−76%',1330,480,pr(t,b,.3),260,YEL,RED)
@scene('जुलाई')
def s_aus(c,t,s):
    a=s.w('करोड़ों')-.2; b=s.w('bank')-.2; vid(c,42088,t,s.t0,0,.3 if t<a else .6)
    if t<a: chip(c,'JULY 2026',W/2,170,pr(t,s.t0,.3),WHITE,INK,56); big(c,'AUSTRALIA',W/2,520,pr(t,s.w('australia')-.1,.3),210); big(c,'DIWALIYA HONE KI KAGAAR PAR',W/2,700,pr(t,s.w('दिवालिया')-.2,.3),92,YEL,RED)
    else: big(c,'UDHAAR',500,300,pr(t,a,.3),110); big(c,'KARODON',500,540,pr(t,a+.2,.3),125,RED); coin_stack(c,500,960,int(13*eo(pr(t,a,.8))),110); big(c,'BANK MEIN',1400,300,pr(t,b,.3),110); big(c,'~₹50 LAKH',1400,540,pr(t,s.w('पचास')-.3,.3),125,YEL); coin_stack(c,1400,960,1 if t>b else 0,110)
@scene('और',2)
def s_logan(c,t,s):
    a=s.w('उनके')-.2; vid(c,33805,t,s.t0,2,.35); ph(c,'duo',480,540,700,pr(t,s.t0+.4,.4),-3,(0,0,.52,1)); chip(c,'SEPTEMBER 2026',1370,170,pr(t,s.t0,.3),WHITE,INK,46)
    if t<s.w('जब')-.2: big(c,'LOGAN PAUL',1370,470,pr(t,s.w('logan')-.2,.3),110,maxw=820); big(c,'NE KHUD MAANA',1370,610,pr(t,s.w('माना')-.2,.3),100,YEL,maxw=820)
    elif t<a: big(c,'TOP PE THI,',1370,430,pr(t,s.w('top')-.2,.3),110,maxw=820); big(c,'BECHI NAHI',1370,570,pr(t,s.w('बेचना')-.4,.3),130,WHITE,maxw=820); big(c,'BADI GALTI',1370,800,pr(t,s.w('ग़लती')-.4,.3),125,YEL,RED,maxw=820)
    else: big(c,'$100 MILLION',1370,520,pr(t,s.w('सौ')-.2,.3),140,YEL,SAF,maxw=820); big(c,'KA NUKSAAN',1370,690,pr(t,s.w('नुक़सान')-.2,.3),110,maxw=820)
@scene('prime',2)
def s_today(c,t,s):
    a=s.w('बस')-.2
    if t<a: stage(c,t,GRN_); shelf(c,t,W/2,370,1700,2,12,320,1); c.drawRect(skia.Rect.MakeXYWH(0,0,W,H),P((0,30,18),.42)); big(c,'AAJ BHI MILTI HAI',W/2,570,pr(t,s.w('आज')-.1,.3),150)
    else: vid(c,49350,t,a,5,.25); big(c,'LINE?',W/2,470,pr(t,s.w('line')-.3,.3),200); big(c,'KOI NAHI.',W/2,720,pr(t,s.w('नहीं')-.1,.3),200,YEL,SAF)
@scene('तो')
def s_q(c,t,s): black_slide(c,'PRIME SE KYA SEEKHNA CHAHIYE?',t,s.t0,70)
@scene('famous')
def s_les(c,t,s):
    stage(c,t,VIO_)
    for i,(n,l,l2,tt,col) in enumerate((('1','PEHLI BAAR','FAME BECHTI HAI',s.t0-.1,CYN),('2','DOOSRI BAAR','QUALITY + SAHI DAAM',s.w('दूसरी')-.2,YEL))):
        k=pr(t,tt,.35); x=100+i*880; e=panel(c,x,230,840,640,k,WHITE)
        if k>0: c.drawCircle(x+420,400,100,P(col,e)); text(c,n,x+420,445,'xb',130,INK,a=e); text(c,l,x+420,630,'xb',88,INK,a=e,maxw=780); text(c,l2,x+420,745,'xb',60,(90,60,170),a=eo(pr(t,s.w('पहली') if i==0 else s.w('अच्छी')-.2,.3)),maxw=780)
@scene('hype')
def s_hype(c,t,s):
    stage(c,t,RED_); a=s.w('उसे')-.2; big(c,'HYPE',W/2,330,pr(t,s.t0,.3),200); big(c,'CUSTOMER LAATI HAI',W/2,460,pr(t,s.w('customer')-.2,.3),90); big(c,'PRODUCT',W/2,740,pr(t,a,.3),220,YEL,SAF); big(c,'ROK KAR RAKHTA HAI',W/2,880,pr(t,s.w('रखता')-.7,.3),90)
@scene('आपने')
def s_end(c,t,s):
    a=s.w('oops')-.35
    if t<a: stage(c,t,BLU); group(c,540,560,940); big(c,'AAPNE PRIME',1400,340,pr(t,s.t0,.3),110,maxw=900); big(c,'PI HAI?',1400,510,pr(t,s.w('पी')-.1,.3),170,YEL,SAF); pin(c,'KAISI LAGI? KITNE KI MILI?',1400,680,pr(t,s.w('कैसी')-.1,.3),WHITE,INK,42); pin(c,'COMMENT KARO',1400,830,pr(t,s.w('comment')-.2,.3),RED,WHITE,64)
    else: stage(c,t,RED_); [bt(c,i,240+i*360,560,760,0,.18) for i in range(5)]; big(c,'OOPS',W/2,480,pr(t,a,.35),280,WHITE,YEL); text(c,'MY BUSINESS',W/2,630,'xb',116,YEL,a=eo(pr(t,a+.2,.4)),track=6); chip(c,'SUBSCRIBE',W/2,810,pr(t,s.w('subscribe')-.3,.3),WHITE,RED,72)
# ------------------------------------------------------------ timeline
CUTS=[]; _i=0
for a,n,fn in SCENES:
    idx=find(a,_i,n); CUTS.append([WORDS[idx][1]-.2 if CUTS else 0.0,idx,fn]); _i=idx+1
for j in range(len(CUTS)): CUTS[j].append(CUTS[j+1][0] if j+1<len(CUTS) else DURATION)
def frame(t):
    sf=skia.Surface(W,H); c=sf.getCanvas(); j=max(i for i,q in enumerate(CUTS) if q[0]<=t); t0,idx,fn,t1=CUTS[j]; sc=Sc(idx); sc.t0=t0+.05
    if j==0: sc.t0=-1
    u=cl((t-t0)/max(1,t1-t0)); c.save(); z=1+.04*eio(u); k=cl((t-t0)/.28)
    if j and k<1: z*=lerp(1.12,1,eo(k))                       # quick settle on every cut
    c.translate(W/2,H/2); c.scale(z,z); c.translate(-W/2,-H/2); fn(c,t,sc); c.restore()
    if j and k<1: c.drawRect(skia.Rect.MakeXYWH(0,0,W,H),P(WHITE,.35*(1-k)))
    grain(c); brand(c); return sf.makeImageSnapshot()
def main(a):
    m=a[1]
    if m=='list':
        for t0,i,f,t1 in CUTS: print('%7.2f %7.2f %-10s %s'%(t0,t1,f.__name__,WORDS[i][0]))
    elif m=='nframes': print(int(DURATION*FPS))
    elif m=='still':
        import cv2; ts=[]
        for v in a[3:]:
            if v.startswith('s_'): q=v.split('@'); cu=[x for x in CUTS if x[2].__name__==q[0]][0]; f=float(q[1]) if len(q)>1 else .92; ts.append(lerp(cu[0],cu[3],f))
            else: ts.append(float(v))
        ims=[cv2.resize(frame(v).toarray()[...,:3],(640,360),interpolation=cv2.INTER_AREA) for v in ts]
        while len(ims)%3: ims.append(ims[0]*0)
        cv2.imwrite(a[2],np.vstack([np.hstack(ims[i:i+3]) for i in range(0,len(ims),3)]))
    else:
        f0,f1,out=int(a[2]),int(a[3]),a[4]; p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgra','-s','%dx%d'%(W,H),'-r',str(FPS),'-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','17','-threads','1','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',out+'.tmp.mp4'],stdin=subprocess.PIPE); st=time.time()
        for f in range(f0,f1):
            p.stdin.write(frame(f/FPS).toarray().tobytes())
            if (f-f0)%300==0: print(f-f0,f1-f0,int(time.time()-st),flush=True)
        p.stdin.close(); p.wait()
        if p.returncode==0: os.replace(out+'.tmp.mp4',out)
        print('done',p.returncode,flush=True)
if __name__=='__main__': main(sys.argv)
