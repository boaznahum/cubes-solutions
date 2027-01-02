#!/bin/bash
# Two (or more) sessions talk through git, when they can't message each other. Boaz's idea, 2026-12-25: the one that starts
# makes an ID, he passes a small prompt to the other one, and each writes only in its own file. Never on main.
#
#     bash tools/talk.sh start ME OTHER < message.md     # makes the ID, sends the first message, prints the prompt for Boaz to pass on
#     bash tools/talk.sh send ID ME [TO] < message.md    # writes in your file, and says whom to ring: a push alone wakes nobody (Boaz, 2026-12-31)
#                                                        # TO: only for that one, without it for all of the talk
#     bash tools/talk.sh wait ID ME                      # prints what the others wrote since you last read; if nothing, it waits
#     bash tools/talk.sh read ID ME                      # the last two messages of each one, for a session that forgot the talk
# Who a session is (its role, talks and memory): tools/role.sh.
#
# ME and OTHER: one short word each, "guide", "app". Run wait in the background: it looks every 30 seconds, ends when there is
# something new for you, the oldest message first (then run it again), and gives up after 55 minutes (exit 1): the cache of a session lasts
# an hour, so a wake before that is cheap (Boaz, 2026-12-29). It remembers by itself what you have read.
# Every message has a number, "message ID:ME:N": a reply names it, and the same one is never handled twice.
# The files: talks/ID/ME.md on the branch below, the newest message on top. A copy of this script is there too, so that a session
# on any branch can take it. TALK_TRAILER (optional): lines for the end of the commit message.
branch=claude/step2-video-inbox ref=refs/remotes/origin/$branch
common=${TALK_COMMON:-white-white-324}      # the talk of all roles: everybody can be reached there by the role id, also a role without a line for it
word='^[a-z0-9-]+$' self=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/talk.sh
get() {     # two wait lines of one session fetch at the same moment, and one of them can't lock the ref: once more
  local n; for n in 1 2 3; do git fetch -q origin "+refs/heads/$branch:$ref" 2>/dev/null && return; sleep $n; done
  git fetch -q origin "+refs/heads/$branch:$ref"
}

number() { echo $(($(grep -c '^## 20' <<< "$old") + 1)); }    # of the next message in the file $old; the file only grows
message() { printf '## %s, from %s%s, message %s\n\n%s\n' "$(date -u '+%Y-%m-%d %H:%M:%S UTC')" "$me" "${to:+, to $to}" "$talk:$me:$(number)" "$text"; [ -n "$old" ] && printf '\n%s\n' "$old"; }
send() {    # ID ME [TO], the message in $text
  talk=$1 me=$2 to=$3
  put "talks/$1/$2.md" "Talk $1: message from $2" message && echo "message $talk:$me:$(number)"
}

people() {    # TALK: who reads it, "ROLE NAME": the name in this talk; in the common talk also each other role, by its id
  local f id role t; for f in $(git ls-tree --name-only "$ref" roles/ | grep '\.md$'); do
    role=$(git show "$ref:$f"); id=$(basename "$f" .md); t=$(sed -n "s/^talk: $1://p" <<< "$role")
    [ -n "$t" ] || { [ "$1" = "$common" ] && grep -q '^title: ' <<< "$role" && t=$id; }; for t in $t; do echo "$id $t"; done
  done
}

known() {     # TALK TO: does somebody read it under this name or role id? A talk of sessions without a role: nobody knows
  [ "$2" != usage ] || return 0      # not a role: tools/usage_report.py asks hw for a count under this name, and reads the answer in the talk
  local all; all=$(people "$1"); [ -n "$all" ] || return 0
  grep -qE "(^| )$2( |$)" <<< "$all" && return 0
  echo "NOT SENT: nobody in $1 is \"$2\". There are: $(grep -v '^manager ' <<< "$all" | awk '{ print ($1 == $2 ? $1 : $1 " (" $2 ")") }' | paste -sd, | sed 's/,/, /g')."
  [ "$2" != manager ] || echo "To the manager: bash tools/manager/wake.sh add YOUR-ROLE < message.md"; return 1
}

