import sys,os; sys.path[:0]=['/home/claude/studio/projects/zudio/t3d','/home/claude/studio/projects/parleg/t3d']
_a=sys.argv[1]; T='t' in sys.argv[2:]; sys.argv=['zp.py','none']
from zp import *
from mathutils import Vector
T='t' in sys.argv0 if hasattr(sys,'argv0') else False
def setup(bg,tgt=(0,0,3),dist=15,elev=9,lens=60,key=(-5,-6,10)):
    s=reset(540 if T else 1080,960 if T else 1920,24 if T else 72); s.render.film_transparent=False; s.cycles.adaptive_threshold=.04
    m=mat('bg',bg,.9); n=48; prof=[(-14,0),(3,0)]+[(3+3*math.sin(a),3-3*math.cos(a)) for a in np.linspace(0,math.pi/2,n)]+[(6,30)]
    V=[(x,y,z) for y,z in prof for x in(-30,30)]; F=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(prof)-1)]; me=bpy.data.meshes.new('cyc'); me.from_pydata(V,[],F); me.polygons.foreach_set('use_smooth',[True]*len(F)); me.materials.append(m); put(me,(0,0,0))
    d=bpy.data.cameras.new('c'); d.lens=lens; d.sensor_fit='HORIZONTAL'; o=bpy.data.objects.new('c',d); bpy.context.collection.objects.link(o); e=math.radians(elev); t=Vector(tgt); o.location=t+Vector((0,-dist*math.cos(e),dist*math.sin(e))); o.rotation_euler=(t-o.location).to_track_quat('-Z','Y').to_euler(); s.camera=o
    area(key,(0,0,2.5),1.6,1900,(1,.95,.88)); area((7,-7,5),(0,0,3),6,420); area((0,-9,12),(0,3,5),8,650); return s
def tube(pts,r,m,cyc=False):
    c=bpy.data.curves.new('t','CURVE'); c.dimensions='3D'; sp=c.splines.new('POLY'); sp.points.add(len(pts)-1)
    for p,q in zip(sp.points,pts): p.co=(*q[:3],1); p.radius=q[3] if len(q)>3 else 1
    sp.use_cyclic_u=cyc; sp.use_smooth=True; c.bevel_depth=r; c.bevel_resolution=10; c.use_fill_caps=True; c.materials.append(m); o=bpy.data.objects.new('t',c); bpy.context.collection.objects.link(o); return o
def cimg(paint,W=700,H=700):
    sf=skia.Surface(W,H); c=sf.getCanvas(); paint(c,W,H); a=sf.toarray(colorType=skia.kRGBA_8888_ColorType).astype(np.float32)[::-1]/255; a[...,3]=1; i=bpy.data.images.new('i',W,H); i.pixels.foreach_set(a.ravel()); i.pack(); return i
def ctext(c,s,x,y,sz,col=skia.ColorBLACK,mw=9e9):
    f=skia.Font(skia.Typeface.MakeFromFile(AN),sz); w=f.measureText(s); f.setSize(min(sz,sz*mw/w)); c.drawString(s,x-f.measureText(s)/2,y+f.getSize()*.42,f,skia.Paint(AntiAlias=True,Color=col))
def coinmat():
    def p(c,W,H): c.clear(skia.ColorBLACK); q=skia.Paint(AntiAlias=True,Color=skia.ColorWHITE,Style=skia.Paint.kStroke_Style,StrokeWidth=26); c.drawCircle(W/2,H/2,W*.46,q); ctext(c,'₹',W/2,H/2,W*.62,skia.ColorWHITE)
    m=mat('coin',(.95,.58,.12),.25,1); nt=m.node_tree; b=nt.nodes['Principled BSDF']; ti=nt.nodes.new('ShaderNodeTexImage'); ti.image=cimg(p); tc=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Location'].default_value=(.5,.5,0); L=nt.links.new; L(tc.outputs['Object'],mp.inputs[0]); L(mp.outputs[0],ti.inputs[0]); mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[6].default_value=(1,.66,.10,1); mx.inputs[7].default_value=(.50,.20,.01,1); L(ti.outputs[0],mx.inputs[0]); L(mx.outputs[2],b.inputs['Base Color']); b.inputs['Metallic'].default_value=.75; b.inputs['Roughness'].default_value=.3; bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=1; bp.inputs['Distance'].default_value=.05; L(ti.outputs[0],bp.inputs['Height']); L(bp.outputs[0],b.inputs['Normal']); ti.extension='CLIP'; return m
