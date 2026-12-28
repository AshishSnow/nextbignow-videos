"""airline video sets. asets.py name H|V [d] -> s/<name>_<H|V>_{F,E,Z,I}.png"""
import sys,os
_q=open('/home/claude/studio/projects/pump/psets.py').read().split('def pump():')[0]; exec(_q)
H='/home/claude/studio/projects/plane/'; O=H+('sd/' if DRR else 's/')+NAME+('_V' if VV else '_H')
_q=open(H+'plane.py').read(); exec(_q[_q.index('BU='):_q.index('def f1():')]+_q[_q.index('def zramp('):_q.index('def f2():')]+_q[_q.index('def seat('):_q.index('def f3():')])
if DRR: _ren=ren; ren=lambda x:(setattr(bpy.context.scene.cycles,'samples',min(7,bpy.context.scene.cycles.samples)),_ren(x))
def sky(y=30,top=(24,22,84),mid=(196,70,96),low=(255,170,84),sun=None,g=1.0,w=130,z=None,sp=1,dr=9):
    """painted dusk sky; horizon at the camera height. sun=(x,z,r) in metres"""
    h=43+dr; z=z or bpy.context.scene.camera.location.z; hz=1-(dr+z)/h; k=26
    def p(c,W,Hh):
        S=[0,max(0,hz-20*sp/h),hz-9*sp/h,hz,1]; c.drawRect(skia.Rect.MakeWH(W,Hh),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,0),(0,Hh)],[skia.Color(*q) for q in(top,top,mid,low,low)],S)))
        if sun:
            x,q=(sun[0]+w/2)*k,(h-dr-sun[1])*k; r=sun[2]*k; c.drawCircle(x,q,r*4.5,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial((x,q),r*4.5,[skia.Color(255,214,140,170),skia.Color(255,190,110,0)]))); c.drawCircle(x,q,r,skia.Paint(AntiAlias=True,Color=skia.Color(255,238,200)))
        r_=np.random.default_rng(3)
        for i in range(44): x=r_.uniform(0,W); y_=(hz-r_.uniform(.03,.5))*Hh; a=r_.uniform(120,460); c.drawOval(skia.Rect.MakeXYWH(x,y_,a,r_.uniform(6,17)),skia.Paint(AntiAlias=True,Color=skia.Color(255,196,160,62),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,8)))
    pic(p,w,h,w*k,h*k,(0,y,h/2-dr),glow=g)
def qm(n,o,w,h,off=0):
    """mark the four corners of a flat panel in o's own space (x across, z up, facing -y)"""
    bpy.context.view_layer.update()
    for k,(a,b) in dict(a=(-.5,.5),b=(.5,.5),c=(.5,-.5),d=(-.5,-.5)).items(): mk(n+k,o.matrix_world@Vector((a*w,off,b*h)))
def sign(x,y,z,w,h,col,legs=True,rz=0,n='b',scr_=(14,10,24)):
    r=root((x,y,0),(0,0,rz)); m=rough('sb'+n,col,tuple(q*.85 for q in col),6,.05,.4,.003); ob=[box(0,0,z,w,.18,h,m,.08)]
    if legs: ob+=[box(q*w*.34,.02,(z-h/2)/2,.13,.13,z-h/2,wood('sgl',(.13,.045,.016),(.26,.105,.04)),.02) for q in(-1,1)]
    k=pic(txt([],scr_),w-.24,h-.24,400,200,(0,-.096,z),glow=1.0); ob.append(k)
    for o in ob: o.parent=r
    bpy.context.view_layer.update(); e=bpy.data.objects.new('e',None); bpy.context.collection.objects.link(e); e.parent=r; e.location=(0,-.10,z); qm(n,e,w-.24,h-.24); return r
