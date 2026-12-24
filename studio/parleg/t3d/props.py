from b3d import *
import os
OUT='/home/claude/studio/projects/parleg/t3d/s/'
which=sys.argv[1]; T='t' in sys.argv[2:]
def ortho(w,h,span,sp,elev=0,z=0):
    s=reset(w,h,sp); d=bpy.data.cameras.new('c'); d.type='ORTHO'; d.ortho_scale=span; o=bpy.data.objects.new('c',d); bpy.context.collection.objects.link(o); e=math.radians(elev); o.location=(0,-20*math.cos(e),z+20*math.sin(e)); o.rotation_euler=(math.radians(90)-e,0,0); s.camera=o
    area((-5,-6,7),(0,0,z),2.4,1000,(1,.95,.87)); area((6,-6,2),(0,0,z),4,330); area((1,5,7),(0,0,z),3,900,(1,.9,.75)); return s
def lathe(prof,n=96,name='l',fn=None):
    V=[];F=[]
    for i,(r,z) in enumerate(prof):
        for j in range(n):
            a=2*math.pi*j/n; rr=r*(fn(a,i) if fn else 1); V.append((rr*math.cos(a),rr*math.sin(a),z))
    for i in range(len(prof)-1):
        for j in range(n): F.append((i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j))
    me=bpy.data.meshes.new(name); me.from_pydata(V,[],F); me.polygons.foreach_set('use_smooth',[True]*len(F)); me.update(); return me
def box(x,y,z,sx,sy,sz,m,bev=.04):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z)); o=bpy.context.object; o.scale=(sx,sy,sz); bpy.ops.object.transform_apply(scale=True); b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=4; o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o
if which=='bis':
    for nm,tx in (('bis','PARLE-G'),('plain','GLUCOSE')):
        ortho(900,620,3.3,24 if T else 44,0); put(biscuit(nm,txt=tx,res=1300),(0,0,0),(80,0,0)); render(OUT+nm+'.png')
if which=='tum':
    N=48; s=ortho(420,420,3.7,16); o=put(biscuit('b',txt='GLUCOSE',res=700),(0,0,0))
    for i in range(0,N,24 if T else 1): u=2*math.pi*i/N; o.rotation_euler=(math.radians(80)+.55*math.sin(u),.35*math.sin(u+1),.75*math.sin(u+2.2)); render(OUT+'tum%02d.png'%i)
if which=='lay':
    for k in range(3): ortho(900,480,3.4,24 if T else 48,17); put(biscuit('b%d'%k,res=900,seed=k*40),(0,0,0),(0,0,(4,-5,2)[k])); render(OUT+'lay%d.png'%k)
if which=='coin':
    for nm,tx,sil in (('5','₹5',0),('6','₹6',1),('50p','50p',1)):
        s=ortho(560,560,3.3,20); me=coin(txt=tx,res=600)
        if tx=='50p': me=coin(txt='50',res=600)
        if sil:
            for j,(c,ro) in enumerate((((.72,.76,.84),.24),((.10,.12,.17),.35))): b=me.materials[j].node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=ro
        area((-3.2,-9,3.0),(0,0,.4),3.2,420,(1,.96,.88)); o=put(me,(0,0,0)); bpy.ops.mesh.primitive_cylinder_add(radius=1.485,depth=.19,vertices=128,location=(0,0,0)); y=bpy.context.object; y.data.materials.append(me.materials[0]); y.parent=o; N=36 if nm=='5' else 36
        for i in (range(0,N,9) if T else [j for j in range(N) if nm=='5' or min(j,N-j)<=5]):
            if os.path.exists(OUT+'coin%s_%02d.png'%(nm,i)): continue
            o.rotation_euler=(math.radians(90),0,2*math.pi*i/N); render(OUT+'coin%s_%02d.png'%(nm,i))
