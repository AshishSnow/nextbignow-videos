"""real-proportion airport apron. flat passes only. gate.py <out.exr> [w h pct]"""
import bpy,math,sys,json,numpy as np
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view as wv
NAME=sys.argv[1]; PCT=int(sys.argv[2]) if len(sys.argv)>2 else 110; OUT='/home/claude/studio/projects/indigo-ink/p/'+NAME+'.exr'; W,H=1920,1080
bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; g=np.random.default_rng(5); IDX=[0]
def mat(n,c):
    m=bpy.data.materials.get(n)
    if m: return m
    m=bpy.data.materials.new(n); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*[(q/255)**2.2 for q in c],1); b.inputs['Roughness'].default_value=1; b.inputs['Specular IOR Level'].default_value=0; return m
def ob(me,m=None,idx=True,smooth=False):
    if m: me.materials.append(m)
    o=bpy.data.objects.new('o',me); bpy.context.collection.objects.link(o); IDX[0]+=1; o.pass_index=IDX[0]
    if smooth: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    return o
def mesh(V,F,m,smooth=False):
    import bmesh
    me=bpy.data.meshes.new('m'); me.from_pydata([tuple(map(float,v)) for v in V],[],F); b=bmesh.new(); b.from_mesh(me); bmesh.ops.recalc_face_normals(b,faces=b.faces); b.to_mesh(me); b.free(); return ob(me,m,smooth=smooth)
def box(x,y,z,a,b,c,m,rz=0,ry=0):
    V=[(i*a/2,j*b/2,k*c/2) for i in(-1,1) for j in(-1,1) for k in(-1,1)]; o=mesh(V,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],m); o.location=(x,y,z); o.rotation_euler=(0,math.radians(ry),math.radians(rz)); return o
def cyl(p,q,r,m,n=20,r2=None):
    p,q=Vector(p),Vector(q); d=(q-p).normalized(); u=d.orthogonal().normalized(); v=d.cross(u); r2=r if r2 is None else r2; V=[]; 
    for c,R in((p,r),(q,r2)):
        for i in range(n): a=2*math.pi*i/n; V.append(c+R*(math.cos(a)*u+math.sin(a)*v))
    return mesh(V,[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]+[tuple(range(n)),tuple(range(n,2*n))],m,False)
def plate(pts,t,m,ax='z'):
    f=(lambda p,q:(p[0],p[1],q)) if ax=='z' else (lambda p,q:(p[0],q,p[1])); n=len(pts); return mesh([f(p,-t/2) for p in pts]+[f(p,t/2) for p in pts],[tuple(range(n)),tuple(range(n,2*n))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)],m)
WH=mat('wh',(246,243,234)); BL=mat('bl',(58,104,206)); BL2=mat('bl2',(92,152,228)); GL=mat('gl',(58,86,120)); GY=mat('gy',(168,172,178)); DK=mat('dk',(66,62,72)); TY=mat('ty',(52,48,54)); YL=mat('yl',(242,184,60)); OR=mat('or',(236,132,58)); RD=mat('rd',(214,70,52)); CR=mat('cr',(238,214,170)); GN=mat('gn',(118,168,84)); GN2=mat('gn2',(84,140,78)); BR=mat('br',(150,102,66)); AP=mat('ap',(232,222,200)); AP2=mat('ap2',(205,196,182)); LN=mat('ln',(250,206,74)); HL=mat('hl',(140,164,160)); HL2=mat('hl2',(166,186,176)); GLS=mat('gls',(150,208,220))
R=1.98; ZC=3.75
def fus(x):
    if x<6.2: k=(6.2-x)/6.2; return R*max(0,1-k**2.35)**.56,-.62*k**1.7
    if x>25.5: k=(x-25.5)/12; return R*(1-.90*k**1.45),1.50*k**1.35
    return R,0
def jet(gear=True):
    n=72; X=np.concatenate([6.2*np.linspace(0,1,34)**1.9,np.linspace(6.4,25.4,64),np.linspace(25.6,37.5,40)]); V=[];F=[];mi=[]
    for x in X:
        for j in range(n): a=2*math.pi*j/n; q=x+1.5*math.sin(a)*math.exp(-((x-29.2)/3.2)**2); r,dz=fus(q); r=max(r,.01); V.append((q,r*math.cos(a),ZC+dz+r*1.03*math.sin(a)))
    for i in range(len(X)-1):
        for j in range(n): F.append((i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j)); a=2*math.pi*(j+.5)/n; xm=(X[i]+X[i+1])/2; mi.append(1 if math.sin(a)<-.38-.0*xm or xm>29.2 else 0)
    me=bpy.data.meshes.new('f'); me.from_pydata(V,[],F); me.materials.append(WH); me.materials.append(BL); me.polygons.foreach_set('material_index',mi); ob(me,smooth=True)
    def skin(x,za,h,w,m,lift=.02):
        """a patch that hugs the left side: x centre, za angle, h arc height, w width"""
        V=[];F=[]; A=np.linspace(za-h/2/R,za+h/2/R,7); XX=np.linspace(x-w/2,x+w/2,4)
        for xx in XX:
            r,dz=fus(xx)
            for a in A: V.append((xx,-(r+lift)*math.cos(a),ZC+dz+(r*1.03+lift)*math.sin(a)))
        for i in range(3):
            for j in range(6): F.append((i*7+j,i*7+j+1,(i+1)*7+j+1,(i+1)*7+j))
        me=bpy.data.meshes.new('s'); me.from_pydata([tuple(map(float,v)) for v in V],[],F); return ob(me,m)
    for i in range(33):
        x=7.6+i*.62
        if abs(x-16)<.3: continue
        skin(x,.30,.42,.27,GL)
    skin(5.15,.10,1.86,.86,BL2,.03); skin(5.15,.42,.30,.22,GL,.05); skin(28.6,.12,1.7,.72,CR,.03)
    for (x0,x1,a0,a1) in((1.62,2.35,.62,1.02),(2.05,2.95,.56,.98),(2.75,3.35,.52,.86)): skin((x0+x1)/2,(a0+a1)/2,(a1-a0)*1.5,(x1-x0)*.80,GL,.03)
    for q in(-1,1):
        wg=mesh([(11.6,q*1.7,2.55),(18.9,q*1.7,2.55),(19.1,q*6.3,2.95),(22.2,q*17.0,4.05),(20.6,q*17.0,4.10),(15.2,q*6.3,3.1),(11.6,q*1.7,3.05),(18.9,q*1.7,2.75),(19.1,q*6.3,3.05),(22.2,q*17.0,4.12),(20.6,q*17.0,4.22),(15.2,q*6.3,3.42)],[(0,1,2,5),(5,2,3,4),(6,11,8,7),(11,10,9,8),(0,5,11,6),(5,4,10,11),(1,7,8,2),(2,8,9,3),(3,9,10,4),(0,6,7,1)],WH)
        mesh([(20.6,q*17,4.1),(22.2,q*17,4.1),(23.3,q*17.7,6.3),(22.5,q*17.7,6.3),(20.6,q*17.1,4.15),(22.2,q*17.1,4.15),(23.3,q*17.8,6.3),(22.5,q*17.8,6.3)],[(0,1,2,3),(4,5,6,7),(0,4,7,3),(1,5,6,2),(3,7,6,2)],BL)
        mesh([(32.0,q*.5,4.95),(35.6,q*.5,4.95),(37.6,q*6.2,5.5),(36.0,q*6.2,5.5),(32.0,q*.5,5.15),(35.6,q*.5,5.1),(37.6,q*6.2,5.58),(36.0,q*6.2,5.6)],[(0,1,2,3),(4,5,6,7),(0,4,7,3),(1,5,6,2),(3,7,6,2)],WH)
        # engine: lip, cowl, nozzle, fan
        ex,ey,ez=11.1,q*5.75,1.72; pr=[(0,.98),(-.12,1.06),(-.05,1.14),(.5,1.24),(1.7,1.27),(3.1,1.10),(3.9,.86)]; m=48; V=[];F=[]
        for x,r in pr:
            for i in range(m): a=2*math.pi*i/m; V.append((ex+x,ey+r*math.cos(a),ez+r*math.sin(a)))
        for k in range(len(pr)-1):
            for i in range(m): F.append((k*m+i,k*m+(i+1)%m,(k+1)*m+(i+1)%m,(k+1)*m+i))
        me=bpy.data.meshes.new('e'); me.from_pydata(V,[],F); me.materials.append(BL); me.materials.append(GY); me.polygons.foreach_set('material_index',[1 if k<2 else 0 for k in range(len(pr)-1) for i in range(m)]); ob(me,smooth=True)
        cyl((ex+.35,ey,ez),(ex+.36,ey,ez),1.02,DK,48); cyl((ex-.02,ey,ez),(ex+.36,ey,ez),.02,GY,24,.30); cyl((ex+3.7,ey,ez),(ex+4.9,ey,ez),.62,GY,32,.36); box(ex+3.2,ey,2.75,4.2,.32,.62,WH)
        for i in range(14): a=2*math.pi*i/14; cyl((ex+.33,ey+.28*math.cos(a),ez+.28*math.sin(a)),(ex+.33,ey+.96*math.cos(a+.25),ez+.96*math.sin(a+.25)),.03,GY,6)
        if not gear: continue
        cyl((17.7,q*3.8,2.7),(17.7,q*3.8,.6),.14,GY,12)
        for d in(-.45,.45): cyl((17.7,q*3.8+d-.2,.58),(17.7,q*3.8+d+.2,.58),.58,TY,32); cyl((17.7,q*3.8+d-.21,.58),(17.7,q*3.8+d+.21,.58),.26,GY,20)
    plate([(28.6,5.45),(31.6,6.2),(35.6,11.9),(37.9,11.9),(36.9,5.7)],.30,BL,'y'); plate([(33.1,8.35),(35.65,11.9),(37.9,11.9),(37.45,9.4)],.32,BL2,'y')
    if not gear: return
    cyl((5.0,0,2.0),(5.0,0,.4),.11,GY,12); [(cyl((5.0,d-.12,.40),(5.0,d+.12,.40),.40,TY,28),cyl((5.0,d-.13,.40),(5.0,d+.13,.40),.18,GY,16)) for d in(-.28,.28)]
