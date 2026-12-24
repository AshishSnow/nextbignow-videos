cd /home/claude/studio/projects/parleg/t3d; B=/home/claude/bl/bin/python
for x in coin tum snap scale fac sack chai per shop bis lay pack; do s=$(date +%s); $B props.py $x 2>&1 | grep -E "Error|  File"; echo $x $(( $(date +%s)-s )); done; echo ALL
