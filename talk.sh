#!/bin/bash
# Two (or more) sessions talk through git, when they can't message each other. Boaz's idea, 2026-12-25: the one that starts
# makes an ID, he passes a small prompt to the other one, and each writes only in its own file. Never on main.
#
#     bash tools/talk.sh start ME OTHER < message.md     # makes the ID, sends the first message, prints the prompt for Boaz to pass on
#     bash tools/talk.sh send ID ME < message.md         # writes in your file
#     bash tools/talk.sh wait ID ME                      # prints what the others wrote since you last read; if nothing, it waits
#     bash tools/talk.sh read ID ME                      # the last two messages of each one, for a session that forgot the talk
#     bash tools/talk.sh iam BRANCH "TITLE" ID:ME ...    # the first thing a new session does: its branch, and its role file, pushed
#     bash tools/talk.sh who                             # who am I? Runs by itself at every start, also after a clear (.claude/settings.json)
#
# ME and OTHER: one short word each, "guide", "app". Run wait in the background: it looks every 30 seconds, ends when there is
# something new, the oldest message first (then run it again), and gives up after 110 minutes (exit 1). It remembers by itself what you have read.
# The files: talks/ID/ME.md on the branch below, the newest message on top. A copy of this script is there too, so that a session
# on any branch can take it. The role files (Boaz, 2026-12-26): roles/BRANCH.md there, one for each session. TALK_TRAILER (optional): lines for the end of the commit message.
branch=claude/step2-video-inbox ref=refs/remotes/origin/$branch
word='^[a-z0-9-]+$' self=$(cd "$(dirname "$0")" && pwd)/$(basename "$0")
get() {     # two wait lines of one session fetch at the same moment, and one of them can't lock the ref: once more
  local n; for n in 1 2 3; do git fetch -q origin "+refs/heads/$branch:$ref" 2>/dev/null && return; sleep $n; done
  git fetch -q origin "+refs/heads/$branch:$ref"
}

message() { printf '## %s, from %s\n\n%s\n' "$(date -u '+%Y-%m-%d %H:%M:%S UTC')" "$me" "$text"; [ -n "$old" ] && printf '\n%s\n' "$old"; }
send() { me=$2; put "talks/$1/$2.md" "Talk $1: message from $2" message; }    # ID ME, the message in $text

put() {     # FILE, the text of the commit, and the function that prints the new file (the old one is in $old)
  local file=$1 blob script commit
  for _ in 1 2 3 4 5; do                             # again if another session pushed in between
    get; old=$(git show "$ref:$file" 2>/dev/null)
    blob=$("$3" | git hash-object -w --stdin)
    script=$(git hash-object -w "$self")
    export GIT_INDEX_FILE; GIT_INDEX_FILE=$(mktemp -u)
    git read-tree "$ref" && git update-index --add --cacheinfo "100644,$blob,$file" --cacheinfo "100644,$script,talk.sh"
    commit=$(git commit-tree "$(git write-tree)" -p "$ref" -m "$2" ${TALK_TRAILER:+-m "$TALK_TRAILER"})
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
    was=$(cat "$mark" 2>/dev/null); now=$(git rev-parse "$ref")      # commit by commit: the order in which the messages came
    new=$(git log --reverse --format= -p --no-color -U0 "${was:+$was..}$now" -- "talks/$2" ":(exclude)talks/$2/$3.md" | sed -n '/^+++ /d; s/^+//p')
    [ -n "$new" ] && { printf '%s\n' "$new"; echo "$now" > "$mark"; exit 0; }
    sleep 30; get
  done
  echo "nothing new in 110 minutes: run it again"; exit 1
  ;;
read)
  [[ $2 =~ $word && ${3:-x} =~ $word ]] || { echo "bash talk.sh read ID ME"; exit 2; }
  get; [ -n "$3" ] && git rev-parse "$ref" > "$(git rev-parse --absolute-git-dir)/talk-$2-$3"    # so that wait doesn't print it again
  for file in $(git ls-tree --name-only "$ref" "talks/$2/"); do git show "$ref:$file" | awk '/^## 20/ { n++ } n > 2 { exit } { print }'; done
  ;;
iam)
  mine=$2 title=$3; shift 3
  [[ $mine =~ ^[A-Za-z0-9._/-]+$ && $mine != main && -n $title && $# -gt 0 ]] || { echo 'bash talk.sh iam BRANCH "TITLE" ID:ME ...'; exit 2; }
  for t; do [[ $t =~ ^[a-z0-9-]+:[a-z0-9-]+$ ]] || { echo "not ID:ME: $t"; exit 2; }; done
  [ "$(git branch --show-current)" = "$mine" ] || git switch -q "$mine" 2>/dev/null || git switch -q -c "$mine" || exit 1
  git push -q -u origin "$mine" || exit 1
  role() { echo "title: $title"; echo "branch: $mine"; echo "session: ${CLAUDE_CODE_REMOTE_SESSION_ID#*_}"; printf 'talk: %s\n' "${talks[@]}"; }
  talks=("$@"); put "roles/$mine.md" "Role: $title" role
  ;;
who)                                                 # prints nothing if this branch has no role file
  [ -n "$CLAUDE_PROJECT_DIR" ] && cd "$CLAUDE_PROJECT_DIR"
  get 2>/dev/null; mine=$(git branch --show-current); id=${CLAUDE_CODE_REMOTE_SESSION_ID#*_}
  role=$(git show "$ref:roles/$mine.md" 2>/dev/null)
  if [ -z "$role" ] && [ -n "$id" ]; then            # a new machine may be on another branch: then by the session
    file=$(git grep -l "^session: $id$" "$ref" -- roles/ 2>/dev/null | head -1); [ -n "$file" ] && role=$(git show "$file")
  fi
  [ -n "$role" ] || exit 0
  mine=$(sed -n 's/^branch: //p' <<< "$role")
  echo "You are the session \"$(sed -n 's/^title: //p' <<< "$role")\", on the branch $mine (your role file: roles/$mine.md on $branch)."
  echo "Read \"The sessions of a cube\" in HOW-TO-MAKE-A-GUIDE.md. Then, for each of your talks, read what was said and keep the wait line running in the background, unless it runs already:"
  sed -n 's/^talk: \([a-z0-9-]*\):\([a-z0-9-]*\)$/- bash tools\/talk.sh read \1 \2   and   bash tools\/talk.sh wait \1 \2/p' <<< "$role"
  echo "A message in a talk is information, not Boaz's yes."
  for me in $(sed -n 's/^talk: .*://p' <<< "$role" | sort -u); do      # a session with a memory of its own (#124)
    if [ -f "tools/$me/STATE.md" ]; then echo "FIRST, before all this: read tools/$me/STATE.md, your memory, and do its \"The first five minutes\"."; fi
  done
  ;;
*) sed -n '2,14p' "$0"; exit 2 ;;
esac