if which=='pack':
    for r in (1.7,2.2,2.8,3.5,4.4):
        W0=2*r; s=ortho(1000,int(1000/(W0+.3)*2.3),W0+.3,24 if T else 44,0); W=760; H=int(W/r); yy,xx=np.mgrid[0:H,0:W].astype(np.float32); X=(xx/(W-1)-.5)*W0; Y=(yy/(H-1)-.5)*2; e=(W0/2-np.abs(X)); cr=.20
        body=np.clip((e-cr)/.55,0,1); pf=np.sin(body*math.pi/2)**.8; h=.42*pf*np.sqrt(np.clip(1-np.abs(Y)**2.6,0,1))
        crimp=(e<cr); h+=np.where(crimp,.016*np.sin(Y*2*math.pi/.085*1.0)*0+.018*np.sin(e*2*math.pi/.05),0)
        fold=np.zeros_like(h); g=np.random.default_rng(int(r*10))
        for sd in (-1,1):
            for _ in range(9): y0=g.uniform(-.9,.9); L=g.uniform(.35,.9); ss=(X*sd+W0/2-cr); yy_=y0*(1-.35*np.clip(ss/L,0,1)); fold+=g.uniform(.02,.05)*np.exp(-((Y-yy_)/g.uniform(.025,.05))**2)*np.exp(-np.clip(ss,0,9)/L*2)*(ss>0)
        h+=fold+(noise(H,W,150,3)-.5)*.05+(noise(H,W,45,4)-.5)*.022
        zz=1+.028*np.sign(np.sin(Y*2*math.pi/.085))*0; XX=X.copy(); saw=np.abs(((Y/.09)%1)-.5)*.07; XX=np.where(crimp,X+np.sign(X)*(saw-.035)*(1-e/cr),X)
        V=np.stack([XX.ravel(),Y.ravel()*(.93+.07*(1-pf.ravel()*.0)),h.ravel()],1); i=np.arange(H*W).reshape(H,W); F=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4); me=bpy.data.meshes.new('p'); me.vertices.add(len(V)); me.vertices.foreach_set('co',V.astype(np.float32).ravel()); me.loops.add(F.size); me.loops.foreach_set('vertex_index',F.astype(np.int32).ravel()); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start',np.arange(0,F.size,4,dtype=np.int32)); me.update(calc_edges=True); me.polygons.foreach_set('use_smooth',np.ones(len(F),bool))
        m=mat('pl',(.55,.55,.55),.22); m.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value=.6; me.materials.append(m); put(me,(0,0,0),(90,0,0)); render(OUT+'pack%.1f.png'%r)
if which=='sack':
    ortho(700,800,3.2,24 if T else 44,12,1.45); g=np.random.default_rng(3); ph=g.uniform(0,6,(6,)); prof=[(0,.02),(.75,.0),(1.0,.10),(1.13,.4),(1.18,.85),(1.12,1.35),(.98,1.8),(.72,2.15),(.52,2.3),(.47,2.36),(.55,2.46),(.72,2.66),(.80,2.80),(.74,2.80),(.45,2.55)]
    from scipy.interpolate import PchipInterpolator as PI
    u=np.arange(len(prof)); uu=np.linspace(0,len(prof)-1,130); P_=np.array(prof); pr=list(zip(PI(u,P_[:,0])(uu),PI(u,P_[:,1])(uu)))
    def fn(a,i):
        z=pr[i][1]; w=.012+.05*np.clip((z-1.7)/.7,0,1); return 1+w*math.sin(a*15+ph[0])+w*.7*math.sin(a*23+ph[1])+.03*math.sin(a*3+z*2+ph[2])+.02*math.sin(a*5-z*4)
    me=lathe(pr,300,'s',fn); m=mat('jute',(.62,.40,.19),.9); nt=m.node_tree; b=nt.nodes['Principled BSDF']; tc=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping'); wv=nt.nodes.new('ShaderNodeTexWave'); wv.inputs['Scale'].default_value=14; wv.bands_direction='Z'; w2=nt.nodes.new('ShaderNodeTexWave'); w2.inputs['Scale'].default_value=14; w2.bands_direction='X'; ad=nt.nodes.new('ShaderNodeMath'); bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.55; bp.inputs['Distance'].default_value=.04; L=nt.links.new; L(tc.outputs['Object'],wv.inputs[0]); L(tc.outputs['Object'],w2.inputs[0]); L(wv.outputs[1],ad.inputs[0]); L(w2.outputs[1],ad.inputs[1]); L(ad.outputs[0],bp.inputs['Height']); L(bp.outputs[0],b.inputs['Normal']); me.materials.append(m); put(me,(0,0,0))
    bpy.ops.mesh.primitive_torus_add(major_radius=.51,minor_radius=.055,location=(0,0,2.37)); bpy.context.object.data.materials.append(mat('rp',(.35,.05,.02),.8)); render(OUT+'sack.png')
