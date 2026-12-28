cd /home/claude/studio/projects/plane; m=$1; n=$(python3 reel_a.py $m nframes 2>/dev/null | cut -d' ' -f1); h=$((n/2))
python3 reel_a.py $m range 0 $h seg/${m}_0.mp4 & python3 reel_a.py $m range $h $n seg/${m}_1.mp4 & wait
python3 audio_a.py $m; printf "file '${m}_0.mp4'\nfile '${m}_1.mp4'\n" > seg/$m.txt
ffmpeg -loglevel error -y -f concat -i seg/$m.txt -i work/$m/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart "$2"; ls -la "$2"; echo VDONE
