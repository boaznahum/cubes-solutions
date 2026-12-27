#!/bin/bash
# All that Video does when real3d.py has a new shape: no piece passes through another one, then the stills for the QA.
#     bash check_shape.sh FOLDER        # in the background, about half an hour on 4 processors; needs bpy, shapely, pillow
# FOLDER/thr/all.txt: the deepest overlap at each position (limit 0.005). FOLDER/corner, close, stars, elevator: the stills, and CLIP.jpg: all of one clip.
set -e
mkdir -p "$1/thr"; out=$(cd "$1" && pwd); cd "$(dirname "$0")"
through() {   # NAME ARGUMENTS: through.py, shared between 4 programs
  local name=$1 k; shift
  for k in 1 2 3 4; do python3 through.py "$@" --part $k/4 > "$out/thr/$name$k.txt" 2>&1 & done; wait
}
through all 5
through twist 1 --only twist 21 29
through turn 1 --only turn 20 30
grep -h deepest "$out"/thr/*[1-4].txt | sort -u -k1,1 -k2,2n -k3,3n > "$out/thr/all.txt"
python3 moves.py corner "$out/corner" 960 32 --stills
python3 clip.py x "$out/close" 1280 32 --close
for clip in stars elevator; do python3 moves.py $clip "$out/$clip" 960 32 --stills; done
for clip in corner stars elevator; do python3 moves.py $clip "$out/$clip" --sheet "$out/$clip.jpg"; done
