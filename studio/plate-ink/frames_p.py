exec(open('kit_p.py').read())
DAY='day'; SRC=(1500,200)
def A_():
    im=cv2.GaussianBlur(diner(CW,CH),(0,0),3.5)
    im=fig(im,lambda c:boss(c,1560,1400,.98,.4,tilt=5,eyes='big',look=(-.9,.2),brow=-1.,mouth='O',hands=((-220,540),(220,540)),sweat=True),(1,0,2),DAY,SRC,1700)
    im=post(im,lambda c:cloth(c,CW,880,CH))
    im=fig(im,lambda c:gra(c,520,1400,1.0,.7,tilt=-3,eyes='dot',look=(.8,0),brow=.1,mouth='smile',hands=((-250,1060),(330,560))),(2,0,2),DAY,SRC,1700)
    return post(im,lambda c:(stack(c,1560,1040,.66,2),plate_(c,1056,965,1.05),bub(c,'Ek aur.',960,250,104,(-120,120),WH3,1.)))
def B_():
    im=cv2.GaussianBlur(diner(CW,CH,False),(0,0),2.5); L=[]
    im=fig(im,lambda c:boss(c,1056,1190,.78,.4,'boss2',eyes='big',look=(0,.3),brow=-1.,mouth='flat',hands=((-250,1080),(250,1080))),(1,0,2),DAY,SRC,1700)
    for row,(y,s,xs) in enumerate(((1010,.50,(200,600,1512,1912)),(1330,.66,(190,690,1422,1922)))):
        im=post(im,lambda c:cloth(c,CW,1000,CH)) if row==1 else im
        im=fig(im,lambda c:[gra(c,x,y,s,.5+i*.7,('gr2','gr3','gr4','gr5') [i] if row==0 else ('gr','gr4','gr5','gr2')[i],tilt=(-3,2,3,-2)[i],eyes='dot',look=(0,.1),brow=.1,mouth='smile',hands=((-240,1060),(300,600))) for i,x in enumerate(xs)],(2+row,0,2),DAY,SRC,1700)
    return post(im,lambda c:[ (plate_(c,x,1030,.62,'shrimp')) for x in(440,1056,1672)])
if __name__=='__main__':
    which=sys.argv[1:] if 'sys' in globals() else []
    cv2.imwrite('Plate-Style-Frame-A.jpg',done(A_(),'Aur is table par, |company ghaate mein.',''),[1,95]); cv2.imwrite('Plate-Style-Frame-B.jpg',done(B_(),'Aur koi |uth nahi raha.',''),[1,95])
    # YouTube thumbnail
    im=studio((255,150,40),CW,CH,cy=.5); im=fig(im,lambda c:gra(c,500,1810,1.42,.7,tilt=-4,eyes='dot',look=(.9,0),brow=.15,mouth='grin',hands=((-260,1060),(300,520))),(1,0,5),DAY,SRC,1700)
    im=fig(im,lambda c:boss(c,1640,1830,1.42,.4,tilt=5,eyes='big',look=(-.9,.1),brow=-1.,mouth='O',hands=((-235,560),(235,560)),sweat=True),(2,0,5),DAY,SRC,1700); im=post(im,lambda c:(stack(c,1070,1150,1.0,8),crabi(c,1070,830,1.15)))
    im=cv2.resize(im,(W2,H2),interpolation=cv2.INTER_LANCZOS4); s_,s,c=sk(im); TW.use(c); c.scale(W2/1920,W2/1920); out2(c,'p1',970,282,225,(255,226,40),20); pill(c,230,40); s.flushAndSubmit(); cv2.imwrite('Plate-Thumbnail-YouTube.jpg',cv2.cvtColor(s_,cv2.COLOR_RGBA2BGR),[1,94])
    # Instagram cover
    CW,CH=1188,2112; yy,xx=np.mgrid[0:CH,0:CW].astype(np.float32); _F.clear(); im=studio((214,44,70),CW,CH,cy=.5); im=fig(im,lambda c:boss(c,594,2275,1.42,.4,eyes='big',look=(0,.55),brow=-1.,mouth='O',hands=((-235,560),(235,560)),sweat=True),(1,0,5),DAY,SRC,1700)
    im=post(im,lambda c:[(plate_(c,x,1690+o,.86),c.drawCircle(x+120,1775+o,62,P(q)),c.drawCircle(x+120,1775+o,62,TW.ln(11)),T_(n,x+120,1805+o,88,WH3)) for x,o,n,q in((225,0,'1',(50,170,90)),(594,70,'2',(50,170,90)),(963,0,'3',(40,20,40)))])
    im=cv2.resize(im,(1080,1920),interpolation=cv2.INTER_AREA); s_,s,c=sk(im); TW.use(c); out2(c,'p2',540,400,168,WH3,16); out2(c,'p3',540,620,230,(255,226,40),18); pill(c,540,682); s.flushAndSubmit(); cv2.imwrite('Plate-Cover-Instagram.jpg',cv2.cvtColor(s_,cv2.COLOR_RGBA2BGR),[1,94])
