import sys,os; W0=sys.argv[1]; DR='d' in sys.argv; sys.argv=['emi.py','none']+(['d'] if DR else [])
src=open('/home/claude/studio/projects/ring/ring.py').read()
src=src[:src.index('globals()[W_]()')].replace("W_=sys.argv[1]","W_=''").replace("sys.argv=['emi.py','none']+(['d'] if DR else [])","pass").replace("DR='d' in sys.argv;","")
exec(src); H='/home/claude/studio/projects/hisaab/q/'
def cam(s,sp): s.render.resolution_x,s.render.resolution_y=1920,1080; s.render.resolution_percentage=40 if DR else 100; c=s.cycles; c.samples=16 if DR else sp; c.use_adaptive_sampling=False; c.max_bounces=12; c.transmission_bounces=10; c.sample_clamp_indirect=6
def mk(n,v): P[n]=Vector(v)
def out(n):
    s=bpy.context.scene; bpy.context.view_layer.update(); json.dump({k:(lambda v:(v.x*1920,(1-v.y)*1080))(wv(s,s.camera,Vector(p))) for k,p in P.items()},open(H+n+'.json','w')); s.render.filepath=H+n+'.png'; bpy.ops.render.render(write_still=True)
def glass():
    gl=bpy.data.materials.new('gl'); gl.use_nodes=True; b=gl.node_tree.nodes['Principled BSDF']; b.inputs['Transmission Weight'].default_value=1; b.inputs['Roughness'].default_value=.02; b.inputs['IOR'].default_value=1.45
    g=lathe([(0,0),(.70,0),(.74,.05),(.76,.3),(.80,1.2),(.98,2.75),(1.0,2.80),(.95,2.80),(.76,1.25),(.71,.34),(.68,.24),(0,.24)]); g.materials.append(gl)
    for v in g.vertices:
        x,y,z=v.co; r=math.hypot(x,y)
        if r>.73 and .1<z<1.9: k=1+.03*abs(math.cos(math.atan2(y,x)*7))*min(1,(1.9-z)/.5); v.co.x*=k; v.co.y*=k
    return g
def sect(a0,a1,R,r0,t,m,y,off=0):
    a=np.radians(np.linspace(a0,a1,60)); pts=[(R*math.sin(q),R*math.cos(q)) for q in a]+([(r0*math.sin(q),r0*math.cos(q)) for q in a[::-1]] if r0>0 else [(0,0)])
    n=len(pts); V=[(x,y0,z) for y0 in(0,t) for x,z in pts]; F=[tuple(range(n)),tuple(range(n,2*n))[::-1]]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)]; me=bpy.data.meshes.new('s'); me.from_pydata(V,[],F); me.materials.append(m); o=put(me,(0,0,0)); md=math.radians((a0+a1)/2); o.location=(off*math.sin(md),y,off*math.cos(md)); q=o.modifiers.new('b','BEVEL'); q.width=.025; q.segments=3; return o
