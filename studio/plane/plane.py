"""airline sets. plane.py <f1|f2|f3> [d]"""
exec(open('/home/claude/studio/projects/pump/pump.py').read().split("if __name__=='__main__'")[0]); H='/home/claude/studio/projects/plane/'
BU=(.012,.045,.30); WH=(.66,.64,.60)
def sky(y=30,top=(24,22,84),mid=(196,70,96),low=(255,170,84),sun=None,g=1.0,w=110,h=32,drop=7):
    def p(c,W,Hh):
        c.drawRect(skia.Rect.MakeWH(W,Hh),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,0),(0,Hh)],[skia.Color(*top),skia.Color(*mid),skia.Color(*low),skia.Color(*low)],[.10,.46,.74,1])))
        if sun:
            x,q,r=sun; c.drawCircle(x*W,q*Hh,r*4,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial((x*W,q*Hh),r*4,[skia.Color(255,220,150,190),skia.Color(255,190,110,0)]))); c.drawCircle(x*W,q*Hh,r,skia.Paint(AntiAlias=True,Color=skia.Color(255,238,200)))
        r_=np.random.default_rng(3)
        for i in range(26):
            x=r_.uniform(0,W); y_=r_.uniform(.34,.74)*Hh; a=r_.uniform(120,420); c.drawOval(skia.Rect.MakeXYWH(x,y_,a,r_.uniform(5,15)),skia.Paint(AntiAlias=True,Color=skia.Color(255,190,150,60),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,7)))
    pic(p,w,h,2600,int(2600*h/w),(0,y,h/2-drop),glow=g)
def fpoly(pts,t,m,ax='z',bv=.03):
    """flat plate from an outline, thickness t"""
    n=len(pts); f=(lambda p,q:(p[0],p[1],q)) if ax=='z' else (lambda p,q:(p[0],q,p[1])); V=[f(p,-t/2) for p in pts]+[f(p,t/2) for p in pts]; F=[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]
    me=bpy.data.meshes.new('fp'); me.from_pydata(V,[],F); me.materials.append(m); o=put(me,(0,0,0)); import bmesh; b=bmesh.new(); b.from_mesh(me); bmesh.ops.recalc_face_normals(b,faces=b.faces); b.to_mesh(me); q=o.modifiers.new('b','BEVEL'); q.width=bv; q.segments=3; q.limit_method='ANGLE'; return o
