"""3D object sprites (transparent + floor shadow) and empty studio backdrops. objs.py name.. [d]"""
import sys,os; NM=[a for a in sys.argv[1:] if a!='d']; DR='d' in sys.argv; sys.argv=['emi.py','none']+(['d'] if DR else [])
src=open('/home/claude/studio/projects/hisaab/job.py').read(); src=src[src.index("src=open"):src.index('def f1()')]; exec(src)
import time
O='/home/claude/studio/projects/hisaab/o/'; SP=16 if DR else 28
BG=dict(ind=(.040,.030,.17),teal=(.006,.080,.095),och=(.50,.235,.045),green=(.012,.085,.062),plum=(.075,.018,.055),rust=(.30,.045,.012),navy=(.014,.062,.115),cream=(.70,.55,.36),pink=(.42,.06,.10),night=(.010,.012,.045))
def sp(bg='cream',W=5.0,z=1.6,res=1000,el=9,floor=True):
    P.clear(); s=stage(BG.get(bg,bg),(0,0,z),17,el,lens=60,kp=1500 if bg!='cream' else 900,Y0=17); lights(); st=[o for o in bpy.data.objects if o.type=='MESH' and o.data.name.startswith('cyc')]
    for o in st: o.visible_camera=False
    c=s.cycles; s.render.resolution_x=s.render.resolution_y=res; s.render.resolution_percentage=40 if DR else 100; s.render.film_transparent=True; c.samples=SP; c.use_adaptive_sampling=False; c.max_bounces=10; c.transmission_bounces=8; c.sample_clamp_indirect=5
    s.camera.data.lens=17*36/W; s.camera.data.sensor_width=36
    if floor: bpy.ops.mesh.primitive_plane_add(size=24,location=(0,-1.5,.003)); p=bpy.context.object; p.is_shadow_catcher=True; p.visible_glossy=False; p.visible_diffuse=False; p.visible_transmission=False
    P['o']=Vector((0,0,0)); return s
def sv(n,seq=None):
    s=bpy.context.scene; bpy.context.view_layer.update(); r=s.render.resolution_x
    if seq is None or seq==0: json.dump({k:(lambda v:(round(v.x,5),round(1-v.y,5)))(wv(s,s.camera,Vector(p))) for k,p in P.items()},open(O+n+'.json','w'))
    t=time.time(); s.render.filepath=O+n+('' if seq is None else '%02d'%seq)+'.png'; bpy.ops.render.render(write_still=True); print(n,seq,round(time.time()-t,1),flush=True)
RZ=[(.235,.685),(.35,.725),(1.25,.775),(2.42,.935),(2.5,.94)]
def rz(z): return float(np.interp(z,[a for a,_ in RZ],[b for _,b in RZ]))
def liquid(z0,z1,m,top=True):
    zs=[z0]+[z for z,_ in RZ if z0<z<z1]+[z1]; l=lathe([(0,z0)]+[(rz(z),z) for z in zs]+[(0,z1)]); l.materials.append(m); return put(l,(0,0,0))
CC=lambda:mat('c1',(.17,.040,.010),.35)
CG=lambda:mat('c2',(.95,.50,.06),.25)
def chai():
    """fill sequence: cost first, then what is left"""
    s=sp('teal',3.6,1.45); card(); gm=glass(); gm.materials[0].node_tree.nodes['Principled BSDF'].inputs['IOR'].default_value=1.10; put(gm,(0,0,0)); s.render.use_persistent_data=False; a=CC(); g=CG(); N=22; mk('low',(.45,-.6,.75)); mk('up',(.52,-.65,1.9)); mk('mid',(0,-.8,1.21)); mk('top',(0,0,2.8))
    for f in range(N):
        ob=[]; z=.24+(2.45-.24)*f/(N-1)
        if f: ob.append(liquid(.236,min(z,1.21),a))
        if z>1.24: ob.append(liquid(1.215,z,g))
        sv('chai',f); [bpy.data.objects.remove(o) for o in ob]
