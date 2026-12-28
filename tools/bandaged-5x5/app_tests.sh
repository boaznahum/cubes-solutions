#!/bin/bash
# The app session's own tests of the bandaged 5x5 app before a commit goes to the QA (the QA runs test/qa.py).
# Three rows side by side, never more than two of them with browsers: more gives false timeouts. A red one: run it again alone.
# Some minutes, so run it in the background. A log for each test goes in OUTDIR, and "NAME exit CODE" in OUTDIR/sum.txt.
#
#     bash tools/bandaged-5x5/app_tests.sh OUTDIR [ISSUE ...]      # ISSUE: also these tests of test/comments.cjs
[ -n "$1" ] || { sed -n '2,6p' "$0"; exit 1; }
mkdir -p "$1" && out=$(cd "$1" && pwd) || exit 1
shift
cd "$(dirname "$0")/../../apps/bandaged-5x5-step2" || exit 1
export NODE_PATH=$(npm root -g) PLAIN=1
: > "$out/sum.txt"
t() { local name=$1; shift; "$@" > "$out/$name.log" 2>&1 < /dev/null; echo "$name exit $?" >> "$out/sum.txt"; }
{ for f in page lost bank hebrew like3 hand hand_turned; do t $f timeout 400 node test/$f.mjs; done
  for f in stress34 stress6; do t $f timeout 600 python3 test/$f.py push 100; done; } &
{ for p in 1 3 5 7; do t "browser$p" env PART=$p timeout 900 node test/browser.cjs; done
  t handpage timeout 600 node test/hand.cjs; t pictures timeout 600 node test/picture_lost.cjs
  t next timeout 600 node test/next.cjs; } &
{ for p in 2 4 6; do t "browser$p" env PART=$p timeout 900 node test/browser.cjs; done
  t menu timeout 600 node ../shared/test/menu.cjs bandaged-5x5-step2
  for i in "$@"; do t "issue$i" timeout 600 node test/comments.cjs "$i"; done; } &
wait
cat "$out/sum.txt"
