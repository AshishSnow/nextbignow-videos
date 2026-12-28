import subprocess,glob,os,numpy as np,cv2
W,H=1920,1080; open('seg/l.txt','w').write(''.join(f"file 'p{k}.mp4'\n" for k in range(8))); PT={int(os.path.basename(p)[:5]):p for p in glob.glob('work/pt/*.png')}
C='-color_primaries bt709 -color_trc bt709 -colorspace bt709'.split()
d=subprocess.Popen(['ffmpeg','-v','error','-f','concat','-i','seg/l.txt','-vf','scale=in_color_matrix=bt709:in_range=tv,format=rgb24','-f','rawvideo','-'],stdout=subprocess.PIPE)
e=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','24','-i','-','-i','work/mix.wav','-map','0:v','-map','1:a','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','medium','-crf','15','-g','48']+C+['-c:a','aac','-b:a','256k','-movflags','+faststart','-shortest','Note-Printing-Full.mp4'],stdin=subprocess.PIPE)
n=0
while True:
    b=d.stdout.read(W*H*3)
    if len(b)<W*H*3: break
    if n in PT: b=cv2.cvtColor(cv2.imread(PT[n]),cv2.COLOR_BGR2RGB).tobytes()
    e.stdin.write(b); n+=1
e.stdin.close(); e.wait(); print(n,'frames',len(PT),'patched')
