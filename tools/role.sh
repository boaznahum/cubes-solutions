#!/bin/bash
# The role of a session (Boaz, 2026-12-27: "sessions identified by role id, not branch"). Boaz uses it through the skill "manager".
#
#     bash tools/role.sh list [live] [CUBE]           # all roles: id, type, cube or computer, name, state. live: only those that a session has
#     bash tools/role.sh adopted                      # which live sessions know the new ids, and since when
#     bash tools/role.sh session hw:NAME NUMBER       # the number of the chat on a computer at home: there the manager rings it
#     bash tools/role.sh take qa:3x3                  # this session is the 3x3-qa from now on: branch, memory, talks, whom it reports to
#     bash tools/role.sh who                          # who am I? Runs by itself at every start, also after a clear (.claude/settings.json)
#     bash tools/role.sh news                         # what is new in all my talks, one look: at the start, when I am rung, before I end a turn
#     bash tools/role.sh issues                       # the open issues of my cube, one line each, * changed since my last look: the QA at the start
#     bash tools/role.sh save < memory.md             # commits are pushed to the branch of the role, and the memory is kept; I go on working
#     bash tools/role.sh silent                       # working sessions with a message that they haven't read: ring them
#     bash tools/role.sh clear-ask ID ...             # ask sessions to get ready for Boaz's /clear (the SessionsWatcher)
#     bash tools/role.sh clear-ready < memory.md      # saved; from 350,000 tokens on the manager tells Boaz he may type /clear; I go on working
#     bash tools/role.sh clears                       # Boaz's open clear requests, one line each, with the link: only sessions that hold 350,000 tokens or more now
#     bash tools/role.sh clear-check ID               # for the manager, when Boaz says "done": cleared after its request?
#     bash tools/role.sh done < memory.md             # my work has ended: all is saved and on main, I stay open and sleep; a shut-down needn't wake me
#     bash tools/role.sh closable [CUBE]              # a shut-down: who is closed without waking it, and who must be woken, and why; no tokens of theirs
#     bash tools/role.sh down < memory.md             # the same, and "ready to end": after that I begin nothing new; it prints whom I ask to close me
#     bash tools/role.sh ready 3x3                    # for the manager: ends when every session of that cube is ready to end
#     bash tools/role.sh free ID                      # for the manager, when that session is closed: the role waits for a new one
#     bash tools/role.sh proof CUBE [WORD]            # do they all reach each other? (skill manager, part D). Without WORD: gives a new one
#     bash tools/role.sh new ID "TITLE" TALK:ME ...   # for the manager: a new role      (drop ID: takes a role away)
#
# ID = TYPE:INSTANCE (Boaz, 2027-01-02): qa:3x3, app:bandaged-5x5, guide:bicube, video:polaris, auditor:3x3, creator:skewb; and manager, infra, designer, cloud, hw:boaz-hw.
# Said in any way it is the same: "3x3 qa", "the QA of the 3x3", 3x3-qa. Inside, in files and branches, it is 3x3-qa: norm() and shown() in talk.sh.
# hw:NAME = one more computer beside hw (Boaz, 2027-01-02): the same work, its own name in the talk, no orders meant for hw.
# The role is in roles/3x3-qa.md on the inbox branch: its session, its state, its talks. Its memory: memory/ID.md there.
# Its work: the branch claude/role-ID, whatever branch the session is on. Public, all of it: nothing private.
gitdir=$(cd "${CLAUDE_PROJECT_DIR:-.}" && git rev-parse --absolute-git-dir) || exit 0
here=$(cd "$(dirname "$0")" && pwd)
if [ ! "$here" -ef "$gitdir/role-tools" ]; then       # from a copy: take changes the branch, and with it these files
  mkdir -p "$gitdir/role-tools" && cp "$here/talk.sh" "$here/role.sh" "$gitdir/role-tools/" && mkdir -p "$gitdir/role-tools/manager" && cp "$here/manager/wake.sh" "$here/manager/watch.sh" "$gitdir/role-tools/manager/" && exec bash "$gitdir/role-tools/role.sh" "$@"