def card():
    m=mat('cd',(0,0,0),1); b=m.node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value=(.030,.235,.265,1); b.inputs['Emission Strength'].default_value=1
    bpy.ops.mesh.primitive_plane_add(size=30,location=(0,4,5),rotation=(math.pi/2,0,0)); o=bpy.context.object; o.data.materials.append(m); o.visible_camera=o.visible_diffuse=o.visible_glossy=o.visible_shadow=False
def cup():
    s=sp('teal',3.6,1.45,500); card(); put(glass(),(0,0,0)); liquid(.236,2.42,mat('ch',(.40,.135,.035),.3)); sv('cup')
def stall():
    s=sp('green',6.2,2.1,1100); wd=mat('wd',(.30,.12,.04),.5); wl=mat('wl',(.72,.52,.30),.6); rd=mat('rd',(.46,.008,.006),.45); wh=mat('wh',(.86,.80,.70),.5); st=mat('st',(.72,.73,.75),.24,1); dk=mat('dk',(.05,.03,.02),.6)
    box(0,.3,.75,3.6,1.3,1.5,wd,.05); box(0,.2,1.55,3.9,1.6,.12,wl,.04)
    for i in range(7): box(-1.5+i*.5,-.37,.75,.42,.06,1.25,mat('p%d'%i,(.40,.17,.06) if i%2 else (.34,.13,.045),.5),.03)
    for x in(-1.72,1.72): box(x,.75,2.4,.12,.12,1.8,wl,.03)
    box(0,.95,2.45,3.4,.08,1.7,dk,.02)
    for i in range(9):
        x=-1.96+i*.49; m=rd if i%2==0 else wh; pts=[(0,0)]; me=bpy.data.meshes.new('aw'); y0,z0,y1,z1=.9,3.75,-1.05,3.15; n=10
        V=[(x-.245,y0,z0),(x+.245,y0,z0),(x+.245,y1,z1),(x-.245,y1,z1)]+[(x+.245*math.cos(a),y1-.01,z1-.30*math.sin(a)-.12*(0<a<math.pi)) for a in np.linspace(0,math.pi,n)]; me.from_pydata(V,[],[(0,1,2,3),(3,2)+tuple(range(4,4+n))]); me.materials.append(m); o=put(me,(0,0,0)); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.04
    k=lathe([(0,0),(.30,0),(.36,.10),(.34,.36),(.20,.52),(.10,.56),(.05,.62),(0,.64)]); k.materials.append(st); put(k,(-1.05,-.1,1.61)); tube([(-.75,-.1,1.78),(-.55,-.1,1.95),(-.45,-.1,2.1)],.045,st)
    g0=glass(); 
    for x in(.25,.70,1.15): o=put(g0,(x,-.25,1.61)); o.scale=(.17,)*3; l=liquid(.236,2.42,mat('ch',(.40,.135,.035),.3)); l.location=(x,-.25,1.61); l.scale=(.17,)*3
    mk('top',(0,0,3.8)); mk('cnt',(0,-.4,.8)); sv('stall')
def cface(s,pr=True):
    br=gold((.80,.50,.17),.26); cr=mat('cr',(.80,.70,.52),.6); gy=mat('gy',(.10,.105,.12),.55); dk=mat('dk',(.03,.022,.02),.35); return br,cr,gy,dk
