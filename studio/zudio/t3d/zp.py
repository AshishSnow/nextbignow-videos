from b3d import *
import skia,os
OUT='/home/claude/studio/projects/zudio/t3d/s/'; which=sys.argv[1]; T='t' in sys.argv[2:]
AN='/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'
def ortho(w,h,span,sp,elev=0,z=0):
    s=reset(w,h,sp); d=bpy.data.cameras.new('c'); d.type='ORTHO'; d.ortho_scale=span; o=bpy.data.objects.new('c',d); bpy.context.collection.objects.link(o); e=math.radians(elev); o.location=(0,-20*math.cos(e),z+20*math.sin(e)); o.rotation_euler=(math.radians(90)-e,0,0); s.camera=o
    area((-5,-6,7),(0,0,z),2.4,950,(1,.95,.87)); area((6,-6,2),(0,0,z),4,300); area((1,5,7),(0,0,z),3,900,(1,.9,.75)); return s
def sheet(X,Y,Z,keep,m,name='s'):
    H,W=keep.shape; idx=-np.ones((H,W),np.int64); idx[keep]=np.arange(int(keep.sum())); a,b,c,e=idx[:-1,:-1],idx[:-1,1:],idx[1:,1:],idx[1:,:-1]; ok=(a>=0)&(b>=0)&(c>=0)&(e>=0); F=np.stack([a[ok],b[ok],c[ok],e[ok]],1); V=np.stack([X[keep],Y[keep],Z[keep]],1).astype(np.float32)
    me=bpy.data.meshes.new(name); me.vertices.add(len(V)); me.vertices.foreach_set('co',V.ravel()); me.loops.add(F.size); me.loops.foreach_set('vertex_index',F.astype(np.int32).ravel()); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start',np.arange(0,F.size,4,dtype=np.int32)); me.update(calc_edges=True); me.polygons.foreach_set('use_smooth',np.ones(len(F),bool)); me.materials.append(m); return me
def cloth(col):
    m=mat('cl',col,.85); nt=m.node_tree; b=nt.nodes['Principled BSDF']; b.inputs['Sheen Weight'].default_value=.35; tc=nt.nodes.new('ShaderNodeTexCoord'); n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=60; bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.18; bp.inputs['Distance'].default_value=.02; L=nt.links.new; L(tc.outputs['Object'],n.inputs[0]); L(n.outputs[0],bp.inputs['Height']); L(bp.outputs[0],b.inputs['Normal']); return m
