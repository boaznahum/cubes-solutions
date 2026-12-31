#!/bin/bash
# The fourth speed, "quick" (#225), tried in apps that don't have it yet: makes a checkout in DIR in which every app has it, and tests the speed button there and here (here with the speeds that the app really has). One after the other, because the tests measure time.
#   bash tools/cube-infra/speed_trial.sh DIR OUT [APP ...]      DIR: a new folder; OUT: a folder for the output. Afterwards: git worktree remove --force DIR
[ $# -ge 2 ] || { sed -n 2,3p "$0"; exit 2; }
cd "$(dirname "$0")/../.." || exit 2; here=$PWD; mkdir -p "$2"; out=$(realpath "$2"); git worktree add -q --detach "$1" HEAD || exit 2; trial=$(realpath "$1"); shift 2
sed -i "s/new Speed({ box: \$('pace'), turned/new Speed({ box: \$('pace'), PACE, turned/" "$trial"/apps/*/src/app.js; sed -i "s/normal: 1, fast: 1.25/normal: 1, quick: 1.12, fast: 1.25/" "$trial"/apps/*/src/pace.js
export NODE_PATH=$(npm root -g); [ $# -gt 0 ] || set -- polaris-cube 2x2 beginner-3x3 skewb bandaged-5x5-step2; bad=0
t() { ONLY="$3" node "$1/apps/shared/test/_auto.cjs" "$2" > "$out/$4-$2.txt" 2>&1; local e=$?; echo "$([ $e = 0 ] && echo ok || echo WRONG) $4 $2"; [ $e = 0 ] || { bad=1; grep -v '^ok' "$out/$4-$2.txt" | head -5 | cut -c1-250; }; }
for a; do t "$trial" "$a" 'the speed|, quick| x ' four; t "$here" "$a" 'the speed|the voice, fast|the phone is' now; done; exit $bad
