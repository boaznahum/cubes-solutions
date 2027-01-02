#!/bin/bash
# What both QAs tested, as one commit on top of main, without previews/ (its pictures must not come into main's history). It pushes nothing: look at it, test it, then `git -C DIR push origin HEAD:main`.
#   bash tools/cube-infra/for_main.sh DIR MESSAGE_FILE COMMIT [MORE COMMITS...]      DIR: a new folder, for the worktree
set -e; dir=$1 text=$(realpath "$2"); shift 2; set -- $(git rev-parse "$@"); git fetch -q origin main; git worktree add -q --detach "$dir" origin/main; cd "$dir"
for c in "$@"; do git merge -q --squash "$c"; git rm -rqf --ignore-unmatch previews; [ -z "$(git status --porcelain)" ] || git commit -q -F "$text"; done
git log --oneline origin/main..HEAD; git diff --stat origin/main | tail -40
for c in "$@"; do echo "not the same as in $c, or only here:"; git diff --stat "$c" HEAD -- apps tools/cube-infra | tail -5; done
