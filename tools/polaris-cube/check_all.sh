#!/bin/bash
# All checks of how-to-create-a-cube/HOW-TO-MAKE-A-GUIDE.md for the Polaris guide, at the same time (about a minute; run it in the background).
# Run:  bash tools/polaris-cube/check_all.sh     It prints the end of each check, and its exit code.
cd "$(dirname "$0")/../.." || exit 1
export NODE_PATH=$(npm root -g)
T=$(mktemp -d)
git fetch -q origin main
run() { local n=$1; shift; "$@" > "$T/$n" 2>&1; echo "exit code $?" >> "$T/$n"; }
run model python3 guides/polaris-cube/model.py &
run cases python3 -B tools/polaris-cube/all_cases.py 300 &
run guide python3 tools/guide-check.py &
run rules python3 tools/guide-rules-check.py polaris-cube &
run links node tools/contents-links.js &
run fit node tools/cheat-sheet-fit.js &
run sharp node tools/pictures-sharp.cjs polaris-cube &
run app python3 tools/app-version-check.py &
wait
for f in "$T"/*; do echo "== $(basename "$f")"; grep -i polaris "$f"; tail -n 2 "$f"; done
bad=$(grep -L "^exit code 0$" "$T"/* | xargs -rn1 basename | tr "\n" " ")
rm -r "$T"
[ -z "$bad" ] && echo "all checks pass" || { echo "FAILED: $bad"; exit 1; }
