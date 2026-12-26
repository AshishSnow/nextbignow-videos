"""Zudio, long film 16:9."""
import sys,json,time,unicodedata
from pk_kit import *
import pk_kit
from doc_kit import *
from f251 import cal
from kit3d import *
import kit3d
from kitz import *
W,H=1920,1080; P2=os.environ.get('PART')=='2'; BASE=os.path.join(HERE,'p2t' if P2 else '.','work')
WORDS=json.load(open(os.path.join(BASE,'align.json')))
DURATION=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',os.path.join(BASE,'vo.wav')],capture_output=True,text=True).stdout)+3.4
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

VL=lambda c,t,a,ss=0,id=0,dark=.18,side='l',**k: vid(c,id,t,a,ss,dark,side,**k)
@scene('जब')
def s_hook(c,t,s):
    R(c,'red'); sp(c,'count',1330,905,1080); b=[s.w('zudio')-.1,s.w('पाँच')-.1,s.w('t-shirt')-.1,s.w('बेच')+.1,s.w('होगा')-.1]
    for i,q in enumerate(b):
        u=t-q; x=1020+i*155; d=cl(u/.32)
        if u<0: tt(c,i,1000+i*165+20*math.sin(t*2+i),250+36*math.sin(t*2.3+i*1.7),330,t*13+i*5)
        elif d<1: tt(c,i,x,lerp(250,720,d*d),330,t*30+i*5)
        else: tee(c,TCOL[i%3],x,690-14*math.sin(cl((u-.32)/.25)*math.pi),320,(-6,4,-3,5,-4)[i])
    F_(c,'YE LINE',90,240,1,150); F_(c,'KHATAM HONE TAK',90,375,1,104,maxw=760); n=sum(t>=q+.3 for q in b)
    if n: F_(c,str(n),90,725,1,330,GOLD); F_(c,'T-SHIRT BIK GAYI',90,850,1,96)
    chip(c,'ZUDIO ITNA SASTA KAISE?',90,955,1,WHITE,(200,16,40),44,align='l')