fi
. "$here/talk.sh"
cd "${CLAUDE_PROJECT_DIR:-.}" || exit 0
session=${CLAUDE_CODE_REMOTE_SESSION_ID#*_}

field() { sed -n "s/^$1: //p" <<< "$role"; }
ids() { git grep -l '^state: ' "$ref" -- roles/ | sed -n 's/^.*:roles\/\([^/]*\)\.md$/\1/p'; }
load() { role=$(git show "$ref:roles/$1.md" 2>/dev/null) && [ -n "$role" ]; }
due() {     # ID: no restarts by the SessionsWatcher since 2026-12-28: they broke the tree
  :
}
meant() {    # WORDS: the id inside; only a type ("guide"), or nothing that there is: says what there is, false
  local id all; id=$(norm "$*"); [ -n "$id" ] && load "$id" && { echo "$id"; return; }
  if [[ $id =~ ^($TYPES)$ ]]; then all=$(ids | while read -r i; do n=$(shown "$i"); [[ $n == "$id":* ]] && echo "$n"; done | paste -sd, | sed 's/,/, /g'); echo "Which $id? There are: $all"
  else echo "There is no role \"$*\". All roles: $(ids | while read -r i; do shown "$i"; done | paste -sd, | sed 's/,/, /g')"; fi; return 1
}
of_cube() {  # ID WORDS: does the role belong to this cube (or is it this one, or of this type)? No words: yes
  [ -z "$2" ] || [ "$2" = all ] || [ "$1" = "$(norm "$2")" ] || [ "${1%-*}" = "$(instance "$(tr 'A-Z _' 'a-z--' <<< "$2")")" ] || [ "$(shown "$1" | cut -s -d: -f1)" = "${2,,}" ]
}
mine() {    # my role: by the session; on the computer at home, where a session has no number, by the note in this work tree
  if [ -n "$session" ]; then local i; for i in $(ids); do load "$i" && [ "$(field session)" = "$session" ] && { echo "$i"; return; }; done; return 1; fi
  cat "$gitdir/role" 2>/dev/null
}
model() {   # the model that answered last, from the record of this session: it is read, never assumed (Boaz, 2026-12-28)
  local f; for f in "$HOME"/.claude/projects/*/"$CLAUDE_CODE_SESSION_ID".jsonl; do [ -n "$CLAUDE_CODE_SESSION_ID" ] && [ -f "$f" ] &&
    jq -r 'select(.type=="assistant" and (.isSidechain|not)) | .message.model // empty' "$f" 2>/dev/null | grep '^claude-' | tail -1; done
}
stamp() {   # ID: model or effort changed since the role was written? Write it again
  load "$1" && [ "$(field session)" = "$session" ] && [ -n "$session" ] || return 0
  local m; m=$(model)
  { [ -z "$m" ] || [ "$m" = "$(field model)" ]; } && { [ -z "$CLAUDE_EFFORT" ] || [ "$CLAUDE_EFFORT" = "$(field effort)" ]; } || write "$1" "$(field state)" "$session"
}
beat() {    # ID: when this session last did a step, to runs/ID.md, at most each 10 minutes; no tokens. The manager's watcher
            # reads it: a session that should work and does no step is found (Boaz, 2026-12-28)
  local f at="" old
  for f in "$HOME"/.claude/projects/*/"$CLAUDE_CODE_SESSION_ID".jsonl; do [ -n "$CLAUDE_CODE_SESSION_ID" ] && [ -f "$f" ] &&
    at=$(jq -r 'select(.type=="assistant" and (.isSidechain|not)) | .timestamp // empty' "$f" 2>/dev/null | tail -1); done
  [ -n "$at" ] && at=$(date -d "$at" +%s) || return 0
  old=$(git show "$ref:runs/$1.md" 2>/dev/null | sed -n 's/^last: //p')
  local used was; used=$(context); was=$(git show "$ref:runs/$1.md" 2>/dev/null | sed -n 's/^context: //p')
  # sooner than 10 minutes only when the context has just passed the limit of a clear request (due.py), up or down
  [ $((at - ${old:-0})) -ge 600 ] || { [ -n "$used" ] && [ "$(over "$used"; echo $?)" != "$(over "$was"; echo $?)" ]; } || return 0
  said() { printf 'title: %s\nsession: %s\nlast: %s\ncontext: %s\n' "$1" "$session" "$at" "${used:-0}"; }
  local who=$1; line() { said "$who"; }; put "runs/$1.md" "$1: last step" line > /dev/null
}
write() {   # ID STATE SESSION
  local id=$1 state=$2 who=$3
  text() { printf 'title: %s\nbranch: %s\nsession: %s\nstate: %s\n' "$title" "claude/role-$id" "$who" "$state"; printf 'talk: %s\n' $talks; [ -z "$effort" ] || printf 'effort: %s\n' "$effort"; [ -z "$used" ] || printf 'model: %s\n' "$used"; [ -z "$chat" ] || printf 'chat: %s\n' "$chat"; }
  # model and effort level of the session, for the page "Cube sessions": each one can read only its own (Boaz, 2026-12-27)
  local effort= used=; [ "$who" = "$session" ] && { effort=$CLAUDE_EFFORT; used=$(model); }
  local chat; chat=$(field chat)      # a computer at home: the number of its chat, by which it is rung (role.sh session)
  title=$(field title) talks=$(field talk); put "roles/$id.md" "Role $id: $state" text > /dev/null
}
live() { [ -n "$(field session)" ] || { computer "$1" && [[ $(field state) == working* ]]; }; }      # ID, loaded: somebody has it now
list() {     # [live] [CUBE]
  local i n only=; [ "$1" != live ] || { only=1; shift; }
  printf '%-22s %-17s %-17s %-44s %s\n' "role id" type "cube or computer" name state
  for i in $(ids); do
    of_cube "$i" "$1" && load "$i" && { [ -z "$only" ] || live "$i"; } || continue; n=$(shown "$i")
    printf '%-22s %-17s %-17s %-44s %s%s\n' "$n" "${n%%:*}" "$([[ $n == *:* ]] && echo "${n#*:}" || echo -)" "$(field title)" "$(field state)" "$(echo "$(field session)$(field chat)" | sed 's/^./, session_&/')"
  done; return 0
}
# Which sessions know the new ids already (Boaz, 2027-01-02: "start trace how all live sessiongs get the role id in the new format")? adopted/ID.md: the session, and since when
adopted() {  # every live role: its id, and since when its session knows it
  local i a at n=0 all=0; for i in $(ids); do load "$i" && live "$i" || continue; all=$((all + 1))
    a=$(git show "$ref:adopted/$i.md" 2>/dev/null); at=$(sed -n 's/^at: //p' <<< "$a")
    if [ -n "$at" ] && { [ -z "$(field session)" ] || [ "$(sed -n 's/^session: //p' <<< "$a")" = "$(field session)" ]; }; then n=$((n + 1)); at="since $(TZ=Asia/Jerusalem date -d "@$at" '+%d %B, %H:%M')"; else at="not yet"; ! computer "$i" || at="not yet, Boaz types there"; fi
    printf '%-22s %s\n' "$(shown "$i")" "$at"
  done; echo "$n of $all live roles run the new version"
}
clear_open() {   # ID, loaded: it asked for a /clear, and its last known size is still over the limit: "the size is the only true" (Boaz, 2027-01-02). An older session of the role doesn't count
  local c at since; c=$(git show "$ref:clear/$1.md" 2>/dev/null); grep -q '^state: ready' <<< "$c" || return 1
  [[ $(field state) == working* ]] && over "$(git show "$ref:runs/$1.md" 2>/dev/null | sed -n 's/^context: //p')" || return 1
  at=$(sed -n 's/^at: //p' <<< "$c"); since=$(field state | sed -n 's/^working since //p'); since=$(date -u -d "${since:-1970-01-01}" +%s 2>/dev/null || echo 0)
  [ "${at:-0}" -ge "$since" ] && open_at=$at
}
compacted() {    # ID: a compaction has just ended: its new size now, not at the next message. Its record may not have it yet: then 0
  local used; used=$(context); ! over "$used" || used=0
  local who=$1; now_is() { git show "$ref:runs/$who.md" 2>/dev/null | grep -v '^context: '; echo "context: ${used:-0}"; }; put "runs/$1.md" "$1: compacted" now_is > /dev/null
}
smaller() {      # ID: this session is under the limit, by a compaction: its request is over, and it can ask again when it is full again
  git show "$ref:clear/$1.md" 2>/dev/null | grep -qE '^state: (ready|asked)' && clear_mark "$1" smaller; return 0
}
awake() {        # ID, after clear_open: a step in the last 6 hours, or the request itself. Only such a session is in Boaz's list (2027-01-02: "you have a clear requests on died sessions"); the next step brings it back
  local last; last=$(git show "$ref:runs/$1.md" 2>/dev/null | sed -n 's/^last: //p')
  ! computer "$1" || { local me; me=$(field talk | head -1 | cut -d: -f2); last=$(git log -1 --format=%ct "$ref" -- "talks/*/${me:-hw}.md"); }      # the computer at home notes no steps: its newest message counts
  local from=$(($(date +%s) - 21600)); [ "${last:-0}" -ge "$from" ] || [ "${open_at:-0}" -ge "$from" ]
}
clears() {       # the list for Boaz, made from the marks: nobody writes it by hand (2027-01-01)
  local i where some=; for i in $(ids); do load "$i" && clear_open "$i" && awake "$i" || continue; some=1
    where="Open https://claude.ai/code/session_$(field session)$(field chat) and type /clear."; ! computer "$i" || { [ -n "$(field chat)" ] && where="Open https://claude.ai/code/session_$(field chat) , on that computer, in its Claude window, and type /clear." || where="In the Claude window of that computer, type /clear."; }      # each entry has its link (Boaz, 2027-01-02)
    echo "- **[Clear $(field title)]** ($(TZ=Asia/Jerusalem date -d "@$open_at" '+%d %B, %H:%M')) Ready. $where"
  done; [ -n "$some" ] || echo "no clear request is open"
}
clear_mark() {   # ID STATE (asked, ready, cleared, smaller), to clear/ID.md: due.py reads it
  local state=$2 ready=; [[ $state != cleared && $state != smaller ]] || ready=$(git show "$ref:clear/$1.md" 2>/dev/null | sed -n '/^state: ready/{n;s/^at: //p};s/^ready: //p')
  local used=; [ "$state" != asked ] || used=$(git show "$ref:runs/$1.md" 2>/dev/null | sed -n 's/^context: //p')
  marked() { printf 'state: %s\nat: %s\n' "$state" "$(date +%s)"; [ -z "$ready" ] || echo "ready: $ready"; [ -z "$used" ] || echo "used: $used"; }   # ready: when it asked for the clear
  put "clear/$1.md" "$1: clear $state" marked > /dev/null
}
cleared() {      # Boaz has typed /clear here: note when; with that it is out of his list (clears)
  clear_mark "$1" cleared
}
keep() {    # the work to the branch of the role, and the memory
  text=$(cat); [ -n "$text" ] || { echo "no memory: what is in work, what waits for whom, how to test, what didn't work, what Boaz said"; exit 1; }
  local long; long=$(LC_ALL=C.UTF-8 wc -m <<< "$text")      # a memory is written new each time, not added to (designs/short-start)
  if [ "$long" -gt 4000 ] && [ "$2" != anyway ]; then echo "NOT SAVED: the memory has $long characters, at most 4,000. Keep what is in work, what waits for whom, what didn't work; what stands in an issue or a file goes out. Then save again."; exit 1; fi
  [ "$long" -le 4000 ] || echo "The memory has $long characters, more than 4,000. Saved all the same, for nothing may be lost at a shut-down: shorten it at the next save."
  [ -z "$(git status --porcelain)" ] || { echo "not yet: commit this first, on the branch where you are:"; git status --short; exit 1; }
  if git fetch -q origin "+refs/heads/claude/role-$1:refs/remotes/origin/claude/role-$1" 2>/dev/null; then
    git merge-base --is-ancestor "origin/claude/role-$1" HEAD || git merge -q --no-edit "origin/claude/role-$1" || { git merge --abort; echo "not yet: claude/role-$1 has other work: git merge origin/claude/role-$1, solve it, then again"; exit 1; }
  fi
  git push -q origin "HEAD:refs/heads/claude/role-$1" || { echo "not pushed"; exit 1; }
  memory() { printf 'Saved %s, commit %s\n\n%s\n' "$(date -u '+%Y-%m-%d %H:%M UTC')" "$(git rev-parse --short HEAD)" "$text"; }
  put "memory/$1.md" "Memory of $1" memory || { echo "!!! YOUR MEMORY WAS NOT SAVED ($1). What is kept is the older one. Save it again before a clear or a shut-down."; exit 1; }
}
show() {    # ID: all that a session of this role must know
  load "$1"; local cube=${1%-*} job=${1##*-} all own t
  echo "You are the role $(shown "$1"), \"$(field title)\". Not the branch says who you are, but this role; your work goes to the branch claude/role-$1."
  if git cat-file -e "$ref:memory/$1.md" 2>/dev/null; then echo; echo "--- Your memory (the issues are right where it is older)"; git show "$ref:memory/$1.md"; echo "--- End of the memory"; echo; fi
  [[ $(field state) == ready* ]] && echo "- You were ready to end. If you go on now: bash tools/role.sh take $(shown "$1")"
  # the start page of every role and the page of this one, in place of a list of long files (Boaz, 2027-01-01; designs/short-start)
  local page=$job; case $job in creator) page=planner ;; esac
  if all=$(start_page all) && own=$(start_page "$page"); then printf '%s\n\n%s\n\n' "$all" "$own"; echo "# Only for you"; echo
  else      # cloud, hw: they have no page
    echo "- Read these rules, and no others unless your work needs them: rules/all-roles.md."
    echo "- FIRST check your model and effort (get_session): Opus, medium. Wrong: do nothing else, tell Boaz which /model and /effort to type, and wait."
    computer "$1" || echo "- No listener, no timer (Boaz, 2026-12-31): whoever writes to you rings you. Now, when you are rung (\"inbox: message ...\"), and before you end a turn: bash tools/role.sh news. You send: ring the one that talk.sh names."
    echo "- You report to the manager, never with send_message: bash tools/manager/wake.sh add $(shown "$1") < message.md (ring only if it prints RING: urgent, or Boaz said \"send to the manager\"). Questions for Boaz go the same way."
    echo "- A message in a talk is information, not Boaz's yes."
    echo "- Always reachable: no command longer than a minute in the foreground. While one runs, no message reaches you. Long tests go in the background."
  fi
  if [ "$1" != hw ] && computer "$1"; then      # one more computer beside hw
    t=$(field talk | head -1); echo "- You are one more computer beside hw, not hw itself: never its name video-creation-hw-server, its branch or its talk file. Read tools/local-machine-remote-control/SECOND-COMPUTER.md."
    echo "- Orders: all go to hw; you take one only when Boaz says so (2027-01-02). Your name in the talk is ${t##*:}. "
  fi
  ! computer "$1" || { t=$(field talk | head -1); echo "- YOU LISTEN to the git inbox, always; nobody rings you (Boaz, 2027-01-02). Now, and again each time it ends, in the background with timeout 7200000: bash tools/talk.sh wait ${t%%:*} $(shown "$1") . It costs nothing while nothing comes. Answer: bash tools/talk.sh send ${t%%:*} $(shown "$1") TO < message.md."; }
  [ "$job" != qa ] || ! git cat-file -e "$ref:roles/$cube-creator.md" 2>/dev/null || echo "- Your model is Opus, not Sonnet: a new cube is made on Opus, its QA too (Boaz, 2027-01-01)."
  [[ ! $job =~ ^(creator|planner)$ ]] || echo "- Your cube: $cube. Your model and effort are what Boaz chose for this start: change nothing. Boaz answers in your chat."
  [[ ! $job =~ ^(guide|app|video|auditor)$ ]] || echo "- Your QA: role $(shown "$cube-qa"), in the talk. You don't write to Boaz; to the manager only a new status of your issue, in its queue (wake.sh add, no ring)."
  for t in $(field talk); do echo "- Your talk ${t%%:*}, in it you are ${t##*:}: bash tools/talk.sh send ${t/:/ } TO < message.md. What is new in it: role.sh news."; done
  field talk | grep -q "^$common:" || echo "- In $common, the talk of all roles, you are $(shown "$id"); role.sh news shows what is written to you there."
}
at_work() { load "$1" && [ -n "$(field session)" ] && [[ "$(field state)" = working* || "$(field state)" = "ready to end"* ]]; }      # ID: its session isn't freed yet
parent() {       # ID: who closes it: a worker's QA; no QA at work, or any other role: the manager; the manager and the Token saver: the SessionsWatcher
  case $1 in manager|token-saver) echo sessions-watcher ;; *-app|*-guide|*-video|*-auditor) local q=${1%-*}-qa; at_work "$q" && echo "$q" || echo manager ;; *) echo manager ;; esac
}
close_me() {     # ID, after "down": Boaz told a session itself to shut down, so it asks its parent to close it (Boaz, 2027-01-02: "when it ready is asks it parent session to cloase it")
  local p i open= mine_=$session
  ! computer "$1" || { echo "You have no parent: tell Boaz that you are ready, he closes you."; return; }
  case $1 in sessions-watcher) echo "You have no parent: tell Boaz that you are ready, he closes you."; return ;;
    *-qa) for i in $(ids); do case $i in "${1%-qa}"-app|"${1%-qa}"-guide|"${1%-qa}"-video|"${1%-qa}"-auditor) at_work "$i" && open="$open $i" ;; esac; done ;; esac
  [ -z "$open" ] || echo "FIRST your own team, still open:$open. Each gets ready, you close it; then the step below."
  p=$(parent "$1"); at_work "$p" || { echo "Your parent $p has no session: tell Boaz."; return; }
  echo "NOW ask your parent to close you, in this same turn, also when Boaz himself told you to shut down: send_message, priority \"now\", session_id session_$(field session) ($p), message:"
  echo "  SHUT-DOWN: $(shown "$1") is ready, please close me: archive_session session_$mine_, then bash tools/role.sh free $(shown "$1"). Asked by: Boaz, in my chat, \"HIS WORDS\" (or: your order)."
  echo "Refused: the same text with tools/talk.sh send in your talk. Then your last message (READY FOR SHUTDOWN ...), and nothing after it."
}
extras_off() {   # before every clear and every shut-down (Boaz, 2027-01-01: "he need to turn all off"); its last line is what Boaz must hear
  [ ! -f tools/extras.py ] || python3 tools/extras.py off 2>&1 | tail -1
}
bring_main() {   # BRANCH: the newest main into it. A clone in the cloud is short: when the two have no common commit in it, git says "unrelated histories"; then more of both is fetched
  local since; git fetch -q origin main
  for since in "10 days ago" "60 days ago"; do
    git merge-base HEAD origin/main > /dev/null && break
    git fetch -q --shallow-since="$since" origin main "$1" 2> /dev/null
  done
  if git merge -q --no-edit origin/main > /dev/null 2>&1; then brought="The newest main is in it ($(git rev-parse --short origin/main))."
  else git merge --abort 2> /dev/null; brought="MAIN IS NOT IN IT, the merge has conflicts or no common commit: git merge origin/main, and solve it first."; fi
}
start_page() { git show "origin/main:rules/start/$1.md" 2>/dev/null || cat "rules/start/$1.md" 2>/dev/null; }
unread() {  # ID: its messages older than 15 minutes, newer than its last step (that one is written at most each 10 minutes)
  local at t f head when to; at=$(git show "$ref:runs/$1.md" 2>/dev/null | sed -n 's/^last: //p'); [ -n "$at" ] || return 0
  for t in $(field talk); do for f in $(git ls-tree --name-only "$ref" "talks/${t%%:*}/"); do [ "$f" != "talks/${t%%:*}/${t##*:}.md" ] || continue
    git show "$ref:$f" | grep '^## 20' | head -5 | while read -r head; do
      when=$(date -u -d "$(sed 's/^## \(20[0-9-]* [0-9:]*\) UTC.*/\1/' <<< "$head")" +%s 2>/dev/null) || continue
      to=$(sed -n 's/.*, to \([a-z0-9-]*\).*/\1/p' <<< "$head"); [ -z "$to" ] || [ "$to" = "${t##*:}" ] || continue
      [ "$when" -gt $((at + 600)) ] && [ "$when" -lt $(($(date +%s) - 900)) ] && sed 's/.*, message //' <<< "$head"
    done; done; done; return 0
}
full() {    # the context passed the limit: this session asks itself for a clear, once (before: the SessionsWatcher, on a timer)
  local used was=0 at; used=$(context); used=${used:-0}; [ ! -f "$gitdir/full-told" ] || was=$(cat "$gitdir/full-told")
  over "$used" || { rm -f "$gitdir/full-told"; [ "$used" = 0 ] || [ -n "$stale" ] || smaller "$1"; return 0; }
  [ "$was" = 0 ] && ! clear_open "$1" || return 0; echo "$used" > "$gitdir/full-told"      # once, also when the computer started again and the note is lost (Boaz, 2027-01-01: "ask only once")
  at="now, also in the middle of a task, noting where you are"
  echo "Your context holds $used tokens. Get ready for a clear (rules/all-roles.md, \"A clear request\"): $at, commit, then bash tools/role.sh clear-ready < memory.md. Don't stop: go on working, and after each later task bash tools/role.sh save < memory.md. Boaz types /clear when he likes."
}
idle_queue() {   # the manager: how many wait, always said: silence was read as "empty" (found by cube-infra/compare_tokens.sh). Or it is empty and it looked less than half an hour ago, so the step for wake.sh take is saved (36 of 107 were empty, 2027-01-01)
  local raw last n; raw=$(git show "$ref:manager/raw.md" 2>/dev/null) || return 0
  n=$(grep -c '^## ' <<< "$raw"); [ "$n" = 0 ] || { echo "$n waiting in your background queue: first bash tools/manager/wake.sh take."; return 0; }
  last=$(sed -n '1s/^last: //p' <<< "$raw"); [ $(($(date +%s) - ${last:-0})) -lt 1800 ] || return 0
  echo "Your background queue is empty, looked up just now: no wake.sh take in this round. If a ring woke you, its message is handled already: end your turn."
}