def clock():
    s=sp('ind',5.0,2.0); br,cr,gy,dk=cface(s); r=root((0,.2,1.98),(0,0,0)); R=1.72; ob=[]
    bpy.ops.mesh.primitive_torus_add(major_radius=R+.10,minor_radius=.15,major_segments=160,minor_segments=32,rotation=(math.pi/2,0,0)); t=bpy.context.object; t.data.materials.append(br); bpy.ops.object.shade_smooth(); ob.append(t); ob.append(sect(0,359.9,R,0,.35,cr,.02)); ob.append(sect(-90,180,R*.80,.0,.08,gy,-.09))
    for h in range(12): a=math.radians(h*30); o=box(0,-.03,R*.90,.05 if h%3 else .085,.05,.20,dk,.01); o.rotation_euler=(0,a,0); ob.append(o)
    for x in(-1,1): ob.append(tube([(x*.95,.15,-1.55),(x*1.15,.15,-1.96)],.09,br))
    for o in ob: o.parent=r
    mk('c',(0,-.25,1.98)); mk('r',(1.72,-.2,1.98)); sv('clock')
def cparts():
    for n in('wedge','hour','minute','hub'):
        s=sp('ind',5.0,1.98,1000,0,False); br=gold((.80,.50,.17),.26); hd=mat('hd',(.85,.80,.70),.35)
        if n=='wedge': o=sect(184,266,1.68,0,.26,gold(),-.1,.10)
        elif n=='hour': o=box(0,-.3,.475,.12,.05,.95,hd,.02)
        elif n=='minute': o=box(0,-.35,.72,.075,.05,1.42,hd,.02)
        else: bpy.ops.mesh.primitive_cylinder_add(radius=.13,depth=.16,vertices=64,rotation=(math.pi/2,0,0)); o=bpy.context.object; o.data.materials.append(br); bpy.ops.object.shade_smooth()
        r=root((0,0,1.98),(0,0,0)); o.parent=r; mk('c',(0,0,1.98)); sv('ck_'+n)
TM=lambda:dict(tum=gold(),food=mat('fd',(.42,.022,.005),.33),box=mat('bx',(.80,.72,.58),.5),gst=mat('gs',(.55,.015,.02),.3),app=mat('ap',(.006,.030,.15),.35))
def tiffin():
    for pf,it,bot in(('T',(('tum',125),('food',112),('box',14),('gst',15),('app',84)),'och'),('S',(('tum',26),('food',32),('box',14),('gst',4),('app',24)),'och')):
        for n,v in it+(('lid',0),):
            if pf=='S' and n=='lid': continue
            s=sp('och',3.6,.55,700,9,n=='tum'); st=mat('st',(.72,.73,.75),.24,1); m=TM().get(n); h=v*3.0/350
            if n=='lid': l=lathe([(0,.0),(1.10,0),(1.15,0),(1.13,.02),(.95,.10),(.5,.15),(0,.16)]); l.materials.append(st); put(l,(0,0,0)); tube(spline([(-.38,0,.10),(-.34,0,.32),(0,0,.42),(.34,0,.32),(.38,0,.10)],14),.045,st)
            else:
                e=min(.07,h*.4); l=lathe([(0,0),(1.12-e,0)]+[(1.12-e+e*math.sin(a),e-e*math.cos(a)) for a in np.linspace(0,math.pi/2,8)]+[(1.12-e+e*math.cos(a),h-e+e*math.sin(a)) for a in np.linspace(0,math.pi/2,8)]+[(0,h)]); l.materials.append(m); put(l,(0,0,0))
                if h>.4: rr_=lathe([(1.10,0),(1.17,0),(1.18,.03),(1.17,.06),(1.10,.06),(1.10,0)]); rr_.materials.append(st); put(rr_,(0,0,h-.05))
            mk('top',(0,0,h)); mk('side',(1.05,-.40,h/2)); mk('u',(0,0,1)); sv(pf+'_'+n)
def ph():
    s=sp('och',4.2,1.9); ti=mat('ti',(.62,.55,.47),.28,1); bk=mat('gl',(.006,.006,.008),.10); r=root((0,0,1.95),(0,0,0))
    def sl(w,h,c,t,y,m,b): o=poly(rr(w,h,c),t,m,b); o.rotation_euler=(math.pi/2,0,0); o.location=(0,y,0); o.parent=r
    sl(1.86,3.8,.30,.20,0,ti,.04); sl(1.78,3.72,.27,.03,-.10,bk,.01)
    for a,x,z in(('a',-.84,1.81),('b',.84,1.81),('c',.84,-1.81),('d',-.84,-1.81)): mk(a,(x,-.12,1.95+z))
    sv('phone')
