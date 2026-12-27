cd /home/claude/studio/projects/pump
for a in "column H" "close H" "road H" "under H" "cost H" "places H" "many H" "more H" "haq H" "measure H" "pump V" "column V" "close V" "road V" "under V" "cost V" "haq V" "measure V"; do SPP=13 /home/claude/bl/bin/python psets.py $a 2>&1 | grep --line-buffered -E "Error:|^[a-z]+ (True|False)"; date +%T; done; echo ALLDONE
