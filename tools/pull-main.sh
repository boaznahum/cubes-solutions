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
on=   # extra tools that are on live in this session's own copy of the settings (tools/extras.py): off for the merge, then on again, or git refuses it when main changes that file
if [ -f tools/extras.py ] && git ls-files -v .claude/settings.json | grep -q '^S' && ! git diff --quiet HEAD...origin/main -- .claude/settings.json; then
  on=$(python3 tools/extras.py | sed -n 's/: on$//p'); python3 tools/extras.py off > /dev/null 2>&1
fi
again() { local n; for n in $on; do python3 tools/extras.py on "$n" > /dev/null 2>&1; done; }
if git diff --quiet HEAD && git merge -q --no-edit origin/main >/dev/null 2>&1; then
  [ -z "$up" ] || git push -q origin "HEAD:refs/heads/$up" >/dev/null 2>&1
  paths=(rules CLAUDE.md how-to-create-a-cube .claude/skills ':!how-to-create-a-cube/designs')      # a design is read when it is built
  rules=$(git diff --name-only "$before" HEAD -- "${paths[@]}" | tr '\n' ' ')
  if [ -n "$rules" ]; then      # only what changed, never the whole file again (2027-01-01)
    diff=$(git diff -U0 "$before" HEAD -- "${paths[@]}" | grep -vE '^(diff|index|---|@@)')
    echo "Pulled main. Rules changed: $rules"
    if [ ${#diff} -le 1500 ]; then echo "This is all that changed, don't read the files again:"; printf '%s\n' "$diff"
    else echo "Don't read the files again, only what changed, and only of those that are yours: git diff -U0 ${before:0:10} $(git rev-parse --short=10 HEAD) -- FILE"; fi
  fi
else
  git merge --abort 2>/dev/null
  echo "main has new commits and could not be merged by itself: commit your work, then git merge origin/main."
fi
again
exit 0
