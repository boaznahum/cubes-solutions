#!/bin/bash
# Only some tests of one app, two at a time, each named in words of your own: for a small change, when all of qa.py isn't needed. Prints ok or WRONG, the time, and the first lines that are wrong.
#   bash tools/cube-infra/some_tests.sh APP OUT "NAME|COMMAND" ...      OUT: a folder for the whole output of each. The commands run in apps/APP
#   bash tools/cube-infra/some_tests.sh beginner-3x3 /tmp/out "break|ONLY='the break' node test/auto.cjs" "update|node test/update.cjs origin/main"
[ $# -ge 3 ] || { sed -n 2,4p "$0"; exit 2; }
mkdir -p "$2"; OUT=$(realpath "$2"); export OUT NODE_PATH=$(npm root -g); cd "$(dirname "$0")/../../apps/$1" || exit 2; shift 2
t() { local s=$SECONDS e; bash -c "$2" > "$OUT/$1.txt" 2>&1; e=$?; echo "$([ $e = 0 ] && echo ok || echo WRONG) $1 ($((SECONDS - s)) s)"; [ $e = 0 ] || { grep -v '^ok' "$OUT/$1.txt" | head -5 | cut -c1-250; return 1; }; }; export -f t
printf '%s\n' "$@" | xargs -P 2 -d '\n' -I{} bash -c 't "${1%%|*}" "${1#*|}"' _ {}