yl=lambda:mat('yl',(.85,.52,.03),.6)
def sale():
    s=cam(((-1.5,-15.6,2.5),(-.1,0,2.75),35),((-1.2,-22,3.4),(0,0,3.5),50),hdr='venice_sunset_1k',hs=.32,sun=((8,14,5.0),(0,0,1.5),4.2,(1,.55,.26),1.5),fs=2.4,fd=(-1,-1.5,1.5),rot=90,ev=.42); sky(26,(10,10,62),(150,22,88),(255,104,22),sun=L((16,7.0,1.6),(9.5,10.5,1.7)),g=.95,sp=L(1,1.35)); tarmac(); area((-8,-9,7),(0,0,1.5),6,1000,(1,.80,.62)); area((6,-9,6),(1,0,1.5),5,480,(.42,.50,1)); area((-4,5,7),(0,0,2),5,700,(1,.45,.35))
    terminal(-17,L(-6.5,-5),15); tower(L(-13.0,-7.2),13,1.05); j=jet(L(2.0,.35),L(.6,1.2),L(0,0),L(15,32),L(1.16,.92)); [box(-14+i*2.2,-3.7,.012,1.4,.13,.02,yl(),.002) for i in range(14)]
    sign(L(-5.15,-1.0),L(-2.0,-9.0),L(1.95,1.55),L(2.5,2.35),L(1.35,1.25),(.80,.44,.03),scr_=(240,178,40)); capman(L(-3.25,1.2),L(-2.5,-9.1),14,0,L(1.0,.95)); full(kids(j))
def mini():
    c=rough('mn',(.70,.66,.58),(.76,.72,.64),4,.02,.35,.002); ob=[]; b=lathe([(0,0),(.05,.02),(.10,.10),(.12,.25),(.12,1.0),(.07,1.25),(.02,1.35),(0,1.36)]); b.materials.append(c); o=put(b,(0,-.68,.16)); o.rotation_euler=(math.radians(-90),0,0); ob.append(o)
    w=fpoly([(-.62,.22),(-.62,.12),(0,-.20),(.62,.12),(.62,.22),(.10,.10),(-.10,.10)],.035,c,bv=.008); w.location=(0,0,.15); ob.append(w); t=fpoly([(-.24,.62),(-.24,.55),(0,.42),(.24,.55),(.24,.62)],.03,c,bv=.006); t.location=(0,0,.20); ob.append(t); f=fpoly([(.40,.20),(.66,.20),(.68,.50),(.58,.50)],.03,c,'z',.006); f.rotation_euler=(math.radians(90),0,math.radians(90)); ob.append(f)
    ob+=[cyl(.045,.20,(q*.26,-.06,.10),(90,0,0),c,.01,20) for q in(-1,1)]
    return join(ob)
def join(ob):
    bpy.ops.object.select_all(action='DESELECT')
    for o in ob:
        bpy.context.view_layer.objects.active=o; o.select_set(True)
        for m in list(o.modifiers): bpy.ops.object.modifier_apply(modifier=m.name) if not o.data.users>1 else None
    bpy.context.view_layer.objects.active=ob[0]; bpy.ops.object.join(); o=bpy.context.object; bpy.ops.object.transform_apply(location=True,rotation=True,scale=True); o.hide_render=True; o.location=(0,0,-60); return o.data
def inst(me,x,y,z,i,rz=0,sc=1):
    r=root((x,y,z),(0,0,rz)); r.scale=(sc,)*3; o=put(me,(0,0,0)); o.parent=r; PEG.append((r,i))
def ids(): marks(); ren('F'); data('z','Z'); data('id','I')
def fleet():
    """442 planes, 26 x 17"""
    s=cam(((0,-24,34),(0,5.0,0),27.8),((0,-24,48),(0,5.6,0),36),hdr='royal_esplanade_1k',hs=.30,sun=((-9,-5,10),(0,0,0),3.2,(1,.78,.52),1),ev=.35); area((14,-14,16),(0,0,0),10,3000,(.45,.55,1)); box(0,0,-.25,200,200,.5,rough('gf',(.012,.030,.13),(.018,.045,.18),.8,.2,.9,.05),.001); me=mini(); nx,ny=L((26,17),(17,26)); dx,dy=L((1.52,1.56),(1.36,1.52)); k=0
    for j in range(ny):
        for i in range(nx): k+=1; inst(me,(i-(nx-1)/2)*dx,-(j-(ny-1)/2)*dy,0,k)
    ln=mat('fl_',(.30,.42,.75),.7); [box((i-nx/2)*dx,0,.01,.03,ny*dy,.01,ln,.0) for i in range(nx+1)]; ids()
