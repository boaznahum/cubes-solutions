#!/bin/bash
# The ten-minute clock of the page "Cube sessions" (Boaz, 2026-12-27: "update the artifact every ten minutes").
#   bash tools/manager/page_timer.sh        in the background, timeout 7200000; never two at once
# The script looks every ten minutes, not the manager: that costs no tokens (Boaz, 2026-12-27, 16:00 UTC: "create a
# script that does it, so it won't cost tokens"; the manager's long chat is read again at every wake). It ends, and so
# wakes the manager, only when a line of the page is no longer true:
#   - a role was taken, freed or is ready to end (the manager's own role doesn't count)
#   - an app has another version on main
#   - a session has another effort level (role.sh listen writes it in the role)
# and after an hour, for the look that a script can't do: does a session wait for a permission, was one deleted?
# Single commits don't wake: what a session has finished, it writes itself, and "role.sh listen me" brings it.
#   PAGE_WAIT=5 PAGE_TIMES=2 bash tools/manager/page_timer.sh       a short run, for a test
cd "$(dirname "$0")/../.." || exit 1
inbox=origin/claude/step2-video-inbox
state() {
  git fetch -q origin main claude/step2-video-inbox 2>/dev/null
  git grep -h -E '^(title|session|state|effort): ' $inbox -- roles/ ':!roles/manager.md' ':!roles/claude/' | paste -sd' ' | sed 's/ title: /\n/g'
  git grep 'export const VERSION' origin/main -- 'apps/*/src/version.js' | sed -E "s/^[^:]*:apps\/([^/]*)\/.*'(.*)'.*/app \1 is \2/"
}
a=$(state)
for _ in $(seq "${PAGE_TIMES:-6}"); do
  sleep "${PAGE_WAIT:-600}"; b=$(state)
  [ "$a" = "$b" ] && continue
  echo "Update the page. Changed:"; diff <(echo "$a") <(echo "$b") | grep '^[<>]'
  exit 0
done
echo "An hour, no role and no version changed. The hourly look: sessions that wait for a permission or are gone, the page, start me again."
