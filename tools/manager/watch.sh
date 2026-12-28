#!/bin/bash
# Watches the open teams without tokens: it ends, and so wakes the manager, only when something may be wrong (Boaz, 2026-12-28:
# "if something is broke again, or all application are idle, make sure the manager call me").
#   bash tools/manager/watch.sh [MINUTES]      in the background, timeout 7200000; one at a time; only while teams are open
# QUIET: no open team has pushed or written in its talk for MINUTES (45). Look with get_session and list_events: does one wait for a
#        permission, or has it stopped? Get it going again; it can't without Boaz: queue, page, a message in the chat, call.py until.
# FAILED: GitHub's checks on main have been red for two looks, 20 minutes. Ask the QA; nobody repairs it: the same.
# NOBODY: no team is open any more: queue, page, a message in the chat, call.py until.
cd "$(git rev-parse --show-toplevel)" || exit 1
quiet=${1:-45}; last=""; since=$(date +%s); red=0; round=0
while :; do
  roles=$(bash tools/role.sh list 2>/dev/null) || roles=""
  if [ -n "$roles" ]; then
    open=$(grep 'session_' <<<"$roles" | awk '{print $1}' | grep -vx -e manager -e hw)
    [ -n "$open" ] || { echo "NOBODY: no team is open any more"; exit 0; }
    refs=(refs/heads/main refs/heads/claude/step2-video-inbox); for r in $open; do refs+=("refs/heads/claude/role-$r"); done
    now=$(git ls-remote origin "${refs[@]}" 2>/dev/null)
    if [ -n "$now" ] && [ "$now" != "$last" ]; then last=$now; since=$(date +%s); fi
    [ $(( $(date +%s) - since )) -lt $(( quiet * 60 )) ] || { echo "QUIET: nothing new for $quiet minutes from:" $open; exit 0; }
  fi
  if [ $((round % 2)) = 0 ]; then
    out=$(bash tools/checks.sh 2>/dev/null); [ $? = 1 ] && red=$((red + 1)) || red=0
    [ $red -lt 3 ] || { echo "FAILED on main:"; grep -v -e success -e running <<<"$out"; exit 0; }
  fi
  round=$((round + 1)); sleep 300
done
