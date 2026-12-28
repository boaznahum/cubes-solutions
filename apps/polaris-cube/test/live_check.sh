#!/bin/bash
# The QA's check of a version that has just gone live: the site's files against this checkout, the cube by hand with taps, the guided walk, GitHub's checks.
#   In a checkout of the commit on main, about 5 minutes after the push, in the background (some minutes):   bash apps/polaris-cube/test/live_check.sh OUTDIR
set -u; out=$(mkdir -p "$1/walk" && cd "$1" && pwd); cd "$(dirname "$0")/../../.." || exit 2; export NODE_PATH=${NODE_PATH:-$(npm root -g)}
for f in $(git ls-files apps/polaris-cube apps/shared | grep -E '/(src/.*\.js|index\.html|[^/]*\.js|cubes\.json)$' | grep -v /test/); do curl -sf "https://boaznahum.github.io/cubes-solutions/$f" | cmp -s - "$f" || echo "OTHER on the site: $f"; done; echo "files compared"
cd apps/polaris-cube || exit 2
node test/hand.cjs live 390x664 > "$out/hand_en.txt"; echo "by hand, English: exit $?"
node test/hand.cjs live 320x568 he > "$out/hand_he.txt"; echo "by hand, Hebrew: exit $?"
node test/live_walk.cjs "$out/walk" > "$out/walk.txt" 2>&1; echo "the walk: exit $?"
cd ../..; bash tools/checks.sh
