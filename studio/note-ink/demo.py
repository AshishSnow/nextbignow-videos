import sys,subprocess; from toon import *; import toon; W,H=1920,1080
cl=lambda x,a=0,b=1:max(a,min(b,x)); eo=lambda x:1-(1-cl(x))**3; eio=lambda x:(lambda u:u*u*(3-2*u))(cl(x)); lerp=lambda a,b,u:a+(b-a)*u
def back(x): x=cl(x); return 1+2.7*(x-1)**3+1.7*(x-1)**2
def cam(z,x=.5,y=.5): cx,cy=x*W,y*H; toon.c.translate(W/2,H/2); toon.c.scale(z,z); toon.c.translate(-cl(cx,W/2/z,W-W/2/z),-cl(cy,H/2/z,H-H/2/z))
def s1(t):
    c=toon.c; c.save(); cam(1.0+.05*t/3.6,.5,.5); grad((250,206,150),(236,170,130)); 
    for i in range(12): c.drawRect(R(i*180,0,90,800),FL((255,255,255),34))
    box(1180,110,460,430,(120,200,236),14,sh=False); c.save(); c.clipRect(R(1187,117,446,416)); sun(1410,430,330,(255,240,170),255); c.drawCircle(1410,470-60*eo(t/2),92,FL((255,206,70))); c.drawCircle(1410,470-60*eo(t/2),92,ln(9)); shp(sm([(1150,560),(1250,440),(1400,490),(1520,420),(1680,560)]),(110,180,96),9); c.restore(); c.drawLine(1410,110,1410,540,ln(12)); c.drawLine(1180,325,1640,325,ln(12)); [shp(sm([(x,80),(x+a*150,90),(x+a*110,330),(x+a*160,590),(x,590)]),(220,76,66),10) for x,a in((1150,1),(1670,-1))]
    c.drawRect(R(-10,830,1940,260),FL((168,108,74))); c.drawLine(0,830,1920,830,ln(10)); [c.drawLine(0,900+i*70,1920,900+i*70,ln(4,(120,74,52))) for i in range(3)]
    box(110,470,90,470,(140,84,54),11,16); box(160,720,1080,220,(170,104,66),11,20); box(210,620,1040,150,(250,246,236),11,50); shp(sm([(230,640),(260,560),(420,540),(470,600),(440,680),(260,690)]),(255,255,255),10)
    u=t-.5; j=(-34*abs(math.sin(u*7))*(1-cl((u-.4)/1.6)) if u>.4 else 0); g=u>.4
    person('raju',660,1008+j,.62,t,'rupee' if t>1.7 else 'big' if g else 'dot',(.7,.1),-.5 if g else .2,'open' if g else 'flat',((-250,1000),(300,860)) if not g else ((-300,640),(300,860)),legs=False,blink=None if g else (t<.35 or None),tilt=-4 if not g else 0)
    shp(sm([(300,900),(340,760),(640,730),(960,745),(1220,770),(1250,930),(1180,960),(340,960)]),(82,142,204),11); [c.drawPath(sm([(480+i*230,770),(500+i*230,850),(480+i*230,940)],False),ln(6,(50,96,150))) for i in range(3)]
    k=back((t-.35)/.35)
    if t>.35:
        c.save(); c.translate(960+(5*math.sin(t*60) if t<1. else 0),440); c.rotate(7); c.scale(k,k); box(-120,-210,240,420,(44,42,52),12,34,False); box(-100,-184,200,368,(246,250,244),6,14,False); text('BANK',0,-118,34,(60,110,190)); text('Aaya',0,-62,30,IN,'Medium'); text('+₹1',0,16,72,(30,140,70)); text('CRORE',0,76,50,(30,140,70)); c.drawCircle(0,136,24,FL((60,170,90))); c.drawPath(poly((-10,136),(-2,146),(12,124),(-2,142)),ln(6,(255,255,255))); c.restore()
    if t>1.7:
        for i in range(22): v=(t-1.7)*1.1-(i%6)*.12; 0<v<1.3 and note((i*337%1900),-60+1150*v,40*math.sin(t*3+i),.62)
    c.restore(); place('Subah 7 baje',t,.1); caption('Subah 7 baje. Sabke account mein 1 crore.' if t<2 else 'Ab Raju kaam par kyun jaaye?')
