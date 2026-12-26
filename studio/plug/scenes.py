import sys; sys.path.insert(0,'/home/claude/plug'); from kit import *
R=random.Random
def vis(o,on):
    for q in [o]+list(o.children_recursive): q.hide_render=not on
def rack(loc=(0,0,0),w=1.9,d=1.3,h=3.0,label='AI',emit=6,sign=(1,.62,.25)):
    """server cabinet, front to -y. returns root,list of LED mats, sign mat, sign light"""
    e=empty(loc); b=mat('rk',(.030,.032,.038),.38,.5); f=mat('rf',(.055,.058,.066),.45,.6); box(0,0,h/2,w,d,h,b,.07,6,e); n=7; g=mat('gr',(.010,.010,.012),.6)
    leds=[mat(f'l{k}',c,.4,emit=emit) for k,c in enumerate(((.15,1,.45),(.2,.65,1),(1,.55,.12)))]; r=R(3); L0=h*.70/n; y=-d/2
    box(0,y-.005,h*.415,w*.86,.03,h*.745,g,.02,2,e)
    for i in range(n):
        z=h*.06+L0*(i+.5); box(0,y-.04,z,w*.82,.07,L0*.80,f,.02,3,e)
        for k in range(9): box(-w*.33+k*.075,y-.079,z,.035,.012,L0*.45,g,0,1,e)
        for k in range(5): o=cyl(.030,.02,(w*.12+k*.12,y-.08,z),leds[r.choice((0,0,1,2))],(90,0,0),0,e,16)
    s=mat('sg',sign,.4,emit=emit*1.6); c=bpy.data.curves.new('t','FONT'); c.body=label; c.size=h*.20; c.extrude=.025; c.bevel_depth=.004; c.align_x='CENTER'; c.align_y='CENTER'; c.font=bpy.data.fonts.load('/home/claude/plug/f/AX.ttf'); c.materials.append(s); o=link(bpy.data.objects.new('t',c)); o.parent=e; o.location=(0,y-.04,h*.885); o.rotation_euler=(math.pi/2,0,0)
    l=light((loc[0],loc[1]+y-.7,loc[2]+h*.8),(loc[0],loc[1]+y-3,loc[2]),.8,60,sign); return e,leds,s,l
def setemit(m,v): m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=v
def col(m,c): m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(*c,1)
def tail(p): M=p.matrix_world; return M@Vector((0,-1.68,0)),(M.to_3x3()@Vector((0,-1,0))).normalized()
def wallroom(c,zf=-5.2,c2=None):
    box(0,.6,0,70,1.2,70,paper(c,14,.10),0); box(0,-20,zf-.5,70,40,1,paper(c2 or c,14,.10),0)
def house(loc=(0,0,0),s=1,wall=(.86,.82,.74),roof=(.62,.10,.06),win=5,parent=None):
    e=empty(loc); a=mat('hw',wall,.7); r=mat('hr',roof,.55); w=mat('hg',(1,.68,.28),.4,emit=win); box(0,0,.45,1.2,1,.9,a,.025,3,e)
    me=bpy.data.meshes.new('r'); X,Y=.72,.62; me.from_pydata([(-X,-Y,.86),(X,-Y,.86),(X,Y,.86),(-X,Y,.86),(-X,0,1.5),(X,0,1.5)],[],[(0,1,5,4),(2,3,4,5),(1,2,5),(3,0,4),(3,2,1,0)]); me.materials.append(r); o=link(bpy.data.objects.new('r',me)); o.parent=e; q=o.modifiers.new('b','BEVEL'); q.width=.03; q.segments=3
    for x in(-.33,.33): box(x,-.505,.52,.27,.02,.30,w,.01,2,e)
    box(0,-.505,.24,.20,.02,.46,mat('hd',(.16,.07,.04),.5),.01,2,e); box(.36,.2,1.38,.16,.16,.42,a,.01,2,e); e.scale=(s,)*3; return e,w
def tree(loc,s=1):
    e=empty(loc); cyl(.05,.4,(0,0,.2),mat('tk',(.22,.11,.05),.7),(0,0,0),0,e,16)
    g=mat('tg',(.06,.30,.10),.75,noise=(12,.6))
    for z,r in((.55,.34),(.82,.26)): bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4,radius=r,location=(0,0,z)); o=bpy.context.object; bpy.ops.object.shade_smooth(); o.data.materials.append(g); o.parent=e
    e.scale=(s,)*3; return e
def sparks(n=26,seed=2):
    m=mat('sp',(1,.72,.25),.4,emit=45); r=R(seed); o=[]
    for i in range(n):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.035,segments=8,ring_count=6); q=bpy.context.object; q.data.materials.append(m); a=r.uniform(-.6,3.7); v=r.uniform(2.5,8); o.append((q,Vector((math.cos(a)*v,-r.uniform(1,6),math.sin(a)*v)),r.uniform(.25,.6)))
    return o
