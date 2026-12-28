"""16:9 watercolour sets for the note video. sets_n.py NAME [pct]"""
import sys; src=open('/home/claude/studio/projects/indigo-ink/sets.py').read(); head=src[:src.index('CAMS={}')]; tail=src[src.index('import inspect'):]
exec(head.replace('projects/indigo-ink/p/','projects/note-ink/p/')); SUN=(-9,-14,17)
SD=mat('sd',(246,220,164)); MGO=mat('mgo',(255,168,48)); LV=mat('lv',(96,164,84)); TH=mat('th',(222,176,98)); HR=mat('hr',(222,62,54))
def blob(cx,cy,rx,ry,z,h,m,seed,n=70,idx=1):
    r=np.random.default_rng(seed); p1,p2=r.uniform(0,6.28,2); P_=[]
    for i in range(n): a=2*math.pi*i/n; k=1+.05*math.sin(3*a+p1)+.035*math.sin(5*a+p2); P_.append((cx+rx*k*math.cos(a),cy+ry*k*math.sin(a)))
    V=[(x,y,z) for x,y in P_]+[(cx+(x-cx)*1.03,cy+(y-cy)*1.03,z-h) for x,y in P_]; mesh(V,[tuple(range(n))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)],m).pass_index=idx
def hut(x,y,s,m,rz=0):
    def f():
        box(0,0,1.1,3.0,2.6,2.2,m); cyl((0,0,2.1),(0,0,4.0),2.5,TH,28,.12); box(0,-1.33,.85,.8,.1,1.7,WD2); [ (box(q,-1.33,1.35,.6,.1,.6,WH),box(q,-1.37,1.35,.42,.1,.42,GL)) for q in(-1.0,1.0)]
    return grp(f,(x,y,0),rz,sc=s)
def mango(x,y,z,s=.17): bl(x,y,z,s,MGO); box(x+.02,y,z+s*1.05,.05,.05,.10,LV)
def mtree(x,y,h):
    tree(x,y,h); r=np.random.default_rng(int(x*10+99)); [bl(x+r.uniform(-1.0,1.0)*h/6,y-1.25*h/6-.3,h*.66+r.uniform(-1.0,1.2)*h/6,.17*h/6,MGO) for i in range(12)]
def heli():
    bl(0,0,0,1.25,HR); [bl(.45,-.35,.18,.98,GL)]; cyl((-.9,0,.15),(-4.2,0,.75),.42,HR,18,.13); box(-4.2,0,1.05,.5,.1,1.1,GO); cyl((0,0,1.1),(0,0,1.75),.10,DK,10); box(0,0,1.78,6.6,.26,.07,DK,7); [cyl((-1.1,q,-1.55),(1.3,q,-1.55),.06,DK,8) for q in(-.7,.7)]; [cyl((x,q,-1.55),(x,q*.8,-.8),.05,DK,8) for x in(-.6,.8) for q in(-.7,.7)]
def island():
    box(0,300,-.55,1600,700,.1,SK_).pass_index=2; blob(0,9,15.5,8.2,.0,.5,SD,2); blob(.5,11,12.8,6.0,.06,.1,GN,5)
    [blob(x,y,w,w*.35,1,1.6,GN2,int(w)) for x,y,w in((-62,150,22),(66,170,30))]; [mesh([(x-w,y,0),(x+w,y,0),(x+w*.1,y,h)],[(0,1,2)],GN2) for x,y,w,h in((-62,155,18,13),(72,176,24,17),(58,174,16,10))]
    hut(-9.2,12.6,1.25,CR,10); hut(-4.6,14.6,1.1,W2,-4); hut(9.4,13.2,1.25,PK,-12); mtree(5.6,13.4,5.8); palm(-12.6,9.6,8.0); palm(12.9,9.0,7.2)
    table(2.2,8.3,3.4,1.2,1.0); box(2.2,8.5,1.24,3.2,.5,.34,WD2)
    for i in range(5): mango(1.0+i*.6,7.95,1.28,.22); mango(1.0+i*.6,8.45,1.62,.22)
    [cyl((x,8.9,0),(x,8.9,3.1),.06,WD2,8) for x in(.5,3.9)]; n=7
    for i in range(n): a=.3+3.8*i/n; b=.3+3.8*(i+1)/n; mesh([(a,9.0,3.35),(b,9.0,3.35),(b,7.5,2.75),(a,7.5,2.75)],[(0,1,2,3)],HR if i%2==0 else WH)
    board('b',7.4,7.6,2.1,3.3,1.8); mesh([(-6.6,3.0,.0),(-3.2,3.0,0),(-2.7,3.0,.55),(-7.1,3.0,.55)],[(0,1,2,3)],WD2); 
    [lib_people(f'g{i}',x,y,1.75) for i,(x,y) in enumerate(((-7.0,8.6),(-5.4,7.2),(-3.9,8.9),(-2.4,7.1),(-1.0,8.4),(-.2,6.2),(5.4,6.0),(-8.6,6.3),(8.9,5.4),(4.35,8.3)))]
    grp(heli,(-2.9,9,7.15),-8,sc=.84); P['hh']=[(-2.9,9,6.0),(-2.9,9,7.0)]; return (0,-13.5,5.2),(0,9,3.55),36