def ramp(x5=5.0,sd=-1):
    """switchback boarding ramp to the front left door"""
    y0=sd*3.35; zt=2.95; L_=10.0; xb=x5-L_; a=math.atan(zt/2/L_)
    for k in(0,1):
        y=y0+sd*k*1.75; zz=zt*(.75-.5*k); ln=L_/math.cos(a); box((x5+xb)/2,y,zz-.08,ln,1.55,.16,YL,0,-math.degrees(a)*(1 if k==0 else -1)); sg=1 if k==0 else -1
        for e in(-1,1):
            yy=y+e*.76; za,zb=(zt/2,zt) if k==0 else (zt/2,0)
            cyl((xb,yy,za+1.05),(x5,yy,zb+1.05),.045,WH,8)
            for i in range(6): u=i/5; x=xb+(x5-xb)*u; z=za+(zb-za)*u; cyl((x,yy,z),(x,yy,z+1.05),.03,GY,8)
        for i in range(1,3):
            u=i/3; x=xb+(x5-xb)*u; z=(zt/2+(zt/2)*u) if k==0 else zt/2*(1-u)
            if z>.5: [cyl((x,y+e*.6,0),(x,y+e*.6,z-.1),.05,GY,8) for e in(-1,1)]
    box(xb-.95,y0+sd*.87,zt/2-.08,1.95,3.35,.16,YL); [cyl((xb-1.85,y0+sd*.87+q,0),(xb-1.85,y0+sd*.87+q,zt/2+1.05),.05,GY,8) for q in(-1.6,0,1.6)]; [cyl((xb-1.85,y0+sd*2.47,zt/2+h),(xb-1.85,y0-sd*.73,zt/2+h),.035,WH,8) for h in(.55,1.05)]
    box(x5+.05,y0-sd*.38,zt-.08,1.7,2.4,.16,YL)
def tree(x,y,h,k=0):
    cyl((x,y,0),(x,y,h*.55),h*.035,BR,10,h*.022)
    for i in range(9): a=g.uniform(0,6.28); r=g.uniform(0,h*.22); bl(x+r*math.cos(a),y+r*math.sin(a),h*(.62+g.uniform(-.12,.25)),h*g.uniform(.13,.21),[GN,GN2][int(g.random()<.45)])
def bl(x,y,z,r,m):
    V=[];F=[];n,k=14,8
    for i in range(k+1):
        for j in range(n): t=math.pi*i/k; p=2*math.pi*j/n; q=r*(1+.10*math.sin(5*p+x)+.08*math.sin(4*t+y)); V.append((x+q*math.sin(t)*math.cos(p),y+q*math.sin(t)*math.sin(p),z+q*.86*math.cos(t)))
    for i in range(k):
        for j in range(n): F.append((i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j))
    me=bpy.data.meshes.new('b'); me.from_pydata(V,[],F); o=ob(me,m,smooth=True); o.pass_index=900+int(abs(x*7+y*3))%60
def palm(x,y,h):
    pr=None; P_=[(x+.12*h*math.sin(i/6*1.1)*.6,y,h*i/6) for i in range(7)]; [cyl(P_[i],P_[i+1],h*.03*(1-.06*i),BR,10) for i in range(6)]; tx,ty,tz=P_[-1]
    for i in range(11):
        a=2*math.pi*i/11+.2; L_=h*.36; V=[]; 
        for k in range(7): u=k/6; d=L_*u; w=h*.055*math.sin(math.pi*min(1,u*.9+.1)); z=tz+h*.10*math.sin(u*2.2)-h*.20*u*u; cx,cy=tx+d*math.cos(a),ty+d*math.sin(a); V+=[(cx-w*math.sin(a),cy+w*math.cos(a),z-.12*w),(cx,cy,z+.05*h*.3*(1-u)),(cx+w*math.sin(a),cy-w*math.cos(a),z-.12*w)]
        mesh(V,[f for k in range(6) for f in((k*3,k*3+1,k*3+4,k*3+3),(k*3+1,k*3+2,k*3+5,k*3+4))],GN2 if i%2 else GN)