@scene('एक',2)
def s_min(c,t,s):
    R(c,'blu'); a=s.t0; q=s.w('नब्बे')-.2
    for i in range(90):
        d=pr(t,a+(i%15)*.045+(i//15)*.05,.3)
        if d>0: tee(c,(i*7+i//15)%6,120+(i%15)*120,120+(i//15)*150+8*math.sin(t*2+i),150,3*math.sin(t+i),1,d)
    c.drawRect(skia.Rect.MakeXYWH(0,0,W,H),P((4,20,90),.42*eo(pr(t,q-.3,.3)))); T(c,'90',W/2,640,t,q,470,GOLD,'c'); T(c,'T-SHIRT. HAR MINUTE.',W/2,830,t,q+.3,120,WHITE,'c')
@scene('ये')
def s_then(c,t,s):
    R(c,'teal'); a=s.w('तब')-.2; b=s.w('आधी')-.3; T(c,'AUR YE PURANI SPEED HAI',W/2,190,t,s.t0,110,WHITE,'c')
    for i in range(10):
        x=250+(i%5)*355; y=590 if i<5 else 930; k=pr(t,a+i*.07,.3) if i<5 else pr(t,b+(i-5)*.1,.3); shop(c,x,y,300,'ZUDIO',k)
    T(c,'TAB',90,330,t,a+.2,80,GOLD); T(c,'AAJ: KAREEB DOUBLE',90,690,t,b,80,GOLD)
@scene('लेकिन')
def s_soch(c,t,s): VL(c,t,s.t0,1,42136); T(c,'EK BAAT SOCHO',90,470,t,s.w('एक')-.2,150)
@scene('तुमने')
def s_online(c,t,s):
    R(c,'vio'); q=s.w('नहीं')-.2; z=s.w('बेचता')-.25
    def scr(c,x,y):
        c.drawRect(skia.Rect.MakeXYWH(-x,-y,2*x,y*.30),P((200,16,40))); text(c,'ZUDIO',0,-y*.80,'xb',x*.30,WHITE)
        for i in range(4): c.drawPath(rrect(-x*.88+(i%2)*x*.92,-y*.60+(i//2)*y*.62,x*.84,y*.56,14),P((226,228,236)))
        c.drawPath(rrect(-x*.85,y*.70,x*1.7,y*.20,20),P((20,150,90) if t<q else (150,154,164))); text(c,'ORDER' if t<q else 'NOT AVAILABLE',0,y*.83,'xb',x*.19,WHITE)
    phone(c,1420,560,980,scr,-6+2*math.sin(t*1.5)); T(c,'ZUDIO KA',90,300,t,s.t0,130); T(c,'ONLINE ORDER?',90,450,t,s.w('online')-.2,130,GOLD); cross(c,1420,520,190,pr(t,q,.4)); T(c,'NAHI.',90,680,t,q,190); T(c,'BECHTA HI NAHI.',90,860,t,z,130,GOLD)
@scene('sale')
def s_sale(c,t,s):
    R(c,'org'); q=s.w('दूर')-.15; shop(c,1300,990,1050,'ZUDIO'); saleboard(c,1300,650,720,t-q); T(c,'SALE SE',90,430,t,s.t0+.1,170); T(c,'BHI DOOR',90,620,t,q,170,GOLD)
@scene('तो')
def s_kaise(c,t,s):
    R(c,'red'); tee(c,'white',1420,520,900,3*math.sin(t*1.6)); u=eio(pr(t,s.w('सस्ते')-.4,.5)); ltag(c,1420,lerp(-200,640,u),620,t,lab=0,rot=-14); T(c,'ITNA SASTA',90,380,t,s.w('सस्ते')-.2,170); T(c,'BECHKAR',90,560,t,s.w('बेचकर')-.2,150); T(c,'KAMATA KAISE?',90,740,t,s.w('कमाता')-.2,140,GOLD)
@scene('कहानी')
def s_lip(c,t,s):
    R(c,'pnk'); q=s.w('lipstick')-.25; e=eo(pr(t,s.t0-.1,.5)); lt(c,1390,560+(1-e)*900,1000,t*9); T(c,'KAHANI SHURU',90,430,t,s.t0,140); T(c,'EK LIPSTICK SE',90,600,t,q,150,GOLD)
@scene('geneva')
def s_gen(c,t,s):
    R(c,'teal'); a=s.t0; b=s.w('india')-.3; u=eio(pr(t,a+.4,s.w('आई')-a)); p=skia.Path(); p.moveTo(300,520); p.quadTo(960,60,1620,520); d=S(WHITE,9,.85); d.setPathEffect(skia.DashPathEffect.Make([26,20],0)); c.drawPath(p,d); x=(1-u)**2*300+2*u*(1-u)*960+u*u*1620; y=(1-u)**2*520+2*u*(1-u)*60+u*u*520
    c.drawCircle(300,520,22,P(GOLD)); c.drawCircle(1620,520,22,P(GOLD)); T(c,'GENEVA',330,860,t,a,130,WHITE,'c'); T(c,'INDIA',1600,860,t,b,130,WHITE,'c'); sp(c,'case',x,y+10,430,6*math.sin(t*5)*(1-u)); T(c,'SIMONE',W/2,980,t,s.w('simone')-.2,190,GOLD,'c')
@scene('यहाँ')
def s_tata(c,t,s):
    R(c,'org'); soft(c,1390,900,420,40,.5); sp(c,'case',1390,650,900,2*math.sin(t*2)); T(c,'TATA PARIVAR',90,360,t,s.w('tata')-.2,150); T(c,'MEIN SHAADI',90,520,t,s.w('शादी')-.2,150); T(c,'YAHIN KI HO GAYI',90,720,t,s.w('यहीं')-.2,120,GOLD)
@scene('उसके')
def s_lak(c,t,s):
    R(c,'pnk'); a=s.w('छोटी')-.3; g=eio(pr(t,s.w('इतना')-.2,.9)); h=lerp(lerp(400,560,eo(pr(t,s.w('lakmé')-.2,.4))),1020,g); soft(c,1400,1000,h*.22,26,.5); sp(c,'lip',1400,1000-h*.47,h*420/900,2*math.sin(t*2)*g); 
    for i in range(6): person(c,1010+i*155+(90 if i>2 else 0),1010,96,PCOL[i%4]) if t>s.w('घर')-.3+i*.08 and 0 else None
    T(c,'CHHOTI SI',90,240,t,s.t0+.25,120); T(c,'MAKEUP COMPANY',90,365,t,s.w('makeup')-.2,104); T(c,'LAKMÉ',90,665,t,s.w('lakmé')-.2,230,GOLD); T(c,'GHAR GHAR MEIN NAAM',90,850,t,s.w('घर')-.2,96)
@scene('लेकिन')
def s_sold(c,t,s):
    R(c,'nig'); q=s.w('बेच')-.15; sh=12*math.sin(t*60)*(1-pr(t,q,.4)) if t>q else 0; c.save(); c.translate(sh,0); soft(c,1400,1000,230,26,.5); sp(c,'lip',1400,525,476); stamp(c,'BECH DI',1400,560,pr(t,q,.22),170); T(c,'LAKMÉ',90,330,t,s.t0,190); T(c,'~₹200',90,640,t,s.w('दो')-.2,300,GOLD); T(c,'CRORE',90,820,t,s.w('करोड़')-.2,170); c.restore()
@scene('ये')
def s_rem(c,t,s):
    c.drawColor(skia.Color(12,8,22)); lt(c,W/2,430,640,t*8); T(c,'YE LIPSTICK YAAD RAKHNA.',W/2,900,t,s.w('याद')-.25,130,WHITE,'c')
@scene('अब')
def s_money(c,t,s):
    R(c,'grn')
    for i in range(26):
        d=t-(s.t0+i*.05); x=1050+(i*137)%760; y=lerp(-150,940-(i//7)*95-(i*31)%40,cl(d/.55)**2) if d>0 else -300; coin(c,x,y,84,'₹5',1,False,(t*5+i) if d<.55 else .0)
    T(c,'PAISA THA.',90,420,t,s.w('पैसा')-.2,190); T(c,'DHANDHA NAHI.',90,620,t,s.w('धंधा')-.2,150,GOLD)
@scene('दुकानदारी')
def s_idea(c,t,s): VL(c,t,s.t0,1,23249); T(c,'DUKAAN KA IDEA',90,430,t,s.t0,130); T(c,'SIMONE KA THA',90,590,t,s.w('simone')-.25,140,GOLD)
@scene('उस')
def s_us(c,t,s):
    R(c,'yel'); T(c,'INDIA MEIN KAPDON KI',W/2,260,t,s.w('india')-.2,120,WHITE,'c'); T(c,'BADI CHAIN?',W/2,430,t,s.w('बड़ी')-.2,170,WHITE,'c')
    for i in range(7): shop(c,170+i*265,900,235,('DARZI','KAPDE','CLOTH','TAILOR','SAREE','SUITING','DHOTI')[i],pr(t,s.t0+i*.08,.3))
    stamp(c,'NAHI THI',W/2,690,pr(t,s.w('ही')-.3,.25),170)
@scene('तो')
def s_street(c,t,s):
    q=s.w('westside')-.45; R(c,'teal'); d=eio(pr(t,s.w('commercial')-.6,.9)); 
    for i,x in ((0,-90),(1,2010)): shop(c,x,1000,620,('CAFE','BOOKS')[i],1)
    shop(c,W/2,1000,lerp(620,980,d),'WESTSIDE',1,0,pr(t,q,.45),'ENGLISH STORE'); T(c,'COMMERCIAL STREET, BENGALURU',W/2,150,t,s.w('commercial')-.2,96,GOLD,'c')
@scene('उनके')
def s_noel(c,t,s):
    R(c,'blu'); a=s.w('किसी')-.2; b=s.w('सिर्फ़')-.2; lab=['BRAND A','BRAND B','BRAND C','BRAND D'] if t<b else ['APNA']; rack(c,W/2,420,1500,6,t,pr(t,s.t0,.7),labels=lab,lk=pr(t,b if t>=b else s.t0+.9,.3)); T(c,'NOEL TATA KA AJEEB FAISLA',W/2,190,t,s.w('noel')-.2,110,WHITE,'c'); 
    if t<b: cross(c,W/2,660,170,pr(t,s.w('नहीं')-.2,.3),44)
    T(c,'SIRF APNE KAPDE',W/2,1010,t,b,130,GOLD,'c')
@scene('सवाल')
def s_cut(c,t,s):
    R(c,'org'); [person(c,1080+i*300,920,(250,300,250)[i],PCOL[i]) for i in range(3)]; tee(c,'white',330,740,560,-4+2*math.sin(t*2)); bubble(c,'KAPDE KE CUT-PIECE','BECHOGE KYA?',1330,250,1050,pr(t,s.w('कपड़े')-.25,.3))
@scene('westside')
def s_big(c,t,s):
    q=s.w('छोटे')-.2
    if t<q: VL(c,t,s.t0,0,6302,dark=.12); T(c,'WESTSIDE CHAL GAYA',90,430,t,s.t0,130); T(c,'BADE SHEHRON MEIN',90,590,t,s.w('बड़े')-.2,120,GOLD)
    else: R(c,'nig'); shop(c,1330,960,800,'WESTSIDE'); stamp(c,'MEHNGA',1330,790,pr(t,s.w('महंगे')-.2,.22),190); T(c,'CHHOTE SHEHAR',90,430,t,q,140); T(c,'KE LIYE?',90,590,t,q+.4,140,GOLD)
@scene('तो')
def s_fy(c,t,s):
    R(c,'vio'); q=s.w('fashion')-.35; shop(c,1300,980,1020,'FASHION YATRA',pr(t,s.t0,.4),0,pr(t,q,.4),'?'); T(c,'EK SASTI',90,330,t,s.w('सस्ती')-.2,150); T(c,'DUKAAN',90,490,t,s.w('दुकान')-.2,150,GOLD); T(c,'NAAM SUNA?',90,760,t,s.w('तुमने')-.2,110); T(c,'KISI NE NAHI.',90,900,t,s.w('किसी')-.2,110,GOLD)
@scene('पाँच')
def s_five(c,t,s):
    R(c,'org' if t<s.w('घाटा')-.2 else 'red'); b=s.w('पाँचों')-.45; sh=0
    for i in range(5):
        q=b+i*.17; sh+=9*math.sin(t*70)*(1-pr(t,q+.12,.18)) if t>q+.12 else 0
    c.save(); c.translate(0,sh)
    for i in range(5): shop(c,210+i*375,860,345,'FASHION YATRA',pr(t,s.t0+i*.12,.28),pr(t,b+i*.17,.14))
    T(c,'5 DUKAANEIN KHULI',W/2,280,t,s.t0,140,WHITE,'c') if t<b else None; T(c,'PAANCHON BAND.',W/2,300,t,b,190,GOLD,'c'); T(c,'GHAATA',W/2,1010,t,s.w('घाटा')-.2,120,WHITE,'c'); c.restore()
@scene('tata')
def s_fail(c,t,s): black_slide(c,'TATA BHI SASTE KAPDE NAHI BECH PAAYI.',t,s.t0,64)
@scene('दूसरी')
def s_star(c,t,s):
    R(c,'grn'); a=s.w('कपड़ों')-.2; sp(c,'shelf',560,650,840); soft(c,560,1000,430,26,.5); rack(c,1430,520,560,4,t,pr(t,a,.7)); c.drawPath(rrect(150,60,820,130,16),P((200,16,40),eo(pr(t,s.w('star')-.2,.3)))); T(c,'STAR BAZAAR',560,160,t,s.w('star')-.2,96,WHITE,'c'); T(c,'RASHAN',1430,240,t,s.w('राशन')-.2,130,WHITE,'c'); T(c,'+ KAPDE KA COUNTER',1430,400,t,a,96,GOLD,'c')
@scene('पता')
def s_where(c,t,s):
    q=s.w('zudio')-.4; R(c,'teal' if t<q else 'red'); d=eio(pr(t,s.w('commercial')-.6,.9)); w=s.w('westside')-.3
    for i,x in ((0,-90),(1,2010)): shop(c,x,1000,620,('CAFE','BOOKS')[i],1)
    if t<w: shop(c,W/2,1000,lerp(620,980,d),'?',1)
    else: shop(c,W/2,1000,980,'ZUDIO',1,0,pr(t,q,.5),'WESTSIDE',fg=INK)
    T(c,'PATA HAI KAHAN?',W/2,170,t,s.t0,130,WHITE,'c') if t<s.w('bengaluru')-.2 else (T(c,'WAHI COMMERCIAL STREET',W/2,150,t,s.w('bengaluru')-.2,110,GOLD,'c') if t<w else T(c,'WAHI JAGAH!',W/2,215,t,w,150,GOLD,'c'))
@scene('इस',2)
def s_khel(c,t,s):
    R(c,'blu'); tee(c,'white',1400,540,900,3*math.sin(t*1.5)); T(c,'KHEL KAPDE KA',90,330,t,s.w('कपड़े')-.25,140); T(c,'NAHI THA.',90,480,t,s.w('नहीं')-.2,140); T(c,'KHARCHE KA THA.',90,700,t,s.w('ख़र्चे')-.2,130,GOLD); u=eio(pr(t,s.w('ऊपर')-.4,.6)); ltag(c,1400,lerp(-240,600,u),760,t,lab=0,rot=-10)
@scene('किसी')
def s_tag(c,t,s):
    R(c,'vio'); u=eo(pr(t,s.w('price')-.5,.5)); ltag(c,W/2,lerp(-300,560,u),1700,t,lab=pr(t,s.w('सिर्फ़')-.3,.5)); T(c,'PRICE TAG MEIN',W/2,200,t,s.w('price')-.2,130,WHITE,'c'); T(c,'SIRF KAPDE KA PAISA NAHI',W/2,930,t,s.w('सिर्फ़')-.2,130,GOLD,'c')
@scene('पहला')
def s_brand(c,t,s):
    b=s.w('zudio')-.2
    if t<b: R(c,'red'); cutscene(c,t,'BRAND',s.w('हिस्सा'),[]); T(c,'1. BRAND KA HISSA',620,960,t,s.w('brand')-.2,130,GOLD,'c')
    else: VL(c,t,b,0,34707,dark=.12); T(c,'HAR CHEEZ',90,420,t,s.w('हर')-.2,150); T(c,'ZUDIO KI APNI',90,590,t,s.w('अपनी')-.2,140,GOLD); T(c,'BEECH MEIN KOI NAHI',90,760,t,s.w('बीच')-.2,96)
@scene('दूसरा')
def s_deliv(c,t,s):
    b=s.w('तीन')-.25; m=s.w('फिर')-.1; e=s.w('कमाई')-.2
    if t<b: R(c,'org'); cutscene(c,t,'DELIVERY',s.w('delivery')+.35,['BRAND']); T(c,'2. DELIVERY',620,960,t,s.w('delivery')-.2,140,GOLD,'c'); return
    R(c,'teal'); shop(c,190,900,480,'DUKAAN',1); [person(c,1700,880,170,PCOL[1])]; u=eio(pr(t,b+.1,1.5)); v=eio(pr(t,m+.5,1.6)); x=lerp(480,1430,u)-950*v; y=700+5*math.sin(t*24); c.save(); c.translate(x,y); c.scale(-1 if t>m+.45 else 1,1); soft(c,0,185,190,18,.45); sp(c,'scoot',0,0,480,2*math.sin(t*9)); c.restore()
    for i in range(12):
        q=b+.4+i*.28
        if q<t<q+1.1: r=t-q; xx=lerp(480,1430,eio(pr(q,b+.1,1.5)))-950*eio(pr(q,m+.5,1.6)); coin(c,xx,650+900*r*r-260*r,46,'₹5',1,False,t*9)
    T(c,'₹300 KI T-SHIRT',W/2,170,t,s.w('सौ')-.2,120,WHITE,'c') if t<m else (T(c,'SIZE GALAT? WAPAS!',W/2,170,t,m,130,WHITE,'c') if t<e else T(c,'KAMAI GAADI MEIN KHATAM',W/2,170,t,e,120,GOLD,'c'))
@scene('इसलिए')
def s_doc(c,t,s):
    R(c,'nig'); k=eo(pr(t,s.t0,.4)); c.save(); c.translate(1330,560+(1-k)*700); c.rotate(3+math.sin(t)); p=rrect(-430,-460,860,920,10); shadow(c,p,34,26,.5); c.drawPath(p,P((252,250,244))); text(c,'TRENT LTD',0,-370,'xb',54,INK); text(c,'ANNUAL REPORT',0,-315,'b',30,(110,110,124))
    for i in range(9): 
        if i not in(3,4): c.drawPath(rrect(-350,-240+i*70,(700,660,690,0,0,680,610,700,420)[i],20,8),P((206,206,212)))
    h=pr(t,s.w('online')-.2,.8); c.drawRect(skia.Rect.MakeXYWH(-360,-52,720*h,64),P((255,226,40),.9)); text(c,'online: "unattractive economics"',0,-6,'b',42,INK,maxw=690); c.restore(); T(c,'COMPANY KHUD',90,360,t,s.w('company')-.2,130); T(c,'LIKHTI HAI:',90,510,t,s.w('लिखती')-.2,130); T(c,'ONLINE FAYDE',90,720,t,s.w('online')-.2,120,GOLD); T(c,'KA NAHI',90,860,t,s.w('फ़ायदे')-.1,120,GOLD)
@scene('तीसरा')
def s_ads(c,t,s):
    b=s.w('zudio')-.1; d=s.w('तुम्हारा')-.2
    if t<d: R(c,'grn'); cutscene(c,t,'ADS',s.w('ads')+.3,['BRAND','DELIVERY']); T(c,'3. ADS',620,960,t,s.w('ads')-.2,150,GOLD,'c') if t<b else T(c,'BHAARI MARKETING? NAHI.',W/2,960,t,s.w('भारी')-.2,120,WHITE,'c')
    else:
        R(c,'yel'); x=lerp(900,1380,eio(pr(t,d,2.6))); person(c,x,900+8*abs(math.sin(t*7)),330,PCOL[1]); bag(c,x+290,1010+8*abs(math.sin(t*7)),300); T(c,'DOST KI THAILI',90,400,t,s.w('दोस्त')-.2,130); T(c,'= FREE AD',90,570,t,s.w('ad')-.2,170,(200,16,40))
@scene('चौथा')
def s_s4(c,t,s):
    b=s.w('ज़्यादातर')-.2; d=s.w('zudio')-.2; e=s.w('दाम')-.2
    if t<b: R(c,'pnk'); cutscene(c,t,'SALE',s.w('sale')+.35,['BRAND','DELIVERY','ADS']); T(c,'4. SALE',620,960,t,s.w('sale')-.2,150,GOLD,'c')
    elif t<d: VL(c,t,b,1,21326,dark=.12); T(c,'"SALE LAGEGI,',90,460,t,s.w('sale',2)-.2,140); T(c,'TAB LENGE"',90,630,t,s.w('तब')-.2,140,GOLD)
    elif t<e: VL(c,t,d,2,49381,dark=.12,side='r'); T(c,'RUKNE KA',1130,460,t,s.w('रुकने')-.2,140); T(c,'MAUKA NAHI',1130,630,t,s.w('मौक़ा')-.2,130,GOLD)
    else: R(c,'red'); tee(c,'white',1400,500,900,3*math.sin(t*1.5)); ltag(c,1845,680,1500,t,{n:-9 for n in('BRAND','DELIVERY','ADS','SALE')}); T(c,'BACHA SIRF',90,300,t,e,140); T(c,'KAPDA',90,585,t,s.w('दिन')-.2,240,GOLD); T(c,'PEHLE DIN SE SASTA',90,780,t,s.w('कम')-.2,104)
@scene('लेकिन')
def s_chal(c,t,s): black_slide(c,'SASTA TO SAB BECHTE HAIN.' if t<s.w('असली')-.2 else 'ASLI CHAAL AB.',t,s.t0 if t<s.w('असली')-.2 else s.w('असली')-.2,84)
@scene('हर')
def s_new(c,t,s):
    b=s.w('आज')-.2; g=s.w('अगले')
    if t<b:
        R(c,'vio'); q=s.w('साढ़े')-.2
        for i in range(12): x=(i*230-t*520)%2760-300; tee(c,(i*5)%6,x,720,420,4*math.sin(t*3+i))
        c.drawPath(rrect(-20,500,W+40,20,10),lin(0,500,0,520,((245,248,252),(110,118,132)))); T(c,'350+',W/2-250,340,t,q,300,GOLD,'c'); T(c,'NAYI CHEEZEIN',W/2+390,210,t,s.w('नई')-.2,104,WHITE,'c'); T(c,'HAR HAFTE',W/2+390,340,t,s.t0,104,WHITE,'c')
    else: R(c,'blu'); k=pr(t,g+.1,.45); rack(c,W/2,400,1500,5,t,1,gone=(0,0,k,0,0)); T(c,'AAJ PASAND AAYI',W/2,190,t,b,120,WHITE,'c') if t<g-.2 else T(c,'AGLE HAFTE GAYAB?',W/2,190,t,g-.2,130,GOLD,'c'); (F_(c,'?',W/2,820,pr(t,g+.3,.3),340,GOLD,'c'))
@scene('तो')
def s_utha(c,t,s): VL(c,t,s.t0,2,23327,dark=.1); T(c,'SOCHTE NAHI.',90,460,t,s.w('सोचते')-.2,150); T(c,'UTHA LETE HO.',90,630,t,s.w('उठा')-.2,140,GOLD)
@scene('जल्दी')
def s_loop(c,t,s):
    R(c,'grn'); st=((375,330,'JALDI BIKA',s.t0),(1545,330,'MAAL NAHI RUKA',s.w('गोदाम')-.2),(1545,830,'SALE NAHI LAGI',s.w('sale')-.2),(375,830,'DAAM SASTA',s.w('ज़रूरत')-.2)); arrow(c,690,330,1210,330,pr(t,st[1][3]-.3,.4),GOLD,22); arrow(c,1545,470,1545,680,pr(t,st[2][3]-.3,.4),GOLD,22); arrow(c,1210,830,690,830,pr(t,st[3][3]-.3,.4),GOLD,22); arrow(c,375,690,375,480,pr(t,st[3][3]+.5,.4),GOLD,22)
    for i,(x,y,w,a) in enumerate(st):
        e=eo(pr(t,a,.3))
        if e>0: c.save(); c.translate(x,y+6*math.sin(t*2+i)); c.scale(e,e); p=rrect(-290,-110,580,220,34); shadow(c,p,22,16,.4); c.drawPath(p,P(WHITE)); f=skia.Font(kit3d._AT,84); wd=f.measureText(w); f.setSize(min(84,84*500/wd)); c.drawString(w,-f.measureText(w)/2,32,f,P((200,16,40) if i%2 else INK)); c.restore()
    n=6 if t<s.w('गोदाम')-.2 else max(0,6-int((t-s.w('गोदाम')+.2)*7)); [carton(c,790+(i%3)*175,720-(i//3)*155,230) for i in range(n)]; tt(c,1,W/2,570,420,t*10) if n==0 else None
@scene('अभी')
def s_1000(c,t,s):
    R(c,'nig'); a=s.t0; q=s.w('हज़ारवीं')-.2; z=s.w('नौ')-.25; g=s.w('जैसे')-.2; india_map(c,1400,560,29,pr(t,a,1.6),t,col=GOLD); v=min(1000,int(lerp(545,1000,eio(pr(t,a+.2,q-a)))))
    if t>=z: v=999
    T(c,'HAZAARVI DUKAAN',90,300,t,q,120) if t<s.w('दो')-.2 else None if t>=g else T(c,'2 PURANI BAND',90,300,t,s.w('दो')-.2,120)
    if t<g: F_(c,str(v),90,680,1,360,GOLD if t<z else WHITE); T(c,'DUKAANEIN',90,830,t,a,110)
    else: e=eo(pr(t,g,.35)); c.save(); c.translate(480,560); c.scale(e,e); c.rotate(-6+2*math.sin(t*2)); i=im('ltag'); c.save(); c.clipRect(skia.Rect.MakeXYWH(-420,-300,840,600)); put(c,i,900,0,2700,2700*i.height()/i.width()); c.restore(); f=skia.Font(kit3d._AT,300); c.drawString('999',-f.measureText('999')/2+40,115,f,P(INK)); c.restore(); T(c,'JAISE KOI PRICE TAG',90,1010,t,s.w('price')-.2,96,GOLD)
@scene('पर',2)
def s_riv(c,t,s):
    R(c,'org'); T(c,'AB BAAKI BHI JAAG GAYE',W/2,190,t,s.w('बाक़ी')-.2,130,WHITE,'c'); 
    for i,(n,k,cc) in enumerate((('YOUSTA','yousta',(20,90,220)),('STYLE UP','style',(120,30,170)),('INTUNE','intune',(12,130,90)))): shop(c,350+i*610,930,560,n,pr(t,s.t0-.05+i*.08,.3),0,pr(t,s.w(k)-.3,.4),'z Z z',fg=cc)
    T(c,'SAB WAHI KHEL',W/2,1035,t,s.w('सब')-.1,100,GOLD,'c')
@scene('पुरानी')
def s_slow(c,t,s):
    R(c,'red'); q=s.w('तेज़')-.4; base=880; c.drawPath(rrect(860,base,960,12,6),P(WHITE,.9))
    for i,h in enumerate((560,470,330,170)): e=eo(pr(t,s.w('बिक्री')-.4+i*.35,.4)); hh=h*e; p=rrect(900+i*230,base-hh,180,hh,14); shadow(c,p,16,12,.4); c.drawPath(p,lin(0,base-h,0,base,((255,236,120),(240,170,10))) if i<3 else lin(0,base-h,0,base,((255,255,255),(190,196,210))))
    T(c,'BADHNE KI RAFTAAR (SIRF SAMJHANE KE LIYE)',860,975,t,s.w('बिक्री')-.2,46); T(c,'PURANI',90,330,t,s.t0,150); T(c,'DUKAANEIN',90,490,t,s.t0+.3,140); T(c,'AB UTNI',90,720,t,s.w('अब')-.1,120,GOLD); T(c,'TEZ NAHI',90,860,t,q,130,GOLD)
@scene('अपने')
def s_les(c,t,s):
    b=s.w('पहले')-.2; g=s.w('हटाओ')-1.0
    if t<b: VL(c,t,s.t0,0,32433,dark=.1); T(c,'SASTA BECHNA HAI?',90,440,t,s.w('सस्ता')-.2,120); T(c,'MAAL GHATIYA MAT KARO',90,600,t,s.w('माल')-.2,110,GOLD,mw=1000)
    elif t<g: VL(c,t,b,0,15914,dark=.25); T(c,'CUSTOMER KIS CHEEZ',90,430,t,s.w('customer')-.2,120,mw=1000); T(c,'KE PAISE DE RAHA HAI',90,580,t,s.w('पैसे')-.2,110,mw=1000); T(c,'JO USE CHAHIYE HI NAHI?',90,740,t,s.w('जो')-.2,104,GOLD,mw=1000)
    else: R(c,'grn'); cutscene(c,t,'BRAND',s.w('हटाओ')-.1,[],400,1500); T(c,'WO HATAO.',W/2,980,t,s.w('हटाओ')-.2,190,GOLD,'c')
@scene('अब')
def s_lip2(c,t,s): R(c,'pnk'); lt(c,1390,560,1000,t*9); T(c,'WO LIPSTICK',90,400,t,s.w('lipstick')-.25,160); T(c,'YAAD HAI?',90,570,t,s.w('याद')-.2,160,GOLD); T(c,'JISE BECHKAR COMPANY BANI',90,760,t,s.w('बेचकर')-.2,86)
@scene('आज')
def s_17(c,t,s):
    q=s.w('lipstick')-.2; z=s.w('सत्रह')-.55; R(c,'blu' if t<q else 'red'); sp(c,'count',W/2,930,1500)
    if t<q: rack(c,W/2,330,1300,6,t,1); T(c,'KAPDON KE SAATH',W/2,200,t,s.w('कपड़ों')-.2,120,WHITE,'c'); T(c,'EK CHEEZ AUR',W/2,1000,t,s.w('एक')-.2,120,GOLD,'c')
    else:
        if t<z+.1: e=eo(pr(t,q-.05,.3))*(1-pr(t,z-.1,.2)); lt(c,W/2,540,620*max(.01,e),t*11)
        for i in range(17):
            a=z+abs(i-8)*.045; d=cl((t-a)/.25); x=W/2+(i-8)*84
            if t>a: h=330; sp(c,'lip',x,lerp(-200,640,d*d)-10*math.sin(cl((t-a-.25)/.2)*math.pi),h*420/900)
        T(c,'LIPSTICK!',W/2,215,t,q,180,WHITE,'c') if t<z else T(c,'17 HAR MINUTE',W/2,270,t,z+.3,210,GOLD,'c')
        a=WORDS[-1][2]+.35; e=eo(pr(t,a,.35))
        if e>0: c.drawRect(skia.Rect.MakeXYWH(-60,-60,W+120,H+120),P((10,60,190),e)); [tumble(c,(180+i*330)%2000,250+((i*173+t*30)%700),220,i*7+t*12,.9*e) for i in range(8)]; F_(c,'OOPS',W/2,400,pr(t,a,.3),270,WHITE,'c'); F_(c,'MY BUSINESS',W/2,550,pr(t,a+.12,.3),116,GOLD,'c'); F_(c,'ZUDIO SE AAKHRI CHEEZ KYA LI?',W/2,770,pr(t,a+.4,.3),92,WHITE,'c'); chip(c,'COMMENT KARO',W/2,900,pr(t,a+.6,.3),GOLD,INK,60)
CUTS=[]; _i=0
for a,n,fn in SCENES:
    idx=find(a,_i,n); CUTS.append([WORDS[idx][1]-.2 if CUTS else 0.0,idx,fn]); _i=idx+1
for j in range(len(CUTS)): CUTS[j].append(CUTS[j+1][0] if j+1<len(CUTS) else DURATION)
CAM={'s_street':lambda s:[(s.w('westside')-.8,.5,.36,1.30)],'s_where':lambda s:[(s.w('westside')-.4,.5,.36,1.14),(s.w('zudio')-.7,.5,.40,1.26)],
 's_1000':lambda s:[(s.w('जैसे')-.2,.5,.5,1.03)]}
_CA={}
def camera(j,q,t,u):
    n=CUTS[j][2].__name__; b=lerp(1.022,1.055,eio(u)) if j%2==0 else lerp(1.055,1.022,eio(u)); st=(.5,.5,b)
    if n in CAM:
        if j not in _CA: _CA[j]=CAM[n](q)
        for tk,x,y,z in _CA[j]:
            e=eio(pr(t,tk,.55)); st=tuple(lerp(p,v,e) for p,v in zip(st,(x,y,z)))
    return st
NOWHIP=('s_soch','s_idea','s_big','s_utha','s_les')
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
