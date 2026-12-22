"""Freedom 251, long film (16:9). Scenes anchored to spoken words. Vibrant stages, drawn objects + 3 real photos."""
import sys, json, time, subprocess, unicodedata
from f251 import *
import f251 as F
WORDS=json.load(open(os.path.join(HERE,'work','align.json')))
DURATION=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',os.path.join(HERE,'work','vo.wav')],capture_output=True,text=True).stdout)+1.2
PUNCT='.,।?!"…:;\'’‘“”-'
def norm(s): return unicodedata.normalize('NFC',s.strip(PUNCT).lower())
NW=[norm(w[0]) for w in WORDS]
def find(tok,i0=0,n=1):
    tok=norm(tok); k=0
    for i in range(i0,len(NW)):
        if NW[i].startswith(tok):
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
BLU=(38,84,220); ORG=(214,96,20); RDD=(176,30,44); GRD=(14,120,74); VIOL=(98,48,190); TEA=(10,120,140); GOLD=(170,112,14); NIG=(24,34,92)
ink=lambda a:(1.0*a)
# ============================================================ PART 1
@scene('सिर्फ़')
def s_hook(c,t,s):
    stage(c,t,ORG); tp=s.w('pizza')-.35; tf=s.w('पूरा')-.25
    if t<tf:
        k=pr(t,tp,.5); x=lerp(W/2,1290,eio(k))
        fphone(c,x,560,760,t,deg=8*math.sin(t*.8),glow=YEL); tag(c,'₹251',x-370,300,400,pr(t,.0,.3) if t>.0 else 1,YEL)
        if k>0:
            e=eo(k); pizza(c,lerp(-300,480,e),600,250,t*12); chip(c,'PIZZA? NAHI AAYEGA',480,930,pr(t,tp+.4,.4),WHITE,INK,40); 
        if t<tp: text(c,'POORA SMARTPHONE?',W/2,1020,'xb',64,WHITE,glow=SAF)
    else:
        fphone(c,W/2,560,800,t,glow=YEL,deg=6*math.sin(t)); tag(c,'₹251',W/2,150,330,1,YEL,rot=-3)
        for i,(l,tk,x,y) in enumerate((('TOUCH SCREEN','touch',400,380),('CAMERA','camera',1510,380),('INTERNET','internet',400,700),('SAB KUCH','सब',1510,700))):
            chip(c,l,x,y,pr(t,s.w(tk)-.1,.35),WHITE if i<3 else YEL,INK,44)
@scene('और')
def s_craze(c,t,s):
    stage(c,t,BLU); crowd(c,t,470,1040,pr(t,s.t0,1.4)); ts=s.w('सात')-.2; tu=s.w('uk')-.6
    n=7*eio(pr(t,ts,1.6)); big_number(c,'%.1f CRORE+'%n if n<6.95 else '7 CRORE+',W/2,250,pr(t,ts-.3,.4),YEL,170)
    if t<tu: text(c,'REGISTRATION · COMPANY KA DAAVA',W/2,345,'b',30,WHITE,a=eo(pr(t,ts,.5)),track=4)
    else: chip(c,'≈ POORE UK KI AABAADI',W/2,350,pr(t,tu,.4),WHITE,INK,40)
    if t<ts-.3: head(c,'INDIA PAAGAL HO GAYA',pr(t,s.t0,.4),220,96)
@scene('फिर')
def s_down(c,t,s):
    stage(c,t,RDD); tg=s.w('महीनों')-.5
    if t<tg:
        for i,(l,tk) in enumerate((('WEBSITE BAITH GAYI','website'),('PAYMENT RUK GAYI','payment'),('POLICE PAHUNCH GAYI','police'))):
            k=pr(t,s.w(tk)-.2,.4); x=360+i*600; e=panel(c,x-260,270,520,520,k,(20,24,48))
            if not k: continue
            c.save(); c.translate(0,(1-e)*40)
            if i==0: browser(c,x-200,350,400,280,1,lambda c,x,y,w,h:(text(c,'503',x+w/2,y+130,'xb',110,RED),text(c,'SERVER DOWN',x+w/2,y+185,'b',26,INK)),shake=6*math.sin(t*40)*max(0,1-(t-s.w(tk))))
            elif i==1: coin_stack(c,x,600,9,90); tick(c,x+80,410,60,False,pr(t,s.w(tk)+.2,.3))
            else: siren(c,x,500,130,t)
            text(c,l,x,725,'xb',38,WHITE,a=e,maxw=470); c.restore()
    else:
        ga=s.w('गायब')-.3; dissolve(c,W/2,540,820,pr(t,ga,2.4),t); text(c,'GAYAB',W/2,590,'xb',260,WHITE,a=eo(pr(t,ga+1.3,.7)),glow=RED); chip(c,'KUCH HI MAHINON MEIN',W/2,90,pr(t,tg,.4),WHITE,INK,36)
@scene('तो')
def s_qs(c,t,s):
    stage(c,t,VIOL); q=[('1','ASLI THA','YA NAHI?','असली',1,YEL),('2','7 CRORE LOG','KAISE MAAN GAYE?','सात',1,CYN),('3','ASLI PLAN','KYA THA?','plan',1,SAF)]
    for i,(n,a,b,tk,nn,col) in enumerate(q):
        k=pr(t,s.w(tk,nn)-.25,.45); x=380+i*580; e=panel(c,x-255,250,510,520,k,WHITE)
        if k<=0: continue
        c.save(); c.translate(0,(1-e)*40); c.drawCircle(x,390,86,P(col,e)); text(c,n,x,428,'xb',108,INK,a=e); text(c,a,x,590,'xb',50,INK,a=e,maxw=450); text(c,b,x,660,'xb',44,(90,60,160),a=e,maxw=450); c.restore()
    chip(c,'EK-EK KARKE KHOLTE HAIN',W/2,920,pr(t,s.w('खोलते')-.6,.4),YEL,INK,40)