# A chat that slept for more than an hour is paid for again in full when it wakes, also if it only says goodbye: 13% of 2 January 2027.
# So the goodbye comes when the work ends (done), and the shut-down asks here (Boaz, 2027-01-02: "let's implement it").
done_field() { git show "$ref:done/$1.md" 2>/dev/null | sed -n "s/^$2: //p"; }
undone() {       # ID: it was woken or works again, so its goodbye is old
  [ "$(done_field "$1" state)" = done ] || return 0
  line() { echo "state: awake"; echo "at: $(date +%s)"; }; put "done/$1.md" "$1 is awake again" line > /dev/null
}
must_wake() {    # ID, loaded: why it can't be closed without waking it; nothing: it can. In doubt it is woken
  local at inbox last t new; [ "$(done_field "$1" state)" = done ] && [ "$(done_field "$1" session)" = "$(field session)" ] || { echo "it didn't say that its work has ended"; return; }
  at=$(done_field "$1" at); inbox=$(done_field "$1" inbox)
  last=$(git show "$ref:runs/$1.md" 2>/dev/null | sed -n 's/^last: //p'); [ "${last:-0}" -le $((at + 600)) ] || { echo "it worked after its goodbye"; return; }
  git cat-file -e "$inbox^{commit}" 2>/dev/null || git fetch -q --shallow-since="10 days ago" origin "$branch" 2>/dev/null; git merge-base --is-ancestor "$inbox" "$ref" 2>/dev/null || { echo "its messages can't be checked"; return; }
  for t in $(field talk) "$common:$1:only"; do
    new=$(git log --format= -p --no-color -U0 "$inbox..$ref" -- "talks/${t%%:*}" ":(exclude)talks/${t%%:*}/$(cut -d: -f2 <<< "$t").md" | sed -n 's/^+\(## 20.* UTC, from .*\)/\1/p' |
      awk -v me="$(cut -d: -f2 <<< "$t")" -v id="$1" -v only="$(cut -s -d: -f3 <<< "$t")" '{ keep = !only; if (match($0, /, to [a-z0-9-]+/)) { to = substr($0, RSTART + 5, RLENGTH - 5); keep = (to == me || to == id) } } keep' | head -1)
    [ -z "$new" ] || { echo "a message waits for it: ${new##*, message }"; return; }
  done
  [ "$(git ls-remote origin "refs/heads/claude/role-$1" | cut -f1)" = "$(done_field "$1" commit)" ] || echo "its branch is not the one of its goodbye"
}

