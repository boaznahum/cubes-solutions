#!/bin/bash
# Some tests of the 2x2 app at the same time, three at a time; only what is wrong is printed, the rest is in OUTDIR/NAME.txt. All tests: apps/2x2/test/qa.py.
#   bash tools/2x2/app_run.sh OUTDIR 'NAME|COMMAND' ...      e.g. 'back|node ../shared/test/_back.cjs 2x2' 'auto|ONLY="the voice" node test/auto.cjs'
#   APP=FOLDER before it: another checkout's apps/2x2, so that files can change here meanwhile
out=$(mkdir -p "$1" && cd "$1" && pwd); shift; export out NODE_PATH=$(npm root -g); cd "${APP:-$(dirname "$0")/../../apps/2x2}" || exit 1
printf '%s\0' "$@" | xargs -0 -P 3 -I{} bash -c 'n=${1%%|*}; t=$SECONDS; timeout 850 bash -c "${1#*|}" > "$out/$n.txt" 2>&1; c=$?; echo "== $n exit $c, $((SECONDS-t)) s"; grep -E "WRONG|^LOOK|Error|OPEN|not ok" "$out/$n.txt" | head -8 | cut -c1-300; exit $((c > 0))' _ {}