def spk(S,o,dt):
    for q,v,l in S:
        on=0<=dt<l; q.hide_render=not on
        if on: q.location=o+v*dt+Vector((0,0,-9*dt*dt)); u=1-dt/l; d=(v+Vector((0,0,-18*dt))).normalized(); q.rotation_mode='QUATERNION'; q.rotation_quaternion=d.to_track_quat('Z','Y'); q.scale=(u,u,u*3.5)
ORG=(.86,.30,.05)
# ---------------------------------------------------------------- A: the plug gets pulled
def A():
    wallroom(ORG); outlet((0,0,1.7)); k,led,sg,sl=rack((0,-2.0,-5.2)); p=plug(1.0); c=tube('c',mat('cd',(.035,.036,.04),.45),.13)
    kl=light((-6,-9,9),(0,0,-.5),1.3,17000,(1,.9,.76),spot=62); fl=light((6,-8,1),(0,0,-1),5,330,(1,.86,.72)); S=sparks(34); f=light((0,-1.2,2.6),(0,-5,2),.5,0,(1,.75,.4)); cm=camera((0,-15,0),(0,0,0)); T0=1.12
    def u(t):
        d=t-T0; sh=.03*math.sin(t*70)*cl(t/T0)**2 if d<0 else 0; H=Vector((0,-.20,2.62))
        if d<0: pull=.10*cl((t-.75)/.37)**2; loc=H+Vector((sh,-pull,sh*.6)); rot=(math.radians(-14*cl((t-.7)/.4)),0,math.radians(4*sh*20))
        else:
            q=d; vz=1.5; g=15; z=H.z+vz*q-g*q*q/2; gz=-4.55; tf=(vz+math.sqrt(vz*vz+2*g*(H.z-gz)))/g
            if q>tf: b=q-tf; v2=4.0; hz=gz+max(0,v2*b-g*b*b/2); z=hz; b2=min(b,2*v2/g); rx=-100-60*cl(q/tf)+0; x=2.05*cl(q/tf)+.35*eo(b/.6); y=-2.1*eo(q/tf)-1.0*eo(b/.6); ang=lerp(-150,-180,eo(b/.5))
            else: x=2.05*(q/tf); y=-2.1*eo(q/tf)*1.0; ang=-150*(q/tf)
            loc=Vector((x,H.y-.3*cl(q/.05)+y,z)); rot=(math.radians(ang),math.radians(25*cl(q/tf)),math.radians(-55*cl(q/tf)))
        p.location=loc; p.rotation_euler=rot; bpy.context.view_layer.update(); a,dr=tail(p); e=Vector((-.75,-1.5,-2.45)); en=Vector((-.55,-1.35,-2.15))
        taut=1-cl(d/.18); mid1=a+dr*.55; sl_=lerp(-1.0,-1.9,taut)
        P=[a,mid1,a.lerp(e,.45)+Vector((-1.2*taut-.5*(1-taut),-.7,.5*taut+1.2*(1-taut)*cl(1-d/1))),Vector((-1.3+.1*taut,-1.7,-1.5+.4*taut)),e]
        for q_ in P[1:-1]: q_.z=max(q_.z,-5.05)
        setpts(c,bez(P)); off=cl(d/.05) if d<.25 else 1
        fk=(1 if d<0 else (1-off)+.5*(d>.10 and d<.15)+.35*(d>.22 and d<.25)); [setemit(m,.02+6*fk*(1 if (int(t*14)+i)%5 else .3)) for i,m in enumerate(led)]; setemit(sg,.02+9*fk); [col(m,tuple(v*lerp(.05,1,min(1,fk)) for v in cc)) for m,cc in zip(led+[sg],((.15,1,.45),(.2,.65,1),(1,.55,.12),(1,.62,.25)))]; sl.data.energy=60*fk; spk(S,H+Vector((0,-.05,0)),d)
        f.data.energy=2600*max(0,1-abs(d-.03)/.09)*(1 if d>-.02 else 0); kl.data.energy=17000*(1-.30*cl((d-.05)/.2)); 
        z=eio(cl(t/2.9)); aim(cm,(lerp(1.5,0,z),lerp(-10.2,-16.6,eo(cl(t/2.4))),lerp(2.5,.6,z)),(0,0,lerp(1.62,.22,eo(cl(t/2.2)))),58)
    return u