def deal():
    s=cam(((0,-14.2,3.4),(0,0,2.55),40),((0,-19.5,4.2),(0,0,2.75),58),hdr='royal_esplanade_1k',hs=.30,sun=((-9,-4.4,7.4),(0,1.2,0),9,(1,.70,.40),.5),fs=1.8,fd=(0,-.8,1.4),ev=.68); area((8,-7,6),(0,0,1.5),4,520,(1,.80,.60)); area((-7,-1,5),(0,0,2),4,360,(.30,.50,1))
    room(rough('cw',(.012,.11,.13),(.02,.16,.18),1.6,.35,.95,.04),wood('fl',(.12,.05,.02),(.26,.11,.045),.8,(9,1,1),.32),wx=-8.5,wy=4.2,win=(-5.5,2.8,1.4,8.2),h=24); j=jet(L(0,.3),L(.9,1.6),L(.32,1.75),L(8,22),L(.72,.62)); cyl(L(3.3,2.3),L(.32,1.75),(L(0,.2),L(.9,1.6),L(.16,.875)),(0,0,0),rough('pd',(.42,.24,.10),(.50,.30,.14),5,.1,.5,.004),.06)
    capman(L(-4.6,-1.55),-1.0+L(0,-1.4),18,0,1.12); a=peg(L(4.6,1.55),-1.0+L(0,-1.4),1.12,5,-14); cyl(.21,.10,(L(4.6,1.55),-1.0+L(0,-1.4),1.90),(0,0,0),mat('hat',(.02,.02,.025),.5),.02); cyl(.36,.04,(L(4.6,1.55),-1.0+L(0,-1.4),1.86),(0,0,0),mat('hat',(.02,.02,.025),.5),.01); gd=gold(r=.25); g=np.random.default_rng(2)
    for q,n in((L(3.25,.35),9),(L(2.6,-.35),6)): [cyl(.38,.11,(q+g.uniform(-.03,.03),-1.7+L(0,-1.5)+(.5 if n<9 else 0),.06+i*.115),(0,0,0),gd,.02) for i in range(n)]
    mk('l',(L(-4.6,-1.55),-1,2.6)); mk('r',(L(4.6,1.55),-1,2.6)); mk('j',(0,.9,2.6)); full(kids(j))
def rent():
    s=cam(((.2,-15.4,2.7),(.4,0,2.75),36),((-.2,-21,3.6),(0,0,3.6),49),hdr='venice_sunset_1k',hs=.26,sun=((-9,-8,7),(0,0,1.5),4.0,(1,.66,.40),1.2),fs=2.2,fd=(-2,-2.5,1.6),rot=40,ev=.42); sky(26,(6,8,60),(70,30,150),(255,92,96),sun=L((-13,6.2,1.3),(-7,9.5,1.4)),g=.95,sp=L(1,1.35)); tarmac(); area((7,-8,7),(0,0,1.5),5,620,(.50,.55,1)); area((-4,5,7),(0,0,2),5,600,(1,.40,.55)); terminal(5,17,16); [box(-14+i*2.2,-3.6,.012,1.4,.13,.02,yl(),.002) for i in range(14)]
    j=jet(L(2.4,.45),1.2,0,L(17,32),L(1.10,.90)); st=steel('mt',(.55,.56,.6),.35); X,Y=L(-4.3,-1.35),L(-2.3,-8.6); r=root((X,Y,0),(0,0,-8)); r.scale=(L(1,.80),)*3; rd=rough('mr_',(.50,.02,.014),(.42,.016,.01),8,.05,.35,.003); ob=[cyl(.48,.14,(0,0,.07),(0,0,0),st,.03),cyl(.11,1.7,(0,0,.9),(0,0,0),st,.01),box(0,0,2.55,2.15,.62,1.65,rd,.22),box(0,-.02,3.44,1.5,.5,.22,rd,.10),box(0,-.33,1.93,.5,.05,.08,st,.01)]; k=pic(txt([],(10,12,20)),1.76,1.0,400,220,(0,-.322,2.68),glow=1); ob.append(k)
    for o in ob: o.parent=r
    e=bpy.data.objects.new('e',None); bpy.context.collection.objects.link(e); e.parent=r; e.location=(0,-.33,2.68); qm('m',e,1.76,1.0); gd=gold(r=.25); g=np.random.default_rng(4); [cyl(.34,.10,(X+L(1.75,1.75)+q*.62+g.uniform(-.03,.03),Y-.3+.3*(q%2),.05+i*.105),(0,0,0),gd,.02) for q,n in((0,7),(1,4)) for i in range(n)]; full(kids(j))
