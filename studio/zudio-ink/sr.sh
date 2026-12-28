cd /home/claude/studio/projects/zudio-ink
printf '%s\n' $1 | xargs -P2 -I{} bash -c 'timeout 400 /home/claude/bl/bin/python sets_z.py {} '$2' > p/{}.log 2>&1; grep -E "Error" p/{}.log | tail -1 | sed "s/^/{} /"; grep -E "File \"<string>|sets_z.py\", line" p/{}.log | tail -3'