BR=mat('br',(226,142,62)); BR2=mat('br2',(250,204,130)); GD2=mat('gd2',(150,214,120))
def bundle(x,y,z,rz,s=1.,k=0):
    def f(): box(0,0,.17,1.5,.72,.34,GD if k%2 else GD2); box(0,0,.17,.34,.74,.36,PA)
    grp(f,(x,y,z),rz,sc=s)
def barrow():
    V=[(-2.0,-1.1,1.25),(1.75,-1.1,1.25),(1.75,1.1,1.25),(-2.0,1.1,1.25),(-2.6,-1.5,2.75),(2.75,-1.5,2.75),(2.75,1.5,2.75),(-2.6,1.5,2.75)]; mesh(V,[(3,2,1,0),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],HR); [cyl((-2.65,q,2.75),(2.8,q,2.75),.08,WD2,10) for q in(-1.5,1.5)]
    cyl((2.75,-.16,.72),(2.75,.16,.72),.74,DK,36); cyl((2.75,-.19,.72),(2.75,.19,.72),.46,PA,30); cyl((2.75,-.22,.72),(2.75,.22,.72),.13,DK,16)
    for q in(-.95,.95): cyl((2.75,q*.25,.72),(-1.6,q,1.25),.10,WD,10); cyl((-1.6,q,1.25),(-4.6,q*1.1,2.2),.12,WD,10); cyl((-4.6,q*1.1,2.2),(-5.2,q*1.12,2.3),.17,DK,12); cyl((-1.7,q,1.25),(-1.9,q,.05),.10,WD2,10)
    r=np.random.default_rng(4); k=0
    for lv,(n,w) in enumerate(((5,2.3),(5,2.25),(4,1.95),(4,1.6),(3,1.15),(2,.6),(1,0))):
        for i in range(n):
            for y in((-.95,-.1) if lv<3 else(-.65,.1) if lv<5 else(-.3,)): k+=1; bundle((i-(n-1)/2)*(2*w/max(1,n-1))+r.uniform(-.12,.12),y+r.uniform(-.08,.08),2.55+lv*.37,r.uniform(-16,16),1.0,k)
    [bundle(x,y,0,a,1.,i) for i,(x,y,a) in enumerate(((-3.3,-1.6,20),(.4,-1.9,-14),(4.3,-1.2,28)))]; return (0,-15,5.2),(-.6,0,2.6),46
def loaf():
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=64,ring_count=32,location=(0,0,.95)) if 0 else None
    V=[];F=[];n=40;m=28
    for i in range(n+1):
        u=-1+2*i/n; r=max(.02,(1-abs(u)**3.2)**.5)
        for j in range(m): a=2*math.pi*j/m; V.append((2.5*u,1.15*r*math.cos(a),1.0+(1.05 if math.sin(a)>0 else .85)*r*math.sin(a)))
    F=[(i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j) for i in range(n) for j in range(m)]; mesh(V,F,BR,True)
    for q in(-1.5,-.5,.5,1.5):
        P_=[(q-.42+.84*t,-.95+1.0*t,0) for t in np.linspace(0,1,9)]; W_=[]
        for sgn in(-1,1):
            for t,(x,y,_) in zip(np.linspace(0,1,9),P_): x2=x+sgn*.17*math.sin(math.pi*t); r=(1-abs(x2/2.5)**3.2)**.5; c_=min(.999,abs(y)/(1.15*r)); W_.append((x2,y-.02,1.0+1.05*r*math.sqrt(1-c_*c_)+.05))
        mesh(W_,[(i,i+1,i+10,i+9) for i in range(8)],BR2)
    return (0,-9,4.2),(0,0,.95),52

