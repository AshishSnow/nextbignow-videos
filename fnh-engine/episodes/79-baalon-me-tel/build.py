L=open('../80-khansi/k80.py').read().split('\n')
k81=open('../81-rasoi/_k81.py').read().split('# ---------- scenes')[0]
tail='\n'.join(L[447:494]).replace("SCN = {'s1': scene_s1, 's2': scene_s2, 's3': scene_s3, 's4': scene_s4, 's5': scene_s5, 's6': scene_s6, 's7': scene_s7, 's8': scene_s8}","SCN = {'s1': scene_s1, 's1b': scene_s1b, 's2': scene_s2, 's3': scene_s3, 's4': scene_s4, 's5': scene_s5, 's6': scene_s6}")
assert "'s1b': scene_s1b" in tail
open('k79.py','w').write('\n'.join(L[:179])+'\n'+'\n'.join(L[184:297])+'\n'+k81+'\n'+open('_k79.py').read()+'\n'+tail+'\n')
