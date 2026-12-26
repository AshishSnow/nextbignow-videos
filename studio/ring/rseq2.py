"""3D plates + sequences for the gold ring reel: rseq.py <what> [d] [from to step]"""
import sys,os,time
WH=sys.argv[1]; AR=sys.argv[2:]; sys.argv=['ring.py','none']+(['d'] if 'd' in AR else [])
s_=open('/home/claude/studio/projects/ring/ring.py').read(); exec(s_[:s_.index('globals()[W_]()')])
OUT='/home/claude/studio/projects/ring/'+('d/' if 'd' in AR else 'q/'); os.makedirs(OUT,exist_ok=True); nums=[int(a) for a in AR if a.isdigit()]; F0,F1,ST=(nums+[0,9999,1][len(nums):])[:3]; NS=14; PS=44
def cfg(sp): s=bpy.context.scene; c=s.cycles; c.samples=sp; c.use_adaptive_sampling=False; s.render.use_persistent_data=True; c.denoising_prefilter='FAST'; c.max_bounces=5; c.sample_clamp_indirect=5; s.render.image_settings.compression=30
def go(n): t=time.time(); bpy.context.scene.render.filepath=OUT+n+'.png'; bpy.ops.render.render(write_still=True); print(n,bpy.context.scene.cycles.samples,round(time.time()-t,1),flush=True)
def border(x0,y0,x1,y1): r=bpy.context.scene.render; r.use_border=True; r.use_crop_to_border=True; r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=x0/1080,x1/1080,1-y1/1920,1-y0/1920
def fs(n): return range(F0,min(F1,n),ST)
ex=lambda x:1-(1-min(1,max(0,x)))**3
def eio(x): x=min(1,max(0,x)); return x*x*(3-2*x)
PL='pl' in AR or not nums
def spin():
    s=stage((.012,.085,.062),(.12,0,1.72),10.6,11,kp=1500); lights(); au=gold(); R=1.50; r=root((-.30,0,R+.02),(0,0,33)); arc(0,360,R,.24,.95,au,r)
    if PL: cfg(PS); go('green')
    cfg(NS); border(90,560,850,1420)
    hf='h' in AR
    for f in fs(40): r.rotation_euler=(0,0,math.radians(33+(f+.5*hf)*4.5)); go(('spinh%02d' if hf else 'spin%02d')%f)
def split():
    s=stage((.075,.018,.055),(.12,0,2.02),10.4,9,kp=1500); lights(); au=gold(); mk=mat('mk',(.62,.66,.72),.32,1); gs=mat('gs',(.55,.012,.02),.28); R=1.62; r=root((0,0,R+.42),(0,0,20)); m0=.104*360; st=52
    arc(st+m0+10.5,st+360,R,.34,.85,au,r); a=arc(st,st+m0,R,.34,.85,mk,r); b=arc(st+m0,st+m0+10.5,R,.34,.85,gs,r,carve=False)
    def pose(u):
        for ob,ang,d in((a,st+m0/2,.46),(b,st+m0+5.2,.66)):
            t=math.radians(ang)
            for o in ob: o.location=(d*u*math.sin(t),0,d*u*math.cos(t))
    for n,ang,rad in(('g',250,R),('m',st+m0/2,R+.46),('t',st+m0+5.2,R+.66)): t=math.radians(ang); mark(n,r.matrix_world@Vector((rad*math.sin(t),-.42,rad*math.cos(t))))
    if PL: save('split'); cfg(PS); pose(0); go('plum0'); pose(1); go('plum1')
    cfg(NS); border(560,640,1060,1240)
    for f in fs(16): u=f/15; pose(ex(u)+.10*math.sin(math.pi*u)*(1-u)); go('split%02d'%f)
