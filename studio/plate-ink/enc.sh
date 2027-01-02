cd /home/claude/studio/projects/plate-ink
ffmpeg -nostdin -loglevel error -y -i seg/master.mp4 -c:v libx264 -preset medium -crf 17 -aq-mode 3 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -movflags +faststart -c:a copy Plate-Full.mp4 && echo F > host/full.ok
ffmpeg -nostdin -loglevel error -y -i seg/master.mp4 -c:v libx264 -preset medium -b:v 4100k -maxrate 12M -bufsize 16M -aq-mode 3 -pass 1 -passlogfile host/p -an -f null /dev/null
ffmpeg -nostdin -loglevel error -y -i seg/master.mp4 -c:v libx264 -preset medium -b:v 4100k -maxrate 12M -bufsize 16M -aq-mode 3 -pass 2 -passlogfile host/p -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -movflags +faststart -c:a aac -b:a 160k host/plate-full.mp4 && echo H > host/h.ok