def bigcoin(x,y,z,s,ch_,m,col,rz=0):
    r=root((x,y,z),(0,0,rz)); r.scale=(s,)*3; ob=[cyl(1.0,.26,(0,0,0),(90,0,0),m,.05),cyl(.86,.04,(0,-.13,0),(90,0,0),m,.015)]; bpy.ops.mesh.primitive_torus_add(major_radius=.92,minor_radius=.05,location=(0,-.14,0),rotation=(math.radians(90),0,0),major_segments=96); o=bpy.context.object; o.data.materials.append(m); bpy.ops.object.shade_smooth(); ob.append(o)
    if ch_=='₹':
        k=mat('txr',col,.35,.6); z0=.05; ob+=[box(0,-.18,.50+z0,.86,.10,.13,k,.02),box(0,-.18,.22+z0,.86,.10,.13,k,.02)]; q=[(-.43,-.18,.50+z0)]+[(-.08+.32*math.cos(a),-.18,.18+z0+.32*math.sin(a)) for a in np.linspace(math.pi/2,-math.pi/2,24)]+[(-.36,-.18,-.14+z0)]; ob+=[tube([tuple(map(float,p)) for p in q],.065,k),tube([(-.36,-.18,-.14+z0),(.26,-.18,-.66+z0)],.07,k)]
        for o in ob: o.parent=r
        return r
    cu=bpy.data.curves.new('t','FONT'); cu.body=ch_; cu.font=bpy.data.fonts.load(FB); cu.size=1.9; cu.extrude=.06; cu.bevel_depth=.012; cu.align_x='CENTER'; cu.align_y='CENTER'; o=bpy.data.objects.new('t',cu); bpy.context.collection.objects.link(o); bpy.context.view_layer.update(); bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o; bpy.ops.object.convert(target='MESH'); o=bpy.context.object; o.data.materials.append(mat('tx%s'%ch_,col,.35,.6)); o.rotation_euler=(math.radians(90),0,0); o.location=(0,-.19,0); ob.append(o)
    for o in ob: o.parent=r
    return r