bell() {    # TALK ME TO MESSAGE-NUMBER: whom the sender must ring. Nobody listens on a timer any more
  local role id t sid; while read -r id t; do
    [ -n "$id" ] && [ "$t" != "$2" ] && [ "$id" != "$2" ] || continue; role=$(git show "$ref:roles/$id.md")
    if [ -n "$3" ]; then [ "$t" = "$3" ] || [ "$id" = "$3" ] || continue; else grep -q "^talk: $1:" <<< "$role" || continue; fi      # to all: those with a line for this talk
    case $id in hw|hw-*) [ -z "$3" ] || echo "($id reads its inbox by itself: don't ring)"; continue ;;
      manager) [ -z "$3" ] || echo "(the manager reads its background queue, not this talk: wake.sh add)"; continue ;; esac
    sid=$(sed -n 's/^session: //p' <<< "$role")
    if [ -n "$sid" ] && grep -q '^state: working' <<< "$role"; then echo "RING $id NOW, nobody listens: send_message, session_id session_$sid, message \"inbox: message $4\""
    elif [ -n "$3" ]; then echo "($id is not at work: it reads this when it is started again)"; fi
  done <<< "$(people "$1")"; return 0
}

listening() { [ $((SECONDS - ${started:=$SECONDS})) -lt "${LISTEN_SECONDS:-3300}" ]; }    # 55 minutes; a test sets less
pause() { sleep "${LISTEN_STEP:-30}"; }

put() {     # FILE, the text of the commit, and the function that prints the new file (the old one is in $old)
  local file=$1 blob script commit try
  for try in 1 2 3 4 5 6 7 8 9 10 11 12; do          # again if another session pushed in between; each time a longer random pause, so that many at once don't meet again
    get; old=$(git show "$ref:$file" 2>/dev/null)
    blob=$("$3" | git hash-object -w --stdin)
    script=$(git hash-object -w "$self")
    export GIT_INDEX_FILE; GIT_INDEX_FILE=$(mktemp -u)
    git read-tree "$ref" && git update-index --add --cacheinfo "100644,$blob,$file" --cacheinfo "100644,$script,talk.sh"
    commit=$(git commit-tree "$(git write-tree)" -p "$ref" -m "$2" ${TALK_TRAILER:+-m "$TALK_TRAILER"})
    rm -f "$GIT_INDEX_FILE"; unset GIT_INDEX_FILE
    git push -q origin "$commit:refs/heads/$branch" 2>/dev/null && { echo "sent: $file"; return 0; }
    [ "$try" = 12 ] || sleep "$((RANDOM % (try < 6 ? try + 1 : 6))).$((RANDOM % 10))"
  done
  echo "NOT SENT: $file. Twelve tries, the branch $branch took none. Do it again."; return 1
}

limit=350000     # tokens in the context: the ❗ and the place in Boaz's clear list (Boaz, 2027-01-01, Q-046a); also in show-time.py and due.py
context() {      # the tokens in this session's context, from its record: after its last answer, or after a compaction. Nothing: unknown. Without jq, which the computer at home hasn't
  local f; for f in "$HOME"/.claude/projects/*/"$CLAUDE_CODE_SESSION_ID".jsonl; do [ -n "$CLAUDE_CODE_SESSION_ID" ] && [ -f "$f" ] || continue
    tail -n 2000 "$f" | grep -E '"type": ?"assistant"|"subtype": ?"compact_boundary"' | grep -vE '"isSidechain": ?true' | awk '
      function n(k,  a) { if (!match($0, "\"" k "\": ?[0-9]+")) return 0; a = substr($0, RSTART, RLENGTH); sub(/.*: ?/, "", a); return a + 0 }
      { if ($0 ~ /"compact_boundary"/) u = n("postTokens"); else u = n("input_tokens") + n("cache_read_input_tokens") + n("cache_creation_input_tokens") + n("output_tokens"); if (u) used = u } END { if (used) print used }'; done
}
over() { [ "${1:-0}" -ge "$limit" ]; }      # TOKENS
runs() {    # the computer at home only: its model, effort and size to runs/hw.md, when they change (the size: when it passes the limit, up or down). Read by the manager's watcher and page,
            # so no Claude is ever asked (Boaz, 2026-12-28). Nothing is assumed: what can't be read is left out.
  local m="" f
  for f in "$HOME"/.claude/projects/*/"$CLAUDE_CODE_SESSION_ID".jsonl; do [ -n "$CLAUDE_CODE_SESSION_ID" ] && [ -f "$f" ] &&
    m=$(grep '"type":"assistant"' "$f" | grep -o '"model":"claude-[a-z0-9-]*"' | tail -1 | cut -d'"' -f4); done
  [ -n "$m$CLAUDE_EFFORT" ] || return 0
  new=$(echo "title: hw"; echo "session: 01YRgLpYm78de65kZ4M4DSwV"; [ -z "$CLAUDE_EFFORT" ] || echo "effort: $CLAUDE_EFFORT"; [ -z "$m" ] || echo "model: $m")
  local old used was; old=$(git show "$ref:runs/hw.md" 2>/dev/null); used=$(context); was=$(sed -n 's/^context: //p' <<< "$old")
  if [ "$new" = "$(grep -v '^context: ' <<< "$old")" ] && { [ -z "$used" ] || { [ -n "$was" ] && [ "$(over "$used"; echo $?)" = "$(over "$was"; echo $?)" ]; }; }; then return 0; fi
  [ -z "${used:=$was}" ] || new+=$'\n'"context: $used"
  said() { printf '%s\n' "$new"; }; put runs/hw.md "hw: model, effort, size" said > /dev/null
}