def world():
    box(0,40,-.05,600,220,.1,AP).pass_index=1; box(0,150,-.02,900,110,.1,GN); 
    for i in range(-8,14): box(i*9,2,.012,.10,80,.02,AP2).pass_index=1
    for j in range(-6,6): box(20,j*9,.012,300,.10,.02,AP2).pass_index=1
    V=[]; 
    for i in range(40): u=i/39; V.append((-34+u*39,-14+13.9*(1-math.cos(min(1,u*1.0)*math.pi/2))))
    for (x0,y0),(x1,y1) in zip(V[:-1],V[1:]): d=math.hypot(x1-x0,y1-y0); box((x0+x1)/2,(y0+y1)/2,.03,d*1.05,.30,.03,LN,math.degrees(math.atan2(y1-y0,x1-x0)))
    box(20,0,.03,34,.30,.03,LN)
    # terminal
    box(-2,64,5,86,16,10,CR); box(-2,55.8,5.6,84,.4,6.4,GLS); [box(-43+i*3.5,55.5,5.6,.28,.4,6.6,WH) for i in range(25)]; box(-2,55.5,8.95,86,.6,.5,WH); box(-2,55.5,2.2,86,.6,.5,WH); box(-2,60,10.6,94,26,1.1,OR); 
    # tower
    cyl((44,96,0),(44,96,24),2.6,CR,28,1.9); cyl((44,96,24),(44,96,28.6),2.6,GLS,12,4.4); cyl((44,96,28.6),(44,96,29.8),4.8,OR,12); cyl((44,96,29.8),(44,96,35),.14,DK,8)
    for x,y,h in((-52,50,9),(-60,56,11),(-47,46,8),(50,58,10),(56,62,12),(63,55,9),(70,60,11)): tree(x,y,h)
    for x,y,h in((-24,51,9.5),(-13,51,8.5),(17,51,9),(28,51,10)): palm(x,y,h)
    for k,(m,y,hh,ph) in enumerate(((HL2,330,46,.3),(HL,270,30,1.7))):
        X=np.linspace(-520,520,90); Z=hh*(.55+.30*np.sin(X/70+ph)+.16*np.sin(X/29+ph*3)); mesh([(x,y,-2) for x in X]+[(x,y,z) for x,z in zip(X,Z)],[(i,i+1,i+91,i+90) for i in range(89)],m)
def tug(x,y,rz):
    e=bpy.data.objects.new('t',None); bpy.context.collection.objects.link(e); a=IDX[0]; b0=set(bpy.data.objects); box(0,0,.85,3.4,1.6,.8,RD); box(-.7,0,1.6,1.1,1.45,.8,RD); box(-.7,-.74,1.7,.8,.06,.5,GL); box(.1,0,1.6,.08,1.4,.7,DK); box(-.6,0,2.35,1.7,1.6,.12,WH); [cyl((q,-.80,.42),(q,-.55,.42),.42,TY,24) for q in(-1.05,1.05)]; [cyl((q,-.82,.42),(q,-.55,.42),.18,GY,16) for q in(-1.05,1.05)]; [cyl((-.0,q,1.2),(-.0,q,2.3),.04,DK,8) for q in(-.7,.7)]
    for k in(1,2):
        X=1.4+k*3.3; box(X,0,.72,2.6,1.6,.16,GY); [cyl((X+q,-.80,.32),(X+q,-.60,.32),.32,TY,20) for q in(-.9,.9)]; cyl((X-1.9,0,.6),(X-1.3,0,.6),.05,DK,8)
        for i,(bx,bz,c) in enumerate(((-.85,1.1,BL2),(0,1.1,OR),(.85,1.1,GN2),(-.45,1.72,RD),(.45,1.72,YL))): box(X+bx,-.1,bz,.76,1.2,.58,c)
    for o in set(bpy.data.objects)-b0: o.parent=e
    e.location=(x,y,0); e.rotation_euler=(0,0,math.radians(rz))

P={}; PK=mat('pk',(232,140,150)); PU=mat('pu',(150,120,190)); TE=mat('te',(96,180,170)); WD=mat('wd',(204,150,96)); WD2=mat('wd2',(168,116,74)); PA=mat('pa',(252,244,224)); GO=mat('go',(244,196,74)); GD=mat('gd',(112,196,104)); W1=mat('w1',(250,222,170)); W2=mat('w2',(190,220,214)); FL=mat('fl',(222,176,128)); SK_=mat('sk_',(150,206,236)); RD2=mat('rd2',(236,110,86))
def grp(f,loc=(0,0,0),rz=0,ry=0,rx=0,sc=1):
    b0=set(bpy.data.objects); f(); e=bpy.data.objects.new('e',None); bpy.context.collection.objects.link(e)
    for o in set(bpy.data.objects)-b0-{e}:
        if o.parent is None: o.parent=e
    e.location=loc; e.rotation_euler=(math.radians(rx),math.radians(ry),math.radians(rz)); e.scale=(sc,)*3; return e
def ground(): 
    box(0,40,-.05,900,260,.1,AP).pass_index=1; box(0,240,-.02,1400,260,.1,GN)
    for i in range(-10,16): box(i*9,2,.012,.10,80,.02,AP2).pass_index=1
    for j in range(-6,6): box(20,j*9,.012,300,.10,.02,AP2).pass_index=1
def hills(y=300):
    for k,(m,dy,hh,ph) in enumerate(((HL2,60,50,.3),(HL,0,32,1.7))):
        X=np.linspace(-620,620,100); Z=hh*(.55+.30*np.sin(X/70+ph)+.16*np.sin(X/29+ph*3)); mesh([(x,y+dy,-2) for x in X]+[(x,y+dy,z) for x,z in zip(X,Z)],[(i,i+1,i+101,i+100) for i in range(99)],m)
def terminal(x,y,w=86):
    box(x,y,5,w,16,10,CR); box(x,y-8.2,5.6,w-2,.4,6.4,GLS); n=int(w/3.5); [box(x-w/2+1+i*3.5,y-8.5,5.6,.28,.4,6.6,WH) for i in range(n+1)]; box(x,y-8.5,8.95,w,.6,.5,WH); box(x,y-8.5,2.2,w,.6,.5,WH); box(x,y-4,10.6,w+8,26,1.1,OR)
def tower(x,y,s=1): cyl((x,y,0),(x,y,24*s),2.6*s,CR,28,1.9*s); cyl((x,y,24*s),(x,y,28.6*s),2.6*s,GLS,12,4.4*s); cyl((x,y,28.6*s),(x,y,29.8*s),4.8*s,OR,12); cyl((x,y,29.8*s),(x,y,35*s),.14,DK,8)
def lib_people(n,x,y,h=1.7,z=0): P[n]=[(x,y,z),(x,y,z+h)]
def quad(n,o,w,h,y=-.01):
    bpy.context.view_layer.update(); P['q_'+n]=[o.matrix_world@Vector((a*w/2,y,b*h/2)) for a,b in((-1,1),(1,1),(1,-1),(-1,-1))]
def panel(n,x,y,z,w,h,fr=WD,rz=0,face=PA):
    def f(): box(0,0,0,w,.14,h,fr); box(0,-.08,0,w-.24,.04,h-.24,face)
    e=grp(f,(x,y,z),rz); quad(n,e,w-.24,h-.24,-.11); return e
def board(n,x,y,z,w,h,rz=0,fr=WD): panel(n,x,y,z,w,h,fr,rz); c,s_=math.cos(math.radians(rz)),math.sin(math.radians(rz)); [box(x+q*w*.36*c,y+q*w*.36*s_+.1,(z-h/2)/2,.14,.14,z-h/2,WD2) for q in(-1,1)]
def meter(x,y,rz=0,s=1,n='m'):
    def f(): cyl((0,0,0),(0,0,.16),.55,GY,24); cyl((0,0,.1),(0,0,1.9),.12,GY,12); box(0,0,2.75,2.5,.7,1.9,RD); box(0,0,3.78,1.7,.55,.22,RD); box(0,-.36,2.85,2.1,.06,1.25,PA); box(0,-.36,2.0,.5,.06,.08,GY)
    e=grp(f,(x,y,0),rz,sc=s); bpy.context.view_layer.update(); P['q_'+n]=[e.matrix_world@Vector((a*1.05,-.40,2.85+b*.625)) for a,b in((-1,1),(1,1),(1,-1),(-1,-1))]
