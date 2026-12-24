from b3d import *
Q=len(sys.argv)>1; s=reset(1920 if Q else 960,1080 if Q else 540,96 if Q else 20)
ms=[biscuit('s%d'%k,res=1000,seed=k*40) for k in range(3)]; r=np.random.default_rng(2); T=.27
def stack(x,n):
    for i in range(n): put(ms[i%3],(x+r.normal()*.05,r.normal()*.05,.10+i*T),(r.normal()*.6,r.normal()*.6,18+r.normal()*5+(180 if i%2 else 0)))
stack(-2.35,11); stack(2.0,6); floor()
cam((0,-11.5,3.6),(0,0,1.95),46)
area((-5,-5,7),(0,0,1),2,1100,(1,.94,.84)); area((6,-5,3),(0,0,1),4,300); area((0,6,5),(0,0,1.5),3,900,(1,.85,.6))
render('/home/claude/studio/projects/parleg/t3d/b_%s.png'%('f' if Q else 't'))
