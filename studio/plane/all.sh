cd /home/claude/studio/projects/plane
printf '%s\n' $1 | SPP=13 xargs -P2 -I{} bash -c 'a={}; /home/claude/bl/bin/python asets.py ${a%_*} ${a#*_} > s/$a.log 2>&1; date +%T; echo $a; grep Error s/$a.log|tail -1'
echo ALLDONE
