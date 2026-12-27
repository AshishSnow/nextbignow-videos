"""petrol pump video sets. psets.py name H|V [d] -> s/<name>_<H|V>_{E,F,I,Z}.png"""
import sys,os; NAME,VV=sys.argv[1],sys.argv[2]=='V'; DRR='d' in sys.argv; sys.argv=['pump.py','none']+(['d'] if DRR else [])
exec(open('/home/claude/studio/projects/pump/pump.py').read().split("if __name__=='__main__'")[0]); O=H+('sd/' if DRR else 's/')+NAME+('_V' if VV else '_H'); SPP=int(os.environ.get('SPP','22'))
import time; L=lambda h,v:v if VV else h
def cam(h,v,**k):
    a=v if VV else h; s=setup(a[0],a[1],a[2],k.pop('hdr'),k.pop('hs'),spp=SPP,**k); s.render.resolution_x,s.render.resolution_y=(1080,1920) if VV else (1920,1080); s.cycles.adaptive_threshold=.10; return s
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
def full(hide=None):
    marks(); ren('F'); data('z','Z')
    if hide:
        [setattr(o_,'hide_render',True) for o_ in hide]; ren('E')

def kids(r): return list(r.children_recursive)
def new(before): return [o for o in bpy.data.objects if o not in before]
RD=(.42,.018,.012); BU=(.012,.09,.30)
def disp(n,x,y,rz,col,sc=1):
    """dispenser with a blank screen; the numbers are drawn later at the four marks"""
    r=dispenser(x,y,rz,col,sc,rs='',lt=''); bpy.context.view_layer.update()
    for k,(a,b) in dict(a=(-.44,.30),b=(.44,.30),c=(.44,-.30),d=(-.44,-.30)).items(): mk(n+k,r.matrix_world@Vector((a,-.46,2.40+b)))
    return r
def rbox(x,y,z,a,b,c,m,bv,rot):
    o=box(0,0,0,a,b,c,m,bv); o.location=(x,y,z); o.rotation_euler=[math.radians(q) for q in rot]; return o
def pump():
    s=cam(((.9,-14.2,2.2),(.45,0,3.25),33),((.2,-17.5,2.6),(.1,0,3.1),36.5),hdr='venice_sunset_1k',hs=.055,fs=1.6,fd=(-.4,-1.2,1.4),vol=.0025,ev=.75); area((-9,2,6),(0,0,1),5,900,(.16,.34,1)); area((10,3,5),(1,0,1),4,800,(1,.12,.42)); area((2,-11,5),(0,-1,1.2),4,520,(1,.72,.45)); area((0,0,4.3),(0,-1,0),4,420,(1,.86,.66))
    box(0,0,-.25,90,60,.5,wet(),.001); box(0,14,22,120,.4,56,mat('nb',(.006,.010,.026),.9),.001); city(5); q=L(0,1)
    canopy(L(-5.0,-3.7),L(5.6,3.7),-1.6,4.4,4.55,RD,(1,.36,.06),'PETROL PUMP'); st=steel('pl',(.55,.56,.6),.35)
    for x in(L(-3.4,-3.0),L(4.0,3.0)): cyl(.20,4.6,(x,1.4,2.3),(0,0,0),st,.02)
    box(L(-1.0,-1.2),.4,.09,L(4.3,3.2),1.6,.18,rough('kb',(.30,.28,.24),(.40,.38,.33),5,.3,.8),.05); disp('p',L(-1.9,-2.0),.25,4,RD); disp('q',L(.05,-.45),.25,-4,BU); capman(L(-.85,-1.25),-1.55,14,3,1.05)
    c=car(L(3.35,1.75),L(-1.35,-1.6),196,(.62,.30,.015),L(1.12,.95)); full(kids(c))