def f1():
    s=stage((.040,.030,.17),(-1.75,0,2.05),14.6,8,kp=1500); lights(); cam(s,72); br=gold((.80,.50,.17),.26); au=gold(); cr=mat('cr',(.80,.70,.52),.6); gy=mat('gy',(.10,.105,.12),.55); dk=mat('dk',(.03,.022,.02),.35); hd=mat('hd',(.85,.80,.70),.35)
    r=root((.55,.2,1.98),(0,0,-10)); R=1.72; ob=[]
    bpy.ops.mesh.primitive_torus_add(major_radius=R+.10,minor_radius=.15,major_segments=160,minor_segments=32,rotation=(math.pi/2,0,0)); t=bpy.context.object; t.data.materials.append(br); bpy.ops.object.shade_smooth(); ob.append(t)
    ob.append(sect(0,359.9,R,0,.35,cr,.02)); ob.append(sect(-90,180,R*.80,.0,.08,gy,-.09)); ob.append(sect(184,266,R*.98,.0,.26,au,-.36,.12))
    for h in range(12):
        a=math.radians(h*30); 
        if 180<h*30<270: continue
        w=.05 if h%3 else .085; o=box(0,-.03,R*.90,w,.05,.20,dk,.01); o.rotation_euler=(0,a,0); ob.append(o)
    for a,L_,w in((180,.95,.11),(0,1.42,.07)):
        q=math.radians(a+ (4 if a==180 else -4)*0); o=box(0,-.46,L_/2,w,.05,L_,hd,.02); o.rotation_euler=(0,q,0); ob.append(o)
    bpy.ops.mesh.primitive_cylinder_add(radius=.13,depth=.16,vertices=64,location=(0,-.47,0),rotation=(math.pi/2,0,0)); o=bpy.context.object; o.data.materials.append(br); bpy.ops.object.shade_smooth(); ob.append(o)
    for x in(-1,1): ob.append(tube([(x*.95,.15,-1.55),(x*1.15,.15,-1.96)],.09,br))
    for o in ob: o.parent=r
    g=put(glass(),(2.65,-.75,0)); g.scale=(.62,)*3
    f=lathe([(0,.235),(.685,.235),(.725,.35),(.775,1.25),(.935,2.42),(.90,2.45),(0,2.45)]); f.materials.append(mat('ch',(.40,.135,.035),.3)); o=put(f,(2.65,-.75,0)); o.scale=(.62,)*3
    W=r.matrix_world; mk('gold',W@Vector((-.95,-.4,-.80))); mk('off',W@Vector((.55,-.1,.55))); out('f1')
def f2():
    s=stage((.006,.080,.095),(-1.60,0,1.55),13.0,9,kp=1500); lights(); cam(s,90); put(glass(),(.65,0,0))
    a=lathe([(0,.235),(.685,.235),(.725,.35),(.772,1.21),(0,1.21)]); a.materials.append(mat('c1',(.17,.040,.010),.35)); put(a,(.65,0,0))
    b=lathe([(0,1.22),(.773,1.22),(.775,1.25),(.935,2.42),(.90,2.45),(0,2.45)]); b.materials.append(mat('c2',(.95,.50,.06),.25)); put(b,(.65,0,0))
    m=coinmat(); rg=np.random.default_rng(5)
    for x,y,n in((2.15,.35,7),(2.95,.15,3)):
        for i in range(n): coin3((x+rg.uniform(-.03,.03),y+rg.uniform(-.03,.03),.045+i*.09),(0,0,rg.uniform(0,360)),m,.44)
    mk('low',(.65-.62,-.45,.75)); mk('up',(.65-.70,-.45,1.9)); out('f2')
def f3():
    s=stage((.50,.235,.045),(-1.70,0,2.05),15.6,8,kp=1050); lights(); cam(s,72); st=mat('st',(.72,.73,.75),.24,1); au=gold(); z=.02; cx=.45; sc=3.0/350
    items=(('tum',125,au),('food',112,mat('fd',(.55,.055,.012),.35)),('box',14,mat('bx',(.80,.72,.58),.5)),('gst',15,mat('gs',(.55,.015,.02),.3)),('app',84,mat('ap',(.006,.030,.15),.35)))
    for n,v,m in items:
        h=v*sc; e=min(.07,h*.4); p=[(0,0),(1.12-e,0)]+[(1.12-e+e*math.sin(a),e-e*math.cos(a)) for a in np.linspace(0,math.pi/2,8)]+[(1.12-e+e*math.cos(a),h-e+e*math.sin(a)) for a in np.linspace(0,math.pi/2,8)]+[(0,h)]
        l=lathe(p); l.materials.append(m); put(l,(cx,0,z)); 
        if h>.4: rr_=lathe([(1.10,0),(1.17,0),(1.18,.03),(1.17,.06),(1.10,.06)]); rr_.materials.append(st); put(rr_,(cx,0,z+h-.05))
        mk(n,(cx+1.02,-.45,z+h/2)); z+=h+.085
    l=lathe([(0,.16),(.5,.15),(.95,.10),(1.13,.02),(1.15,0),(1.10,0),(0,.0)][::-1]); l.materials.append(st); put(l,(cx,0,z)); tube([(cx-.38,0,z+.12),(cx-.34,0,z+.34),(cx,0,z+.42),(cx+.34,0,z+.34),(cx+.38,0,z+.12)],.045,st)
    out('f3')
globals()[W0]()
