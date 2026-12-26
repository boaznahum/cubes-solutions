#!/bin/bash
# Two (or more) sessions talk through git, when they can't message each other. Boaz's idea, 2026-12-25: the one that starts
# makes an ID, he passes a small prompt to the other one, and each writes only in its own file. Never on main.
#
#     bash tools/talk.sh start ME OTHER < message.md     # makes the ID, sends the first message, prints the prompt for Boaz to pass on
#     bash tools/talk.sh send ID ME < message.md         # writes in your file
#     bash tools/talk.sh wait ID ME                      # prints what the others wrote since you last read; if nothing, it waits
#
# ME and OTHER: one short word each, "guide", "app". Run wait in the background: it looks every 30 seconds, ends when there is
# something new (then run it again), and gives up after 110 minutes (exit 1). It remembers by itself what you have read.
# The files: talks/ID/ME.md on the branch below, the newest message on top. A copy of this script is there too, so that a session
# on any branch can take it. TALK_TRAILER (optional): lines for the end of the commit message.
branch=claude/step2-video-inbox ref=refs/remotes/origin/$branch
word='^[a-z0-9-]+$' self=$(cd "$(dirname "$0")" && pwd)/$(basename "$0")
get() { git fetch -q origin "+refs/heads/$branch:$ref"; }

send() {    # ID ME, the message in $text
  local file=talks/$1/$2.md old blob script commit
  for _ in 1 2 3 4 5; do                             # again if another session pushed in between
    get; old=$(git show "$ref:$file" 2>/dev/null)
    blob=$({ printf '## %s, from %s\n\n%s\n' "$(date -u '+%Y-%m-%d %H:%M UTC')" "$2" "$text"; [ -n "$old" ] && printf '\n%s\n' "$old"; } | git hash-object -w --stdin)
    script=$(git hash-object -w "$self")
    export GIT_INDEX_FILE; GIT_INDEX_FILE=$(mktemp -u)
    git read-tree "$ref" && git update-index --add --cacheinfo "100644,$blob,$file" --cacheinfo "100644,$script,talk.sh"
    commit=$(git commit-tree "$(git write-tree)" -p "$ref" -m "Talk $1: message from $2" ${TALK_TRAILER:+-m "$TALK_TRAILER"})
    rm -f "$GIT_INDEX_FILE"; unset GIT_INDEX_FILE
    git push -q origin "$commit:refs/heads/$branch" 2>/dev/null && { echo "sent: $file"; return 0; }
    sleep $((RANDOM % 4 + 1))
  done
  echo "not sent"; return 1
}

case $1 in
start)
  [[ $2 =~ $word && $3 =~ $word ]] || { echo "bash talk.sh start ME OTHER < message.md"; exit 2; }
  words=(red blue green orange yellow white); id=${words[RANDOM % 6]}-${words[RANDOM % 6]}-$((RANDOM % 900 + 100)); text=$(cat)
  [ -n "$text" ] || { echo "no message"; exit 1; }
  send "$id" "$2" || exit 1
  cat <<P

The prompt for the other session:

Another session ("$2") wants to talk to you through git. The ID is $id, and you are "$3".
Get the script: git fetch origin $branch && git show FETCH_HEAD:talk.sh > .git/talk.sh
Read its message: bash .git/talk.sh wait $id $3
Answer: bash .git/talk.sh send $id $3 < message.md
Then run the wait line again in the background, each time, until the work is done.
P
  ;;
send)
  [[ $2 =~ $word && $3 =~ $word ]] || { echo "bash talk.sh send ID ME < message.md"; exit 2; }
  text=$(cat); [ -n "$text" ] || { echo "no message"; exit 1; }
  get; git cat-file -e "$ref:talks/$2" 2>/dev/null || { echo "no talk has the ID $2"; exit 1; }
  send "$2" "$3"
  ;;
wait)
  [[ $2 =~ $word && $3 =~ $word ]] || { echo "bash talk.sh wait ID ME"; exit 2; }
  mark=$(git rev-parse --absolute-git-dir)/talk-$2-$3
  get; git cat-file -e "$ref:talks/$2" 2>/dev/null || { echo "no talk has the ID $2"; exit 1; }
  for _ in $(seq 220); do
    was=$(cat "$mark" 2>/dev/null || git hash-object -t tree /dev/null); now=$(git rev-parse "$ref")
    new=$(git diff --no-color -U0 "$was" "$now" -- "talks/$2" ":(exclude)talks/$2/$3.md" | sed -n '/^+++ /d; s/^+//p')
    [ -n "$new" ] && { printf '%s\n' "$new"; echo "$now" > "$mark"; exit 0; }
    sleep 30; get
  done
  echo "nothing new in 110 minutes: run it again"; exit 1
  ;;
*) sed -n '2,13p' "$0"; exit 2 ;;
esac
