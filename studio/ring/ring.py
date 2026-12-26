import sys; W_=sys.argv[1]; DR='d' in sys.argv; sys.argv=['emi.py','none']+(['d'] if DR else [])
src=open('/home/claude/studio/projects/metaphor/emi.py').read(); exec(src[:src.index('globals()[A]()')])
OUT='/home/claude/studio/projects/ring/q/'
def cfg(sp): c=bpy.context.scene.cycles; c.samples=20 if DR else sp; c.use_adaptive_sampling=False; c.max_bounces=6; c.sample_clamp_indirect=6
def go(n): bpy.context.scene.render.filepath=OUT+n+'.png'; bpy.ops.render.render(write_still=True)
def save(n): s=bpy.context.scene; bpy.context.view_layer.update(); json.dump({k:(lambda v:(v.x*1080,(1-v.y)*1920))(wv(s,s.camera,Vector(p))) for k,p in P.items()},open(OUT+n+'.json','w'))
def gold(c=(1.0,.62,.20),r=.17):
    m=mat('au',c,r,1); nt=m.node_tree; b=nt.nodes['Principled BSDF']; L=nt.links.new; tc=nt.nodes.new('ShaderNodeTexCoord'); n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=3; n.inputs['Detail'].default_value=6; mr=nt.nodes.new('ShaderNodeMapRange'); mr.inputs[3].default_value=r*.8; mr.inputs[4].default_value=r*1.5; L(tc.outputs['Object'],n.inputs[0]); L(n.outputs[0],mr.inputs[0]); L(mr.outputs[0],b.inputs['Roughness']); return m
def lights():
    for loc,to,sz,p in(((-5,-3,4),(0,0,1.6),2.2,330),((4.5,-5,5.5),(0,0,1.6),2.0,260),((0,-8,1.0),(0,0,1.6),1.2,60),((0,1,8),(0,0,1),3,200)): area(loc,to,sz,p,(1,.95,.86))
def prof(R,T_,Wd,n=14):
    """closed ring cross-section (radius, axial): domed outside, flat inside"""
    o=[]; 
    for i in range(n+1): a=math.pi*i/n-math.pi/2; o.append((R-T_*.45+T_*.45*math.cos(a)**.7 if math.cos(a)>0 else R-T_*.45,Wd/2*math.sin(a)))
    return o+[(R-T_*.94,Wd/2*.98),(R-T_,Wd/2*.90),(R-T_,-Wd/2*.90),(R-T_*.94,-Wd/2*.98)]
def arc(a0,a1,R,T_,Wd,m,par,beads=True,carve=True,off=0):
    """slice of the ring, angles in degrees clockwise from top; ring plane = xz, axis = y"""
    pr_=prof(R,T_,Wd); full_=abs(a1-a0)>=359.9; N=max(12,int(abs(a1-a0)*1.1)); V=[]; F=[]; k=len(pr_)
    for i in range(N+(0 if full_ else 1)):
        a=math.radians(a0+(a1-a0)*i/N)
        for r,y in pr_: V.append((r*math.sin(a),y,r*math.cos(a)))
    M=N if full_ else N+1
    for i in range(N):
        for j in range(k): F.append((i*k+j,i*k+(j+1)%k,((i+1)%M)*k+(j+1)%k,((i+1)%M)*k+j))
    if not full_: F+=[tuple(range(k))[::-1],tuple((M-1)*k+j for j in range(k))]
    me=bpy.data.meshes.new('arc'); me.from_pydata(V,[],F); me.materials.append(m); o=put(me,(0,0,0)); [setattr(f,'use_smooth',len(f.vertices)==4) for f in me.polygons]; o.parent=par
    mid=math.radians((a0+a1)/2); o.location=(off*math.sin(mid),0,off*math.cos(mid)); ob=[o]
    if beads:
        n=int(abs(a1-a0)/3.0); bv=[]; bf=[]; sp=[(math.sin(t)*math.cos(p),math.sin(t)*math.sin(p),math.cos(t)) for t in np.linspace(0,math.pi,7) for p in np.linspace(0,2*math.pi,10,endpoint=False)]
        def ball_(c,r):
            b=len(bv); bv.extend((c[0]+x*r,c[1]+y*r,c[2]+z*r) for x,y,z in sp); bf.extend((b+i*10+j,b+(i+1)*10+j,b+(i+1)*10+(j+1)%10,b+i*10+(j+1)%10) for i in range(6) for j in range(10))
        for i in range(n):
            a=math.radians(a0+(a1-a0)*(i+.5)/n)
            for y in(-Wd*.455,Wd*.455): rr_=R-T_*.42; ball_((rr_*math.sin(a),y,rr_*math.cos(a)),Wd*.052)
            if carve and i%2==0:
                a=math.radians(a0+(a1-a0)*(i+1)/n)
                if a0+(a1-a0)*(i+1)/n<a1-1:
                    for q in range(6): t=q*math.pi/3; da=math.cos(t)*.13*Wd/R; ball_(((R-.012)*math.sin(a+da),math.sin(t)*.13*Wd,(R-.012)*math.cos(a+da)),Wd*.062)
                    ball_(((R+.004)*math.sin(a),0,(R+.004)*math.cos(a)),Wd*.055)
        me=bpy.data.meshes.new('bd'); me.from_pydata(bv,[],bf); me.polygons.foreach_set('use_smooth',[True]*len(bf)); me.materials.append(m); b=put(me,o.location); b.parent=par; ob.append(b)
    return ob
