#!/bin/bash
# Keeps a session with main (Boaz, 2026-12-28: "make sure all sessions pull from main"). Run by the hooks in
# .claude/settings.json, at every start and before each message. Prints nothing when there is nothing to tell.
#   bash tools/pull-main.sh
cd "${CLAUDE_PROJECT_DIR:-.}" || exit 0
git fetch -q origin main 2>/dev/null || { echo "Could not fetch main: what you read may be old. Run git fetch origin main && git merge origin/main before you go on."; exit 0; }
[ "$(git rev-list --count HEAD..origin/main 2>/dev/null)" -gt 0 ] 2>/dev/null || exit 0
before=$(git rev-parse HEAD)
if git diff --quiet HEAD && git merge -q --no-edit origin/main >/dev/null 2>&1; then
  rules=$(git diff --name-only "$before" HEAD -- rules CLAUDE.md HOW-TO-MAKE-A-GUIDE.md apps/HOW-TO-MAKE-AN-APP.md .claude/skills | tr '\n' ' ')
  [ -z "$rules" ] || echo "Pulled main. Rules changed; read again those that are yours: $rules"
else
  git merge --abort 2>/dev/null
  echo "main has new commits and could not be merged by itself: commit your work, then git merge origin/main."
fi
exit 0