@scene('18')
def s_noida(c,t,s):
    stage(c,t,NIG,(140,170,255),False); india_map(c,560,560,27,pr(t,s.t0,1.0),t,(77.39,28.53),pr(t,s.w('noida')-.2,.4),'NOIDA',CYN)
    cal(c,1180,330,330,'FEBRUARY 2016','18',pr(t,s.t0,.4)); tr=s.w('ringing')-.3; k=pr(t,tr,.5)
    if k>0:
        e=panel(c,960,600,820,220,k,WHITE); 
        for i in (0,1):
            c.save(); c.translate(1060+i*620,640); c.rotate(14*math.sin(t*9+i)*max(.15,1-(t-tr)/2.5)); p=skia.Path(); p.moveTo(-34,80); p.quadTo(-30,0,0,-6); p.quadTo(30,0,34,80); p.close(); c.drawPath(p,P(YEL)); c.drawCircle(0,88,10,P(SAF)); c.restore()
        text(c,'RINGING BELLS',1370,735,'xb',58,INK,a=e,maxw=480)
    chip(c,'EK DIN PEHLE: NAAM TAK NAHI SUNA THA',1370,920,pr(t,s.w('एक',2)-.2,.4),YEL,INK,30)
@scene('उस')
def s_paper(c,t,s):
    stage(c,t,ORG); newspaper(c,640,560,820,pr(t,s.w('अख़बार')-.4,.7),t)
    text(c,'FREEDOM 251',1430,440,'xb',100,WHITE,a=eo(pr(t,s.w('freedom')-.2,.5)),maxw=760,glow=YEL); k=pr(t,s.w('दुनिया')-.2,.4)
    chip(c,'DUNIYA KA SABSE SASTA',1430,570,k,YEL,INK,42); chip(c,'SMARTPHONE',1430,665,pr(k,.4,.6),WHITE,INK,42)
@scene('अब')
def s_specs(c,t,s):
    stage(c,t,BLU); tb=s.w('बाज़ार')-.5
    if t<tb:
        tk=s.w('आगे')-.2; photo(c,'front_back',540,540,860,pr(t,s.t0,.5),-3)
        for i,(a,b,w) in enumerate((('4 INCH','SCREEN','चार'),('1 GB','RAM','एक'),('8 GB','STORAGE','आठ'),('2 CAMERA','AAGE-PEECHE','आगे'))):
            k=pr(t,s.w(w)-.15,.4); y=210+i*180
            if k>0: e=panel(c,1120,y,660,145,k,WHITE,dx=140); c.save(); c.translate(140*(1-e),0); text(c,a,1165,y+92,'xb',62,(30,70,200),a=e,align='l'); text(c,b,1750,y+88,'b',30 if i<3 else 24,INK,a=e,align='r'); c.restore()
    else:
        k=pr(t,tb,.5); fphone(c,560,500,620,t,screen_text([('BAAKI',.07,WHITE,'xb'),('BRANDS',.07,WHITE,'xb')],(40,50,90)),a=eo(k)); tag(c,'₹3-4,000',560,900,520,k,WHITE)
        k2=pr(t,s.w('यहाँ')-.2,.5)
        if k2>0: fphone(c,1360,500,620,t,a=eo(k2),glow=YEL); tag(c,'₹251',1360,900,460,pr(t,s.w('दो')-.1,.35),YEL)
        text(c,'VS',W/2,540,'xb',90,YEL,a=eo(k2))
@scene('सोचो')
def s_home(c,t,s):
    stage(c,t,GOLD,(255,220,140)); tr=s.w('दो')-.2
    if t<tr:
        fphone(c,W/2,560,620,t,a=1-pr(t,s.w('बेटी')-.5,.3),glow=YEL)
        for i,(tk,l) in enumerate((('बेटी','BETI KI PADHAI'),('गाँव','GAON SE PEHLI VIDEO CALL'))):
            k=pr(t,s.w(tk)-.4,.5); x=530+i*860
            if k<=0: continue
            e=panel(c,x-360,240,720,600,k,CREAM)
            if i==0:
                c.drawPath(skia.Path.Polygon([skia.Point(x-230,640),skia.Point(x,600),skia.Point(x+230,640),skia.Point(x+230,460),skia.Point(x,420),skia.Point(x-230,460)],True),P(BLUE,e))
                for q in (-1,1):
                    c.drawPath(skia.Path.Polygon([skia.Point(x,590),skia.Point(x+q*215,626),skia.Point(x+q*215,452),skia.Point(x,430)],True),P(WHITE,e))
                    for r in range(5): c.drawLine(x+q*30,466+r*24,x+q*185,488+r*24,S((150,160,190),5,e))
                fphone(c,x+230,470,300,t,a=e,deg=-8)
            else:
                hut(c,x-190,700,1.9,True)
                def scr(c,a,b,w,h): c.drawRect(skia.Rect.MakeXYWH(a,b,w,h),P(CYN)); person(c,a+w/2,b+h*.72,w*.75,SAF); c.drawCircle(a+w/2,b+h*.9,w*.09,P(RED))
                fphone(c,x+130,480,440,t,scr,a=e)
            text(c,l,x,800,'xb',40,INK,a=e,maxw=660)
        head(c,'PEHLA SMARTPHONE',pr(t,s.t0+.6,.5),160,70)
    else:
        coin_stack(c,W/2,860,int(5*eo(pr(t,tr,.6))),190); tag(c,'₹251',W/2,430,560,pr(t,tr,.4),YEL); head(c,'RISK BHI KYA THA?',pr(t,s.w('risk')-.2,.4),190,84); chip(c,'GAYA TO GAYA',W/2,980,pr(t,s.w('गया')-.1,.4),WHITE,INK,48)
