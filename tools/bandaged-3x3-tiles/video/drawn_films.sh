#!/bin/bash
# The drawn films, each with a copy small enough for the Drive connection (7 MB) and a sheet of pictures to look at. They are silent;
# with VOICE=1 before bash they have the English voice of sound/ (first make.py SCRIPT --sound), and a small copy with the Hebrew one.
#
#     bash drawn_films.sh OUTDIR part2-step1 part3-loop ...      # about half as long as the films; in the background
#
# In OUTDIR: part2-step1.mp4, part2-step1, small.mp4, part2-step1.png (one picture every 6 seconds).
cd "$(dirname "$0")" && out=$1 && shift && mkdir -p "$out" || exit 1
cp solve.txt "$out/"
for name; do
  cp "$name.txt" "$out/" && python3 make.py "$out/$name.txt" $([ -n "$VOICE" ] && echo --old-sound || echo --silent) || exit 1
  for crf in 30 33 36; do
    ffmpeg -y -loglevel error -i "$out/$name.mp4" -c:v libx264 -preset medium -crf $crf -pix_fmt yuv420p -c:a aac -b:a 64k -movflags +faststart "$out/$name, small.mp4" || exit 1
    [ "$(stat -c %s "$out/$name, small.mp4")" -lt 7000000 ] && break
  done
  [ -n "$VOICE" ] && [ -f "sound/$name.he.m4a" ] && ffmpeg -y -loglevel error -i "$out/$name, small.mp4" -i "sound/$name.he.m4a" -map 0:v -map 1:a \
    -c:v copy -c:a aac -b:a 64k -metadata:s:a:0 language=heb -movflags +faststart "$out/$name, Hebrew, small.mp4"
  ffmpeg -y -loglevel error -i "$out/$name, small.mp4" -vf "fps=1/6,scale=384:-1,tile=5x8" -frames:v 1 "$out/$name.png"
  echo "$name: crf $crf, $(ffprobe -v error -show_entries format=duration,size -of csv=p=0 "$out/$name, small.mp4"), sha256 $(sha256sum < "$out/$name, small.mp4")"
done
