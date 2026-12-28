import subprocess
from PIL import Image
N='fonts/node_modules/@fontsource/poppins/files/poppins-'; fs=''.join(f"@font-face{{font-family:P;src:url({N}{s}-{w}-normal.woff2);unicode-range:{u};font-weight:{w}}}\n" for w in(300,400,700) for s,u in(('devanagari','U+0900-097F,U+200C-200D,U+25CC'),('latin','U+0000-00FF,U+2000-206F,U+20B9')))

L=[('1a',300,'IndiGo अपने ही plane'),('1b',700,'बेच क्यों देता है?'),('2a',300,'एक plane का किराया'),('2b',700,'महीने का कितना?'),('3a',300,'IndiGo में सीढ़ी नहीं,'),('3b',700,'ramp क्यों?'),('4a',300,'Same flight, same seat'),('4b',700,'दाम double क्यों?'),('5a',300,'IndiGo ₹100 कमाए,'),('5b',700,'तो बचता कितना है?'),('6a',300,'Flight में ये'),('6b',700,'तुम्हारा हक़ है'),('t1',700,'IndiGo अपने plane'),('t2',700,'बेच क्यों देता है?')]
open('tt.html','w').write(f"<!DOCTYPE html><meta charset=utf-8><style>{fs}body{{margin:0;font-family:P;color:#fff}}div{{height:300px;line-height:300px;font-size:160px;white-space:nowrap;padding-left:20px}}</style>"+''.join(f"<div style='font-weight:{w}'>{s}</div>" for _,w,s in L))
subprocess.run(['google-chrome','--headless=new','--no-sandbox','--allow-file-access-from-files','--hide-scrollbars','--default-background-color=00000000',f'--window-size=2200,{300*len(L)}','--virtual-time-budget=4000','--screenshot=/tmp/tt.png','file:///home/claude/studio/projects/plane/tt.html'],capture_output=True)
im=Image.open('/tmp/tt.png').convert('RGBA')
for i,(n,_,_) in enumerate(L): q=im.crop((0,300*i,2200,300*i+300)); b=q.getbbox(); q.crop((b[0],0,b[2],300)).save(f'o/tt_{n}.png')