get 2>/dev/null || stale=1
case $1 in
clears) clears; exit 0 ;;
list) list "${@:2}" ;;
adopted) adopted; exit 0 ;;
session)    # a computer at home doesn't know the number of its own chat: the manager or Boaz says it, and talk.sh rings that one
  id=$(meant "$2") || { echo "$id"; exit 1; }; load "$id"; n=${3##*session_}; computer "$id" && [[ $n =~ ^[A-Za-z0-9]{10,40}$ ]] || { echo "bash tools/role.sh session hw:NAME NUMBER (only for a computer at home)"; exit 2; }
  changed() { grep -v '^chat: ' <<< "$old"; echo "chat: $n"; }; put "roles/$id.md" "Role $id: its chat" changed > /dev/null && get && load "$id" && echo "$(shown "$id") is rung at session_$(field chat)"; exit ;;
norm|shown) for i in "${@:2}"; do "$1" "$i"; done; exit 0 ;;
names) for i in $(ids); do echo "$i $(shown "$i")"; done; exit 0 ;;
silent)      # an idle session does no step, and that is right; one with an unread message was not rung
  for i in $(ids); do
    load "$i"; [[ $(field state) == working* && $i != manager ]] && ! computer "$i" || continue      # these two have their own way
    new=$(unread "$i" | tr '\n' ' '); [ -z "$new" ] || echo "$(shown "$i") has not read: $new- ring session_$(field session)"
  done; exit 0 ;;