EMW=mat('emw',(255,226,140)); EMB=mat('emb',(255,240,190)); DW=mat('dw',(120,74,52)); IW=mat('iw',(206,132,78))
C1=mat('c1',(238,122,96)); C2=mat('c2',(250,190,84)); C3=mat('c3',(96,176,190)); C4=mat('c4',(170,120,196)); C5=mat('c5',(232,214,176)); PV=mat('pv',(176,150,140)); PV2=mat('pv2',(140,116,116)); RF=mat('rf',(168,74,58))
def em(o,k=4000): o.pass_index=k; return o
def LT(n,x,y,z): P['L_'+n]=[(x,y,z)]
def loafs(x,y,z,s=.3,rz=0):
    def f():
        V=[];n=14;m=12
        for i in range(n+1):
            u=-1+2*i/n; r=max(.02,(1-abs(u)**3)**.5); V+=[(1.5*u,.75*r*math.cos(2*math.pi*j/m),.6+.65*r*math.sin(2*math.pi*j/m)) for j in range(m)]
        mesh(V,[(i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j) for i in range(n) for j in range(m)],BR,True).pass_index=4200; [box(q,-.55,.95,.16,.5,.10,BR2,35).__setattr__('pass_index',4201) for q in(-.7,0,.7)]
    grp(f,(x,y,z),rz,sc=s)
def win(x,y,z,w,h,lit=True,fr=WH):
    box(x,y,z,w+.24,.10,h+.24,fr); o=box(x,y-.06,z,w,.06,h,EMW if lit else GL); lit and em(o); box(x,y-.10,z,.07,.06,h,fr); box(x,y-.10,z,w,.06,.07,fr); box(x,y-.16,z-h/2-.16,w+.4,.3,.10,fr)
def lamp(x,y,h=4.2,n='l'):
    cyl((x,y,0),(x,y,.5),.16,DK,10,.10); cyl((x,y,.4),(x,y,h),.06,DK,10); cyl((x,y,h),(x,y,h+.12),.22,DK,8); em(cyl((x,y,h+.12),(x,y,h+.72),.17,EMB,8,.25)); cyl((x,y,h+.72),(x,y,h+1.05),.34,DK,8,.04); LT(n,x,y,h+.4)
def bulbs(a,b,n,sag,k):
    q=[(a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u,a[2]+(b[2]-a[2])*u-sag*4*u*(1-u)) for u in np.linspace(0,1,n)]; [cyl(q[i],q[i+1],.022,DK,6) for i in range(n-1)]
    for i in range(1,n-1): x,y,z=q[i]; em(cyl((x,y,z-.05),(x,y,z-.27),.05,EMB,8,.12)); LT(f'b{k}_{i}',x,y,z-.2)
def house(x,y,w,h,m,seed,flat=True):
    r=np.random.default_rng(seed); box(x,y+2,h/2,w,4,h,m); box(x,y+1.9,h+.1,w+.4,4.3,.25,WH if flat else RF); nx=max(2,int(w/1.9))
    for fz in range(1,int(h/2.6)): [win(x-w/2+w*(i+.5)/nx,y-.05,fz*2.6+1.0,.85,1.15,r.random()<.62) for i in range(nx)]
    [box(x-w/2+w*(i+.5)/nx,y-.5,2.9,1.3,.9,.08,RF) for i in range(nx) if i%2==0]; box(x+w*.2,y-.05,1.1,1.1,.12,2.2,DW); (win(x-w*.22,y-.05,1.5,1.1,1.1,True) if w>3.5 else None)