news() {    # ID ME [ROLE] [only]: prints what the others wrote since the last time; false if nothing. ROLE: the role id, a message to it is for me too. only: nothing that is for all
  local mark was now new; mark=$(git rev-parse --absolute-git-dir)/talk-$1-$2
  was=$(cat "$mark" 2>/dev/null); now=$(git rev-parse "$ref")        # commit by commit: the order in which the messages came
  new=$(git log --reverse --format= -p --no-color -U0 "${was:+$was..}$now" -- "talks/$1" ":(exclude)talks/$1/$2.md" | sed -n '/^+++ /d; s/^+//p')
  [ -n "$new" ] || return 1
  echo "$now" > "$mark"
  new=$(awk -v me="$2" -v id="${3:-$2}" -v only="$4" 'BEGIN { keep = !only }        # a message "to" another one is not for me
    /^## 20[0-9-]+ [0-9:]+ UTC, from / { keep = !only; if (match($0, /, to [a-z0-9-]+/)) { to = substr($0, RSTART + 5, RLENGTH - 5); keep = (to == me || to == id) } } keep' <<< "$new")
  # the first time the whole history is new (170,000 characters for the Designer): the newest first, at most 2,000 characters
  # (designs/short-start), and how many older ones there are
  [ -n "$was" ] || new=$(LC_ALL=C.UTF-8 awk -v max="${NEWS_FIRST:-2000}" -v talk="$1" -v ref="${ref#refs/remotes/}" '/^## 20[0-9-]+ [0-9:]+ UTC, from / { n++ } { text[n] = text[n] $0 "\n" }
    END { place = ref ":talks/" talk "/, each sender a file: git show"
      for (i = n; i > 0 && length(text[i]) <= max - used; i--) { used += length(text[i]); printf "%s", text[i] }
      if (i == n && n) { printf "%s\n(cut here: the whole message is in %s)\n", substr(text[i], 1, max), place; i-- }
      if (i > 0) print "(your first look at talk " talk ", the newest first. " i " older ones are in " place ")" }' <<< "$new")
  [ -n "$new" ] && printf '%s\n' "$new"
}

[ "${BASH_SOURCE[0]}" = "$0" ] || return 0           # role.sh takes the functions above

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
  [[ $2 =~ $word && $3 =~ $word && ${4:-x} =~ $word ]] || { echo "bash talk.sh send ID ME [TO] < message.md"; exit 2; }
  text=$(cat); [ -n "$text" ] || { echo "no message"; exit 1; }
  get; git cat-file -e "$ref:talks/$2" 2>/dev/null || { echo "no talk has the ID $2"; exit 1; }
  [ -z "$4" ] || known "$2" "$4" || exit 1
  send "$2" "$3" "$4" || exit 1
  bell "$2" "$3" "$4" "$talk:$me:$(number)"
  ;;
wait)
  [[ $2 =~ $word && $3 =~ $word ]] || { echo "bash talk.sh wait ID ME"; exit 2; }
  get; git cat-file -e "$ref:talks/$2" 2>/dev/null || { echo "no talk has the ID $2"; exit 1; }
  while listening; do [ "$3" != hw ] || runs; news "$2" "$3" && exit 0; pause; get; done
  echo "nothing new: run it again"; exit 1
  ;;
read)
  [[ $2 =~ $word && ${3:-x} =~ $word ]] || { echo "bash talk.sh read ID ME"; exit 2; }
  get; [ -n "$3" ] && git rev-parse "$ref" > "$(git rev-parse --absolute-git-dir)/talk-$2-$3"    # so that wait doesn't print it again
  for file in $(git ls-tree --name-only "$ref" "talks/$2/"); do git show "$ref:$file" | awk '/^## 20/ { n++ } n > 2 { exit } { print }'; done
  ;;
who|iam|be|save) exec bash "$(dirname "$self")/role.sh" "$@" ;;      # older sessions still call it here
*) sed -n '2,9p' "$0"; exit 2 ;;
esac
