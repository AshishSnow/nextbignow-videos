import sys,os; W0=sys.argv[1]; DR='d' in sys.argv; sys.argv=['emi.py','none']
src=open('/home/claude/studio/projects/ring/ring.py').read(); src=src[:src.index('globals()[W_]()')].replace("W_=sys.argv[1]","W_=''").replace("sys.argv=['emi.py','none']+(['d'] if DR else [])","pass").replace("DR='d' in sys.argv;",""); exec(src)
H='/home/claude/studio/projects/gym/'
# ---------- textured materials
def nodes(n,col,ro,me=0): m=mat(n,col,ro,me); nt=m.node_tree; return m,nt,nt.nodes['Principled BSDF'],nt.links.new
def nz(nt,L,sc,det=8,src='Object',st=None):
    tc=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=st or (1,1,1); L(tc.outputs[src],mp.inputs[0]); n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=sc; n.inputs['Detail'].default_value=det; L(mp.outputs[0],n.inputs[0]); return n
def ramp(nt,L,f,c0,c1,a=.35,b=.65): r=nt.nodes.new('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=a; e[1].position=b; e[0].color=(*c0,1); e[1].color=(*c1,1); L(f,r.inputs[0]); return r
def bump(nt,L,b,f,s,d=.02,nrm=None): p=nt.nodes.new('ShaderNodeBump'); p.inputs['Strength'].default_value=s; p.inputs['Distance'].default_value=d; L(f,p.inputs['Height']); nrm and L(nrm.outputs[0],p.inputs['Normal']); L(p.outputs[0],b.inputs['Normal']); return p
def wood(n,c0,c1,sc=1.2,st=(1,1,8),ro=.45):
    m,nt,b,L=nodes(n,c0,ro); a=nz(nt,L,sc*5,10,st=st); r=ramp(nt,L,a.outputs[0],c0,c1); L(r.outputs[0],b.inputs['Base Color']); bump(nt,L,b,a.outputs[0],.25,.01); return m
def rough(n,c0,c1,sc,s,ro=.9,d=.02,me=0):
    m,nt,b,L=nodes(n,c0,ro,me); a=nz(nt,L,sc,12); r=ramp(nt,L,a.outputs[0],c0,c1); L(r.outputs[0],b.inputs['Base Color']); f=nz(nt,L,sc*9,6); p=bump(nt,L,b,a.outputs[0],s,d); bump(nt,L,b,f.outputs[0],s*.6,d*.3,p); return m
def rubber(n='rub',c=(.018,.018,.02)):
    m,nt,b,L=nodes(n,c,.75); v=nt.nodes.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=26; tc=nt.nodes.new('ShaderNodeTexCoord'); L(tc.outputs['Object'],v.inputs[0]); r=ramp(nt,L,v.outputs[1],c,tuple(q*2.2 for q in c),.2,.9); s=ramp(nt,L,v.outputs[1],c,(.16,.18,.21),.965,.98); L(r.outputs[0],b.inputs['Base Color']); bump(nt,L,b,v.outputs[0],.35,.01); return m
def steel(n='stl',c=(.62,.63,.66),ro=.28,st=(1,1,40)):
    m,nt,b,L=nodes(n,c,ro,1); a=nz(nt,L,6,8,st=st); mr=nt.nodes.new('ShaderNodeMapRange'); mr.inputs[3].default_value=ro*.6; mr.inputs[4].default_value=ro*1.6; L(a.outputs[0],mr.inputs[0]); L(mr.outputs[0],b.inputs['Roughness']); bump(nt,L,b,a.outputs[0],.06,.005); return m
def castiron(n='ci',c=(.030,.031,.035)): return rough(n,c,tuple(q*1.7 for q in c),14,.35,.5,.012,.55)
def cloth(n,c,sc=70):
    m,nt,b,L=nodes(n,c,.95); tc=nt.nodes.new('ShaderNodeTexCoord'); w1,w2=[nt.nodes.new('ShaderNodeTexWave') for _ in(0,1)]; w2.bands_direction='Y'
    for w in(w1,w2): w.inputs['Scale'].default_value=sc; L(tc.outputs['Object'],w.inputs[0])
    a=nt.nodes.new('ShaderNodeMath'); a.operation='ADD'; L(w1.outputs[1],a.inputs[0]); L(w2.outputs[1],a.inputs[1]); f=nz(nt,L,3,6); p=bump(nt,L,b,f.outputs[0],.5,.12); bump(nt,L,b,a.outputs[0],.25,.006,p); b.inputs['Sheen Weight'].default_value=.4; return m
def brick(n,c0,c1,mo,sc=1.0):
    m,nt,b,L=nodes(n,c0,.9); tc=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value=(math.pi/2,0,0); L(tc.outputs['Object'],mp.inputs[0]); k=nt.nodes.new('ShaderNodeTexBrick'); k.inputs['Color1'].default_value=(*c0,1); k.inputs['Color2'].default_value=(*c1,1); k.inputs['Mortar'].default_value=(*mo,1); k.inputs['Scale'].default_value=sc; k.inputs['Mortar Size'].default_value=.018; k.inputs['Mortar Smooth'].default_value=.4; L(mp.outputs[0],k.inputs[0])
    a=nz(nt,L,5,10); mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=.75; r=ramp(nt,L,a.outputs[0],(.45,.45,.45),(1.25,1.2,1.15),.3,.7); L(k.outputs[0],mx.inputs[6]); L(r.outputs[0],mx.inputs[7]); L(mx.outputs[2],b.inputs['Base Color'])
    iv=nt.nodes.new('ShaderNodeMath'); iv.operation='SUBTRACT'; iv.inputs[0].default_value=1; L(k.outputs[1],iv.inputs[1]); p=bump(nt,L,b,iv.outputs[0],.8,.05); bump(nt,L,b,a.outputs[0],.4,.03,p); return m
# ---------- set
def setup(cam,tgt,lens,hdr,hs,sun=None,fs=None,fd=None,rot=0,spp=56,vol=0,ev=0):
    P.clear(); s=reset(1920,1080,20 if DR else spp); s.render.resolution_percentage=40 if DR else 100; s.render.film_transparent=False; c=s.cycles; c.use_adaptive_sampling=not DR; c.adaptive_threshold=.03; c.max_bounces=8; c.sample_clamp_indirect=4; c.volume_bounces=0; c.volume_step_rate=4
    s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - High Contrast'; s.view_settings.exposure=ev-.12
    nt=s.world.node_tree; bgn=nt.nodes['Background']; e=nt.nodes.new('ShaderNodeTexEnvironment'); e.image=bpy.data.images.load(H+'hdr/'+hdr+'.hdr'); mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value=(0,0,math.radians(rot)); tc=nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Generated'],mp.inputs[0]); nt.links.new(mp.outputs[0],e.inputs[0]); nt.links.new(e.outputs[0],bgn.inputs[0]); bgn.inputs[1].default_value=hs
    d=bpy.data.cameras.new('c'); d.lens=lens; o=bpy.data.objects.new('c',d); bpy.context.collection.objects.link(o); o.location=cam; o.rotation_euler=(Vector(tgt)-Vector(cam)).to_track_quat('-Z','Y').to_euler(); s.camera=o
    if fs: d.dof.use_dof=True; d.dof.aperture_fstop=fs; d.dof.focus_distance=(Vector(fd)-Vector(cam)).length
    if sun:
        l=bpy.data.lights.new('sun','SUN'); l.energy=sun[2]; l.color=sun[3]; l.angle=math.radians(sun[4]); k=bpy.data.objects.new('sun',l); bpy.context.collection.objects.link(k); k.rotation_euler=(Vector(sun[1])-Vector(sun[0])).to_track_quat('-Z','Y').to_euler()
    if vol:
        m=bpy.data.materials.new('v'); m.use_nodes=True; n=m.node_tree; n.nodes.clear(); v=n.nodes.new('ShaderNodeVolumeScatter'); v.inputs['Density'].default_value=vol; v.inputs['Anisotropy'].default_value=.35; q=n.nodes.new('ShaderNodeOutputMaterial'); n.links.new(v.outputs[0],q.inputs['Volume']); bpy.ops.mesh.primitive_cube_add(size=1,location=(0,-2,5)); o=bpy.context.object; o.scale=(23.9,25.9,9.9); o.data.materials.append(m)
    return s
def out(n):
    s=bpy.context.scene; bpy.context.view_layer.update(); json.dump({k:(lambda v:(v.x*1920,(1-v.y)*1080))(wv(s,s.camera,Vector(p))) for k,p in P.items()},open(H+'q/'+n+'.json','w')); s.render.filepath=H+'q/'+n+('d' if DR else '')+'.png'; bpy.ops.render.render(write_still=True)
def room(wallm,floorm,wx=-6,wy=5,win=None,wm=None,h=10):
    """back wall y=wy, left wall x=wx with a window hole (y0,y1,z0,z1)"""
    box(0,wy+.25,h/2,40,.5,h,wallm,0.001); box(0,-5,-.25,40,30,.5,floorm,0.001)
    if win:
        y0,y1,z0,z1=win; x=wx-.2
        for a,b,c,d in((-22,y0,0,22),(y1,wy+.5,0,22),(y0,y1,0,z0),(y0,y1,z1,22)): box(x,(a+b)/2,(c+d)/2,.4,b-a,d-c,wallm,.001)
        fm=wm or mat('fr',(.03,.03,.032),.4); n=3
        for i in range(n+1): box(x+.1,y0+(y1-y0)*i/n,(z0+z1)/2,.14,.09,z1-z0,fm,.01)
        for i in range(4): box(x+.1,(y0+y1)/2,z0+(z1-z0)*i/3,.14,y1-y0,.07,fm,.01)
def mir(o,loc,rz=0,sc=1):
    o.location=loc; o.rotation_euler=(0,0,math.radians(rz)); o.scale=(sc,)*3; return o
def cyl(r,h,loc,rot,m,b=.02,v=96):
    bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=h,vertices=v,location=loc,rotation=[math.radians(a) for a in rot]); o=bpy.context.object; q=o.modifiers.new('b','BEVEL'); q.width=b; q.segments=4; q.limit_method='ANGLE'; o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o
