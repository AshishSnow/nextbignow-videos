"""gym video sets. sets.py name H|V [d]  -> s/<name>_<H|V>_{E,F,I,Z,ZE}.png"""
import sys,os; NAME,VV=sys.argv[1],sys.argv[2]=='V'; DRR='d' in sys.argv; sys.argv=['gym.py','none']+(['d'] if DRR else [])
exec(open('/home/claude/studio/projects/gym/gym.py').read()); O=H+('sd/' if DRR else 's/')+NAME+('_V' if VV else '_H'); SPP=int(os.environ.get('SPP','40'))
import time; L=lambda h,v:v if VV else h
def cam(h,v,**k):
    a=v if VV else h; s=setup(a[0],a[1],a[2],k.pop('hdr'),k.pop('hs'),spp=SPP,**k); s.render.resolution_x,s.render.resolution_y=(1080,1920) if VV else (1920,1080); s.cycles.adaptive_threshold=.08; return s
def ren(suf):
    if os.environ.get('ONLYDATA') and suf not in('I','Z'): return
    s=bpy.context.scene; t=time.time(); s.render.filepath=O+'_'+suf+'.png'; bpy.ops.render.render(write_still=True); print(NAME,VV,suf,round(time.time()-t),flush=True)
def marks(): s=bpy.context.scene; bpy.context.view_layer.update(); W,Hh=(1080,1920) if VV else (1920,1080); json.dump({k:(lambda v:(v.x*W,(1-v.y)*Hh))(wv(s,s.camera,Vector(p))) for k,p in P.items()},open(O+'.json','w'))
PEG=[]
def pg(x,y,sc,kit,rz,i):
    r=peg(x,y,sc,kit,rz); PEG.append((r,i)); return r
