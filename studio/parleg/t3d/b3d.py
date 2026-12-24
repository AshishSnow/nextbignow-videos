"""Shared 3D kit for covers: photoreal biscuit, coin, studio light. Run with /home/claude/bl/bin/python"""
import bpy,sys,math,numpy as np,cv2
from mathutils import Vector
XB='/home/claude/studio/projects/parleg/t3d/xb.ttf'
rng=np.random.default_rng(5)
def noise(h,w,s,seed=0):
    r=np.random.default_rng(seed); a=r.random((max(2,int(h/s)+2),max(2,int(w/s)+2)),dtype=np.float32); return cv2.resize(a,(w,h),interpolation=cv2.INTER_CUBIC)
def reset(w=1920,h=1080,sp=48):
    bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; s.render.engine='CYCLES'; c=s.cycles; c.device='CPU'; c.samples=sp; c.use_denoising=True; c.max_bounces=6
    s.render.resolution_x=w; s.render.resolution_y=h; s.render.film_transparent=True; s.render.image_settings.file_format='PNG'; s.render.image_settings.color_mode='RGBA'
    s.view_settings.view_transform='Standard'; s.view_settings.look='None'
    wd=bpy.data.worlds.new('w'); s.world=wd; wd.use_nodes=True; wd.node_tree.nodes['Background'].inputs[0].default_value=(1,.97,.92,1); wd.node_tree.nodes['Background'].inputs[1].default_value=.45
    return s
def area(loc,to,size,pw,col=(1,1,1)):
    l=bpy.data.lights.new('a','AREA'); l.size=size; l.energy=pw; l.color=col; o=bpy.data.objects.new('a',l); bpy.context.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
def cam(loc,to,lens=60,shift=(0,0)):
    d=bpy.data.cameras.new('c'); d.lens=lens; d.shift_x,d.shift_y=shift; o=bpy.data.objects.new('c',d); bpy.context.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); bpy.context.scene.camera=o; return o
def text_mask(W,H,txt,size,cy=.5):
    import skia
    s=skia.Surface(W,H); c=s.getCanvas(); c.clear(skia.ColorBLACK); f=skia.Font(skia.Typeface.MakeFromFile(XB),size); f.setScaleX(.92); w=f.measureText(txt); c.drawString(txt,(W-w)/2,H*cy+size*.36,f,skia.Paint(AntiAlias=True,Color=skia.ColorWHITE)); return s.toarray()[:,:,0].astype(np.float32)/255
def crumbmat():
    m=bpy.data.materials.new('crumb'); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; b.inputs['Roughness'].default_value=.8; tc=nt.nodes.new('ShaderNodeTexCoord'); n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=16; n.inputs['Detail'].default_value=6; r=nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.34; r.color_ramp.elements[1].position=.62; r.color_ramp.elements[0].color=(.46,.19,.045,1); r.color_ramp.elements[1].color=(.88,.55,.21,1); bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.9; bp.inputs['Distance'].default_value=.05
    L=nt.links.new; L(tc.outputs['Object'],n.inputs['Vector']); L(n.outputs[0],r.inputs[0]); L(r.outputs[0],b.inputs['Base Color']); L(n.outputs[0],bp.inputs['Height']); L(bp.outputs[0],b.inputs['Normal']); return m
