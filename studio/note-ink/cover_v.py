"""vertical Instagram cover 1080x1920; everything important inside the 3:4 grid crop (y 240-1680)"""
from toon import *; import toon,cv2,numpy as np
W,H=1080,1920; S=skia.Surface(W,H); c=S.getCanvas(); use(c); toon.c=c
c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,240),(0,1500)],[C((18,58,84)),C((46,122,140)),C((246,206,140)),C((255,232,180))],[0,.40,.80,1])))
for x,w,n,k,co in((-70,230,17,.40,2),(200,210,12,.45,2),(470,200,14,.46,2),(720,210,12,.44,2),(930,230,18,.40,2)): tower(x,1700,w,n,k,48,co,42,6)
for x,w,n,k,co in((-110,300,13,.16,2),(830,330,11,.16,2)): tower(x,1900,w,n,k,56,co,50,7)
bx,by=800,1085; sun(bx,by,560,(255,246,200),255)
for i in range(16): a=i*math.pi/8+.1; c.drawLine(bx+235*math.cos(a),by+185*math.sin(a),bx+(320+(i%2)*46)*math.cos(a),by+(262+(i%2)*34)*math.sin(a),ln(13,(255,252,226),235))
for x,y,r,s,k in((90,850,-18,.9,.15),(990,810,18,.8,.2),(560,880,12,.6,.3)): note(x,y,r,s,k)
# chacha's arm and the one bread
limb([(1160,1560),(1050,1400),(930,1160)],96,(70,132,196),11)
def cash():
    for x,y,r in((-190,1120,4),(0,1130,-5),(190,1118,6),(-100,1060,-6),(100,1066,5),(0,1000,-3)): bundle(x,y,r,1.05)
person('raju',372,2050,1.06,1.1,eyes='big',look=(.85,-.25),brow=-.8,mouth='drool',hands=((-230,1085),(240,1075)),legs=False,front=cash,blink=False,sweat=True,tilt=-2)
c.save(); c.translate(bx,by); c.scale(1.02,1.02); bread(0,0,1.,-9); c.restore()
c.save(); c.translate(0,35); SK=(244,190,142); shp(sm([(880,1140),(940,1106),(984,1130),(990,1200),(944,1240),(892,1218)]),SK,10,-12,-8); [shp(sm([(x-22,1146),(x-15,1098),(x+14,1096),(x+20,1148),(x,1166)]),SK,8,-5,-4) for x in(896,940)]
c.drawPath(sm([(760,1140),(742,1180),(752,1222)],False),ln(8)); c.save(); c.translate(836,1300); c.rotate(-7); c.scale(1.12,1.12); shp(poly((-190,0),(-130,-74),(190,-74),(190,74),(-130,74)),(226,50,44),11,-10,-10); c.drawCircle(-138,0,15,FL((250,247,238))); c.drawCircle(-138,0,15,ln(7)); i=cv2.imread('o/tt_u3.png',-1)[...,3]; z=.45; q=skia.Image.fromarray(np.dstack([np.full(i.shape+(3,),255,np.uint8),i]).copy(),skia.kRGBA_8888_ColorType,skia.kUnpremul_AlphaType); c.drawImageRect(q,skia.Rect.MakeXYWH(-112,-68,i.shape[1]*z,300*z),skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)); c.restore()
c.restore()
for x,y,r in((60,1850,-6),(330,1880,4),(620,1860,-4),(900,1870,6)): bundle(x,y,r,1.3)
c.drawRect(skia.Rect.MakeWH(W,840),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,240),(0,840)],[C((10,24,40),225),C((10,24,40),0)])))
for n,y,mw,mh,col in(('u1',585,900,215,(255,255,255)),('u2',862,580,235,(255,214,40))):
    i=cv2.imread(f'o/tt_{n}.png',-1)[...,3]; h=min(mh,mw/i.shape[1]*160); word(n,W/2-i.shape[1]*h/160/2,y,h,col,22)
f=F('Bold',30); s='OOPS MY BUSINESS'; w=f.measureText(s); c.drawRRect(skia.RRect.MakeRectXY(R(W/2-w/2-24,1618,w+48,52),26,26),FL(IN)); c.drawString(s,W/2-w/2,1655,f,FL((253,247,230)))
S.flushAndSubmit(); a=S.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[...,:3][...,::-1]; cv2.imwrite('Note-Instagram-Cover.jpg',a,[1,95])
g=a[240:1680].copy(); g=cv2.resize(g,(720,960),interpolation=cv2.INTER_AREA); cv2.imwrite('chk/cv.jpg',np.hstack([cv2.resize(a,(540,960),interpolation=cv2.INTER_AREA),g]))