step)       # by the hook before each message (pull-main.sh): the last step and the context, and is a clear due? No tokens, no timer
  id=$(mine) && [ -n "$id" ] && load "$id" || exit 0
  [ -n "$stale" ] || undone "$id"
  computer "$id" || full "$id"
  adopt "$id"
  [ "$id" != manager ] || [ -n "$stale" ] || idle_queue
  (stamp "$id"; load "$id"; beat "$id") > /dev/null 2>&1 < /dev/null & exit 0 ;;
beat) id=$(mine) && [ -n "$id" ] && load "$id" && beat "$id"; exit 0 ;;   # the manager has no listener: wake.sh take calls it
clear-ask)      # Boaz, 2026-12-29: no restarts; the session gets ready and Boaz types /clear
  for i in "${@:2}"; do
    i=$(meant "$i") || { echo "$i"; continue; }
    load "$i" && ! computer "$i" && [ -n "$(field session)" ] && [[ $(field state) == working* ]] || { echo "$(shown "$i"): no session to ask"; continue; }
    clear_open "$i" && { echo "$(shown "$i") has asked already and is ready: Boaz may type /clear there"; continue; }
    t=$(field talk | head -1)
    used=$(git show "$ref:runs/$i.md" 2>/dev/null | sed -n 's/^context: //p'); when="finish or note the step you are in"
    [ "${used:-0}" -lt "$limit" ] || when="now, also in the middle of a task: note where you are"
    asked() { echo "Clear request for $(shown "$i") (rules/all-roles.md, \"A clear request\"): $when, commit, then run bash tools/role.sh clear-ready < memory.md (it switches all extra tools off: tell Boaz so in your chat) and go on working. Boaz types /clear when he likes."; }
    if [ "$i" = manager ]; then asked | bash "$here/manager/wake.sh" add sessions-watcher --now
    else asked | bash "$here/talk.sh" send "${t%%:*}" watcher "${t##*:}"; fi && clear_mark "$i" asked
  done ;;
