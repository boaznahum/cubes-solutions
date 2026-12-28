#!/bin/bash
# The bandaged QA's test of a commit before it goes to main: the drawing against main (tools/cube-infra/same_drawing.cjs, if the commit has it),
# the page photos, then the full qa.py --here. About 45 minutes: run it in the background.
#     bash tools/bandaged-5x5/qa_commit.sh COMMIT OUT     # OUT: an empty folder for the two work trees and the photos
set -u
commit=$1; out=$(realpath -m "$2"); cd "$(dirname "$0")/../.." || exit 1
git worktree add -q "$out/wt" "$commit" && git worktree add -q "$out/old" "$(git merge-base origin/main "$commit")" || exit 1
export NODE_PATH=$(npm root -g) PLAIN=1
cd "$out/wt" || exit 1
if [ -f tools/cube-infra/same_drawing.cjs ]; then echo "== same drawing"; node tools/cube-infra/same_drawing.cjs "$out/old" bandaged-5x5-step2; fi
echo "== photos"; cd apps/bandaged-5x5-step2 && python3 ../../tools/bandaged-5x5/video/tap_page_photos.py "$out/photos/drawn" 12 | tail -3
echo "== qa"; python3 test/qa.py --here --photos "$out/photos"