_pg={}
def peg(x,y,sc,kit,rz=0,arms=False,lie=None):
    """turned wooden person with a painted sports kit and a headband"""
    if 'b' not in _pg:
        _pg['b']=lathe([(0,0),(.30,0),(.34,.05),(.36,.35),(.33,.80),(.24,1.12),(.13,1.24),(0,1.26)]); _pg['h']=None
    k='k%d'%kit; C=[(.50,.025,.012),(.02,.12,.34),(.62,.32,.02),(.02,.20,.11),(.55,.50,.42),(.25,.04,.22)][kit]
    if k not in _pg:
        W_=wood('w_'+k,(.42,.20,.075),(.62,.36,.16)); K_=rough('p_'+k,C,tuple(q*.75 for q in C),18,.12,.5,.004); me=_pg['b'].copy(); me.materials.append(W_); me.materials.append(K_)
        for p in me.polygons: p.material_index=1 if .36<p.center.z<1.06 else 0
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.27,segments=48,ring_count=32); hd=bpy.context.object; bpy.ops.object.shade_smooth(); hd.data.materials.append(W_); hd.data.materials.append(K_)
        for p in hd.data.polygons: p.material_index=1 if .06<p.center.z<.14 else 0
        hm=hd.data; bpy.data.objects.remove(hd); _pg[k]=(me,hm)
    me,hm=_pg[k]; r=bpy.data.objects.new('pg',None); bpy.context.collection.objects.link(r)
    a=put(me,(0,0,0)); a.parent=r; h=put(hm,(0,0,1.42)); h.parent=r; r.location=(x,y,0); r.scale=(sc,)*3; r.rotation_euler=(0,0,math.radians(rz)); return r
