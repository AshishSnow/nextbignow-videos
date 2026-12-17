L=open('../80-khansi/k80.py').read().split('\n')
parts=[open(p).read().split('# ---------- scenes')[0] for p in ('../81-rasoi/_k81.py','../82-masala/_k82.py','../79-tel/_k79.py','../83-thyroid/_k83.py','../84-daant/_k84.py','../87-kidney/_k87.py','../90-badam/_k90.py','../86-chukandar/_k86.py','../85-glow/_k85.py','../92-mirch/_k92.py','../96-teen-cheez/_k96.py','../97-testo/_k97.py','../98-safed/_k98.py','../99-drinks/_k99.py','../101-cig/_k101.py','../107-talab/_k107.py')]
tail='\n'.join(L[447:494])
old="SCN = {'s1': scene_s1, 's2': scene_s2, 's3': scene_s3, 's4': scene_s4, 's5': scene_s5, 's6': scene_s6, 's7': scene_s7, 's8': scene_s8}"
assert old in tail
tail=tail.replace(old,"SCN = {f's{i}': globals()[f'scene_s{i}'] for i in range(1, 11)}")
# smoother scene change: soft crossfade with a gentle settle instead of the iris wipe
a=tail.index('    if i > 0 and t < .32:'); b=tail.index('    subtitle(fr, T)')
tail=tail[:a]+"""    if i > 0 and t < .45:
        prev, _, _ = render(l['start'] - .001); k = ease(t / .45)
        fr = cv2.addWeighted(prev, 1 - k, fr, k, 0)
"""+tail[b:]
open('k112.py','w').write('\n'.join(L[:179])+'\n'+'\n'.join(L[184:297])+'\n'+'\n'.join(parts)+'\n'+open('_k112.py').read()+'\n'+tail+'\n')