# ---------------------------------------------------------------- B: one site = tens of thousands of homes
def B():
    bpy.context.scene.world.node_tree.nodes['Background'].inputs[0].default_value=(.003,.008,.032,1); bpy.context.scene.world.node_tree.nodes['Background'].inputs[1].default_value=1
    box(0,0,-.5,400,400,1,paper((.035,.075,.22),1.2,.10),0); rack((0,0,0),2.3,1.7,4.2,emit=7); h,w=house((0,0,-90),1,(.55,.56,.66),(.20,.06,.10),9); parts=[o for o in h.children]; 
    bpy.ops.object.select_all(action='DESELECT'); 
    for o in parts: 
        o.select_set(True); bpy.context.view_layer.objects.active=o
        for md in list(o.modifiers): bpy.ops.object.modifier_remove(modifier=md.name)
    bpy.ops.object.parent_clear(type='CLEAR_KEEP_TRANSFORM'); bpy.ops.object.join(); b=bpy.context.object; bpy.context.scene.cursor.location=(0,0,-90); bpy.ops.object.origin_set(type='ORIGIN_CURSOR'); me=b.data; b.hide_render=True; r=R(5); H=[]
    for i in range(-30,31):
        for j in range(-16,60):
            x=i*1.95+(.9 if j%2 else 0); y=j*2.05
            if math.hypot(x,y+.4)<3.6 or i%7==3 or j%9==5: continue
            o=link(bpy.data.objects.new('h',me)); s=r.uniform(.72,.98); o.location=(x+r.uniform(-.15,.15),y,0); o.rotation_euler=(0,0,r.choice((0,0,0,math.pi/2*.2,-.25))); H.append((o,s,math.hypot(x,y)))
    light((-14,-16,26),(0,0,0),4,26000,(.55,.70,1),spot=70); light((9,-10,8),(0,0,2),4,900,(1,.6,.35)); light((-7,-8,6),(0,0,2),3,500,(.5,.7,1)); cm=camera((0,-10,3),(0,0,2)); T0=3.0
    def u(t):
        q=t-T0; F=lerp(3.2,130,eio(cl((q-.35)/3.3))**1.5)
        for o,s,d in H: k=back(cl((F-d)/3.2),1.6) if F>d else 0; o.hide_render=k<=.02; o.scale=(s*max(k,.02),)*3
        z=eio(cl((q-.1)/4.3)); aim(cm,(lerp(-2.6,0,z),lerp(-10.5,-33,z),lerp(2.8,27,z)),(0,lerp(0,5.5,z),lerp(2.35,1.0,z)),lerp(50,46,z))
    return u
# ---------------------------------------------------------------- C: the queue
def C():
    cyc((.02,.40,.36),16); o=outlet((0,0,0)); o.scale=(.8,)*3; o.location=(0,3.3,2.3); box(0,3.75,1.2,2.6,.6,5.6,mat('ps',(.03,.33,.30),.7),.12,6)
    pl=[]; path=[Vector((0,.6,0)),Vector((-.3,-2.2,0)),Vector((1.1,-4.6,0)),Vector((-1.0,-7.2,0)),Vector((.9,-10.0,0)),Vector((-1.1,-12.8,0)),Vector((.8,-15.8,0)),Vector((-.8,-19,0)),Vector((.6,-22,0))]; D=bez(path,15); cols=((.035,.036,.04),(.80,.79,.75),(.85,.12,.05),(.95,.55,.05))
    for i,q in enumerate(D[:14]):
        p=plug(.62,cols[(0,1,0,2,0,3,1,0,0,2,1,0,3,0)[i]]); p.rotation_mode='XYZ'; c=tube('c',mat('cd',cols[(0,1,0,2,0,3,1,0,0,2,1,0,3,0)[i]],.45),.082); r=R(i); setpts(c,bez([(0,0,0),(0,0,-.10),(.10,-.25,-.42),(.5*r.choice((-1,1)),-.75,-.55),(.2,-1.35,-.55),(.7*r.choice((-1,1)),-1.9,-.55)],50)); pl.append((p,c,q,r.uniform(0,6),D[max(0,i-1)]))
    light((-8,-16,13),(0,-3,0),1.6,34000,(1,.93,.8),spot=70); light((9,-9,6),(0,-3,1),6,900,(.7,1,.95)); cm=camera((0,-8,3),(0,0,2)); T0=7.7
    def u(t):
        q=t-T0
        for i,(p,c,l,ph,nx) in enumerate(pl):
            b=(q*1.75+i*.09)%1; hop=max(0,math.sin(b*math.pi*2))*.20 if b<.5 else 0; wob=5*math.sin(q*5+ph); L=l+Vector((0,.12*eio(cl(b*2)),0)); p.location=(L.x,L.y,1.55+hop); p.rotation_euler=(math.radians(90+wob*.7),math.radians(0),math.radians(wob)); c.location=(L.x,L.y,.62+hop*.55)
            # tail joint: cord origin sits under the plug
            c.location.z=1.55+hop-1.04
        z=eio(cl(q/4.2)); aim(cm,(lerp(2.4,5.2,z),lerp(-6.0,-25.5,z),lerp(2.7,10.2,z)),(lerp(0,0,z),lerp(1.5,-7.0,z),lerp(1.75,.9,z)),lerp(44,50,z))
    return u
