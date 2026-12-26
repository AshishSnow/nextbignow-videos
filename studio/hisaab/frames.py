import json,subprocess
N='fonts/node_modules/@fontsource/poppins/files/poppins-'; fs=''
for w in(300,400,700):
    for s,u in(('devanagari','U+0900-097F,U+200C-200D,U+20B9,U+25CC'),('latin','U+0000-00FF,U+2000-206F')): fs+=f"@font-face{{font-family:P;src:url({N}{s}-{w}-normal.woff2);unicode-range:{u};font-weight:{w}}}\n"
J=[json.load(open(f'q/f{i}.json')) for i in(1,2,3)]; CR='#fff4de'; GO='#ffce5c'
def lb(p,x,y,a,b,col=CR,al='left'):
    st=f"left:{x}px" if al=='left' else f"right:{1920-x}px;text-align:right"; lx=x-14 if al=='left' else x+14
    return f"<svg><line x1={p[0]} y1={p[1]} x2={lx} y2={y+28} stroke='{col}' stroke-width=2.5 /><circle cx={p[0]} cy={p[1]} r=8 fill='{col}'/></svg><div class=l style='{st};top:{y}px;color:{col}'><b>{a}</b><br>{b}</div>"
def fr(i,top,h1,h2,sub,extra,c1,c2,c3,pb,pf,ex=1): return f"<div class=f style=\"background:url(q/f{i}{'' if i==3 else 'c'}.png)\"><div class=h style='top:{top}px'><div style='font-weight:300;color:{c1}'>{h1}</div><div style='font-weight:700;color:{c2}'>{h2}</div><p style='color:{c3}'>{sub}</p></div>{extra}<div class=b style='background:{pb};color:{pf}'>OOPS MY BUSINESS</div>{'<div class=e style=color:'+c3+'>Example hisaab</div>' if ex else ''}</div>"
a=fr(1,300,'नौकरी के साथ','Business?','पहले ये हिसाब देखो','<div class=l style="left:1560px;top:380px;text-align:center;color:#fff"><b>9 se 6</b><br>office</div><div class=l style="left:1128px;top:650px;color:#fff;text-align:center"><b>3 ghante</b><br>tumhare</div>','#d9d6ff',CR,GO,CR,'#1d1750',0)
b=fr(2,150,'₹15 ki chai mein','bacha kitna?','Roz 100 cup tak kamai zero',lb(J[1]['up'],1190,560,'BACHA ₹8.40','isme se kiraya, helper',GO,'right')+lb(J[1]['low'],1190,790,'KHARCHA ₹6.60','doodh, patti, cup, gas',CR,'right'),'#cfeeee',CR,GO,CR,'#07444d')
p=J[2]; b_='#3a1f08'
c=fr(3,330,'₹350 ka order.','Tumhara kitna?','Sabse neeche wala dabba',lb(p['app'],1690,300,'APP','₹84',b_)+lb(p['gst'],1690,412,'GST','₹15',b_)+lb(p['box'],1690,524,'DABBA','₹14',b_)+lb(p['food'],1690,636,'SAAMAAN','₹112',b_)+lb(p['tum'],1690,832,'TUM','₹125','#9a3a00'),b_,'#8a3404',b_,b_,CR)
open('f.html','w').write(f"""<!DOCTYPE html><meta charset=utf-8><style>{fs}
body{{margin:0;width:1920px;font-family:P}}.f{{position:relative;width:1920px;height:1080px;overflow:hidden}}
.h{{position:absolute;left:110px;font-size:104px;line-height:1.28;white-space:nowrap}}.h p{{font-size:46px;font-weight:400;margin:22px 0 0}}
.l{{position:absolute;font-size:33px;line-height:1.3;white-space:nowrap}}.l b{{font-weight:700;font-size:40px}}
svg{{position:absolute;inset:0;width:1920px;height:1080px}}.b{{position:absolute;left:110px;bottom:70px;font-weight:700;font-size:25px;border-radius:26px;padding:7px 24px}}.e{{position:absolute;left:440px;bottom:80px;font-size:25px}}</style>{a}{b}{c}""")
subprocess.run(['google-chrome','--headless=new','--no-sandbox','--allow-file-access-from-files','--hide-scrollbars','--window-size=1920,3240','--virtual-time-budget=4000','--screenshot=/tmp/f.png','file:///home/claude/studio/projects/hisaab/f.html'],capture_output=True)
from PIL import Image
im=Image.open('/tmp/f.png').convert('RGB'); im.save('Job-Business-Style-Frames.jpg',quality=94); im.resize((960,1620)).save('p.jpg')
