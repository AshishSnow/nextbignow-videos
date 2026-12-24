from b3d import *
Q=len(sys.argv)>1; s=reset(1920 if Q else 960,1080 if Q else 540,128 if Q else 28)
put(coin(),(1.35,.45,1.98),(80,0,-8),1.32); b=biscuit('s',res=900); put(b,(-1.0,-.95,.42),(70,0,14),.42); floor()
crumbs(16,-.6,-1.5,.5,.18,sm=(.012,.04))
cam((0,-9.5,1.7),(0,0,1.75),46)
area((-4,-5,6),(0,0,1.5),2.4,900,(1,.95,.88)); area((6,-4,3),(0,0,1.5),4,350); area((0,-7,.5),(1,0,2),5,120,(1,.8,.6)); area((1,5,6),(0,0,1.5),3,900)
render('/home/claude/studio/projects/parleg/t3d/c_%s.png'%('f' if Q else 't'))