# ---------------------------------------------------------------- D: bigger than the city
def D_():
    w=bpy.context.scene.world.node_tree.nodes['Background']; w.inputs[0].default_value=(1,.5,.35,1); w.inputs[1].default_value=.35; cyc((.86,.16,.10),26,90); a=mat('cl',(.88,.80,.72),.75); r=R(11); wn=mat('w',(1,.70,.32),.4,emit=6)
    cyl(8.4,.5,(0,-2,.25),mat('bs',(.80,.70,.62),.8),(0,0,0),.1)
    for i in range(-9,10):
        for j in range(5):
            x=i*.82+r.uniform(-.1,.1); y=-7+j*1.25
            if math.hypot(x,(y+2)*1.0)>7.7: continue
            c=math.exp(-(x/3.4)**2); h=.7+c*r.uniform(1.0,3.6)+r.uniform(0,.8)+(j*.22); W=r.uniform(.5,.70); box(x,y,.5+h/2,W,W,h,a,.02,2)
            if h>2.6: box(x,y,.5+h+.2,W*.6,W*.6,.45,a,.02,2); cyl(.03,.8,(x,y,.5+h+.75),a,(0,0,0),0,None,10)
            for k in range(int(h/.24)):
                for s in(-1,0,1):
                    if r.random()<.36: box(x+s*W*.28,y-W/2-.004,.62+k*.24,.075,.01,.11,wn,0,1)
    p=plug(4.6); p.rotation_euler=(math.pi/2,0,0); light((-13,-20,16),(0,0,5),2,70000,(1,.86,.70),spot=60); light((12,-6,14),(0,2,8),6,2600,(1,.55,.35)); light((0,4.5,3),(0,1,9),6,1500,(1,.7,.4)); cm=camera((0,-22,4),(0,0,4)); T0=12.05
    def u(t):
        q=t-T0; z=eo(cl((q-.15)/1.9)); p.location=(0,3.6,lerp(-3.4,11.6,z)); p.rotation_euler=(math.pi/2,0,math.radians(lerp(-40,-18,z))); k=eio(cl(q/2.8)); s=.05*math.sin(t*60)*(1-z)*cl(q*4)
        aim(cm,(lerp(-3,0,k)+s,lerp(-23,-31,k),lerp(2.6,5.6,k)),(s,0,lerp(3.6,6.9,k)),53)
    return u
