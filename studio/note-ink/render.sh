cd /home/claude/studio/projects/note-ink; n=$(python3 film_n.py nframes 2>/dev/null); q=$((n/8)); rm -f seg/x*.mp4
job(){ for k in $1; do a=$((k*q)); b=$(((k+1)*q)); [ $k = 7 ] && b=$n; [ -f seg/p$k.mp4 ] || { python3 film_n.py range $a $b seg/x$k.mp4 > seg/$k.log 2>&1 && mv seg/x$k.mp4 seg/p$k.mp4; }; done; }
job "0 1 2 3" & job "4 5 6 7" & wait; echo ALLDONE; ls -la seg/p*.mp4