def tshirt(col,seed=1,W=1000):
    S=3.6; H=W; px=S/W; yy,xx=np.mgrid[0:H,0:W].astype(np.float32); X=(xx+.5)*px-S/2; Y=S/2-(yy+.5)*px
    def mask(nd):
        sf=skia.Surface(W,H); c=sf.getCanvas(); c.clear(skia.ColorBLACK); c.translate(W/2,H/2); c.scale(1/px,-1/px); p=skia.Path(); p.moveTo(-.42,1.42); p.quadTo(0,1.42-nd*2,.42,1.42); p.lineTo(.98,1.20); p.quadTo(1.16,1.10,1.62,.36); p.lineTo(1.18,.06); p.lineTo(.93,.44); p.quadTo(.96,-.5,1.0,-1.45); p.quadTo(0,-1.56,-1.0,-1.45); p.quadTo(-.96,-.5,-.93,.44); p.lineTo(-1.18,.06); p.lineTo(-1.62,.36); p.quadTo(-1.16,1.10,-.98,1.20); p.close(); c.drawPath(p,skia.Paint(AntiAlias=True,Color=skia.ColorWHITE)); return sf.toarray()[...,0]>127
    f=mask(.24); bk=mask(.07); d=cv2.distanceTransform(f.astype(np.uint8),cv2.DIST_L2,5)*px; h=.30*np.sqrt(np.clip(1-(1-np.clip(d/.55,0,1))**2,0,1)); r=np.random.default_rng(seed)
    h=cv2.GaussianBlur(h,(0,0),W/45)*np.clip(d/.07,0,1)**.5; body=np.clip((1.02-np.abs(X))/.12,0,1); low=np.clip((1.0-Y)/2.3,0,1); w=np.zeros_like(X)
    for k in range(9):                                          # hanging folds: soft ridges that widen to the hem
        x0=r.uniform(-.85,.85); top=r.uniform(-.2,.9); sl=r.uniform(-.10,.10); g=np.clip((top-Y)/1.6,0,1); wd=.045+.06*g; w=w+r.uniform(.05,.10)*g*np.exp(-((X-x0-sl*(top-Y)-.03*np.sin(Y*3+k))/wd)**2)*body
    for q in (-1,1):                                            # pulls from armpit and shoulder
        for k in range(5):
            an=math.radians(r.uniform(12,68)); ox,oy=q*.90,.50; dx,dy=-q*math.cos(an),-math.sin(an); u=(X-ox)*dx+(Y-oy)*dy; v=(X-ox)*-dy+(Y-oy)*dx+.10*u*u; w=w+r.uniform(.03,.065)*np.exp(-(v/(.028+.05*np.clip(u,0,2)))**2)*np.exp(-np.clip(u,0,9)/r.uniform(.35,.7))*np.clip(u/.06,0,1)
        for k in range(3): c0=r.uniform(.15,.6); u=(X-q*(1.0+c0*.5)); v=(Y-(.95-c0*.75))*1.0+u*q*.55; w=w+.035*np.exp(-(v/.035)**2)*np.exp(-(u/.22)**2)
    w=w+(noise(H,W,150,seed)-.5)*.10+(noise(H,W,45,seed+1)-.5)*.022
    w=cv2.GaussianBlur(w.astype(np.float32),(0,0),W/320); h=h+w*np.clip(d/.10,0,1)
    nx=np.abs(X); neck=np.hypot(X/1.0,(Y-1.44)/.62); band=(neck<.50)&f; h=h+np.where(band,.035,0)
    for lev in (-1.36,): h=h-.02*np.exp(-((Y-lev)/.012)**2)
    m=cloth(col); g=[sheet(X,Y,h,f,m,'f'),sheet(X,Y,-h*.5-.02,bk,m,'b')]; return g
def card(w,h,t,paint,mm=None,rough=.45):
    """thick rounded card with a painted front (skia image)"""
    W=900; H=int(W*h/w); sf=skia.Surface(W,H); c=sf.getCanvas(); c.clear(skia.ColorWHITE); paint(c,W,H); a=sf.toarray(colorType=skia.kRGBA_8888_ColorType).astype(np.float32)[::-1]/255; a[...,3]=1; img=bpy.data.images.new('c',W,H); img.pixels.foreach_set(a.ravel()); img.pack(); return img