def gully():
    box(0,60,-.05,300,200,.1,PV).pass_index=1; [box(0,q,.008,60,.05,.02,PV2).__setattr__('pass_index',1) for q in np.arange(-6,9,1.5)]; [box(q*2.1+(j%2)*1.05,-6+j*1.5+.75,.008,.05,1.5,.02,PV2).__setattr__('pass_index',1) for q in range(-12,13) for j in range(10)]
    house(-11.4,11,5.2,8.4,C1,1); house(-6.3,12.0,4.4,6.6,C2,2); house(-1.9,12.6,4.0,9.0,C3,3); house(12.8,11.5,5.0,8.0,C4,4); house(4.9,13.6,8.6,8.6,C5,9)
    for x,y,h in((-17.5,18,8),(19,18,9)): tree(x,y,h)
    # shop
    X=5.1; Y=8.2; w=7.4; box(X,Y+2.6,2.0,w,.2,4.0,IW).pass_index=4100; [box(X+q*w/2,Y+1.3,2.0,.28,2.8,4.0,C2) for q in(-1,1)]; box(X,Y+1.3,4.1,w+.5,3.0,.3,C2)
    for z in(1.75,2.55): box(X-1.2,Y+2.25,z,4.5,.55,.10,WD); [loafs(X-3.0+i*.9,Y+2.1,z+.05,.27,[-6,5][i%2]) for i in range(5 if z>2 else 5)]
    n=9
    for i in range(n): a=X-w/2-.3+(w+.6)*i/n; b=X-w/2-.3+(w+.6)*(i+1)/n; mesh([(a,Y+.1,4.0),(b,Y+.1,4.0),(b,Y-1.7,3.25),(a,Y-1.7,3.25)],[(0,1,2,3)],HR if i%2==0 else WH); mesh([(a,Y-1.7,3.25),(b,Y-1.7,3.25),((a+b)/2,Y-1.72,2.95)],[(0,1,2)],HR if i%2==0 else WH)
    box(X,Y-.3,.62,w,.9,1.24,WD); box(X,Y-.35,1.28,w+.3,1.15,.12,WD2); [box(X-w/2+w*i/7,Y-.78,.62,.07,.04,1.1,WD2) for i in range(1,7)]
    panel('b',X-1.6,Y-.98,.78,2.7,1.25,WD2); panel('s',X,Y-1.0,4.75,5.6,1.05,WD2,0,PA)
    for i,x in enumerate((X-2.3,X,X+2.3)): cyl((x,Y+.7,3.9),(x,Y+.7,3.45),.02,DK,6); em(cyl((x,Y+.7,3.45),(x,Y+.7,3.18),.07,EMB,10,.16)); LT(f's{i}',x,Y+.7,3.2)
    lib_people('ch',X+1.75,Y+.75,2.25,.62); [lib_people(f'g{i}',x,y,1.8) for i,(x,y) in enumerate(((.7,6.3),(-.75,6.1),(-2.1,6.4),(-3.5,6.15),(-4.9,6.45),(-6.3,6.2),(-7.8,6.5),(-9.3,6.1),(-10.8,6.5)))]
    lamp(-8.4,4.6,4.3,'m'); bulbs((-13,8.5,6.6),(1.4,7.2,5.6),13,1.0,0); bulbs((1.4,7.2,5.6),(13,8.0,6.6),10,.5,1)
    [bundle(x,y,0,a,.42,i) for i,(x,y,a) in enumerate(((-3.0,3.6,20),(-2.3,3.2,-14),(3.0,3.4,28)))]; return (0,-12.5,3.5),(0,8,3.35),33
def gullyk():
    global loafs; loafs=lambda *a,**k:None; return gully()
