cd /home/claude/studio/projects/plate-ink
python3 reel_p.py S1 render Plate-Reel-1.mp4 > seg/S1.log 2>&1 & python3 reel_p.py S2 render Plate-Reel-2.mp4 > seg/S2.log 2>&1 & wait; echo REELS