def dollar():
    s=cam(((0,-14.0,3.3),(0,0,2.9),40),((0,-19.5,4.4),(0,0,2.9),56),hdr='royal_esplanade_1k',hs=.34,sun=((-9,-4.4,7.8),(0,1.2,0),9,(1,.68,.42),.5),fs=1.8,fd=(0,-.5,2),ev=.68); area((8,-7,6),(0,0,2),4,560,(1,.78,.58)); area((-7,-1,5),(0,0,2),4,360,(.55,.35,1))
    room(rough('cw',(.10,.018,.17),(.15,.030,.24),1.6,.35,.95,.04),wood('fl',(.10,.035,.03),(.21,.08,.06),.8,(9,1,1),.32),wx=-8.5,wy=4.2,win=(-5.5,2.8,1.4,8.2),h=24); pd=rough('pd',(.55,.42,.24),(.62,.48,.30),5,.1,.5,.004); a,b=L(-2.9,-1.6),L(2.9,1.6); cyl(1.35,1.5,(a,.2,.75),(0,0,0),pd,.06); cyl(1.35,.7,(b,.2,.35),(0,0,0),pd,.06)
    d=bigcoin(a,.2,1.5+L(1.35,1.25),L(1.35,1.25),'$',mat('gr_',(.05,.42,.16),.28,.85),(.75,.95,.70),8); bigcoin(b,.2,.7+L(1.35,1.25),L(1.35,1.25),'₹',gold(r=.28),(.42,.16,.02),-8); t=jet(0,L(-2.2,-3.2),0,L(12,18),.30); mk('d',(a,0,4.4)); mk('u',(b,0,3.6)); mk('p',(0,L(-2.2,-3.6),.9)); full(kids(d))
def gate():
    s=cam(((-1.0,-14.6,4.6),(-.5,.2,2.6),34),((-1.2,-20.5,5.2),(-1.15,.2,2.9),43),hdr='venice_sunset_1k',hs=.26,sun=((-9,-7,8.5),(0,0,1.5),6,(1,.70,.42),1.0),fs=2.4,fd=(0,-2.2,1.3),rot=60,ev=.28); sky(26,(4,18,120),(0,104,190),(255,120,40),g=.85,sp=L(1,1.3)); tarmac(); area((8,-8,6),(0,0,1),5,300,(.55,.65,1)); area((-6,5,6),(0,0,2),5,500,(1,.5,.35))
    jet(3.45,1.2,0,0,1.55); m=rough('rm',(.62,.32,.02),(.70,.38,.03),8,.1,.5,.004); st=steel('rs',(.70,.70,.74),.3); z1=1.98; x0=-3.95; zramp(x0,z1,-.55,m,st); L_=4.6; box(x0+L_/2+.05,-.35,z1,.75,1.4,.10,m,.02)
    on=lambda k,t:(x0+(t-.5)*L_*(1 if k==0 else -1),-.55-k*1.15,z1*(.5+.5*t) if k==0 else z1*.5*t); kt=[0,1,2,3,5,0,2,1,3]
    for i,(k,t) in enumerate(((1,.10),(1,.34),(1,.57),(1,.80),(0,.12),(0,.35),(0,.58),(0,.80))): x,y,z=on(k,t); p=pg(x,y,.62,kt[i],(-1)**i*14,8-i); p.location.z=z+.05
    for i in range(3): pg(L(-.65,-2.6)+i*.85,L(-3.0,-4.4)-.12*(i%2),.70,kt[i+3],10*i,9+i)
    mk('d',(-1.7,-.6,2.6)); mk('e',(1.0,-1,.9)); marks(); ren('F'); data('z','Z'); data('id','I'); [setattr(c,'hide_render',True) for r,_ in PEG for c in r.children]; ren('E')
def air():
    s=cam(((0,-16,1.2),(0,0,1.7),36),((0,-23,1.6),(0,0,1.6),47),hdr='venice_sunset_1k',hs=.42,sun=((-8,-9,8),(0,0,1.5),4.0,(1,.72,.46),1.2),fs=2.6,fd=(0,-1,1.5),rot=90,ev=.40); sky(30,(8,24,120),(214,50,110),(255,150,40),sun=L((13,5.4,1.8),(6.5,9,1.8)),g=.95,sp=L(.95,1.3),dr=26); area((-7,-9,7),(0,0,1.5),6,800,(1,.82,.66)); area((5,6,4),(0,0,1.5),5,700,(1,.42,.40)); cl_=mat('cl',(.86,.72,.72),.95); cl_.node_tree.nodes['Principled BSDF'].inputs['Subsurface Weight'].default_value=.6; g=np.random.default_rng(7); mb=bpy.data.metaballs.new('mb'); mb.resolution=mb.render_resolution=.20; mb.threshold=.45; mb.materials.append(cl_); u=bpy.data.objects.new('mb',mb); bpy.context.collection.objects.link(u)
    for c in range(L(30,34)):
        x=g.uniform(-22,22)*L(1,.6); y=g.uniform(-5,24); z=-2.9-g.uniform(0,1.0)-max(0,(4-y))*.18+L(0,-1.6)
        for i in range(16): q=g.normal(0,1.7); e=mb.elements.new(); e.co=(x+q,y+g.normal(0,.7),z+abs(g.normal(0,.65))*math.exp(-q*q/5)); e.radius=g.uniform(.75,1.9)*math.exp(-q*q/14)
    bpy.context.view_layer.update(); bpy.ops.object.select_all(action='DESELECT'); u.select_set(True); bpy.context.view_layer.objects.active=u; bpy.ops.object.convert(target='MESH'); bpy.ops.object.shade_smooth()
    j=jet(L(.1,-.25),.6,.35,L(14,30),L(1.16,.98),False); j.rotation_euler=(math.radians(-7),math.radians(5),math.radians(L(14,30))); full(kids(j))