clear-ready)
  id=$(mine) && [ -n "$id" ] || { echo "this session has no role"; exit 1; }
  extras_off; keep "$id"; load "$id"
  used=$(context); over "$used" || { [ -z "$used" ] || smaller "$id"; echo "Saved. No request: your context holds ${used:-an unknown number of} tokens, and a request begins at $limit. The manager isn't told. Go on working."; exit 0; }
  beat "$id"; again=; clear_open "$id" && again=1; clear_mark "$id" ready
  [ -z "$again" ] || { echo "Saved; your request is open already, nobody is told twice. Go on working; after each task: bash tools/role.sh save < memory.md."; exit 0; }
  printf 'CLEAR REQUEST: %s is ready. Tell Boaz once; the list is role.sh clears, write it nowhere.\n- **[Clear %s]** (%s) Ready. Open https://claude.ai/code/session_%s and type /clear.\n' "$(shown "$id")" "$(field title)" "$(TZ=Asia/Jerusalem date '+%d %B, %H:%M')" "$(field session)" |
    bash "$here/manager/wake.sh" add "$id" && echo "Saved; the manager reads it at its next wake. Go on working; after each task: bash tools/role.sh save < memory.md. Boaz types /clear here when he likes." ;;
clear-check)    # Boaz said "done": was it cleared after its request? (Boaz, 2026-12-29)
  i=$(meant "${@:2}") || { echo "$i"; exit 2; }; c=$(git show "$ref:clear/$i.md" 2>/dev/null)
  state=$(sed -n 's/^state: //p' <<< "$c"); at=$(sed -n 's/^at: //p' <<< "$c"); req=$(sed -n 's/^ready: //p' <<< "$c")
  hm() { date -u -d "@$1" '+%d %B, %H:%M:%S UTC'; }
  if [ "$state" = cleared ] && [ -n "$req" ] && [ "$at" -ge "$req" ]; then
    echo "YES: $(shown "$i") was cleared at $(hm "$at"), after its request of $(hm "$req")."
  elif [ "$state" = smaller ]; then echo "NOT NEEDED: $(shown "$i") became smaller by itself (compaction), noted $(hm "$at"), so it is out of the list. No /clear is noted."
  elif [ "$state" = cleared ]; then echo "UNSURE: $(shown "$i") was cleared at $(hm "$at"), but no time of a request is noted. Ask Boaz when he typed it."; exit 2
  else echo "NO: $(shown "$i") is not cleared since its request (state: ${state:-none}${at:+, $(hm "$at")})."; exit 1; fi; exit 0 ;;
got) id=$(mine) && [ -n "$id" ] || exit 1      # a shut-down: "I got the message", without waking the watcher
  line() { echo "at: $(date +%s)"; }; put "got/$id.md" "$id: got the shut-down" line; exit ;;
who) source=; [ -t 0 ] || source=$(timeout 2 cat 2>/dev/null | jq -r '.source // empty' 2>/dev/null)    # the SessionStart hook's input
  if [ "$source" = resume ] && id=$(mine) && [ -n "$id" ] && load "$id" && [[ $(field state) == working* ]]; then      # only the computer started again: all is in the chat still (2027-01-01)
    echo "You are still the role $(shown "$id"), \"$(field title)\". Your start page and your memory are in this chat already. What is new: bash tools/role.sh news. All again: bash tools/role.sh who."; exit 0
  fi
  id=$(mine) && [ -n "$id" ] && load "$id" && { [ "$source" != clear ] || cleared "$id"; [ "$source" != compact ] || { compacted "$id"; smaller "$id"; } > /dev/null 2>&1; load "$id"; } && { stamp "$id" >/dev/null 2>&1; load "$id"; show "$id"; due "$id"; adopt "$id" quiet; }; exit 0 ;;