def gab(x,y,w,h,m,seed,shop=False):
    r=np.random.default_rng(seed); box(x,y+3,h/2,w,6,h,m); st=3
    for i in range(st): a=w*(1-(i+1)*.27); box(x,y+.3,h+.45+i*.85,a,.6,.9,m); box(x,y+.28,h+.92+i*.85,a+.2,.75,.12,WH)
    mesh([(x-w/2,y+.6,h),(x+w/2,y+.6,h),(x,y+.6,h+2.9),(x-w/2,y+6,h),(x+w/2,y+6,h),(x,y+6,h+2.9)],[(0,1,2),(3,4,5),(0,2,5,3),(1,2,5,4)],RF); win(x,y-.05,h+.75,.7,.9,True); nx=3
    for fz in range(1,int(h/2.5)): [win(x-w/2+w*(i+.5)/nx,y-.05,fz*2.5+1.0,.8,1.35,r.random()<.55) for i in range(nx)]
    if shop:
        em(box(x-.8,y-.06,1.35,2.5,.08,1.5,EMW)); [box(x-.8+q,y-.12,1.35,.1,.08,1.6,DW) for q in(-1.3,-.43,.43,1.3)]; box(x-.8,y-.2,.5,2.8,.4,.14,DW); [loafs(x-1.7+i*.62,y-.32,.55,.17) for i in range(4)]; panel('s',x,y-.3,2.78,w-.2,.92,DW,0,PA); em(box(x+1.35,y-.05,1.1,.95,.1,2.1,EMW)); box(x+1.35,y-.1,1.1,.09,.08,2.1,DW)
    else: box(x,y-.05,1.1,1.05,.12,2.2,DW); [win(x+q*w*.32,y-.05,1.5,.9,1.2,r.random()<.6) for q in(-1,1)]
def berlin():
    box(0,60,-.05,300,200,.1,PV).pass_index=1; r=np.random.default_rng(3)
    for j in range(17):
        for i in range(-16,17): x=i*1.0+(j%2)*.5; y=-6+j*.9; box(x,y,.006,.86,.05,.012,PV2).pass_index=1; box(x+.45,y+.45,.006,.05,.86,.012,PV2).pass_index=1
    for x,w,h,m,sd,sh in((-13.4,4.6,6.6,C4,1,0),(-8.6,4.8,8.0,C1,2,0),(-3.8,4.6,6.4,C5,3,0),(1.1,5.0,7.4,C2,4,1),(6.2,4.9,6.4,C3,5,0),(11.2,4.8,8.4,C1,6,0),(16,4.6,6.8,C2,7,0)): gab(x,11.0,w,h,m,sd,sh)
    lamp(-5.6,7.0,4.0,'m'); lamp(6.1,6.6,4.0,'n')
    LT('sh',.3,10.2,1.6)
    def br(): 
        V=[(-2.0,-1.1,1.25),(1.75,-1.1,1.25),(1.75,1.1,1.25),(-2.0,1.1,1.25),(-2.6,-1.5,2.75),(2.75,-1.5,2.75),(2.75,1.5,2.75),(-2.6,1.5,2.75)]; mesh(V,[(3,2,1,0),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],HR); cyl((2.75,-.16,.72),(2.75,.16,.72),.74,DK,30); cyl((2.75,-.19,.72),(2.75,.19,.72),.46,PA,26); cyl((2.75,-.22,.72),(2.75,.22,.72),.13,DK,12)
        for q in(-.95,.95): cyl((2.75,q*.25,.72),(-1.6,q,1.25),.12,WD,10); cyl((-1.6,q,1.25),(-5.0,q*1.1,2.3),.14,WD,10); cyl((-1.7,q,1.25),(-1.9,q,.25),.12,WD2,10)
    grp(br,(5.2,3.6,.10),0,-4,sc=.52); lib_people('th',2.4,3.5,1.95); q=np.random.default_rng(6)
    k=0
    for lv,(nx,ny) in enumerate(((7,3),(6,2),(4,2),(2,1))):
        for i in range(nx):
            for j in range(ny): k+=1; bundle(-3.3+(i-(nx-1)/2)*.86+q.uniform(-.08,.08),3.6+(j-(ny-1)/2)*.5+q.uniform(-.06,.06),lv*.20,q.uniform(-22,22),.56,k)
    [bundle(x,y,0,a,.52,i) for i,(x,y,a) in enumerate(((-7.0,3.0,30),(.6,2.3,-20),(-6.0,2.0,-10),(.4,4.4,15)))]; lib_people('ow',-7.4,5.2,1.9); lib_people('w1',9.8,8.6,1.75); lib_people('w2',-10.4,7.6,1.75); lib_people('w3',-1.2,9.4,1.75)
    return (0,-11.5,3.0),(0,8,3.45),33
exec(tail)
