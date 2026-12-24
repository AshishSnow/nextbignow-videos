"""Rs 5 Parle-G, long film 16:9."""
import sys,json,time,unicodedata
from pk_kit import *
import pk_kit
from doc_kit import *
from f251 import cal
from kit3d import *
import kit3d
W,H=1920,1080; P2=os.environ.get('PART')=='2'; BASE=os.path.join(HERE,'p2t' if P2 else '.','work')
WORDS=json.load(open(os.path.join(BASE,'align.json')))
DURATION=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',os.path.join(BASE,'vo.wav')],capture_output=True,text=True).stdout)+1.2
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
def T(c,s,x,y,t,a,sz,col=WHITE,al='l',mw=None):
    if COL is not None: COL.add(round(a,3))
    F_(c,s,x,y,pr(t,a,.28),sz,col,al,maxw=mw or (min(1560,2*min(x,W-x)-90) if al=='c' else W-x-60))
COL=None; _EV={}
if not P2:
    @scene('घर')
    def s_hook(c,t,s):
        b=s.w('पीछे')-.2; R(c,'teal'); chai(c,230,960,240); u=eio(pr(t,s.w('उठाओ')-.3,.5)); sc(c,1400,960,620,'??'); pack(c,1400,565-u*120+6*math.sin(t*2),740,'₹5',-3-u*5)
        F_(c,'PACKET',90,270,1,170); F_(c,'UTHAO.',90,440,1,170); T(c,'WAZAN PADHO.',90,590,t,b,106,GOLD); chip(c,'₹5 KA PARLE-G: BISCUIT KAHAN GAYE?',90,1010,1,RED,WHITE,42,align='l')
    @scene('1994')
    def s_then(c,t,s):
        R(c,'org'); b=s.w('2021')-.2; g1=s.w('सौ')-.2; g2=s.w('पचपन')-.2; c.drawRect(skia.Rect.MakeXYWH(W/2-3,110,6,640),P(WHITE,.6))
        T(c,'1994',500,170,t,s.t0,120,al='c'); pack(c,500,370,760,'₹4',0,eo(pr(t,s.t0+.1,.3)),h=230); T(c,'100 GRAM',500,650,t,g1,120,GOLD,'c')
        T(c,'2021',1420,170,t,b,120,al='c'); k=eio(pr(t,g2-.4,.6)); pack(c,1420,370,lerp(760,430,k),'₹5',0,eo(pr(t,b,.3)),h=230); T(c,'~55 GRAM',1420,650,t,g2,120,GOLD,'c')
        T(c,'?',1420,560,t,s.t0+.5,420,GOLD,'c') if t<b else None
        for i in range(12): bis(c,170+(i%6)*132,800+(i//6)*130,124,0,eo(pr(t,s.t0+.7+i*.16,.3)))
        for i in range(12):
            a=eo(pr(t,b+.2+i*.04,.25)); d=pr(t,g2-.3+(11-i)*.07,.4) if i>6 else 0; bis(c,1090+(i%6)*132,800+(i//6)*130+d*260,124,d*80,a*(1-d))
    @scene('सत्ताईस')
    def s_27(c,t,s):
        R(c,'blu'); pack(c,W/2,900-0,640,'₹5',0,eo(pr(t,s.t0-.1,.3))*(t<s.w('biscuit')-.2),h=190); T(c,'27 SAAL MEIN',W/2,170,t,s.t0,110,al='c'); T(c,'DAAM',480,400,t,s.w('दाम')-.2,110,al='c'); T(c,'+₹1',480,680,t,s.w('एक')-.2,280,GOLD,'c'); b=s.w('biscuit')-.2; T(c,'BISCUIT',1400,400,t,b,110,al='c'); m=s.w('आधे')-.2; k=eio(pr(t,m,.35))
        if t>b: snap(c,1400,640,540,m-.05,t)
        T(c,'AADHE',1400,980,t,m,130,GOLD,'c')
    @scene('company')
    def s_hid(c,t,s):
        R(c,'grn'); b=s.w('वज़न')-.3; pack(c,760,470,1050,'₹5',-4); d=s.w('बस')-.2
        def ins(q): text(q,'NET WEIGHT',0,-60,'b',46,INK); text(q,'55 g',0,70,'xb',130,RED)
        magn(c,1370,480,230,pr(t,b,.4),ins); T(c,'CHHUPAYA NAHI.',W/2,900,t,s.w('छुपाया')-.2,110,al='c') if t<b else (T(c,'PACKET PAR LIKHA HAI.',W/2,900,t,b,110,al='c') if t<d else T(c,'KISI NE PADHA NAHI.',W/2,900,t,d,120,GOLD,'c'))
    @scene('जानिए')
    def s_why(c,t,s):
        R(c,'vio'); b=s.w('पचास')-.2
        if t<b: pack(c,W/2,420,900,'₹5',4*math.sin(t*2)); T(c,'PARLE-G NE AISA KYUN KIYA?',W/2,900,t,s.t0,104,al='c')
        else: coin(c,560,520,260,'50p',pr(t,b,.3),True,0); T(c,'50 PAISE',1330,450,t,b,170,GOLD,'c'); T(c,'KI GALTI',1330,640,t,s.w('ग़लती')-.2,170,al='c')
    @scene('साल')
    def s_1929(c,t,s):
        R(c,'org'); b=s.w('बारह')-.3; factory(c,1330,860,900,'FACTORY',pr(t,s.t0,.4),t); T(c,'1929',90,290,t,s.t0,230,GOLD); T(c,'VILE PARLE',95,430,t,s.w('vile')-.2,110); T(c,'MUMBAI',95,550,t,s.w('mumbai')-.1,90)
        for i in range(12): k=pr(t,b+i*.06,.25); person(c,140+i*150,1040+(1-eo(k))*250,120,PCOL[i%8]) if k>0 else None
        if t>b: chip(c,'SIRF 12 LOG',95,690,pr(t,b,.3),RED,WHITE,70,align='l')
    @scene('पहले')
    def s_name(c,t,s):
        b=s.w('सब')-.2; d=s.w('इलाक़े')-.2
        if t<b:
            R(c,'pnk'); [toffee(c,150+(i*271)%1650,((i*197+t*160)%1000)-40,90,((230,40,60),(255,190,30),(40,160,240),(90,200,90))[i%4],i*37+t*40) for i in range(16)]; T(c,'PEHLE TOFFEE BANTI THI',W/2,560,t,s.w('toffee')-.6,128,al='c')
        else: R(c,'blu'); factory(c,W/2,900,980,'?' if t<s.w('तो')-.1 else 'PARLE',1,t,pr(t,s.w('तो')-.1,.3) if t>s.w('तो')-.1 else 1); (T(c,'NAAM RAKHNA BHOOL GAYE',W/2,150,t,s.w('नाम')-.3,100,al='c') if t<d else T(c,'ILAAKE KA NAAM = FACTORY KA NAAM',W/2,150,t,d,82,GOLD,'c'))
    @scene('उस=')
    def s_rich(c,t,s):
        kit3d.PLAIN[0]=t<s.w('1939')-.2
        a=s.w('1939')-.2
        if t<a: R(c,'nig'); pass
        if t<s.w('महँगा')-.25: vid(c,3361,t,s.t0,1,.1,'b'); T(c,'BISCUIT BAHAR SE AATA THA',W/2,900,t,s.w('बाहर')-.2,104,al='c'); bis(c,lerp(200,1500,pr(t,s.t0,3)),380-120*math.sin(pr(t,s.t0,3)*3.1),260,-10)
        elif t<a: soft(c,W/2,900,420,40); c.drawOval(skia.Rect.MakeXYWH(W/2-400,800,800,130),P((236,240,250))); c.drawOval(skia.Rect.MakeXYWH(W/2-300,822,600,80),P((206,212,228))); [bis(c,W/2-150+i*150,800-(i%2)*30,260,-10+i*10) for i in range(3)];  T(c,'MEHNGA',480,430,t,s.w('महँगा')-.2,130,GOLD,'c'); T(c,'AMEERON KE LIYE',1370,430,t,s.w('अमीर')-.2,96,GOLD,'c')
        else: R(c,'yel'); T(c,'1939',90,280,t,a,230,WHITE); pack(c,1250,470,1020,'',-3,eo(pr(t,a+.4,.35)),name='GLUCO',hue=(214,24,40)); T(c,'SASTA.',200,960,t,s.w('सस्ता')-.2,150,WHITE); T(c,'SABKE LIYE.',900,960,t,s.w('सबके')-.2,150,RED)
    @scene('biscuit',3)
    def s_copy(c,t,s):
        b=s.w('लोग')-.2; d=s.w('दुकानदार')-.3; R(c,'org'); N=('GLUCO','GLUCOSS','GLUKO','GLUCOZ','GLUCON','GLUKOSE'); HU=((214,24,40),(30,90,210),(20,140,80),(150,40,180),(230,110,10),(20,130,160))
        for i in range(6): k=pr(t,s.t0+.1 if i==0 else s.w('copy')-.3+i*.13,.3); pack(c,380+(i%3)*580,230+(i//3)*230,500,'',(-1)**i*2,eo(k),name=N[i],hue=HU[i])
        if t<b: T(c,'COPY SHURU',W/2,960,t,s.w('copy')-.2,170,GOLD,'c')
        else:
            person(c,330,1040,260,PCOL[2]); person(c,1590,1040,260,PCOL[5]); k=eo(pr(t,s.w('glucose')-.3,.3)); q=rrect(480,650,700,150,40)
            if k>0: c.drawPath(q,P(WHITE,k)); text(c,'GLUCOSE BISCUIT DE DO',830,745,'xb',50,INK,a=k)
            if t>d: q=rrect(800,840,640,130,40); c.drawPath(q,P(GOLD)); text(c,'YE LO, KOI BHI.',1120,925,'xb',58,INK)
    @scene('तो',2)
    def s_1982(c,t,s):
        R(c,'red'); b=s.w('बन')-.2; T(c,'1982',W/2,240,t,s.t0-.1,190,GOLD,'c'); pack(c,W/2,540,900,'',2*math.sin(t*2),eo(pr(t,s.t0,.3))*(1-pr(t,s.w('parle')-.4,.2)),name='GLUCO',hue=(214,24,40)); T(c,'PARLE GLUCO',W/2,520,t,s.w('parle')-.3,170,al='c'); strike(c,420,1500,465,pr(t,b,.3),INK,20); T(c,'PARLE-G',W/2,860,t,s.w('parle',2)-.2,290,GOLD,'c')
    @scene('और')
    def s_girl(c,t,s):
        a=s.w('company')-.2; b=s.w('1960')-.2; R(c,'teal'); e=eo(pr(t,s.t0-.1,.3)); q=rrect(650,130,620,640,20); shadow(c,q,30,24,.5); c.drawPath(q,P(WHITE,e))
        if t<b: c.drawCircle(960,390,130,P((190,200,214),e)); c.drawPath(rrect(770,540,380,230,110),P((190,200,214),e)); text(c,'?',960,460,'xb',220,RED,a=e)
        else:
            k=pr(t,b,1.6); p=skia.Path(); p.addCircle(960,390,130); p.moveTo(780,740); p.cubicTo(790,560,1130,560,1140,740); p.addCircle(915,380,10); p.addCircle(1005,380,10); p.moveTo(915,440); p.quadTo(960,480,1005,440); m=skia.PathMeasure(p,False); 
            z=S(INK,9); z.setPathEffect(skia.DashPathEffect.Make([900*k+1,2000],0)); c.drawPath(p,z); c.save(); c.translate(1090-60*math.sin(t*7),560-70*math.cos(t*5)); c.rotate(38); c.drawRect(skia.Rect.MakeXYWH(-14,-230,28,190),P(GOLD)); c.drawPath(skia.Path.Polygon([skia.Point(-14,-40),skia.Point(14,-40),skia.Point(0,0)],True),P((240,206,160))); c.restore()
        n=s.w('nagpur')-.2; m_=s.w('sudha')-.2; T(c,'NAGPUR KI?',340,420,t,n,86,al='c'); T(c,'SUDHA MURTY?',1590,420,t,m_,78,al='c'); cross(c,340,395,150,pr(t,a+.3,.4)); cross(c,1590,395,150,pr(t,a+.5,.4)) if t>a else None
        T(c,'PACKET WALI BACHCHI KAUN HAI?',W/2,940,t,s.t0,88,al='c') if t<a else (T(c,'WO KOI NAHI HAI.',W/2,960,t,a,140,GOLD,'c') if t<b else T(c,'SIRF EK DRAWING.',W/2,960,t,s.w('सिर्फ़')-.2 if t>s.w('सिर्फ़')-.2 else 1e9,150,GOLD,'c'))
    @scene('अब')
    def s_mist(c,t,s): black_slide(c,'AB AATE HAIN US GALTI PAR.',t,s.t0,72)
    @scene('2000')
    def s_50p(c,t,s):
        b=s.w('company')-.2; q=s.w('कितना')-.1; d=s.w('चार')-.2
        if t<b: R(c,'org'); T(c,'2000 KA DASHAK',W/2,520,t,s.t0-.1,140,al='c') if t<s.w('आटा')-.3 else None; sack(c,560,900,560,'AATA',(180,90,20),pr(t,s.w('आटा')-.3,.3)); sack(c,1180,900,560,'CHEENI',(40,110,200),pr(t,s.w('चीनी')-.3,.3)); arrow(c,1600,860,1600,260,pr(t,s.w('महँगे')-.2,.5),GOLD,40); T(c,'MEHNGA',880,190,t,s.w('महँगे')-.2,130,GOLD,'c')
        elif t<q: vid(c,46977,t,b,3,.45); T(c,'"THODA SA',W/2,430,t,s.w('थोड़ा')-.2,150,al='c'); T(c,'DAAM BADHA DETE HAIN"',W/2,620,t,s.w('दाम')-.2,130,GOLD,'c')
        elif t<d: R(c,'vio'); coin(c,560,520,280,'50p',pr(t,q,.3),True); T(c,'SIRF',1330,430,t,s.w('सिर्फ़')-.2,150,al='c'); T(c,'50 PAISE',1330,620,t,s.w('पचास')-.2,180,GOLD,'c')
        else: R(c,'teal'); pack(c,W/2,370,960,'',-2); tagp(c,'₹4.00',560,820,500,pr(t,d,.25)); arrow(c,850,820,1010,820,pr(t,d+.5,.3),WHITE,20); tagp(c,'₹4.50',1360,820,560,pr(t,s.w('साढ़े')-.2,.3),GOLD,-4)
    @scene('एक')
    def s_crash(c,t,s):
        R(c,'red'); b=s.w('चालीस')-.25; l=s.w('लोगों')-.2; sh=14*math.sin(t*55)*(1-pr(t,b,.5)) if t>b else 0; c.save(); c.translate(sh,0); stack(c,1110,930,10,300,1,.22); soft(c,1560,925,180,20); falltower(c,1560,930,10,300,.22,t,b)
        F_(c,'₹4.00',1110,1032,1,84,WHITE,'c'); F_(c,'₹4.50',1560,1032,1,84,GOLD,'c'); chip(c,'BUSINESS CASE STUDY KE MUTABIK',90,110,pr(t,s.t0,.3),WHITE,INK,40,align='l'); T(c,'6 MAHINE',90,360,t,s.w('छह')-.2,130); T(c,'SALE',90,570,t,s.w('sale')-.2,130); T(c,'−40%',90,800,t,b,240,GOLD); c.restore()
        if t>l:
            R(c,'org')
            for i in range(9):
                q=pr(t,l-.35+i*.12,.7); x=200+i*190; y=lerp(-160,300+(i*131)%520,eo(q)); c.save(); c.translate(x,y); c.rotate((i*47)%50-25); z=rrect(-120,-76,240,152,8); shadow(c,z,16,12,.45); c.drawPath(z,P((255,250,236))); c.drawPath(skia.Path.Polygon([skia.Point(-120,-76),skia.Point(0,24),skia.Point(120,-76)],False),S((190,170,140),5)); c.restore()
            T(c,'SHIKAYAT KI CHITTHIYAN',W/2,980,t,s.w('शिकायत')-.2,110,GOLD,'c')
    @scene('पचास')
    def s_fifty(c,t,s): c.drawColor(skia.Color(10,10,16)); coin(c,W/2,430,150,'50p',pr(t,s.t0,.3),True,0); T(c,'50 PAISE KE LIYE.',W/2,820,t,s.t0+.1,130,al='c')
    @scene('company')
    def s_back(c,t,s):
        a=s.w('और')-.2; b=s.w('ग्राहक')-.2
        if t<a: R(c,'blu'); pack(c,W/2,340,900,'',2); tagp(c,'₹4.50',560,800,520,1,WHITE); strike(c,330,800,800,pr(t,s.w('वापस')-.3,.3),RED,24); tagp(c,'₹4.00',1360,800,600,pr(t,s.w('चार')-.2,.3),GOLD,-4)
        elif t<b: black_slide(c,'EK BAAT SAMAJH AA GAYI.',t,a,76)
        else: vid(c,49349,t,b,3,.12,'r'); T(c,'DAAM',1120,330,t,s.w('दाम',2)-.2,130); T(c,'YAAD HAI.',1120,470,t,s.w('याद')-.1,130); T(c,'WAZAN NAHI.',1100,690,t,s.w('वज़न')-.2,92,GOLD)
# ===================================================== PART 2
def vendor(c,cx,base,w,lab):
    z=w*4.6/4.0; hh=z*820/1000; soft(c,cx,base,w*.52,24,.5); put(c,im('shop'),cx,base-hh*.5+w*.09,z,hh); text(c,lab,cx,base-w*.610,'xb',w*.075,YEL,maxw=w*.8)
    for i in range(12): pack(c,cx+w*(-.345+(i%4)*.135),base-w*(.375-(i//4)*.105),w*.125,'₹5',h=w*.05)
@scene('अब')
def s_cost(c,t,s):
    R(c,'teal'); b=s.w('packet')-.25; d=s.w('दाम')-.2; sack(c,330,960,360,'AATA',(180,90,20)); sack(c,680,960,360,'CHEENI',(40,110,200)); arrow(c,930,900,930,560,pr(t,s.w('बढ़')-.2,.5),GOLD,30); T(c,'KHARCHA BADHA',90,190,t,s.t0,100)
    tagp(c,'₹4',1420,300,480,pr(t,d,.3),WHITE,-3); T(c,'DAAM KO HAATH NAHI',1420,500,t,s.w('हाथ')-.2,62,al='c'); k=eio(pr(t,b+.5,.7)); pack(c,1420,730,lerp(820,560,k),'',0,eo(pr(t,b,.3)),h=250); T(c,'PACKET CHHOTA',1420,985,t,s.w('लगाया',2)-.2,74,GOLD,'c')
@scene('सौ')
def s_steps(c,t,s):
    q=[(s.t0-1,100),(s.w('साढ़े')-.1,92.5),(s.w('अट्ठासी')-.1,88),(s.w('कम')-.2,55)]; h=s.w('हर')-.2
    if t<h:
        R(c,'org'); v=100; 
        for i in range(1,4): v=lerp(v,q[i][1],eio(pr(t,q[i][0],.45)))
        sc(c,W/2,990,700,('%.1f'%v).replace('.0','') if t<q[3][0] or v>56 else '~55',''); pack(c,W/2,560,980*v/100,'₹4' if v>86 else '₹5',0,1,h=260)
        for i,(l,x) in enumerate((('100',250),('92.5',250),('88',1670),('KAM...',1670))): T(c,l,x,(430,680)[i%2],t,q[i][0],120,GOLD if i%2 else WHITE,'c')
        T(c,'GRAM GHATTE GAYE',W/2,180,t,s.t0,110,al='c')
    else: vid(c,49350,t,h,3,.12,'l'); T(c,'HAR BAAR',100,360,t,h,130); T(c,'THODA SA.',100,510,t,s.w('थोड़ा')-.2,130,GOLD); T(c,'PATA HI NAHI CHALA.',100,760,t,s.w('पता')-.2,90)
@scene('अब')
def s_kg(c,t,s):
    b=s.w('बस')-.2; R(c,'vio')
    if t<b:
        a1=s.w('चालीस')-.2; a2=s.w('नब्बे')-.2; T(c,'1 KILO KA',90,170,t,s.t0,100); T(c,'ASLI DAAM',90,290,t,s.w('निकालो')-.2,100)
        stack(c,560,930,5,226,eio(pr(t,s.t0-.1,1.6)),.22,2); T(c,'1994',560,1030,t,s.w('1994')-.2,72,al='c'); T(c,'₹40',560,560,t,a1,140,al='c')
        stack(c,1340,930,11,226,eio(pr(t,s.w('2021')-.2,2.2)),.215,2); T(c,'2021',1340,1030,t,s.w('2021')-.2,72,al='c'); T(c,'~₹90',1340,270,t,a2,150,GOLD,'c'); T(c,'2X SE ZYADA',90,410,t,s.w('दोगुने')-.2,92,GOLD) if t>s.w('दोगुने')-.2 else None
    else: pack(c,W/2,430,1000,'₹5',2*math.sin(t*2)); T(c,'PACKET PAR DIKHA NAHI.',W/2,930,t,b,118,GOLD,'c')
@scene('इसका')
def s_shr(c,t,s): R(c,'red'); T(c,'ISKA NAAM HAI',W/2,230,t,s.t0,96,al='c'); T(c,'SHRINKFLATION',W/2,480,t,s.w('shrink')-.2,190,GOLD,'c'); pack(c,460,760,560,'₹5',0,eo(pr(t,s.t0-.1,.3)),h=190); pack(c,1440,760,560,'₹5',0,eo(pr(t,s.t0+.1,.3))*(t<s.w('माल')-.1),h=190); T(c,'DAAM WAHI',460,990,t,s.w('दाम')-.2,96,al='c'); k=eio(pr(t,s.w('माल')-.1,.5)); pack(c,1440,760,lerp(560,300,k),'₹5',0,1.0*(t>=s.w('माल')-.1),h=190); T(c,'MAAL KAM',1440,990,t,s.w('माल')-.2,96,GOLD,'c')
@scene('आप')
def s_six(c,t,s): R(c,'blu'); coin(c,520,470,240,'₹5',pr(t,s.t0,.3)); arrow(c,830,470,1040,470,pr(t,s.w('छह')-.3,.3),WHITE,26); coin(c,1400,470,240,'₹6',pr(t,s.w('छह')-.2,.3),True); T(c,'₹6 KYUN NAHI?',W/2,960,t,s.w('क्यों')-.4,150,GOLD,'c')
@scene('क्योंकि')
def s_coin(c,t,s):
    b=s.w('छह')-.2
    if t<b: R(c,'grn'); g=s.w('दिया')-.1; q=eio(pr(t,g,.6)); coin(c,lerp(480,700,q),lerp(480,700,q)-160*math.sin(q*math.pi),lerp(260,150,q),'₹5',pr(t,s.t0,.3),False,t*3 if t<s.w('जेब')-.2 else 0); pack(c,1380,480,720+60*eo(pr(t,s.w('packet')-.2,.3)),'₹5',0,1); T(c,'EK SIKKA',480,960,t,s.w('सिक्का')-.3,130,GOLD,'c'); T(c,'PACKET LIYA',1380,800,t,s.w('लिया')-.2,100,al='c')
    else: R(c,'red'); coin(c,W/2,420,250,'₹6',1,True); cross(c,W/2,420,220,pr(t,s.w('छुट्टा')-.2,.4),40); T(c,'"CHHUTTA DO"',W/2,940,t,s.w('छुट्टा')-.1,150,GOLD,'c')
@scene('2022')
def s_45(c,t,s):
    R(c,'org'); b=s.w('चालीस')-.2; n=s.w('सिर्फ़')-.2
    for i in range(20): x=250+(i%5)*355; y=270+(i//5)*150; o=pr(t,b+.05*i,.25) if i<9 else 0; pack(c,x,y,310,'',0,eo(pr(t,s.t0+i*.03,.25))*(1 if t<b or i<9 else 1-.72*pr(t,b,.4)),h=105); 
    chip(c,'PARLE KE ADHIKARI, 2022',W/2,95,pr(t,s.w('अधिकारी')-.4,.3),WHITE,INK,46)
    T(c,'40-45% SALE',W/2,640,t,b,210,GOLD,'c'); T(c,'SIRF ₹5 WALE PACKET SE',W/2,980,t,n,104,al='c')
@scene('और')
def s_gst(c,t,s):
    b=s.w('पर')-.2; d=s.w('तो',2)-.2
    if t<b: R(c,'blu'); T(c,'2025: GST KAM',W/2,180,t,s.w('2025')-.2,120,al='c'); pack(c,560,480,760,'',-2); tagp(c,'₹5.00',560,840,460,pr(t,s.w('पाँच')-.2,.3)); arrow(c,850,840,990,840,pr(t,s.w('चार')-.4,.3),WHITE,20); tagp(c,'₹4.45',1350,700,680,pr(t,s.w('चार')-.2,.3),GOLD,-4); T(c,'ACHHA HAI?',1350,980,t,s.w('अच्छा')-.2,90,al='c')
    elif t<d: vid(c,47013,t,b,2,.35); T(c,'55 PAISE',W/2,470,t,s.w('पचपन')-.2,230,GOLD,'c'); T(c,'WAPAS KAISE DOGE?',W/2,690,t,s.w('वापस')-.2,130,al='c')
    else: R(c,'grn'); T(c,'₹5 WAPAS',W/2,210,t,s.w('वापस',2)-.3,170,GOLD,'c'); k=eio(pr(t,s.w('बदले'),.9)); pack(c,W/2,470,lerp(700,860,k),'₹5',0,1,h=250); [bis(c,W/2-440+i*220,760,190,0,eo(pr(t,s.w('बदले')-.1+i*.14,.3))) for i in range(5)]; T(c,'+ BISCUIT ZYADA',W/2,1000,t,s.w('बदले')+.6,120,al='c')
@scene('और',2)
def s_dec(c,t,s):
    b=s.w('चीनी')-.2; R(c,'pnk')
    if t<b: cal(c,W/2,500,560,'DECEMBER 2026','AB',pr(t,s.t0,.3))
    else: sack(c,520,940,640,'CHEENI',(40,110,200),pr(t,b,.3)); arrow(c,960,900,960,300,pr(t,s.w('तीस')-.3,.6),GOLD,44); T(c,'+30%',1430,560,t,s.w('तीस')-.2,280,GOLD,'c'); T(c,'EK SAAL MEIN',1430,730,t,s.w('साल')-.2,96,al='c')
@scene('एक',2)
def s_cut3(c,t,s):
    R(c,'teal'); d=s.w('दाम')-.2; chip(c,'BROKERAGE REPORT · DEC 2026',W/2,80,pr(t,s.t0,.3),WHITE,INK,46)
    for i,(n,tk,cut,l,hue) in enumerate((('PARLE-G','ग्यारह',.11,'−11%',(214,24,40)),('GOOD DAY CASHEW','बारह',.12,'−12%',(30,90,210)),('BOURBON','सत्रह',.17,'−17%',(110,50,30)))):
        y=265+i*245; a=s.t0+.1+i*.2; k=eio(pr(t,s.w(tk)-.2,.5)); e=eo(pr(t,a,.3)); 
        if e>0: c.drawPath(rrect(560-430,y-85,860,170,16),S(WHITE,5,.6*k)); pack(c,560-430*cut*k,y,860*(1-cut*k),'',0,e,h=170,name=n,hue=hue); T(c,l,1400,y+60,t,s.w(tk)-.2,170,GOLD,'c')
    T(c,'DAAM? WAHI ₹10.',W/2,1022,t,d,130,al='c')
@scene('सिर्फ़')
def s_ind(c,t,s):
    b=s.w('maggi')-.2
    if t<b: vid(c,21818,t,s.t0,0,.3); T(c,'SIRF PARLE NAHI',W/2,450,t,s.t0,130,al='c'); T(c,'POORI INDUSTRY',W/2,650,t,s.w('पूरी')-.2,170,GOLD,'c')
    else: R(c,'yel'); k=eio(pr(t,s.w('सत्तर')-.2,.5)); T(c,'MAGGI BHI',W/2,200,t,b,130,al='c'); pack(c,W/2,480,lerp(980,686,k),'',0,1,h=330,name='NOODLES',hue=(200,30,30)); T(c,'100 g',560,940,t,s.w('सौ')-.2,170,al='c'); arrow(c,850,880,1020,880,pr(t,s.w('सत्तर')-.3,.3),WHITE,24); T(c,'70 g',1370,940,t,s.w('सत्तर')-.2,190,RED,'c')
@scene('2020')
def s_lock(c,t,s):
    b=s.w('company')-.2
    if t<b:
        R(c,'nig'); T(c,'2020: LOCKDOWN',W/2,170,t,s.t0,130,al='c'); g=s.t0+.4
        for i in range(21): k=pr(t,g+i*.13,.35); r=i//7; pack(c,220+(i%7)*247,960-r*130-(1-eo(k))*500,235,'₹5',0,eo(k),h=105)
        T(c,'GHAR MEIN KYA BHARA?',W/2,430,t,s.w('क्या')-.3,110,GOLD,'c')
    else:
        R(c,'org'); [stack(c,260+i*280,960,(3,4,4,5,6,13)[i],210,eio(pr(t,b+i*.12,.8 if i<5 else 1.6)),.2) for i in range(6)]; T(c,'80+ SAAL MEIN',90,200,t,s.w('अस्सी')-.2,130); T(c,'SABSE ACHHI SALE',90,370,t,s.w('सबसे')-.2,130,GOLD); chip(c,'COMPANY NE BATAYA',95,480,pr(t,b,.3),WHITE,INK,42,align='l')
@scene('क्योंकि')
def s_trust(c,t,s):
    b=s.w('दो')-.2
    if t<b: R(c,'grn'); chai(c,300,970,330); coin(c,760,560,170,'₹5',pr(t,s.w('पाँच')-.2,.3)); pack(c,1370,570,760,'₹5',-3,eo(pr(t,s.w('कुछ')-.2,.3))); T(c,'JEB TANG HO, TAB BHI',W/2,190,t,s.t0,104,al='c'); T(c,'BHAROSA',1100,960,t,s.w('भरोसा')-.2,200,GOLD,'c')
    else: R(c,'vio'); [pack(c,(150+i*233+t*40)%2100-90,(170,930)[i%2],330,'₹5',(-1)**i*8) for i in range(9)]; T(c,'₹15,000 CRORE+',W/2,570,t,s.w('पंद्रह')-.2,210,GOLD,'c'); chip(c,'PARLE KA KAROBAR, 2024-25',W/2,700,pr(t,b,.3),WHITE,INK,54)
@scene('अगर')
def s_shop(c,t,s):
    b=s.w('size')-.2
    if t<b:
        R(c,'blu'); vendor(c,1390,960,800,'AAPKI DUKAAN'); T(c,'GRAHAK KO',90,340,t,s.w('ग्राहक')-.2,120); T(c,'DAAM YAAD HAI.',90,480,t,s.w('याद',2)-.2,88,GOLD); T(c,'100 BAAR SOCHO.',90,720,t,s.w('सौ')-.2,84)
    else: R(c,'yel'); T(c,'SIZE BADLA?',W/2,210,t,b,140,al='c'); pack(c,W/2,500,900,'₹5',0); chip(c,'NAYA WAZAN: SAAF LIKHO',W/2,720,pr(t,s.w('बदलो')-.1,.3),RED,WHITE,70); T(c,'SAAF-SAAF LIKHO.',W/2,980,t,s.w('साफ़')-.2,130,al='c')
@scene('और')
def s_cust(c,t,s):
    b=s.w('दस')-.2; m=s.w('बीस')-.2; z=s.w('चुपचाप')-.15
    g=s.w('दाम')-.2
    if t<g: vid(c,25438,t,s.t0,0,.25); T(c,'AGAR AAP GRAHAK HO',W/2,590,t,s.t0,140,al='c')
    elif t<b:
        R(c,'teal'); pack(c,720,500,1000,'₹10',-4)
        def ins(q): text(q,'NET WEIGHT',0,-60,'b',46,INK); text(q,'? GRAM',0,60,'xb',104,RED)
        magn(c,1390,480,235,pr(t,s.w('gram')-.3,.35),ins); T(c,'DAAM KE SAATH GRAM BHI PADHO.',W/2,960,t,s.w('दाम')-.2,96,GOLD,'c')
    elif t<z:
        R(c,'vio'); k=eio(pr(t,s.w('तिरासी')-.2,.5)); c.drawPath(rrect(W/2-500,250,1000,300,20),S(WHITE,6,.6*k)); pack(c,W/2-85*k,400,lerp(1000,830,k),'₹10',0,1,h=300); T(c,'100 g',480,760,t,s.w('सौ')-.2,150,al='c'); arrow(c,760,710,960,710,pr(t,s.w('तिरासी')-.3,.3),WHITE,24); T(c,'83 g',1330,760,t,s.w('तिरासी')-.2,170,GOLD,'c'); T(c,'AAP DE RAHE HO +20%',W/2,1000,t,m,140,GOLD,'c')
    else: c.drawColor(skia.Color(10,10,16)); T(c,'CHUP-CHAAP.',W/2,590,t,z,190,al='c')
@scene('अब')
def s_end(c,t,s):
    a=s.w('oops')-.4
    if t<a: R(c,'org'); u=eio(pr(t,s.w('उठाओ')-.3,.5)); sc(c,1400,960,620,'??'); pack(c,1400,565-u*110+6*math.sin(t*2),740,'₹5',-3-u*4); (T(c,'AB PACKET',90,300,t,s.t0,130),T(c,'UTHAO.',90,450,t,s.w('उठाओ')-.3,130)) if t<s.w('कितने')-.2 else None; T(c,'KITNE GRAM',90,300,t,s.w('कितने')-.2,130,GOLD); T(c,'LIKHA HAI?',90,450,t,s.w('लिखा')-.2,130,GOLD); chip(c,'COMMENT KARO',95,640,pr(t,s.w('comment')-.2,.3),RED,WHITE,84,align='l')
    else: endcard(c,t,a,s.w('subscribe')-.3)
# ------------------------------------------------------------ timeline
CUTS=[]; _i=0
for a,n,fn in SCENES:
    idx=find(a,_i,n); CUTS.append([WORDS[idx][1]-.2 if CUTS else 0.0,idx,fn]); _i=idx+1
for j in range(len(CUTS)): CUTS[j].append(CUTS[j+1][0] if j+1<len(CUTS) else DURATION)
CAM={'s_then':lambda s:[(s.t0+.9,.44,.44,1.20),(s.w('2021')-.25,.535,.44,1.14),(s.w('पचपन')+1.0,.5,.5,1.03)],
 's_girl':lambda s:[(s.w('nagpur')-.3,.30,.40,1.42),(s.w('sudha')-.3,.70,.40,1.42),(s.w('company')-.3,.5,.5,1.03)],
 's_kg':lambda s:[(s.w('चालीस')-.4,.30,.66,1.45),(s.w('2021')-.3,.5,.5,1.03)],
 's_cut3':lambda s:[(s.w('ग्यारह')-.8,.45,.41,1.20),(s.w('सत्रह')-.8,.47,.565,1.16),(s.w('दाम')-.25,.5,.5,1.03)],
 's_27':lambda s:[(s.w('दाम')-.25,.45,.45,1.12),(s.w('biscuit')-.25,.56,.45,1.12),(s.w('आधे')+.75,.5,.5,1.03)]}
_CA={}
def camera(j,q,t,u):
    n=CUTS[j][2].__name__; b=lerp(1.022,1.055,eio(u)) if j%2==0 else lerp(1.055,1.022,eio(u)); st=(.5,.5,b)
    if n in CAM:
        if j not in _CA: _CA[j]=CAM[n](q)
        for tk,x,y,z in _CA[j]:
            e=eio(pr(t,tk,.55)); st=tuple(lerp(p,v,e) for p,v in zip(st,(x,y,z)))
    return st
NOWHIP=('s_rich','s_ind','s_cust')
def events(j):
    """dry-run a scene to learn its key-word times"""
    global COL
    if j not in _EV:
        COL=set(); t0,idx,fn,t1=CUTS[j]; q=Sc(idx); q.t0=t0+.05 if j else -1; d=skia.Surface(64,36).getCanvas()
        for i in range(24): pk_kit.TM[0]=t0; fn(d,t0+(t1-t0)*(i+.5)/24,q)
        _EV[j]=sorted(x for x in COL if t0+.35<x<t1); COL=None
    return _EV[j]
def frame(t):
    sf=skia.Surface(W,H); c=sf.getCanvas(); j=max(i for i,q in enumerate(CUTS) if q[0]<=t); t0,idx,fn,t1=CUTS[j]; q=Sc(idx); q.t0=t0+.05
    if j==0: q.t0=-1
    kit3d.EV[:]=events(j); u=cl((t-t0)/max(1,t1-t0)); c.save(); k=cl((t-t0)/.28)
    fx,fy,z=camera(j,q,t,u); z+=.014*kit3d.kick(t)
    if j and k<1: z*=lerp(1.14,1,eo(k))
    m=.5/z; fx=min(1-m,max(m,fx))*W+8*math.sin((t-t0)*.9+j); fy=min(1-m,max(m,fy))*H+5*math.sin((t-t0)*1.2+j*2)
    wx=(1-eo(k))*W*.16 if j%3==1 and k<1 and fn.__name__ not in NOWHIP else 0; wy=(1-eo(k))*H*.14 if j%3==2 and k<1 and fn.__name__ not in NOWHIP else 0
    c.translate(W/2+wx,H/2+wy); c.scale(z,z); c.translate(-fx,-fy)
    pk_kit.TM[0]=t; kit3d.PLAIN[0]=False; fn(c,t,q); kit3d.sweep(c,t,t0,t1); c.restore()
    if j and k<1: c.drawRect(skia.Rect.MakeXYWH(0,0,W,H),P(WHITE,.30*(1-k)))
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