# ---------------------------------------------------------------- E: the law = a cover on the socket
def E():
    wallroom((.10,.17,.62),-9); outlet((0,0,0)); p=plug(1.0,(.82,.81,.78)); p.location=(0,-.20,.92); g=mat('gn',(.10,1,.35),.4,emit=14); bpy.ops.mesh.primitive_torus_add(major_radius=.70,minor_radius=.035,major_segments=96,rotation=(math.pi/2,0,0)); rg=bpy.context.object; rg.scale=(1,.88,1); rg.data.materials.append(g); rg.parent=p; rg.location=(0,-.30,0); gl=light((0,-1.6,1.5),(0,0,.9),1,0,(.2,1,.45))
    c1=tube('c',mat('cd',(.82,.81,.78),.45),.13); n=plug(1.0,(.03,.03,.034)); c2=tube('c2',mat('cd2',(.03,.03,.034),.45),.13); cap=empty(); rd=mat('rd',(.90,.045,.03),.30,coat=.5); o=cyl(.86,.20,(0,0,0),rd,(90,0,0),.06,cap,128); o.scale=(1,.90,1); o=cyl(.90,.06,(0,.09,0),mat('rd2',(.55,.02,.015),.35),(90,0,0),.02,cap,128); o.scale=(1,.90,1)
    for tx,z,s in(('ON HOLD',.17,.26),('1 YEAR',-.17,.34)):
        c=bpy.data.curves.new('t','FONT'); c.body=tx; c.size=s; c.extrude=.012; c.align_x='CENTER'; c.align_y='CENTER'; c.font=bpy.data.fonts.load('/home/claude/plug/f/AX.ttf'); c.materials.append(mat('wt',(.96,.94,.90),.4,emit=.25)); q=link(bpy.data.objects.new('t',c)); q.parent=cap; q.location=(0,-.105,z); q.rotation_euler=(math.pi/2,0,0)
    light((-5,-8,7),(0,0,0),1.2,10500,(1,.92,.82),spot=58); light((6,-7,-2),(0,0,0),5,340,(.75,.85,1)); cm=camera((0,-12,0),(0,0,0)); TC=16.98; S=Vector((0,-.33,-.92))
    def u(t):
        d=t-TC
        if d<0: k=cl(1+d/.42); cap.location=S+Vector((lerp(3.8,0,k**1.6),lerp(-5.5,0,k**2.2),lerp(3.0,0,k))); cap.rotation_euler=(math.radians(lerp(160,0,k)),math.radians(lerp(-200,0,k)),math.radians(lerp(50,0,k)))
        else: cap.location=S+Vector((0,-.05*math.exp(-d*14)*math.sin(d*50),0)); cap.rotation_euler=(0,math.radians(7*math.exp(-d*7)*math.sin(d*38)),0)
        cap.hide_render=False; vis(cap,d>-.42)
        # the new plug lines up, then bonks into the cover twice
        base=Vector((1.55,-3.3,-2.0)); tgt=Vector((.0,-1.05,-.92)); w=Vector((.05*math.sin(t*2.3),0,.06*math.sin(t*3.1)))
        def hit(t0): 
            x=t-t0; return 0 if x<-.26 else (cl((x+.26)/.26)**2.4 if x<0 else math.exp(-x*7.5)*(1 if x<.02 else 1))
        near=key(t,[(14.9,0),(16.2,.62),(16.75,.62),(17.0,.30),(18.1,.45),(20.3,.45),(20.9,-1.2)]); h=max(hit(18.45),hit(19.35)); hq=lerp(near,1,h); n.location=base+(tgt-base)*hq+w*(1-h); sw=max(0,1-h)
        rz=lerp(26,0,cl(max(0,hq))); n.rotation_euler=(math.radians(lerp(10,0,cl(hq))+ (12*math.exp(-(t-18.45)*5)*math.sin((t-18.45)*22) if t>18.45 else 0)),0,math.radians(rz)); 
        for t0 in(18.45,19.35):
            if 0<t-t0<.5: cap.rotation_euler=(0,math.radians(5*math.exp(-(t-t0)*8)*math.sin((t-t0)*45)),0)
        bpy.context.view_layer.update(); a,dr=tail(n); setpts(c2,bez([a,a+dr*.6,a+Vector((.9,-.5,-1.6)),a+Vector((.4,-.2,-3.4)),a+Vector((1.4,.4,-6.5))])); a,dr=tail(p); br=.08*math.sin(t*1.6); setpts(c1,bez([a,a+dr*.55,a+Vector((-1.0+br,-.2,-.5)),Vector((-2.3+br,-.9,-1.6)),Vector((-2.7,-.8,-4)),Vector((-2.2,-.6,-9))]))
        on=cl((t-20.75)/.25); pu=.75+.25*math.sin((t-20.75)*7); setemit(g,.6+16*on*pu); gl.data.energy=130*on*pu
        j=.05*math.exp(-d*9)*math.sin(d*60) if d>0 else 0; j+=sum(.03*math.exp(-(t-q)*10)*math.sin((t-q)*60) for q in(18.45,19.35) if t>q)
        z=key(t,[(14.9,0),(17.0,1),(20.35,1.25),(21.5,2.2),(24.4,2.5)]); f=lambda *v: np.interp(z,[0,1,2.2,2.5],v)
        aim(cm,(f(4.2,1.0,4.0,4.8)+j,f(-13.5,-11.2,-9.6,-9.2),f(1.5,-.4,2.4,2.6)),(f(.3,.05,-.15,-.2)+j,0,f(-.1,-.35,.35,.4)),58)
    return u
# ---------------------------------------------------------------- F: pay per megawatt
def cointex(big='$1M'):
    def p(c,W,H):
        c.clear(skia.ColorBLACK); q=skia.Paint(AntiAlias=True,Color=skia.ColorWHITE,Style=skia.Paint.kStroke_Style,StrokeWidth=W*.03); c.drawCircle(W/2,H/2,W*.44,q); txt(c,big,W/2,H/2,W*.36,(255,255,255))
    return cimg(p,600,600)
def coinm(big='$1M'):
    m=mat('coin',(1,.60,.10),.24,1); nt=m.node_tree; b=nt.nodes['Principled BSDF']; ti=nt.nodes.new('ShaderNodeTexImage'); ti.image=cointex(big); ti.extension='CLIP'; tc=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Location'].default_value=(.5,.5,0); L=nt.links.new; L(tc.outputs['Object'],mp.inputs[0]); L(mp.outputs[0],ti.inputs[0]); mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[6].default_value=(1,.62,.12,1); mx.inputs[7].default_value=(.45,.17,.01,1); L(ti.outputs[0],mx.inputs[0]); L(mx.outputs[2],b.inputs['Base Color']); b.inputs['Metallic'].default_value=.45; b.inputs['Roughness'].default_value=.3; bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.8; bp.inputs['Distance'].default_value=.04; L(ti.outputs[0],bp.inputs['Height']); L(bp.outputs[0],b.inputs['Normal']); return m
def coin(m,s=1,me=None):
    if me: return link(bpy.data.objects.new('c',me))
    o=cyl(.5,.09,(0,0,0),m,(0,0,0),.02,None,72); o.scale=(s,)*3; return o