@scene('यही')
def s_click(c,t,s):
    stage(c,t,BLU); tb=s.w('बैठ')-.4; dead=t>tb
    def body(c,x,y,w,h):
        if not dead:
            q=img('banner'); ih=h; iw=ih*q.width()/q.height(); c.drawImageRect(q,skia.Rect.MakeXYWH(x+w/2-iw/2,y,iw,ih),skia.SamplingOptions(skia.CubicResampler.Mitchell()))
        else: text(c,':(',x+w/2,y+h*.46,'xb',190,RED); text(c,'WEBSITE DOWN',x+w/2,y+h*.7,'xb',70,INK); text(c,'18 FEB 2016 · PEHLA DIN',x+w/2,y+h*.82,'b',28,(110,110,130),track=3)
    browser(c,360,130,1200,820,1,body,shake=16*math.sin(t*50)*cl(1-(t-tb)/.7) if dead else 0)
    tc=s.w('साथ')-.2
    if t>tc and not dead:
        for i in range(70):
            k=pr(t,tc+i*.018,.5)
            if k<=0: continue
            a=i*2.4; r=1100*(1-eo(k))+50+(i%9)*26; x=1010+r*math.cos(a); y=655+r*.7*math.sin(a); p=skia.Path.Polygon([skia.Point(x,y),skia.Point(x,y+44),skia.Point(x+11,y+34),skia.Point(x+19,y+52),skia.Point(x+28,y+48),skia.Point(x+20,y+31),skia.Point(x+34,y+31)],True); c.drawPath(p,P(WHITE)); c.drawPath(p,S(INK,2.5))
@scene('company')
def s_count(c,t,s):
    stage(c,t,GRD); a=s.w('पाँच')-.2; b=s.w('सात')-.2
    v=5*eio(pr(t,a,.9))+2*eio(pr(t,b,.7)); crowd(c,t,560,1060,1)
    if t<a-.2:
        chip(c,'BOOKING BAND',W/2,220,pr(t,s.t0,.4),RED,WHITE,60); chip(c,'REGISTRATION CHALU',W/2,350,pr(t,s.w('registration')-.2,.4),GRN,WHITE,60)
    else: big_number(c,'%d,00,00,000'%round(v) if v>=1 else '0',W/2,320,1,YEL,170,'REGISTRATION · COMPANY KA DAAVA')
@scene('और')
def s_promise(c,t,s):
    stage(c,t,VIOL); k=pr(t,s.w('तीस')-.25,.5); cal(c,470,470,520,'JUNE','30',k); q=s.w('पच्चीस')-.2
    big_number(c,'25 LAKH',1330,420,pr(t,q,.5),YEL,190,'PHONE KA VAADA'); head(c,'COMPANY KA VAADA',pr(t,s.t0,.4),120,60)
    if t>q: truck(c,lerp(900,1500,cl((t-q)/3.5)),850,1.7,t,False); fphone(c,lerp(900,1500,cl((t-q)/3.5))-95,690,170,t)
@scene('लेकिन')
def s_paid(c,t,s):
    stage(c,t,NIG,(140,170,255),False); a=s.w('सात')-.2; b=s.w('तीस')-.4; k=pr(t,a,1.6); nx,ny=66,35
    if t<s.w('सात',2)-.25:
        for j in range(ny):
            for i in range(nx):
                if (i*7+j*13)%97/97<k: c.drawCircle(150+i*24.6,150+j*20.6,6.5,P((92,120,230) if not(i==33 and j==17) else (92,120,230)))
        if t>b:
            e=eo(pr(t,b,.5)); X,Y=150+33*24.6,150+17*20.6; c.drawRect(skia.Rect.MakeXYWH(0,0,W,H),P((8,12,40),.55*e)); c.drawCircle(X,Y,14*e,P(YEL)); c.drawCircle(X,Y,30+20*((t*1.2)%1),S(YEL,4,1-(t*1.2)%1))
            chip(c,'PAISE DEKAR BOOKING: SIRF 30,000',W/2,370,pr(t,b,.4),YEL,INK,56)
        chip(c,'HAR DOT = 30,000 LOG',W/2,930,pr(t,a+.4,.4),WHITE,INK,32); chip(c,'SIRF NAAM LIKHWAYA THA',W/2,1010,pr(t,s.w('नाम')-.2,.4),(92,120,230),WHITE,34)
        if t<a: head(c,'EK NUMBER...',pr(t,s.t0,.4),560,110,YEL,YEL)
    else:
        q=s.w('सात',2)-.25; e=eo(pr(t,q,.5)); c.drawRect(skia.Rect.MakeXYWH(330,900-640*e,420,640*e),grad_paint(0,260,0,900,[(120,150,255),(50,70,190)])); text(c,'7 CRORE',540,215,'xb',70,WHITE,a=e); text(c,'HYPE',540,975,'xb',56,(150,175,255),a=e)
        k2=pr(t,s.w('तीस',2)-.2,.4); c.drawRect(skia.Rect.MakeXYWH(1170,896,420,4),P(YEL,eo(k2))); text(c,'30,000',1380,850,'xb',70,YEL,a=eo(k2),glow=YEL); text(c,'BUSINESS',1380,975,'xb',56,YEL,a=eo(k2))
@scene('अब')
def s_turn(c,t,s):
    u=s.w('फिर')-.2
    if t<u: stage(c,t,GRD); crowd(c,t,520,1060,1); head(c,'AB TAK SAB KHUSH THE',pr(t,s.t0,.4),300,90)
    else: black_slide(c,'PHIR KISI NE DHYAAN SE DEKHA.',t,u,64)
@scene('reporters',1)
def s_white(c,t,s):
    stage(c,t,TEA,(160,240,255)); a=s.w('सफ़ेद')-.3; b=s.w('खुरचा')-.35; n=s.w('नीचे')-.1; ad=s.w('adcom')-.1; tw_=s.w('वो')-.2
    if t<tw_:
        z=pr(t,a,1.3); whitener_photo(c,W/2,520,1240,t,z,pr(t,b,max(.8,n-b+.5)))
        chip(c,'SAFED DHABBA?',W/2,1010,pr(t,a+.7,.3)*(t<b),WHITE,INK,44); chip(c,'ADCOM',W/2,1010,pr(t,ad,.25),RED,WHITE,70)
    else:
        bottle(c,540,620,2.7); head(c,'WHITENER',pr(t,s.w('whitener')-.15,.35),170,110,YEL,YEL); k=pr(t,s.w('school')-.4,.5); e=panel(c,900,300,800,520,k,CREAM)
        if k>0:
            for i in range(7): c.drawLine(930,370+i*65,1670,370+i*65,S((160,190,240),3,e))
            text(c,'2 + 2 = 5',1290,560,'xb',120,INK,a=e); c.drawPath(rrect(1455,455,120,125,30),P((250,250,250),eo(pr(t,s.w('मिटाने')-.3,.4)))); text(c,'4',1515,560,'xb',120,BLUE,a=eo(pr(t,s.w('मिटाने')+.3,.3)))