def scale():
    s=stage((.70,.55,.36),(0,0,1.95),11.3,10,kp=900); lights(); br=gold((.80,.50,.17),.28); au=gold(); H=3.70; L=1.68
    me=lathe([(0,0),(.95,0),(.95,.10),(.80,.16),(.28,.24),(.13,.36),(.085,.6),(.085,3.55),(.14,3.62),(.14,3.80),(.05,3.92),(0,4.05)]); me.materials.append(br); put(me,(0,.3,0)); beam=root((0,.3,H),(0,0,0)); tube([(-L,0,-.02,.55),(-L*.5,0,.05,.9),(0,0,.02,1.25),(L*.5,0,.05,.9),(L,0,-.02,.55)],.075,br).parent=beam; pans={}
    for sg in(-1,1):
        e=root((0,.3,H),(0,0,0)); pm=lathe([(0,0),(.55,.02),(.92,.13),(1.0,.22),(1.03,.22),(.95,.10),(.56,-.03),(0,-.05)]); pm.materials.append(br); put(pm,(0,0,-2.40)).parent=e
        for q in range(3): t=math.radians(90+120*q); tube([(0,0,-.04),(.98*math.cos(t),.98*math.sin(t),-2.19)],.014,br).parent=e
        pans[sg]=e
    w=lathe([(0,0),(.46,0),(.48,.03),(.48,.62),(.44,.68),(.16,.72),(.12,.80),(.19,.92),(.17,1.02),(0,1.06)]); w.materials.append(gold((.55,.36,.14),.33)); put(w,(0,0,-2.39)).parent=pans[1]; rg=root((0,0,0),(0,0,34)); arc(0,360,.60,.10,.38,au,rg)
    def pose(f):
        hit=9; u=f/30; th=.115 if f<hit else .115*math.exp(-(f-hit)*.13)*math.cos((f-hit)*.42); beam.rotation_euler=(0,th,0)
        for sg in(-1,1): pans[sg].location=(sg*L*math.cos(th),.3,H-sg*L*math.sin(th)); pans[sg].rotation_euler=(0,.05*math.sin(f*.5)*math.exp(-max(0,f-hit)*.10)*(f>=hit),0)
        z=pans[-1].location.z-2.40+.63; rg.location=(pans[-1].location.x,.3,z+(4.5*(1-(f/hit)**2) if f<hit else .22*abs(math.sin((f-hit)*.55))*math.exp(-(f-hit)*.3))); rg.rotation_euler=(0,0,math.radians(34+(hit-f)*9 if f<hit else 34)); bpy.context.view_layer.update()
    if PL: pose(80); mark('w',(L,-.20,1.66)); save('scale'); cfg(PS); go('cream')
    cfg(NS); border(30,540,1050,1240)
    for f in fs(40): pose(f); go('scale%02d'%f)
def melt():
    s=stage((.13,.018,.008),(0,0,2.05),10.8,9,kp=1000); lights(); au=gold(); R=1.35; r=root((0,0,R+1.15),(0,0,26)); hot=mat('hot',(1,.58,.12),.07,1); b=hot.node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value=(1,.42,.02,1); b.inputs['Emission Strength'].default_value=.55; arc(189,531,R,.30,.80,au,r); arc(171,189,R,.30,.80,hot,r,beads=False)
    pu=lathe([(0,.0),(.80,.0),(.78,.05),(.66,.09),(0,.10)]); pu.materials.append(hot); p=put(pu,(0,-.05,0)); p.scale=(1,.75,1); ld=bpy.data.lights.new('h','POINT'); ld.energy=45; ld.color=(1,.35,.08); ld.shadow_soft_size=.3; lo=bpy.data.objects.new('h',ld); bpy.context.collection.objects.link(lo); lo.location=(0,-.6,.7)
    me=bpy.data.meshes.new('d'); bpy.ops.mesh.primitive_uv_sphere_add(radius=.13,segments=40,ring_count=24); d=bpy.context.object; bpy.ops.object.shade_smooth(); d.data.materials.append(hot); mark('hot',(0,-.45,1.15))
    def pose(f):
        f%=20
        if f<9: u=f/9; d.location=(0,-.02,1.14-.16*u); d.scale=(.55+.45*u,)*2+(.6+1.1*u,)
        else: v=f-9; z=.98-.0085*v*v; d.location=(0,-.02,max(-.2,z)); d.scale=(.9,.9,1.35)
        k=1+.05*math.sin((f-18)*.9)*(f>=18 or f<6); p.scale=(k,.75*k,1)
    if PL: pose(4); save('melt'); cfg(PS); go('rust')
    cfg(NS); border(330,1010,750,1400)
    for f in fs(20): pose(f); go('melt%02d'%f)
