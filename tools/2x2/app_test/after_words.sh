#!/bin/bash
# The tests of the 2x2 app that a small change in how a sentence is shown or said can touch, three rows side by side, then all issues alone.
# For a big change: apps/2x2/test/qa.py, which runs everything.
#   bash tools/2x2/app_test/after_words.sh OUTDIR      OUTDIR: one log for each test, and done.log with the exit codes, "ALL" at its end
[ -d "$1" ] || { echo "Which folder for the logs?"; exit 2; }
S=$(cd "$1" && pwd); cd "$(dirname "$0")/../../../apps/2x2" || exit 2
export NODE_PATH=${NODE_PATH:-$(npm root -g)}
t() { n=$1; shift; timeout 800 env "$@" > "$S/t-$n.log" 2>&1; echo "$n exit $?" >> "$S/done.log"; }
rm -f "$S/done.log"
(t pace node test/pace.cjs; t twice node test/next_twice.cjs; t fast node test/fast.cjs) &
(t he320 ONLY=320,568,he node test/narrow.cjs; t skip node test/skip.cjs; t lost node test/picture_lost.cjs) &
(t g1 PART=1 node test/browser.cjs -; t g2 PART=2 node test/browser.cjs -) &
wait
t issues node test/comments.cjs
echo ALL >> "$S/done.log"
