"""petrol pump sets. pump.py <p1|p2|p3> [d]"""
exec(open('/home/claude/studio/projects/pump/base.py').read())
FB='/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'
def em(n,c,s):
    m=mat(n,c,.5); b=m.node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value=(*c,1); b.inputs['Emission Strength'].default_value=s; return m
def glass(n,c=(1,1,1),ior=1.12,ro=.02):
    m=mat(n,c,ro); b=m.node_tree.nodes['Principled BSDF']; b.inputs['Transmission Weight'].default_value=1; b.inputs['IOR'].default_value=ior; return m
def pic(p,w,h,W_,H_,loc,rot=(0,0,0),glow=0,par=None):
    im=cimg(p,W_,H_); m=emboss_mat(im); b=m.node_tree.nodes['Principled BSDF']; b.inputs['Roughness'].default_value=.35
    if glow:
        t=[n for n in m.node_tree.nodes if n.type=='TEX_IMAGE'][0]; m.node_tree.links.new(t.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=glow
    g=bpy.data.meshes.new('pc'); g.from_pydata([(-w/2,0,-h/2),(w/2,0,-h/2),(w/2,0,h/2),(-w/2,0,h/2)],[],[(0,1,2,3)]); u=g.uv_layers.new(); u.data.foreach_set('uv',[0,0,1,0,1,1,0,1]); g.materials.append(m); o=put(g,loc); o.rotation_euler=[math.radians(a) for a in rot]
    if par: o.parent=par
    return o
def txt(lines,bg,al='c'):
    def p(c,W,Hh):
        c.clear(skia.Color(*bg))
        for s,sz,y,col in lines: f=skia.Font(skia.Typeface.MakeFromFile(FB),sz); c.drawString(s,W/2-f.measureText(s)/2 if al=='c' else 40,y,f,skia.Paint(AntiAlias=True,Color=skia.Color(*col)))
    return p
def wet():
    """wet asphalt: rough grain, smooth puddles"""
    m,nt,b,L=nodes('wet',(.02,.022,.028),.5); a=nz(nt,L,.45,5); r=ramp(nt,L,a.outputs[0],(.02,.02,.02),(.42,.42,.42),.44,.60); L(r.outputs[0],b.inputs['Roughness']); g=nz(nt,L,38,8); c=ramp(nt,L,g.outputs[0],(.010,.011,.015),(.045,.048,.058)); L(c.outputs[0],b.inputs['Base Color']); q=bump(nt,L,b,g.outputs[0],.35,.02); L(r.outputs[0],q.inputs['Strength']); return m
def dispenser(x,y,rz,col,sc=1,rs='500.00',lt='4.90'):
    r=root((x,y,0),(0,0,rz)); r.scale=(sc,)*3; bd=rough('dp%g'%col[0],col,tuple(q*.8 for q in col),10,.06,.35,.003); wh=rough('dw',(.62,.58,.50),(.70,.66,.58),10,.06,.4,.003); dk=mat('dk2',(.012,.012,.014),.4); st=steel('ds2')
    ob=[box(0,0,.12,1.25,.95,.24,dk,.04),box(0,0,1.15,1.12,.80,1.9,bd,.09),box(0,-.02,2.38,1.16,.84,.92,wh,.09),box(0,-.42,2.40,.98,.05,.70,dk,.03),box(0,0,2.98,1.26,.92,.20,bd,.06)]
    def scr(c,W,Hh):
        c.clear(skia.Color(4,14,16)); f=skia.Font(skia.Typeface.MakeFromFile(FB),120)
        for s,k,yy in((rs,'₹',165),(lt,'L',345)): c.drawString(s,W-40-f.measureText(s),yy,f,skia.Paint(AntiAlias=True,Color=skia.Color(255,196,70))); g=skia.Font(skia.Typeface.MakeFromFile(FB),70); rs and c.drawString(k,34,yy-6,g,skia.Paint(AntiAlias=True,Color=skia.Color(180,230,230)))
    ob.append(pic(scr,.88,.60,600,410,(0,-.455,2.40),glow=2.2))
    ob+=[box(.70,-.05,1.55,.20,.34,.62,dk,.05),tube([(.72,-.12,1.80),(.80,-.42,1.62),(.80,-.52,1.40)],.055,st),box(.74,-.20,1.78,.13,.26,.36,rough('nz',(.42,.02,.012),(.34,.016,.01),12,.05,.4,.003),.05),tube([(.74,-.10,1.95),(.98,-.25,1.25),(.95,-.35,.50),(.72,-.30,.32),(.62,-.10,.75),(.58,0,1.05)],.05,dk)]
    for o in ob: o.parent=r
    return r
def car(x,y,rz,col,sc=1):
    r=root((x,y,0),(0,0,rz)); r.scale=(sc,)*3; bd=rough('cb%g%g'%(col[0],col[2]),col,tuple(q*.8 for q in col),6,.05,.22,.002); b=bd.node_tree.nodes['Principled BSDF']; b.inputs['Coat Weight'].default_value=.8; gl=mat('cg',(.012,.02,.03),.05); dk=mat('ck',(.012,.012,.014),.6); st=steel('cs2'); cr=wood('cw',(.42,.20,.075),(.62,.36,.16))
    from math import pi
    def body(pts,w,m,bev):
        n=len(pts); V=[(p[0],-w/2,p[1]) for p in pts]+[(p[0],w/2,p[1]) for p in pts]; F=[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)]; me=bpy.data.meshes.new('b'); me.from_pydata(V,[],F); me.materials.append(m); o=put(me,(0,0,0)); q=o.modifiers.new('b','BEVEL'); q.width=bev; q.segments=6; q.limit_method='ANGLE'; bpy.context.view_layer.objects.active=o; o.select_set(True); bpy.ops.object.shade_auto_smooth(); o.parent=r; return o
    body([(-1.75,.35),(1.75,.35),(1.82,.62),(1.70,.88),(.85,.98),(-1.65,1.0),(-1.82,.80)],1.50,bd,.12); body([(-1.35,.95),(.88,.95),(.35,1.55),(-.95,1.58)],1.28,gl,.10); body([(-1.02,1.50),(.42,1.50),(.32,1.62),(-.92,1.64)],1.24,bd,.05)
    for px in(-1.08,1.10):
        for s in(-1,1): ob=[cyl(.36,.24,(px,s*.70,.36),(90,0,0),dk,.05),cyl(.20,.26,(px,s*.70,.36),(90,0,0),cr,.02)]; [setattr(o,'parent',r) for o in ob]
    for s in(-1,1): a=cyl(.13,.06,(1.78,s*.48,.70),(0,90,0),em('hl_',(1,.80,.45),9),.02); a.parent=r; a=box(-1.80,s*.50,.76,.05,.26,.14,em('tl_',(1,.02,.01),6),.02); a.parent=r
    return r