def root(loc,rot): r=bpy.data.objects.new('r',None); bpy.context.collection.objects.link(r); r.location=loc; r.rotation_euler=[math.radians(v) for v in rot]; bpy.context.view_layer.update(); return r
def tagobj(lines,loc,rot,sc,col=(246,234,210)):
    def p(c,W,H):
        c.clear(skia.Color(*col))
        for s,y,z,cc in lines: ctext(c,s,W/2,H*y,W*z,skia.Color(*cc),W*.84)
    return group(tag(p,1.75,2.6),loc,rot,sc)
IN=(38,26,20); RD=(170,20,26)
def r1():
    s=stage((.012,.085,.062),(.12,0,1.72),10.6,11,kp=1500); lights(); au=gold(); R=1.55; r=root((-.10,0,R+.02),(0,0,33)); arc(0,360,R,.24,.95,au,r)
    a=r.matrix_world@Vector((R*.55,-.55,-R*.10)); tagobj((('TOTAL BILL',.34,.17,IN),('₹1,00,000',.56,.36,RD)),(1.36,-1.35,1.06),(82,6,-12),.78)
    cfg(64); save('r1'); go('r1')
def r2():
    s=stage((.075,.018,.055),(.12,0,2.02),10.4,9,kp=1500); lights(); au=gold(); mk=mat('mk',(.62,.66,.72),.32,1); gs=mat('gs',(.55,.012,.02),.28); R=1.62; r=root((0,0,R+.42),(0,0,20)); g0=.867*360; m0=.104*360; st=52
    arc(st+m0+10.5,st+360,R,.34,.85,au,r); a=arc(st,st+m0,R,.34,.85,mk,r,off=.42); b=arc(st+m0,st+m0+10.5,R,.34,.85,gs,r,off=.62,carve=False)
    for n,ang,rad in(('g',250,R),('m',st+m0/2,R+.42),('t',st+m0+5.2,R+.62)): t=math.radians(ang); mark(n,r.matrix_world@Vector((rad*math.sin(t),-.42,rad*math.cos(t))))
    cfg(64); save('r2'); go('r2')
def r3():
    s=stage((.70,.55,.36),(0,0,1.95),11.3,10,kp=900); lights(); br=gold((.80,.50,.17),.28); au=gold(); dk=mat('dk',(.05,.035,.03),.4)
    me=lathe([(0,0),(.95,0),(.95,.10),(.80,.16),(.28,.24),(.13,.36),(.085,.6),(.085,3.55),(.14,3.62),(.14,3.80),(.05,3.92),(0,4.05)]); me.materials.append(br); put(me,(0,.3,0)); H=3.70; L=1.68; tilt=math.radians(0)
    tube([(-L,.3,H-.02,.55),(-L*.5,.3,H+.05,.9),(0,.3,H+.02,1.25),(L*.5,.3,H+.05,.9),(L,.3,H-.02,.55)],.075,br)
    for sg in(-1,1):
        x=sg*L; pz=1.30; pm=lathe([(0,0),(.55,.02),(.92,.13),(1.0,.22),(1.03,.22),(.95,.10),(.56,-.03),(0,-.05)]); pm.materials.append(br); put(pm,(x,.3,pz))
        for q in range(3): t=math.radians(90+120*q); tube([(x,.3,H-.06),(x+.98*math.cos(t),.3+.98*math.sin(t),pz+.21)],.014,br)
    r=root((-L,.3,1.30+.62),(0,0,34)); arc(0,360,.60,.10,.38,au,r)
    w=lathe([(0,0),(.46,0),(.48,.03),(.48,.62),(.44,.68),(.16,.72),(.12,.80),(.19,.92),(.17,1.02),(0,1.06)]); w.materials.append(gold((.55,.36,.14),.33)); put(w,(L,.3,1.31)); mark('w',(L,-.20,1.66)); mark('ring',(-L,.3,2.5))
    tagobj((('MAKING',.36,.24,IN),('₹10,402',.60,.29,RD)),(-.72,-1.65,.62),(76,-10,10),.52); tagobj((('GST',.36,.30,IN),('₹2,913',.60,.29,RD)),(.62,-1.75,.60),(76,12,-9),.50)
    cfg(64); save('r3'); go('r3')
globals()[W_]()
