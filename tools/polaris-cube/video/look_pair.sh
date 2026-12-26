#!/bin/bash
# Two pictures side by side, to judge a change of the shape or colours: the solved yellow face straight on (as in
# photos/face-solved-yellow-straight.jpg), and the turning position in a view like the clip's.
#     bash look_pair.sh FOLDER          # makes FOLDER/pair.png
set -e
mkdir -p "$1"; out=$(cd "$1" && pwd); cd "$(dirname "$0")"
python3 look.py "$out/face.png" 0 0 0 0 2.3 > "$out/log.txt" 2>&1
python3 look.py "$out/turning.png" -28 24 60 0 4 >> "$out/log.txt" 2>&1
ffmpeg -y -loglevel error -f lavfi -i color=0xF4F3F0:s=1800x900 -i "$out/face.png" -i "$out/turning.png" \
  -filter_complex "[0][1]overlay[a];[a][2]overlay=x=900" -frames:v 1 "$out/pair.png"