def capman(x,y,rz,kit=0,sc=1):
    r=peg(x,y,sc,kit,rz); cp=mat('cap',(.55,.02,.012),.6); l=lathe([(.275,0),(.29,.01),(.285,.13),(.21,.25),(0,.29)]); l.materials.append(cp); o=put(l,(0,0,1.50)); o.parent=r; b=poly(rr(.36,.32,.15),.03,cp,.01); b.location=(0,-.36,1.51); b.parent=r; return r
def canopy(x0,x1,y0,y1,z,col,neon,label):
    m=rough('cn',col,tuple(q*.8 for q in col),5,.05,.4,.003); w=rough('cu',(.62,.60,.55),(.70,.68,.62),4,.05,.6,.003); X,Y=(x0+x1)/2,(y0+y1)/2; box(X,Y,z+.30,x1-x0,y1-y0,.60,m,.08); box(X,Y,z-.02,x1-x0-.2,y1-y0-.2,.06,w,.01)
    for k in(-.32,.32): box(X+k*(x1-x0),Y,z-.07,1.9,.8,.05,em('pn',(1,.90,.72),13),.02)
    n=em('ne',neon,16); box(X,y0-.04,z+.03,x1-x0,.06,.07,n,.02); box(X,y0-.04,z+.57,x1-x0,.06,.07,n,.02); box(x1+.03,Y,z+.03,.06,y1-y0,.07,n,.02); box(x0-.03,Y,z+.03,.06,y1-y0,.07,n,.02)
    if label:
        def p(c,W,Hh): c.clear(skia.Color(*[int(255*min(1,(q**(1/2.2)))) for q in col])); f=skia.Font(skia.Typeface.MakeFromFile(FB),Hh*.86); c.drawString(label,W/2-f.measureText(label)/2,Hh*.81,f,skia.Paint(AntiAlias=True,Color=skia.Color(255,244,220)))
        pic(p,x1-x0-.1,.46,int((x1-x0)*450),207,(X,y0-.012,z+.30),glow=.9)