def cabin():
    s=cam(((0,-13.4,3.3),(0,0,2.85),41),((0,-16.6,3.6),(0,0,2.75),52),hdr='royal_esplanade_1k',hs=.20,sun=((7,9,7.5),(0,-.5,1),0,(1,.7,.4),1),fs=1.7,fd=(0,-.5,1.6),ev=.42); area((0,-8,7),(0,0,1.5),5,620,(1,.82,.66)); area((-7,-3,4),(-1,0,2),3,260,(.35,.45,1)); area((6,-2,4),(1,0,1.5),3,260,(1,.42,.25))
    q=open(H+'plane.py').read(); q=q[q.index("    wl=rough('cb'"):q.index("    for x,t,c in((-1.55")]; q=q.replace("w.scale=(30,.3,12)","w.scale=(30,.3,20)"); 
    import textwrap; q=textwrap.dedent(q); i=q.index('sky(14'); k=q.index(';',i); q=q[:i]+"sky(14,(60,14,110),(235,50,70),(255,150,30),g=1.3,w=50,sp=.5)"+q[k:]
    if VV: q=q.replace('6.75,26,1.5,.9,fr','9.4,26,1.5,.9,fr').replace('1.35,6.26,26','1.35,8.9,26')
    exec(q,globals())
    for x,c in((-1.55,(24,120,66)),(1.55,(170,28,20))):
        n='t%d'%(x>0); m=tuple((q/255)**2.2 for q in c); box(x,-.60,1.0,1.95,.10,.78,rough('tb'+n,m,tuple(q*.9 for q in m),6,.03,.4,.002),.10); pic(txt([],c),1.75,.60,300,100,(x,-.655,1.0),glow=.5); e=bpy.data.objects.new('e',None); bpy.context.collection.objects.link(e); e.location=(x,-.66,1.0); qm(n,e,1.75,.60); mk('h%d'%(x>0),(x,-.4,4.0))
    full()