def town(k=.35):
    for x,w,h,col in((-40,330,560,(236,150,120)),(290,280,480,(240,204,130)),(1350,300,520,(150,190,204)),(1640,320,600,(226,150,150))):
        q=fog(col,k,(236,226,206)); I=fog(IN,k); c=toon.c; p=R(x,830-h,w,h); c.drawRect(p,FL(q)); c.drawRect(p,ln(8,I)); [(c.drawRect(R(x+w*a,850-h+r*150,w*.2,90),FL(fog((120,170,196),k))),c.drawRect(R(x+w*a,850-h+r*150,w*.2,90),ln(6,I))) for a in(.15,.62) for r in range(3)]
PR=((0,'₹100',(40,110,60)),(1.0,'₹500',(200,120,20)),(1.75,'₹800',(214,80,30)),(2.5,'₹1,000',(200,30,40)))
def s2(t):
    c=toon.c; c.save(); sh=next((cl(1-(t-a)/.25) for a,_,_ in PR[::-1] if t>=a),0)*7*math.sin(t*70) if t>.9 else 0; c.translate(sh,0); cam(1.02+.05*t/4,.56,.5); grad((110,196,232),(250,232,196)); town()
    c.drawRect(R(-10,826,1940,270),FL((196,184,170))); c.drawLine(0,826,1920,826,ln(9)); box(980,150,900,700,(250,226,176),13); box(950,120,960,70,(150,92,60),12)
    box(1010,330,840,330,(120,80,60),11,sh=False); [c.drawLine(1010,y,1850,y,ln(16,(170,110,74))) for y in(440,550)]; [bread(1090+i*170,y-40,.34,(-4 if i%2 else 5),16) for y in(440,550) for i in range(5) if not(y==550 and i>1)]
    for i in range(10): a=960+i*95; shp(poly((a,196),(a+95,196),(a+106,320),(a-8+2*0,320)),(222,62,54) if i%2 else (252,248,238),9,-6,-6)
    person('chacha',1560,935,.50,t,'dot',(-.8,0),.45 if t>.9 else .1,'grin' if t>.9 else 'smile',((-330,700),(230,1010)),legs=False)
    box(1010,756,850,300,(176,112,72),13); box(990,730,890,44,(212,148,98),12); [c.drawLine(1010+i*170,790,1010+i*170,1050,ln(5,(120,74,50))) for i in range(1,5)]
    i=max(j for j,q in enumerate(PR) if t>=q[0]); a,s,col=PR[i]; f=abs(math.cos(math.pi*cl((t-a)/.28))) if i and t-a<.14 else (abs(math.cos(math.pi*cl((t-a)/.28))) if i else 1); c.save(); c.translate(1250,872); c.rotate(-3); c.scale(1+.12*cl(1-(t-a)/.3),max(.05,f)); box(-190,-96,380,192,(255,252,240),12,14); text('1 BREAD',0,-34,40,IN); text(s,0,52,84,col,mw=340); c.restore()
    X=[(830,'raju'),(600,'aunty'),(390,'uncle'),(190,'girl'),(10,'boy')]
    for n,(x,k) in reversed(list(enumerate(X))):
        up=(n==1 and .9<t<1.75) or (n==2 and 1.65<t<2.5) or (n==3 and t>2.4); h=-20*abs(math.sin(t*6+n)) if up else 0
        def cash(): bundle(0,1040,3,1.1); bundle(20,985,-4,1.05); n%2==0 and bundle(-6,930,4,1.)
        person(k,x,1050+h+(n%2)*14,.44 if n else .50,t+n,'big' if n==0 or up else 'dot',(.8,0),-.6 if up or n==0 else 0,'drool' if n==0 else 'open' if up else 'smile',((-150,1030),(300,560)) if up else ((-150,1040),(150,1040)),front=cash,talk=up,sweat=n==0 and t>1.6)
    if .95<t<1.75: speech('Main ₹500 dungi!',560,330,42,(20,80),k=back((t-.95)/.2))
    if 1.7<t<2.5: speech('Mere ₹800!',390,330,52,(0,80),k=back((t-1.7)/.2))
    if t>2.45: speech('Poore ₹1,000!',380,320,54,(-140,90),(255,226,70),k=back((t-2.45)/.2))
    c.restore(); caption('Kal tak ek bread, 100 rupaye.' if t<1 else 'Aunty boli, main 500 dungi.' if t<1.75 else 'Uncle bole, mere 800.' if t<2.5 else 'Chacha ne board palat diya. Ek bread, 1,000!')