@scene('यानी')
def s_same(c,t,s):
    stage(c,t,VIOL); photo(c,'front_back',500,490,440,pr(t,s.t0,.5),-4,(0.02,.02,.47,1)); k=pr(t,s.w('नाम')-.3,.5); photo(c,'adcom_hand',1420,500,820,k,3)
    chip(c,'FREEDOM 251',500,975,pr(t,s.t0+.3,.4),YEL,INK,46); chip(c,'ADCOM IKON 4 JAISA',1420,905,pr(t,s.w('ikon')-.2,.4),RED,WHITE,46)
    text(c,'=' if t>s.w('ikon')-.2 else '?',860,560,'xb',190,WHITE,a=eo(k),glow=YEL)
@scene('अब')
def s_adcom(c,t,s):
    stage(c,t,RDD); a=s.w('हमने')-.3; b=s.w('तीन')-.3
    if t<a:
        photo(c,'adcom_hand',W/2,590,850,1,-2,(.28,.05,.72,.6)); head(c,'AB ADCOM KHUD BOLA',pr(t,s.t0,.4),110,64); return
    k=pr(t,a,.5); e=panel(c,460,130,1000,720,k,CREAM,r=8)
    c.save(); c.translate(0,(1-e)*40); text(c,'ADCOM KA BAYAAN',960,225,'xb',54,INK,a=e); c.drawLine(520,262,1400,262,S(INK,4,e))
    for i,(l,v,tt) in enumerate((('KISKO BECHE','RINGING BELLS',a+.3),('KITNE PHONE','~1,000',s.w('एक')-.2),('EK KI KEEMAT','₹3,600',b))):
        q=eo(pr(t,tt,.4)); y=390+i*160; text(c,l,540,y,'b',36,(110,100,90),a=q,align='l'); text(c,v,1385,y+(12 if i==2 else 0),'xb',56 if i<2 else 120,INK if i<2 else RED,a=q,align='r')
    c.restore()
@scene('रुको')
def s_wait(c,t,s):
    stage(c,t,ORG); a=s.w('तीन')-.2; b=s.w('दो')-.3
    if t<a: head(c,'RUKO.',pr(t,s.t0,.2),620,260,WHITE,YEL); return
    fphone(c,W/2,560,620,t); tag(c,'₹3,600',430,480,560,pr(t,a,.35),WHITE,rot=-7,sub='MEIN KHAREEDA'); tag(c,'₹251',1500,480,560,pr(t,b,.35),YEL,rot=6,sub='MEIN BECHENGE'); head(c,'???',pr(t,b+.6,.4),990,110,YEL,YEL)
@scene('adcom')
def s_said(c,t,s):
    stage(c,t,BLU)
    for i,(nm,l1,l2,tt,col,x) in enumerate((('ADCOM','HUMEIN IS PLAN KI','KOI KHABAR NAHI THI',s.t0,RED,150),('RINGING BELLS','YE SIRF NAMOONA HAI','ASLI PHONE ALAG HOGA',s.w('ringing')-.2,SAF,720))):
        k=pr(t,tt,.45); y=170+i*410
        if k<=0: continue
        e=panel(c,x,y,1050,330,k,WHITE,dx=-200 if i==0 else 200); c.save(); c.translate((-200 if i==0 else 200)*(1-e),0); chip(c,nm,x+40,y+60,1,col,WHITE,32,align='l'); text(c,l1,x+45,y+180,'xb',56,INK,align='l',maxw=950); text(c,l2,x+45,y+255,'xb',56,(40,70,190),align='l',maxw=950); c.restore()
@scene('ठीक')
def s_calc0(c,t,s):
    stage(c,t,VIOL); fphone(c,560,540,720,t,screen_text([('ASLI',.09,WHITE,'xb'),('COST?',.13,YEL,'xb')],(50,30,120))); calc(c,1330,540,600,'0' if t<s.w('calculator') else '1180',pr(t,s.w('calculator')-.4,.5),t)
# ============================================================ PART 2
@scene('experts')
def s_exp(c,t,s):
    stage(c,t,TEA); k=pr(t,s.w('दो')-.3,.6); y=430; c.drawLine(220,y,lerp(220,1700,eo(k)),y,S(YEL,8)); chip(c,'EXPERTS: MINIMUM ₹2,000',W/2,y-60,k,YEL,INK,46)
    e=eo(pr(t,s.t0,.4)); c.drawRect(skia.Rect.MakeXYWH(860,900-59*e,200,59*e),P(SAF)); text(c,'₹251',960,820,'xb',64,WHITE,a=e); fphone(c,560,730,330,t,a=e); tick(c,1370,720,110,False,pr(t,s.w('नहीं')-.2,.3))
@scene('जुलाई')
def s_cost(c,t,s):
    stage(c,t,BLU); head(c,'CEO KA APNA HISAAB · JULY 2016',pr(t,s.t0,.4),110,46); a=s.w('ग्यारह')-.2; b=s.w('दो')-.2; g=s.w('नौ')-.2; base=930; sc=640/1180
    e=eio(pr(t,a,.8)); c.drawRect(skia.Rect.MakeXYWH(480,base-640*e,300,640*e),grad_paint(0,290,0,930,[(255,120,120),(190,30,50)])); text(c,'₹1,180',630,base-640*e-26,'xb',72,WHITE,a=e); text(c,'LAAGAT',630,990,'b',34,WHITE,a=e,track=3)
    e=eio(pr(t,b,.6)); hh=251*sc; c.drawRect(skia.Rect.MakeXYWH(1000,base-hh*e,300,hh*e),grad_paint(0,790,0,930,[(90,240,150),(20,140,80)])); text(c,'₹251',1150,base-hh*e+90,'xb',72,INK,a=e); text(c,'BIKRI',1150,990,'b',34,WHITE,a=e,track=3)
    k=pr(t,g,.5)
    if k>0: r=rrect(1000,base-640,300,640-hh,8); c.drawPath(r,P(RED,.22*eo(k))); p=S(YEL,5,eo(k)); p.setPathEffect(skia.DashPathEffect.Make([18,14],t*30)); c.drawPath(r,p); text(c,'−₹930',1150,560,'xb',74,YEL,a=eo(k),glow=RED); chip(c,'HAR PHONE PAR GHATA',1590,560,k,YEL,INK,34)
