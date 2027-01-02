import subprocess as P,sys
r,l0,l1,f=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),f'Plate-Reel-{sys.argv[1]}.mp4'
o=P.run(['ffprobe','-v','error','-select_streams','v','-skip_frame','nokey','-show_entries','frame=pts_time','-of','csv=p=0',f],capture_output=True,text=True).stdout.split(); K=[round(float(x.strip(','))*24) for x in o]
a=max(k for k in K if k<=l0*24+.5); b=min(k for k in K if k>=l1*24-.5); print(a,b)
P.run(['python3','reel_p.py','S'+r,'patch',str(a),str(b),f'seg/n{r}.mp4'],stderr=P.DEVNULL)
P.run(['ffmpeg','-nostdin','-loglevel','error','-y','-i',f,'-an','-c','copy','-f','segment','-segment_frames',f'{a},{b}','-reset_timestamps','1',f'seg/s{r}_%d.mp4'],check=True)
open('seg/c.txt','w').write(f"file 's{r}_0.mp4'\nfile 'n{r}.mp4'\nfile 's{r}_2.mp4'\n")
P.run(['ffmpeg','-nostdin','-loglevel','error','-y','-f','concat','-safe','0','-i','seg/c.txt','-i',f,'-map','0:v','-map','1:a','-c','copy','-movflags','+faststart',f'seg/f{r}.mp4'],check=True)
n=lambda x:P.run(['ffprobe','-v','error','-select_streams','v','-count_frames','-show_entries','stream=nb_read_frames','-of','csv=p=0',x],capture_output=True,text=True).stdout.strip(); print(n(f),n(f'seg/f{r}.mp4'))
