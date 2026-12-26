"""3D plates and short action sequences for the EMI reel. seq.py <what> [d] [from to step]"""
import sys,os,time
W_=sys.argv[1]; AR=sys.argv[2:]; sys.argv=['emi.py','none']+(['d'] if 'd' in AR else [])
src=open('/home/claude/studio/projects/metaphor/emi.py').read(); exec(src[:src.index('globals()[A]()')])
OUT='/home/claude/studio/projects/metaphor/'+('d/' if 'd' in AR else 'q/'); os.makedirs(OUT,exist_ok=True); nums=[int(a) for a in AR if a.isdigit()]; F0,F1,ST=(nums+[0,9999,1][len(nums):])[:3]
def cfg(sp,scale=1): s=bpy.context.scene; s.cycles.samples=sp; s.cycles.use_adaptive_sampling=False; s.render.use_persistent_data=True; s.cycles.denoising_prefilter='FAST'; s.cycles.denoising_quality='BALANCED'; s.render.image_settings.compression=30; s.cycles.max_bounces=4; s.render.resolution_percentage=int(100*scale)
def go(n):
    f=OUT+n+'.png'; t=time.time(); bpy.context.scene.render.filepath=f; bpy.ops.render.render(write_still=True); print(n,bpy.context.scene.cycles.samples,round(time.time()-t,1),flush=True)
def border(x0,y0,x1,y1): r=bpy.context.scene.render; r.use_border=True; r.use_crop_to_border=True; r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=x0/1080,x1/1080,1-y1/1920,1-y0/1920
eo=lambda x:1-(1-min(1,max(0,x)))**3
def eio(x): x=min(1,max(0,x)); return x*x*(3-2*x)
TXT=(('NO',.215,.22),('COST',.50,.37),('EMI',.785,.22))
NS=10
NL=10; LEN=1.735
def rope(a,b,slack=None):
    """constant-length chain between two points, resting on the floor when loose"""
    a,b=Vector(a),Vector(b); d=(b-a).length
    def path(k):
        o=[]
        for i in range(61):
            t=i/60; p=a.lerp(b,t); s=math.sin(math.pi*t)**.8 if 0<t<1 else 0; p=p+Vector((0,-k*s,0)); p.z=max(.075,p.z-k*1.5*s) if k>0 else p.z; o.append(p)
        return o
    ln=lambda P:sum((q-p).length for p,q in zip(P,P[1:]))
    lo,hi=0,3
    if d>=LEN: return path(0)
    for _ in range(26): m=(lo+hi)/2; lo,hi=(m,hi) if ln(path(m))<LEN else (lo,m)
    return path(lo)
def setlinks(L,P):
    c=[0]; [c.append(c[-1]+(q-p).length) for p,q in zip(P,P[1:])]; n=len(L)
    for i,o in enumerate(L):
        s=c[-1]*(i+.5)/n; j=min(max(min(range(len(c)),key=lambda k:abs(c[k]-s)),1),len(P)-2); f=(s-c[j])/max(1e-6,(c[j+1]-c[j]) if s>=c[j] else (c[j]-c[j-1])); p=P[j].lerp(P[j+1],f) if f>=0 else P[j].lerp(P[j-1],-f); t=(P[j+1]-P[j-1]).normalized(); o.location=p; o.rotation_quaternion=t.to_track_quat('X','Z')@Quaternion((1,0,0),math.radians(90*(i%2)+20))
