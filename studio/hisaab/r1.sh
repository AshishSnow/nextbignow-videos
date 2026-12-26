F=$(python3 -c "
import sys; sys.argv=['x','long']; import reel_j as R
print(int((R.A(123)+.12)*30))" 2>/dev/null)
E=6441; M=$(( (F+E)/2 ))
echo $F $M $E > seg/pts; rm -f seg/none
python3 reel_j.py B range 0 $(python3 reel_j.py B nframes 2>/dev/null | cut -d' ' -f1) seg/B.mp4
python3 reel_j.py C range 0 $(python3 reel_j.py C nframes 2>/dev/null | cut -d' ' -f1) seg/C.mp4
python3 reel_j.py long range $F $M seg/l2.mp4
python3 reel_j.py long range $M $E seg/l3.mp4
echo ALLDONE
