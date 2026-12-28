#!/usr/bin/env bash
# The small tests of the page (buttons, pace, a picture that the phone takes away), two at a time; what is wrong, and how many are ok.
#   bash apps/2x2/test/pages.sh OUTDIR      some minutes: run it in the background
S=${1:?a folder for the output}; export NODE_PATH=$(npm root -g); cd "$(dirname "$0")/.."
for f in "skip fast" "pace picture_lost"; do for t in $f; do (timeout 280 node "test/$t.cjs" > "$S/$t.txt" 2>&1; echo "exit $?" >> "$S/$t.txt") & done; wait; done
for t in skip fast pace picture_lost; do echo "== $t"; grep -v "^ok" "$S/$t.txt" | head -12; grep -c "^ok" "$S/$t.txt"; done