def emboss_mat(img):
    m=bpy.data.materials.new('im'); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; ti=nt.nodes.new('ShaderNodeTexImage'); ti.image=img; nt.links.new(ti.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.45; return m
def tag(paint,w=1.7,h=2.6,t=.05,y0=-9,y1=9):
    """price tag: clipped top corners, hole; front face textured"""
    W=700; H=int(W*h/w); px=w/W; yy,xx=np.mgrid[0:H,0:W].astype(np.float32); X=(xx+.5)*px-w/2; Y=h/2-(yy+.5)*px; cx=w/2-np.abs(X); top=h/2-Y; keep=(cx+top>.42)&(np.hypot(X,Y-(h/2-.26))>.095)&(Y>y0+.012*np.sin(X*9))&(Y<y1+.012*np.sin(X*9)); d=cv2.distanceTransform(np.pad(keep,1).astype(np.uint8),cv2.DIST_L2,5)[1:-1,1:-1]*px; z=t*np.sqrt(np.clip(1-(1-np.clip(d/.03,0,1))**2,0,1))+.05*(Y/h)**2+.02*np.sin(X*1.5)
    img=card(w,h,t,paint); m=emboss_mat(img); me=sheet(X,Y,z,keep,m,'tag'); uv=me.uv_layers.new(); vi=np.empty(len(me.loops),np.int32); me.loops.foreach_get('vertex_index',vi); V=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',V); V=V.reshape(-1,3); uv.data.foreach_set('uv',np.stack([V[vi,0]/w+.5,V[vi,1]/h+.5],1).astype(np.float32).ravel()); bk=sheet(X,Y,z-t*2.2,keep,mat('p',(.75,.7,.6),.6),'bk'); return [me,bk]
def group(ms,loc,rot,sc=1): return [put(m,loc,rot,sc) for m in ms]
def poly(pts,t,m,bev=.02):
    n=len(pts); me=bpy.data.meshes.new('p'); me.from_pydata([(x,y,-t/2) for x,y in pts]+[(x,y,t/2) for x,y in pts],[],[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]); me.materials.append(m); o=bpy.data.objects.new('p',me); bpy.context.collection.objects.link(o); b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=4; return o
def scissors(ang,loc,rot,sc=1):
    root=bpy.data.objects.new('r',None); bpy.context.collection.objects.link(root); st=mat('st',(.72,.75,.80),.18,1); rd=mat('rd',(.85,.03,.05),.3)
    for s in (-1,1):
        a=bpy.data.objects.new('a',None); bpy.context.collection.objects.link(a); a.parent=root; a.rotation_euler=(0,0,s*math.radians(ang)); a.location=(0,0,s*.035)
        o=poly([(-.02*s,-.25),(.17*s,-.15),(.19*s,.35),(.02*s,2.05),(-.03*s,2.0),(-.06*s,.3)] if s>0 else [(-.02*s,-.25),(-.06*s,.3),(-.03*s,2.0),(.02*s,2.05),(.19*s,.35),(.17*s,-.15)],.06,st,.012); o.parent=a
        o=poly([(-.09,-.1),(.09,-.1),(.07-s*.22,-.95),(-.10-s*.22,-.95)][::-1],.09,rd,.03); o.parent=a
        bpy.ops.mesh.primitive_torus_add(major_radius=.36,minor_radius=.095,major_segments=64,minor_segments=24,location=(-s*.34,-1.28,0)); o=bpy.context.object; o.scale=(.82,1.12,1); o.data.materials.append(rd); bpy.ops.object.shade_smooth(); o.parent=a
    bpy.ops.mesh.primitive_cylinder_add(radius=.085,depth=.2,vertices=48); o=bpy.context.object; o.data.materials.append(mat('gd',(.9,.6,.15),.25,1)); o.parent=root
    root.location=loc; root.rotation_euler=[math.radians(r) for r in rot]; root.scale=(sc,)*3; return root
def lathe(prof,n=96):
    V=[(r*math.cos(2*math.pi*j/n),r*math.sin(2*math.pi*j/n),z) for r,z in prof for j in range(n)]; F=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(prof)-1) for j in range(n)]; me=bpy.data.meshes.new('l'); me.from_pydata(V,[],F); me.polygons.foreach_set('use_smooth',[True]*len(F)); return me
def lipstick(col=(.62,.004,.03)):
    ob=[]; bl=mat('bk',(.012,.012,.018),.16); gd=mat('gd',(.95,.62,.20),.2,1); rd=mat('ls',col,.28); rd.node_tree.nodes['Principled BSDF'].inputs['Subsurface Weight'].default_value=.15
    def L(p,m): me=lathe(p); me.materials.append(m); ob.append(put(me,(0,0,0)))
    L([(0,0),(.42,0),(.44,.03),(.44,1.02),(.42,1.05),(0,1.05)],bl); L([(0,1.05),(.455,1.05),(.455,1.17),(0,1.17)],gd); L([(0,1.17),(.345,1.17),(.355,1.19),(.355,1.93),(.34,1.95),(.30,1.95),(.30,1.85)],gd)
    me=lathe([(0,1.8),(.275,1.8)]+[(.275,1.8+i*.05) for i in range(1,17)]+[(.275*math.cos(a),2.6+.22*math.sin(a)) for a in np.linspace(0,math.pi/2,24)])
    for v in me.vertices:
        if v.co.z>2.1: v.co.z+=(v.co.z-2.1)*(v.co.x*.95+.12)*1.15
    me.materials.append(rd); ob.append(put(me,(0,0,0))); return ob
def box(x,y,z,sx,sy,sz,m,bev=.04):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z)); o=bpy.context.object; o.scale=(sx,sy,sz); bpy.ops.object.transform_apply(scale=True); b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=5; o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o
COL={'white':(.56,.555,.55),'red':(.70,.015,.03),'blue':(.015,.13,.62),'green':(.01,.36,.16),'yel':(.90,.50,.01),'pink':(.85,.10,.32)}
def paint_plain(c,W,H): c.clear(skia.Color(255,236,190))
if which=='tee':
    for k,(n,cl) in enumerate(COL.items()):
        ortho(900,900,3.75,20 if T else 44); group(tshirt(cl,k+1),(0,0,0),(90,0,0)); render(OUT+f'tee_{n}.png')
        if T and k: break