def F():
    wallroom((.03,.42,.20),-9); e=empty((0,0,0)); w=mat('pl',(.90,.87,.80),.32,coat=.25); br=mat('br',(.86,.62,.28),.24,1); bk=mat('sl',(.012,.011,.01),.6)
    box(0,-.22,.15,2.9,.5,5.6,w,.16,10,e); box(0,-.50,1.85,1.9,.12,1.15,br,.10,8,e); box(0,-.565,1.98,.13,.03,.72,bk,.02,3,e)
    for x in(-.75,.75): cyl(.07,.05,(x,-.57,2.25),br,(90,0,0),.01,e,24); cyl(.07,.05,(x,-.57,1.45),br,(90,0,0),.01,e,24)
    # counter window
    box(0,-.485,.42,2.05,.06,.98,bk,.08,6,e); cards=[]
    for k in range(5):
        def pt(c,W,H,k=k): c.clear(skia.Color(14,12,10)); txt(c,f'{k} MW',W/2,H*.5,H*.62,(255,186,70))
        q=card(cimg(pt,900,400),1.9,.84,.3,1.6,e); q.location=(0,-.522,.42); cards.append(q)
    o=cyl(.80,.14,(0,-.52,-1.35),mat('pl2',(.82,.79,.72),.36),(90,0,0),.03,e,96); o.scale=(1,.86,1)
    for x,h in((-.27,.40),(.27,.50)): box(x,-.585,-1.23,.085,.04,h,bk,.008,2,e)
    cyl(.12,.04,(0,-.585,-1.69),bk,(90,0,0),0,e,32); m=coinm(); C=[coin(m,1.45) for _ in range(4)]; TT=[28.75,29.62,30.32,30.85]
    light((-5,-8,7),(0,0,0),1.2,11500,(1,.93,.82),spot=60); light((6,-7,-1),(0,0,0),5,420,(.85,1,.9)); light((3,-9,6),(0,-1,2),2,260,(1,.9,.7)); cm=camera((0,-12,0),(0,0,0))
    n=plug(1.0); c2=tube('c2',mat('cd2',(.035,.036,.04),.45),.13)
    def u(t):
        k=sum(t>q+.02 for q in TT); [vis(c,i==k) for i,c in enumerate(cards)]
        for c,t0 in zip(C,TT):
            x=t-t0; vis(c,-1.3<x<.10)
            if x<-.30: z=eo(cl((x+1.3)/.8)); c.location=(lerp(3.6,1.25,z),-2.6,lerp(4.6,2.05,z)+.05*math.sin(t*4)); c.rotation_euler=(math.pi/2,0,math.radians(lerp(300,28,z)))
            else: z=cl((x+.30)/.30); c.location=(lerp(1.25,0,eo(z)),lerp(-2.6,-1.15,eio(z)) if x<0 else -1.15+x*9,lerp(2.05,1.98,z)); c.rotation_euler=(math.pi/2,0,math.radians(lerp(28,90,eo(z))))
        pu=max([math.exp(-(t-q)*9)*math.sin((t-q)*50) for q in TT if t>q] or [0]); e.location=(0,.05*pu,0); e.rotation_euler=(math.radians(.6*pu),0,0)
        ap=key(t,[(24.3,0),(25.6,1),(28,.9),(31.3,1.12)]); n.location=(lerp(3.2,1.15,ap),lerp(-5.5,-3.1,ap),lerp(-4.2,-2.3,ap)+.06*math.sin(t*2.6)); n.rotation_euler=(math.radians(12),0,math.radians(lerp(40,22,ap))); bpy.context.view_layer.update(); a,dr=tail(n); setpts(c2,bez([a,a+dr*.6,a+Vector((.9,-.5,-1.6)),a+Vector((.4,-.2,-3.4)),a+Vector((1.4,.4,-6.5))]))
        z=eio(cl((t-24.3)/2.6)); z2=eio(cl((t-28.3)/3)); aim(cm,(lerp(-5.2,1.6,z)-1.2*z2,lerp(-10.0,-13.2,z)+1.2*z2,lerp(3.6,.7,z)),(lerp(0,.1,z),-.3,lerp(1.4,-.05,z)+.35*z2),58)
    return u
