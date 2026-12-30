#!/bin/bash
# Looks every 10 minutes and ends, and so wakes the SessionsWatcher, only when a session is due. No tokens while it waits.
# Due: a clear request (tools/role.sh clear-ask ROLE).
#   bash tools/sessions-watcher/wait.sh [SKIP-ROLE ...]     in the background, timeout 7200000; one at a time
# SKIP-ROLE: one that you put off on purpose (Boaz is writing there, a permission waits): it doesn't wake you this round.
cd "$(git rev-parse --show-toplevel)" || exit 1
while :; do
  sleep 600     # under the 2 hours that a background command may run, so the last look is not lost
  out=$(python3 tools/sessions-watcher/due.py)
  for skip in "$@"; do out=$(grep -v " $skip " <<<"$out"); done
  [ -z "$out" ] || { echo "$out"; exit 0; }
done
