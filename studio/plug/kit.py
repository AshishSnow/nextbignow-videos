import bpy,math,random,sys,os,time,numpy as np,skia
from mathutils import Vector,Quaternion,Euler
FD='/usr/share/fonts/truetype/google-fonts/Poppins-%s.ttf'
def reset(w=1080,h=1920,sp=16):
    bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; s.render.engine='CYCLES'; c=s.cycles; c.device='CPU'; c.samples=sp; c.use_adaptive_sampling=False; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.denoising_prefilter='FAST'; c.max_bounces=4; c.diffuse_bounces=2; c.glossy_bounces=3; c.transmission_bounces=4; c.caustics_reflective=False; c.caustics_refractive=False; c.sample_clamp_indirect=4
    s.render.use_persistent_data=True; s.render.resolution_x=w; s.render.resolution_y=h; s.render.image_settings.file_format='JPEG'; s.render.image_settings.quality=96
    s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Punchy'; s.view_settings.exposure=.5
    wd=bpy.data.worlds.new('w'); s.world=wd; wd.use_nodes=True; b=wd.node_tree.nodes['Background']; b.inputs[0].default_value=(1,.96,.9,1); b.inputs[1].default_value=.28; return s
def mat(n,col,rough=.5,metal=0,emit=0,noise=None,coat=0):
    m=bpy.data.materials.new(n); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*col,1); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal; b.inputs['Coat Weight'].default_value=coat
    if emit: b.inputs['Emission Color'].default_value=(*col,1); b.inputs['Emission Strength'].default_value=emit
    if noise:
        L=nt.links.new; tc=nt.nodes.new('ShaderNodeTexCoord'); n_=nt.nodes.new('ShaderNodeTexNoise'); n_.inputs['Scale'].default_value=noise[0]; n_.inputs['Detail'].default_value=6; bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=noise[1]; bp.inputs['Distance'].default_value=.02; L(tc.outputs['Object'],n_.inputs[0]); L(n_.outputs[0],bp.inputs['Height']); L(bp.outputs[0],b.inputs['Normal'])
    return m
def link(o): bpy.context.collection.objects.link(o); return o
def box(x,y,z,w,d,h,m,bv=.04,seg=5,parent=None):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z)); o=bpy.context.object; o.scale=(w,d,h); bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); o.data.materials.append(m)
    if bv: q=o.modifiers.new('b','BEVEL'); q.width=bv; q.segments=seg; bpy.ops.object.shade_smooth(); o.modifiers.new('w','WEIGHTED_NORMAL')
    if parent: o.parent=parent
    return o
def cyl(r,h,loc,m,rot=(0,0,0),bv=.02,parent=None,v=64):
    bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=h,vertices=v,location=loc,rotation=[math.radians(a) for a in rot]); o=bpy.context.object; o.data.materials.append(m)
    if bv: q=o.modifiers.new('b','BEVEL'); q.width=bv; q.segments=4; q.limit_method='ANGLE'
    bpy.ops.object.shade_smooth(); o.modifiers.new('w','WEIGHTED_NORMAL')
    if parent: o.parent=parent
    return o
def empty(loc=(0,0,0)): e=bpy.data.objects.new('e',None); link(e); e.location=loc; return e
def tube(n,m,r,pts=60):
    c=bpy.data.curves.new('t','CURVE'); c.dimensions='3D'; s=c.splines.new('POLY'); s.points.add(pts-1); s.use_smooth=True; c.bevel_depth=r; c.bevel_resolution=6; c.use_fill_caps=True; c.materials.append(m); return link(bpy.data.objects.new(n,c))
def setpts(o,P):
    for p,q in zip(o.data.splines[0].points,P): p.co=(*q,1)
def bez(P,n=60):
    """Catmull-Rom through P, n even samples"""
    P=[Vector(p) for p in P]; Q=[P[0]*2-P[1]]+P+[P[-1]*2-P[-2]]; d=[]
    for i in range(1,len(Q)-2):
        a,b,c,e=Q[i-1:i+3]
        for k in range(30): t=k/30; d.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-e)*t*t+(3*b-a-3*c+e)*t**3))
    d.append(P[-1]); L=[0]; [L.append(L[-1]+(q-p).length) for p,q in zip(d,d[1:])]; o=[]; j=0
    for i in range(n):
        s=L[-1]*i/(n-1)
        while j<len(d)-2 and L[j+1]<s: j+=1
        o.append(d[j].lerp(d[j+1],min(1,max(0,(s-L[j])/max(1e-6,L[j+1]-L[j])))))
    return o
def light(loc,to,size,pw,col=(1,1,1),spot=None):
    if spot: l=bpy.data.lights.new('s','SPOT'); l.spot_size=math.radians(spot); l.spot_blend=1; l.shadow_soft_size=size
    else: l=bpy.data.lights.new('a','AREA'); l.size=size
    l.energy=pw; l.color=col; o=link(bpy.data.objects.new('l',l)); o.location=loc; o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
def camera(loc,to,lens=60):
    d=bpy.data.cameras.new('c'); d.sensor_fit='HORIZONTAL'; o=link(bpy.data.objects.new('c',d)); bpy.context.scene.camera=o; aim(o,loc,to,lens); return o
def aim(o,loc,to,lens=None,roll=0):
    o.location=loc; o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); o.rotation_euler.rotate_axis('Z',math.radians(roll))
    if lens: o.data.lens=lens