def coin3(loc,rot,m,sc=.42):
    bpy.ops.mesh.primitive_cylinder_add(radius=.5,depth=.09,vertices=96); o=bpy.context.object; b=o.modifiers.new('b','BEVEL'); b.width=.018; b.segments=3; o.data.materials.append(m); bpy.ops.object.shade_smooth(); o.location=loc; o.rotation_euler=[math.radians(v) for v in rot]; o.scale=(sc*2,)*3; return o
def hook():
    setup((.0,.30,.42),(0,0,3.6)); st=mat('st',(.78,.81,.86),.16,1); R=1.0; cz=3.55; x0=.55
    pts=[(x0,0,5.8),(x0,0,cz)]; arc=[(x0-R+R*math.cos(a),0,cz+R*math.sin(a)) for a in np.linspace(0,-math.pi*1.08,80)]; end=arc[-1]; tip=[(end[0]+.05*k*.3,0,end[2]+.14*k,1-.98*k/7) for k in range(1,8)]; tube(pts+arc+tip,.12,st); bx,_,bz=tip[2][:3]; tube([(bx,0,bz+.25,.5),(bx+.18,0,bz-.02,.45),(bx+.40,0,bz-.20,.04)],.12,st)
    bpy.ops.mesh.primitive_torus_add(major_radius=.24,minor_radius=.085,major_segments=64,minor_segments=24,location=(x0,0,6.0),rotation=(math.pi/2,0,0)); bpy.context.object.data.materials.append(st); bpy.ops.object.shade_smooth(); tube([(x0,0,6.18),(x0,0,7.36)],.022,mat('ln',(.95,.95,.95),.4))
    def p(c,W,H): c.clear(skia.Color(255,206,20)); ctext(c,'₹999',W/2,H*.52,W*.46,skia.Color(196,8,30),W*.86); ctext(c,'SIRF',W/2,H*.30,W*.15); ctext(c,'OFFER',W/2,H*.76,W*.17)
    g=tag(p,1.75,2.6); lx,lz=x0-R,cz-R; group(g,(lx,-.02,lz-1.06+.02),(90,-7,14),1.0)
def tap():
    setup((.0,.30,.13),(.15,0,3.3)); br=mat('br',(.86,.88,.92),.14,1); rd=mat('kn',(.80,.02,.03),.3); y=0
    def cyl(r,h,loc,rot=(0,0,0),m=br,b=.03): bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=h,vertices=96,location=loc,rotation=[math.radians(v) for v in rot]); o=bpy.context.object; q=o.modifiers.new('b','BEVEL'); q.width=b; q.segments=5; o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o
    tube([(-9,0,5.4),(-.2,0,5.4)],.33,br); cyl(.44,.35,(-1.35,0,5.4),(0,90,0)); cyl(.50,.95,(-.35,0,5.45)); tube([(-.3,0,5.4)]+[(.45+.75*math.sin(a),0,4.65+.75*math.cos(a)) for a in np.linspace(0,math.pi/2,40)]+[(1.2,0,4.35)],.32,br); cyl(.42,.24,(1.2,0,4.28)); cyl(.13,.8,(-.35,0,6.2)); cyl(.2,.2,(-.35,0,6.55))
    for a in (0,90): c=cyl(.13,1.7,(-.35,0,6.62),(90,0,a+25),rd,.1)
    m=coinmat(); r=np.random.default_rng(4)
    for i,(z,x,ro) in enumerate(((3.75,1.2,(75,20,10)),(3.0,1.27,(60,-30,40)),(2.2,1.14,(100,10,-25)))): coin3((x,0,z),ro,m)
    for i in range(70):
        lay=0 if i<34 else 1 if i<54 else 2 if i<65 else 3; R=(1.75,1.25,.75,.25)[lay]; a=r.uniform(0,6.283); q=R*math.sqrt(r.uniform(0,1)); coin3((.95+q*math.cos(a),q*math.sin(a)*.8,.06+lay*.16+r.uniform(0,.12)),(r.uniform(-16,16),r.uniform(-16,16),r.uniform(0,360)),m)