def jet(x,y,z,rz,sc=1,gear=True,col=BU):
    """toy airliner, nose at -x. 9 long, fuselage radius .62, axis height 1.55"""
    r=root((x,y,z),(0,0,rz)); r.scale=(sc,)*3; wh=rough('jw',WH,tuple(q*1.08 for q in WH),6,.03,.22,.002); bl=rough('jb',col,tuple(q*.8 for q in col),6,.03,.25,.002); dk=mat('jd',(.010,.012,.018),.08); st=steel('js',(.62,.63,.66),.25); rb=mat('jr',(.015,.015,.017),.7); ob=[]
    X=np.linspace(0,1,90); R=.62
    def pr(t): 
        a=9*t
        if a<1.25: return R*math.sqrt(max(0,1-((1.25-a)/1.25)**2.1)),0
        if a>6.4: k=(a-6.4)/2.6; return R*(1-k**1.55*.88),.40*k**1.5
        return R,0
    n=56; V=[];F=[];mi=[]
    for t in X:
        w,dz=pr(t); w=max(w,.004)
        for j in range(n): a=2*math.pi*j/n; V.append((-4.5+9*t,w*math.cos(a),1.55+dz+w*math.sin(a)))
    for i in range(len(X)-1):
        for j in range(n): F.append((i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j)); a=2*math.pi*(j+.5)/n; xx=-4.5+9*(X[i]+X[i+1])/2; mi.append(1 if (math.sin(a)<-.42 or X[i]>.80 or (-3.50<xx<-3.10 and math.sin(a)<.72)) else 0)
    F+=[tuple(range(n)),tuple(range((len(X)-1)*n,len(X)*n))[::-1]]; mi+=[0,1]; me=bpy.data.meshes.new('fu'); me.from_pydata(V,[],F); me.materials.append(wh); me.materials.append(bl); me.polygons.foreach_set('material_index',mi); me.polygons.foreach_set('use_smooth',[True]*len(F)); me.update(); ob.append(put(me,(0,0,0)))
    for s in(-1,1):
        for i in range(17):
            q=-2.95+i*.32
            if abs(q-.0)<.02: continue
            o=box(0,0,0,.15,.05,.21,dk,.05); o.location=(q,s*.598,1.73); o.rotation_euler=(s*math.radians(17),0,0); ob.append(o)
        o=box(0,0,0,.13,.05,.17,dk,.05); o.location=(-3.30,s*.585,1.77); o.rotation_euler=(s*math.radians(20),0,0); ob.append(o)
        for k in range(2): o=box(0,0,0,.20,.23,.20,dk,.04); o.location=(-4.02+k*.02,s*(.15+k*.21),1.86-k*.03); o.rotation_euler=(0,math.radians(-38),s*math.radians(12+k*26)); ob.append(o)
        w=fpoly([(-1.35,s*.4),(1.05,s*.4),(1.15,s*1.5),(2.15,s*4.6),(1.65,s*4.65),(-.25,s*1.5)],.12,wh); w.location=(0,0,1.22); w.rotation_euler=(s*math.radians(5),0,0); ob.append(w)
        t=fpoly([(1.62,0),(2.18,0),(2.62,.62),(2.36,.62)],.07,bl,'y',.02); t.location=(0,s*4.62,1.62); ob.append(t)
        h=fpoly([(3.35,s*.1),(4.15,s*.1),(4.55,s*1.75),(4.15,s*1.75)],.08,wh); h.location=(0,0,2.02); ob.append(h)
        g=lathe([(.30,0),(.40,.03),(.45,.20),(.45,.75),(.36,1.25),(.22,1.45),(.20,1.40),(.30,1.2),(.36,.75),(.36,.22),(.30,.12)]); g.materials.append(bl); o=put(g,(-1.35,s*1.72,.86)); o.rotation_euler=(0,math.radians(90),0); ob.append(o)
        ob+=[cyl(.37,.04,(-1.02,s*1.72,.86),(0,90,0),dk,.005),cyl(.10,.16,(-1.08,s*1.72,.86),(0,90,0),st,.05),box(-.55,s*1.72,1.20,1.0,.09,.30,wh,.03)]
        bpy.ops.mesh.primitive_torus_add(major_radius=.405,minor_radius=.055,location=(-1.35,s*1.72,.86),rotation=(0,math.radians(90),0),major_segments=72,minor_segments=20); o=bpy.context.object; o.data.materials.append(st); bpy.ops.object.shade_smooth(); ob.append(o)
        if gear: ob+=[cyl(.07,.7,(.75,s*.72,.65),(0,0,0),st,.01,24)]+[cyl(.30,.16,(.75+d,s*.74,.30),(90,0,0),rb,.05) for d in(-.0,)]+[cyl(.14,.18,(.75,s*.74,.30),(90,0,0),st,.02)]
    f=fpoly([(2.65,1.95),(3.25,2.28),(4.05,3.95),(4.75,3.95),(4.45,2.0)],.10,bl,'y'); ob.append(f)
    if gear: ob+=[cyl(.06,.7,(-3.2,0,.62),(0,0,0),st,.01,24)]+[cyl(.22,.10,(-3.2,q,.22),(90,0,0),rb,.03) for q in(-.10,.10)]
    for o in ob: o.parent=r
    return r
def tarmac():
    m,nt,b,L=nodes('tar',(.05,.05,.06),.5); a=nz(nt,L,.35,6); r=ramp(nt,L,a.outputs[0],(.12,)*3,(.55,)*3,.40,.62); L(r.outputs[0],b.inputs['Roughness']); g=nz(nt,L,30,8); c=ramp(nt,L,g.outputs[0],(.030,.028,.040),(.075,.068,.085)); L(c.outputs[0],b.inputs['Base Color']); bump(nt,L,b,g.outputs[0],.3,.02); box(0,0,-.25,120,70,.5,m,.001)
def tower(x,y,sc=1):
    r=root((x,y,0),(0,0,0)); r.scale=(sc,)*3; a=rough('tw',(.30,.22,.24),(.36,.27,.28),4,.1); ob=[]; l=lathe([(0,0),(.55,0),(.38,4.4),(0,4.4)]); l.materials.append(a); ob.append(put(l,(0,0,0))); l=lathe([(0,4.4),(.7,4.4),(1.05,5.3),(0,5.3)]); l.materials.append(em('tg',(1,.62,.25),2.2)); ob.append(put(l,(0,0,0))); ob+=[cyl(1.15,.16,(0,0,5.38),(0,0,0),a,.04),cyl(.03,1.2,(0,0,6.0),(0,0,0),a,.0,12)]
    for o in ob: o.parent=r