@scene('तो')
def s_apps(c,t,s):
    stage(c,t,GRD); a=s.w('app')-.2; b=s.w('सात')-.3
    fphone(c,W/2,520,760,t,lambda c,x,y,w,h:(c.drawRect(skia.Rect.MakeXYWH(x,y,w,h),P((30,40,90))),[c.drawPath(rrect(x+w*.09+(i%3)*w*.29,y+h*.08+(i//3)*h*.18,w*.23,w*.23,14),P(PCOL[i%8],eo(pr(t,a+.8+i*.1,.3)))) for i in range(12)]))
    for i,(l,tk,x) in enumerate((('APP WALE','app',330),('WEBSITE ADS','website',1590))):
        k=pr(t,s.w(tk)-.2,.4); e=panel(c,x-220,300,440,300,k,WHITE)
        if k>0:
            text(c,l,x,560,'xb',46,INK,a=e); coin_stack(c,x,480,6,80)
            for j in range(4):
                u=(t*.7+j/4)%1; X=lerp(x+(180 if i==0 else -180),W/2,u); coin(c,X,470-110*math.sin(u*math.pi),26)
    chip(c,'+ ₹700-800 HAR PHONE (CEO KE MUTABIK)',W/2,990,pr(t,b,.4),YEL,INK,44)
    if t<a: head(c,'PAISA AAYEGA KAHAN SE?',pr(t,s.t0,.4),90,64,YEL)
@scene('ये')
def s_print(c,t,s):
    stage(c,t,VIOL); a=s.w('printer')-.3; b=s.w('कमाई')-.2; q=s.w('सस्ता',2)-.2
    head(c,'YE IDEA BEWAKOOFI NAHI HAI',pr(t,s.t0,.4),130,60)
    if t>a: printer(c,560,520,1.7*eo(pr(t,a,.4)),t); chip(c,'PRINTER: SASTA',560,860,pr(t,a+.2,.4),WHITE,INK,42)
    if t>b:
        for i,cc in enumerate((CYN,PINK,YEL,(40,40,50))): drop(c,1160+i*150,560+14*math.sin(t*3+i),58*eo(pr(t,b+i*.08,.4)),cc)
        chip(c,'INK: ASLI KAMAI',1385,860,pr(t,b+.2,.4),YEL,INK,42)
    arrow_line(c,820,1040,540,pr(t,q,.6),WHITE,8)
@scene('लेकिन')
def s_gap(c,t,s):
    stage(c,t,NIG); y=470; x0=210; sc=1500/1180; k=pr(t,s.t0,.4); text(c,'LAAGAT ₹1,180',x0,y-60,'xb',50,WHITE,a=eo(k),align='l'); c.drawPath(rrect(x0,y,1500,150,14),P((0,0,0),.35*eo(k)))
    for i,(v,off,l,col,tt) in enumerate(((251,0,'₹251 BIKRI',GRN,s.t0+.4),(700,251,'₹700 APPS + ADS',CYN,s.t0+1.0))):
        e=eio(pr(t,tt,.5)); c.drawRect(skia.Rect.MakeXYWH(x0+off*sc,y,v*sc*e,150),P(col)); text(c,l,x0+(off+v/2)*sc,y+92,'xb',40,INK,a=cl(e*3-2),maxw=v*sc-20)
    g=s.w('एक')-.2; k=pr(t,g,.4)
    if k>0: r=skia.Rect.MakeXYWH(x0+951*sc,y,229*sc,150); c.drawRect(r,P(RED,.6+.4*math.sin(t*7)**2)); big_number(c,'₹180-270',1330,850,k,YEL,170,'GHATA, PHIR BHI, HAR PHONE PAR'); c.drawLine(x0+1065*sc,y+165,x0+1065*sc,y+235,S(YEL,8))
@scene('अब')
def s_mult(c,t,s):
    a=s.w('बारह')-.4; b=s.w('जितने')-.2; d=s.w('business')-.2
    if t<b:
        stage(c,t,ORG); calc(c,470,540,600,'180' if t<s.w('सात')-.1 else ('× 7 CRORE' if t<a else '−1,260 CR'),1,t,GREEN if t<a else RED); v=1260*eio(pr(t,a,1.0)); (big_number(c,'₹180',1330,430,1,WHITE,190,'GHATA PER PHONE'),big_number(c,'× 7 CRORE',1330,760,pr(t,s.w('सात')-.15,.35),YEL,140)) if t<a else 0; big_number(c,'₹%s CRORE'%f'{int(v):,}',1330,520,pr(t,a,.4),YEL,130,'KAM SE KAM GHATA'); text(c,'₹180 × 7 CRORE · HAMARA HISAAB',1330,720,'b',28,WHITE,a=eo(pr(t,a+.6,.4)),track=2); return
    stage(c,t,NIG,(140,170,255),False); k=eio(pr(t,b,2.6)) if t<d else 1; w=260+760*k; h=60+230*k; gy=700
    c.drawRect(skia.Rect.MakeXYWH(0,gy-40,W,H),grad_paint(0,gy-40,0,H,[(70,150,90),(26,70,50)])); c.drawOval(skia.Rect.MakeXYWH(W/2-w/2,gy+120-h/2,w,h),grad_paint(0,gy,0,gy+240,[(6,6,14),(60,20,30)])); c.drawOval(skia.Rect.MakeXYWH(W/2-w/2,gy+120-h/2,w,h),S((30,50,40),10))
    for i in range(34):
        side=-1 if i%2 else 1; sp=(t*.16+i/34)%1; x=W/2+side*lerp(1050,40,sp); y=gy+60+(i*37)%110; edge=w/2
        fall=max(0,(edge-abs(x-W/2))/120)
        if fall<1.6: c.save(); c.clipRect(skia.Rect.MakeXYWH(0,0,W,gy+120+h*.42)); person(c,x,y+fall**2*150-abs(math.sin(t*8+i))*8,58,PCOL[i%8]); c.restore()
    if t<d: head(c,'JITNE CUSTOMER, UTNA BADA GADDHA',pr(t,b,.4),220,76,YEL,YEL)
    else: head(c,'HAR BIKRI PAR NUKSAAN?',pr(t,s.w('लेकिन')-.1,.4),200,76); head(c,'TO BHEED HI KHATRA HAI',pr(t,s.w('तो')-.1,.4),310,84,YEL,RED)
@scene('और')
def s_who(c,t,s): black_slide(c,'SABSE PEHLE KISKO SAMAJH AAYA?',t,s.t0,60)
@scene('payment')
def s_gate(c,t,s):
    r=s.w('refund')-.9; n=s.w('नया')-.3
    if t<r:
        stage(c,t,BLU); head(c,'PAYMENT GATEWAY',pr(t,s.t0,.4),130,70); up=0
        for i in range(9): coin(c,120+((i*110+t*170)%760),640,44)
        c.drawPath(rrect(960,360,50,400,8),P((60,66,90))); c.save(); c.translate(985,430); 
        for i in range(8): c.drawRect(skia.Rect.MakeXYWH(-560+i*70,-24,70,48),P(RED if i%2 else WHITE))
        c.restore(); fphone(c,1420,560,440,t); tick(c,985,340,70,False,pr(t,s.w('नहीं')-.2,.3)); chip(c,'PEHLE PHONE BHEJO, PHIR PAISA',W/2,930,pr(t,s.w('जब')-.1,.4),YEL,INK,46)
    elif t<n: stage(c,t,GRD); big_number(c,'30,000',W/2,480,pr(t,r,.4),YEL,220,'LOGON KO REFUND KA VAADA'); [coin(c,W/2-700+i*175,800+20*math.sin(t*4+i),58) for i in range(9)]
    else:
        stage(c,t,ORG); head(c,'NAYA NIYAM',pr(t,n,.4),130,70); hut(c,1360,820,3.0,True); x=lerp(200,900,eo(pr(t,n+.2,2.0))); truck(c,x,800,1.6,t,False); chip(c,'1. PHONE GHAR PAHUNCHE',560,950,pr(t,s.w('घर')-.2,.4),WHITE,INK,38); chip(c,'2. TAB PAISE DO',1380,950,pr(t,s.w('तब')-.1,.4),YEL,INK,38)
@scene('मार्च')
def s_police(c,t,s):
    stage(c,t,(40,40,130) if int(t*5)%2 else (130,30,60)); siren(c,W/2,430,300,t); head(c,'MARCH 2016: POLICE JAANCH',pr(t,s.t0+.2,.4),800,80); chip(c,'COMPANY: "HUM PHONE DENGE"',W/2,940,pr(t,s.w('company')-.1,.4),WHITE,INK,42)
@scene('तीस')
def s_june(c,t,s):
    stage(c,t,RDD); q=s.w('delivery')-.2; cal(c,480,520,560,'JUNE 2016','30',pr(t,s.t0,.4),pr(t,q,.5)); text(c,'VAADA',1330,250,'b',36,WHITE,track=6,a=eo(pr(t,s.w('पच्चीस')-.2,.4))); text(c,'25,00,000',1330,390,'xb',140,WHITE,a=eo(pr(t,s.w('पच्चीस')-.2,.4)),maxw=900); k=eo(pr(t,s.w('कितने')-.2,.4)); text(c,'PAHUNCHE',1330,590,'b',36,WHITE,track=6,a=k); text(c,'?' if t<q else '0',1330,840,'xb',280,YEL,a=k,glow=YEL)
@scene('फिर')
def s_draw(c,t,s):
    stage(c,t,VIOL); a=s.w('lucky')-.4
    if t<a:
        for i in range(5): fphone(c,360+i*300,540,430,t,a=eo(pr(t,s.t0+.05+i*.1,.35)))
        head(c,'JULY 2016: PHONE AA GAYE!',pr(t,s.t0,.4),170,76,YEL,YEL); chip(c,'LEKIN SABKO NAHI MILENGE',W/2,930,pr(t,s.w('लेकिन')-.1,.4),RED,WHITE,48)
    else: drum(c,W/2,470,300,t); head(c,'LUCKY DRAW',pr(t,a,.3),1010,120,YEL,YEL)
@scene('पहली')
def s_2240(c,t,s):
    stage(c,t,BLU); m=s.w('मतलब')-.2
    if t<m: v=2240*eio(pr(t,s.w('दो')-.3,1.0)); big_number(c,f'{int(v):,}',W/2,500,pr(t,s.t0,.3),YEL,300,'PHONE NIKLE PEHLI KHEP MEIN'); chip(c,'REGISTRATION: 7 CRORE',W/2,850,pr(t,s.w('सात')-.1,.4),WHITE,INK,48)
    else:
        crowd(c,t,430,1060,1); c.drawRect(skia.Rect.MakeXYWH(0,0,W,H),P((6,14,60),.5)); g=P(YEL,.5); g.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,50)); c.drawCircle(W/2,790,170,g); person(c,W/2,860,120,SAF); fphone(c,W/2+110,730,170,t); head(c,'31,000 MEIN SE 1',pr(t,m+.2,.4),280,140,YEL,YEL)
@scene('और')
def s_shop(c,t,s):
    stage(c,t,GOLD); head(c,'USI EVENT MEIN BIKNE LAGA...',pr(t,s.t0,.4),130,60); c.drawPath(rrect(140,800,1640,30,8),P((110,60,24)))
    for i,(tk,l) in enumerate((('tv','₹9,900'),('smartphone','₹3,999-4,999'),('feature','₹699+'),('power','POWER BANK'))):
        k=pr(t,s.w(tk)-(.9 if i==0 else .3),.45); x=[420,900,1270,1600][i]
        if k<=0: continue
        c.save(); c.translate(0,-(1-eo(k))*160)
        if i==0: tv(c,x,770,470,t)
        elif i==1: smartphone(c,x-60,610,360,t,screen_text([('3G',.12,WHITE,'xb')],(200,60,60))); smartphone(c,x+90,610,360,t,screen_text([('4G',.12,WHITE,'xb')],(40,90,220)))
        elif i==2: feature_phone(c,x,620,350,t,1,'FEATURE')
        else: pbank(c,x,790,170)
        c.restore(); chip(c,l,x,900,k,YEL if i<3 else WHITE,INK,34)
@scene('अब')
def s_funnel(c,t,s):
    stage(c,t,ORG); b=s.w('पूरे')-.3; fphone(c,470,520,640,t,glow=YEL); tag(c,'₹251',470,900,420,pr(t,s.w('दो')-.2,.35),YEL); arrow_line(c,760,1080,520,pr(t,b-.3,.6),WHITE,12)
    k=pr(t,b,.4)
    if k>0: tv(c,1420,560,560,t); smartphone(c,1250,720,300,t,screen_text([('₹4,999',.08,WHITE,'xb')],(40,90,220))); pbank(c,1640,860,130); chip(c,'POORA DAAM',1420,960,k,WHITE,INK,48)
    chip(c,'NAAM BANA',470,120,pr(t,s.w('नाम')-.1,.4),WHITE,INK,42); chip(c,'SAAMAAN BIKA',1420,120,pr(t,s.w('सामान')-.1,.4),YEL,INK,42)
@scene('और')
def s_50k(c,t,s):
    a=s.w('पचास')-.2; u=s.w('ceo')-.2
    if t<u: black_slide(c,'SABSE BADA TWIST',t,s.t0,90); return
    stage(c,t,GRD); e=eio(pr(t,a,1.1))
    for i,x in enumerate((130,300,1620,1790)): coin_stack(c,x,1000,int((46-(i%2)*10)*e),84)
    for i in range(7):
        if t>a: note(c,560+i*135,930-(i%2)*30,230,'₹',-10+i*4,a=e)
    head(c,'SARKAR SE MADAD MAANGI',pr(t,u,.4),140,64); big_number(c,'₹50,000 CR' if t>a else 'KITNI?',W/2,520,pr(t,a if t>a else s.w('कितनी')-.2,.35),YEL,190); chip(c,'75 CRORE LOGON KE LIYE',W/2,700,pr(t,s.w('पचहत्तर')-.2,.4),WHITE,INK,48)
@scene('जो')
def s_irony(c,t,s):
    stage(c,t,RDD); b=s.w('पचहत्तर')-.3; k=eo(pr(t,s.t0,.4)); c.drawCircle(430,640,44*k,P(WHITE)); text(c,'25 LAKH',430,510,'xb',80,WHITE,a=k); chip(c,'NAHI DE PAAYI',430,790,pr(t,s.w('नहीं')-.2,.4),RED,WHITE,40)
    e=eo(pr(t,b,.8))
    if e>0: c.drawCircle(1290,560,430*e,grad_paint(900,150,1700,960,[YEL,SAF])); text(c,'75 CRORE',1290,570,'xb',130,INK,a=e); text(c,'KI BAAT',1290,660,'xb',56,INK,a=e)
@scene('इसके')
def s_slow(c,t,s):
    stage(c,t,TEA); u=s.w('जुलाई')-.25
    if t<u: head(c,'KHABREIN DHEEMI HOTI GAYIN...',pr(t,s.t0,.4),480,84)
    head(c,'JULY 2016 · COMPANY KA DAAVA',pr(t,s.w('जुलाई')-.2,.4),150,56); big_number(c,'5,000',560,500,pr(t,s.w('पाँच')-.2,.4),GREEN,190,'PAHUNCHA DIYE'); big_number(c,'65,000',1360,500,pr(t,s.w('पैंसठ')-.2,.4),YEL,190,'AUR AA RAHE HAIN'); x=lerp(-300,1100,cl((t-s.t0)/8)); truck(c,x,890,1.6,t,False)
@scene('नवंबर')
def s_nov(c,t,s):
    stage(c,t,VIOL); q=s.w('लेकिन')-.2; head(c,'NOVEMBER 2016: FREEDOM 251 KAHAN HAI?',pr(t,s.t0+.2,.4),140,62,YEL); kc=pr(t,s.w('company')-.4,.4)
    if kc<1: fphone(c,W/2,590,700,t,screen_text([('?',.5,YEL,'xb')],(50,30,120)),a=1-kc,deg=8*math.sin(t))
    e=panel(c,360,240,1200,640,kc,WHITE)
    for i,(l,v,tk) in enumerate((('DISTRIBUTOR','230','distributor'),('PRODUCTS SOLD','1,50,000','sale'),('FREEDOM 251','...','लेकिन'))):
        k=eo(pr(t,s.w(tk)-.2,.4)); y=390+i*180; text(c,l,430,y,'xb',56,INK if i<2 else RED,a=k*e,align='l'); text(c,v,1490,y,'xb',70,GRN if i<2 else RED,a=k*e,align='r')
        if i<2: c.drawLine(430,y+60,1490,y+60,S((215,218,230),3,e))
    chip(c,'EK SHABD NAHI',W/2,960,pr(t,s.w('शब्द')-.2,.35),RED,WHITE,48)
@scene('दिसंबर')
def s_dec(c,t,s):
    a=s.w('तब')-.2
    if t<s.w('सत्तर')-.25: stage(c,t,BLU); cal(c,W/2,500,560,'2016','DEC',pr(t,s.t0,.35)); chip(c,'COMPANY KA NAYA DAAVA',W/2,930,pr(t,s.w('दावा')-.2,.35),WHITE,INK,48); return
    if t<a: stage(c,t,BLU); big_number(c,'70,000',W/2,500,pr(t,s.w('सत्तर')-.2,.4),YEL,290,'PHONE DE DIYE · COMPANY KA DAAVA'); chip(c,'CHALO, MAAN LIYA',W/2,830,pr(t,s.w('चलो')-.1,.4),WHITE,INK,48); return
    stage(c,t,NIG,(140,170,255),False); k=pr(t,a,1.4); b=s.w('सिर्फ़')-.2
    for j in range(20):
        for i in range(50):
            if ((i*7+j*13)%50)/50<k: hot=(i==25 and j==9 and t>b); person(c,140+i*33.5,260+j*36,(17 if not hot else 40),YEL if hot else (92,120,230))
    head(c,'1,000 LOG · 1 PHONE',pr(t,b,.4),150,100,YEL,YEL)
@scene('फ़रवरी')
def s_court(c,t,s):
    stage(c,t,GOLD); c.drawLine(300,360,lerp(300,1620,eo(pr(t,s.t0,1.2))),360,S(WHITE,8))
    for i,(d,l1,l2,tk) in enumerate((('FEB 2017','DISTRIBUTOR KI','SHIKAYAT','शिकायत'),('FEB 2017','MD','GIRAFTAAR','गिरफ़्तार'),('MAY 2017','HIGH COURT SE','ZAMAANAT','high'),('COURT','DONO PAKSH MEIN','SAMJHAUTA','समझौता'))):
        k=pr(t,s.w(tk)-.3,.4); x=310+i*433
        if k<=0: continue
        c.drawCircle(x,360,24*eo(k),P(YEL)); chip(c,d,x,270,k,WHITE,INK,32); e=panel(c,x-195,430,390,200,k,WHITE); text(c,l1,x,510,'b',30,(90,90,110),a=e,maxw=350); text(c,l2,x,578,'xb',44,INK if i!=1 else RED,a=e,maxw=350)
    if t>s.w('high')-.4: gavel(c,W/2,860,1.5,t,pr(t,s.w('high')-.2,.6))
@scene('उसी')
def s_side(c,t,s):
    stage(c,t,BLU); head(c,'MD KA PAKSH · 2017',pr(t,s.t0,.4),170,64); cal(c,W/2,600,520,'USI SAAL','2017',pr(t,s.t0,.35)*(t<s.w('supplier')-.3))
    for i,(l1,l2,tk) in enumerate((('SUPPLIER NE','DHOKHA DIYA','supplier'),('SARKAR SAATH DE TO','PHONE DE SAKTA HOON','सरकार'))):
        k=pr(t,s.w(tk)-.3,.45); y=280+i*310; e=panel(c,360,y,1200,250,k,WHITE)
        if k>0: c.drawRect(skia.Rect.MakeXYWH(360,y+30,14,190),P(SAF,e)); text(c,l1,430,y+105,'b',44,(90,90,120),a=e,align='l'); text(c,l2,430,y+185,'xb',66,INK,a=e,align='l')
@scene('वो')
def s_gone(c,t,s):
    stage(c,t,NIG,(140,170,255),False); a=s.t0+.3; dissolve(c,W/2,520,800,pr(t,a,1.9),t); text(c,'PHIR KABHI NAHI AAYA',W/2,1000,'xb',72,WHITE,a=eo(pr(t,s.w('कभी')-.2,.5)))
@scene('तो')
def s_why(c,t,s):
    stage(c,t,ORG); crowd(c,t,600,1060,1); a=s.w('दाम')-.2
    if t<a: head(c,'7 CRORE LOG KAISE MAAN GAYE?',pr(t,s.t0,.4),320,84)
    else: tag(c,'₹251',W/2,270,560,pr(t,a,.35),YEL); chip(c,'ITNA SASTA KI SAWAAL HI NAHI POOCHA',W/2,490,pr(t,s.w('सवाल')-.2,.4),WHITE,INK,46)
@scene('और')
def s_lesson(c,t,s):
    stage(c,t,VIOL); a=s.w('इसका')-.2; hd=s.w('हद')-.25
    if t<hd: head(c,'IS KAHANI KA SABAK',pr(t,s.t0,.4),500,130,YEL,YEL); chip(c,'SABSE KAAM KI BAAT',W/2,640,pr(t,s.w('सबक')-.3,.4),WHITE,INK,48); return
    if t<a: head(c,'BAHUT ZYADA SASTA?',pr(t,s.w('हद')-.2,.4),260,96,WHITE); tag(c,'SASTA!',W/2,560,700,pr(t,s.w('सस्ती')-.3,.4),YEL); chip(c,'BAS EK SAWAAL',W/2,890,pr(t,s.w('एक')-.2,.4),WHITE,INK,56)
    else: head(c,'BAAKI PAISA',pr(t,a,.4),470,170,WHITE); head(c,'KAUN DE RAHA HAI?',pr(t,a+.35,.4),660,170,YEL,YEL)
@scene('जवाब')
def s_ans(c,t,s):
    stage(c,t,GRD); b=s.w('जवाब',2)-.2
    for i,(l,r,tt,col) in enumerate((('JAWAAB MILA','BUSINESS',s.t0,GRN),('JAWAAB NAHI MILA','FREEDOM 251',b,RED))):
        k=pr(t,tt,.4); x=130+i*860; e=panel(c,x,240,800,600,k,WHITE)
        if k>0: tick(c,x+400,400,95,i==0,k); text(c,l,x+400,610,'b',44,(90,90,110),a=e); text(c,r,x+400,725,'xb',88,col,a=eo(pr(t,tt+.7,.4)),maxw=720)
@scene('सच')
def s_end(c,t,s):
    stage(c,t,ORG); a=s.w('oops')-.7
    if t<a:
        photo(c,'front_back',530,520,800,pr(t,s.t0,.5),-4); text(c,'AAPNE BOOK',1410,400,'xb',100,WHITE,a=eo(pr(t,s.t0+.3,.4)),maxw=760); text(c,'KIYA THA?',1410,520,'xb',110,YEL,a=eo(pr(t,s.t0+.6,.4)),glow=YEL); chip(c,'COMMENT MEIN LIKHO',1410,690,pr(t,s.w('comment')-.2,.4),WHITE,INK,46)
    else: text(c,'OOPS',W/2,470,'xb',260,WHITE,a=eo(pr(t,a,.4)),glow=YEL); text(c,'MY BUSINESS',W/2,610,'xb',110,YEL,a=eo(pr(t,a+.2,.4)),track=6); chip(c,'SUBSCRIBE',W/2,790,pr(t,s.w('subscribe')-.3,.35),RED,WHITE,64)
# ------------------------------------------------------------ timeline
CUTS=[]; _i=0
for a,n,fn in SCENES:
    if fn is s_white: _i=find('reporters',_i)+1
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