# ---------------------------------------------------------------- G: 300 coins, each one = $1M
def G():
    cyc((.92,.50,.03),12); k,led,sg,sl=rack((-1.75,1.6,0),2.0,1.4,3.6,emit=7,sign=(1,.35,.10)); m=coinm(); m0=coin(m,1); bpy.ops.object.select_all(action='DESELECT'); m0.select_set(True); bpy.context.view_layer.objects.active=m0; bpy.ops.object.convert(target='MESH'); me=m0.data; m0.hide_render=True; r=R(8); K=[]
    for n in range(300):
        cN=n//25; i=n%25; gx=cN%4; gy=cN//4; o=coin(m,1,me); s=.86; o.scale=(s,s,1.05); o.rotation_euler=(0,0,r.uniform(0,6)); K.append((o,Vector((.15+gx*.92+r.uniform(-.02,.02),2.6-gy*.94+r.uniform(-.02,.02),.05+i*.0975)),33.62+cN*.125+i*.017+r.uniform(0,.03)))
    H=[house((x,y,0),s,wl,rf,6)[0] for x,y,s,wl,rf in((-2.35,-4.0,.95,(.88,.86,.80),(.62,.08,.05)),(-.85,-4.5,.82,(.80,.86,.88),(.10,.22,.42)),(.75,-4.1,.92,(.90,.84,.72),(.30,.14,.08)),(2.25,-4.5,.85,(.88,.86,.80),(.06,.32,.26)))]; H+=[tree((x,y,0),s) for x,y,s in((-1.65,-3.4,1.1),(-.05,-3.6,.95),(1.55,-3.5,1.15),(2.95,-3.7,1))]
    light((-7,-10,11),(0,0,0),1.4,20000,(1,.93,.8),spot=66); light((8,-8,6),(0,0,1),6,650,(1,.85,.6)); cm=camera((0,-12,0),(0,0,0)); T0=31.3
    def u(t):
        for o,l,t0 in K:
            x=t-t0; o.hide_render=x<0
            if x>=0: q=cl(x/.22); z=l.z+(1-q*q)*1.7+ (.12*math.sin(cl((x-.22)/.14)*math.pi) if x>.22 else 0); o.location=(l.x,l.y,z)
        for i,h in enumerate(H): q=back(cl((t-35.2-.05*(i%4))/.3),2.2); h.scale=[max(.02,q)*s for s in ((.95,)*3 if i<4 else (1.05,)*3)]; vis(h,t>35.2)
        [setemit(m_,6*(1 if (int(t*12)+i)%4 else .3)) for i,m_ in enumerate(led)]
        z=eio(cl((t-T0)/2.4)); z2=eio(cl((t-34.9)/1.5)); aim(cm,(lerp(-4.8,.9,z),lerp(-9.0,-13.2,z)-2.3*z2,lerp(2.2,6.0,z)+1.1*z2),(lerp(-1.75,.25,z)-.1*z2,lerp(1,.6,z)-1.2*z2,lerp(2.1,1.6,z)-.5*z2),lerp(56,65,z))
    return u
# ---------------------------------------------------------------- H: two sides, one switch
def Hh():
    wc=paper((.34,.07,.66),14,.10); box(0,.6,0,70,1.2,70,wc,0); w=mat('pl',(.93,.92,.88),.28,coat=.3); st=mat('sc',(.62,.6,.56),.28,1); box(0,-.05,0,2.9,.18,4.6,w,.09,8); box(0,-.15,0,.86,.08,1.7,mat('p2',(.80,.79,.75),.35),.05,5)
    for z in(1.65,-1.65): cyl(.12,.05,(0,-.16,z),st,(90,0,0),.012,None,32); box(0,-.19,z,.18,.012,.03,mat('sl',(.05,.05,.05),.6),0)
    e=empty((0,-.14,0)); o=box(0,-.62,0,.50,1.15,.42,mat('tg',(.90,.05,.03),.25,coat=.6),.10,8,e); 
    for tx,z in(('ON',1.12),('OFF',-1.12)):
        c=bpy.data.curves.new('t','FONT'); c.body=tx; c.size=.26; c.extrude=.004; c.align_x='CENTER'; c.align_y='CENTER'; c.font=bpy.data.fonts.load('/home/claude/plug/f/AX.ttf'); c.materials.append(mat('dk',(.25,.24,.22),.6)); q=link(bpy.data.objects.new('t',c)); q.location=(0,-.145,z); q.rotation_euler=(math.pi/2,0,0)
    kl=light((-5,-8,7),(0,0,0),1.2,9000,(1,.9,.74),spot=60); fl=light((6,-7,-2),(0,0,0),5,300,(.8,.9,1)); bl=light((5,-8,6),(0,0,0),1.4,0,(.35,.5,1),spot=60); cm=camera((0,-12,0),(0,0,0)); T1,T2=36.72,39.62; wn=bpy.context.scene.world.node_tree.nodes['Background']
    def u(t):
        up=cl((t-T1)/.07); dn=cl((t-T2)/.07); a=lerp(-24,24,up); a=lerp(a,-24,dn); 
        for q in(T1,T2):
            if t>q+.07: a+=3*math.exp(-(t-q-.07)*16)*math.sin((t-q)*80)
        e.rotation_euler=(math.radians(-a),0,0); on=up*(1-dn); kl.data.energy=lerp(500,10500,on); fl.data.energy=lerp(60,330,on); bl.data.energy=lerp(7000,0,on); wn.inputs[1].default_value=lerp(.10,.28,on)
        z=eio(cl((t-36.5)/3.1)); z2=eio(cl((t-39.5)/2.8)); aim(cm,(lerp(4.6,2.4,z)-7.4*z2,lerp(-11,-10.0,z),lerp(-1.6,.8,z)+1.0*z2),(0,-.2,.05),58)
    return u