def terminal(x0,x1,y):
    a=rough('tm',(.16,.10,.16),(.20,.13,.19),4,.1); w=em('tl',(1,.58,.24),2.6); box((x0+x1)/2,y,1.3,x1-x0,2,2.6,a,.05); box((x0+x1)/2,y-.2,2.75,x1-x0+.8,2.8,.22,a,.08); n=int((x1-x0)/.8)
    for i in range(n): box(x0+.4+i*(x1-x0)/n,y-1.02,1.35,.62,.04,1.5,w,.0)
def f1():
    s=setup((-1.5,-15.6,2.5),(-.1,0,2.75),35,'venice_sunset_1k',.32,((8,14,5.0),(0,0,1.5),4.2,(1,.55,.26),1.5),fs=2.4,fd=(-1,-1.5,1.5),rot=90,vol=.0,ev=.42); sky(26,(10,10,62),(150,22,88),(255,104,22),sun=(.70,.60,40),g=.95); tarmac(); area((-8,-9,7),(0,0,1.5),6,1000,(1,.80,.62)); area((6,-9,6),(1,0,1.5),5,480,(.42,.50,1)); area((-4,5,7),(0,0,2),5,700,(1,.45,.35))
    terminal(-17,-6.5,15); tower(-13.0,13,1.05); jet(1.75,.6,0,15,1.16); ln=mat('yl',(.85,.52,.03),.6); [box(-14+i*2.2,-3.7,.012,1.4,.13,.02,ln,.002) for i in range(14)]
    # for-sale board
    wd=wood('sg',(.13,.045,.016),(.26,.105,.04)); X=-5.7; [box(X+q,-2.0,1.0,.12,.12,2.0,wd,.02) for q in(-.85,.85)]; b=rough('sb',(.80,.44,.03),(.86,.50,.05),6,.05,.4,.003); box(X,-2.0,1.95,2.5,.16,1.35,b,.06); pic(txt([('BECHNA',190,235,(60,14,10)),('HAI',190,425,(60,14,10))],(240,178,40)),2.3,1.15,1000,500,(X,-2.092,1.95)); capman(-3.75,-2.5,14,0,1.0); mk('m',(0,0,3)); out('f1')
def zramp(x0,z1,y,m,st):
    """switchback ramp up to a door height z1"""
    L_=4.6; a=math.atan((z1/2)/L_)
    for k in(0,1):
        o=box(0,0,0,L_/math.cos(a),1.0,.10,m,.02); o.location=(x0,y-k*1.15,z1*(.75-.5*k)); o.rotation_euler=(0,(-a if k==0 else a),0)
        for s in(-1,1):
            for h in(.35,.62): e=(-1 if k==0 else 1); tube([(x0-L_/2,y-k*1.15+s*.48,z1*(.75-.5*k)+e*-(-1)*0+h+(-z1/4 if k==0 else z1/4)*1),(x0+L_/2,y-k*1.15+s*.48,z1*(.75-.5*k)+h+(z1/4 if k==0 else -z1/4))],.028,st)
    box(x0-L_/2-.55,y-.575,z1/2-.0,1.1,2.15,.10,m,.02); [cyl(.05,z1/2,(x0-L_/2-.9,y-.575+q,z1/4),(0,0,0),st,.01,24) for q in(-.95,.95)]; [cyl(.05,z1*f,(x0+q,y,z1*f/2),(0,0,0),st,.01,24) for q,f in((2.2,.96),(0,.72))]
def f2():
    s=setup((-1.0,-14.6,4.6),(-.5,.2,2.7),34,'venice_sunset_1k',.26,((-9,-7,8.5),(0,0,1.5),6,(1,.70,.42),1.0),fs=2.4,fd=(0,-2.2,1.3),rot=60,ev=.28); sky(26,(4,18,120),(0,104,190),(255,120,40),g=.85); tarmac(); area((8,-8,6),(0,0,1),5,300,(.55,.65,1)); area((-6,5,6),(0,0,2),5,500,(1,.5,.35))
    jet(3.45,1.2,0,0,1.55); m=rough('rm',(.62,.32,.02),(.70,.38,.03),8,.1,.5,.004); st=steel('rs',(.70,.70,.74),.3); z1=1.98; x0=-3.95; zramp(x0,z1,-.55,m,st); L_=4.6
    box(x0+L_/2+.05,-.35,z1,.75,1.4,.10,m,.02)
    def on(k,t): return (x0+(t-.5)*L_*(1 if k==0 else -1),-.55-k*1.15,z1*(.5+.5*t) if k==0 else z1*.5*t)
    kt=[0,1,2,3,5,0,2,1,3]
    for i,(k,t) in enumerate(((1,.10),(1,.34),(1,.57),(1,.80),(0,.12),(0,.35),(0,.58),(0,.80))): x,y,z=on(k,t); p=peg(x,y,.62,kt[i],(-1)**i*14); p.location.z=z+.05
    for i in range(3): peg(-.65+i*.85,-3.0-.12*(i%2),.70,kt[i+3],10*i)
    mk('d',(-1.7,-.6,2.6)); out('f2')