if which=='tag': ortho(620,900,2.85,20 if T else 44); group(tag(paint_plain),(0,0,0),(90,0,0)); render(OUT+'tag.png')
if which=='lip': ortho(420,900,3.25,24 if T else 56,6,1.5); lipstick(); render(OUT+'lip.png')
if which=='sci':
    for i,a in enumerate((20,14,8,2)): ortho(700,1100,4.2,20 if T else 40); scissors(a,(0,0,-.15),(90,0,0)); render(OUT+f'sci{i}.png')
if which=='shop':
    ortho(1100,900,4.7,20 if T else 44,8,1.55); wl=mat('w',(.62,.56,.48),.6); dk=mat('d',(.02,.025,.035),.4); gl=mat('gl',(.10,.16,.20),.08); fl=mat('in',(.95,.78,.50),.5); fl.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=(1,.82,.55,1); fl.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.55
    box(0,.3,1.6,4.2,1.2,3.2,wl,.03); box(0,-.33,2.62,4.0,.14,.72,mat('sg',(.80,.80,.78),.35),.05); box(-1.28,-.30,1.12,1.3,.06,1.9,fl,.01); box(1.28,-.30,1.12,1.3,.06,1.9,fl,.01); box(0,-.30,1.04,.95,.06,2.0,dk,.01); box(-.02,-.36,1.02,.02,.03,1.9,mat('g',(.8,.6,.2),.3,1),.005)
    for x,cs in ((-1.28,('red','white','blue')),(1.28,('yel','green','pink'))):
        for i,cn in enumerate(cs): group(tshirt(COL[cn],i+3,420),(x-.38+i*.38,-.42,1.25),(90,0,0),.27)
        box(x,-.44,1.72,1.15,.03,.03,mat('rod',(.7,.7,.75),.2,1),.01)
        for sx in (-.66,0,.66): pass
    box(0,-.2,.04,4.5,1.9,.10,mat('st',(.35,.33,.32),.8),.02); render(OUT+'shop.png')
if which=='scoot':
    s=ortho(1100,900,4.0,20 if T else 48,7,1.05); bd=mat('b',(.80,.03,.04),.22); bd.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value=.8; bk=mat('k',(.012,.012,.015),.5); ch=mat('c',(.8,.82,.85),.15,1); bx=mat('bx',(.03,.20,.62),.4)
    for x in (-1.12,1.12):
        bpy.ops.mesh.primitive_torus_add(major_radius=.33,minor_radius=.115,major_segments=64,minor_segments=24,location=(x,0,.44),rotation=(math.pi/2,0,0)); o=bpy.context.object; o.data.materials.append(bk); bpy.ops.object.shade_smooth(); bpy.ops.mesh.primitive_cylinder_add(radius=.25,depth=.12,vertices=48,location=(x,0,.44),rotation=(math.pi/2,0,0)); bpy.context.object.data.materials.append(ch)
    o=box(-.72,0,.86,1.35,.56,.62,bd,.24); box(-.62,0,1.24,1.15,.44,.16,bk,.07); box(.25,0,.52,1.15,.46,.12,bd,.05); o=box(.86,0,1.02,.17,.60,1.15,bd,.08); o.rotation_euler=(0,-.24,0); o=box(1.12,0,.80,.60,.24,.10,bd,.05); o.rotation_euler=(0,.25,0)
    o=box(.70,0,1.66,.12,.12,.36,bk,.04); o.rotation_euler=(0,-.24,0); bpy.ops.mesh.primitive_uv_sphere_add(radius=.19,location=(.80,0,1.62)); o=bpy.context.object; o.scale=(1.1,1.2,.9); o.data.materials.append(bd); bpy.ops.object.shade_smooth(); bpy.ops.mesh.primitive_uv_sphere_add(radius=.12,location=(.96,-.02,1.62)); o=bpy.context.object; hl=mat('h',(1,.95,.8),.1); o.data.materials.append(hl)
    bpy.ops.mesh.primitive_cylinder_add(radius=.035,depth=.95,location=(.66,0,1.80),rotation=(math.pi/2,0,0)); bpy.context.object.data.materials.append(bk); box(-.95,0,1.78,.95,.80,.86,bx,.07); box(-.95,0,2.12,.99,.84,.06,mat('tp',(.9,.9,.9),.4),.02); render(OUT+'scoot.png')