def treadmill(x,y,rz,sc=1):
    r=root((x,y,0),(0,0,rz)); r.scale=(sc,)*3; bk=mat('tb',(.03,.03,.034),.38); st=steel('ts'); rb=rubber('tr',(.014,.014,.015)); rd=mat('tred',(.50,.02,.012),.35); sc_=mat('scr',(.01,.05,.07),.2); b=sc_.node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value=(.08,.75,.8,1); b.inputs['Emission Strength'].default_value=1.4
    ob=[box(0,0,.20,1.05,2.6,.20,bk,.06),box(0,-.05,.315,.78,2.35,.04,rb,.01),box(-.47,-.05,.33,.12,2.4,.06,st,.02),box(.47,-.05,.33,.12,2.4,.06,st,.02),box(0,1.22,.38,1.0,.5,.30,bk,.10)]+[tube([(q,1.15,.3),(q,1.32,1.75),(q,.95,1.85),(q,.35,1.80)],.045,st) for q in(-.46,.46)]+[box(0,1.28,1.92,1.05,.12,.50,bk,.05),box(0,1.205,1.95,.62,.02,.28,sc_,.02),box(0,1.20,1.74,.12,.03,.07,rd,.01)]
    for o in ob: o.parent=r
    return r
def plate(r,t,c,loc,rot):
    m=castiron('pl%g%g'%(r,c[0]),c); l=lathe([(.05,-t/2),(r*.34,-t/2),(r*.36,-t*.36),(r*.80,-t*.36),(r*.84,-t/2),(r*.97,-t/2),(r,-t*.40),(r,t*.40),(r*.97,t/2),(r*.84,t/2),(r*.80,t*.36),(r*.36,t*.36),(r*.34,t/2),(.05,t/2)]); l.materials.append(m); o=put(l,loc); o.rotation_euler=[math.radians(a) for a in rot]; return o
