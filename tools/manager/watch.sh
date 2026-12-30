#!/bin/bash
# Watches the open teams without tokens. It never wakes anybody: what may be wrong goes to the manager's background queue
# (wake.sh), so the manager hears it at its next wake (Boaz, 2026-12-28). wake.sh wait starts it and ends it.
#   bash tools/manager/watch.sh [MINUTES]      only while teams are open
# STALLED: a session that the page shows as working did no step for 30 minutes (Boaz, 2026-12-28: "make sure it don't happen
#        again"): look at it (list_events) and get it going. So the states on the page must be true.
# QUIET: no open team has pushed or written in its talk for MINUTES (45). Look with get_session and list_events: does one wait for a
#        permission, or has it stopped? Get it going again; it can't without Boaz: queue, page, a message in the chat, a call (skill manager, part F, 6).
# FAILED: GitHub's checks on main have been red for two looks, 20 minutes. Ask the QA; nobody repairs it: the same.
# NOBODY: no team is open any more: queue, page, a message in the chat, a call (skill manager, part F, 6).
# WRONG: a session is not on the model and effort of its role (Boaz, 2026-12-28: "I want to get alert ... call me"): check with
# get_session, then a message in the chat and a call (skill manager, part F, 6). Each one is told once. It reads what the sessions wrote in their
# roles (role.sh), so it knows only what they recorded. The computer at home has no role session: its talk.sh wait writes
# runs/hw.md on the inbox branch. No session is ever asked: that costs tokens (Boaz, 2026-12-28: "everything goes through the script").
cd "$(git rev-parse --show-toplevel)" || exit 1
told="$(git rev-parse --absolute-git-dir)/watch-told"; touch "$told"
wrong() {   # "ID MODEL EFFORT" of every session that is not on what its role wants and wasn't told yet
  git fetch -q origin claude/step2-video-inbox || return 0
  local f role id m e want level
  for f in $(git ls-tree --name-only origin/claude/step2-video-inbox roles/ runs/); do
    role=$(git show "origin/claude/step2-video-inbox:$f"); id=$(basename "$f" .md)
    grep -q '^session: .' <<<"$role" || continue
    [[ $id != *-auditor ]] || continue      # Boaz chooses its model and effort at each start
    m=$(sed -n 's/^model: //p' <<<"$role"); e=$(sed -n 's/^effort: //p' <<<"$role")
    level=medium; case $id in manager|*-qa|sessions-watcher) want=sonnet ;; *) want=opus ;; esac
    { [ -z "$m" ] || [[ $m == claude-$want-* ]]; } && { [ -z "$e" ] || [ "$e" = "$level" ]; } && continue
    grep -qxF "$id $m $e" "$told" || echo "$id $m $e"
  done
}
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
report() { bash tools/manager/wake.sh add watch <<<"$1" >/dev/null; }
quiet=${1:-45}; last=""; since=$(date +%s); red=0; round=0
while :; do
  bad=$(wrong)
  [ -z "$bad" ] || { report "WRONG model or effort:"$'\n'"$bad" && echo "$bad" >> "$told"; }
  stuck=$(stalled)
  [ -z "$stuck" ] || report "STALLED, shown as working, no step for (minutes):"$'\n'"$stuck"
  roles=$(bash tools/role.sh list 2>/dev/null) || roles=""
  if [ -n "$roles" ]; then
    open=$(grep 'session_' <<<"$roles" | awk '{print $1}' | grep -vx -e manager -e hw)
    if [ -n "$open" ]; then sed -i '/^nobody$/d' "$told"
    else grep -qx nobody "$told" || { report "NOBODY: no team is open any more" && echo nobody >> "$told"; }; fi
    refs=(refs/heads/main refs/heads/claude/step2-video-inbox); for r in $open; do refs+=("refs/heads/claude/role-$r"); done
    now=$(git ls-remote origin "${refs[@]}" 2>/dev/null)
    if [ -n "$now" ] && [ "$now" != "$last" ]; then last=$now; since=$(date +%s); fi
    [ -z "$open" ] || [ $(( $(date +%s) - since )) -lt $(( quiet * 60 )) ] || { report "QUIET: nothing new for $quiet minutes from: $(echo $open)"; since=$(date +%s); }
  fi
  if [ $((round % 2)) = 0 ]; then
    out=$(bash tools/checks.sh 2>/dev/null); [ $? = 1 ] && red=$((red + 1)) || red=0
    [ $red -lt 3 ] || { report "FAILED on main:"$'\n'"$(grep -v -e success -e running <<<"$out")"; red=0; }
  fi
  round=$((round + 1)); sleep 300
done
