R='/home/claude/studio/projects/'
L=open(R+'80-khansi/k80.py').read().split('\n')
parts=[open(R+p).read().split('# ---------- scenes')[0] for p in ('81-rasoi/_k81.py','82-masala/_k82.py','79-tel/_k79.py','83-thyroid/_k83.py','84-daant/_k84.py','87-kidney/_k87.py','90-badam/_k90.py')]
tail='\n'.join(L[447:494])
old="SCN = {'s1': scene_s1, 's2': scene_s2, 's3': scene_s3, 's4': scene_s4, 's5': scene_s5, 's6': scene_s6, 's7': scene_s7, 's8': scene_s8}"
assert old in tail
for a,b in (("subtitle(fr, T); put(fr, LOGO, 960, 300)","subtitle(fr, T); overlay(fr)"),("(255, 214, 92, 255) if i == hi else (255, 255, 255, 255)","(200, 30, 30, 255) if i == hi else (22, 22, 22, 255)"),("stroke_fill=(30, 16, 44, 255)","stroke_fill=(255, 255, 255, 255)"),("c.set_source_rgb(*INK); c.set_line_width(14)","c.set_source_rgb(.91, .69, 0); c.set_line_width(14)")):
    assert a in tail,a; tail=tail.replace(a,b)
tail=tail.replace(old,"SCN = {f's{i}': globals()[f'scene_s{i}'] for i in range(1, 10)}")
k=open('_k91.py').read(); i=k.index('# ---------- scenes') if '# ---------- scenes' in k else k.index('def scene_s1')
open('d08.py','w').write('\n'.join(L[:179])+'\n'+'\n'.join(L[184:297])+'\n'+'\n'.join(parts)+'\n'+k[:i]+'\n'+open('_theme.py').read()+'\n'+k[i:]+'\n'+tail+'\n')
