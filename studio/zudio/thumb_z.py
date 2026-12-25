import sys; sys.path.insert(0,'/home/claude/studio/projects/parleg'); import os; os.chdir('/home/claude/studio/projects/parleg')
from thumb_p2 import *
import cv2
D='/home/claude/studio/projects/zudio/'; n=sys.argv[1]
s=skia.Surface(W,H); c=s.getCanvas(); rad(c,1250,520,1450,[(214,110,255),(128,28,232),(48,0,120)],[0,.5,1])
i=cv2.imread(D+f't3d/s/cover_{n}.png',-1); i=cv2.resize(i,(1920,1080)); cv2.imwrite('/tmp/cv.png',i); c.drawImage(layer('/tmp/cv.png'),0,0)
word(c,'KYA',70,430,480,(255,255,255),ol=24); word(c,'HATAYA?',70,820,800,(255,226,20),ol=24); badge(c,48,936,1.0)
im=s.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[:,:,:3]; cv2.imwrite(D+'Zudio-Cover.jpg',im,[cv2.IMWRITE_JPEG_QUALITY,94])
t=np.full((240,520,3),15,np.uint8); t[20:220,10:366]=cv2.resize(im,(356,200),interpolation=cv2.INTER_AREA); t[20:88,385:505]=cv2.resize(im,(120,68),interpolation=cv2.INTER_AREA); cv2.imwrite(D+'t3d/small.png',t)
