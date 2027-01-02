cd /home/claude/studio/projects/plate-ink; n=$(python3 film_p.py nframes 2>/dev/null|tail -1); q=$((n/8)); rm -f seg/*.mp4
job(){ for k in $1; do a=$((k*q)); b=$(((k+1)*q)); [ $k = 7 ] && b=$n; python3 film_p.py range $a $b seg/x$k.mp4 > seg/$k.log 2>&1 && mv seg/x$k.mp4 seg/p$k.mp4; done; }
job "0 1 2 3" & job "4 5 6 7" & wait; echo ALLDONE; ls -la seg/p*.mp4