def room(wall,floor,w=16,d=9,h=6,wins=(),floor2=None):
    wl=lambda *a:box(*a,wall).__setattr__('pass_index',3); T=h+9; box(0,d/2,-.05,w*3,d*4,.1,floor).pass_index=1; y=d; wins=sorted(wins); xs=-w*1.5
    if floor2: [box(0,q,.008,w*3,.05,.02,floor2).__setattr__('pass_index',1) for q in np.arange(-9,d,1.1)]
    for x0,x1,z0,z1 in wins:
        wl((xs+x0)/2,y,T/2,x0-xs,.3,T); wl((x0+x1)/2,y,z0/2,x1-x0,.3,z0); wl((x0+x1)/2,y,(z1+T)/2,x1-x0,.3,T-z1); xs=x1; n=max(1,int((x1-x0)/1.7)); [box(x0+(x1-x0)*i/n,y-.12,(z0+z1)/2,.12,.16,z1-z0,WH) for i in range(n+1)]; [box((x0+x1)/2,y-.12,q,x1-x0+.3,.2,.16,WH) for q in(z0,z1)]
    wl((xs+w*1.5)/2,y,T/2,w*1.5-xs,.3,T); box(0,y-.2,.18,w*3,.1,.36,WD2)
def table(x,y,w=3.4,d=1.6,h=1.0,m=WD): box(x,y,h,w,d,.14,m); [box(x+a*(w/2-.15),y+b*(d/2-.15),h/2,.12,.12,h,WD2) for a in(-1,1) for b in(-1,1)]
def plant(x,y,s=1):
    cyl((x,y,0),(x,y,.7*s),.28*s,RD2,16,.38*s)
    for i in range(9): a=i*.7; V=[]; L_=1.3*s*(.8+.3*math.sin(i*2)); [V.extend([(x+(L_*u*.7)*math.cos(a)-.13*s*math.sin(math.pi*u)*math.sin(a),y+(L_*u*.7)*math.sin(a)+.13*s*math.sin(math.pi*u)*math.cos(a),.7*s+L_*math.sin(u*2)),(x+(L_*u*.7)*math.cos(a)+.13*s*math.sin(math.pi*u)*math.sin(a),y+(L_*u*.7)*math.sin(a)-.13*s*math.sin(math.pi*u)*math.cos(a),.7*s+L_*math.sin(u*2))]) for u in np.linspace(.02,1,7)]; mesh(V,[(k*2,k*2+1,k*2+3,k*2+2) for k in range(6)],GN2 if i%2 else GN)