def city(seed,y=9.6,x0=-24,x1=24,zb=0):
    g=np.random.default_rng(seed); E=[em('w%d'%i,c,p) for i,(c,p) in enumerate((((1,.50,.12),1.7),((1,.28,.05),1.4),((.15,.42,1),1.4),((1,.62,.25),1.6)))]; tw=[mat('tw%d'%i,c,.9) for i,c in enumerate(((.010,.016,.045),(.016,.012,.040),(.008,.022,.050)))]; x=x0
    while x<x1:
        w=g.uniform(1.8,3.6); h=g.uniform(3.2,9.5); d=g.uniform(0,2.5); box(x+w/2,y+1.2+d,zb+h/2,w,1.6,h,tw[int(g.integers(3))],.02); nx=int(w/.42)
        for i in range(nx):
            for k in range(int(h/.55)):
                if g.random()<.40: box(x+.25+i*(w-.4)/max(1,nx-1),y+.38+d,zb+.5+k*.55,.17,.04,.26,E[int(g.integers(4))],.0)
        x+=w+g.uniform(.05,.5)
def night(hs=.10,ev=.9,**k): return hs,ev
def p1():
    s=setup((.9,-14.2,2.2),(.45,0,3.25),33,'venice_sunset_1k',.055,None,fs=1.6,fd=(-.4,-1.2,1.4),rot=0,vol=.0025,ev=.75); area((-9,2,6),(0,0,1),5,900,(.16,.34,1)); area((10,3,5),(1,0,1),4,800,(1,.12,.42)); area((2,-11,5),(0,-1,1.2),4,520,(1,.72,.45)); area((0,0,4.3),(0,-1,0),4,420,(1,.86,.66))
    box(0,0,-.25,90,60,.5,wet(),.001); box(0,14,5,80,.4,14,mat('nb',(.006,.010,.026),.9),.001); city(5)
    canopy(-5.0,5.6,-1.6,4.4,4.55,(.42,.018,.012),(1,.36,.06),'PETROL PUMP'); st=steel('pl',(.55,.56,.6),.35)
    for x in(-3.4,4.0): cyl(.20,4.6,(x,1.4,2.3),(0,0,0),st,.02)
    cb=rough('kb',(.30,.28,.24),(.40,.38,.33),5,.3,.8); box(-1.0,.4,.09,4.3,1.6,.18,cb,.05); dispenser(-1.9,.25,4,(.42,.018,.012)); dispenser(.05,.25,-4,(.012,.09,.30),rs='100.00',lt='0.98')
    car(3.35,-1.35,196,(.62,.30,.015),1.12); capman(-.85,-1.55,14,3,1.05); mk('m',(-.8,-1.5,1.6)); mk('d',(-1.9,-.3,2.4)); out('p1')