def data(kind,suf):
    """flat passes: 'id' = person number, 'z' = distance"""
    s=bpy.context.scene; sv=(s.cycles.samples,s.view_settings.view_transform,s.view_settings.look,s.view_settings.exposure,s.camera.data.dof.use_dof,s.cycles.use_denoising,s.cycles.use_adaptive_sampling)
    m=bpy.data.materials.new('ov'+suf); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); e=nt.nodes.new('ShaderNodeEmission'); o=nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(e.outputs[0],o.inputs[0])
    if kind=='id': q=nt.nodes.new('ShaderNodeObjectInfo'); nt.links.new(q.outputs['Color'],e.inputs[0])
    else: q=nt.nodes.new('ShaderNodeCameraData'); d=nt.nodes.new('ShaderNodeMath'); d.operation='DIVIDE'; d.inputs[1].default_value=45; nt.links.new(q.outputs['View Distance'],d.inputs[0]); nt.links.new(d.outputs[0],e.inputs[0])
    for o_ in bpy.data.objects:
        if o_.type=='MESH': o_.color=(0,0,0,1)
    for r,i in PEG:
        for c in r.children: c.color=((i%256)/255,(i//256)/255,0,1)
    s.view_layers[0].material_override=m; s.view_settings.view_transform='Raw'; s.view_settings.look='None'; s.view_settings.exposure=0; s.camera.data.dof.use_dof=False; s.cycles.samples=1; s.cycles.use_denoising=False; s.cycles.use_adaptive_sampling=False; s.render.filter_size=.01; s.render.dither_intensity=0; s.render.image_settings.color_depth='16'
    vb=[o_ for o_ in bpy.data.objects if o_.type=='MESH' and o_.data.materials and o_.data.materials[0] and o_.data.materials[0].name=='v']; [setattr(o_,'hide_render',True) for o_ in vb]; lt=[o_ for o_ in bpy.data.objects if o_.type=='LIGHT']; [setattr(o_,'hide_render',True) for o_ in lt]
    w=s.world.node_tree.nodes['Background'].inputs[1]; ws=w.default_value; w.default_value=0; ren(suf); w.default_value=ws; [setattr(o_,'hide_render',False) for o_ in vb+lt]
    s.view_layers[0].material_override=None; s.cycles.samples,s.view_settings.view_transform,s.view_settings.look,s.view_settings.exposure,s.camera.data.dof.use_dof,s.cycles.use_denoising,s.cycles.use_adaptive_sampling=sv; s.render.filter_size=1.5; s.render.dither_intensity=1; s.render.image_settings.color_depth='8'
def full(people=True):
    marks(); ren('F'); data('z','Z')
    if people:
        data('id','I')
        for r,_ in PEG: [setattr(c,'hide_render',True) for c in r.children]
        ren('E')
def order(): 
    c=bpy.context.scene.camera.location; PEG.sort(key=lambda p:(p[0].location-c).length)
    for k,(r,_) in enumerate(PEG): PEG[k]=(r,k+1)
def crowd():
    s=cam(((2.6,-14.2,6.0),(.75,.4,1.95),37),((1.25,-15.5,7.2),(1.05,.6,3.3),33),hdr='royal_esplanade_1k',hs=.62,sun=((-10,-4.2,7.4),(0,.8,0),17,(1,.66,.36),.5),fs=1.3,fd=(1.4,-1.6,1),vol=.007,ev=.55); area((9,-9,7),(1,0,1),5,420,(1,.86,.72)); area((-1,-2,11),(1,0,0),6,300,(.75,.85,1))
    room(brick('bk',(.20,.045,.022),(.30,.085,.045),(.24,.20,.17),1.25),rubber(),wx=-5.6,wy=4.2,win=(-4.4,3.0,1.5,7.6),h=22); treadmill(-3.7,1.2,-28,1.12); treadmill(-1.9,1.9,-20,1.12); rack(.75,3.4)
    for i,(x,c,r_) in enumerate(((3.3,(.40,.015,.01),.62),(3.62,(.012,.09,.30),.56),(3.9,(.45,.24,.012),.48))): plate(r_,.16,c,(x,3.72,r_),(0,78,0))
    st=steel(); cl=cloth('bag',(.30,.02,.012)); b=lathe([(0,0),(.40,0),(.46,.06),(.47,2.0),(.44,2.1),(0,2.12)]); b.materials.append(cl); put(b,(-4.4,-1.2,1.35)); [tube([(-4.4+.3*math.cos(a),-1.2+.3*math.sin(a),3.45),(-4.4,-1.2,4.6)],.02,st) for a in(0,2.1,4.2)]; tube([(-4.4,-1.2,4.6),(-4.4,-1.2,12)],.03,st)
    g=np.random.default_rng(6); pts=[]
    for i in range(4000):
        x,y=g.uniform(-2.3,8.8),g.uniform(-4.9,2.6)
        if (x<-.2+.35*abs(y+1) and y>.2) or (x<0 and y<-3.2) or any((x-a)**2+(y-b_)**2<.36 for a,b_ in pts): continue
        pts.append((x,y)); pg(x,y,g.uniform(.80,.98),int(g.integers(0,6)),g.uniform(-40,40),0)
    order(); full()
def low(wm,pts,h=1.15,t=.28):
    for (x0,y0),(x1,y1) in pts:
        up=x0==x1; box((x0+x1)/2,(y0+y1)/2,h/2-(0 if up else .01),abs(x1-x0)+(t if up else -t-.002),abs(y1-y0)+(t if up else t-.01),h,wm,.0 if not up else .02)
def top():
    """200 people = 30 + 30 inside, 140 outside. seen from above"""
    s=cam(((1.7,-13.6,15.0),(1.7,-.15,.1),39),((17.5,-.1,17.2),(1.9,-.1,.4),35),hdr='venice_sunset_1k',hs=.55,sun=((-8,-7,8.5),(0,0,0),11,(1,.60,.32),.8),rot=60,ev=.55); area((3,-3,14),(1.5,0,0),8,900,(1,.88,.74)); area((9,6,9),(3,0,0),5,350,(.60,.70,1))
    br=brick('bk',(.20,.045,.022),(.30,.085,.045),(.24,.20,.17),1.6); box(-2.0,0,-.10,8.4,8.4,.2,rubber(),.01); box(0,0,-.35,120,120,.5,rough('pv',(.055,.10,.13),(.085,.145,.18),3,.3,.9,.03),.001)
    low(br,(((-6.1,-4.1),(-6.1,4.1)),((-6.1,4.1),(2.1,4.1)),((-6.1,-4.1),(2.1,-4.1)),((2.1,-4.1),(2.1,-.9)),((2.1,.9),(2.1,4.1)))); yl=mat('yl',(.85,.50,.04),.6); box(-1.25,0,.012,.09,7.7,.02,yl,.002)
    for i,y in enumerate((-2.9,-1.0,.9,2.8)): treadmill(-5.15,y,90,.78)
    rack(-3.0,3.55); st=steel(); wd=cloth('bn',(.05,.05,.06))
    g=np.random.default_rng(3); k=0; A=[]; 
    while len(A)<30:
        x,y=g.uniform(-3.75,-1.65),g.uniform(-3.6,2.9)
        if any((x-a)**2+(y-b_)**2<.44**2 for a,b_ in A): 
            k+=1
            if k>6000: A=[]; k=0
            continue
        A.append((x,y))
    for x,y in A: pg(x,y,.60,int(g.integers(0,6)),g.uniform(0,360),-1)
    for i in range(30): pg(-.72+(i%5)*.58+g.uniform(-.05,.05),-3.2+(i//5)*1.28+g.uniform(-.08,.08),.60,int(g.integers(0,6)),g.uniform(-20,20),-2)
    for i in range(140): pg(3.0+(i%10)*.66+g.uniform(-.06,.06),-4.3+(i//10)*.66+g.uniform(-.06,.06),.60,int(g.integers(0,6)),90+g.uniform(-25,25),-3)
    c=s.camera.location
    for z,b0 in((-1,0),(-2,30),(-3,60)):
        q=sorted([r for r,i in PEG if i==z],key=lambda r:(r.location-c).length)
        for j,r in enumerate(q): PEG[[p[0] for p in PEG].index(r)]=(r,b0+j+1)
    mk('A',(-2.7,-3.9,.2)); mk('B',(.4,-3.9,.2)); mk('C',(6,-4.6,.2)); mk('At',(-2.7,4.1,1.2)); mk('Bt',(.45,4.1,1.2)); mk('Ct',(6,5,.5)); full()
def bedr():
    s=cam(((-.1,-13.2,4.5),(-.1,.5,1.75),43),((.1,-15.4,5.6),(.35,.7,2.75),34),hdr='venice_sunset_1k',hs=.42,sun=((-9,-3.4,6.4),(0,.9,0),18,(1,.68,.38),.45),fs=1.5,fd=(-1.7,-1.6,.6),rot=90,vol=.007,ev=.5); area((8,-9,7),(0,0,1),5,380,(1,.84,.70)); area((0,-3,11),(0,0,0),6,260,(.72,.85,1)); return s
def bedset(card=True):
    room(rough('pl',(.035,.17,.18),(.055,.23,.24),2.2,.18,.92),wood('fl',(.10,.040,.016),(.22,.095,.04),.8,(1,9,1),.38),wx=-5.4,wy=4.4,win=(-4.2,3.0,1.6,7.2),wm=wood('wf',(.35,.25,.15),(.45,.33,.21)),h=22); bed(); box(-3.05,1.7,.75,1.5,1.4,1.5,wood('nt',(.13,.045,.016),(.26,.105,.04)),.05); clk(-3.0,1.35,2.12)
    if card: gcard(-2.65,-2.3,-13); dumbbell(-2.50,-1.75,.33,-10,1.75,castiron(),steel('d2'))
def clk(x,y,z,sc=1):
    st=steel('cs',(.80,.58,.26),.25); r=root((x,y,z),(0,0,-6)); cr=mat('cr',(.78,.70,.55),.6); dk=mat('dk',(.03,.022,.02),.4); ob=[cyl(.56,.34,(0,.12,0),(90,0,0),st,.05),cyl(.49,.03,(0,-.06,0),(90,0,0),cr,.01)]
    for a in range(12): q=math.radians(a*30); o=box(0,-.08,.41,.03 if a%3 else .05,.02,.09,dk,.003); o.rotation_euler=(0,q,0); ob.append(o)
    ob+=[box(0,-.09,-.13,.055,.02,.27,dk,.004),box(0,-.10,.19,.035,.02,.38,dk,.004)]
    for k in(-1,1): bpy.ops.mesh.primitive_uv_sphere_add(radius=.20,segments=48,ring_count=24,location=(k*.30,.12,.60)); o=bpy.context.object; o.scale=(1,1,.7); o.data.materials.append(st); bpy.ops.object.shade_smooth(); ob+=[o,tube([(k*.3,.12,-.42),(k*.42,.12,-.62)],.04,st)]
    ob.append(tube([(-.3,.12,.72),(-.2,.12,.92),(.2,.12,.92),(.3,.12,.72)],.03,st))
    for o in ob: o.parent=r
    r.scale=(sc,)*3; mk('clk',(x,y-.3,z)); mk('clkr',(x+.8*sc,y-.3,z))
def gcard(x,y,rz,sc=1):
    def p(c,W,Hh):
        c.clear(skia.Color(150,14,16)); q=skia.Paint(AntiAlias=True,Color=skia.Color(246,232,205)); f=skia.Font(skia.Typeface.MakeFromFile('/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'),104); c.drawString('GYM CARD',60,170,f,q); f.setSize(170); c.drawString('1 SAAL',60,400,f,q); f.setSize(60); c.drawString('Aaye: 6 din',60,520,f,q); c.drawRect(skia.Rect.MakeXYWH(0,560,W,14),q)
    im=emboss_mat(cimg(p,1000,630)); im.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.3; g=bpy.data.meshes.new('cd'); g.from_pydata([(-1,0,-.63),(1,0,-.63),(1,0,.63),(-1,0,.63)],[],[(0,1,2,3)]); u=g.uv_layers.new(); u.data.foreach_set('uv',[0,0,1,0,1,1,0,1]); g.materials.append(im); o=put(g,(x,y,.60*sc)); o.rotation_euler=(math.radians(-16),0,math.radians(rz)); o.scale=(sc,)*3; q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.035
def bedroom(): bedr(); bedset(); shoe(.05,-2.55,26); shoe(1.95,-1.95,15); full(False)
def shoes():
    s=cam(((1.2,-8.6,1.9),(.75,-1.6,.95),46),((.6,-10.2,2.6),(.35,-1.4,1.55),40),hdr='venice_sunset_1k',hs=.42,sun=((-9,-6.0,6.0),(0,-1.6,0),17,(1,.62,.32),.5),fs=.55,fd=(.6,-2.9,.5),rot=90,vol=.007,ev=.5); area((8,-9,5),(0,0,1),5,330,(1,.84,.70)); area((0,-3,11),(0,0,0),6,260,(.72,.85,1)); bedset(False); shoe(-.35,-3.0,28); shoe(1.55,-2.55,14); gcard(-1.85,-2.0,-10); dumbbell(-1.75,-1.5,.33,-10,1.75,castiron(),steel('d2'))
    bt=mat('bt',(.02,.12,.36),.25); b=lathe([(0,0),(.27,0),(.30,.04),(.30,.95),(.24,1.10),(.13,1.18),(.13,1.26),(0,1.26)]); b.materials.append(bt); put(b,(3.15,-1.9,0)); cyl(.16,.22,(3.15,-1.9,1.36),(0,0,0),steel('cap'),.03); full(False)
def sign(txt,x,y,z,w,h,bgc,fg=(246,232,205)):
    def p(c,W,Hh): c.clear(skia.Color(*bgc)); f=skia.Font(skia.Typeface.MakeFromFile('/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'),Hh*.62); c.drawString(txt,W/2-f.measureText(txt)/2,Hh*.72,f,skia.Paint(AntiAlias=True,Color=skia.Color(*fg)))
    im=emboss_mat(cimg(p,int(1000*w/h) if w<h*3 else 1400,int(1000) if w<h*3 else int(1400*h/w))); im.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.45; box(x,y+.09,z,w+.16,.16,h+.16,wood('sg'+txt[:3],(.13,.045,.016),(.26,.105,.04)),.03); g=bpy.data.meshes.new('sn'); g.from_pydata([(-w/2,0,-h/2),(w/2,0,-h/2),(w/2,0,h/2),(-w/2,0,h/2)],[],[(0,1,2,3)]); u=g.uv_layers.new(); u.data.foreach_set('uv',[0,0,1,0,1,1,0,1]); g.materials.append(im); put(g,(x,y-.002,z))
def ten():
    s=cam(((0,-14.6,3.4),(0,.4,2.2),40),((0,-16,4),(0,.4,2.6),30),hdr='royal_esplanade_1k',hs=.36,sun=((-7,-9,8),(0,2,0),9,(1,.72,.46),.5),fs=1.8,fd=(0,-.5,1),ev=.5); area((8,-8,6),(0,0,1),5,350,(1,.86,.72))
    room(brick('bk',(.025,.13,.10),(.04,.19,.14),(.16,.20,.17),1.25),rough('pv',(.16,.12,.09),(.23,.18,.14),3,.3,.9,.03),wx=-30,wy=2.6,h=22); fr=mat('fr',(.03,.03,.032),.4); gl=mat('gls',(.02,.05,.05),.08); box(5.0,2.25,2.0,2.3,.2,4.0,fr,.03); box(5.0,2.12,2.0,1.95,.06,3.7,gl,.02); cyl(.05,1.1,(4.3,2.0,2.0),(0,0,0),steel(),.02); sign('GYM',5.0,2.1,4.75,2.0,.8,(150,14,16))
    g=np.random.default_rng(2)
    for i in range(10): pg(-5.35+i*.92,-.6+g.uniform(-.12,.12),.98,i%6,g.uniform(-12,12),i+1)
    for i in(0,9): mk('p%d'%i,(-5.35+i*.92,-.6,1.7))
    if NAME=='tenb':
        for m in(2,4,7,8): [setattr(c,'hide_render',True) for c in PEG[m][0].children]
        marks(); ren('F'); return
    full()
def tenb(): ten()
def split():
    """the sleeper pays for the runner"""
    s=cam(((4.35,-15.6,4.9),(4.35,.6,2.05),38),((4.35,-18,6),(4.35,.6,3),26),hdr='royal_esplanade_1k',hs=.40,sun=((-3,-9,8.5),(4,1,0),12,(1,.70,.42),.5),fs=2,fd=(4,0,1),ev=.5); area((11,-9,7),(6,0,1),5,420,(1,.86,.72))
    tl=rough('pl',(.035,.17,.18),(.055,.23,.24),2.2,.18,.92); bk=brick('bk',(.20,.045,.022),(.30,.085,.045),(.24,.20,.17),1.25); box(-6,4.65,11,22,.5,22,tl,.001); box(16,4.65,11,22,.5,22,bk,.001); box(5.0,1.6,2.6,.26,5.8,5.2,wood('pt',(.35,.25,.15),(.45,.33,.21)),.03); box(-6,-5,-.25,22,30,.5,wood('fl',(.10,.040,.016),(.22,.095,.04),.8,(1,9,1),.38),.001); box(16,-5,-.25,22,30,.5,rubber(),.001)
    bed(); t=treadmill(8.0,.6,-38,1.45); a=peg(7.55,-.05,1.02,2,0); a.location=(7.75,.30,.52); rack(9.9,3.7); mk('b',(1.6,1.0,2.9)); mk('t',(7.9,0,3.0)); mk('b1',(2.3,-.4,.8)); mk('t1',(7.4,-1,.8)); full(False)
def cost():
    s=cam(((0,-13.2,3.9),(0,.3,2.15),40),((0,-16,4),(0,.4,2.6),30),hdr='royal_esplanade_1k',hs=.62,sun=((-9,-6.5,8.0),(0,1.2,0),13,(1,.72,.44),.5),fs=1.8,fd=(0,-.5,1),ev=.5); area((8,-8,6),(0,0,1),5,350,(1,.86,.72))
    room(rough('pl',(.02,.14,.085),(.035,.20,.12),2.2,.2,.92),wood('fl',(.16,.065,.024),(.32,.145,.06),.8,(9,1,1),.4),wx=-7.5,wy=4,win=(-5.5,2.6,1.4,7.4),h=22)
    x=-4.0; bk=brick('b2',(.20,.045,.022),(.30,.085,.045),(.24,.20,.17),2.6); box(x,.6,1.15,2.5,1.7,2.3,bk,.02); box(x,.6,2.38,2.75,1.95,.18,rough('rf',(.14,.12,.10),(.2,.17,.15),4,.3),.02); [box(x-.35,-.27,.22+i*.17,1.35,.06,.15,steel('sh%d'%i,(.45,.47,.5),.35),.02) for i in range(9)]; box(x+.85,-.26,.95,.5,.06,1.0,mat('gls',(.05,.25,.28),.08),.01); sign('GYM',x,-.32,1.98,1.5,.42,(150,14,16))
    r=pg(0,-.1,1.75,0,0,1); cp=mat('cap',(.55,.02,.012),.6); l=lathe([(.475,0),(.50,.02),(.49,.22),(.36,.42),(0,.50)]); l.materials.append(cp); put(l,(0,-.1,2.62)); o=poly(rr(.62,.55,.26),.05,cp,.02); o.location=(0,-.62,2.64); st=steel(); cyl(.10,.13,(0,-.80,1.38),(0,90,0),st,.03); box(.0,-.93,1.42,.10,.2,.07,st,.02); tube([(-.42,-.35,1.95),(-.25,-.66,1.60),(0,-.78,1.45),(.25,-.66,1.60),(.42,-.35,1.95)],.018,mat('ln',(.85,.6,.05),.6))
    x=4.0; wd=wood('bs',(.13,.045,.016),(.26,.105,.04)); cyl(.85,.35,(x,0,.17),(0,0,0),wd,.05); cyl(.30,.42,(x,0,.55),(0,0,0),steel('sc',(.75,.55,.25),.3),.04); gl=bpy.data.materials.new('gb'); gl.use_nodes=True; b=gl.node_tree.nodes['Principled BSDF']; b.inputs['Transmission Weight'].default_value=1; b.inputs['Roughness'].default_value=.03; b.inputs['IOR'].default_value=1.12; l=lathe([(.24,.72),(.27,.9),(.55,1.35),(.72,1.80),(.66,2.25),(.38,2.58),(0,2.68)]); l.materials.append(gl); put(l,(x,0,0)); em=mat('fil',(1,.6,.2),.5); q=em.node_tree.nodes['Principled BSDF']; q.inputs['Emission Color'].default_value=(1,.55,.16,1); q.inputs['Emission Strength'].default_value=14; tube([(x-.12,0,.9),(x-.22,0,1.7),(x-.1,0,1.95),(x,0,1.72),(x+.1,0,1.95),(x+.22,0,1.7),(x+.12,0,.9)],.022,em); pl=bpy.data.lights.new('pb','POINT'); pl.energy=130; pl.color=(1,.62,.28); pl.shadow_soft_size=.3; k=bpy.data.objects.new('pb',pl); bpy.context.collection.objects.link(k); k.location=(x,0,1.8)
    PEG.clear(); [mk('t%d'%i,(q_,-.9,z)) for i,(q_,z) in enumerate(((-4,2.6),(0,3.2),(4,2.8)))]; full(False)
def bar():
    s=cam(((0,-14.6,3.6),(0,0,3.15),42),((0,-14.0,4.2),(0,0,3.85),36),hdr='royal_esplanade_1k',hs=.65,sun=((-9,-3.4,7.2),(0,1.4,0),16,(1,.72,.44),.6),fs=1.8,fd=(0,-.4,2.4),vol=.006,ev=.55); area((8,-8,7),(1,0,2),4,420,(1,.85,.72)); area((0,-3,11),(0,0,0),6,300,(.78,.84,1)); k=L(1,.60)
    room(rough('cw',(.085,.05,.24),(.135,.085,.34),1.6,.35,.95,.04),rubber(),wx=-7.5,wy=3.6,win=(-5.5,3,1.4,8.4),h=22); st=steel('br',(.68,.69,.72),.22,(40,1,1)); wd=wood('bl',(.20,.075,.025),(.36,.16,.06),1,(1,8,1)); z=2.35
    box(0,0,.45,1.5,1.5,.9,wd,.05); box(0,0,1.15,1.0,1.1,.5,wd,.05); c=lathe([(0,0),(.42,0),(.06,.86),(0,.9)]); c.materials.append(castiron()); put(c,(0,0,1.4)); rack(-5.0,2.7); rack(5.4,2.7); dumbbell(L(-3.3,-1.6),-2.1,.33,24,1.7,castiron(),st); base=set(bpy.data.objects)
    r=root((0,0,z),(0,0,0)); T=dict(bar=[cyl(.075,8.4*k,(0,0,0),(0,90,0),st,.01,64)]+[cyl(.12,1.7*k,(q*3.35*k,0,0),(0,90,0),st,.02,64) for q in(-1,1)]+[cyl(.19,.12,(q*2.5*k,0,0),(0,90,0),st,.03,64) for q in(-1,1)],
      green=[plate(.62,.26,(.012,.17,.09),(-2.72*k,0,0),(0,90,0))],red=[plate(R,.30*L(1,.8),(.42,.016,.010),((2.74+i*.33*L(1,.95))*k,0,0),(0,90,0)) for i,R in enumerate((1.36,1.36,1.18))])
    for q in T.values(): [setattr(o,'parent',r) for o in q]
    mk('piv',(0,0,z)); mk('l',(-2.8*k,0,z)); mk('r',(3.1*k,0,z)); al=sum(T.values(),[]); [setattr(o,'hide_render',True) for o in al]; marks(); ren('F'); data('z','Z')
    s.render.film_transparent=True; [setattr(o,'hide_render',True) for o in bpy.data.objects if o.type=='MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name=='v']; [setattr(o,'visible_camera',False) for o in base if o.type in('MESH','CURVE')]
    for n,q in T.items(): [setattr(o,'hide_render',o not in q) for o in al]; ren(n)
def cal():
    s=cam(((0,-13.4,3.6),(0,.3,2.75),42),((0,-14.6,4.4),(0,.3,3.75),36),hdr='venice_sunset_1k',hs=.5,sun=((-9,-3.6,7.0),(0,1.5,0),16,(1,.72,.44),.5),fs=2,fd=(0,2,3),rot=60,ev=.5); area((8,-8,6),(0,0,1),5,350,(1,.86,.72)); area((0,-3,11),(0,0,0),6,260,(.72,.85,1))
    room(rough('cw',(.36,.06,.012),(.48,.10,.022),1.8,.3,.95,.03),wood('fl',(.10,.040,.016),(.22,.095,.04),.8,(9,1,1),.38),wx=-7.2,wy=3.2,win=(-5,2.2,1.4,8),h=22)
    def p(c,W,Hh):
        c.clear(skia.Color(238,224,196)); c.drawRect(skia.Rect.MakeWH(W,190),skia.Paint(Color=skia.Color(150,14,16))); f=skia.Font(skia.Typeface.MakeFromFile('/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'),110); q=skia.Paint(AntiAlias=True,Color=skia.Color(246,232,205)); c.drawString('JANUARY',W/2-f.measureText('JANUARY')/2,136,f,q); f.setSize(64)
        for d in range(31): x=(d%7+.5)*W/7; y=290+(d//7)*168; s_=str(d+1); c.drawString(s_,x-f.measureText(s_)/2,y+22,f,skia.Paint(AntiAlias=True,Color=skia.Color(50,34,24)))
    X=L(3.0,0); Z=L(3.7,3.9); w,h=4.4,4.62; im=emboss_mat(cimg(p,1050,1102)); im.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.8; box(X,2.88,Z,w+.3,.14,h+.3,wood('fr2',(.13,.045,.016),(.26,.105,.04)),.04); g=bpy.data.meshes.new('cl'); g.from_pydata([(-w/2,0,-h/2),(w/2,0,-h/2),(w/2,0,h/2),(-w/2,0,h/2)],[],[(0,1,2,3)]); u=g.uv_layers.new(); u.data.foreach_set('uv',[0,0,1,0,1,1,0,1]); g.materials.append(im); put(g,(X,2.79,Z))
    for a,q,e in(('a',-1,1),('b',1,1),('c',1,-1),('d',-1,-1)): mk(a,(X+q*w/2,2.78,Z+e*h/2))
    shoe(L(-3.6,-1.9),-1.2,24); shoe(L(-1.7,.1),-.7,12); dumbbell(L(4.6,2.0),-.8,.33,30,1.7,castiron(),steel('d2')); full(False)
def hall():
    """6,500 members, 300 fit. one mesh, thousands of copies"""
    s=cam(((0,-47,33),(0,-1.5,0),46) if NAME=='hall' else ((0,-26,19),(0,.6,0),46),((0,-60,50),(0,0,0),30),hdr='royal_esplanade_1k',hs=.55,sun=((-30,-10,28),(0,0,0),7,(1,.68,.40),1.5),ev=.45); d=bpy.data.lights.new('sp','SPOT'); d.energy=36000; d.color=(1,.84,.55); d.spot_size=math.radians(28); d.spot_blend=.35; d.shadow_soft_size=1; o=bpy.data.objects.new('sp',d); bpy.context.collection.objects.link(o); o.location=(0,-6,34); o.rotation_euler=(Vector((0,0,0))-Vector((0,-6,34))).to_track_quat('-Z','Y').to_euler()
    box(0,0,-.25,400,400,.5,rough('gf',(.03,.045,.12),(.05,.07,.17),.6,.2,.9,.05),.001); q=5.6; box(0,0,.03,2*q,2*q,.06,rubber(),.01); low(brick('bk',(.20,.045,.022),(.30,.085,.045),(.24,.20,.17),1.6),(((-q,-q),(-q,q)),((-q,q),(q,q)),((q,-q),(q,q)),((-q,-q),(-1,-q)),((1,-q),(q,-q))),1.2,.4)
    g=np.random.default_rng(1); n=0
    for i in range(300): x,y=-q+.7+(i%18)*.6+g.uniform(-.1,.1),-q+.7+(i//18)*.62+g.uniform(-.1,.1); pg(x,y,.72,int(g.integers(0,6)),g.uniform(0,360),1)
    if NAME=='hallc': mk('box',(0,q,1.2)); full(False); return
    st=.82; P_=[(x*st+g.uniform(-.16,.16),y*st+g.uniform(-.16,.16)) for x in range(-90,91) for y in range(-60,80)]; P_=[(x,y) for x,y in P_ if max(abs(x),abs(y))>q+.9 and (y>-34)]; P_.sort(key=lambda p:math.hypot(p[0]*.72,p[1])); 
    for k,(x,y) in enumerate(P_[:6200]): pg(x,y,.72,int(g.integers(0,6)),g.uniform(0,360),2+int(k/6200*240))
    mk('box',(0,q,1.2)); full()
def hallc(): hall()
globals()[NAME]()
