#!/bin/bash
# Waits for the 3x3 app session: a new message in 3X3-GUIDE-INBOX.md or a new commit on its branch. Prints what is new, and ends.
# Run it in the background; it looks every 30 seconds, and gives up after 110 minutes (exit 1).
#     bash wait.sh COMMIT [SEEN]      COMMIT: the app's commit tested last. SEEN: the inbox version read last (printed at the end)
app=refs/remotes/origin/claude/awesome-lamport-6dqlve box=refs/remotes/origin/claude/step2-video-inbox file=3X3-GUIDE-INBOX.md
look() { git fetch -q origin "+refs/heads/${app#refs/remotes/origin/}:$app" "+refs/heads/${box#refs/remotes/origin/}:$box" 2>/dev/null; now=$(git rev-parse --short "$app") note=$(git rev-parse --short "$box:$file"); }
look; seen=${2:-$note}
for _ in $(seq 220); do
  if [ "$note" != "$seen" ] || [[ "$now" != "$1"* && "$1" != "$now"* ]]; then
    [ "$note" != "$seen" ] && git show "$box:$file"
    git log --format='%h %s' "$1..$app"
    echo "COMMIT $now SEEN $note"; exit 0
  fi
  sleep 30; look
done
echo "nothing new in 110 minutes. COMMIT $now SEEN $note"; exit 1