def dumbbell(x,y,z,rz,s,m,st):
    r=root((x,y,z),(0,0,rz)); ob=[cyl(.045,.62,(0,0,0),(0,90,0),st,.005,32)]
    for k in(-1,1): ob+=[cyl(.19,.12,(k*.26,0,0),(0,90,0),m,.03,6),cyl(.17,.10,(k*.36,0,0),(0,90,0),m,.03,6)]
    for o in ob: o.parent=r
    r.scale=(s,)*3
def rack(x,y,rz=0):
    r=root((x,y,0),(0,0,rz)); st=mat('rk',(.035,.036,.04),.4,.6); 
    for q in(-1.5,1.5): o=box(q,0,.75,.10,.5,1.5,st,.02); o.parent=r
    for z in(.45,.95,1.42): o=box(0,0,z,3.0,.42,.06,st,.01); o.parent=r
    m=castiron(); s=steel('ds'); bpy.context.view_layer.update()
    for z in(.45,.95,1.42):
        for i in range(5): p=r.matrix_world@Vector((-1.2+i*.6,-.02,z+.21)); dumbbell(*p,rz+90,.92,m,s)
def f1():
    """everyone came: small gym, crowd pouring in"""
    s=setup((2.6,-14.2,6.0),(.75,.4,1.95),37,'royal_esplanade_1k',.62,((-10,-4.2,7.4),(0,.8,0),17,(1,.66,.36),.5),fs=1.3,fd=(1.4,-1.6,1),vol=.007,ev=.55); area((9,-9,7),(1,0,1),5,420,(1,.86,.72)); area((-1,-2,11),(1,0,0),6,300,(.75,.85,1))
    room(brick('bk',(.20,.045,.022),(.30,.085,.045),(.24,.20,.17),1.25),rubber(),wx=-5.6,wy=4.2,win=(-4.4,3.0,1.5,7.6)); treadmill(-3.7,1.2,-28,1.12); treadmill(-1.9,1.9,-20,1.12); rack(.75,3.4)
    st=steel(); 
    for i,(x,c,r_) in enumerate(((3.3,(.40,.015,.01),.62),(3.62,(.012,.09,.30),.56),(3.9,(.45,.24,.012),.48))): plate(r_,.16,c,(x,3.72,r_),(0,78,0))
    cl=cloth('bag',(.30,.02,.012)); b=lathe([(0,0),(.40,0),(.46,.06),(.47,2.0),(.44,2.1),(0,2.12)]); b.materials.append(cl); put(b,(-4.4,-1.2,1.35)); [tube([(-4.4+.3*math.cos(a),-1.2+.3*math.sin(a),3.45),(-4.4,-1.2,4.6)],.02,st) for a in(0,2.1,4.2)]; tube([(-4.4,-1.2,4.6),(-4.4,-1.2,10)],.03,st)
    g=np.random.default_rng(6); n=0; pts=[]
    for i in range(4000):
        x,y=g.uniform(-2.3,8.8),g.uniform(-4.9,2.6)
        if x<-.2+.35*abs(y+1) and y>.2: continue
        if x<0 and y<-3.2: continue
        if any((x-a)**2+(y-b_)**2<.60**2 for a,b_ in pts): continue
        pts.append((x,y)); peg(x,y,g.uniform(.80,.98),int(g.integers(0,6)),g.uniform(0,360))
    print('people',len(pts)); mk('m',(1,0,1)); out('f1')
