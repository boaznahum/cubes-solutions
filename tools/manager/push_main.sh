#!/bin/bash
# Bring the last commit of the manager's branch to main: only the paths given, on top of the newest main, never forced.
#   bash tools/manager/push_main.sh [PATH ...]      default: tools/manager .claude/skills/manager
# Another session pushed in the same second? It begins again from the new main, up to five times.
# A file that others change too (how-to-create-a-cube/HOW-TO-MAKE-A-GUIDE.md): look first that yours has main's lines, `git diff origin/main -- FILE`.
cd "$(git rev-parse --show-toplevel)" || exit 1
paths=("$@"); [ $# -gt 0 ] || paths=(tools/manager .claude/skills/manager)
top=$(git rev-parse HEAD); dir=$(mktemp -d)/main
for try in 1 2 3 4 5; do
  git fetch -q origin main && git worktree add -q --detach "$dir" origin/main || exit 1
  git -C "$dir" checkout -q "$top" -- "${paths[@]}"
  if git -C "$dir" diff --cached --quiet; then echo "main has it already"; git worktree remove --force "$dir"; exit 0; fi
  git -C "$dir" commit -q -C "$top"
  if git -C "$dir" push -q origin HEAD:main; then git -C "$dir" log -1 --format='on main: %h %s'; git worktree remove --force "$dir"; exit 0; fi
  git worktree remove --force "$dir"; sleep 2
done
echo "not on main after five tries"; exit 1
