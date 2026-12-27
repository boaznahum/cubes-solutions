#!/bin/bash
# Both cheat sheets of the 2x2 guide as they look on a phone (390 px, light and dark) and printed (greyscale), as PNGs.
# Run from the repository root:  bash tools/2x2/sheets.sh OUTDIR
export NODE_PATH=$(npm root -g)
for k in cheat-sheet cheat-sheet-bw; do
  mkdir -p "$1/$k"
  node tools/2x2/shot.js "$1/$k" guides/2x2/$k.html &
  node tools/print-preview.js guides/2x2/$k.html "$1/$k/print.png" &
done
wait