def mk(n,v): P[n]=Vector(v)
def bed():
    wd=wood('bw',(.13,.045,.016),(.26,.105,.04),1,(1,8,1)); sh=cloth('sh',(.62,.58,.50),90); bl=cloth('bl',(.025,.10,.24),60); r=[]
    box(1.2,1.6,.55,6.2,3.4,.45,wd,.06); box(4.25,1.6,1.35,.22,3.5,2.3,wd,.08); box(1.15,1.6,.98,5.9,3.2,.5,sh,.20)
    def soft(o,s,k,seed):
        q=o.modifiers.new('s','SUBSURF'); q.levels=q.render_levels=5; q.subdivision_type='CATMULL_CLARK'; t=bpy.data.textures.new('t%d'%seed,'CLOUDS'); t.noise_scale=k; d=o.modifiers.new('d','DISPLACE'); d.texture=t; d.strength=s; bpy.context.view_layer.objects.active=o; bpy.ops.object.shade_smooth()
    p=box(3.35,1.6,1.42,1.25,2.2,.55,cloth('pw',(.72,.68,.60),90),.0); soft(p,.10,.6,1)
    n=70; V=[]; F=[]; gx=np.linspace(-1.95,2.72,n); gy=np.linspace(-.35,3.55,n); g=np.random.default_rng(3)
    from mathutils import noise
    for y in gy:
        for x in gx:
            bd=.92*math.exp(-(abs(y-1.6)/.62)**2.6)*min(1,max(0,(x+1.2)/1.2))**.5; z=1.36+bd+.11*noise.noise((x*1.1,y*1.7,0))+.05*noise.noise((x*3,y*3.4,2)); e=max(0,abs(y-1.6)-1.62); z-=e*3.1; V.append((x,y,z))
    for i in range(n-1):
        for j in range(n-1): a=i*n+j; F.append((a,a+1,a+n+1,a+n))
    me=bpy.data.meshes.new('blk'); me.from_pydata(V,[],F); me.materials.append(bl); o=put(me,(0,0,0)); q=o.modifiers.new('so','SOLIDIFY'); q.thickness=.10; q=o.modifiers.new('ss','SUBSURF'); q.levels=q.render_levels=2; o.select_set(True); bpy.context.view_layer.objects.active=o; bpy.ops.object.shade_smooth()
    a=peg(0,0,1.15,0); a.rotation_euler=(0,math.radians(82),0); a.location=(1.85,1.6,1.50)
