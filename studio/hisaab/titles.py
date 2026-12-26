import subprocess
from PIL import Image
N='fonts/node_modules/@fontsource/poppins/files/poppins-'; fs=''.join(f"@font-face{{font-family:P;src:url({N}{s}-{w}-normal.woff2);unicode-range:{u};font-weight:{w}}}\n" for w in(300,400,700) for s,u in(('devanagari','U+0900-097F,U+200C-200D,U+25CC'),('latin','U+0000-00FF,U+2000-206F,U+20B9')))
L=[('e1',700,'नौकरी के साथ'),('e3',700,'पहले ये हिसाब देखो'),('d1',300,'नौकरी के साथ'),('d2',700,'Business?'),('d3',400,'पहले ये हिसाब देखो'),('a1',300,'₹15 की चाय में'),('a2',700,'तुम्हारा कितना?'),('b1',300,'₹350 का order'),('b2',700,'हाथ में कितना?'),('c1',300,'नौकरी छोड़ने से पहले'),('c2',700,'ये number निकालो')]
open('tt.html','w').write(f"<!DOCTYPE html><meta charset=utf-8><style>{fs}body{{margin:0;font-family:P;color:#fff}}div{{height:300px;line-height:300px;font-size:160px;white-space:nowrap;padding-left:20px}}</style>"+''.join(f"<div style='font-weight:{w}'>{s}</div>" for _,w,s in L))
subprocess.run(['google-chrome','--headless=new','--no-sandbox','--allow-file-access-from-files','--hide-scrollbars','--default-background-color=00000000',f'--window-size=2200,{300*len(L)}','--virtual-time-budget=4000','--screenshot=/tmp/tt.png','file:///home/claude/studio/projects/hisaab/tt.html'],capture_output=True)
im=Image.open('/tmp/tt.png').convert('RGBA')
for i,(n,_,_) in enumerate(L): q=im.crop((0,300*i,2200,300*i+300)); b=q.getbbox(); q.crop((b[0],0,b[2],300)).save(f'o/tt_{n}.png'); print(n,b)