def food():
    st=lambda:mat('st',(.72,.73,.75),.24,1); BW=[(0,0),(.55,0),(.60,.05),(.98,.62),(1.02,.66),(1.0,.68),(.94,.64),(.55,.08),(0,.06)]; rg=np.random.default_rng(4)
    s=sp('och',3.4,.7,700); 
    for i in range(6): l=lathe([(0,0),(.95,0),(.99,.03),(.95,.065),(0,.075)]); l.materials.append(mat('r%d'%i,(.62,.36,.14),.75)); o=put(l,(rg.uniform(-.04,.04),rg.uniform(-.04,.04),.09+i*.08))
    for i in range(16): a=rg.uniform(0,6.28); q=.85*rg.uniform(0,1)**.5; l=lathe([(0,.006),(rg.uniform(.05,.13),0)]); l.materials.append(mat('b%d'%i,(.22,.08,.02),.8)); put(l,(q*math.cos(a),q*math.sin(a),.57))
    l=lathe([(0,.0),(1.15,0),(1.28,.06),(1.3,.09),(1.2,.07),(0,.05)]); l.materials.append(st()); put(l,(0,0,0)); sv('roti')
    for n,c in(('sabzi',(.55,.10,.008)),('meetha',(.62,.30,.05))):
        s=sp('och',3.4,.7,700); l=lathe(BW); l.materials.append(st()); put(l,(0,0,0)); l=lathe([(0,.55),(.90,.55),(.90,.5)]); l.materials.append(mat('g',c,.2)); put(l,(0,0,0))
        if n=='sabzi':
            for i in range(26): a=rg.uniform(0,6.28); q=.75*rg.uniform(0,1)**.5; o=box(q*math.cos(a),q*math.sin(a),.57,.20,.18,.16,mat('s%d'%i,[(.70,.42,.08),(.05,.25,.03),(.75,.05,.01)][i%3],.45),.04); 
        else:
            for x,y in((-.38,-.22),(.36,-.26),(0,.32),(-.0,-.45)): bpy.ops.mesh.primitive_uv_sphere_add(radius=.31,segments=48,ring_count=24,location=(x,y,.66)); o=bpy.context.object; o.data.materials.append(mat('gj',(.17,.035,.008),.25)); bpy.ops.object.shade_smooth()
        sv(n)
