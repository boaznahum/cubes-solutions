#!/bin/bash
# One look at the open teams, without tokens and without a timer (Boaz, 2026-12-31): wake.sh take runs it at every wake of the manager.
# What may be wrong goes to the manager's background queue, once each. Between two wakes nobody looks.
#   bash tools/manager/watch.sh
# STALLED: a session that the page shows as working did no step for 30 minutes (Boaz, 2026-12-28: "make sure it don't happen
#        again"): look at it (list_events) and get it going. So the states on the page must be true.
# No report for silence alone: nobody is woken because time passed (Boaz, 2026-12-31: "no timer wake you periodically
# only messages"; the QUIET report, every 45 minutes, is gone).
# FAILED: GitHub's checks on main are red now. Look again (tools/checks.sh) before you tell anybody. Ask the QA; nobody repairs it: the same.
# NOBODY: no team is open any more: queue, page, a message in the chat, a call (skill manager, part F, 6).
# WRONG: a session is not on the model and effort of its role (Boaz, 2026-12-28: "I want to get alert ... call me"): check with
# get_session, then a message in the chat and a call (skill manager, part F, 6). Each one is told once. It reads what the sessions wrote in their
# roles (role.sh), so it knows only what they recorded. The computer at home has no role session: its talk.sh wait writes
# runs/hw.md on the inbox branch. No session is ever asked: that costs tokens (Boaz, 2026-12-28: "everything goes through the script").
here=$(cd "$(dirname "$0")" && pwd); cd "$(git rev-parse --show-toplevel)" || exit 1
told="$(git rev-parse --absolute-git-dir)/watch-told"; touch "$told"
wrong() {   # "ID MODEL EFFORT" of every session that is not on what its role wants and wasn't told yet
  git fetch -q origin claude/step2-video-inbox || return 0
  local f role id m e want level
  for f in $(git ls-tree --name-only origin/claude/step2-video-inbox roles/ runs/); do
    role=$(git show "origin/claude/step2-video-inbox:$f"); id=$(basename "$f" .md)
    grep -q '^session: .' <<<"$role" || continue
    [[ $id != *-auditor && $id != *-creator && $id != *-planner ]] || continue      # Boaz chooses their model at each start
    m=$(sed -n 's/^model: //p' <<<"$role"); e=$(sed -n 's/^effort: //p' <<<"$role")
    level=medium; case $id in manager|*-qa|sessions-watcher) want=sonnet ;; *) want=opus ;; esac
    [[ $id != *-qa ]] || ! git cat-file -e "origin/claude/step2-video-inbox:roles/${id%-qa}-creator.md" 2>/dev/null || want=opus      # a new cube
    { [ -z "$m" ] || [[ $m == claude-$want-* ]]; } && { [ -z "$e" ] || [ "$e" = "$level" ]; } && continue
    grep -qxF "$id $m $e" "$told" || echo "$id $m $e"
  done
}
shown() { local i rest n; while read -r i rest; do n=$(bash "$here/../role.sh" shown "$i" 2>/dev/null); echo "${n:-$i} $rest"; done; }      # the ids as people see them
stalled() { # "ID MINUTES" of every session that the page shows as working and that did no step for 30 minutes; told once
  git fetch -q origin claude/step2-video-inbox || return 0
  local sid f id at since now; now=$(date +%s)
  for sid in $(sed -n 's/.*"work", "[^"]*", "session_\([A-Za-z0-9]*\)".*/\1/p' tools/manager/sessions_page.py); do
    f=$(git grep -l "^session: $sid$" origin/claude/step2-video-inbox -- roles/ | head -1); id=${f##*/}; id=${id%.md}
    case $id in ""|manager|hw|sessions-watcher) continue ;; esac; [ "$sid" != 01YRgLpYDGDf9wvbULmxCJH7 ] || continue
    at=$(git show "origin/claude/step2-video-inbox:runs/$id.md" 2>/dev/null | sed -n 's/^last: //p')
    if [ -z "$at" ]; then git fetch -q origin "claude/role-$id" 2>/dev/null && at=$(git log -1 --format=%ct FETCH_HEAD); fi   # no record yet: its last commit
    since=$(git show "origin/claude/step2-video-inbox:roles/$id.md" | sed -n 's/^state: working since //p')   # a session just opened did not stall
    since=$(date -u -d "$since" +%s 2>/dev/null || echo 0); [ "${at:-0}" -ge "$since" ] || at=$since
    [ -n "$at" ] && [ $((now - at)) -gt 1800 ] || continue
    grep -qxF "stalled $id $at" "$told" || { echo "stalled $id $at" >> "$told"; echo "$id $(((now - at) / 60))"; }
  done
}
report() { bash "$here/wake.sh" add watch <<<"$1" >/dev/null; }
bad=$(wrong); [ -z "$bad" ] || { report "WRONG model or effort:"$'\n'"$(shown <<< "$bad")" && echo "$bad" >> "$told"; }
stuck=$(stalled); [ -z "$stuck" ] || report "STALLED, shown as working, no step for (minutes):"$'\n'"$(shown <<< "$stuck")"
roles=$(bash tools/role.sh list live 2>/dev/null) || roles=""
if [ -n "$roles" ]; then
  open=$(grep 'session_' <<<"$roles" | awk '{print $1}' | grep -vx -e manager)
  if [ -z "$open" ]; then grep -qx nobody "$told" || { report "NOBODY: no team is open any more" && echo nobody >> "$told"; }
  else sed -i '/^nobody$/d' "$told"; fi
fi
out=$(bash tools/checks.sh 2>/dev/null); if [ $? = 1 ]; then
  out=$(grep -v -e success -e running <<<"$out"); grep -qxF "$out" "$told" || { report "FAILED on main:"$'\n'"$out" && echo "$out" >> "$told"; }
fi
exit 0