def notes(x,y,z,n=3,s=1): [ (box(x+i*.02*s,y,z+.09*s+i*.2*s,.95*s,.5*s,.17*s,GD,3*((-1)**i)),box(x+i*.02*s,y,z+.09*s+i*.2*s,.16*s,.52*s,.18*s,PA,3*((-1)**i))) for i in range(n)]
def pile(x,y,z,nx,nz,s=1): [notes(x+(i-(nx-1)/2)*1.05*s,y,z,nz-abs(i-nx//2),s) for i in range(nx)]
def seatf(x,y,z=0,m=BL,sc=1):
    """airline seat facing -y"""
    box(x,y,z+.48,.95*sc,.9*sc,.24,m); box(x,y+.42,z+1.25,.95*sc,.22,1.5,m); box(x,y+.32,z+1.80,.70*sc,.12,.36,WH); [box(x+q*.53*sc,y-.05,z+.78,.09,.75,.09,GY) for q in(-1,1)]; [box(x+q*.35,y,z+.18,.07,.5,.36,GY) for q in(-1,1)]

CAMS={}; SUN=(-16,-14,17)
def gate(): jet(); ramp(); world(); tug(17.5,-9.2,8); board('b',12.2,-14.6,1.75,3.3,1.75,4); [lib_people(f'g{i}',x,y) for i,(x,y) in enumerate(((6.8,-6.0),(8.6,-7.0),(10.4,-6.4),(-8.6,-10.5),(3.3,-9.2),(16.2,-12.4),(-3.4,-14.2),(1.2,-13.4),(-6,-17)))]; rp(); return (-13.0,-27.5,3.7),(8.2,0,5.0),34
def rp(x5=5.0,sd=-1,tag=''):
    y0=sd*3.35
    for k in(0,1):
        for i in range(21): u=i/20; x=x5-10+10*u; z=2.95*(.5+.5*u) if k==0 else 2.95*.5*(1-u); P[f'{tag}r{k}_{i}']=[(x,y0+sd*k*1.75,z),(x,y0+sd*k*1.75,z+1.7)]
def mini(kind=0):
    """simple airliner mesh for crowds, 12 long"""
    b0=set(bpy.data.objects); jet(True); ob_=[o for o in set(bpy.data.objects)-b0]; return ob_
def field():
    M={}
    def small(m,mb):
        V=[];F=[];mi=[]; 
        def add(vs,fs,k): b=len(V); V.extend(vs); F.extend([tuple(b+i for i in f) for f in fs]); mi.extend([k]*len(fs))
        n=10; X=((0,.05,1.6),(1.5,1.1,1.7),(4,1.9,1.9),(26,1.9,1.9),(33,1.0,2.6),(37.5,.2,3.2)); vs=[(x,r*math.cos(2*math.pi*j/n),z+r*math.sin(2*math.pi*j/n)) for x,r,z in X for j in range(n)]; add(vs,[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(5) for j in range(n)],0)
        for q in(-1,1): add([(12,q*1.5,1.6),(19,q*1.5,1.6),(22.5,q*17,2.6),(20.6,q*17,2.6)],[(0,1,2,3)],0); add([(32,0,3.2),(35.6,0,3.2),(37.6,q*6.4,3.6),(36,q*6.4,3.6)],[(0,1,2,3)],0); add([(11,q*5.7-1.1,.7),(15,q*5.7-1.0,.8),(15,q*5.7+1.0,.8),(11,q*5.7+1.1,.7),(11,q*5.7-.9,2),(15,q*5.7-.8,2),(15,q*5.7+.8,2),(11,q*5.7+.9,2)],[(4,5,6,7),(0,1,5,4),(3,2,6,7),(0,3,7,4)],1)
        add([(29,-.15,3.4),(36.5,-.15,3.4),(38,-.15,10.5),(35.6,-.15,10.5),(29,.15,3.4),(36.5,.15,3.4),(38,.15,10.5),(35.6,.15,10.5)],[(0,1,2,3),(4,5,6,7),(0,3,7,4),(3,2,6,7)],1); me=bpy.data.meshes.new('sm'); me.from_pydata(V,[],F); me.materials.append(m); me.materials.append(mb); me.polygons.foreach_set('material_index',mi); return me
    me=small(WH,BL); k=0
    for r_ in range(17):
        for c_ in range(26):
            k+=1; o=bpy.data.objects.new('p',me); bpy.context.collection.objects.link(o); o.pass_index=1000+k; o.rotation_euler=(0,0,math.radians(-90)); o.location=((c_-12.5)*39,-r_*45+330,0)
    box(0,0,-.05,4000,2400,.1,AP).pass_index=1; box(0,1700,-.02,6000,2200,.1,GN); [box((c_-13)*39,-30,.1,.8,790,.1,LN).__setattr__('pass_index',1) for c_ in range(27)]; box(0,-480,.1,1500,70,.2,AP2); [box(-700+i*60,-480,.3,30,3,.2,WH) for i in range(24)]; e=grp(lambda:terminal(0,0,150),(-120,440,0),sc=3); grp(lambda:tower(0,0),(330,430,0),sc=3.2); [tree(g.uniform(-900,900),g.uniform(520,700),g.uniform(28,46)) for i in range(46)]; hills(1900)
    return (0,-800,390),(0,20,0),36
def factory():
    room(W2,AP,60,46,24,((-34,-14,6,18),(-9,9,6,18),(14,34,6,18))); 
    for i,x in enumerate((-22,2,26)): grp(lambda:jet(True),(x,9+2*(i%2),0),90,sc=.72)
    [box(x,12,.03,.35,60,.03,YL).__setattr__('pass_index',1) for x in(-34,-10,14,38)]; 
    for x in(-10,14): 
        [box(x+q,20,5.2,.3,.3,10.4,OR) for q in(-1.6,1.6)]; [box(x,20,z,3.6,4,.25,YL) for z in(3.2,6.4)]; [cyl((x-1.7,18.1,z),(x+1.7,18.1,z),.06,WH,8) for z in(4.2,7.4)]
    [box(q,30,21.5,.8,60,1.1,OR) for q in(-26,-2,22)]; box(0,20,20.2,80,1.0,1.4,YL); cyl((2,20,20),(2,20,12.5),.08,DK,8); box(2,20,12,2.4,2.0,.9,RD); [(box(x,-2.5+(i%2),.8,2.2,1.4,1.6,[WD,BL2,RD2][i%3]),box(x+.3,-2.5+(i%2),1.95,1.3,1.1,.7,[TE,GO,WD][i%3])) for i,x in enumerate((-19,-6.5,10,19.5))]; [lib_people(f'g{i}',x,y,1.75) for i,(x,y) in enumerate(((-14,-3),(-11,1.5),(-1,-4.5),(4,-1.5),(14.5,-4),(17,1),(8,3),(-3.4,4)))]
    return (0,-22,6.4),(1,20,5.6),30
def side():
    jet(); world(); [lib_people(f'g{i}',x,y) for i,(x,y) in enumerate(((3,-8),(9,-10),(24,-8.5),(28,-10)))]; tug(28,-7.5,5); P['tag1']=[(11,-2,7.5)]; P['tag2']=[(24,-2,7.2)]
    return (15.5,-34,4.6),(16.0,0,5.2),31
def office():
    room(W1,FL,16,6,6.4,((-6.6,1.6,1.6,5.2),(3.4,6.2,1.6,5.2)),WD2); grp(lambda:jet(True),(-18,46,0),8,sc=1.0); grp(ground,(0,0,-.6)); table(0,1.8,4.6,1.7,1.02); box(-.9,1.6,1.12,1.0,.7,.05,PA,6); box(-.6,1.6,1.16,1.0,.7,.03,PA,-4); cyl((1.5,1.8,1.09),(1.5,1.8,1.38),.13,TE,14); notes(.6,2.1,1.09,3,.62); box(7.4,5.2,1.6,2.2,.9,3.2,WD); [box(7.4,4.72,.5+q*.78,1.9,.06,.05,WD2) for q in range(4)]; [box(6.7+i*.24,4.9,2.35,.17,.5,.55,[RD,BL,GN2,GO,PU][i%5]) for i in range(6)]; plant(-7.6,4.6,1.25); panel('p',4.8,5.75,5.75,2.0,.9,WD2); lib_people('a',-3.1,.7,1.78); lib_people('b',2.9,.7,1.78); lib_people('c',5.6,3.2,1.7); P['mid']=[(0,.6,1.35)]
    return (0,-9.8,2.4),(0,2.0,2.35),36
def jetair():
    jet(False); return (-22,-34,-3.0),(16.5,0,4.4),40
def jetside(): jet(True); return (18,-62,4.0),(18.2,0,5.6),46
def land():
    """countryside from high up, towns as little roof clusters"""
    n=560; X=np.linspace(-700,700,n); Y=np.linspace(-420,900,n)
    ms=[GN,mat('g3',(172,196,104)),GN2,mat('g4',(222,200,124)),mat('g5',(142,184,108))]; pts=[(g.uniform(-700,700),g.uniform(-420,900),int(g.integers(0,5))) for _ in range(150)]; V=[(x,y,6*math.sin(x/90)*math.cos(y/110)) for y in Y for x in X]; F=[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(n-1) for i in range(n-1)]; me=bpy.data.meshes.new('l'); me.from_pydata(V,[],F); [me.materials.append(m) for m in ms]; PA_=np.array(pts); gx,gy=np.meshgrid((X[1:]+X[:-1])/2,(Y[1:]+Y[:-1])/2); gx=gx+7*np.sin(gy/23); gy=gy+7*np.sin(gx/19); me.polygons.foreach_set('material_index',PA_[np.argmin((gx[...,None]-PA_[:,0])**2+(gy[...,None]-PA_[:,1])**2,-1),2].astype(int).ravel()); ob(me)
    rv=[(-700+i*35,60+130*math.sin(i*.31)+50*math.sin(i*.8)) for i in range(42)]; [box((a[0]+b[0])/2,(a[1]+b[1])/2,8.5,math.dist(a,b)*1.15,30,1,SK_,math.degrees(math.atan2(b[1]-a[1],b[0]-a[0]))).__setattr__('pass_index',2) for a,b in zip(rv[:-1],rv[1:])]
    for k,(n_,x,y) in enumerate((('Delhi',-10,520),('Mumbai',-330,20),('Bengaluru',-60,-260),('Kolkata',420,250),('Jaipur',-210,400),('Hyderabad',40,-40),('Patna',260,430),('Chennai',150,-230),('Ahmedabad',-430,240),('Guwahati',590,470))):
        P['c_'+n_]=[(x,y,30)]; m_=26 if k<4 else 13
        for i in range(m_): a=g.uniform(0,6.28); r=g.uniform(4,46 if k<4 else 28); h=g.uniform(9,40 if k<4 else 20); box(x+r*math.cos(a),y+r*math.sin(a),h/2+5,g.uniform(10,17),g.uniform(10,17),h,[CR,WH,RD2,GO,BL2][int(g.integers(0,5))],g.uniform(-8,8))
    [tree(g.uniform(-650,650),g.uniform(-380,800),g.uniform(14,24)) for _ in range(60)]; return (0,-900,760),(0,62,0),46.5
def hangar():
    room(W2,AP,40,34,17,((-17,-3,4,13),(3,17,4,13))); grp(lambda:jet(True),(-13.5,20,0),-14,sc=.86); [box(q,16,16.2,.7,60,.9,OR) for q in(-15,0,15)]; meter(-7.6,-1.0,8,1.6); [box(x,12,.03,.3,60,.03,YL).__setattr__('pass_index',1) for x in(-15,17)]; box(15.5,6,1.0,3,2,2,RD); box(15.5,5.98,2.5,2.6,1.6,1.0,BL2); 
    for i in range(5): P[f'g{i}']=[((8,-3.4,0),(8,-3.4,1.8)),((12.5,-1,0),(12.5,-1,1.8)),((3,2,0),(3,2,1.8)),((-2,-4,0),(-2,-4,1.8)),((-6,-3.4,0),(-6,-3.4,1.8))][i]
    return (0,-19,3.8),(0,8,4.7),32
def trolley():
    room(W2,AP,14,7,7,((-9,-3.6,3.2,8),(4.6,9,3.2,8))); meter(-3.9,2.6,6,1.05); [box(q,1.0,.012,.12,30,.02,YL).__setattr__('pass_index',1) for q in(-6.5,6.5)]
    def f(): box(0,0,.55,3.0,1.5,.16,GY); [cyl((a,b-.08,.24),(a,b+.08,.24),.24,TY,20) for a in(-1.1,1.1) for b in(-.6,.6)]; cyl((1.45,-.6,.6),(1.75,-.6,1.5),.05,DK,8); cyl((1.45,.6,.6),(1.75,.6,1.5),.05,DK,8); cyl((1.75,-.6,1.5),(1.75,.6,1.5),.06,DK,8); pile(-.55,-.3,.63,3,5,.85); pile(.55,.3,.63,2,6,.85)
    grp(f); return (-.6,-9.4,2.3),(-.9,0,1.85),40
def rain(): ground(); terminal(20,64,110); tower(50,92); jet(); meter(-1.9,-11.5,8,1.3); return (-6,-30,3.6),(9.5,0,5.0),32
def vault():
    room(PU,FL,16,8,7,((3.4,7.0,2.2,5.6),)); [ (box(x,y,z+.9,2.6,1.8,1.8,m),box(x,y-.92,z+.9,2.7,.05,.22,GY),box(x,y-.96,z+.95,.5,.08,.55,GO),cyl((x-.16,y-.97,z+1.2),(x-.16,y-.97,z+1.45),.04,GY,8),cyl((x+.16,y-.97,z+1.2),(x+.16,y-.97,z+1.45),.04,GY,8),cyl((x-.18,y-.97,z+1.45),(x+.18,y-.97,z+1.45),.05,GY,8)) for x,y,z,m in((-4.4,3.6,0,WD),(-1.6,3.7,0,WD),(-3.0,3.7,1.8,WD),(1.3,3.5,0,WD))]; pile(-1.5,1.2,0,5,4,.8); grp(lambda:jet(True),(2.0,4.0,.02),14,sc=.115); cyl((4.5,4.4,0),(4.5,4.4,.02),3,CR,40); lib_people('a',6.6,1.6,1.8); return (0,-9.6,2.9),(0,2.6,2.5),36
def scale0():
    room(TE,FL,16,7,7.4,((4.2,7.2,2.2,5.8),),WD2); table(0,2,9.5,2.2,1.0); cyl((0,2,1.07),(0,2,1.3),.9,GO,32); cyl((0,2,1.3),(0,2,5.2),.13,GO,16); cyl((0,2,5.2),(0,2,5.5),.26,GO,20,.05); P['piv']=[(0,1.7,5.0)]; P['L']=[(-3.0,1.7,5.0)]; P['R']=[(3.0,1.7,5.0)]; P['un']=[(0,1.7,5.0),(1,1.7,5.0)]; plant(-6.8,4.6,1.2); return (0,-10.5,3.3),(0,2,3.35),35
def beam(): box(0,0,0,6.4,.2,.2,GO); [cyl((q*3,-.13,0),(q*3,.13,0),.22,GO,20) for q in(-1,1)]; cyl((0,-.2,0),(0,.2,0),.36,GO,28); return (0,-12.2,0),(0,0,0),35
def pan(c):
    cyl((0,0,-2.35),(0,0,-2.2),1.15,GO,40,1.3); [cyl((0,0,0),(1.15*math.cos(a),1.15*math.sin(a)*.6,-2.2),.025,DK,6) for a in(0,math.pi)]
    m=GN2 if c=='d' else OR; cyl((0,-.16,-1.18),(0,.16,-1.18),1.02,m,56); cyl((0,-.19,-1.18),(0,-.16,-1.18),.84,GD if c=='d' else GO,48); P['coin']=[(0,-.2,-1.18),(0,-.2,-.34)]; return (0,-12.2,-1.1),(0,0,-1.1),35
def pand(): return pan('d')
def panr(): return pan('r')
def rampc(): jet(); ramp(); world(); rp(); [lib_people(f'g{i}',x,y) for i,(x,y) in enumerate(((7.4,-6.4),(9.2,-7.0)))]; return (-7.5,-19.5,3.4),(-.4,-3,2.75),34
def runway():
    ground(); hills(330); box(30,3,.02,500,26,.04,AP2).pass_index=1; [box(-120+i*14,3,.06,7,.7,.02,WH).__setattr__('pass_index',1) for i in range(28)]; box(20,-14,.03,500,8,.04,GN); terminal(-40,120,100); tower(28,130); [tree(x,95+g.uniform(-6,12),g.uniform(9,14)) for x in np.linspace(40,140,14)]; [(cyl((x,-9,0),(x,-9,.8),.12,DK,8),bl(x,-9,.95,.28,GO)) for x in np.linspace(-20,60,9)]; return (18,-62,6.5),(18,0,11.5),36
def three(): jet(); ramp(); ramp(5.0,1); ramp(28.8,-1); world(); rp(); rp(5.0,1,'R'); rp(28.8,-1,'B'); [lib_people(f'g{i}',x,y) for i,(x,y) in enumerate(((-9,-9),(-12,-12),(-10,9),(16,-10)))]; return (-31,-13.5,8.8),(7.0,0,3.3),33
def hillsc():
    box(0,300,-.1,2400,900,.2,GN).pass_index=1; hills(520); [grp(lambda:hills(0),(0,360,-14),sc=.55)]; rv=[(-90+i*14,20+i*18+22*math.sin(i*.9)) for i in range(16)]; [box((a[0]+b[0])/2,(a[1]+b[1])/2,.1,math.dist(a,b)*1.2,9+i*.6,.1,SK_,math.degrees(math.atan2(b[1]-a[1],b[0]-a[0]))).__setattr__('pass_index',2) for i,(a,b) in enumerate(zip(rv[:-1],rv[1:]))]
    [(box(x,y,2,5,4,4,[CR,WH,W1][i%3]),mesh([(x-3,y-2.4,4),(x+3,y-2.4,4),(x+3,y+2.4,4),(x-3,y+2.4,4),(x-3,y,6.6),(x+3,y,6.6)],[(0,1,5,4),(2,3,4,5),(0,4,3),(1,2,5)],RD2)) for i,(x,y) in enumerate(((30,40),(38,48),(46,38),(55,52),(24,55),(64,44),(-60,90),(-52,100)))]; [tree(x,y,g.uniform(7,12)) for x,y in [(g.uniform(-130,150),g.uniform(15,170)) for _ in range(46)]]; return (0,-46,16),(0,80,27),32
def cabinf():
    box(0,4,-.05,12,20,.1,BL).pass_index=1; [ (box(q*3.3,4,.6,.2,20,1.2,CR),box(q*3.3,4,4.6,.2,20,3.0,CR),[box(q*3.28,y,2.15,.22,.75,2.0,CR) for y in np.arange(-3.2,12,1.55)],box(q*2.6,4,3.75,1.5,20,.7,WH),box(q*1.9,4,3.42,.08,20,.08,GO)) for q in(-1,1)]; box(0,12.4,3,8,.2,6,W1); box(0,12.2,1.8,1.3,.1,3.4,BL2); box(0,4,4.9,5,20,.2,WH)
    for r_ in range(6):
        for x in(-2.42,-1.36,1.36,2.42): seatf(x,1.2+r_*1.65)
    for i,(x,r_) in enumerate(((-2.42,0),(-1.36,0),(1.36,0),(2.42,0),(-2.42,1),(1.36,1),(2.42,1),(-1.36,2),(1.36,2))): P[f's{i}']=[(x,.95+r_*1.65,.62),(x,.95+r_*1.65,2.02)]
    P['aisle']=[(0,-1.2,0),(0,-1.2,1.75)]; P['aisle2']=[(0,3.4,0),(0,3.4,1.75)]; return (0,-5.6,2.35),(0,3,1.95),31
def seatmap():
    k=0; wd=5.0; n=40; V=[]
    pts=[(12.6+4.2*math.cos(a),2.9*math.sin(a)) for a in np.linspace(-math.pi/2,math.pi/2,24)]+[(-12.6+3.2*math.cos(a),2.9*math.sin(a)) for a in np.linspace(math.pi/2,math.pi*1.5,24)]; pts=[(-x,y) for x,y in pts]; plate(pts,.5,WH).location=(0,0,-.05); pi=[(x*.975,y*.93) for x,y in pts]; plate(pi,.5,CR).location=(0,0,.02)
    for q in(-1,1): plate([(-3,q*2.8),(3.2,q*2.8),(7.6,q*9),(4.6,q*9)],.2,WH).location=(0,0,-.25); plate([(11.2,q*2.2),(13.4,q*2.2),(15.6,q*5.2),(14.2,q*5.2)],.2,WH).location=(0,0,-.25)
    for r_ in range(30):
        for c_ in range(6):
            k+=1; x=-11.6+r_*.80; y=(c_-2.5)*.78+(.28 if c_>2 else -.28)
            def f(): pass
            a=box(x,y,.42,.50,.60,.22,PA); b=box(x+.22,y,.62,.14,.60,.42,PA); a.pass_index=b.pass_index=2000+k
    box(0,0,-2,400,400,.1,SK_).pass_index=1; return (0,-9.5,23),(0,.15,0),29
def counter():
    room(W1,AP,26,11,9,((-13,-4.5,2.4,7),(4.5,13,2.4,7))); [ (box(x,6.6,.65,3.6,1.1,1.3,BL),box(x,6.05,.65,3.7,.08,.2,GO),box(x+.8,6.6,1.6,.7,.1,.5,DK)) for x in(-7.2,-2.6,2.0,6.6)]; panel('b',-.3,9.2,5.6,8.8,1.9,BL2); [ (cyl((x,2.4,0),(x,2.4,1.1),.05,GY,8),cyl((x,2.4,0),(x,2.4,.05),.28,DK,16)) for x in np.arange(-9,10,3)]; [cyl((x,2.4,1.02),(x+3,2.4,1.02),.03,RD,6) for x in np.arange(-9,9,3)]; [lib_people(f'd{i}',x,7.4,1.7) for i,x in enumerate((-7.2,-2.6,2.0,6.6))]; [lib_people(f'g{i}',x,y,1.75) for i,(x,y) in enumerate(((-11,-.6),(-1.5,-2.2),(9,-.9),(4,4.6)))]; plant(-11,8,1.4); return (0,-10.6,2.7),(0,5,2.9),32
def window():
    box(0,3,-.05,20,14,.1,BL).pass_index=1; wz0,wz1=1.63,3.07
    for a,b,c,d in((-12,-.91,0,7),(.91,12,0,7),(-.91,.91,0,wz0),(-.91,.91,wz1,7)): box((a+b)/2,2.6,(c+d)/2,b-a,.3,d-c,CR).pass_index=3
    pts=[(1.0*np.sign(math.cos(a))*abs(math.cos(a))**.5,2.35+.80*np.sign(math.sin(a))*abs(math.sin(a))**.5) for a in np.linspace(0,2*math.pi,49)]; [cyl((p[0],2.4,p[1]),(q[0],2.4,q[1]),.10,WH,10).__setattr__('pass_index',5) for p,q in zip(pts[:-1],pts[1:])]
    for X in(-4.2,4.2): pts=[(X+.8*np.sign(math.cos(a))*abs(math.cos(a))**.5,2.35+.80*np.sign(math.sin(a))*abs(math.sin(a))**.5) for a in np.linspace(0,2*math.pi,49)]; [cyl((p[0],2.4,p[1]),(q[0],2.4,q[1]),.08,WH,10).__setattr__('pass_index',6) for p,q in zip(pts[:-1],pts[1:])]; box(X,2.42,2.35,1.6,.05,1.5,SK_)
    box(0,2.0,5.4,24,1.3,.9,WH); box(0,1.4,4.95,24,.1,.1,GO); [seatf(x,.9,0,BL2 if x else GN2,1.5) for x in(-3.0,0,3.0)]; [lib_people(f's{i}',x,.45,2.35,.6) for i,x in enumerate((-3.0,3.0))]; P['win']=[(-1,2.4,3.15),(1,2.4,1.55)]; return (0,-6.6,2.5),(0,1.5,2.25),37
def fuel():
    jet(); world()
    def f(): box(-4.2,0,1.5,2.0,2.3,2.2,RD); box(-4.6,-1.17,1.9,1.0,.06,.9,GL); box(-5.22,0,1.95,.06,1.9,.9,GL); cyl((-2.9,0,1.95),(3.6,0,1.95),1.15,WH,36); cyl((-1.2,0,1.95),(-1.0,0,1.95),1.18,OR,36); cyl((1.6,0,1.95),(1.8,0,1.95),1.18,OR,36); box(0,0,.75,9,1.6,.3,DK); [ (cyl((a,-1.15,.55),(a,-.75,.55),.55,TY,28),cyl((a,-1.18,.55),(a,-.75,.55),.24,GY,16)) for a in(-4.2,1.2,2.6)]
    grp(f,(14.5,-14.0,0),6); PT=[(17.5+.0*i,-13+.95*i,2.4-1.9*math.sin(i/8*math.pi)*(1-i/14)) for i in range(9)]; [cyl(PT[i],PT[i+1],.10,DK,10) for i in range(8)]; lib_people('w',19.8,-13.4); lib_people('w2',6.0,-12.6); board('b',3.6,-15.6,2.0,4.0,2.1,-4); return (5.0,-32,4.0),(12.6,0,4.7),36
def share():
    room(W1,FL,16,6,6.4,((-7,-2,1.8,5.2),(2,7,1.8,5.2)),WD2); grp(ground,(0,0,-.6)); terminal(0,80,100); table(0,1.6,5.2,2.2,1.0); pile(0,1.4,1.07,5,6,.72); [lib_people(f'p{i}',x,y,1.78) for i,(x,y) in enumerate(((-4.3,.6),(-2.6,3.6),(2.6,3.6),(4.3,.6)))]; plant(7.4,4.6,1.1); return (0,-9.6,2.9),(0,2.0,2.3),36
def ledger():
    box(0,0,-.1,30,20,.2,WD).pass_index=1; [box(0,y,.0,30,.05,.02,WD2).__setattr__('pass_index',1) for y in np.arange(-8,9,2)]; [box(q*2.75,0,.18,5.4,7.2,.30,RD2) for q in(-1,1)]; [box(q*2.65,0,.38,5.1,6.8,.16,PA) for q in(-1,1)]; [box(q*2.65,y,.47,4.4,.03,.01,BL2) for q in(-1,1) for y in np.arange(-2.6,2.3,.55)]; cyl((6.6,-1.5,.25),(7.6,2.6,.25),.12,BL,14); cyl((7.6,2.6,.25),(7.75,3.2,.25),.12,GO,14,.02); cyl((-7.6,2.2,0),(-7.6,2.2,.9),.8,TE,28); cyl((-7.6,2.2,.85),(-7.6,2.2,.9),.68,WD2,28); notes(-7.6,-1.8,.0,2,1.5); P['pgR']=[(.35,3.1,.47),(5.0,3.1,.47),(5.0,-3.1,.47),(.35,-3.1,.47)]; P['pgL']=[(-5.0,3.1,.47),(-.35,3.1,.47),(-.35,-3.1,.47),(-5.0,-3.1,.47)]; return (0,-6.4,12.0),(0,.0,0),40
def home():
    room(PK,FL,14,5.6,6,((-4.6,.2,1.5,4.9),),WD2); [mesh([(x0+i*.16,5.2-.10*(i%2),5.3) for i in range(7)]+[(x0+i*.16,5.2-.10*(i%2),.6) for i in range(7)],[(i,i+1,i+8,i+7) for i in range(6)],GO) for x0 in(-5.6,.3)]; box(-2.2,5.1,5.35,7.2,.1,.12,WD2); grp(ground,(0,0,-.6)); hills(260); [box(x,60+y,h/2,9,9,h,m) for x,y,h,m in((-26,0,15,CR),(-14,8,22,W2),(-2,0,12,RD2),(9,6,18,W1),(-36,10,19,BL2))]; [tree(x,34,8) for x in(-20,-8,4)]
    box(-.4,2.6,.5,2.6,1.5,.5,TE); box(-.4,3.35,1.2,2.6,.35,1.3,TE); [box(-.4+q*1.25,2.6,.85,.3,1.5,.7,TE) for q in(-1,1)]; table(3.6,2.8,1.6,1.2,1.0); cyl((3.6,2.8,1.07),(3.6,2.8,1.9),.06,GO,10); cyl((3.6,2.8,1.8),(3.6,2.8,2.5),.62,W1,24,.34); plant(-5.2,3.6,1.3); panel('ph',5.0,5.3,3.6,1.7,1.4,WD2); bagx(1.9,1.2); lib_people('s',-.5,2.1,1.75); return (.4,-8.0,2.4),(.4,2.4,2.2),36
def bagx(x,y,m=RD2): box(x,y,.62,.85,.45,1.05,m); [box(x+q,y-.24,.62,.05,.03,.9,WD2) for q in(-.22,0,.22)]; [cyl((x+q,y-.1,.06),(x+q,y+.1,.06),.07,DK,10) for q in(-.3,.3)]; [cyl((x+q,y+.1,1.1),(x+q,y+.1,1.6),.03,GY,8) for q in(-.2,.2)]; cyl((x-.2,y+.1,1.6),(x+.2,y+.1,1.6),.03,GY,8)
def phonet():
    box(0,0,-.1,30,20,.2,TE).pass_index=1; 
    def f():
        pts=[(1.75*np.sign(math.cos(a))*abs(math.cos(a))**.25,3.35*np.sign(math.sin(a))*abs(math.sin(a))**.25) for a in np.linspace(0,2*math.pi,60,endpoint=False)]; plate(pts,.34,DK); o=plate([(x*.92,y*.955) for x,y in pts],.05,PA); o.location=(0,0,.18)
    e=grp(f,(0,0,.2),0); P['q_s']=[(-1.55,3.12,.42),(1.55,3.12,.42),(1.55,-3.12,.42),(-1.55,-3.12,.42)]; cyl((4.6,2.4,0),(4.6,2.4,.9),.85,WH,30); cyl((4.6,2.4,.85),(4.6,2.4,.92),.72,WD2,30); box(-4.8,1.6,.1,2.9,4.0,.2,RD2,8); box(-4.75,1.6,.22,2.6,3.7,.06,PA,8); cyl((3.4,-2.8,.14),(6.6,-1.4,.14),.13,OR,12); plant(-7.4,3.4,1.0); P['pen']=[(2.0,-.4,.5)]; return (0,-5.6,11.6),(0,.0,0),36
def lounge():
    room(W2,FL,26,11,9.4,((-14,14,1.0,8.2),)); grp(ground,(0,0,-.6)); grp(lambda:jet(True),(-13,36,0),6); terminal(60,110,80); hills(300); panel('b',0,6.2,6.55,8.6,2.5,DK,0,DK); [cyl((q,6.2,7.7),(q,6.2,12),.05,DK,8) for q in(-3,3)]
    for x0 in(-8.8,-2.2,4.4): [ (box(x0+i*1.15,4.2,.62,1.0,.8,.14,BL),box(x0+i*1.15,4.65,1.15,1.0,.12,1.0,BL)) for i in range(4)]; box(x0+1.7,4.3,.35,4.4,.12,.12,GY); [box(x0+q,4.3,.2,.1,.7,.4,GY) for q in(.2,3.3)]
    [lib_people(f's{i}',x,3.9,1.75) for i,x in enumerate((-8.6,-6.3,-1.0,1.2,5.6,7.8))]; bagx(-4.0,2.2,OR); bagx(2.9,2.3,GN2); bagx(9.6,2.6,BL2); [lib_people(f'g{i}',x,y,1.75) for i,(x,y) in enumerate(((-10,-1.2),(6.4,-1.8),(-1.6,.2)))]; return (0,-11,2.9),(0,5,3.5),32
def dusk(): jet(); ramp(); world(); rp(); board('b',3.4,-13.8,2.0,4.2,2.1,-3); [lib_people(f'g{i}',x,y) for i,(x,y) in enumerate(((9.6,-12),(-7.6,-12.0)))]; return (-4.0,-31,2.6),(12.4,0,6.6),32
def city():
    box(0,300,-.1,2400,900,.2,GN2).pass_index=1; r=np.random.default_rng(11)
    for k,(y,n,hm) in enumerate(((190,34,58),(140,30,42),(100,24,26))):
        for i in range(n): x=(i-n/2)*(9.5-k*.6)+r.uniform(-2,2); h=r.uniform(.4,1)*hm; w=r.uniform(6,9.5); m=[CR,W1,BL2,PU,RD2,W2][int(r.integers(0,6))]; yy=y+r.uniform(-8,8); box(x,yy,h/2,w,8,h,m); [box(x-w*.30+(j%3)*w*.30,yy-4.1,3+q*4.4,w*.15,.3,1.9,GO if r.random()<.6 else GL) for q in range(int(h/4.8)) for j in range(3)]
    [tree(x,72+r.uniform(-8,8),r.uniform(9,14)) for x in np.linspace(-95,95,22)]; box(0,58,.1,600,14,.2,SK_).pass_index=2; return (0,-40,15),(0,90,33),32
import inspect
f=globals()[NAME]; loc,tgt,lens=f()
if NAME in('dusk','city'): SUN=(-30,-16,11)
if NAME in('scale0','office','vault','share','home','hangar','factory','counter','lounge','cabinf','window'): SUN=(-7,-16,15)
if NAME in('ledger','phonet','seatmap'): SUN=(-10,8,20)
c=bpy.data.cameras.new('c'); c.lens=lens; co=bpy.data.objects.new('c',c); bpy.context.collection.objects.link(co); co.location=loc; co.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); c.clip_end=9000; s.camera=co
l=bpy.data.lights.new('s','SUN'); l.energy=math.pi; l.angle=math.radians(.6); lo=bpy.data.objects.new('s',l); bpy.context.collection.objects.link(lo); lo.rotation_euler=(-Vector(SUN)).to_track_quat('-Z','Y').to_euler()
s.render.engine='CYCLES'; s.cycles.samples=20; s.cycles.use_denoising=False; s.cycles.max_bounces=0; s.render.film_transparent=True; s.render.resolution_x,s.render.resolution_y=W,H; s.render.resolution_percentage=PCT; s.view_settings.view_transform='Raw'
v=s.view_layers[0]; v.use_pass_diffuse_color=v.use_pass_diffuse_direct=v.use_pass_z=v.use_pass_normal=v.use_pass_ambient_occlusion=v.use_pass_object_index=True
s.world=bpy.data.worlds.new('w'); im=s.render.image_settings; im.media_type='MULTI_LAYER_IMAGE'; im.file_format='OPEN_EXR_MULTILAYER'; im.color_depth='32'; s.render.filepath=OUT; bpy.context.view_layer.update()
def pj(p): p=Vector(p); q=wv(s,co,p); return q.x*W,(1-q.y)*H,q.z
P['hz']=[(loc[0]+(tgt[0]-loc[0])*1e4,loc[1]+(tgt[1]-loc[1])*1e4,loc[2])]
json.dump({k:[pj(p) for p in v_] for k,v_ in P.items()},open(OUT.replace('.exr','.json'),'w')); bpy.ops.render.render(write_still=True)
