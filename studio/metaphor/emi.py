import sys; sys.path[:0]=['/home/claude/studio/projects/metaphor']
A=sys.argv[1]; D='d' in sys.argv[2:]
src=open('/home/claude/studio/projects/metaphor/mp.py').read(); src=src[:src.index('globals()[_a]()')]; exec(src)
from mathutils import Quaternion
from bpy_extras.object_utils import world_to_camera_view as wv
import json
P={}
def stage(bg,tgt,dist,elev,lens=60,key=(-4.5,-4,9),kp=1500,Y0=7):
    s=reset(432 if D else 1080,768 if D else 1920,28 if D else 80); s.render.film_transparent=False; s.cycles.adaptive_threshold=.03; s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'
    wd=s.world.node_tree.nodes['Background']; wd.inputs[0].default_value=(1,.95,.88,1); wd.inputs[1].default_value=.22
    m=mat('bg',bg,.95); nt=m.node_tree; b=nt.nodes['Principled BSDF']; L=nt.links.new; tc=nt.nodes.new('ShaderNodeTexCoord'); n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=22; n.inputs['Detail'].default_value=8; bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.10; bp.inputs['Distance'].default_value=.02; L(tc.outputs['Object'],n.inputs[0]); L(n.outputs[0],bp.inputs['Height']); L(bp.outputs[0],b.inputs['Normal'])
    prof=[(-20,0),(Y0-5,0)]+[(Y0-5+5*math.sin(a),5-5*math.cos(a)) for a in np.linspace(0,math.pi/2,60)]+[(Y0,40)]
    V=[(x,y,z) for y,z in prof for x in(-40,40)]; F=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(prof)-1)]; me=bpy.data.meshes.new('cyc'); me.from_pydata(V,[],F); me.polygons.foreach_set('use_smooth',[True]*len(F)); me.materials.append(m); put(me,(0,0,0))
    d=bpy.data.cameras.new('c'); d.lens=lens; d.sensor_fit='HORIZONTAL'; o=bpy.data.objects.new('c',d); bpy.context.collection.objects.link(o); e=math.radians(elev); t=Vector(tgt); o.location=t+Vector((0,-dist*math.cos(e),dist*math.sin(e))); o.rotation_euler=(t-o.location).to_track_quat('-Z','Y').to_euler(); s.camera=o
    ld=bpy.data.lights.new('k','SPOT'); ld.energy=kp*11; ld.color=(1,.90,.78); ld.spot_size=math.radians(74); ld.spot_blend=1; ld.shadow_soft_size=.75; k=bpy.data.objects.new('k',ld); bpy.context.collection.objects.link(k); k.location=key; k.rotation_euler=(Vector((.2,.3,.8))-Vector(key)).to_track_quat('-Z','Y').to_euler()
    area((7,-5,6),(0,0,1.5),5,130,(.85,.92,1)); area((3,1.5,11),(0,0,1),3,330,(1,.92,.8)); return s
def iron():
    m=mat('ir',(.055,.055,.062),.36,.9); nt=m.node_tree; b=nt.nodes['Principled BSDF']; L=nt.links.new; tc=nt.nodes.new('ShaderNodeTexCoord'); n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=9; n.inputs['Detail'].default_value=10; bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.16; bp.inputs['Distance'].default_value=.03; mr=nt.nodes.new('ShaderNodeMapRange'); mr.inputs[3].default_value=.25; mr.inputs[4].default_value=.52; L(tc.outputs['Object'],n.inputs[0]); L(n.outputs[0],bp.inputs['Height']); L(n.outputs[0],mr.inputs[0]); L(mr.outputs[0],b.inputs['Roughness']); L(bp.outputs[0],b.inputs['Normal']); return m
