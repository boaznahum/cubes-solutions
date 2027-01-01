#!/bin/bash
# Makes the commit that puts a guide's preview at https://boaznahum.github.io/cubes-solutions/preview/GUIDE/ (no page links to it).
#   bash tools/preview-to-site.sh GUIDE FOLDER "note at the top" HEADING-ID "commit message"
# Takes the guide from HEAD of this branch, on top of origin/main, in a worktree at FOLDER. Then: cd FOLDER && git push origin HEAD:main
set -e
git fetch -q origin main
[ -d "$2" ] && git worktree remove --force "$2"
git worktree add -q --detach "$2" origin/main
python3 tools/guide-preview.py "$1" HEAD "$2/preview/$1" "$3" "$4" > /dev/null
mkdir -p "$2/preview/$1/assets/logo" && cp guides/assets/logo/logo-round-big.webp "$2/preview/$1/assets/logo/"
cd "$2" && git add -A "preview/$1" && git status --short && git commit -qm "$5"