if which=='cover':
    Q=not T; s=reset(1920 if Q else 960,1080 if Q else 540,56 if Q else 20)
    def pt(c,W,H):
        c.clear(skia.Color(255,206,20)); p=skia.Paint(AntiAlias=True,Color=skia.Color(14,14,24)); f=skia.Font(skia.Typeface.MakeFromFile(XB),470); c.drawString('₹',W/2-f.measureText('₹')/2,H*.535,f,p); r=np.random.default_rng(3); x=W*.16
        while x<W*.84: w=r.choice([7,12,20]); c.drawRect(skia.Rect.MakeXYWH(float(x),H*.70,float(w),H*.19),p); x+=w+r.choice([9,14])
        st=skia.Paint(AntiAlias=True,Color=skia.Color(200,20,40),Style=skia.Paint.kStroke_Style,StrokeWidth=10); c.drawRoundRect(skia.Rect.MakeXYWH(34,H*.19,W-68,H*.77),24,24,st)
    group(tshirt(COL['white'],7,1500 if Q else 900),(1.35,.6,-.10),(90,0,4),1.30)
    group(tag(pt,y0=-.42),(1.30,-.9,.18),(90,5,0),1.02); group(tag(pt,y1=-.42),(1.12,-1.0,-.12),(90,17,0),1.02); scissors(15,(2.62,-1.15,-.38),(90,-83,0),1.0)
    bpy.ops.mesh.primitive_plane_add(size=60,location=(0,1.6,0),rotation=(math.pi/2,0,0)); bpy.context.object.is_shadow_catcher=True
    cam((0,-10,.0),(.25,0,.0),50); area((-4.5,-6,5),(1,0,0),1.6,900,(1,.95,.88)); area((6,-6,1),(1,0,0),4,170); area((1,-3,6),(1,0,0),2.5,260,(1,.9,.75)); render(OUT+('cover_f.png' if Q else 'cover_t.png'))
def shopbase(shut=False):
    wl=mat('w',(.62,.56,.48),.6); dk=mat('d',(.02,.025,.035),.4)
    box(0,.3,1.6,4.2,1.2,3.2,wl,.03); box(0,-.33,2.62,4.0,.14,.72,mat('sg',(.80,.80,.78),.35),.05); box(0,-.2,.04,4.5,1.9,.10,mat('st',(.35,.33,.32),.8),.02)
if which=='shut':
    ortho(1100,900,4.7,20 if T else 40,8,1.55); shopbase(); m=mat('sh',(.42,.45,.50),.35,.7)
    for i in range(22): box(0,-.36,.16+i*.095,3.95,.06,.088,m,.02)
    box(0,-.42,.13,3.95,.10,.09,mat('hb',(.15,.16,.18),.4,.6),.02); render(OUT+'shut.png')
if which=='tum':
    for n in ('red','blue','yel'):
        s=ortho(420,420,3.9,14); ms=tshirt(COL[n],3,520); root=bpy.data.objects.new('r',None); bpy.context.collection.objects.link(root)
        for me in ms: o=put(me,(0,0,0),(90,0,0)); o.parent=root
        for i in range(0,24,12 if T else 1): u=2*math.pi*i/24; root.rotation_euler=(.38*math.sin(u),.42*math.sin(u+1),.62*math.sin(u+2.2)); render(OUT+'tt_%s%02d.png'%(n,i))
if which=='ltum':
    s=ortho(420,420,3.3,16); obs=lipstick(); root=bpy.data.objects.new('r',None); bpy.context.collection.objects.link(root)
    for o in obs: o.parent=root; o.location=(0,0,-1.6)
    for i in range(0,24,12 if T else 1): u=2*math.pi*i/24; root.rotation_euler=(.25*math.sin(u),u,.3*math.sin(u+1)); render(OUT+'lt%02d.png'%i)
if which=='ltag':
    ortho(1500,420,6.3,20 if T else 48)
    def lp(c,W,H): c.clear(skia.Color(255,206,20))
    group(tag(lp,w=1.5,h=6.0),(0,0,0),(90,-90,0)); render(OUT+'ltag.png')
