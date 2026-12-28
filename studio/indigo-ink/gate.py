"""real-proportion airport apron. flat passes only. gate.py <out.exr> [w h pct]"""
import bpy,math,sys,json,numpy as np
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view as wv
OUT=sys.argv[1]; W,H=1920,1080; PCT=int(sys.argv[2]) if len(sys.argv)>2 else 100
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
def jet():
    n=72; X=np.concatenate([6.2*np.linspace(0,1,34)**1.9,np.linspace(6.4,25.4,64),np.linspace(25.6,37.5,40)]); V=[];F=[];mi=[]
    for x in X:
        r,dz=fus(x); r=max(r,.01)
        for j in range(n): a=2*math.pi*j/n; V.append((x,r*math.cos(a),ZC+dz+r*1.03*math.sin(a)))
    for i in range(len(X)-1):
        for j in range(n): F.append((i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j)); a=2*math.pi*(j+.5)/n; xm=(X[i]+X[i+1])/2; mi.append(1 if math.sin(a)<-.38-.0*xm or xm>29.2+1.5*math.sin(a) else 0)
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
        cyl((17.7,q*3.8,2.7),(17.7,q*3.8,.6),.14,GY,12)
        for d in(-.45,.45): cyl((17.7,q*3.8+d-.2,.58),(17.7,q*3.8+d+.2,.58),.58,TY,32); cyl((17.7,q*3.8+d-.21,.58),(17.7,q*3.8+d+.21,.58),.26,GY,20)
    plate([(28.6,5.45),(31.6,6.2),(35.6,11.9),(37.9,11.9),(36.9,5.7)],.30,BL,'y'); plate([(33.1,8.35),(35.65,11.9),(37.9,11.9),(37.45,9.4)],.32,BL2,'y')
    cyl((5.0,0,2.0),(5.0,0,.4),.11,GY,12); [(cyl((5.0,d-.12,.40),(5.0,d+.12,.40),.40,TY,28),cyl((5.0,d-.13,.40),(5.0,d+.13,.40),.18,GY,16)) for d in(-.28,.28)]
def ramp():
    """switchback boarding ramp to the front left door"""
    y0=-3.35; zt=2.95; L_=10.0; xb=5.0-L_; a=math.atan(zt/2/L_)
    for k in(0,1):
        y=y0-.0-k*1.75; zz=zt*(.75-.5*k); ln=L_/math.cos(a); box((5.0+xb)/2,y,zz-.08,ln,1.55,.16,YL,0,-math.degrees(a)*(1 if k==0 else -1)); sg=1 if k==0 else -1
        for e in(-1,1):
            yy=y+e*.76; za,zb=(zt/2,zt) if k==0 else (zt/2,0)
            cyl((xb,yy,za+1.05),(5.0,yy,zb+1.05),.045,WH,8)
            for i in range(6): u=i/5; x=xb+(5.0-xb)*u; z=za+(zb-za)*u; cyl((x,yy,z),(x,yy,z+1.05),.03,GY,8)
        for i in range(1,3):
            u=i/3; x=xb+(5-xb)*u; z=(zt/2+(zt/2)*u) if k==0 else zt/2*(1-u)
            if z>.5: [cyl((x,y+e*.6,0),(x,y+e*.6,z-.1),.05,GY,8) for e in(-1,1)]
    box(xb-.95,y0-.87,zt/2-.08,1.95,3.35,.16,YL); [cyl((xb-1.85,y0-.87+q,0),(xb-1.85,y0-.87+q,zt/2+1.05),.05,GY,8) for q in(-1.6,0,1.6)]; [cyl((xb-1.85,y0-2.47,zt/2+h),(xb-1.85,y0+.73,zt/2+h),.035,WH,8) for h in(.55,1.05)]
    box(5.05,y0+.38,zt-.08,1.7,2.4,.16,YL)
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
jet(); ramp(); world(); tug(17.5,-9.2,8)
CAM=dict(loc=(-13.0,-27.5,3.7),tgt=(8.2,0,5.0),lens=34)
c=bpy.data.cameras.new('c'); c.lens=CAM['lens']; co=bpy.data.objects.new('c',c); bpy.context.collection.objects.link(co); co.location=CAM['loc']; co.rotation_euler=(Vector(CAM['tgt'])-Vector(CAM['loc'])).to_track_quat('-Z','Y').to_euler(); c.clip_end=2000; s.camera=co
l=bpy.data.lights.new('s','SUN'); l.energy=math.pi; l.angle=math.radians(.6); lo=bpy.data.objects.new('s',l); bpy.context.collection.objects.link(lo); lo.rotation_euler=(Vector((0,0,0))-Vector((-16,-14,17))).to_track_quat('-Z','Y').to_euler()
s.render.engine='CYCLES'; s.cycles.samples=24; s.cycles.use_denoising=False; s.cycles.max_bounces=0; s.render.film_transparent=True; s.render.resolution_x,s.render.resolution_y=W,H; s.render.resolution_percentage=PCT; s.view_settings.view_transform='Raw'
v=s.view_layers[0]; v.use_pass_diffuse_color=v.use_pass_diffuse_direct=v.use_pass_z=v.use_pass_normal=v.use_pass_ambient_occlusion=v.use_pass_object_index=True
s.world=bpy.data.worlds.new('w'); im=s.render.image_settings
try: im.media_type='MULTI_LAYER_IMAGE'
except Exception as e: print(e)
im.file_format='OPEN_EXR_MULTILAYER'; im.color_depth='32'; s.render.filepath=OUT; bpy.context.view_layer.update()
pts={'%d_%d'%(k,i):None for k in(0,1) for i in range(0)}
def pj(p): q=wv(s,co,Vector(p)); return q.x*W,(1-q.y)*H,q.z
y0=-3.35; P={}
for k in(0,1):
    for i in range(11): u=i/10; x=-5+10*u; z=2.95*(.5+.5*u) if k==0 else 2.95*.5*(1-u); P[f'r{k}_{i}']=[pj((x,y0-k*1.75,z)),pj((x,y0-k*1.75,z+1.7))]
for i,(x,y) in enumerate(((6.8,-6.0),(8.6,-7.0),(10.4,-6.4),(-8.6,-10.5),(3.3,-9.2),(13.6,-12.2),(-3.4,-14.2),(1.2,-13.4))): P[f'g{i}']=[pj((x,y,0)),pj((x,y,1.7))]
json.dump(P,open(OUT.replace('.exr','.json'),'w')); bpy.ops.render.render(write_still=True)
