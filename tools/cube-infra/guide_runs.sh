#!/bin/bash
# The long parts of the Polaris app's guide.cjs, three at a time and without a time limit: on a computer without a graphics card one takes 10 to 25 minutes, and all.py stops it after 15.
#   bash tools/cube-infra/guide_runs.sh OUTDIR "390x664 walk" "320x568 he walk" ...      each writes OUTDIR/guide-N.txt; prints what is wrong, and "ok"
mkdir -p "$1"; out=$(realpath "$1"); shift; cd "$(dirname "$0")/../../apps/polaris-cube" || exit 2; export NODE_PATH=$(npm root -g); n=0
for a in "$@"; do n=$((n + 1)); echo "$n	$a"; done | xargs -P 3 -d '\n' -I{} bash -c 'n=${1%%	*}; a=${1#*	}; s=$SECONDS; node test/guide.cjs $a > "$2/guide-$n.txt" 2>&1; e=$?; [ $e = 0 ] && echo "ok $a ($((SECONDS - s)) s)" || { echo "WRONG $a ($((SECONDS - s)) s)"; grep -vE "^ok" "$2/guide-$n.txt" | cut -c1-500; }' _ {} "$out"
