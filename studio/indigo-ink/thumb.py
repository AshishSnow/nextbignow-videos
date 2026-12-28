import sys; src=open('film.py').read().split("if __name__=='__main__'")[0]; exec(src)
out=airsky(0,'day',21,0); fly(out,'jetair',CW*.60,CH*.655,1.18,0,2); puffs(out,CW*.98,CH*.62,0,5,40,2,1.,(255,255,255),.8)
im=cv2.resize(out,(W,H),interpolation=cv2.INTER_AREA); im=cv2.multiply(im,EDG,scale=1/255); im=cv2.blendLinear(im,WHT,EM,EM1); im=cv2.multiply(im,PAP,scale=1/255); a,s,c=sk(im)
def paper_(x,y,w,h,r,f):
    c.save(); c.translate(x,y); c.rotate(r); R=skia.Rect.MakeXYWH(-w/2,-h/2,w,h); c.drawRect(R.makeOffset(8,14),skia.Paint(AntiAlias=True,Color=skia.Color(60,40,80,120),MaskFilter=BL(10))); c.drawRect(R,P(CRM)); p=P(INK); p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(6); c.drawRect(R,p); f(); c.restore()
def title(): tt(c,'1a',0,-68,104,INK); tt(c,'1b',0,144,176,ORG)
paper_(960,256,1330,390,-1.2,title)
QS=1
c.save(); c.translate(1560,850); c.rotate(7); T=skia.Path(); [T.moveTo(*p) if i==0 else T.lineTo(*p) for i,p in enumerate(((-250,-20),(-180,-120),(260,-120),(260,120),(-180,120),(-250,20)))]; T.close(); c.save(); c.translate(8,14); c.drawPath(T,skia.Paint(AntiAlias=True,Color=skia.Color(60,40,80,130),MaskFilter=BL(10))); c.restore(); c.drawPath(T,P((255,196,60))); p=P(INK); p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(7); c.drawPath(T,p); c.drawCircle(-200,-66,0,p); c.drawCircle(-196,0,17,P(CRM)); c.drawCircle(-196,0,17,p); pth=skia.Path(); pth.moveTo(-196,0); pth.cubicTo(-240,-90,-330,-150,-400,-120); c.drawPath(pth,p)
for t,y,z in(('SOLD',22,142),('IndiGo ne becha',88,44)):
    f=F('Bold',z); w=f.measureText(t); c.drawString(t,40-w/2,y,f,P(ORG if z>90 else INK))
c.restore(); f=F('Bold',30); t='OOPS MY BUSINESS'; w=f.measureText(t); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(70,960,w+50,58),29,29),P(INK)); c.drawString(t,95,1000,f,P(CRM)); s.flushAndSubmit()
cv2.imwrite('IndiGo-Watercolour-Thumbnail.jpg',cv2.cvtColor(a,cv2.COLOR_RGBA2BGR),[1,94])
