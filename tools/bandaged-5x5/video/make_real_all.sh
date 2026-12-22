#!/bin/sh
# Makes the other eight videos with the realistic cube, one after the other (about 18 hours on 4 processors):
#   sh make_real_all.sh CUBES_DIR LOG_DIR
# Run it again after a stop: finished videos and finished cube pictures are kept. A video counts as finished
# only when it has its real name; until then it is not there (LOG_DIR/PART.done says the same).
C=$1; L=$2
cd "$(dirname "$0")" || exit 1
for P in part2-step1 part3-step2 part4-step3 part5-step4 part6-step5 part7-step6a part8-step6b part9-step6c; do
    [ -f "$L/$P.done" ] && continue
    for i in 0 1 2 3; do
        nice python3 realistic.py $P.txt "$C" --half $i/4 > "$L/$P-$i.log" 2>&1 &
    done
    wait
    nice python3 realistic.py $P.txt "$C" --half > "$L/$P-end.log" 2>&1 &&
        python3 make.py $P.txt --real "$C" --half > "$L/$P-make.log" 2>&1 &&
        touch "$L/$P.done" || echo "$P failed" >> "$L/failed.txt"
done
echo finished > "$L/all.done"
