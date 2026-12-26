import subprocess,json
fps=30; N=6743; M=3371
kf=[]
for f,o in(('work/a.mp4',0),('work/b.mp4',M)):
    t=subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','packet=pts_time,flags','-of','csv=p=0',f],capture_output=True,text=True).stdout.split()
    kf+=[(o+round(float(x.split(',')[0])*fps)) for x in t if 'K' in x.split(',')[1]]
kf=sorted(set(kf))+[N]; out=[]
for a,b in((22.8,25.9),(32.8,42.2),(173.1,179.8),(187.9,196.5)):
    out.append((max(k for k in kf if k<=a*fps),min(k for k in kf if k>=b*fps)))
print(out,sum(b-a for a,b in out)); json.dump(out,open('work/patch.json','w'))
