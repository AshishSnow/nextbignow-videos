from b3d import *
Q=len(sys.argv)>1; s=reset(1920 if Q else 960,1080 if Q else 540,64 if Q else 20)
me=biscuit('h',brk=lambda X,Y:(.62-X)*1.0+.13*np.sin(Y*3.4+.6),res=1700)
put(me,(-.92,0,.02),(76,-7,-10),1.42); m2=biscuit('p',brk=lambda X,Y:.42-np.hypot((X-.9)*1.0,Y-.45),res=1300,seed=9); m3=biscuit('q',brk=lambda X,Y:.27-np.hypot(X-1.0,Y+.45),res=1300,seed=19)
def chunk(me,c,loc,rot,sc):
    o=put(me,loc,rot,sc); 
    me.transform(__import__('mathutils').Matrix.Translation((-c[0],-c[1],0))); return o
chunk(m2,(.9,.45),(1.25,-.6,1.52),(60,30,25),.8); chunk(m3,(1.0,-.45),(1.15,-.9,-1.22),(80,-40,60),.85); 
o=put(m3,(2.7,-.2,1.6),(40,70,10),.6)
r=np.random.default_rng(4); cm=mat('cr',(.70,.33,.08),.75); 
for i in range(46):
    a=r.random()**.7; z=.016+.07*r.random()**3; bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=z,location=(.55+3.0*a+r.normal()*.1,-.6+r.normal()*.5,(1 if r.random()<.5 else -1)*(.35+1.35*a+.2*r.normal())))
    for v in bpy.context.object.data.vertices: v.co*=r.uniform(.6,1.3)
    bpy.context.object.data.materials.append(cm)
cam((0,-9,.3),(.35,0,.02),50)
area((-4.5,-3.5,5),(0,0,0),1.8,620,(1,.93,.82)); area((5,-5,1),(0,0,0),4,170,(1,.95,.9)); area((2,4,4),(0,0,0),2,900,(1,.85,.6))
render('/home/claude/studio/projects/parleg/t3d/a_%s.png'%('f' if Q else 't'))
