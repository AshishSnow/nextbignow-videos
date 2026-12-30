cd /home/claude/studio/projects/din-ink
python3 reel_d.py S1 render Din-Reel-1.mp4 > seg/S1.log 2>&1 & python3 reel_d.py S2 render Din-Reel-2.mp4 > seg/S2.log 2>&1 & wait; echo REELS
