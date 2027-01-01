#!/bin/bash
# Puts the version of the Bandaged 3x3 app that the QA approved on main: the app's folder of exactly that commit, the tools that are named, and the cells of this app in CAPABILITIES.md. Only after the QA's "approved".
#   bash tools/bandaged-3x3-tiles/publish_app.sh COMMIT "message" FOLDER [tools/bandaged-3x3-tiles/FILE ...]      FOLDER: a new one, outside the repository; afterwards the live tests run there, then: git worktree remove FOLDER
# First look that main has nothing else in the app's folder:   git log COMMIT..origin/main -- apps/bandaged-3x3-tiles
set -e
commit=$1 message=$2 folder=$3; shift 3; cd "$(dirname "$0")/../.."
git fetch -q origin main; git worktree add -q --detach "$folder" origin/main; cd "$folder"
git checkout -q "$commit" -- apps/bandaged-3x3-tiles "$@"
python3 - "$commit" <<'P'
import subprocess, sys
p = 'how-to-create-a-cube/CAPABILITIES.md'; L = open(p).read().split('\n')
mine = {l.split(' | ')[0]: l for l in subprocess.run(['git', 'show', f'{sys.argv[1]}:{p}'], capture_output=True, text=True, check=True).stdout.split('\n') if l.startswith('|')}
for i, l in enumerate(L):      # the last column is this app
    m = mine.get(l.split(' | ')[0])
    if l.startswith('|') and m and m.endswith('| yes |') and not l.endswith('| yes |') and ' | ' in l: L[i] = l.rsplit(' | ', 1)[0] + ' | yes |'; print('cell:', l[:80])
open(p, 'w').write('\n'.join(L))
P
git add -A; git diff --cached --quiet "$commit" -- apps/bandaged-3x3-tiles || { echo "WRONG: the app is not the approved one"; exit 1; }
git diff --cached --stat | tail -4; python3 tools/app-version-check.py | grep bandaged-3x3-tiles
git commit -qm "$message"; git push origin HEAD:main; git log --oneline -1