def emi():
    setup((.17,.045,.62),(0,0,2.6),elev=13); ir=mat('ir',(.05,.05,.06),.33,.85); ph=mat('ph',(.93,.94,.97),.2,.6); 
    o=box(-1.15,.25,2.55,1.9,.18,3.9,ph,.14); 
    def sc(c,W,H): c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,0),(W,H)],[skia.Color(255,190,30),skia.Color(255,60,110)]))); ctext(c,'NAYA',W/2,H*.36,W*.36,skia.ColorWHITE); ctext(c,'PHONE',W/2,H*.53,W*.32,skia.ColorWHITE)
    im_=emboss_mat(cimg(sc,520,1100)); im_.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.12; me=bpy.data.meshes.new('s'); me.from_pydata([(-.86,0,-1.8),(.86,0,-1.8),(.86,0,1.8),(-.86,0,1.8)],[],[(0,1,2,3)]); uv=me.uv_layers.new(); uv.data.foreach_set('uv',[0,0,1,0,1,1,0,1]); me.materials.append(im_); q=put(me,(-1.15,.152,2.55)); 
    root=bpy.data.objects.new('r',None); bpy.context.collection.objects.link(root); root.location=(-1.15,.25,.55)
    for w in(o,q): w.parent=root; w.location=Vector(w.location)-root.location
    root.rotation_euler=(math.radians(-7),0,math.radians(16)); root.location.z=.60
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1.05,segments=128,ring_count=64,location=(1.45,-.9,1.05)); s=bpy.context.object; bpy.ops.object.shade_smooth()
    s.data.materials.append(ir)
    def p(c,W,H): c.clear(skia.ColorTRANSPARENT); ctext(c,'EMI',W/2,H/2,W*.60,skia.ColorWHITE)
    path=[Vector(v) for v in((.62,-1.1,.62),(.35,-1.7,.12),(-.2,-2.05,.1),(-.85,-1.95,.1),(-1.4,-1.5,.1),(-1.55,-.95,.12),(-1.35,-.45,.35),(-1.2,-.1,.62))]
    dens=[]; 
    for a,b in zip(path,path[1:]): dens+=[a.lerp(b,k/40) for k in range(40)]
    L=[0]; [L.append(L[-1]+(b-a).length) for a,b in zip(dens,dens[1:])]; n=int(L[-1]/.235)
    for i in range(n+1):
        d=L[-1]*i/n; j=min(range(len(L)),key=lambda k:abs(L[k]-d)); j=min(max(j,1),len(dens)-2); t=(dens[j+1]-dens[j-1]).normalized(); bpy.ops.mesh.primitive_torus_add(major_radius=.13,minor_radius=.042,major_segments=40,minor_segments=16); k=bpy.context.object; k.scale=(1.35,.9,1); k.data.materials.append(ir); bpy.ops.object.shade_smooth(); k.location=dens[j]; e=t.to_track_quat('X','Z'); from mathutils import Quaternion; k.rotation_mode='QUATERNION'; k.rotation_quaternion=e@Quaternion((1,0,0),math.radians(90*(i%2)+12))
globals()[_a](); render('/home/claude/studio/projects/metaphor/%s.png'%_a)
