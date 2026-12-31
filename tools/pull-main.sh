#!/bin/bash
# Keeps a session with main (Boaz, 2026-12-28: "make sure all sessions pull from main"). Run by the hooks in
# .claude/settings.json, at every start and before each message. Prints nothing when there is nothing to tell.
# A branch that had nothing unpushed gets the merge pushed too: otherwise the session is woken only to push it.
#   bash tools/pull-main.sh
# It also notes this session's last step and context, and says when a clear is due (role.sh step): no timer does it.
cd "${CLAUDE_PROJECT_DIR:-.}" || exit 0
[ ! -f tools/role.sh ] || bash tools/role.sh step < /dev/null
git fetch -q origin main 2>/dev/null || exit 0
[ "$(git rev-list --count HEAD..origin/main 2>/dev/null)" -gt 0 ] 2>/dev/null || exit 0
before=$(git rev-parse HEAD)
up=$(git rev-parse --abbrev-ref '@{u}' 2>/dev/null) up=${up#origin/}
[ -z "$up" ] || [ "$up" = main ] || [ "$(git rev-list --count '@{u}..HEAD' 2>/dev/null)" != 0 ] && up=
if git diff --quiet HEAD && git merge -q --no-edit origin/main >/dev/null 2>&1; then
  [ -z "$up" ] || git push -q origin "HEAD:refs/heads/$up" >/dev/null 2>&1
  rules=$(git diff --name-only "$before" HEAD -- rules CLAUDE.md HOW-TO-MAKE-A-GUIDE.md apps/HOW-TO-MAKE-AN-APP.md .claude/skills | tr '\n' ' ')
  [ -z "$rules" ] || echo "Pulled main. Rules changed; read again those that are yours: $rules"
else
  git merge --abort 2>/dev/null
  echo "main has new commits and could not be merged by itself: commit your work, then git merge origin/main."
fi
exit 0
