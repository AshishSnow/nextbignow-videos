cd /home/claude/studio/projects/indigo-ink; n=$(python3 film.py nframes 2>/dev/null); h=$((n/2))
python3 film.py range 0 $h seg/a.mp4 > seg/a.log 2>&1 & python3 film.py range $h $n seg/b.mp4 > seg/b.log 2>&1 & wait
printf "file 'a.mp4'\nfile 'b.mp4'\n" > seg/l.txt; ffmpeg -nostdin -loglevel error -y -f concat -i seg/l.txt -i work/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart IndiGo-Watercolour.mp4; ls -la IndiGo-Watercolour.mp4; echo VDONE
