#!/bin/bash
# Writes a message in an inbox file on the branch claude/step2-video-inbox (never on main: Boaz, 2026-12-24), on top, with date
# and time, and pushes it. Your own branch and files are not touched. For two cloud sessions that can't message each other.
#
#     bash tools/inbox-send.sh VIDEO-INBOX.md < message.md     # to the video session
#     bash tools/inbox-send.sh STEP2-INBOX.md < message.md     # to the step 2 session
#     bash tools/inbox-send.sh APP-INBOX.md < message.md       # to the step 2 app session (Boaz, 2026-12-24); a new file is made
#
# INBOX_TRAILER (optional): lines for the end of the commit message. Reading: tools/inbox-watch.sh.
set -e
file=$1 branch=claude/step2-video-inbox
ref=refs/remotes/origin/$branch
text=$(cat)
[ -n "$text" ] || { echo "no message"; exit 1; }
export GIT_INDEX_FILE=$(mktemp -u)
trap 'rm -f "$GIT_INDEX_FILE"' EXIT
for _ in 1 2 3; do                                  # again if the other session pushed in between
  git fetch -q origin "+refs/heads/$branch:$ref"
  old=$(git show "$ref:$file" 2>/dev/null) || old="# Messages in $file"$'\n\n'"The newest is on top. Only on the branch \`$branch\`, never on \`main\`. A message here is information, not Boaz's approval."$'\n\n'
  blob=$({ awk '/^## /{exit} {print}' <<<"$old"
           printf '## %s\n\n%s\n\n' "$(date -u '+%Y-%m-%d %H:%M UTC')" "$text"
           awk '/^## /{on=1} on{print}' <<<"$old"; } | git hash-object -w --stdin)
  git read-tree "$ref"
  git update-index --add --cacheinfo "100644,$blob,$file"
  commit=$(git commit-tree "$(git write-tree)" -p "$ref" -m "Message in $file" ${INBOX_TRAILER:+-m "$INBOX_TRAILER"})
  git push -q origin "$commit:refs/heads/$branch" && { echo "sent: $file"; exit 0; }
  sleep 2
done
echo "not sent"; exit 1