def stacks():
    s=stage((.014,.062,.115),(0,0,1.95),11.6,12,kp=1500); lights(); au=gold((1,.60,.18),.2); rng=np.random.default_rng(5); th=.195; rad=.78
    cm=lathe([(0,0),(rad*.96,0),(rad,.02),(rad,th-.03),(rad*.97,th-.008),(rad*.86,th-.008),(rad*.84,th-.03),(0,th-.03)],96); cm.materials.append(au); C=[]
    for x,n in((-1.12,15),(1.12,15)):
        for i in range(n): o=put(cm,(x+rng.uniform(-.03,.03),rng.uniform(-.03,.03),i*th),); o.rotation_euler=(0,0,rng.uniform(0,6)); C.append(o)
    X=C[28:]; home=[o.location.copy() for o in X]
    def pose(f):
        for i,o in enumerate(X):
            q=f-i*9; z=5.5*(1-(q/8)**2) if 0<=q<8 else (9 if q<0 else .16*abs(math.sin((q-8)*.8))*math.exp(-(q-8)*.4)); o.location=home[i]+Vector((0,0,z)); o.rotation_euler[0]=.25*(1-min(1,max(0,q/8)))
    for n,p in(('L',(-1.12,-.5,15*th)),('R',(1.12,-.5,13*th)),('R2',(1.12,-.5,15*th)),('bL',(-1.12,-.8,0)),('bR',(1.12,-.8,0))): mark(n,p)
    if PL: save('stacks'); cfg(PS); pose(-1); go('navy0'); pose(99); go('navy1')
    cfg(NS); border(560,300,1000,1060)
    for f in fs(26): pose(f); go('stack%02d'%f)
def tags():
    CR=(246,234,210); GN=(16,92,52)
    for n,l in(('t_bill',(('TOTAL BILL',.34,.17,IN),('₹1,00,000',.56,.36,RD))),('t_sell',(('HAATH MEIN',.34,.17,IN),('₹86,685',.56,.36,GN))),('t_mk',(('MAKING',.34,.24,IN),('₹10,402',.58,.32,RD))),('t_gst',(('GST',.34,.30,IN),('₹2,913',.58,.32,RD))),('t_q1',(('SAWAAL 1',.27,.11,RD),('MAKING',.44,.24,IN),('KITNE %?',.64,.24,IN))),('t_q2',(('SAWAAL 2',.27,.11,RD),('WAPAS LOGE TO',.43,.15,IN),('KITNA',.57,.21,IN),('KAATOGE?',.74,.21,IN)))):
        s=reset(900,900,48); s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'; d=bpy.data.cameras.new('c'); d.type='ORTHO'; d.ortho_scale=3.0; o=bpy.data.objects.new('c',d); bpy.context.collection.objects.link(o); o.location=(0,-20,3); o.rotation_euler=(-o.location).to_track_quat('-Z','Y').to_euler(); s.camera=o; s.world.node_tree.nodes['Background'].inputs[1].default_value=.35; area((-5,-6,7),(0,0,0),2.2,1300,(1,.92,.82)); area((6,-5,2),(0,0,0),4,220,(.85,.92,1)); tagobj(l,(0,0,0),(90,0,0),1.05); cfg(48); go(n)
globals()[WH]()