def hat():
    s=sp('och',3.2,1.0,600); w=mat('w',(.82,.80,.76),.7); l=lathe([(0,0),(.62,0),(.64,.02),(.64,.62),(0,.62)]); l.materials.append(w); put(l,(0,0,0))
    for i in range(9): a=i*2*math.pi/9; bpy.ops.mesh.primitive_uv_sphere_add(radius=.40,segments=48,ring_count=24,location=(.46*math.cos(a),.46*math.sin(a),1.0)); o=bpy.context.object; o.scale=(1,1,1.05); o.data.materials.append(w); bpy.ops.object.shade_smooth()
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.62,segments=48,ring_count=24,location=(0,0,1.12)); o=bpy.context.object; o.data.materials.append(w); bpy.ops.object.shade_smooth(); sv('hat')
def washer():
    s=sp('navy',5.0,1.85); wh=mat('wh',(.80,.82,.85),.28); gy=mat('gy',(.05,.055,.065),.3); cr=mat('cr',(.80,.82,.86),.14,1); box(0,.55,1.8,3.0,2.3,3.4,wh,.12); box(0,-.63,3.12,2.8,.06,.55,gy,.03)
    for x in(-1.2,1.2): box(x,-.2,.06,.4,.5,.12,gy,.03)
    bpy.ops.mesh.primitive_cylinder_add(radius=.17,depth=.14,vertices=64,location=(.95,-.70,3.12),rotation=(math.pi/2,0,0)); o=bpy.context.object; o.data.materials.append(cr); bpy.ops.object.shade_smooth()
    cy=-.62; cz=1.62; bpy.ops.mesh.primitive_torus_add(major_radius=1.0,minor_radius=.13,major_segments=128,minor_segments=32,rotation=(math.pi/2,0,0),location=(0,cy,cz)); o=bpy.context.object; o.data.materials.append(cr); bpy.ops.object.shade_smooth()
    bpy.ops.mesh.primitive_cylinder_add(radius=.96,depth=.06,vertices=96,location=(0,cy+.02,cz),rotation=(math.pi/2,0,0)); o=bpy.context.object; o.data.materials.append(mat('dr',(.02,.06,.11),.35))
    r=root((0,cy-.02,cz),(0,0,0)); rg=np.random.default_rng(8); CO=[(.45,.01,.01),(.80,.33,.012),(.012,.12,.42),(.80,.76,.68),(.008,.22,.09),(.38,.02,.13)]
    for i in range(13):
        a=rg.uniform(-.2,3.9)+math.pi*.9; q=rg.uniform(.35,.68); bpy.ops.mesh.primitive_uv_sphere_add(radius=.24,segments=48,ring_count=24,location=(q*math.cos(a),rg.uniform(-.04,.02),q*math.sin(a))); o=bpy.context.object; o.scale=(rg.uniform(.9,1.4),.30,rg.uniform(.7,1.1)); o.rotation_euler=(0,rg.uniform(0,3),0); tx=bpy.data.textures.new('t%d'%i,'CLOUDS'); tx.noise_scale=.22; d=o.modifiers.new('d','DISPLACE'); d.texture=tx; d.strength=.16; o.data.materials.append(mat('c%d'%i,CO[i%6],.8)); bpy.ops.object.shade_smooth(); o.parent=r
    mk('c',(0,cy-.1,cz)); mk('top',(0,-.6,3.5)); mk('scr',(-.5,-.68,3.12))
    sv('wash'); s.cycles.samples=16; s.render.use_border=True; s.render.use_crop_to_border=False; c=wv(s,s.camera,Vector((0,cy,cz))); k=1.0/5.0+.006; s.render.border_min_x,s.render.border_max_x,s.render.border_min_y,s.render.border_max_y=c.x-k,c.x+k,c.y-k,c.y+k
    for f in range(12): r.rotation_euler=(0,math.radians(f*30),0); sv('spin',f)
def clothes():
    s=sp('navy',4.0,.9,800); CO=[(.012,.11,.38),(.85,.80,.70),(.42,.012,.01),(.80,.33,.012),(.008,.20,.10)]
    for i,c in enumerate(CO): box((-1)**i*.04,0,.17+i*.31,2.2-.05*i,1.5,.29,mat('f%d'%i,c,.85),.135)
    mk('top',(0,0,1.6)); sv('folded')
    s=sp('navy',4.0,1.0,800); l=lathe([(0,0),(.80,0),(.95,.15),(1.02,.7),(.92,1.25),(.48,1.62),(.40,1.72),(.52,1.95),(.62,2.05),(.45,1.98),(0,1.9)]); l.materials.append(mat('bag',(.75,.55,.30),.9)); o=put(l,(0,0,0)); tx=bpy.data.textures.new('t','CLOUDS'); tx.noise_scale=.7; d=o.modifiers.new('d','DISPLACE'); d.texture=tx; d.strength=.14; q=o.modifiers.new('s','SUBSURF'); q.levels=q.render_levels=2
    bpy.ops.mesh.primitive_torus_add(major_radius=.44,minor_radius=.05,location=(0,0,1.71)); bpy.context.object.data.materials.append(mat('rp',(.65,.04,.03),.6)); mk('top',(0,0,2.0)); sv('bag')