def paper(col,sc=20,st=.10): return mat('bg',col,.94,noise=(sc,st))
def cyc(col,Y0=6,x=60):
    """seamless studio sweep"""
    m=paper(col); p=[(-30,0),(Y0-5,0)]+[(Y0-5+5*math.sin(a),5-5*math.cos(a)) for a in np.linspace(0,math.pi/2,40)]+[(Y0,50)]
    V=[(X,y,z) for y,z in p for X in(-x,x)]; F=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(p)-1)]; me=bpy.data.meshes.new('c'); me.from_pydata(V,[],F); me.polygons.foreach_set('use_smooth',[True]*len(F)); me.materials.append(m); return link(bpy.data.objects.new('c',me))
def cimg(paint,W=800,H=800):
    sf=skia.Surface(W,H); c=sf.getCanvas(); paint(c,W,H); a=sf.toarray(colorType=skia.kRGBA_8888_ColorType).astype(np.float32)[::-1]/255; i=bpy.data.images.new('i',W,H); i.pixels.foreach_set(a.ravel()); i.pack(); return i
def txt(c,s,x,y,sz,col=(0,0,0),f='Bold',mw=9e9,al='c'):
    F=skia.Font(skia.Typeface.MakeFromFile(FD%f),sz); w=F.measureText(s); F.setSize(min(sz,sz*mw/w)); w=F.measureText(s); c.drawString(s,x-(w/2 if al=='c' else w if al=='r' else 0),y+F.getSize()*.36,F,skia.Paint(AntiAlias=True,Color=skia.Color(*col)))
def card(img,w,h,rough=.6,emit=0,parent=None):
    """flat picture plane, local x=width z=height, facing -y"""
    m=mat('im',(1,1,1),rough); nt=m.node_tree; ti=nt.nodes.new('ShaderNodeTexImage'); ti.image=img; b=nt.nodes['Principled BSDF']; nt.links.new(ti.outputs[0],b.inputs['Base Color'])
    if emit: nt.links.new(ti.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=emit
    me=bpy.data.meshes.new('p'); me.from_pydata([(-w/2,0,-h/2),(w/2,0,-h/2),(w/2,0,h/2),(-w/2,0,h/2)],[],[(0,1,2,3)]); uv=me.uv_layers.new(); uv.data.foreach_set('uv',[0,0,1,0,1,1,0,1]); me.materials.append(m); o=link(bpy.data.objects.new('p',me)); o.parent=parent; return o
cl=lambda x:min(1,max(0,x)); eo=lambda x:1-(1-cl(x))**3; eio=lambda x:cl(x)**2*(3-2*cl(x)); lerp=lambda a,b,u:a+(b-a)*u
def back(u,s=1.9): u=cl(u)-1; return 1+(s+1)*u**3+s*u*u
def key(t,ks,e=eio):
    if t<=ks[0][0]: return ks[0][1]
    for (a,v),(b,w) in zip(ks,ks[1:]):
        if t<=b: return v+(w-v)*e((t-a)/(b-a))
    return ks[-1][1]
def shot(f):
    t=time.time(); bpy.context.scene.render.filepath=f; so=os.dup(1); dn=os.open(os.devnull,1); os.dup2(dn,1); bpy.ops.render.render(write_still=True); os.dup2(so,1); os.close(so); os.close(dn); print(os.path.basename(f),round(time.time()-t,1),flush=True)
# ---------- hero props
def outlet(loc=(0,0,0),dark=False):
    """US duplex wall outlet, faces -y, centre at loc. Returns root and the two socket centres."""
    e=empty(loc); w=mat('pl',(.90,.87,.80),.32,coat=.25); w2=mat('pl2',(.82,.79,.72),.36); bk=mat('sl',(.012,.011,.01),.7); st=mat('sc',(.62,.6,.56),.28,1)
    box(0,-.05,0,2.5,.16,3.9,w,.075,8,e)
    for z in(.92,-.92):
        o=cyl(.80,.14,(0,-.15,z),w2,(90,0,0),.03,e,96); o.scale=(1,.86,1)
        for x,h in((-.27,.40),(.27,.50)): box(x,-.215,z+.12,.085,.04,h,bk,.008,2,e)
        o=cyl(.12,.04,(0,-.215,z-.34),bk,(90,0,0),0,e,32)
    cyl(.115,.05,(0,-.14,0),st,(90,0,0),.012,e,32); box(0,-.168,0,.17,.012,.03,bk,0,1,e); return e
def plug(scale=1,col=(.035,.036,.04)):
    """grounded plug: prongs point to +y, cord leaves at -y end then drops. origin = plug face"""
    e=empty(); b=mat('rb',col,.42,noise=(40,.05)); br=mat('br',(.86,.62,.28),.20,1)
    o=cyl(.70,.62,(0,-.31,0),b,(90,0,0),.09,e,96); o.scale=(1,.88,1)
    o=cyl(.50,.55,(0,-.80,0),b,(90,0,0),.12,e,96)
    for k in range(4): cyl(.42-.045*k,.10,(0,-1.13-.15*k,0),b,(90,0,0),.03,e,64)
    cyl(.17,.75,(0,-1.35,0),b,(90,0,0),.02,e,48)
    for x,h in((-.27,.34),(.27,.34)): box(x,.27,.12,.06,.56,h,br,.02,3,e)
    cyl(.095,.62,(0,.30,-.34),br,(90,0,0),.04,e,32); e.scale=(scale,)*3; return e
