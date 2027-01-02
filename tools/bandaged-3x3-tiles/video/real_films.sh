#!/bin/bash
# Films with the realistic cube on a Linux computer: draws the missing cubes, several at once, then puts each film together.
#
#     bash real_films.sh OUTDIR sample-loop ...      # OUTDIR/sample-loop-real.mp4, the cubes in OUTDIR/cubes; in the background
#     CUBE_GPU=1 RUNS=3 PY=python3 bash real_films.sh ...      # with an NVIDIA card; PY: a Python with bpy, pillow, numpy
#
# Turns have 15 pictures a second (--half). A stopped run goes on where it was. About 5 seconds for a cube on one of 4 processors.
cd "$(dirname "$0")" && out=$1 && shift && mkdir -p "$out/cubes" || exit 1
PY=${PY:-python3}; RUNS=${RUNS:-$(nproc)}
cp solve.txt "$out/"
for name; do
  for ((i = 0; i < RUNS; i++)); do
    CUBE_THREADS=${CUBE_THREADS:-1} nice "$PY" realistic.py "$name.txt" "$out/cubes" $i/$RUNS --half > "$out/$name-$i.log" 2>&1 &
  done
  wait
  "$PY" realistic.py "$name.txt" "$out/cubes" --count --half | grep ' 0 missing' || { echo "$name: cubes are missing, see $out/$name-*.log"; exit 1; }
  cp "$name.txt" "$out/" && "$PY" make.py "$out/$name.txt" --old-sound --real "$out/cubes" --half || exit 1
done