def seats():
    """180 seats from above"""
    s=cam(((0,-9,25),(-.4,.9,0),32.5),((0,-9,33),(0,3.0,0),29.5),hdr='royal_esplanade_1k',hs=.36,sun=((-9,-5,10),(0,0,0),3.0,(1,.80,.56),1),ev=.35); area((10,-10,12),(0,0,0),8,1500,(.5,.6,1)); box(0,0,-1,200,200,.5,rough('gf',(.020,.018,.12),(.030,.028,.17),.6,.2,.9,.05),.001)
    wh=rough('hu',(.62,.60,.56),(.68,.66,.62),3,.03,.35,.003); fl=rough('fl_',(.05,.045,.10),(.07,.06,.13),5,.1,.8,.005); LN=L(22.4,21.0); WD=L(6.2,7.4)
    def hull(w,l,t,z,m):
        pts=[]; r=w/2
        for i in range(41): a=math.pi*i/40-math.pi/2; pts.append((l/2+r*.9*math.cos(a),r*math.sin(a)))
        for i in range(41): a=math.pi*i/40+math.pi/2; pts.append((-l/2+r*1.5*math.cos(a),r*math.sin(a)))
        o=fpoly(pts,t,m,bv=.10); o.location.z=z
        if VV: o.rotation_euler=(0,0,math.radians(-90))
    hull(WD+.7,LN-2.2,.6,-.20,wh); hull(WD,LN-2.5,.6,-.10,fl); sm=rough('se',(.72,.70,.66),(.78,.76,.72),6,.05,.6,.003); me=join([box(0,0,.14,.50,.52,.16,sm,.06),box(0,.22,.36,.50,.14,.50,sm,.06),box(-.27,.02,.24,.05,.40,.08,sm,.02),box(.27,.02,.24,.05,.40,.08,sm,.02)]); k=0; p=L(.66,.655); u=L(.82,1.0)
    for rw in range(30):
        for c in range(6):
            k+=1; a=(rw-14.5)*p; b=(c-2.5)*u+(.32 if c>2 else -.32); inst(me,*((a,-b) if not VV else (b,-a)),.20,k,L(-90,0) if not VV else 0,1.0)
    ids()
