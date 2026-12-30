#!/bin/bash
# Put one commit on main, also while other sessions push: takes the newest main, puts the commit on top, pushes, and tries again when somebody was faster. Says "ON MAIN" only when origin/main really has it.
#   bash tools/cube-infra/to_main.sh COMMIT && tell the others       exit 1: not on main, for a conflict or after 6 tries
cd "$(dirname "$0")/../.." || exit 2; c=$(git rev-parse --verify "$1^{commit}") || exit 2; d=$(mktemp -d)/main
for i in 1 2 3 4 5 6; do
  git fetch -q origin main; git worktree add -q --detach "$d" origin/main || exit 2
  if ! git -C "$d" cherry-pick "$c" > /dev/null 2>&1; then echo "NOT ON MAIN, conflict in: $(git -C "$d" diff --name-only --diff-filter=U | tr '\n' ' ')"; git worktree remove --force "$d"; exit 1; fi
  new=$(git -C "$d" rev-parse HEAD); git -C "$d" push -q origin HEAD:main 2> /dev/null; git worktree remove --force "$d"; git fetch -q origin main
  if git merge-base --is-ancestor "$new" origin/main; then echo "ON MAIN: $(git log -1 --format='%h %s' "$new")"; exit 0; fi; sleep $((RANDOM % 4 + 1))
done
echo "NOT ON MAIN after 6 tries"; exit 1
