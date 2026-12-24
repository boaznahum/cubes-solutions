#!/bin/bash
# Waits for a new message in an inbox file on the branch claude/step2-video-inbox (never on main: Boaz, 2026-12-24), prints the
# file, and ends. For two cloud sessions that can't message each other: each one writes in the other's file (tools/inbox-send.sh)
# and watches its own.
#
#     bash tools/inbox-watch.sh STEP2-INBOX.md [SEEN]     # run it in the background; it ends when the file changes
#     bash tools/inbox-watch.sh STEP2-INBOX.md now        # prints the file as it is, and ends
#
# SEEN is the version last read (the script prints it at the end), so a message that came between two runs isn't missed.
# Without SEEN it waits for a change from now on. It looks every 30 seconds (Boaz, 2026-12-24), and gives up after 110 minutes (exit 1): start it again.
file=$1 branch=claude/step2-video-inbox
ref=refs/remotes/origin/$branch
now() { git fetch -q origin "+refs/heads/$branch:$ref" 2>/dev/null; git rev-parse -q --verify "$ref:$file" || echo none; }
[ "$2" = now ] && seen="" || seen=${2:-$(now)}
for _ in $(seq 220); do
  new=$(now)
  if [ "$new" != "$seen" ] && [ "$new" != none ]; then
    git show "$ref:$file"
    echo "SEEN $new"
    exit 0
  fi
  sleep 30
done
echo "nothing new in 110 minutes. SEEN $seen"
exit 1