def biscuit(name='b',txt='PARLE-G',brk=None,res=900,seed=0,L=3.0,Wd=1.9,T=.17):
    """brk: function(x01,y01)->signed distance (units) kept side positive"""
    W=res; H=int(res*Wd/L); yy,xx=np.mgrid[0:H,0:W].astype(np.float32); px=L/W
    X=(xx+.5)*px-L/2; Y=(yy+.5)*px-Wd/2
    # scalloped edge
    m=.075; ax=np.abs(X); ay=np.abs(Y); rc=.12; qx=ax-(L/2-m-rc); qy=ay-(Wd/2-m-rc)
    sd=np.hypot(np.maximum(qx,0),np.maximum(qy,0))+np.minimum(np.maximum(qx,qy),0)-rc
    on_x=(Wd/2-ay)<(L/2-ax); per=.190; sc=np.where(on_x,np.cos(X*2*math.pi/per),np.cos(Y*2*math.pi/per))*.030
    d=-(sd-sc*1.0)
    wob=(noise(H,W,60,seed+1)-.5)*.03; d=d+wob
    h=T*np.sqrt(np.clip(1-(1-np.clip(d/.11,0,1))**2,0,1))
    # relief
    rel=np.zeros((H,W),np.float32); fr=-sd
    rel+=.050*np.exp(-((fr-.17)/.026)**2)              # raised frame
    for i in range(-8,9):                              # little ridges between frame and edge
        pass
    t=text_mask(W,H,txt,int(W*.172))[::-1].copy(); t=cv2.GaussianBlur(t,(0,0),W/420); rel+=.085*t
    for dx,dy in [(-1.05,-.55),(-.35,-.55),(.35,-.55),(1.05,-.55),(-1.05,.55),(-.35,.55),(.35,.55),(1.05,.55)]:
        r=np.hypot(X-dx,Y-dy); rel-=.085*np.exp(-(r/.036)**4); rel+=.012*np.exp(-((r-.062)/.02)**2)
    band=np.exp(-((np.abs(Y)-.55)/.02)**2)*0
    n=(noise(H,W,26,seed+2)-.5)*.018+(noise(H,W,8,seed+3)-.5)*.010+(noise(H,W,3,seed+4)-.5)*.007
    pits=(noise(H,W,5,seed+7)>.965).astype(np.float32); pits=cv2.GaussianBlur(pits,(0,0),1.3)
    top=h+(rel+n*(1-.6*t)-.022*pits*(1-t))*np.clip(d/.1,0,1); bot=-h*.55
    keep=d>0; crumb=np.zeros((H,W),np.float32)
    if brk is not None:
        bd=brk(X,Y)+(noise(H,W,46,seed+11)-.5)*.22+(noise(H,W,34,seed+12)-.5)*.10
        keep&=bd>0; nc,lab,st,_=cv2.connectedComponentsWithStats(keep.astype(np.uint8),connectivity=4); keep=lab==(1+int(np.argmax(st[1:,4]))); k=np.clip(bd/.05,0,1); rough=(noise(H,W,6,seed+14)-.5)*.05*(1-np.clip(bd/.14,0,1))
        top=top*(.35+.65*np.sqrt(k))+rough; bot=bot*(.2+.8*k); crumb=1-np.clip(bd/.10,0,1)
    # colour (linear-ish painted in sRGB)
    toast=np.clip(1-d/.30,0,1)**1.6; q=noise(H,W,90,seed+20); q2=noise(H,W,12,seed+21)
    A=np.array([232,160,74],np.float32); B=np.array([176,96,34],np.float32); C=np.array([250,206,132],np.float32)
    f=np.clip(.62*toast+.30*(q-.45)+.22*(q2-.5)+.10,0,1)[...,None]; col=A*(1-f)+B*f
    hi=np.clip(rel*13,0,1)[...,None]*.42; col=col*(1-hi)+np.array([204,122,48],np.float32)*hi
    tt=t[...,None]*.62; col=col*(1-tt)+np.array([150,70,20],np.float32)*tt
    lo=np.clip(-rel*14,0,1)[...,None]; col=col*(1-lo*.55); col*=1-.22*pits[...,None]
    cr=crumb[...,None]*.85; col=col*(1-cr)+C*(1-.25*(noise(H,W,6,seed+30)[...,None]))*cr
    col=np.clip(col,0,255).astype(np.uint8)
    img=bpy.data.images.new(name+'_c',W,H); fl=np.ones((H,W,4),np.float32); fl[...,:3]=col/255.; img.pixels.foreach_set(fl.ravel()); img.pack()
    # mesh: top+bottom sheets
    idx=-np.ones((H,W),np.int64); idx[keep]=np.arange(keep.sum()); n1=int(keep.sum())
    P1=np.stack([X[keep],Y[keep],top[keep]],1); P2=np.stack([X[keep],Y[keep],bot[keep]],1)
    a,b,c,e=idx[:-1,:-1],idx[:-1,1:],idx[1:,1:],idx[1:,:-1]; ok=(a>=0)&(b>=0)&(c>=0)&(e>=0); F=np.stack([a[ok],b[ok],c[ok],e[ok]],1)
    F2=F[:,::-1]+n1
    # side walls: boundary edges
    ed=np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,3]],F[:,[3,0]]]); key=np.sort(ed,1); u,inv,ct=np.unique(key[:,0]*(2*n1)+key[:,1],return_inverse=True,return_counts=True); be=ed[ct[inv]==1]
    # crumbly broken wall: several rings, each pushed in/out by noise
    n=2*n1; LV=9; bv=np.unique(be); mp=-np.ones(n1,np.int64); mp[bv]=np.arange(len(bv)); is_br=(crumb[keep][bv]>.55) if brk is not None else np.zeros(len(bv),bool)
    cen=np.array([P1[:,0].mean(),P1[:,1].mean()]); gx=np.gradient(cv2.GaussianBlur(keep.astype(np.float32),(0,0),16)); nr=-np.stack([gx[1][keep][bv],gx[0][keep][bv]],1); nr/=np.linalg.norm(nr,axis=1,keepdims=True)+1e-6
    rings=[]; nz=np.random.default_rng(seed+50); vol=nz.random((40,40,40)).astype(np.float32)
    import scipy.ndimage as nd
    for l in range(1,LV):
        t=l/LV; q=P1[bv]*(1-t)+P2[bv]*t; co=((q*np.array([1,1,1]))*22)%39; dn=(nd.map_coordinates(vol,co.T,order=1,mode='wrap')-.5)*.06+(nd.map_coordinates(vol,((q*55)%39).T,order=1,mode='wrap')-.5)*.02+.035*math.sin(math.pi*t); q=q.copy(); q[:,:2]+=nr*(dn*is_br)[:,None]; rings.append(q)
    V=np.concatenate([P1,P2]+rings); m=len(bv)
    def lv(v,l): return v if l==0 else (v+n1 if l==LV else n+(l-1)*m+mp[v])
    W3=[np.stack([lv(be[:,1],l),lv(be[:,0],l),lv(be[:,0],l+1),lv(be[:,1],l+1)],1) for l in range(LV)]; F3=np.concatenate(W3); wb=np.tile(is_br[mp[be[:,0]]],LV)
    FF=np.concatenate([F,F2,F3]); me=bpy.data.meshes.new(name); me.vertices.add(len(V)); me.vertices.foreach_set('co',V.astype(np.float32).ravel()); me.loops.add(FF.size); me.loops.foreach_set('vertex_index',FF.astype(np.int32).ravel()); me.polygons.add(len(FF)); me.polygons.foreach_set('loop_start',np.arange(0,FF.size,4,dtype=np.int32)); me.update(calc_edges=True)
    mi=np.zeros(len(FF),np.int32); mi[len(F)+len(F2):]=wb
    uv=me.uv_layers.new(); vi=FF.ravel(); UV=np.stack([V[vi,0]/L+.5,V[vi,1]/Wd+.5],1).astype(np.float32); uv.data.foreach_set('uv',UV.ravel()); me.polygons.foreach_set('use_smooth',np.ones(len(FF),bool)); 
    mt=bpy.data.materials.new(name); mt.use_nodes=True; nt=mt.node_tree; bs=nt.nodes['Principled BSDF']; ti=nt.nodes.new('ShaderNodeTexImage'); ti.image=img; nt.links.new(ti.outputs[0],bs.inputs['Base Color']); bs.inputs['Roughness'].default_value=.55; bs.inputs['Specular IOR Level'].default_value=.35
    bs.inputs['Subsurface Weight'].default_value=.12; bs.inputs['Subsurface Radius'].default_value=(.10,.05,.02); bs.inputs['Subsurface Scale'].default_value=.4
    me.materials.append(mt); me.materials.append(crumbmat()); me.polygons.foreach_set('material_index',mi); me.update(); me.validate(); return me
