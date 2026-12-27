#!/bin/bash
# The ten-minute clock of the page "Cube sessions" (Boaz, 2026-12-27: "update the artifact every ten minutes").
#   bash tools/manager/page_timer.sh        in the background, timeout 7200000; never two at once
# Every ten minutes it looks at the talks, the roles and main. Something moved: it prints what, and ends, which wakes
# the manager, who corrects ROWS in sessions_page.py, makes the page, updates the artifact and starts this again.
# Nothing moved: the page is still true, and it waits ten minutes more. After 110 quiet minutes it ends with "quiet".
cd "$(dirname "$0")/../.." || exit 1
inbox=origin/claude/step2-video-inbox
get() { git fetch -q origin main claude/step2-video-inbox 2>/dev/null; }
get; a=$(git rev-parse $inbox) b=$(git rev-parse origin/main)
for _ in $(seq 11); do
  sleep 600; get
  new=$(git log --format='%h %an: %s' "$a..$inbox" "$b..origin/main" 2>/dev/null)
  [ -n "$new" ] || continue
  echo "Ten minutes: update the page. Moved since the last time:"; echo "$new" | cut -c1-160 | head -40
  bash tools/role.sh list 2>/dev/null | cut -c1-100
  exit 0
done
echo "quiet: nothing moved for 110 minutes. Start me again."
