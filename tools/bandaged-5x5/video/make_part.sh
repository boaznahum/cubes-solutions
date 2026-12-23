#!/bin/sh
# Makes one part, checks its drawing, and puts pictures of the whole video on one sheet:
#   sh make_part.sh part6-step5 OUTDIR [seconds between pictures]     # OUTDIR/part6-step5.log, -sheet.png, -small-1.png ...
P=$1; O=$2; S=${3:-6}
python3 make.py "$P.txt" > "$O/$P.log" 2>&1 || { cat "$O/$P.log"; exit 1; }
python3 check_video.py "$P.mp4" "$O/$P-sheet.png" >> "$O/$P.log" 2>&1 &
ffmpeg -y -loglevel error -i "$P.mp4" -vf "fps=1/$S,scale=480:-1,tile=6x8" "$O/$P-small-%d.png"
wait
cat "$O/$P.log"