def calc():
    s=sp('plum',4.6,1.95,1100); bd=mat('bd',(.80,.72,.60),.4); dk=mat('dk',(.03,.03,.035),.3); r=root((0,0,2.0),(0,0,0))
    def sl(x,z,w,h,c,t,y,m,b=.04): o=poly(rr(w,h,c),t,m,b); o.rotation_euler=(math.pi/2,0,0); o.location=(x,y,z); o.parent=r
    sl(0,0,2.7,3.8,.28,.34,0,bd,.08); sl(0,1.25,2.3,.86,.12,.06,-.18,dk,.02)
    for a,x,z in(('a',-1.10,1.63),('b',1.10,1.63),('c',1.10,.87),('d',-1.10,.87)): mk(a,(x,-.22,2+z))
    K=['7','8','9','÷','4','5','6','×','1','2','3','−','0','.','%','=']
    for i,k in enumerate(K):
        x=-.84+(i%4)*.56; z=.42-(i//4)*.56; m=gold() if k=='=' else mat('k'+k,(.42,.014,.008) if i%4==3 else (.12,.10,.11),.35); sl(x,z,.46,.46,.12,.16,-.22,m,.05); mk('k%d'%i,(x,-.32,2+z))
    sv('calc')
def letter():
    s=sp('green',5.0,2.05,1100,0); pg=mat('pg',(.86,.83,.76),.7); o=poly(rr(3.1,4.1,.04),.03,pg,.01); o.rotation_euler=(math.pi/2,0,0); o.location=(0,0,2.08); 
    for a,x,z in(('a',-1.55,4.13),('b',1.55,4.13),('c',1.55,.03),('d',-1.55,.03)): mk(a,(x,-.03,z))
    sv('page')
def bike():
    s=sp('rust',5.4,1.7,1200,0); bk=mat('bk',(.012,.10,.10),.25); st=mat('st',(.72,.73,.75),.22,1); dk=mat('dk',(.04,.025,.02),.5); R=.92; A=(-1.35,0,R); B=(1.35,0,R); C=(-.12,0,.80); S=(-.45,0,1.95); Hh=(.95,0,2.0)
    for a,b,w in((A,C,.045),(C,S,.05),(A,S,.04),(S,Hh,.05),(C,(1.0,0,1.8),.055),((.93,0,2.15),B,.045)): tube([a,b],w,bk)
    tube([(-.45,0,1.95),(-.50,0,2.15)],.04,st); l=box(-.52,0,2.2,.62,.30,.12,dk,.05); tube([(.93,0,2.1),(.90,0,2.32),(.62,0,2.36)],.035,st)
    bpy.ops.mesh.primitive_torus_add(major_radius=.22,minor_radius=.025,location=C,rotation=(math.pi/2,0,0)); bpy.context.object.data.materials.append(st); tube([C,(-.02,-.12,.50)],.03,st); box(.0,-.16,.48,.26,.18,.06,dk,.02)
    tube([(-1.95,0,2.0),(-.7,0,2.0)],.03,st); tube([A,(-1.75,0,2.0)],.022,st); yl=mat('yl',(.85,.62,.10),.4)
    for i in range(3):
        for j in range(2): box(-1.72+i*.42,0,2.23+j*.43,.38,.40,.40,yl,.05)
    mk('A',A); mk('B',B); mk('pk',(-1.3,-.2,2.45)); sv('bike')
    s=sp('rust',2.4,3.0,700,0,False); r=root((0,0,3.0),(0,0,0)); K0=len(bpy.data.objects)
    bpy.ops.mesh.primitive_torus_add(major_radius=.92,minor_radius=.06,major_segments=128,minor_segments=20,rotation=(math.pi/2,0,0)); bpy.context.object.data.materials.append(mat('ty',(.025,.022,.022),.6)); bpy.ops.object.shade_smooth()
    bpy.ops.mesh.primitive_torus_add(major_radius=.85,minor_radius=.03,major_segments=128,minor_segments=16,rotation=(math.pi/2,0,0)); bpy.context.object.data.materials.append(mat('s2',(.72,.73,.75),.22,1))
    for i in range(18): a=i*math.pi/9; tube([(0,0,0),(.85*math.cos(a),0,.85*math.sin(a))],.009,mat('s3',(.75,.75,.76),.25,1))
    for w_ in list(bpy.data.objects)[K0:]: w_.parent=r
    mk('o',(0,0,3.0)); sv('wheel')
def pouch():
    s=sp('rust',3.4,1.2,800); o=poly(rr(1.7,2.3,.12),.34,mat('yl',(.90,.60,.06),.35),.15); o.rotation_euler=(math.pi/2,0,math.radians(-8)); o.location=(0,0,1.18); mk('m',(0,-.2,1.2)); sv('pouch')
def coins():
    s=sp('green',2.6,.6,600); m=coinmat(); coin3((0,0,.55),(82,0,-14),m,.55); sv('coin')
def tg():
    CR=(246,234,210); GN=(16,92,52)
    for n,l in(('t15',(('EK CUP',.34,.24,IN),('₹15',.58,.46,RD))),('tkir',(('KIRAYA',.34,.24,IN),('₹10,000',.58,.33,RD))),('thel',(('HELPER',.34,.24,IN),('₹10,000',.58,.33,RD))),('tpan',(('PAANI, PHONE',.34,.17,IN),('₹5,000',.58,.35,RD))),('t250',(('EK ORDER',.34,.20,IN),('₹250',.58,.42,RD))),('t100',(('KHARCHA',.34,.21,IN),('₹100',.58,.42,RD))),('t150',(('BACHE',.34,.24,IN),('₹150',.58,.42,GN))),('t13',(('SURF, KILO',.34,.18,IN),('₹13',.58,.46,RD))),('t3',(('UNKA, KILO',.34,.17,IN),('~ ₹3',.58,.42,GN)))):
        s=reset(700,700,40); s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'; d=bpy.data.cameras.new('c'); d.type='ORTHO'; d.ortho_scale=3.0; o=bpy.data.objects.new('c',d); bpy.context.collection.objects.link(o); o.location=(0,-20,3); o.rotation_euler=(-o.location).to_track_quat('-Z','Y').to_euler(); s.camera=o; s.world.node_tree.nodes['Background'].inputs[1].default_value=.35; area((-5,-6,7),(0,0,0),2.2,1300,(1,.92,.82)); area((6,-5,2),(0,0,0),4,220,(.85,.92,1)); tagobj(l,(0,0,0),(90,0,0),1.05); s.cycles.samples=SP; s.cycles.use_adaptive_sampling=False; s.render.resolution_percentage=40 if DR else 100; s.render.filepath=O+n+'.png'; bpy.ops.render.render(write_still=True); print(n,flush=True)
def bgs():
    for n in ('night','rust','plum','navy'):
        for v,(w,h,D,x) in dict(h=(960,540,14.6,0),v=(540,960,11,0)).items():
            s=stage(BG[n],(x,0,2.0),D,8 if v=='h' else 10,kp=1500 if n!='cream' else 900); lights(); s.render.resolution_x,s.render.resolution_y=w,h; s.render.resolution_percentage=100; s.cycles.samples=20; s.cycles.use_adaptive_sampling=False; s.render.filepath=O+f'bg_{n}_{v}.png'; bpy.ops.render.render(write_still=True); print('bg',n,v,flush=True)
if __name__=='__main__':
    for n in NM:
        try: globals()[n]()
        except Exception as e: import traceback; traceback.print_exc(); print('FAIL',n,flush=True)
