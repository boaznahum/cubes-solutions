#!/bin/bash
# A finished clip at a glance, for the QA: its size, sha256 and length, whether the picture jumps anywhere, 24 frames on one sheet and one in full size.
#     bash clip_look.sh CLIP.mp4 OUT_DIR [EVERY] [SECOND]      EVERY: each how many frames one for the sheet (28); SECOND: the frame in full size (3). Needs ffmpeg, numpy.
set -e
f=$1 o=$2
sha256sum "$f" | cut -c1-12; ffprobe -v error -select_streams v -show_entries stream=width,height,nb_frames,duration -of csv "$f"
ffmpeg -v error -y -i "$f" -vf "select='not(mod(n,${3:-28}))',scale=640:-1,tile=4x6" -frames:v 1 "$o/sheet.png"
ffmpeg -v error -y -ss "${4:-3}" -i "$f" -frames:v 1 "$o/full.png"
ffmpeg -v error -i "$f" -vf scale=320:180 -f rawvideo -pix_fmt gray - | python3 -c "
import sys, numpy as np
a = np.frombuffer(sys.stdin.buffer.read(), np.uint8).reshape(-1, 180, 320)[:, :150].astype(int)      # without the line of text at the bottom
d = np.abs(np.diff(a, axis=0)).mean((1, 2))
print(len(a), 'frames; jumps at:', [i for i in range(1, len(d) - 1) if d[i] > 1.6 * max(d[i - 1], d[i + 1], .5)] or 'none')"
