cd /home/claude/studio/projects/zudio-ink
one(){ r=$1; n=$(python3 film_v.py $r nframes 2>/dev/null); python3 film_v.py $r range 0 $n seg/$r.mp4 > seg/$r.log 2>&1; ffmpeg -nostdin -loglevel error -y -i seg/$r.mp4 -i work/$r/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart $2; }
one A Zudio-Clip-1-Online.mp4 & one B Zudio-Clip-2-Lipstick.mp4 & wait; ls -la *.mp4