# ---------------------------------------------------------------- I: next to your town
def I():
    wallroom(ORG); outlet((0,0,1.7)); H=[]
    for x,y,s,wl,rf in((-2.7,-3.2,1.15,(.88,.86,.80),(.62,.08,.05)),(-.95,-3.9,1.0,(.80,.86,.88),(.10,.22,.42)),(.95,-3.3,1.15,(.90,.84,.72),(.30,.14,.08)),(2.75,-3.9,1.0,(.88,.86,.80),(.06,.32,.26)),(-1.8,-1.7,1.05,(.85,.80,.72),(.20,.12,.30)),(1.9,-1.7,1.05,(.86,.84,.80),(.55,.22,.05))): H.append(house((x,y,-5.2),s,wl,rf,6))
    for x,y,s in((-1.9,-3.0,1.3),(.05,-2.6,1.4),(1.95,-3.0,1.2),(3.6,-2.8,1.4),(-3.6,-2.6,1.3)): tree((x,y,-5.2),s)
    p=plug(1.0); c=tube('c',mat('cd',(.035,.036,.04),.45),.13); kl=light((-6,-9,9),(0,0,-.5),1.3,17000,(1,.9,.76),spot=62); light((6,-8,1),(0,0,-1),5,330,(1,.86,.72)); cm=camera((0,-15,0),(0,0,0)); HH=Vector((0,-.20,2.62)); T0=42.25
    def u(t):
        q=t-T0; z=key(t,[(42.2,0),(44.0,.80),(45.35,.86),(45.95,.84),(46.1,1)],lambda x:cl(x)**2*(3-2*cl(x))); st=Vector((3.6,-7.0,1.2)); w=Vector((.07*math.sin(t*2.4),0,.08*math.sin(t*3.3)))*(1-z); lo=st.lerp(HH+Vector((0,-.9,0)),eio(cl(z/.86))); p.location=(lo if z<.84 else (HH+Vector((0,-.9,0))).lerp(HH,cl((z-.86)/.14)))+w; p.rotation_euler=(math.radians(lerp(14,0,cl(z/.8))),0,math.radians(lerp(38,0,cl(z/.84)))); bpy.context.view_layer.update(); a,dr=tail(p)
        setpts(c,bez([a,a+dr*.6,a+Vector((.9,-.5,-1.5)),a+Vector((2.2,.2,-2.8)),a+Vector((5.5,.5,-3.5))])); nr=cl((z-.5)/.36)
        for i,(h,w_) in enumerate(H): fk=1 if (math.sin(t*31+i*2.1)+math.sin(t*17+i))>-.6 else .25; setemit(w_,6*lerp(1,fk,nr))
        k=eio(cl(q/3.6)); aim(cm,(lerp(-3.4,.4,k),lerp(-14.2,-16.6,k),lerp(-.7,.6,k)),(lerp(-.3,0,k),0,lerp(.10,-.05,k)),58)
    return u
SC=dict(A=(A,0,3.0),B=(B,3.0,7.7),C=(C,7.7,12.05),D=(D_,12.05,14.95),E=(E,14.95,24.3),F=(F,24.3,31.3),G=(G,31.3,36.5),H=(Hh,36.5,42.25),I=(I,42.25,46.4))
if __name__=='__main__':
    n,mode=sys.argv[1],sys.argv[2]; fn,a,b=SC[n]
    if mode=='s':
        reset(360,640,16); u=fn()
        for t in map(float,sys.argv[3].split(',')): u(t); shot(f'r/s_{n}_{t:05.2f}.jpg')
    else:
        W,H,sp=720,1280,5; reset(W,H,sp); cy=bpy.context.scene.cycles; cy.use_light_tree=n in 'BD'; cy.denoising_quality='BALANCED'; cy.max_bounces=3; cy.glossy_bounces=2; bpy.context.scene.render.image_settings.quality=98; u=fn(); os.makedirs('fr',exist_ok=True)
        FAST=((3,12.05),(14.95,16.5),(24.3,29.3),(42.2,44.3),(.85,1.95),(12.05,13.1),(16.5,17.35),(18.15,18.8),(19.05,19.7),(29.3,29.75),(30.0,30.95),(33.6,35.75),(36.65,36.95),(39.55,39.85),(45.9,46.2))
        for f in range(round(a*30),round(b*30)):
            if f%2 and not any(x<=f/30<=y for x,y in FAST) and f!=round(b*30)-1 and f!=round(a*30): continue
            o=f'fr/{f:05d}.jpg'
            if os.path.exists(o): continue
            u(f/30); shot('fr/tmp.jpg'); os.replace('fr/tmp.jpg',o)