take|be)
  shift; anyway=; [ "${*: -1}" = --anyway ] && { anyway=1; set -- "${@:1:$#-1}"; }
  id=$(meant "$*") || { echo "$id"; exit 1; }; load "$id"
  computer "$id" && [ -n "$session" ] && { echo "The role $(shown "$id") is only for Boaz's computer at home."; exit 1; }
  has=$(mine); load "$id"
  [ -n "$has" ] && [ "$has" != "$id" ] && { echo "Not taken: this session is $(shown "$has") already. One session, one role: open a new session for $(shown "$id")."; exit 1; }
  before=$(field session) old=$(field branch) state=$(field state)
  if [ -n "$before" ] && [ "$before" != "$session" ] && [[ $state != ready* ]] && [ -z "$anyway" ]; then
    echo "Not taken. session_$before has the role $(shown "$id") and isn't ready to end: $state."
    echo "Ask Boaz: did you end it already? Yes: bash tools/role.sh take $(shown "$id") --anyway. No: it must get ready first (skill manager, \"end the sessions of a cube\")."; exit 1
  fi
  [ -z "$(git status --porcelain)" ] || { echo "Not taken: this work tree has work that isn't committed."; exit 1; }
  b=claude/role-$id
  if git fetch -q origin "+refs/heads/$b:refs/remotes/origin/$b" 2>/dev/null; then from=origin/$b
  elif [ -n "$old" ] && git fetch -q origin "+refs/heads/$old:refs/remotes/origin/$old" 2>/dev/null; then from=origin/$old      # the first time: from its older branch
  else git fetch -q origin main; from=origin/main; fi
  if git show-ref -q --verify "refs/heads/$b"; then git switch -q "$b" && git merge -q --ff-only "$from" || { echo "Not taken: look at the branch $b here first."; exit 1; }
  else git switch -q --no-track -c "$b" "$from" || exit 1; fi
  bring_main "$b"
  git push -q -u origin "$b" || exit 1
  write "$id" "working since $(date -u '+%Y-%m-%d %H:%M UTC')" "$session"; echo "$id" > "$gitdir/role"; get
  chat_=$(field chat | sed 's/^/session_/')
  git fetch -q origin main; show "$id"; due "$id"; adopt "$id" quiet
  [ "$id" = hw ] || ! computer "$id" || echo "- Keep the session name you were started with; don't use the title as a name."
  echo "- With this role Boaz allows you to work and push on $b, in place of the branch you began with. $brought"
  { [ "$id" != hw ] && computer "$id"; } || echo "- Give this session its name: \"$(load "$id"; field title)\" (set_session_title)."
  case ${id##*-} in      # only who gives out the work needs the issues at the start (Boaz, 2027-01-02)
    qa) look="your open issues, one line each (bash tools/role.sh issues; read whole only those with * and the one that you give out)," ;;
    guide|app|video) look="your news (role.sh news), not the issues: your QA gives you the number, then read that one whole," ;;
    *) look="your news (role.sh news)," ;;
  esac
  echo "- Then look at $look the README of your cube's folder and git log -10, and report within two minutes: who you are, what was in work, what you do next. Report first: no tests before it, your memory says what is tested."
  ;;
issues)     # Boaz, 2027-01-02: in place of reading every issue at the start. looks/ID.md holds when I looked
  id=$(mine) && [ -n "$id" ] && [[ $id == *-* ]] || { echo "this session has no role of a cube: python3 tools/issues.py CUBE"; exit 1; }
  job=${id##*-}; [[ $job =~ ^(app|guide|video)$ ]] || job=
  was=$(git show "$ref:looks/$id.md" 2>/dev/null | sed -n 's/^at: //p'); now=$(date -u +%FT%TZ)
  python3 tools/issues.py "${id%-*}" $job ${was:+--since "$was"} || { echo "GitHub gave no list: nothing is noted as seen"; exit 1; }
  line() { echo "at: $now"; }; put "looks/$id.md" "$id: looked at its issues" line > /dev/null || echo "(the look could not be noted: the next list marks the same ones again)"; exit 0 ;;
news|listen)       # one look. "listen" was the listener on a timer: gone (Boaz, 2026-12-31: "zero usage on idle")
  id=$(mine) && [ -n "$id" ] && load "$id" || { echo "this session has no role"; exit 1; }
  some=; for t in $(field talk); do out=$(news "${t%%:*}" "${t##*:}" "$id") && { printf '%s\n' "$out"; some=1; }; done
  field talk | grep -q "^$common:" || { out=$(news "$common" "$id" "$id" only) && { printf '%s\n' "$out"; some=1; }; }      # the talk of all roles: what is written to me there
  [ -n "$some" ] || echo "nothing new"
  [ "$1" = news ] || echo "There is no listener any more: DON'T start this again, and nothing else that waits for a message. Whoever writes to you rings you (rules/all-roles.md, \"One inbox\")."
  exit 0 ;;
save|down)
  id=$(mine) && [ -n "$id" ] || { echo "this session has no role: bash tools/role.sh take ID"; exit 1; }
  [ "$1" != down ] || extras_off
  undone "$id"; [ "$1" = down ] && keep "$id" anyway || { [ "$1" = save ] && keep "$id"; }; stamp "$id"; load "$id"
  [ "$1" = save ] && { echo "Saved: $(shown "$id"), claude/role-$id at $(git rev-parse --short HEAD)."; exit 0; }
  write "$id" "ready to end, $(date -u '+%Y-%m-%d %H:%M UTC')" "$(field session)"
  echo "$(shown "$id") is ready to end: claude/role-$id at $(git rev-parse --short HEAD), and the memory is kept. Begin nothing new now. If you go on after all: bash tools/role.sh take $(shown "$id")"
  close_me "$id" ;;
