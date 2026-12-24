#!/bin/bash
# Waits for a new message in an inbox file on main, prints the file, and ends. For two cloud sessions that can't message
# each other: each one writes in the other's file and pushes, and watches its own.
#
#     bash tools/inbox-watch.sh tools/bandaged-5x5/VIDEO-INBOX.md [SEEN]     # run it in the background; it ends when the file changes
#
# SEEN is the version last read (the script prints it at the end), so a message that came between two runs isn't missed.
# Without SEEN it waits for a change from now on. It looks once a minute, and gives up after 110 minutes (exit 1): start it again.
file=$1
now() { git fetch -q origin main 2>/dev/null; git rev-parse -q --verify "origin/main:$file" || echo none; }
seen=${2:-$(now)}
for _ in $(seq 110); do
  new=$(now)
  if [ "$new" != "$seen" ] && [ "$new" != none ]; then
    git show "origin/main:$file"
    echo "SEEN $new"
    exit 0
  fi
  sleep 60
done
echo "nothing new in 110 minutes. SEEN $seen"
exit 1