def column():
    s=cam(((0,-13.8,3.1),(0,0,2.75),42),((0,-17.6,3.6),(0,0,3.3),44),hdr='royal_esplanade_1k',hs=.20,sun=((-9,-4.4,7.4),(0,1.2,0),7,(1,.66,.36),.5),fs=1.6,fd=(0,-.6,2.4),vol=.008,ev=.85); area((7,-6,6),(1,0,2),3.5,560,(1,.80,.58)); area((-8,1.5,4),(0,0,2),4,420,(.18,.40,1)); area((3,3.0,5.5),(1.6,0,2),2.5,500,(1,.62,.20))
    room(rough('cw',(.010,.05,.085),(.018,.085,.13),1.6,.35,.95,.04),wood('fl',(.06,.024,.010),(.15,.062,.026),.8,(1,9,1),.30),wx=-7.5,wy=3.8,win=(-5.0,2.8,1.4,8.2),h=24)
    X=L(2.2,.75); ba=steel('bs',(.75,.52,.22),.28); cyl(1.42,.26,(X,0,.13),(0,0,0),ba,.05); cyl(1.42,.18,(X,0,5.30),(0,0,0),ba,.05); g=lathe([(1.24,.26),(1.24,5.22),(1.16,5.22),(1.16,.30)]); g.materials.append(glass('gl')); put(g,(X,0,0))
    h=4.75; cut=.32+h*.038; red=mat('rd',(.85,.008,.004),.08); b=red.node_tree.nodes['Principled BSDF']; b.inputs['Transmission Weight'].default_value=.55; b.inputs['IOR'].default_value=1.2; b.inputs['Emission Color'].default_value=(1,.01,0,1); b.inputs['Emission Strength'].default_value=.55
    oil=mat('ol',(1.0,.36,.008),.04); b=oil.node_tree.nodes['Principled BSDF']; b.inputs['Transmission Weight'].default_value=.75; b.inputs['IOR'].default_value=1.25; b.inputs['Emission Color'].default_value=(1,.22,0,1); b.inputs['Emission Strength'].default_value=.16; bf=set(bpy.data.objects)
    a=lathe([(0,.31),(1.14,.31),(1.14,cut),(0,cut)]); a.materials.append(red); put(a,(X,0,0)); a=lathe([(0,cut+.012),(1.14,cut+.012),(1.14,.31+h),(0,.31+h)]); a.materials.append(oil); put(a,(X,0,0)); rng=np.random.default_rng(2); bm=glass('bb',(1,.9,.6),1.05)
    for i in range(46): q=rng.uniform(0,6.28); rr_=1.05*math.sqrt(rng.uniform(.3,1)); bpy.ops.mesh.primitive_uv_sphere_add(radius=rng.uniform(.018,.055),segments=16,ring_count=10,location=(X+rr_*math.cos(q),rr_*math.sin(q),rng.uniform(.8,4.8))); o=bpy.context.object; bpy.ops.object.shade_smooth(); o.data.materials.append(bm)
    hd=new(bf); (disp('p',5.6,1.0,-22,RD,1.35) if not VV else None); capman(L(-.55,-1.55),-.9,20,0,L(1.05,1.0)); gd=gold(r=.25)
    for x,y,z in((-2.0,-1.7,.06),(-1.86,-1.62,.18),(-2.05,-1.72,.30),(-1.25,-2.3,.06)): cyl(.42,.12,(x+L(0,-.35),y,z),(0,0,0),gd,.02)
    mk('share',(X-1.14,-.3,.31+h*.019)); mk('top',(X,-1.14,.31+h)); mk('bot',(X,-1.14,.31)); mk('cut',(X,-1.14,cut)); mk('l',(X-1.2,-.1,2.5)); mk('r',(X+1.2,-.1,2.5)); full(hd)
