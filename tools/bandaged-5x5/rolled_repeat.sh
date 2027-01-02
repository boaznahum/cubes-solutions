#!/bin/bash
# The bandaged QA's look at a test that is red only now and then: the turned-phone text (_rolled.cjs, #312),
# several times on the commit under test and on main, in pairs, so both run under the same load.
#     bash tools/bandaged-5x5/rolled_repeat.sh OUT [TIMES]     # OUT: the folder that qa_commit.sh filled (OUT/wt, OUT/old)
set -u
out=$(realpath "$1"); times=${2:-6}; export NODE_PATH=$(npm root -g) PLAIN=1
for ((i = 1; i <= times; i++)); do
  for w in wt old; do (cd "$out/$w/apps/bandaged-5x5-step2" && node ../shared/test/_rolled.cjs bandaged-5x5-step2 > "$out/rolled_${w}_$i.log" 2>&1) & done
  (( i % 2 == 0 )) && wait
done
wait
grep -H "rolled texts\|WRONG: .*cut" "$out"/rolled_*.log | sed 's!.*/rolled_!!'