if which=='scale':
    ortho(900,560,3.3,24 if T else 44,14,.45); w=mat('wh',(.50,.54,.62),.3); box(0,0,.42,2.3,1.6,.62,w,.14); box(0,-.80,.42,1.5,.06,.40,mat('bz',(.02,.025,.03),.2),.03); box(0,-.835,.42,1.38,.02,.30,mat('sc',(.005,.03,.015),.12),.01); box(0,0,.80,2.75,1.9,.12,mat('mt',(.75,.78,.82),.22,1),.05); render(OUT+'scale.png')
if which=='chai':
    s=ortho(520,760,1.75,32 if T else 160,14,.62); s.cycles.max_bounces=12; s.cycles.film_transparent_glass=True
    rib=lambda a,i:1+.035*math.cos(a*10)*(1 if 3<i<60 else 0)
    hs=np.linspace(0,1.25,64); R_=lambda z:.36+.16*z/1.25; me=lathe([(0,0)]+[(R_(z),z) for z in hs]+[(R_(z)-.045,z) for z in hs[::-1] if z>.09]+[(0,.09)],160,'g',lambda a,i:1+.035*math.cos(a*10)*(1 if 4<i<48 else 0)); g=mat('gl',(1,1,1),.02); g.node_tree.nodes['Principled BSDF'].inputs['Transmission Weight'].default_value=1; g.node_tree.nodes['Principled BSDF'].inputs['IOR'].default_value=1.3; me.materials.append(g); put(me,(0,0,0))
    t=lathe([(0,.10)]+[(R_(z)-.055,z) for z in np.linspace(.10,1.12,40)]+[(0,1.125)],96,'t'); tm=mat('tea',(.40,.12,.022),.35); tm.node_tree.nodes['Principled BSDF'].inputs['Subsurface Weight'].default_value=.3; t.materials.append(tm); put(t,(0,0,0)); render(OUT+'chai.png')
if which=='fac':
    ortho(1100,760,5.2,24 if T else 44,12,1.35); br=mat('br',(.42,.085,.03),.75); rf=mat('rf',(.20,.055,.035),.6); wd=mat('win',(1,.72,.25),.3); wd.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=(1,.7,.25,1); wd.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.35; box(0,0,.85,4.4,2,1.7,br,.03)
    for i in range(4):
        x=-2.2+i*1.1; me=bpy.data.meshes.new('r'); me.from_pydata([(x,-1.03,1.7),(x+1.08,-1.03,1.7),(x,-1.03,2.3),(x,1,1.7),(x+1.08,1,1.7),(x,1,2.3)],[],[(0,1,2),(3,5,4),(0,3,4,1),(1,4,5,2),(0,2,5,3)]); me.materials.append(rf); put(me,(0,0,0))
    c=lathe([(0,1.5),(.21,1.5),(.17,3.1),(.21,3.12),(.21,3.22),(.13,3.22),(.13,3.0)],64,'c'); c.materials.append(br); put(c,(1.75,.2,0))
    for x in (-1.75,-1.05,1.05,1.75): box(x,-1.0,.62,.42,.08,.50,mat('fr',(.9,.88,.8),.5),.02); box(x,-1.04,.62,.34,.06,.42,wd,.01)
    box(0,-1.0,.42,.7,.10,.84,mat('dr',(.09,.03,.015),.5),.02); box(0,-1.06,1.32,2.7,.10,.50,mat('sg',(.72,.72,.68),.5),.04); render(OUT+'fac.png')
if which=='snap':
    s=ortho(1000,800,5.0,16); cut=lambda X,Y:.12*np.sin(Y*4.2+.6)-X*1.0; cut2=lambda X,Y:-(.12*np.sin(Y*4.2+.6)-X)
    a=put(biscuit('L',brk=cut,res=1100),(0,0,0)); b=put(biscuit('R',brk=cut2,res=1100),(0,0,0)); m=mat('cr',(.72,.36,.10),.8); g=np.random.default_rng(6); cs=[]
    for i in range(38):
        z=.015+.06*g.random()**2; bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=z,location=(0,0,0)); o=bpy.context.object
        for v in o.data.vertices: v.co*=g.uniform(.65,1.25)
        o.data.materials.append(m); cs.append((o,g.normal()*.05,g.uniform(-.8,.8),g.normal()*2.0,g.uniform(.2,3.0),g.uniform(-3,-.5)))
    N=30; fr=(6,14) if T else range(N)
    for i in fr:
        t=i/30; q=max(0,t-.06); a.rotation_euler=(math.radians(80),-.10*min(1,q*4)-.05*q,.12*min(1,q*5)); a.location=(-.18*min(1,q*6)-.15*q,0,0)
        b.rotation_euler=(math.radians(80)+1.2*q,.18*min(1,q*4)+1.3*q*q+.5*q,-.35*min(1,q*5)-.6*q); b.location=(.22*min(1,q*6)+1.0*q,-.6*q,.5*q-3.4*q*q)
        for o,x,y,vx,vz,vy in cs: o.location=(x+vx*q,vy*q,y+vz*q-4*q*q); o.rotation_euler=(vx*q*4,vz*q*3,0); o.hide_render=q<=0
        render(OUT+'snap%02d.png'%i)