def p2():
    """Rs 500 of petrol as a glass column. the pump's share is the thin red layer"""
    s=setup((0,-13.8,3.1),(0,0,2.75),42,'royal_esplanade_1k',.20,((-9,-4.4,7.4),(0,1.2,0),7,(1,.66,.36),.5),fs=1.6,fd=(0,-.6,2.4),vol=.008,ev=.85); area((7,-6,6),(1,0,2),3.5,560,(1,.80,.58)); area((-8,1.5,4),(0,0,2),4,420,(.18,.40,1)); area((3,3.0,5.5),(1.6,0,2),2.5,500,(1,.62,.20))
    room(rough('cw',(.010,.05,.085),(.018,.085,.13),1.6,.35,.95,.04),wood('fl',(.06,.024,.010),(.15,.062,.026),.8,(1,9,1),.30),wx=-7.5,wy=3.8,win=(-5.0,2.8,1.4,8.2),h=22)
    X=2.2; ba=steel('bs',(.75,.52,.22),.28); cyl(1.42,.26,(X,0,.13),(0,0,0),ba,.05); cyl(1.42,.18,(X,0,5.30),(0,0,0),ba,.05)
    g=lathe([(1.24,.26),(1.24,5.22),(1.16,5.22),(1.16,.30)]); g.materials.append(glass('gl')); put(g,(X,0,0))
    h=4.75; cut=.32+h*.038
    red=mat('rd',(.85,.008,.004),.08); b=red.node_tree.nodes['Principled BSDF']; b.inputs['Transmission Weight'].default_value=.55; b.inputs['IOR'].default_value=1.2; b.inputs['Emission Color'].default_value=(1,.01,.0,1); b.inputs['Emission Strength'].default_value=.55
    oil=mat('ol',(1.0,.36,.008),.04); b=oil.node_tree.nodes['Principled BSDF']; b.inputs['Transmission Weight'].default_value=.75; b.inputs['IOR'].default_value=1.25; b.inputs['Emission Color'].default_value=(1,.22,.0,1); b.inputs['Emission Strength'].default_value=.16
    a=lathe([(0,.31),(1.14,.31),(1.14,cut),(0,cut)]); a.materials.append(red); put(a,(X,0,0)); a=lathe([(0,cut+.012),(1.14,cut+.012),(1.14,.31+h),(0,.31+h)]); a.materials.append(oil); put(a,(X,0,0))
    rng=np.random.default_rng(2); bm=glass('bb',(1,.9,.6),1.05)
    for i in range(46): q=rng.uniform(0,6.28); rr_=1.05*math.sqrt(rng.uniform(.3,1)); bpy.ops.mesh.primitive_uv_sphere_add(radius=rng.uniform(.018,.055),segments=16,ring_count=10,location=(X+rr_*math.cos(q),rr_*math.sin(q),rng.uniform(.8,4.8))); o=bpy.context.object; bpy.ops.object.shade_smooth(); o.data.materials.append(bm)
    dispenser(5.6,1.0,-22,(.42,.018,.012),1.35); capman(-.55,-.9,20,0,1.05); 
    def co(c,W,Hh): c.clear(skia.Color(214,150,42)); f=skia.Font(skia.Typeface.MakeFromFile(FB),330); c.drawString('₹',W/2-f.measureText('₹')/2,Hh*.74,f,skia.Paint(AntiAlias=True,Color=skia.Color(120,70,10)))
    gd=gold(r=.25)
    for i,(x,y,z,rx) in enumerate(((-2.0,-1.7,.06,0),(-1.86,-1.62,.18,0),(-2.05,-1.72,.30,0),(-1.25,-2.3,.06,0))): cyl(.42,.12,(x,y,z),(0,0,0),gd,.02)
    mk('share',(X-1.14,-.3,.31+h*.019)); mk('top',(X-1.2,0,5)); mk('mid',(X-1.14,-.3,2.9)); out('p2')