def coins():
    s=cam(((0,-13.5,10.5),(0,1.1,.1),34),((0,-15.5,15.5),(0,1.0,0),37.5),hdr='royal_esplanade_1k',hs=.26,sun=((-9,-5,6.0),(0,0,0),4.2,(1,.68,.36),.7),fs=3.0,fd=(0,-1,0),ev=.0); area((8,-6,9),(0,0,0),5,260,(1,.86,.70)); area((-6,6,7),(0,0,0),5,300,(.4,.8,1)); box(0,0,-.25,80,80,.5,rough('gt',(.004,.060,.034),(.007,.085,.05),1.2,.25,.8,.03),.001)
    gd=gold(r=.24); o=cyl(.44,.20,(0,0,0),(0,0,0),gd,.04,64); me=o.data; pts=[]
    q=bpy.context.object; bpy.context.view_layer.objects.active=q; bpy.ops.object.modifier_apply(modifier='b'); r2=cyl(.30,.03,(0,0,.105),(0,0,0),gd,.01,48); me=join([q,r2]); d=L(1.04,.88); X0=L(-1.3,0)
    for i in range(100): inst(me,X0+(i%10-4.5)*d*L(1.12,1),(4.5-i//10)*d*L(.98,1.05)+L(0,.5),.10,i+1)
    for i in range(8): inst(me,(L(6.0,0)+(i%2)*1.2) if not VV else (i-3.5)*d*1.1,(2.4-(i//2)*1.2) if not VV else -5.6,.10,101+i)
    mk('x',(L(6.6,0),L(0,-6.0),0)); marks(); ren('F'); data('z','Z'); data('id','I'); [setattr(c,'hide_render',True) for r,_ in PEG for c in r.children]; ren('E')
def bag(x,y,rz,c,s=1):
    r=root((x,y,0),(0,0,rz)); r.scale=(s,)*3; m=rough('bg%g'%c[0],c,tuple(q*.8 for q in c),7,.1,.4,.004); dk=mat('bd_',(.02,.02,.024),.5); st=steel('bs_'); ob=[box(0,0,.95,1.15,.55,1.55,m,.14)]+[box(q,-.285,.95,.05,.03,1.3,m,.01) for q in(-.36,-.12,.12,.36)]+[cyl(.09,.08,(a,b,.09),(90,0,0),dk,.01,24) for a in(-.42,.42) for b in(-.15,.15)]+[tube([(-.28,.15,1.7),(-.28,.15,2.25),(.28,.15,2.25),(.28,.15,1.7)],.035,st)]
    for o in ob: o.parent=r
def phone():
    s=cam(((0,-13.6,3.3),(0,0,2.55),40),((0,-18.5,4.0),(0,0,3.75),46),hdr='royal_esplanade_1k',hs=.42,sun=((-9,-6.0,8.0),(0,1.2,0),11,(1,.74,.44),.5),fs=1.8,fd=(0,-.6,2),ev=.55); area((8,-8,6),(0,0,1.5),5,460,(1,.84,.66)); area((-7,-1,5),(0,0,2),4,300,(.4,.6,1))
    room(rough('cw',(.55,.20,.012),(.66,.27,.02),1.7,.3,.95,.03),wood('fl',(.06,.03,.07),(.13,.07,.15),.8,(9,1,1),.34),wx=-8.5,wy=4,win=(-5.5,2.6,1.4,8.2),h=24); dk=rough('pb',(.012,.014,.03),(.02,.022,.045),8,.03,.25,.002); r=root((L(2.7,0),0,0),(L(-6,-5),0,L(-12,0))); w,h=L((2.7,5.0),(3.3,6.0)); ob=[box(0,0,h/2+.02,w,.26,h,dk,.24),box(w/2+.02,0,h*.66,.04,.10,.6,steel('pw_'),.01)]; ob.append(pic(txt([],(14,12,34)),w-.26,h-.34,300,560,(0,-.137,h/2+.02),glow=1))
    for o in ob: o.parent=r
    e=bpy.data.objects.new('e',None); bpy.context.collection.objects.link(e); e.parent=r; e.location=(0,-.14,h/2+.02); qm('s',e,w-.26,h-.34); cyl(L(2.0,2.4),.12,(L(2.7,0),.1,.03),(0,0,0),rough('pd',(.30,.10,.34),(.36,.13,.40),5,.1,.5,.004),.03)
    peg(L(-1.15,-2.05),L(-1.5,-2.8),1.15,2,14); bag(L(-2.9,2.0),L(-1.1,-2.7),L(14,-16),(.02,.24,.34),L(1.0,.9)); full()
def depart():
    s=cam(((0,-14.4,2.9),(0,0,4.35),34),((0,-20,3.9),(0,0,3.5),41),hdr='venice_sunset_1k',hs=.24,sun=((6,12,7),(0,-1,.5),4,(1,.52,.26),1),fs=1.9,fd=(0,-1.6,1.3),rot=90,ev=.5); area((0,-9,8),(0,0,1.5),6,900,(1,.82,.66)); area((-7,-3,5),(-1,0,2),4,360,(.35,.5,1)); area((7,-3,5),(1,0,2),4,360,(1,.40,.45)); sky(16,(30,12,96),(220,44,96),(255,150,50),sun=(-6,5.5,.9),g=1.1,w=80,sp=.75); box(0,-2,-.25,60,20,.5,rough('tf',(.10,.07,.12),(.14,.10,.16),1.2,.05,.22,.004),.001); fr=mat('wf_',(.03,.028,.05),.4); [box(q,4,6,.16,.2,14,fr,.02) for q in np.arange(-15,16,L(3,2.6))]; [box(0,4,q,60,.2,.14,fr,.02) for q in(.1,2.6,5.4,8.4,11.4)]; j=jet(L(2.8,.6),9.5,0,8,1.0)
    r=sign(0,.6,L(4.0,5.0),L(8.2,4.7),L(2.9,3.6),(.035,.035,.06),legs=False,scr_=(10,10,16)); [cyl(.05,9,(q,.7,L(10.2,11.3)),(0,0,0),steel('pr'),.0,16) for q in(L(-3,-1.6),L(3,1.6))]; X=L((-3.4,-1.7,0,1.7,3.4),(-1.9,0,1.9)); [peg(x,-1.9-.35*(i%2)-L(0,1.0),L(1.0,1.02),(1,4,3,2,5)[i],180+(-1)**i*14) for i,x in enumerate(X)]; [bag(x+.86,-2.1-L(0,1.0),(-1)**i*10,c,.62) for i,(x,c) in enumerate(zip(X[:-1],((.45,.03,.02),(.02,.24,.34),(.50,.28,.02),(.16,.03,.30))))]; full()
globals()[NAME]()