def close():
    """one dispenser, close. big screen, preset buttons, nozzle"""
    s=cam(((-.9,-9.6,2.5),(-.9,0,2.15),43),((0,-12.6,2.7),(0,0,2.4),43),hdr='venice_sunset_1k',hs=.10,sun=((-9,-6.2,7.6),(0,.6,0),6,(1,.66,.36),.6),fs=1.5,fd=(.9,-.7,2.2),rot=60,vol=.004,ev=.8); area((-7,-4,5),(1,0,2),3.5,420,(.22,.42,1)); area((6,-7,5),(1,0,2),3,460,(1,.74,.5)); area((4,2.2,4),(1,0,2.5),2.5,300,(1,.30,.10))
    room(rough('cw',(.030,.012,.085),(.055,.024,.14),1.6,.35,.95,.04),wood('fl',(.05,.020,.010),(.12,.05,.024),.8,(9,1,1),.32),wx=-7.5,wy=3.4,win=(-6.0,2.4,1.4,8.2),h=24); X=L(1.25,0); sc=L(1.28,1.30); disp('p',X,0,L(-7,0),RD,sc); r=root((X,0,0),(0,0,L(-7,0))); r.scale=(sc,)*3; kb=mat('kb2',(.012,.012,.014),.4); bt=rough('bt',(.80,.62,.30),(.86,.68,.36),10,.05,.35,.003)
    o=box(0,-.42,1.60,.86,.07,.62,kb,.03); o.parent=r; bpy.context.view_layer.update()
    for i,t in enumerate(('100','200','500')):
        o=box(-.27+i*.27,-.47,1.73,.225,.07,.20,bt,.025); o.parent=r; pic(txt([(t,92,128,(40,20,8))],(222,180,96)),.19,.16,220,185,(-.27+i*.27,-.512,1.73),par=r); mk('k%d'%i,r.matrix_world@Vector((-.27+i*.27,-.51,1.73)))
    for i in range(6): o=box(-.27+(i%3)*.27,-.465,1.52-(i//3)*.13,.225,.05,.10,mat('kg',(.16,.16,.17),.5),.02); o.parent=r
    capman(L(-1.65,-1.35),-1.1,18,3,L(1.15,.95)); full()
def tanker(x,y,rz,sc=1):
    r=root((x,y,0),(0,0,rz)); r.scale=(sc,)*3; cb=rough('tc',(.62,.30,.015),(.50,.24,.012),6,.05,.25,.002); st=steel('ts2',(.62,.63,.66),.25,(1,1,1)); dk=mat('ck2',(.012,.012,.014),.6); cr=wood('cw',(.42,.20,.075),(.62,.36,.16)); gl=mat('cg2',(.012,.02,.03),.05); rd=mat('rs',(.42,.018,.012),.4)
    ob=[box(-.5,0,.62,5.6,1.0,.16,dk,.03),cyl(.82,3.9,(.75,0,1.52),(0,90,0),st,.16),box(-2.45,0,1.25,1.15,1.45,1.5,cb,.16),box(-2.75,0,1.55,.62,1.30,.55,gl,.08),box(-2.72,0,1.96,.6,1.36,.12,cb,.05)]+[cyl(.835,.10,(q,0,1.52),(0,90,0),rd,.01) for q in(-.4,.75,1.9)]+[box(q,0,2.36,.5,.5,.10,dk,.03) for q in(0,1.4)]
    for px in(-2.4,.9,1.9):
        for s in(-1,1): ob+=[cyl(.42,.28,(px,s*.62,.42),(90,0,0),dk,.05),cyl(.23,.30,(px,s*.62,.42),(90,0,0),cr,.02)]
    ob+=[cyl(.12,.06,(-3.03,s*.5,.92),(0,90,0),em('hl_',(1,.80,.45),9),.02) for s in(-1,1)]
    for o in ob: o.parent=r
    return r
def board(x,y,z,w,h,n):
    st=steel('pl2',(.55,.56,.6),.35); [box(x+q*w*.36,y+.2,z/2,.16,.16,z,st,.02) for q in(-1,1)]; box(x,y+.18,z,w+.3,.34,h+.3,rough('bd',RD,tuple(q*.8 for q in RD),8,.05,.4,.003),.08); pic(txt([('PETROL',190,250,(255,240,215))],(16,7,9)),w,h,int(700*w/h),700,(x,y,z),glow=1.3)
    for k,(a,b) in dict(a=(-.5,.12),b=(.5,.12),c=(.5,-.46),d=(-.5,-.46)).items(): mk(n+k,(x+a*w,y-.01,z+b*h))
    ne=em('ne2',(1,.36,.06),14); [box(x,y-.02,z+q*(h/2+.08),w+.2,.05,.05,ne,.01) for q in(-1,1)]
def road():
    """price board and the tanker"""
    s=cam(((0,-15.5,2.4),(0,0,3.05),35),((0,-19.5,2.6),(0,0,3.4),38),hdr='venice_sunset_1k',hs=.10,fs=1.8,fd=(0,-1.0,2),rot=40,vol=.002,ev=.8); area((-10,3,6),(0,0,2),5,900,(1,.20,.10)); area((10,2,6),(0,0,2),5,900,(.45,.16,1)); area((1,-12,6),(0,0,2),4.5,820,(1,.76,.5))
    box(0,0,-.25,90,60,.5,wet(),.001); box(0,14,22,120,.4,56,mat('nb',(.030,.010,.034),.9),.001); city(9); ln=mat('ln',(.62,.55,.40),.7); [box(-14+i*3,-2.9,.012,1.5,.14,.02,ln,.002) for i in range(10)]
    board(L(-3.3,0),.6,L(3.1,4.2),L(4.2,3.9),L(3.4,3.2),'b'); t=tanker(L(3.9,.35),L(-.9,-1.0),L(0,0),L(1.0,.80)); capman(L(-.45,-2.65),-1.3,8,3,L(1.05,.9)); full(kids(t))
def under():
    s=cam(((.2,-18.5,1.0),(.2,0,-.05),39),((.2,-22,1.0),(.2,0,.25),45),hdr='venice_sunset_1k',hs=.06,fs=2.2,fd=(0,-1.0,0),vol=.0015,ev=.9); area((-9,-3,8),(0,0,2),4,700,(.18,.36,1)); area((9,-6,6),(0,0,0),4,420,(1,.62,.34)); area((1,-11,.5),(1,0,-3.6),5,330,(1,.74,.46)); area((1,0,3.9),(1,-1,0),4,300,(1,.86,.66)); box(0,14,18,120,.4,70,mat('nb',(.006,.012,.032),.9),.001); city(8); g=np.random.default_rng(8)
    cx=L(1.4,.2); Ln=L(8.8,5.0); so=rough('so1',(.075,.030,.014),(.17,.072,.032),2.2,.9,.98,.12); so2=rough('so2',(.045,.018,.010),(.11,.045,.022),1.4,1,.98,.18)
    bpy.ops.mesh.primitive_cube_add(size=1,location=(0,3.0,-5.2)); gr=bpy.context.object; gr.scale=(40,8,10.1); gr.data.materials.append(so); bpy.ops.object.transform_apply(scale=True)
    bpy.ops.mesh.primitive_cylinder_add(radius=1.72,depth=Ln+.5,vertices=96,location=(cx,-1.0,-2.45),rotation=(0,math.radians(90),0)); cu=bpy.context.object; q=gr.modifiers.new('b','BOOLEAN'); q.object=cu; q.operation='DIFFERENCE'; cu.hide_render=True; box(0,3.0,-.10,40,8.02,.22,wet(),.01)
    for i in range(90): a=g.uniform(-9,9); z=g.uniform(-8.5,-.5); rr_=g.uniform(.05,.17); (abs(a-cx)<Ln/2+.7 and abs(z+2.45)<1.95) or cyl(rr_,.12,(a,-1.0,z),(90,g.uniform(0,180),0),so2 if i%2 else rough('rk',(.16,.13,.10),(.26,.22,.18),6,.4),.03,9)
    st=steel('tk',(.50,.52,.56),.38,(1,1,1)); n=96; V=[];F=[]
    for x in(-Ln/2,Ln/2):
        for R in(1.46,1.60):
            for i in range(n+1): a=math.pi*i/n; V.append((x,R*math.sin(a),R*math.cos(a)))
    k=n+1
    for i in range(n): F+=[(i,i+1,i+1+k,i+k)[::-1],(2*k+i,2*k+i+1,3*k+i+1,3*k+i),(i,i+1,2*k+i+1,2*k+i),(k+i,3*k+i,3*k+i+1,k+i+1)]
    F+=[(0,2*k,3*k,k),(n,k+n,3*k+n,2*k+n)]; me=bpy.data.meshes.new('t'); me.from_pydata(V,[],F); me.materials.append(st); put(me,(cx,-.95,-2.45))
    for q in(-1,1): o=cyl(1.58,.12,(cx+q*(Ln/2+.02),-.95,-2.45),(0,90,0),st,.03); c=o.modifiers.new('b','BOOLEAN'); bpy.ops.mesh.primitive_cube_add(size=4,location=(cx+q*(Ln/2+.02),-2.96,-2.45)); k=bpy.context.object; c.object=k; k.hide_render=True
    oil=mat('ol',(.95,.20,.001),.05); b=oil.node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value=(1,.20,0,1); b.inputs['Emission Strength'].default_value=.20; b.inputs['Coat Weight'].default_value=1
    lv=.42; a0=math.acos(lv/1.45); pts=[(1.45*math.sin(a),1.45*math.cos(a)) for a in np.linspace(a0,math.pi,80)]+[(0,lv)]; V=[(x,p[0],p[1]) for x in(-Ln/2+.06,Ln/2-.06) for p in pts]; m=len(pts); F=[tuple(range(m)),tuple(range(2*m-1,m-1,-1))]+[(i,(i+1)%m,(i+1)%m+m,i+m) for i in range(m)]; me=bpy.data.meshes.new('ol'); me.from_pydata(V,[],F); me.materials.append(oil); ol=put(me,(cx,-.955,-2.45))
    xs=L((-1.6,3.0),(-1.15,1.75)); [tube([(x,-.9,-.9),(x,-.9,.3)],.10,st) for x in xs]; disp('p',xs[0],.2,6,RD,1.05); disp('q',xs[1],.2,-6,BU,1.05); capman(L(.7,.32),-.2,-6,3,1.0)
    if not VV: board(-5.8,.2,2.75,2.5,2.1,'b'); canopy(-3.6,6.4,-.4,4.0,4.15,RD,(1,.36,.06),'')
    mk('s0',(cx-Ln/2,-1,-2.45+lv)); mk('s1',(cx+Ln/2,-1,-2.45+lv)); mk('bt',(cx,-1,-3.9)); full([ol])
def bulb(x,y,sc=1):
    r=root((x,y,0),(0,0,0)); r.scale=(sc,)*3; wd=wood('bs2',(.13,.045,.016),(.26,.105,.04)); gl=glass('gb',(1,1,1),1.12,.03); em_=em('fil',(1,.55,.16),14); ob=[cyl(.60,.24,(0,0,.12),(0,0,0),wd,.05),cyl(.24,.34,(0,0,.42),(0,0,0),steel('sc',(.75,.55,.25),.3),.04)]
    l=lathe([(.20,.55),(.22,.70),(.44,1.05),(.58,1.40),(.53,1.75),(.30,2.0),(0,2.08)]); l.materials.append(gl); ob+=[put(l,(0,0,0)),tube([(-.10,0,.7),(-.18,0,1.32),(-.08,0,1.5),(0,0,1.34),(.08,0,1.5),(.18,0,1.32),(.10,0,.7)],.018,em_)]
    for o in ob: o.parent=r
    pl=bpy.data.lights.new('pb','POINT'); pl.energy=90; pl.color=(1,.62,.28); pl.shadow_soft_size=.3; k=bpy.data.objects.new('pb',pl); bpy.context.collection.objects.link(k); k.location=(x,y,1.4*sc)
def jar(x,y,sc=1,fill=.6):
    r=root((x,y,0),(0,0,0)); r.scale=(sc,)*3; g=lathe([(.62,.02),(.66,.10),(.66,1.45),(.46,1.72),(.46,1.90),(.42,1.90),(.42,1.70),(.61,1.44),(.61,.12),(0,.10)]); g.materials.append(glass('jg')); oil=mat('ol2',(1.0,.34,.006),.05); b=oil.node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value=(1,.22,0,1); b.inputs['Emission Strength'].default_value=.18
    o=lathe([(0,.12),(.59,.12),(.60,.12+1.3*fill),(0,.12+1.3*fill)]); o.materials.append(oil)
    for q in(put(g,(0,0,0)),put(o,(0,0,0))): q.parent=r
def cardm(x,y,rz,sc=1):
    r=root((x,y,0),(0,0,rz)); r.scale=(sc,)*3; bd=rough('cm',(.035,.05,.09),(.05,.07,.12),10,.05,.35,.003); ob=[box(0,0,.95,1.0,.42,1.8,bd,.12)]; k=[pic(txt([('PAID',150,130,(20,60,40)),('₹500',170,300,(20,60,40))],(150,220,180)),.76,.62,480,390,(0,-.215,1.42),glow=1.0)]
    for i in range(12): ob.append(box(-.24+(i%3)*.24,-.21,.92-(i//3)*.18,.18,.07,.12,mat('ky%d'%(i==11),(.75,.72,.66) if i!=11 else (.02,.40,.10),.5),.025))
    ob.append(box(.1,-.05,.02,.78,.05,.5,mat('cdc',(.62,.36,.05),.3),.02))
    for o in ob+k: o.parent=r
def cost():
    s=cam(((0,-13.4,3.9),(0,.3,2.3),40),((0,-18.5,4.6),(0,.2,3.0),42),hdr='royal_esplanade_1k',hs=.42,sun=((-9,-6.5,8.0),(0,1.2,0),11,(1,.70,.42),.5),fs=1.8,fd=(0,-.5,1),vol=.004,ev=.6); area((8,-8,6),(0,0,1),5,380,(1,.84,.68)); area((-7,1,5),(0,0,1),4,300,(.4,.45,1))
    room(rough('pl',(.075,.012,.035),(.12,.022,.055),2.0,.25,.92,.03),wood('fl',(.13,.05,.018),(.27,.115,.045),.8,(9,1,1),.36),wx=-7.5,wy=4,win=(-5.5,2.6,1.4,7.8),h=24); pd=rough('pd',(.34,.20,.10),(.42,.26,.14),6,.2,.7,.01)
    xs=L((-4.8,-1.6,1.6,4.8),(-1.75,1.75,-1.75,1.75)); ys=L((0,0,0,0),(1.6,1.6,-2.2,-2.2)); hh=L((.5,)*4,(2.7,2.7,.4,.4)); h=.5
    bf=set(bpy.data.objects)
    for x,y,h in zip(xs,ys,hh): cyl(1.28,h,(x,y,h/2),(0,0,0),pd,.06)
    def lift(k,f):
        b0=set(bpy.data.objects); f()
        for o in new(b0):
            if o.parent is None: o.location.z+=hh[k]
    lift(0,lambda:[capman(xs[0]+(-.55,0,.55)[i],ys[0]+(.35,-.35,.35)[i],(20,5,-15)[i],(0,3,1)[i],.88) for i in range(3)]); lift(1,lambda:bulb(xs[1],ys[1],.98)); lift(2,lambda:jar(xs[2],ys[2],1.0)); lift(3,lambda:cardm(xs[3],ys[3],-12,.98))
    for i in range(4): mk('t%d'%i,(xs[i],ys[i]-.6,hh[i]+2.45)); mk('j%d'%i,(xs[i],ys[i],hh[i]+1.95))
    full()
def places():
    """same pump, two roads. seen from above"""
    s=cam(((0,-17,13),(0,1.1,.2),37),((0,-21,20.5),(0,-.3,.6),35),hdr='royal_esplanade_1k',hs=.42,sun=((-8,-7,8.5),(0,0,0),10,(1,.66,.38),.8),rot=60,ev=.15); area((3,-3,14),(1.5,0,0),8,650,(1,.88,.74)); box(0,0,-.35,120,120,.5,rough('gd',(.30,.13,.035),(.40,.19,.06),1.0,.4,.9,.03),.001); g=np.random.default_rng(4)
    ce=L(((-5.0,0),(5.0,0)),((0,4.1),(0,-4.1))); rd_=rough('rdm',(.030,.032,.038),(.055,.058,.066),9,.3,.8,.01); ln=mat('ln2',(.75,.68,.5),.7); gr=[rough('grs',(.05,.13,.03),(.09,.20,.05),3,.7,.95,.05),rough('dst',(.34,.20,.09),(.44,.28,.14),3,.7,.95,.05)]
    for k,(X,Y) in enumerate(ce):
        w=L(9.2,8.6); box(X,Y,.05,w,7.4,.32,gr[k],.06); box(X,Y-1.9,.225,w,2.7,.02,rd_,.002); [box(X-w/2+.6+i*1.25,Y-1.9,.24,.6,.09,.01,ln,.001) for i in range(7)]; box(X,Y+1.4,.225,4.6,2.3,.03,mat('cc',(.40,.38,.33),.8),.01)
        b0=set(bpy.data.objects); canopy(X-1.7,X+1.7,Y+.75,Y+2.15,1.75,RD,(1,.36,.06),''); st=steel('pl',(.55,.56,.6),.35); [cyl(.07,1.8,(X+q,Y+1.5,.9),(0,0,0),st,.01) for q in(-1.3,1.3)]; dispenser(X-.5,Y+1.2,0,RD,.42); dispenser(X+.5,Y+1.2,0,BU,.42)
        for o in new(b0):
            if o.parent is None: o.location.z+=.22
        C=[(.62,.30,.015),(.42,.02,.012),(.02,.12,.34),(.55,.52,.45),(.02,.22,.12)]
        if k==0:
            for i in range(5): c=car(X-3.7+i*1.85,Y-1.25,0,C[i],.42); c.location.z=.22; c=car(X-3.3+i*1.85,Y-2.55,180,C[(i+2)%5],.42); c.location.z=.22
            for q in(-.9,.9): c=car(X+q,Y+.35,0,C[int(q>0)*3],.40); c.location.z=.24
            for i in range(9): x=X+(-1)**i*g.uniform(2.6,4.2); y=Y+g.uniform(.2,3.2); hh=g.uniform(.7,1.9); box(x,y,.2+hh/2,.75,.75,hh,rough('bl%d'%(i%3),[(.35,.12,.06),(.10,.16,.30),(.40,.30,.18)][i%3],[(.42,.16,.08),(.14,.21,.36),(.46,.36,.23)][i%3],4,.1,.8),.05)
        else:
            c=car(X-2.6,Y-2.5,0,C[1],.42); c.location.z=.22; a=peg(X+.1,Y+.55,.42,3,0); a.location.z=.24
            for i in range(7): x=X+(-1)**i*g.uniform(2.6,4.1); y=Y+g.uniform(.4,3.2); cyl(.05,.5,(x,y,.45),(0,0,0),wood('tr',(.13,.045,.016),(.26,.105,.04)),.01,16); l=lathe([(0,0),(.30,.12),(.22,.45),(0,.75)]); l.materials.append(gr[0]); put(l,(x,y,.60))
        mk('n%d'%k,(X,Y+3.2,1.2)); mk('m%d'%k,(X,Y-3.7,.2))
    full()
def many():
    """a country full of pumps"""
    s=cam(((0,-23,11.5),(0,1.2,0),38),((0,-30,27),(0,0,0),34),hdr='royal_esplanade_1k',hs=.10,fs=None,ev=.85); area((-14,6,16),(0,0,0),10,3200,(.20,.40,1)); area((12,-12,16),(0,0,0),9,3600,(1,.62,.36)); box(0,0,-.25,200,200,.5,rough('gf',(.008,.022,.065),(.014,.036,.095),.8,.25,.9,.05),.001)
    rd=rough('mr',RD,tuple(q*.8 for q in RD),5,.05,.4,.003); st=steel('ms',(.55,.56,.6),.35); w=em('mw',(1,.72,.38),9); ne=em('mn',(1,.36,.06),10); parts=[]
    def join(ob,n):
        bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in ob]; bpy.context.view_layer.objects.active=ob[0]
        for o in ob: bpy.context.view_layer.objects.active=o; o.modifiers.clear()
        bpy.context.view_layer.objects.active=ob[0]; bpy.ops.object.join(); o=bpy.context.object; bpy.ops.object.transform_apply(location=True,rotation=True,scale=True); return o.data,o
    ob=[box(0,0,.92,1.25,.75,.16,rd,.02),box(0,-.38,.86,1.25,.02,.03,ne,.0),box(0,0,.835,.7,.35,.015,w,.0)]+[box(q,.12,.42,.06,.06,.84,st,.0) for q in(-.45,.45)]+[box(q,0,.22,.20,.16,.44,m_,.02) for q,m_ in((-.17,rd),(.17,mat('mb',BU,.4)))]+[box(0,0,.02,1.1,.7,.04,mat('mk',(.30,.28,.25),.8),.01)]; me,o=join(ob,'mp'); o.hide_render=True; o.location=(0,0,-50); g=np.random.default_rng(3); pts=[]
    for iy in range(-9,15):
        for ix in range(-19,20):
            x=ix*2.3+(iy%2)*1.15+g.uniform(-.2,.2); y=iy*2.15+g.uniform(-.15,.15); pts.append((x,y,ix+iy))
    first=set(i for i in range(len(pts)) if pts[i][2]%2==0); sec=[]
    for i,(x,y,_) in enumerate(pts):
        r=root((x,y,0),(0,0,0)); k=put(me,(0,0,0)); k.parent=r; k.rotation_euler=(0,0,math.radians(g.uniform(-7,7)))
        if i in first: continue
        sec.append((math.hypot(x*.7,y),r))
    sec.sort(key=lambda q:q[0]); [PEG.append((r,1+int(i/len(sec)*200))) for i,(_,r) in enumerate(sec)]; marks(); ren('F'); data('z','Z'); data('id','I'); [setattr(c,'hide_render',True) for r,_ in PEG for c in r.children]; ren('E')
def more():
    """CNG, EV charging, a shop"""
    s=cam(((0,-14.0,2.5),(0,0,2.75),36),((0,-20,3),(0,0,3),30),hdr='venice_sunset_1k',hs=.07,fs=1.6,fd=(0,-1,1.4),vol=.0025,ev=.8); area((-9,2,6),(0,0,1),5,900,(.10,1,.45)); area((10,3,5),(1,0,1),4,800,(.20,.35,1)); area((1,-11,5),(0,-1,1.2),4,560,(1,.76,.5))
    box(0,0,-.25,90,60,.5,wet(),.001); box(0,14,22,120,.4,56,mat('nb',(.004,.018,.020),.9),.001); city(12); gn=(.015,.20,.08); wh=rough('ew',(.62,.60,.54),(.70,.68,.62),8,.05,.35,.003); dk=mat('dk3',(.012,.012,.014),.4); nb=em('nb_',(.05,.75,1),12)
    r=disp('p',-4.6,.2,8,gn,1.12); box(-4.6,.2,3.72,1.7,.22,.55,rough('sg',gn,tuple(q*.8 for q in gn),6,.05,.4,.003),.06); pic(txt([('CNG',150,155,(255,244,220))],(24,110,62)),1.45,.42,700,200,(-4.6,.085,3.72),glow=1.2)
    box(-.6,.2,1.35,1.05,.62,2.6,wh,.14); box(-.6,-.12,1.95,.78,.04,.95,dk,.05); bo=skia.Path()
    def bolt(c,W,Hh): c.clear(skia.Color(4,16,22)); p=skia.Path(); [p.moveTo(*q) if i==0 else p.lineTo(*q) for i,q in enumerate(((230,50),(110,290),(200,290),(160,490),(300,220),(205,220)))]; p.close(); c.drawPath(p,skia.Paint(AntiAlias=True,Color=skia.Color(90,235,255)))
    pic(bolt,.62,.80,420,540,(-.6,-.145,1.95),glow=3); [box(-.6+q*.53,-.05,1.35,.03,.10,2.3,nb,.01) for q in(-1,1)]; tube([(-.08,-.1,1.5),(.35,-.5,.7),(.7,-.7,.35),(1.15,-.9,.62)],.055,dk); car(2.2,-1.25,196,(.55,.52,.46),.80)
    box(5.2,1.6,1.55,3.6,2.4,3.1,brick('b3',(.20,.045,.022),(.30,.085,.045),(.24,.20,.17),2.2),.03); box(5.2,.36,1.45,2.7,.06,1.7,em('sw',(1,.62,.26),3.2),.02); [box(5.2+q,.31,1.45,.07,.08,1.75,wh,.01) for q in(-1.35,-.45,.45,1.35)]; g=np.random.default_rng(1); [box(4.05+i*.29,.32,.86+j*.62,.17,.08,.34,mat('it%d'%((i+j)%5),[(.5,.03,.02),(.02,.2,.5),(.05,.35,.1),(.6,.4,.05),(.4,.05,.35)][(i+j)%5],.5),.03) for i in range(9) for j in range(2)]
    [box(3.55+i*.42,.05,2.62,.42,.9,.07,mat('aw%d'%(i%2),[(.45,.02,.012),(.70,.66,.58)][i%2],.7),.01) for i in range(9)]; pic(txt([('SHOP',150,155,(255,244,220))],(110,26,18)),2.0,.45,890,200,(5.2,.38,3.02),glow=1.2); capman(3.0,-.2,-10,1,.9) if 0 else None; full()
def haq():
    """air, water, first aid"""
    s=cam(((0,-13.0,3.0),(0,0,2.35),40),((0,-18.5,4.4),(0,0,2.5),38),hdr='royal_esplanade_1k',hs=.5,sun=((-8,-8.0,8.0),(0,1.5,0),12,(1,.74,.48),.5),fs=1.8,fd=(0,-.6,1.3),ev=.2); area((8,-8,6),(0,0,1),5,350,(1,.86,.72))
    room(brick('bk',(.02,.10,.20),(.035,.15,.28),(.18,.22,.26),1.25),rough('pv',(.16,.12,.09),(.23,.18,.14),3,.3,.9,.03),wx=-30,wy=3.0,h=24); xs=L((-4.2,0,4.2),(-1.75,2.0,.1)); ys=L((0,0,0),(1.6,1.6,-3.0)); rd=rough('ar',RD,tuple(q*.8 for q in RD),8,.05,.35,.003); dk=mat('dk4',(.012,.012,.014),.5); wh=rough('hw',(.66,.62,.54),(.74,.70,.62),8,.05,.4,.003); st=steel('hs'); x,y=xs[0],ys[0]
    box(x,y+.3,1.2,1.0,.7,2.4,rd,.12); cyl(.42,.14,(x,y-.08,1.85),(90,0,0),st,.03); cyl(.36,.05,(x,y-.17,1.85),(90,0,0),mat('dl',(.80,.76,.66),.5),.01); rbox(x+.08,y-.21,1.93,.05,.03,.30,mat('nd',(.6,.02,.01),.4),.005,(0,40,0)); tube([(x+.45,y-.1,1.3),(x+.95,y-.4,.9),(x+.7,y-.8,.3),(x-.1,y-1.0,.12),(x-.55,y-.95,.35)],.05,dk); bpy.ops.mesh.primitive_torus_add(major_radius=.52,minor_radius=.22,location=(x-.95,y-.75,.74),rotation=(math.radians(90),0,math.radians(24)),major_segments=72,minor_segments=28); t=bpy.context.object; t.data.materials.append(rubber()); bpy.ops.object.shade_smooth(); cyl(.32,.16,(x-.95,y-.75,.74),(90,0,24),st,.03)
    x,y=xs[1],ys[1]; box(x,y+.2,1.0,1.15,.9,2.0,wh,.10); wt=glass('wt',(.55,.80,1),1.2,.04); l=lathe([(0,0),(.20,0),(.22,.18),(.44,.42),(.46,1.35),(.40,1.45),(0,1.47)]); wb=mat('wb',(.05,.32,.75),.08); b=wb.node_tree.nodes['Principled BSDF']; b.inputs['Transmission Weight'].default_value=.6; b.inputs['Emission Color'].default_value=(.03,.25,.7,1); b.inputs['Emission Strength'].default_value=.25; l.materials.append(wb); put(l,(x,y+.2,2.0)); box(x,y-.30,1.45,.7,.06,.5,dk,.04); cyl(.05,.22,(x,y-.42,1.45),(90,0,0),st,.01); g=lathe([(.16,0),(.21,.5),(.18,.5),(.14,.03),(0,.03)]); g.materials.append(glass('gg')); put(g,(x+.95,y-.7,0)); g=lathe([(0,.04),(.14,.04),(.17,.36),(0,.36)]); g.materials.append(wb); put(g,(x+.95,y-.7,0))
    x,y=xs[2],ys[2]; box(x,y+.2,.55,1.7,1.1,1.1,wood('nt2',(.13,.045,.016),(.26,.105,.04)),.05); box(x,y+.1,1.72,1.45,.62,1.15,wh,.12); [box(x,y-.225-.006*(a>.5),1.72,a,.03,b_,mat('cx',(.62,.015,.01),.4),.004) for a,b_ in((.24,.74),(.74,.24))]; tube([(x-.3,y+.1,2.28),(x-.26,y+.1,2.50),(x+.26,y+.1,2.50),(x+.3,y+.1,2.28)],.05,dk)
    for i in range(3): mk('t%d'%i,(xs[i],ys[i]-.3,L(3.55,(3.6,3.6,2.75)[i])))
    full()
def measure():
    """the sealed 5 litre can and the paper test"""
    s=cam(((0,-11.5,3.6),(0,0,1.95),42),((0,-15.5,4.6),(0,0,2.2),42),hdr='venice_sunset_1k',hs=.34,sun=((-8,-5.0,7.0),(0,.4,0),13,(1,.70,.40),.45),fs=1.6,fd=(0,-.8,1.2),rot=60,vol=.004,ev=.6); area((8,-8,6),(0,0,1),5,380,(1,.84,.68)); area((0,-2,10),(0,0,0),5,260,(.7,.84,1))
    room(rough('cw',(.36,.075,.010),(.48,.12,.020),1.8,.3,.95,.03),wood('fl',(.10,.040,.016),(.24,.10,.042),.7,(9,1,1),.34),wx=-7.2,wy=3.6,win=(-5.5,2.4,1.4,8.4),h=24); st=steel('ms2',(.66,.67,.70),.22,(1,1,30)); X=L(-2.6,-1.05); Y=L(0,.9)
    l=lathe([(0,0),(.98,0),(1.02,.05),(1.02,1.70),(.42,2.35),(.40,2.95),(.47,3.02),(.42,3.04),(.36,2.96),(.36,2.33),(0,2.30)]); l.materials.append(st); put(l,(X,Y,0)); [tube([(X+1.0,Y,1.45),(X+1.45,Y,1.40),(X+1.45,Y,.55),(X+1.0,Y,.45)],.07,st)]; box(X,Y-.40,2.64,.10,.05,.50,glass('sl',(1,.9,.7),1.1),.01)
    r=root((X,Y,0),(0,0,-6)); cyl(.36,.07,(0,-1.02,1.00),(90,0,0),gold(r=.3),.02).parent=r; pic(txt([('5 L',250,330,(120,20,14))],(222,170,70)),.44,.44,500,500,(0,-1.065,1.00),par=r); mk('seal',(X,Y-1.1,1.0)); mk('can',(X,Y,3.0)); mk('neck',(X,Y-.42,2.64))
    px,py=L(2.3,.95),L(-.5,-2.0); pb=cloth('pp',(.80,.76,.66),160); rbox(px,py,.05,2.1,1.7,.05,pb,.01,(0,0,-9)); mk('pa',(px,py,.08)); a=rough('nz2',(.42,.02,.012),(.34,.016,.01),12,.05,.4,.003); nx,ny=px+.05,py+.1
    tube([(nx,ny,1.30),(nx+.10,ny+.05,1.60),(nx+.45,ny+.15,2.05)],.085,st); rbox(nx+.88,ny+.28,2.36,1.10,.34,.42,a,.10,(0,-28,16)); tube([(nx+1.4,ny+.45,2.65),(nx+2.0,ny+.7,2.4),(nx+2.3,ny+1.2,1.4),(nx+2.6,ny+1.8,.4)],.11,mat('hs_',(.012,.012,.014),.5)); mk('tip',(nx,ny,1.24)); capman(.35,1.9,10,3,1.0) if not VV else None; full()
globals()[NAME]()