def seat(x,y,col,sc=1):
    r=root((x,y,0),(0,0,0)); r.scale=(sc,)*3; c=cloth('sc%g'%col[0],col,60); dk=mat('sd',(.03,.03,.036),.4); st=steel('ss'); w=rough('sw_',WH,WH,5,.02,.4,.002)
    ob=[box(0,0,.78,1.10,1.05,.30,c,.13),box(0,.50,1.72,1.10,.28,1.75,c,.13),box(0,.44,2.52,.82,.26,.46,w,.11)]+[box(q,-.02,1.12,.14,.95,.12,dk,.05) for q in(-.62,.62)]+[box(q,0,.36,.09,.7,.72,st,.02) for q in(-.4,.4)]
    for o in ob: o.parent=r
    return r
def f3():
    s=setup((0,-13.4,3.3),(0,0,2.85),41,'royal_esplanade_1k',.20,((7,9,7.5),(0,-.5,1),0,(1,.7,.4),1),fs=1.7,fd=(0,-.5,1.6),ev=.42); area((0,-8,7),(0,0,1.5),5,620,(1,.82,.66)); area((-7,-3,4),(-1,0,2),3,260,(.35,.45,1)); area((6,-2,4),(1,0,1.5),3,260,(1,.42,.25))
    wl=rough('cb',(.035,.05,.20),(.05,.07,.27),3,.04,.6,.004); fr=rough('cf',(.62,.52,.38),(.68,.58,.44),4,.03,.4,.003); box(0,0,-.05,30,30,.1,cloth('cp',(.05,.012,.07),40),.001)
    # wall with window holes
    bpy.ops.mesh.primitive_cube_add(size=1,location=(0,2.4,3)); w=bpy.context.object; w.scale=(30,.3,12); bpy.ops.object.transform_apply(scale=True); w.data.materials.append(wl)
    xs=[-6.9,-3.45,0,3.45,6.9]
    for x in xs:
        bpy.ops.mesh.primitive_cube_add(size=1,location=(x,2.4,3.25)); c=bpy.context.object; c.scale=(1.15,2,1.65); bpy.ops.object.transform_apply(scale=True); q=c.modifiers.new('b','BEVEL'); q.width=.45; q.segments=10; q.affect='EDGES'; c.hide_render=True; b=w.modifiers.new('o','BOOLEAN'); b.object=c; b.operation='DIFFERENCE'
        pts=[]; 
        for i in range(65):
            a=2*math.pi*i/64; e=.42; pts.append((x+.62*np.sign(math.cos(a))*abs(math.cos(a))**e,2.24,3.25+.88*np.sign(math.sin(a))*abs(math.sin(a))**e))
        tube([tuple(map(float,p)) for p in pts],.09,fr)
    sky(14,(60,14,110),(235,50,70),(255,150,30),g=1.3,w=50,h=13,drop=2.5); box(0,2.0,6.75,26,1.5,.9,fr,.25); box(0,1.35,6.26,26,.08,.05,em('ce',(1,.62,.34),7),.0)
    C=(.62,.20,.012)
    for i,x in enumerate((-5.4,-1.55,1.55,5.4)): seat(x if abs(x)>2 else x,.35,C,1.22)
    for x,k in((-1.55,3),(1.55,0)): p=peg(x,.18,1.12,k,0); p.location.z=1.12
    for x,k in((-5.4,5),(5.4,2)): p=peg(x,.18,1.12,k,0); p.location.z=1.12
    for x,t,c in((-1.55,'₹3,200',(24,120,66)),(1.55,'₹6,800',(170,28,20))): mk('t%d'%(x>0),(x,-.75,.95)); box(x,-.60,1.0,1.75,.10,.72,rough('tb%d'%(x>0),tuple((q/255)**2.2 for q in c),tuple((q/255)**2.2*.9 for q in c),6,.03,.4,.002),.10); pic(txt([(t,180,190,(255,244,220))],c),1.5,.52,740,256,(x,-.655,1.0),glow=.5)
    out('f3')
if __name__=='__main__': globals()[W0]()
