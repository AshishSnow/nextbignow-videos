import sys; sys.path.insert(0,'/home/claude/studio/projects/91-chai')
import k91 as K, numpy as np, cairo, math
from PIL import Image, ImageDraw, ImageFont
W,H=1080,1920; T=0.0
fr=np.full((H,W,3),255,np.uint8)
s,c=K.layer()
# props
K.glass(c,540,1130,1.55,T,'happy',steam_k=1.0)
c.save(); c.translate(540,1130); c.scale(1.55,1.55); K.ink(c,'F2C14E',T,[(-80,-60),(80,-60),(70,135),(-70,135)],901,0,amp=.6); c.restore()
K.face2(c,540,1176,1.4,'happy',T)
K.comp(fr,s)
im=Image.fromarray(fr); d=ImageDraw.Draw(im)
Y=(232,176,0)
d.rounded_rectangle((18,18,W-18,H-18),radius=36,outline=Y,width=14)
f=lambda n,sz: ImageFont.truetype(f'/home/claude/studio/fonts/doc/{n}',sz,layout_engine=ImageFont.Layout.RAQM)
def ctext(y,parts,font):
    tw=sum(d.textlength(t,font=font) for t,_ in parts); x=(W-tw)/2
    for t,col in parts: d.text((x,y),t,font=font,fill=col); x+=d.textlength(t,font=font)
ctext(130,[('Dietocare',(20,20,20))],f('anek-latin-800.ttf',46))
d.line((470,192,610,192),fill=Y,width=5)
ctext(330,[('सर्दी-ज़ुकाम? ',(20,20,20)),('रात',(200,30,30)),(' को',(20,20,20))],f('nsd-900.ttf',96))
ctext(470,[('बस ये एक कप पी लो',(20,20,20))],f('nsd-900.ttf',96))
d.rounded_rectangle((300,640,780,720),radius=40,fill=(200,30,30)); ctext(648,[('हल्दी वाला दूध',(255,255,255))],f('nsd-800.ttf',52))
ctext(1470,[('हल्दी ',(20,20,20)),('+ काली मिर्च',(200,30,30))],f('nsd-600.ttf',46))
im.save('/home/claude/outputs/dietocare_style_frame.jpg',quality=93)
