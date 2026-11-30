L=open('../80-khansi/k80.py').read().split('\n')
k81=open('../81-rasoi/_k81.py').read().split('# ---------- scenes')[0]
k82=open('../82-masala/_k82.py').read().split('# ---------- scenes')[0]
tail='\n'.join(L[447:494])
old="SCN = {'s1': scene_s1, 's2': scene_s2, 's3': scene_s3, 's4': scene_s4, 's5': scene_s5, 's6': scene_s6, 's7': scene_s7, 's8': scene_s8}"
assert old in tail
tail=tail.replace(old,"SCN = {'s1': scene_s1, 's2': scene_s2, 's3': scene_s3, 's4': scene_s4, 's5': scene_s5, 's6': scene_s6, 's7': scene_s7, 's8': scene_s8, 's9': scene_s9}")
open('k84.py','w').write('\n'.join(L[:179])+'\n'+'\n'.join(L[184:297])+'\n'+k81+'\n'+k82+'\n'+open('_k84.py').read()+'\n'+tail+'\n')
