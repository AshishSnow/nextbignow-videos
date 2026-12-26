import sys,os; DR='d' in sys.argv; sys.argv=['emi.py','none']+(['d'] if DR else [])
src=open('/home/claude/studio/projects/ring/ring.py').read()
src=src[:src.index('globals()[W_]()')].replace("W_=sys.argv[1]","W_=''").replace("sys.argv=['emi.py','none']+(['d'] if DR else [])","pass").replace("DR='d' in sys.argv;","")
exec(src)
s=reset(1080,1080,64); s.render.film_transparent=True; c=s.cycles; c.samples=16 if DR else 72; c.use_adaptive_sampling=False; c.max_bounces=12; c.transmission_bounces=10; s.render.resolution_x=s.render.resolution_y=1080; s.render.resolution_percentage=40 if DR else 100
d=bpy.data.cameras.new('c'); d.lens=70; o=bpy.data.objects.new('c',d); bpy.context.collection.objects.link(o); t=Vector((.15,0,1.45)); e=math.radians(13); D=9.6; o.location=t+Vector((0,-D*math.cos(e),D*math.sin(e))); o.rotation_euler=(t-o.location).to_track_quat('-Z','Y').to_euler(); s.camera=o
bpy.ops.mesh.primitive_plane_add(size=40); bpy.context.object.is_shadow_catcher=True
area((-4,-4,6),(0,0,1.2),2.0,560,(1,.95,.88)); area((5,-3,4),(0,0,1.5),2.5,380); area((0,5,5),(0,0,1.5),4,420,(1,.85,.65)); area((-3,-6,1.5),(0,0,1.5),1,90)
gl=bpy.data.materials.new('gl'); gl.use_nodes=True; b=gl.node_tree.nodes['Principled BSDF']; b.inputs['Transmission Weight'].default_value=1; b.inputs['Roughness'].default_value=.02; b.inputs['IOR'].default_value=1.45; b.inputs['Base Color'].default_value=(.97,1,.99,1)
gx=-.75
g=lathe([(0,0),(.70,0),(.74,.05),(.76,.3),(.80,1.2),(.98,2.75),(1.0,2.80),(.95,2.80),(.76,1.25),(.71,.34),(.68,.24),(0,.24)]); g.materials.append(gl)
# fluted lower body
for v in g.vertices:
    x,y,z=v.co; r=math.hypot(x,y)
    if r>.73 and .1<z<1.9 and r>.72+.0: a=math.atan2(y,x); k=1+.03*abs(math.cos(a*7))*min(1,(1.9-z)/.5); v.co.x*=k; v.co.y*=k
put(g,(gx,0,0))
ch=mat('ch',(.40,.135,.035),.3); f=lathe([(0,.235),(.685,.235),(.725,.35),(.775,1.25),(.935,2.42),(.90,2.45),(0,2.45)]); f.materials.append(ch); put(f,(gx,0,0))
fo=mat('fo',(.62,.32,.13),.5); r=np.random.default_rng(3)
for i in range(60):
    a=r.uniform(0,6.283); q=.89*r.uniform(.82,1) if i<48 else r.uniform(0,.8); rr=r.uniform(.02,.06); bpy.ops.mesh.primitive_uv_sphere_add(radius=rr,segments=16,ring_count=10,location=(gx+q*math.cos(a),q*math.sin(a),2.45)); bo=bpy.context.object; bo.scale.z=.6; bo.data.materials.append(fo); bpy.ops.object.shade_smooth()
m=coinmat()
for x,y,n in((1.0,.25,9),(1.95,.1,5),(1.45,-.85,2)):
    for i in range(n): coin3((x+r.uniform(-.03,.03),y+r.uniform(-.03,.03),.045+i*.09),(0,0,r.uniform(0,360)),m,.46)
coin3((.55,-1.15,.42),(78,0,-22),m,.46)
IN2=(38,26,20)
tagobj((('EK CHAI',.34,.20,IN2),('₹15',.58,.44,(190,16,22))),(1.42,.0,2.15),(84,-7,-10),.72,(226,206,168))
s.render.filepath=os.path.abspath('chai.png'); bpy.ops.render.render(write_still=True)