def barrow(x,y,s,full,r=0,w=0):
    c=toon.c; c.save(); c.translate(x,y); c.rotate(r); c.scale(s,s); limb([(-430,-250),(-180,-170),(210,-70)],26,(190,126,76),8); limb([(-120,-150),(-140,0)],22,(150,96,60),8)
    if full: [bundle(-150+i*100+(j%2)*30,-330-j*56,(-1)**(i+j)*4,.8) for j in range(4) for i in range(4-j)]
    shp(sm([(-250,-320),(230,-320),(150,-150),(-150,-150)],True) if 0 else poly((-260,-320),(250,-320),(150,-140),(-160,-140)),(214,58,50),11); c.drawCircle(225,-62,62,FL((60,56,68))); c.drawCircle(225,-62,62,ln(10)); [c.drawLine(225-46*math.cos(w+a),-62-46*math.sin(w+a),225+46*math.cos(w+a),-62+46*math.sin(w+a),ln(8,(200,190,180))) for a in(0,math.pi/2)]; c.restore()
def s3(t):
    c=toon.c; c.save(); cam(1.03+.04*t/3.8,.5,.5); grad((120,132,150),(240,206,160),(206,186,170))
    for x,w,h,col in((-60,330,620,(190,150,120)),(270,300,520,(166,146,136)),(570,300,640,(200,170,130)),(1180,330,560,(170,140,130)),(1500,460,660,(196,150,116))):
        k=.28; q=fog(col,k); I=fog(IN,.2); y=830; p=poly((x,y),(x,y-h*.68),(x+w*.12,y-h*.68),(x+w*.12,y-h*.80),(x+w*.28,y-h*.80),(x+w*.28,y-h*.92),(x+w*.72,y-h*.92),(x+w*.72,y-h*.80),(x+w*.88,y-h*.80),(x+w*.88,y-h*.68),(x+w,y-h*.68),(x+w,y)); shp(p,q,9,-16,-10); [box(x+w*a,y-h*.60+r*120,w*.18,78,fog((250,220,140),.1),6,sh=False) for a in(.14,.42,.70) for r in range(3)]
    box(1540,470,340,360,(110,74,60),11); box(1520,410,380,72,(60,96,76),11); text('BÄCKEREI',1710,462,48,(252,240,206)); box(1580,520,150,170,(255,226,150),8,sh=False); [bread(1656,600+i*60,.28,4,18) for i in(0,1)]; box(1760,540,100,290,(80,54,46),8)
    c.drawRect(R(-10,826,1940,270),FL((176,160,148))); c.drawLine(0,826,1920,826,ln(9)); [c.drawOval(R(i*130-60+(j%2)*60,850+j*62,110,40),ln(4,(140,124,114))) for i in range(17) for j in range(4)]
    dump=1.25; run=max(0,t-1.9)
    if t<dump: person('thief',540,1030,.52,t,'big',(.9,0),.5,'grin',((105,915),(280,965)),tilt=6); barrow(880,1030,.95,True)
    else:
        u=eo((t-dump)/.35)
        for i in range(16): a=i*2.4; bundle(900+u*(i%6-2.5)*105,1040-60*(i//6)-240*math.sin(math.pi*cl((t-dump)/.5))*(i%3+1)/3,(i*37%60-30)*(1-u*.8),.9)
        x=560+1150*run*(.7+run*.4)
        if t<1.9: person('thief',560,1030,.52,t,'big',(.9,0),.5,'grin',((105,915),(280,965)),tilt=-6); barrow(880,1030-150*math.sin(math.pi*cl((t-dump)/.6)),.95,False,-28*math.sin(math.pi*cl((t-dump)/.6)))
        else: person('thief',x,1030,.52,t,'big',(-.8,0),.5,'grin',((105,915),(280,965)),walk=t*2.6,tilt=8); barrow(x+340,1030,.95,False,-4,t*14); [c.drawOval(R(x-260-i*70-20*math.sin(t*20+i),960+i*10,90-i*16,50-i*8),FL((250,244,230),200-i*50)) for i in range(3)]
        for i in range(7): v=(t-dump)*.5-(i*.06); 0<v<1 and note(700+i*110+60*math.sin(t*3+i),760-420*math.sin(math.pi*v)*(1+i%3*.2),t*120+i*50,.6)
    if t>2.0: e=eo((t-2.0)/.4); person('uncle',lerp(-200,250,e),1040,.50,t,'big',(.9,0),-.8,'O',((-330,600),(300,600)),walk=t*2 if e<1 else None,sweat=True)
    c.restore(); place('Germany, 1923',t,.1); caption('Note se bhara thela bahar khada tha. Chor aaya.' if t<1.3 else 'Note wahin phenk diye. Thela le gaya!')
def s4(t):
    c=toon.c; c.save(); cam(1.02+.10*eio(t/3.8),.60,.52); grad((186,222,206),(150,200,186)); [c.drawCircle(80+i*160+(j%2)*80,80+j*150,16,FL((255,255,255),70)) for i in range(13) for j in range(6)]
    c.drawRect(R(-10,850,1940,240),FL((196,130,92))); c.drawLine(0,850,1920,850,ln(10)); box(880,110,860,880,(92,132,168),14,18); box(930,160,760,780,(44,52,70),9,6,False); [c.drawLine(930,y,1690,y,ln(16,(120,160,192))) for y in(420,690)]
    [box(960+(i%2)*10,372-i*44,300,46,col,8,14) for i,col in enumerate(((214,60,70),(250,180,60),(120,90,180)))]; [box(1370,372-i*44,280,46,col,8,14) for i,col in enumerate(((60,150,130),(236,120,150),(80,130,200)))]
    [box(980,642-i*40,240,42,col,8,14) for i,col in enumerate(((236,210,170),(190,90,60)))]
    k=eio((t-1.0)/2.2); v=10000-581*k; s=1-.30*k; c.save(); c.translate(1470,662); c.scale(s,s); [bundle((-60 if i%2 else 60),-20-(i//2)*58,(-1)**i*3,1.0) for i in range(6)]; c.restore()
    if k>0:
        for i in range(14): u=(t*.9+i*.21)%1; c.drawCircle(1470+(i%7-3)*34+30*math.sin(t*2+i),560-190*u,(9-6*u),FL((190,240,150),230*(1-u)*min(1,k*4)))
    [ (shp(poly((x,100),(x+a*190,60),(x+a*190,1030),(x,1000)),(112,156,196),13,-10,-8),c.drawCircle(x+a*158,560,17,FL((250,200,80))),c.drawCircle(x+a*158,560,17,ln(8))) for x,a in((880,-1),(1740,1))]
    box(1090,730,440,170,(255,252,240),11,14); text('Taakat',1310,784,38,IN,'Medium'); text('₹'+f'{int(round(v/10)*10):,}',1310,866,82,(40,130,60) if k<.05 else (206,44,44))
    person('aunty',470,1060,.70,t,'big' if t>1.3 else 'dot',(.9,.1),-.8 if t>1.3 else 0,'O' if t>1.5 else 'smile',((-250,1080),(330,760)) if t<1.3 else ((-190,700),(190,700)),sweat=t>1.6)
    if t>1.7: speech('Taala to|laga hua tha!',610,235,46,(-40,70),k=back((t-1.7)/.25))
    c.restore(); caption('Mummy ne almirah mein das hazaar chhupa rakhe hain.' if t<1.3 else 'Chor aaya hi nahi. Phir bhi kareeb 600 ki taakat gayab.')
SC=((s1,3.6),(s2,4.0),(s3,3.8),(s4,4.0)); DUR=sum(d for _,d in SC)
def frame(t,S=None):
    S=S or skia.Surface(W,H); toon.use(S.getCanvas()); toon.c.resetMatrix(); o=0
    for i,(f,d) in enumerate(SC):
        if t<o+d or i==len(SC)-1: f(min(t-o,d)); break
        o+=d
    u=t-o
    if i and u<.22: k=1-eo(u/.22); toon.c.drawRect(R(0,0,W*k,H),FL((255,214,40))); toon.c.drawRect(R(W*k-14,0,14,H),FL(IN))
    brand(); S.flushAndSubmit(); return S.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)
if __name__=='__main__':
    if sys.argv[1]=='still':
        L=[frame(float(a)) for a in sys.argv[3:]]; L=[cv2.cvtColor(a,cv2.COLOR_RGBA2BGR) for a in L]; L=[cv2.resize(a,(960,540),interpolation=cv2.INTER_AREA) for a in L] if len(L)>1 else L
        while len(L)>1 and len(L)%2: L.append(L[0]*0)
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(L[i:i+2]) for i in range(0,len(L),2)]) if len(L)>1 else L[0],[1,93])
    else:
        p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgba','-s',f'{W}x{H}','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','medium','-crf','16','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',sys.argv[2]],stdin=subprocess.PIPE); S=skia.Surface(W,H)
        for i in range(int(DUR*30)): p.stdin.write(frame(i/30,S).tobytes())
        p.stdin.close(); p.wait()
