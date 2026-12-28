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
exec(tail)