def put(me,loc,rot=(0,0,0),sc=1):
    o=bpy.data.objects.new(me.name,me); bpy.context.collection.objects.link(o); o.location=loc; o.rotation_euler=[math.radians(r) for r in rot]; o.scale=(sc,)*3; return o
def mat(name,col,rough=.4,metal=0,emit=0):
    m=bpy.data.materials.new(name); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*col,1); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal; return m
def floor(z=0,catch=True):
    bpy.ops.mesh.primitive_plane_add(size=80,location=(0,0,z)); o=bpy.context.object; o.is_shadow_catcher=catch; return o
def crumbs(n,cx,cy,sx,sy,z=0,seed=1,sm=(.02,.09),m=None):
    r=np.random.default_rng(seed); m=m or mat('cr',(.78,.42,.13),.7)
    for i in range(n):
        s=r.uniform(*sm)**1; bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=s,location=(cx+r.normal()*sx,cy+r.normal()*sy,z+s*.6)); o=bpy.context.object
        for v in o.data.vertices: v.co*=r.uniform(.65,1.25)
        o.data.materials.append(m)
def render(path): bpy.context.scene.render.filepath=path; bpy.ops.render.render(write_still=True)

def coin(r=1.5,t=.16,txt='₹5',res=900):
    """gold 5-rupee style disc, own plain design: rim, beads, big numeral"""
    import skia
    W=res; yy,xx=np.mgrid[0:W,0:W].astype(np.float32); px=2*r/W; X=(xx+.5)*px-r; Y=(yy+.5)*px-r; R=np.hypot(X,Y); th=np.arctan2(Y,X)
    sf=skia.Surface(W,W); c=sf.getCanvas(); c.clear(skia.ColorBLACK); f=skia.Font(skia.Typeface.MakeFromFile(XB),W*.42); w=f.measureText(txt); c.drawString(txt,(W-w)/2,W*.5+W*.42*.355,f,skia.Paint(AntiAlias=True,Color=skia.ColorWHITE)); m=sf.toarray()[::-1,:,0].astype(np.float32)/255; m=cv2.GaussianBlur(m,(0,0),W/260)
    d=r-R; h=t*np.sqrt(np.clip(1-(1-np.clip(d/.05,0,1))**2,0,1)); h-=.055*(1/(1+np.exp(-(d-.15)/.008))); h+=.075*m
    b=np.cos(th*72); h+=.028*np.exp(-((d-.24)/.028)**2)*np.clip(b,0,1); h+=(noise(W,W,160,3)-.5)*.003
    keep=d>.002; idx=-np.ones((W,W),np.int64); n=int(keep.sum()); idx[keep]=np.arange(n)
    a,bb,cc,e=idx[:-1,:-1],idx[:-1,1:],idx[1:,1:],idx[1:,:-1]; ok=(a>=0)&(bb>=0)&(cc>=0)&(e>=0); F=np.stack([a[ok],bb[ok],cc[ok],e[ok]],1)
    V=np.concatenate([np.stack([X[keep],Y[keep],h[keep]],1),np.stack([X[keep],Y[keep],-h[keep]],1)]); FF=np.concatenate([F,F[:,::-1]+n]); me=bpy.data.meshes.new('coin'); me.from_pydata(V.tolist(),[],FF.tolist()); me.polygons.foreach_set('use_smooth',np.ones(len(FF),bool)); me.materials.append(mat('gold',(.95,.58,.12),.26,1)); me.materials.append(mat('dk',(.16,.045,.01),.35,.6)); mv=m[keep]; fm=(mv[F].mean(1)>.45); me.polygons.foreach_set('material_index',np.concatenate([fm,np.zeros(len(F),bool)]).astype(np.int32)); return me