def hookset():
    s=stage((.36,.17,.085),(.05,0,2.0),12.2,14); ph=phone((-1.02,.2,2.0),(-6,-9,17),3.7,.32); R=1.02; bl=(1.28,-.75,R); cam=s.camera.location; ir=ball(bl,R,TXT,Vector(cam)-Vector(bl)+Vector((0,0,-2.2)))
    rg=torus((0,-.26,-1.53),Quaternion((0,0,1),math.pi/2)@Quaternion((1,0,0),math.pi/2),.13,.045,ir); rg.parent=ph
    b=Vector((bl[0]-R*.86,bl[1]-R*.50,bl[2]-R*.58)); torus((bl[0]-R*.80,bl[1]-R*.42,bl[2]-R*.52),Quaternion((0,0,1),.9)@Quaternion((1,0,0),1.2),.15,.05,ir)
    L=[torus((0,0,0),Quaternion(),.13,.042,ir,(1.42,.92,1)) for _ in range(NL)]
    def pose(x,lean,hop=0,yaw=17,y=.2,tilt=-6):
        ph.rotation_euler=[math.radians(v) for v in(tilt,lean,yaw)]; ph.location=(x,y,0); bpy.context.view_layer.update(); lo=min((ph.matrix_world@Vector((sx*.90,sy*.1,-1.85))).z for sx in(-1,1) for sy in(-1,1)); ph.location.z=.02-lo+hop; bpy.context.view_layer.update(); return ph.matrix_world@Vector((0,-.38,-1.60))
    return ph,L,b,pose
def key(t,ks):
    for (t0,v0),(t1,v1) in zip(ks,ks[1:]):
        if t<=t1: u=eio((t-t0)/(t1-t0)); return v0+(v1-v0)*u
    return ks[-1][1]
def tugpose(f):
    x=key(f,((0,-1.02),(7,-1.36),(11,-1.36),(18,-1.62),(32,-1.66),(38,-1.10),(46,-1.0),(56,-1.02))); lean=key(f,((0,-9),(5,-15),(9,-7),(16,-20),(32,-24),(37,5),(43,-13),(49,-7),(56,-9))); hop=.26*max(0,math.sin(math.pi*min(1,f/8))) if f<8 else .30*max(0,math.sin(math.pi*(f-10)/8)) if 10<f<18 else .10*max(0,math.sin(math.pi*(f-33)/6)) if 33<f<39 else 0
    if 19<=f<=32: x+=.022*math.sin(f*2.3); lean+=1.0*math.sin(f*1.9)
    return x,lean,hop
def tug():
    ph,L,b,pose=hookset(); cfg(26)
    print('dist',(pose(*tugpose(0))-b).length,(pose(*tugpose(26))-b).length)
    if 'pl' in AR: bpy.context.scene.cycles.samples=70; setlinks(L,rope(pose(*tugpose(0)),b)); go('hook'); cfg(NS)
    border(20,560,900,1420)
    for f in range(F0,min(F1,56),ST): setlinks(L,rope(pose(*tugpose(f)),b)); go('tug%02d'%f)
def free():
    """link snaps at frame 8, phone jumps free, chain drops"""
    ph,L,b,pose=hookset(); cfg(NS); border(20,420,900,1420); x0,l0,_=-1.66,-24,0; a0=None
    for f in range(F0,min(F1,56),ST):
        if f<8: a=pose(x0-.012*f+.02*math.sin(f*2.3),l0-.5*f); setlinks(L,rope(a,b)); continue_=True
        else:
            q=f-8; hop=.95*math.sin(math.pi*min(1,q/15)) if q<15 else .42*abs(math.sin(math.pi*(q-15)/11)) ; x=key(q,((0,-1.76),(15,-.95),(48,-.95))); lean=key(q,((0,-28),(8,14),(15,-6),(20,6),(26,-6),(31,6),(37,-6),(42,6),(48,-6))); a=pose(x,lean,hop,yaw=key(q,((0,17),(15,10),(48,10)))); u=eio(q/9); e=Vector((-1.7,-1.5,.35)).lerp(Vector((-1.05,-1.95,.075)),u); e.z=max(.075,.42*(1-(q/7)**2)) if q<7 else .075+.05*abs(math.sin((q-7)*.7))*math.exp(-(q-7)*.35)
            P=rope(e,b); setlinks(L[2:],P)
            for i in(0,1):
                o=L[i]; o.location=(-1.55-.10*i-min(1,q/14)*(.35+.3*i),-1.1-min(1,q/14)*(.45-.5*i),max(.06,.5+.16*q-.0225*q*q-i*.1)); o.rotation_quaternion=Quaternion((1,.3*i,.2),(.5*min(q,18))+i)@Quaternion((1,0,0),1.57*(1-min(1,q/18)))
        go('free%02d'%f)