if which=='per':
    for k,(cl,sk_) in enumerate((((.80,.10,.03),(.48,.22,.10)),((.02,.28,.75),(.56,.28,.14)),((.02,.42,.16),(.40,.17,.075)),((.85,.42,.01),(.52,.25,.12)))):
        ortho(480,800,3.0 if 0 else 3.0,24 if T else 48,8,1.35); b=mat('b',cl,.45); sm=mat('s',sk_,.5); sm.node_tree.nodes['Principled BSDF'].inputs['Subsurface Weight'].default_value=.15; hr=mat('h',(.015,.01,.01),.5)
        me=lathe([(0,.0),(.50,0),(.58,.06),(.62,.5),(.64,.95),(.58,1.25),(.42,1.45),(.20,1.55),(0,1.57)],96,'b'); mod=put(me,(0,0,0)); me.materials.append(b); ss=mod.modifiers.new('s','SUBSURF'); ss.levels=ss.render_levels=2
        for sx in (-1,1): bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=48,ring_count=24,location=(sx*.66,-.05,.88)); o=bpy.context.object; o.scale=(.15,.17,.46); o.rotation_euler=(0,-sx*.14,0); o.data.materials.append(b); bpy.ops.object.shade_smooth(); bpy.ops.mesh.primitive_uv_sphere_add(radius=.13,location=(sx*.74,-.10,.42)); o=bpy.context.object; o.data.materials.append(sm); bpy.ops.object.shade_smooth()
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.50,segments=64,ring_count=32,location=(0,0,1.98)); o=bpy.context.object; o.scale=(.95,.92,1.03); o.data.materials.append(sm); bpy.ops.object.shade_smooth()
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.535,segments=64,ring_count=32,location=(0,.09,2.08)); o=bpy.context.object; o.scale=(.97,.93,.98); o.data.materials.append(hr); bpy.ops.object.shade_smooth()
        for sx in (-1,1): bpy.ops.mesh.primitive_uv_sphere_add(radius=.052,location=(sx*.17,-.455,1.96)); o=bpy.context.object; o.scale=(1,.5,1.25); o.data.materials.append(hr); bpy.ops.object.shade_smooth()
        render(OUT+'per%d.png'%k)

if which=='shop':
    ortho(1000,820,4.6,24 if T else 48,10,1.45); wl=mat('w',(.62,.52,.36),.6); dk=mat('d',(.02,.03,.05),.5); rd=mat('r',(.62,.02,.03),.45); wh=mat('wh',(.72,.72,.70),.45); wdm=mat('wd',(.22,.085,.03),.5); nv=mat('n',(.03,.10,.30),.6)
    box(0,0,1.4,3.8,1.4,2.8,wl,.03); box(0,-.74,2.65,3.9,.14,.52,dk,.03); box(-.57,-.70,1.12,2.35,.06,1.42,nv,.02)
    for z in (.42,.86,1.30): box(-.57,-.86,z+.02,2.35,.30,.05,wdm,.01)
    box(1.28,-.72,.95,.82,.08,1.85,wdm,.03); box(1.0,-.80,.95,.05,.08,.25,mat('g',(.9,.6,.1),.25,1),.02)
    N=11
    for i in range(N):
        x0=-2.05+i*4.1/N; w_=4.1/N; V=[];F=[]
        for a in range(13):
            for b_ in range(9):
                u=a/12; v=b_/8; V.append((x0+w_*u,-.70-.62*v,2.38-.40*v-(.10*math.sin(math.pi*u) if b_==8 else 0)))
        for a in range(12):
            for b_ in range(8): F.append((a*9+b_,(a+1)*9+b_,(a+1)*9+b_+1,a*9+b_+1))
        me=bpy.data.meshes.new('aw'); me.from_pydata(V,[],F); me.materials.append(rd if i%2==0 else wh); put(me,(0,0,0))
    box(0,-.3,.03,4.1,2.1,.10,mat('st',(.35,.33,.32),.8),.02); render(OUT+'shop.png')