if which=='case':
    ortho(900,760,3.6,20 if T else 44,12,1.05); b=mat('b',(.02,.30,.46),.35); g=mat('g',(.75,.55,.25),.3,.8); d=mat('d',(.10,.045,.02),.5); box(0,0,.95,2.6,.85,1.75,b,.18)
    for x in (-.75,.75): box(x,0,.95,.20,.90,1.80,d,.06); box(x,-.47,1.25,.26,.05,.18,g,.02)
    for x in (-.32,.32): box(x,0,1.92,.10,.12,.22,d,.03)
    box(0,0,2.05,.74,.13,.11,d,.05)
    for x in (-1.0,1.0): bpy.ops.mesh.primitive_cylinder_add(radius=.11,depth=.6,location=(x,0,.08),rotation=(math.pi/2,0,0)); bpy.context.object.data.materials.append(mat('k',(.02,.02,.02),.5))
    render(OUT+'case.png')
if which=='count':
    ortho(1400,480,5.6,20 if T else 40,14,.55); box(0,0,.5,5.2,1.3,.95,mat('w',(.42,.19,.08),.5),.05); box(0,-.02,1.02,5.4,1.5,.12,mat('t',(.70,.66,.60),.3),.05)
    for x in (-1.7,0,1.7): box(x,-.66,.5,1.5,.06,.70,mat('p',(.55,.27,.12),.5),.04)
    render(OUT+'count.png')
if which=='shelf':
    ortho(1100,1000,4.4,20 if T else 44,8,1.9); w=mat('w',(.40,.42,.46),.45,.3); r=np.random.default_rng(4); cs=[(.75,.05,.04),(.02,.25,.65),(.9,.55,.02),(.03,.42,.16),(.55,.10,.45),(.85,.80,.70),(.9,.25,.03)]
    box(0,.35,1.9,4.0,.08,3.8,w,.02)
    for k in range(4):
        z=.15+k*.95; box(0,0,z,4.0,.75,.08,w,.02); x=-1.9
        while x<1.75:
            q=r.uniform(.24,.46); h=r.uniform(.42,.74); cm=mat('b',cs[r.integers(7)],.4)
            if r.random()<.3: bpy.ops.mesh.primitive_cylinder_add(radius=q*.45,depth=h,vertices=48,location=(x+q/2,-.1,z+.04+h/2)); o=bpy.context.object; o.data.materials.append(cm); b=o.modifiers.new('b','BEVEL'); b.width=.02; bpy.ops.object.shade_smooth()
            else: box(x+q/2,-.1,z+.04+h/2,q*.94,.42,h,cm,.03)
            x+=q+.02
    for x in (-2,2): box(x,0,1.9,.08,.8,3.85,w,.02)
    render(OUT+'shelf.png')
if which=='phone':
    ortho(560,960,2.5,20 if T else 44); o=box(0,0,0,1.12,.12,2.2,mat('b',(.015,.015,.02),.2),.10); box(0,-.062,0,1.03,.01,2.10,mat('s',(.85,.86,.90),.2),.06); render(OUT+'phone.png')
if which=='bag':
    ortho(700,900,3.3,20 if T else 44,10,1.35); bpy.ops.mesh.primitive_cube_add(size=1,location=(0,0,.95)); o=bpy.context.object
    for v in o.data.vertices: f=1.0 if v.co.z>0 else .90; v.co.x*=1.7*f; v.co.y*=(.42 if v.co.z>0 else .72); v.co.z*=1.9
    b=o.modifiers.new('b','BEVEL'); b.width=.02; o.data.materials.append(mat('p',(.80,.78,.74),.6))
    for y in (-.2,.2): bpy.ops.mesh.primitive_torus_add(major_radius=.36,minor_radius=.035,location=(0,y,1.92),rotation=(math.pi/2,0,0)); bpy.context.object.data.materials.append(mat('h',(.05,.05,.06),.6))
    render(OUT+'bag.png')
if which=='carton':
    ortho(620,520,2.3,20 if T else 40,16,.42); box(0,0,.45,1.5,1.1,.9,mat('c',(.42,.23,.10),.75),.03); box(0,-.01,.45,.26,1.12,.92,mat('t',(.62,.45,.25),.35),.02); render(OUT+'carton.png')