def split():
    s=stage((.62,.50,.34),(0,0,1.75),11.6,17,kp=1050); R=1.62; c=Vector((0,0,R)); cam=s.camera.location; tmp=ball((0,0,-50),R*.999,TXT,(0,0,1)); em=[o for o in bpy.data.objects if o.name.startswith('e') and o.type=='EMPTY'][-1]; em.location=c; em.rotation_euler=(Vector(cam)-c+Vector((0,0,-1.6))).to_track_quat('Z','Y').to_euler(); ir=tmp; pl=iron()
    red=mat('by',(.40,.008,.010),.42); gst=mat('gs',(.80,.33,.015),.38); fee=mat('fe',(.90,.86,.76),.42); lay=(('IRON',1.0,.90,pl),('BYAJ',.90,.50,red),('GST',.50,.28,gst),('FEE',.28,0,fee)); th=np.linspace(0,math.pi,90); fr=-math.pi/2; obs=[]
    torus(c+Vector((0,.25,R+.10)),Quaternion((1,0,0),math.pi/2),.24,.075,pl); chain([c+Vector((.05,.3,R+.3)),(.9,.9,2.9),(2.0,1.2,1.4),(3.0,.6,.1),(4.4,-.4,.1)],22,pl,.15,.05)
    def build(seg):
        for o in obs: bpy.data.objects.remove(o)
        obs.clear(); ph_=np.linspace(fr+seg,fr+2*math.pi-seg,200); V=[(R*math.sin(t)*math.cos(p),R*math.sin(t)*math.sin(p),R*math.cos(t)) for t in th for p in ph_]; n=len(ph_); F=[(i*n+j,(i+1)*n+j,(i+1)*n+j+1,i*n+j+1) for i in range(len(th)-1) for j in range(n-1)]; me=bpy.data.meshes.new('o'); me.from_pydata(V,[],F); me.polygons.foreach_set('use_smooth',[True]*len(F)); me.materials.append(ir); obs.append(put(me,c))
        if seg<.01: return
        for nm,r1,r0,m in lay:
            for sg in(1,-1): p=fr+sg*seg; V=[(r*R*math.sin(t)*math.cos(p),r*R*math.sin(t)*math.sin(p),r*R*math.cos(t)) for t in th for r in(r0,r1)]; F=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(th)-1)]; me=bpy.data.meshes.new('f'); me.from_pydata(V,[],F); me.materials.append(m); o=put(me,c); so=o.modifiers.new('s','SOLIDIFY'); so.thickness=.03; so.offset=0; obs.append(o)
    cfg(64)
    if 'p' in AR or not nums:
        build(0); go('ballc'); build(math.radians(60)); go('ballo'); g=red.node_tree.nodes['Principled BSDF']; g.inputs['Base Color'].default_value=(.055,.17,.075,1); go('ballg'); g.inputs['Base Color'].default_value=(.40,.008,.010,1)
    if 'p' in AR: return
    cfg(NS); border(270,640,810,1270)
    for f in range(F0,min(F1,22),ST): build(math.radians(60)*(eio(f/21)*.85+eo(f/21)*.15)+.001); go('split%02d'%f)
