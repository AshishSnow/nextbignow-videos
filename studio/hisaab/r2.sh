while [ "$(tail -1 objs.log | cut -d' ' -f2)" != "21" ]; do sleep 3; done; sleep 2
F=$(cut -d' ' -f1 seg/pts)
python3 reel_j.py long range 0 $F seg/l1.mp4
python3 reel_j.py A range 0 $(python3 reel_j.py A nframes 2>/dev/null | cut -d' ' -f1) seg/A.mp4
echo ALLDONE