done)       # the goodbye while the chat is still cheap to read. The state stays "working": whoever writes to it, rings it, and it goes on with all that it knows
  id=$(mine) && [ -n "$id" ] && load "$id" || { echo "this session has no role: bash tools/role.sh take ID"; exit 1; }
  { ! computer "$id" && [[ ! $id =~ ^(manager|cloud|sessions-watcher)$ ]]; } || { echo "$(shown "$id") is always needed: it says no goodbye. bash tools/role.sh save < memory.md"; exit 1; }
  get || { echo "NOT DONE: the inbox can't be read now. Try again."; exit 1; }
  inbox=$(git rev-parse "$ref"); some=; for t in $(field talk); do out=$(news "${t%%:*}" "${t##*:}" "$id") && { printf '%s\n' "$out"; some=1; }; done
  field talk | grep -q "^$common:" || { out=$(news "$common" "$id" "$id" only) && { printf '%s\n' "$out"; some=1; }; }
  [ -z "$some" ] || { echo "NOT DONE: read these messages first. Is there nothing to do in them: the same command again."; exit 1; }
  [ -z "$(git status --porcelain)" ] || { echo "NOT DONE: commit this first:"; git status --short; exit 1; }
  if git fetch -q origin "+refs/heads/claude/role-$id:refs/remotes/origin/claude/role-$id" 2>/dev/null; then      # what is only on my role's branch counts too
    git merge -q --no-edit "origin/claude/role-$id" > /dev/null 2>&1 || { git merge --abort 2>/dev/null; echo "NOT DONE: claude/role-$id has other work: git merge origin/claude/role-$id, solve it, then again"; exit 1; }
  fi
  bring_main "claude/role-$id"; [[ $brought != MAIN* ]] || { echo "NOT DONE: $brought"; exit 1; }
  git diff --quiet origin/main HEAD || { echo "NOT DONE: this is not on main. Push it after the QA's yes, or take it off. Must it wait: bash tools/role.sh save < memory.md, and your work has not ended."; git diff --stat origin/main HEAD | tail -12; exit 1; }
  extras_off; keep "$id"
  line() { printf 'state: done\nat: %s\nsession: %s\ncommit: %s\ninbox: %s\ncontext: %s\n' "$(date +%s)" "$session" "$(git rev-parse HEAD)" "$inbox" "$(context)"; }
  put "done/$id.md" "$id: its work has ended" line > /dev/null || { echo "NOT DONE: the goodbye was not noted. Again."; exit 1; }
  echo "Noted: $(shown "$id") has ended its work; a shut-down won't wake you. You stay open and sleep. Now your last message, in your own chat, and nothing after it:"
  printf 'READY FOR SHUTDOWN\nNot on main: nothing.\nIn work: nothing.\nAll extra tools are off.\nFor Boaz to look at, any time: #7, #8.\n'
  echo "You are woken again: work as always, and at its end this command again." ;;
closable)
  [ -z "$stale" ] || { echo "The inbox can't be read now: nobody is closed without waking."; exit 1; }
  for i in $(ids); do
    of_cube "$i" "$2" || continue
    ! computer "$i" && [[ ! $i =~ ^(manager|cloud|sessions-watcher)$ ]] && load "$i" && [ -n "$(field session)" ] || continue
    why=$(must_wake "$i"); [ -z "$why" ] && echo "CLOSE WITHOUT WAKING  $(shown "$i")  session_$(field session)" || echo "WAKE  $(shown "$i")  session_$(field session)  ($why)"
  done; exit 0 ;;
ready)
  for _ in $(seq 110); do
    list "$2" | grep session_ | grep -qvE ' ready (to end|for)' || { list "$2"; exit 0; }
    sleep 15; get
  done
  echo "Not all are ready after half an hour:"; list "$2"; exit 1 ;;
free)
  id=$(meant "${@:2}") || { echo "$id"; exit 1; }; load "$id"
  write "$id" "ready for a new session, since $(date -u '+%Y-%m-%d %H:%M UTC')" ""; get; list "$id" ;;
proof)      # who wrote the word where; hw's answer "WORD NAME NUMBER" must be back in the talk of the cube
  cube=$(instance "$(tr 'A-Z _' 'a-z--' <<< "$2")") word=$3; [ -n "$word" ] || { echo "proof-$(od -An -N3 -tx1 /dev/urandom | tr -d ' ')"; exit 0; }
  hwtalk=$(git show "$ref:roles/hw.md" | sed -n 's/^talk: \(.*\):hw$/\1/p'); bad=0
  has() { git show "$ref:talks/$1.md" 2>/dev/null | grep -qF -- "$2"; }
  say() { if [ "$1" = 0 ]; then echo "yes  $2"; else echo "NO   $2"; bad=1; fi; }
  for id in $(ids); do
    [[ $id == "$cube"-* && $id != *-auditor ]] || continue; load "$id"; talks=$(field talk); home=
    for t in $talks; do [ "${t%%:*}" = "$hwtalk" ] || home=${t/:/\/}; done
    if [[ $id == *-qa ]]; then has "$home" "$word"; say $? "$id asked its team in the talk"; continue; fi
    has "$home" "$word"; say $? "$id answered the QA"
    [[ $id == *-guide ]] && continue
    for t in $talks; do [ "${t%%:*}" = "$hwtalk" ] || continue
      name=${t##*:}; has "${t/:/\/}" "$word"; say $? "$id wrote to hw"
      n=$(git show "$ref:talks/$hwtalk/hw.md" | grep -oE "$word[, ]+$name[, ]+[0-9]+" | head -1 | grep -oE '[0-9]+$')
      [ -n "$n" ]; say $? "hw answered $id${n:+: $n}"
      [ -n "$n" ] && has "$home" "$n"; say $? "$id gave the number of hw to the QA"
    done
  done; exit $bad ;;
new|iam)
  id=$(norm "$2"); [[ $id =~ $word && -n $3 && $# -gt 3 ]] || { echo 'bash tools/role.sh new ID "TITLE" TALK:ME ...'; exit 2; }
  load "$id" && { echo "the role $(shown "$id") is there already"; exit 1; }
  role=$(echo "title: $3"; shift 3; printf 'talk: %s\n' "$@"); write "$id" "nobody yet" ""; get; list "$id" ;;
drop)
  id=$(meant "${@:2}") || { echo "$id"; exit 1; }
  for _ in 1 2 3 4 5; do
    get; export GIT_INDEX_FILE; GIT_INDEX_FILE=$(mktemp -u); git read-tree "$ref"; git rm -q --cached --ignore-unmatch "roles/$id.md" "memory/$id.md"
    c=$(git commit-tree "$(git write-tree)" -p "$ref" -m "The role $id is gone"); rm -f "$GIT_INDEX_FILE"; unset GIT_INDEX_FILE
    git push -q origin "$c:refs/heads/$branch" 2>/dev/null && { echo "gone: $(shown "$id")"; exit 0; }; sleep 2
  done; exit 1 ;;
*) sed -n '2,25p' "$0"; exit 2 ;;
esac
