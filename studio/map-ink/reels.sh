cd /home/claude/studio/projects/map-ink
j(){ for r in $1; do python3 reel.py ${r%%:*} render ${r##*:} > seg/${r%%:*}.log 2>&1; done; }
j "R1:Map-Reel-1.mp4 R4:Crore-Reel-2.mp4" & j "R2:Map-Reel-2.mp4 R3:Crore-Reel-1.mp4" & wait; echo REELS