def road():
    s=stage((.30,.34,.27),(0,0,0),15.6,58,key=(-6,2,11),kp=1700,Y0=26); cfg(56,1.5); s.camera.data.lens=60; ph=phone((-.1,3.55,.16),(-90,0,8),2.9,.28); ir=iron(); R=.78; bl=(.05,-3.62,R); 
    a=ph.matrix_world@Vector((0,-.05,-1.5)); go('road0'); n0=set(bpy.data.objects); ball(bl,R,TXT,Vector(s.camera.location)-Vector(bl)); L=chain([a,(-1.0,1.55,.12),(-1.75,.75,.12),(-.9,.05,.12),(.55,.35,.12),(1.7,-.2,.12),(1.45,-1.35,.12),(.1,-1.35,.12),(-1.25,-1.65,.12),(-1.2,-2.7,.12),(-.62,-3.2,.35)],24,ir,.20,.062,8); go('road1')
    for i in range(24): mark('l%d'%i,L[i])
    mark('ball',bl); bpy.context.view_layer.update(); json.dump({k:(lambda v:(v.x*1080,(1-v.y)*1920))(wv(s,s.camera,Vector(p))) for k,p in P.items()},open(OUT+'road.json','w'))
def props():
    """transparent sprites + empty sets"""
    if 'x' not in AR: s=stage((.36,.17,.085),(0,0,2.0),12.2,14); cfg(48); go('set_t')
    if 'x' not in AR: s=stage((.42,.13,.10),(0,0,2.0),12.2,14); cfg(48); go('set_r')
    def spr(n,w,h,fn):
        s=reset(w,h,60); s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'; d=bpy.data.cameras.new('c'); d.type='ORTHO'; d.ortho_scale=3.0; o=bpy.data.objects.new('c',d); bpy.context.collection.objects.link(o); o.location=(0,-20,3); o.rotation_euler=(Vector((0,0,0))-o.location).to_track_quat('-Z','Y').to_euler(); s.camera=o; s.world.node_tree.nodes['Background'].inputs[1].default_value=.35; area((-5,-6,7),(0,0,0),2.2,1500,(1,.92,.82)); area((6,-5,2),(0,0,0),4,260,(.85,.92,1)); fn(s); cfg(60); go(n)
    def bl(col,lines,dark):
        def f(s):
            m=ball((0,0,0),1.40,lines,Vector((0,-20,3))); nt=m.node_tree; mx=[n for n in nt.nodes if n.type=='MIX'][0]; mx.inputs[6].default_value=(*col,1); mx.inputs[7].default_value=(*dark,1); b=nt.nodes['Principled BSDF']; [nt.links.remove(l) for l in list(b.inputs['Metallic'].links)]; b.inputs['Metallic'].default_value=.05
        return f
    spr('b_gst',900,900,bl((.80,.33,.015),(('GST',.27,.23),('₹829',.60,.36)),(.03,.02,.015))); spr('b_fee',900,900,bl((.88,.83,.72),(('BANK',.215,.19),('FEE',.425,.19),('₹235',.71,.31)),(.03,.02,.015)))
    def tg(pf):
        def f(s): group(tag(pf,1.75,2.6),(0,0,0),(90,0,0),1.05)
        return f
    CR=skia.Color(244,232,208); IN=skia.Color(34,24,18); RD=skia.Color(176,24,24)
    def p1(c,W,H): c.clear(CR); ctext(c,'EMI PAR',W/2,H*.32,W*.15,IN); ctext(c,'₹61,064',W/2,H*.52,W*.34,RD,W*.84); ctext(c,'EXAMPLE',W/2,H*.74,W*.10,IN)
    def p2(c,W,H): c.clear(CR); ctext(c,'POORA PAISA',W/2,H*.32,W*.15,IN); ctext(c,'₹ ?',W/2,H*.54,W*.42,skia.Color(24,96,52)); ctext(c,'EK SAATH',W/2,H*.76,W*.10,IN)
    def p3(c,W,H): c.clear(CR); ctext(c,'CASH',W/2,H*.36,W*.26,IN); ctext(c,'DISCOUNT',W/2,H*.58,W*.21,skia.Color(24,96,52))
    for n,p in(('t_cash',p2),)+((('t_emi',p1),('t_disc',p3)) if 'x' not in AR else ()): spr(n,900,900,tg(p))
globals()[W_]()