def ball(loc,R,lines,face):
    """iron ball, words painted on the side that points to `face`"""
    m=iron(); nt=m.node_tree; b=nt.nodes['Principled BSDF']; L=nt.links.new; em=bpy.data.objects.new('e',None); bpy.context.collection.objects.link(em); em.location=loc; em.rotation_euler=(Vector(face)).to_track_quat('Z','Y').to_euler(); em.scale=(R,)*3
    def p(c,W,H):
        c.clear(skia.ColorBLACK)
        for s,y,z in lines: ctext(c,s,W/2,H*y,W*z,skia.ColorWHITE)
    ti=nt.nodes.new('ShaderNodeTexImage'); ti.image=cimg(p,1000,1000); ti.extension='CLIP'; tc=nt.nodes.new('ShaderNodeTexCoord'); tc.object=em; mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Location'].default_value=(.5,.5,0); mp.inputs['Scale'].default_value=(.5,.5,.5); L(tc.outputs['Object'],mp.inputs[0]); L(mp.outputs[0],ti.inputs[0]); sx=nt.nodes.new('ShaderNodeSeparateXYZ'); L(tc.outputs['Object'],sx.inputs[0]); g=nt.nodes.new('ShaderNodeMath'); g.operation='GREATER_THAN'; g.inputs[1].default_value=0; L(sx.outputs[2],g.inputs[0]); mu=nt.nodes.new('ShaderNodeMath'); mu.operation='MULTIPLY'; L(g.outputs[0],mu.inputs[0]); L(ti.outputs[0],mu.inputs[1])
    mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[6].default_value=(.055,.055,.062,1); mx.inputs[7].default_value=(.92,.86,.74,1); L(mu.outputs[0],mx.inputs[0]); L(mx.outputs[2],b.inputs['Base Color']); me=nt.nodes.new('ShaderNodeMath'); me.operation='MULTIPLY_ADD'; me.inputs[1].default_value=-.9; me.inputs[2].default_value=.9; L(mu.outputs[0],me.inputs[0]); L(me.outputs[0],b.inputs['Metallic'])
    bpy.ops.mesh.primitive_uv_sphere_add(radius=R,segments=160,ring_count=80,location=loc); o=bpy.context.object; bpy.ops.object.shade_smooth(); o.data.materials.append(m); return m
def torus(loc,q,R,r,m,sc=(1,1,1)):
    bpy.ops.mesh.primitive_torus_add(major_radius=R,minor_radius=r,major_segments=56,minor_segments=20); k=bpy.context.object; k.scale=sc; k.data.materials.append(m); bpy.ops.object.shade_smooth(); k.location=loc; k.rotation_mode='QUATERNION'; k.rotation_quaternion=q; return k
def spline(pts,n=60):
    P_=[Vector(p) for p in pts]; P_=[P_[0]*2-P_[1]]+P_+[P_[-1]*2-P_[-2]]; o=[]
    for i in range(1,len(P_)-2):
        a,b,c,d=P_[i-1:i+3]
        for k in range(n): t=k/n; o.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return o+[P_[-2]]
def chain(pts,n,m,R=.13,r=.042,flat=20,tag=None):
    d=spline(pts); L=[0]; [L.append(L[-1]+(b-a).length) for a,b in zip(d,d[1:])]; out=[]
    for i in range(n):
        s=L[-1]*(i+.5)/n; j=min(range(len(L)),key=lambda k:abs(L[k]-s)); j=min(max(j,1),len(d)-2); t=(d[j+1]-d[j-1]).normalized(); q=t.to_track_quat('X','Z')@Quaternion((1,0,0),math.radians(90*(i%2)+flat)); torus(d[j],q,R,r,m,(1.42,.92,1)); out.append(d[j])
    return out