def p3():
    """cut through the ground: the tank under the pump"""
    s=setup((.2,-18.5,1.0),(.2,0,-.05),39,'venice_sunset_1k',.06,None,fs=2.2,fd=(0,-1.0,0),vol=.0015,ev=.9); area((-9,-3,8),(0,0,2),4,700,(.18,.36,1)); area((9,-6,6),(0,0,0),4,420,(1,.62,.34)); area((1,-11,.5),(1,0,-3.6),5,330,(1,.74,.46)); area((1,0,3.9),(1,-1,0),4,300,(1,.86,.66))
    box(0,14,5,80,.4,30,mat('nb',(.006,.012,.032),.9),.001); city(8); g=np.random.default_rng(8)
    so=rough('so1',(.075,.030,.014),(.17,.072,.032),2.2,.9,.98,.12); so2=rough('so2',(.045,.018,.010),(.11,.045,.022),1.4,1,.98,.18)
    # ground block with a round cavity
    bpy.ops.mesh.primitive_cube_add(size=1,location=(0,3.0,-3.35)); gr=bpy.context.object; gr.scale=(40,8,6.4); gr.data.materials.append(so); bpy.ops.object.transform_apply(scale=True)
    bpy.ops.mesh.primitive_cylinder_add(radius=1.72,depth=9.3,vertices=96,location=(1.4,-1.0,-2.45),rotation=(0,math.radians(90),0)); cu=bpy.context.object; q=gr.modifiers.new('b','BOOLEAN'); q.object=cu; q.operation='DIFFERENCE'; cu.hide_render=True
    box(0,3.0,-.10,40,8.02,.22,wet(),.01)
    for i in range(70): a=g.uniform(-9,9); z=g.uniform(-5.4,-.5); rr_=g.uniform(.05,.17); (abs(a-1.4)<5 and abs(z+2.45)<1.95) or cyl(rr_,.12,(a,-1.0,z),(90,g.uniform(0,180),0),so2 if i%2 else rough('rk',(.16,.13,.10),(.26,.22,.18),6,.4),.03,9)
    st=steel('tk',(.50,.52,.56),.38,(1,1,1)); t=1.55
    def tank(R0,R1,m,z0=-9,y1=9,L_=8.8):
        # half open drum, cut face towards camera
        n=96; V=[];F=[]
        for x in(-L_/2,L_/2):
            for R in(R0,R1):
                for i in range(n+1): a=math.pi*i/n; V.append((x,R*math.sin(a),R*math.cos(a)))
        k=n+1
        for i in range(n): F+=[(i,i+1,i+1+k,i+k)[::-1],(2*k+i,2*k+i+1,3*k+i+1,3*k+i),(i,i+1,2*k+i+1,2*k+i),(k+i,3*k+i,3*k+i+1,k+i+1)]
        F+=[(0,2*k,3*k,k),(n,k+n,3*k+n,2*k+n)]; me=bpy.data.meshes.new('t'); me.from_pydata(V,[],F); me.materials.append(m); return put(me,(1.4,-.95,-2.45))
    tank(1.46,1.60,st); [box(1.4+q*4.44,-.45,-2.45,.14,1.0,3.0,st,.05) for q in(-1,1)] if 0 else None
    for q in(-1,1): o=cyl(1.58,.12,(1.4+q*4.42,-.95,-2.45),(0,90,0),st,.03); c=o.modifiers.new('b','BOOLEAN'); bpy.ops.mesh.primitive_cube_add(size=4,location=(1.4+q*4.42,-2.96,-2.45)); k=bpy.context.object; c.object=k; k.hide_render=True
    oil=mat('ol',(.95,.20,.001),.05); b=oil.node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value=(1,.20,.0,1); b.inputs['Emission Strength'].default_value=.20; b.inputs['Coat Weight'].default_value=1
    n=80; lv=.42; a0=math.acos(lv/1.45); pts=[(1.45*math.sin(a),1.45*math.cos(a)) for a in np.linspace(a0,math.pi,n)]+[(0,lv)]; V=[(x,p[0],p[1]) for x in(-4.34,4.34) for p in pts]; m=len(pts); F=[tuple(range(m)),tuple(range(2*m-1,m-1,-1))]+[(i,(i+1)%m,(i+1)%m+m,i+m) for i in range(m)]; me=bpy.data.meshes.new('ol'); me.from_pydata(V,[],F); me.materials.append(oil); put(me,(1.4,-.955,-2.45))
    tube([(-1.6,-.9,-.9),(-1.6,-.9,.3)],.10,st); tube([(3.0,-.9,-.9),(3.0,-.9,.3)],.10,st); dispenser(-1.6,.2,6,(.42,.018,.012),1.05); dispenser(3.0,.2,-6,(.012,.09,.30),1.05); capman(.7,-.2,-6,3,1.0)
    # price board
    box(-5.8,.4,1.4,.22,.22,2.8,st,.02); box(-5.8,.2,2.7,2.7,.30,2.3,rough('bd',(.42,.018,.012),(.33,.014,.01),8,.05,.4,.003),.08); pic(txt([('PETROL',120,150,(255,240,215)),('₹96',300,440,(255,200,70))],(20,8,8)),2.4,1.98,960,790,(-5.8,.035,2.7),glow=1.8) if 0 else pic(txt([('PETROL',150,220,(255,240,215)),('₹96',360,600,(255,200,70))],(20,8,8)),2.4,1.98,960,790,(-5.8,.035,2.7),glow=1.8)
    canopy(-3.6,6.4,-.4,4.0,4.15,(.42,.018,.012),(1,.36,.06),''); mk('oil',(1.4,-1,-2.9)); mk('b',(-5.6,0,3.1)); out('p3')
if __name__=='__main__': globals()[W0]()
