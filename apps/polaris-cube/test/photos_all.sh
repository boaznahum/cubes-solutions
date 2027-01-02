#!/bin/bash
# test/photos.mjs, each kind of photo in its own process, four at a time.   bash test/photos_all.sh [cubes of each kind, 2] [seed, 11] [KIND ...]
cd "$(dirname "$0")/.." || exit 1
N=${1:-2}; SEED=${2:-11}; shift $(( $# < 2 ? $# : 2 ))
[ $# -gt 0 ] || set -- "real" "real, a warm" "real, cold" "real, dark" "real, very" "real, another" "real, uneven" "real, a lamp" "real, big" "real, tilted" "drawn, straight" "drawn, turned" "drawn, dark" "drawn, a warm" "drawn, uneven" "drawn, shine"
printf '%s\n' "$@" | xargs -d '\n' -P 4 -I{} timeout 170 node test/photos.mjs "$N" "{}" "$SEED"
