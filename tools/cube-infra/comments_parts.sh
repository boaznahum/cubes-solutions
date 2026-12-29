#!/bin/bash
# The bandaged 5x5 comments tests, one part after the other: all.py runs them together and overloads a small computer, and then they are red for no reason (#207).
#   tools/cube-infra/comments_parts.sh ROOT OUT [PART ...]      ROOT: the checkout to test; OUT: a folder for the whole output (part1.txt ...); no PART: all five
# It prints each part's exit code, its time, and every line that isn't FIXED. About 10 minutes a part; start it in the background.
root=$(cd "$1" && pwd) && mkdir -p "$2" && out=$(cd "$2" && pwd) || exit 2
shift 2; [ $# -gt 0 ] || set -- 1 2 3 4 5
export NODE_PATH=$(npm root -g); cd "$root/apps/bandaged-5x5-step2" || exit 2
bad=0
for k; do t=$SECONDS; PART=$k node test/comments.cjs issues > "$out/part$k.txt" 2>&1; e=$?; [ $e = 0 ] || bad=1; echo "part $k: exit $e, $((SECONDS - t)) s"; grep -v '^FIXED' "$out/part$k.txt" | cut -c1-300; done
exit $bad