def f2():
    """the other 140: asleep, shoes and card untouched"""
    s=setup((-.1,-13.2,4.5),(-.1,.5,1.75),43,'venice_sunset_1k',.42,((-9,-3.4,6.4),(0,.9,0),18,(1,.68,.38),.45),fs=1.5,fd=(-1.7,-1.6,.6),rot=90,vol=.007,ev=.5); area((8,-9,7),(0,0,1),5,380,(1,.84,.70)); area((0,-3,11),(0,0,0),6,260,(.72,.85,1))
    room(rough('pl',(.035,.17,.18),(.055,.23,.24),2.2,.18,.92),wood('fl',(.10,.040,.016),(.22,.095,.04),.8,(1,9,1),.38),wx=-5.4,wy=4.4,win=(-4.2,3.0,1.6,7.2),wm=wood('wf',(.35,.25,.15),(.45,.33,.21))); bed()
    st=steel('cs',(.80,.58,.26),.25); wd=wood('nt',(.13,.045,.016),(.26,.105,.04)); box(-3.05,1.7,.75,1.5,1.4,1.5,wd,.05)
    # alarm clock 6:00
    r=root((-3.0,1.35,2.12),(0,0,-6)); cr=mat('cr',(.78,.70,.55),.6); dk=mat('dk',(.03,.022,.02),.4); ob=[cyl(.56,.34,(0,.12,0),(90,0,0),st,.05),cyl(.49,.03,(0,-.06,0),(90,0,0),cr,.01)]
    for a in range(12): q=math.radians(a*30); o=box(0,-.08,.41,.03 if a%3 else .05,.02,.09,dk,.003); o.rotation_euler=(0,q,0); ob.append(o)
    ob+=[box(0,-.09,-.13,.055,.02,.27,dk,.004),box(0,-.10,.19,.035,.02,.38,dk,.004)]
    for k in(-1,1): bpy.ops.mesh.primitive_uv_sphere_add(radius=.20,segments=48,ring_count=24,location=(k*.30,.12,.60)); o=bpy.context.object; o.scale=(1,1,.7); o.data.materials.append(st); bpy.ops.object.shade_smooth(); ob+=[o,tube([(k*.3,.12,-.42),(k*.42,.12,-.62)],.04,st)]
    ob.append(tube([(-.3,.12,.72),(-.2,.12,.92),(.2,.12,.92),(.3,.12,.72)],.03,st))
    for o in ob: o.parent=r
    # membership card leaning on a dumbbell
    def p(c,W,Hh):
        c.clear(skia.Color(150,14,16)); q=skia.Paint(AntiAlias=True,Color=skia.Color(246,232,205)); f=skia.Font(skia.Typeface.MakeFromFile('/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'),104); c.drawString('GYM CARD',60,170,f,q); f.setSize(170); c.drawString('1 SAAL',60,400,f,q); f.setSize(60); c.drawString('Aaye: 6 din',60,520,f,q); c.drawRect(skia.Rect.MakeXYWH(0,560,W,14),q)
    im=emboss_mat(cimg(p,1000,630)); im.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.3; g=bpy.data.meshes.new('cd'); g.from_pydata([(-1,0,-.63),(1,0,-.63),(1,0,.63),(-1,0,.63)],[],[(0,1,2,3)]); u=g.uv_layers.new(); u.data.foreach_set('uv',[0,0,1,0,1,1,0,1]); g.materials.append(im); o=put(g,(-2.65,-2.3,.60)); o.rotation_euler=(math.radians(-16),0,math.radians(-13)); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.035
    m=castiron(); dumbbell(-2.50,-1.75,.33,-10,1.75,m,steel('d2'))
    # shoe pair
    for k,(x,y,rz) in enumerate(((.05,-2.55,26),(1.95,-1.95,15))): shoe(x,y,rz)
    mk('b',(1.7,1.6,2.2)); out('f2')