def rr(w,h,r,n=16): return [(sx*(w/2-r)+r*math.cos(a),sy*(h/2-r)+r*math.sin(a)) for sx,sy,a0 in((1,1,0),(-1,1,90),(-1,-1,180),(1,-1,270)) for a in np.radians(np.linspace(a0,a0+90,n))]
def phone(loc,rot,h=3.7,cuff=None):
    """modern phone: titanium rim, black glass, own wallpaper. local x=width z=height, screen toward -y"""
    w=h*.485; root=bpy.data.objects.new('ph',None); bpy.context.collection.objects.link(root); ti=mat('ti',(.62,.55,.47),.28,1); bk=mat('gl',(.006,.006,.008),.06); ob=[]
    def slab(W,H,r,t,y,m,bv): o=poly(rr(W,H,r),t,m,bv); o.rotation_euler=(math.pi/2,0,0); o.location=(0,y,0); [setattr(f,'use_smooth',False) for f in o.data.polygons]; o.parent=root; return o
    slab(w,h,.30,.20,0,ti,.045); slab(w-.07,h-.07,.27,.03,-.095,bk,.012)
    def sc(c,W,H):
        c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,0),(W*.6,H)],[skia.Color(16,22,52),skia.Color(70,38,96),skia.Color(226,96,70),skia.Color(255,190,110)],[0,.35,.72,1])))
        for i,(x,y,r,cl) in enumerate(((.2,.98,.75,(255,150,80,150)),(.95,.86,.6,(210,60,80,140)),(.4,1.12,.6,(255,214,150,190)))): c.drawCircle(W*x,H*y,W*r,skia.Paint(AntiAlias=True,Color=skia.Color(*cl)))
        f=skia.Font(skia.Typeface.MakeFromFile('/usr/share/fonts/truetype/google-fonts/Poppins-Light.ttf'),W*.27); s='10:42'; c.drawString(s,W/2-f.measureText(s)/2,H*.25,f,skia.Paint(AntiAlias=True,Color=skia.Color(255,255,255,235))); c.drawCircle(W/2,H*.045,W*.032,skia.Paint(AntiAlias=True,Color=skia.ColorBLACK))
    im=cimg(sc,900,int(900*(h-.18)/(w-.18))); m=emboss_mat(im); b=m.node_tree.nodes['Principled BSDF']; b.inputs['Roughness'].default_value=.08; tx=[n for n in m.node_tree.nodes if n.type=='TEX_IMAGE'][0]; m.node_tree.links.new(tx.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=.38
    W,H=w-.18,h-.18; pts=rr(W,H,.22,24); me=bpy.data.meshes.new('s'); me.from_pydata([(x,0,z) for x,z in pts],[],[tuple(range(len(pts)))]); uv=me.uv_layers.new(); uv.data.foreach_set('uv',[v for x,z in pts for v in(x/W+.5,z/H+.5)]); me.materials.append(m); s=put(me,(0,-.1135,0)); s.parent=root
    for z,l in((.75,.5),(.25,.32),(-.12,.32)): o=box(w/2+.012,0,z,.03,.07,l,ti,.012); o.parent=root
    if cuff is not None:
        z=-h/2+cuff; ir=iron(); o=poly(rr(w+.10,.36,.05),.36,ir,.03); o.rotation_euler=(0,0,0); 
        bpy.data.objects.remove(o); o=box(0,0,z,w+.13,.34,.34,ir,.05); o.parent=root
        for sx in(-1,1): o=lathe([(0,0),(.075,0),(.075,.03),(.05,.06),(0,.07)],32); o.materials.append(ir); q=put(o,(sx*w*.36,-.17,z)); q.rotation_euler=(math.pi/2,0,0); q.parent=root
    root.location=loc; root.rotation_euler=[math.radians(v) for v in rot]; bpy.context.view_layer.update(); return root
def mark(n,p): P[n]=p
def end():
    s=bpy.context.scene; bpy.context.view_layer.update(); json.dump({k:(lambda v:(v.x*1080,(1-v.y)*1920))(wv(s,s.camera,Vector(p))) for k,p in P.items()},open(f'/home/claude/studio/projects/metaphor/{A}.json','w')); render(f'/home/claude/studio/projects/metaphor/{A}.png')
def e1():
    stage((.36,.17,.085),(.05,0,2.0),12.2,14); ph=phone((-1.02,.2,2.0),(-6,-9,17),3.7,.32); R=1.02; bl=(1.28,-.75,R); cam=bpy.context.scene.camera.location; ir=ball(bl,R,(('NO',.215,.22),('COST',.50,.37),('EMI',.785,.22)),Vector(cam)-Vector(bl)+Vector((0,0,-2.2)))
    a=ph.matrix_world@Vector((0,-.26,-1.53)); torus(a,Quaternion((0,0,1),math.pi/2)@Quaternion((1,0,0),math.pi/2),.13,.045,ir); torus((bl[0]-R*.80,bl[1]-R*.42,bl[2]-R*.52),Quaternion((0,0,1),.9)@Quaternion((1,0,0),1.2),.15,.05,ir)
    chain([a+Vector((0,-.10,-.10)),(-1.02,-1.0,.10),(-.75,-1.75,.075),(-.10,-2.05,.075),(.42,-1.65,.12),(bl[0]-R*.86,bl[1]-R*.50,bl[2]-R*.58)],16,ir); end()
def e2():
    stage((.62,.50,.34),(0,0,1.75),11.6,17,kp=1050); R=1.62; c=Vector((0,0,R)); ir=iron(); seg=math.radians(60); lay=(('IRON',1.0,.90,ir),('BYAJ',.90,.50,mat('by',(.40,.008,.010),.42)),('GST',.50,.28,mat('gs',(.80,.33,.015),.38)),('FEE',.28,0,mat('fe',(.90,.86,.76),.42)))
    front=-math.pi/2+math.radians(0); th=np.linspace(0,math.pi,90)
    for nm,r1,r0,m in lay:
        r1*=R; r0*=R
        if nm=='IRON':
            ph_=np.linspace(front+seg,front+2*math.pi-seg,160); V=[(r1*math.sin(t)*math.cos(p),r1*math.sin(t)*math.sin(p),r1*math.cos(t)) for t in th for p in ph_]; n=len(ph_); F=[(i*n+j,(i+1)*n+j,(i+1)*n+j+1,i*n+j+1) for i in range(len(th)-1) for j in range(n-1)]; me=bpy.data.meshes.new('o'); me.from_pydata(V,[],F); me.polygons.foreach_set('use_smooth',[True]*len(F)); me.materials.append(m); put(me,c)
        for sg in(1,-1):
            p=front+sg*seg; V=[(r*math.sin(t)*math.cos(p),r*math.sin(t)*math.sin(p),r*math.cos(t)) for t in th for r in(r0,r1)]; F=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(th)-1)]; me=bpy.data.meshes.new('f'); me.from_pydata(V,[],F); me.materials.append(m); o=put(me,c); so=o.modifiers.new('s','SOLIDIFY'); so.thickness=.03; so.offset=0
    for nm,r,z in(('BYAJ',.70,.10),('GST',.39,-.02),('FEE',.15,-.12)):
        for sg,k in((1,'R'),(-1,'L')): p=front+sg*seg; mark(nm+k,c+Vector((r*R*math.cos(p),r*R*math.sin(p),z*R)))
    torus(c+Vector((0,.25,R+.10)),Quaternion((1,0,0),math.pi/2),.24,.075,ir); d=[c+Vector((.05,.3,R+.3)),(.9,.9,2.9),(2.0,1.2,1.4),(3.0,.6,.1),(4.4,-.4,.1)]; chain(d,22,ir,.15,.05); end()
def e3():
    stage((.30,.34,.27),(0,0,0),15.6,58,key=(-6,2,11),kp=1700,Y0=26); ph=phone((-.1,3.55,.16),(-90,0,8),2.9,.28); ir=iron(); R=.78; bl=(.05,-3.62,R); cam=bpy.context.scene.camera.location; ball(bl,R,(('NO',.215,.22),('COST',.50,.37),('EMI',.785,.22)),Vector(cam)-Vector(bl))
    a=ph.matrix_world@Vector((0,-.05,-1.5)); L=chain([a,(-1.0,1.55,.12),(-1.75,.75,.12),(-.9,.05,.12),(.55,.35,.12),(1.7,-.2,.12),(1.45,-1.35,.12),(.1,-1.35,.12),(-1.25,-1.65,.12),(-1.2,-2.7,.12),(-.62,-3.2,.35)],24,ir,.20,.062,8)
    for i in range(12): mark('m%d'%(i+1),L[i*2+1])
    end()
globals()[A]()
