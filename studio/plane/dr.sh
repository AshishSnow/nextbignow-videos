# dr.sh "sets" : drafts, two at a time
printf '%s\n' $1 | xargs -P2 -I{} bash -c 'a={}; /home/claude/bl/bin/python asets.py ${a%_*} ${a#*_} d > sd/$a.log 2>&1; grep -E "Error" sd/$a.log | sed "s/^/$a /" | tail -2; grep -E "line [0-9]+, in" sd/$a.log | tail -2'