def shoe(x,y,rz):
    r=root((x,y,0),(0,0,rz)); sm=rough('so',(.62,.58,.50),(.72,.68,.60),12,.1,.7,.005); up=cloth('up',(.42,.05,.015),110); lc=mat('lc',(.80,.76,.68),.8)
    X=np.linspace(0,1,40); hw=lambda t:.27*(math.sin(math.pi*min(1,max(0,t*.93+.05)))**.42)*(1-.16*math.exp(-((t-.42)/.16)**2)); rings=[]
    def shell(prof,m,cap=True):
        n=24; V=[]; F=[]
        for t in X:
            w,z0,z1=prof(t)
            for j in range(n): a=2*math.pi*j/n; ca,sa=math.cos(a),math.sin(a); V.append((-.9+1.8*t,w*np.sign(ca)*abs(ca)**.55,(z0+z1)/2+(z1-z0)/2*np.sign(sa)*abs(sa)**.55))
        for i in range(len(X)-1):
            for j in range(n): a=i*n+j; b=i*n+(j+1)%n; F.append((a,b,b+n,a+n))
        F+= [tuple(range(n))[::-1],tuple(range((len(X)-1)*n,len(X)*n))]; me=bpy.data.meshes.new('sh'); me.from_pydata(V,[],F); me.materials.append(m); o=put(me,(0,0,0)); o.parent=r; me.polygons.foreach_set('use_smooth',[True]*len(F)); return o
    shell(lambda t:(hw(t)*1.06+.01,0+.05*max(0,(t-.8)/.2)**2,.20),sm); shell(lambda t:(hw(t)*.95+.005,.15,float(np.interp(t,[0,.05,.32,.46,.62,.85,1],[.72,.80,.74,.62,.46,.36,.24]))),up)
    hole=mat('hl',(.012,.01,.01),.9); bpy.ops.mesh.primitive_uv_sphere_add(radius=.17,segments=48,ring_count=24,location=(-.55,0,.76)); o=bpy.context.object; o.scale=(1.75,.92,.35); o.data.materials.append(hole); bpy.ops.object.shade_smooth(); o.parent=r
    for i in range(5): t=.44+i*.06; z=float(np.interp(t,[.32,.46,.62,.85],[.74,.62,.46,.36])); X_=-.9+1.8*t; o=tube([(X_,-.15,z-.03),(X_+.02,0,z+.025),(X_,.15,z-.03)],.022,lc); o.parent=r
def f3():
    """cost per visit: a barbell that tips"""
    s=setup((0,-14.6,3.6),(0,0,3.15),42,'royal_esplanade_1k',.65,((-9,-3.4,7.2),(0,1.4,0),16,(1,.72,.44),.6),fs=1.8,fd=(0,-.4,2.4),vol=.006,ev=.55); area((8,-8,7),(1,0,2),4,420,(1,.85,.72)); area((0,-3,11),(0,0,0),6,300,(.78,.84,1))
    room(rough('cw',(.085,.05,.24),(.135,.085,.34),1.6,.35,.95,.04),rubber(),wx=-7.5,wy=3.6,win=(-5.5,3,1.4,8.4)); st=steel('br',(.68,.69,.72),.22,(40,1,1)); wd=wood('bl',(.20,.075,.025),(.36,.16,.06),1,(1,8,1))
    z=2.35; box(0,0,.45,1.5,1.5,.9,wd,.05); box(0,0,1.15,1.0,1.1,.5,wd,.05); poly_=lathe([(0,0),(.42,0),(.06,.86),(0,.9)]); poly_.materials.append(castiron()); put(poly_,(0,0,1.4))
    r=root((0,0,z),(0,9.5,0)); ob=[cyl(.075,8.4,(0,0,0),(0,90,0),st,.01,64)]+[cyl(.12,1.7,(k*3.35,0,0),(0,90,0),st,.02,64) for k in(-1,1)]+[cyl(.19,.12,(k*2.5,0,0),(0,90,0),st,.03,64) for k in(-1,1)]
    ob+=[plate(.62,.26,(.012,.17,.09),(-2.72,0,0),(0,90,0))]+[plate(R,.30,(.42,.016,.010),(2.74+i*.33,0,0),(0,90,0)) for i,R in enumerate((1.36,1.36,1.18))]
    for o in ob: o.parent=r
    W=None; bpy.context.view_layer.update(); mk('l',r.matrix_world@Vector((-2.8,0,.9))); mk('r',r.matrix_world@Vector((3.1,0,1.6)))
    rack(-5.0,2.7); rack(5.4,2.7); m=castiron(); dumbbell(-3.3,-2.1,.33,24,1.7,m,st); out('f3')
if W0 in globals() and __name__=='__main__' and W0!='none': globals()[W0]()
