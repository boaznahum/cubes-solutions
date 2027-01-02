#!/bin/bash
# The whole flow of the git inbox (rules/all-roles.md, "One inbox"), with a repository of its own in a temporary folder:
# no network, nothing of this repository is touched. A QA, an App and a Guide session, each in its own clone.
#
#     bash tools/talk_test.sh
here=$(cd "$(dirname "$0")" && pwd)
tmp=$(mktemp -d); trap 'kill $(jobs -p) 2>/dev/null; rm -rf "$tmp"' EXIT
export GIT_AUTHOR_NAME=test GIT_AUTHOR_EMAIL=test@example.com GIT_COMMITTER_NAME=test GIT_COMMITTER_EMAIL=test@example.com
export GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_NOSYSTEM=1
export TALK_COMMON=c-1 LISTEN_STEP=1 LISTEN_SECONDS=20
unset CLAUDE_CODE_SESSION_ID CLAUDE_EFFORT CLAUDE_CODE_REMOTE_SESSION_ID CLAUDE_PROJECT_DIR TALK_TRAILER

fails=0
ok() { echo "ok    $1"; }
bad() { echo "FAIL  $1"; fails=$((fails + 1)); }
has() { if grep -qF -- "$2" <<< "$3"; then ok "$1"; else bad "$1: no \"$2\" in: $3"; fi; }
hasnt() { if grep -qF -- "$2" <<< "$3"; then bad "$1: \"$2\" in: $3"; else ok "$1"; fi; }

# the origin: main, and the inbox branch with a talk and a role for each
git init -q --bare -b main "$tmp/origin.git"
git clone -q "$tmp/origin.git" "$tmp/seed" 2>/dev/null
cd "$tmp/seed" || exit 1
mkdir -p rules && cp -r "$here/../rules/start" rules/ && git add rules && git commit -q -m main && git push -q origin HEAD:main
git switch -q --orphan claude/step2-video-inbox; rm -rf rules
mkdir -p roles talks/t-1
for r in qa app guide; do
  printf 'title: x %s\nbranch: claude/role-x-%s\nsession: %s\nstate: working since 2026-01-01 00:00 UTC\ntalk: t-1:%s\n' $r $r "S$r" $r > roles/x-$r.md
  : > talks/t-1/$r.md
done
git add -A && git commit -q -m inbox && git push -q origin HEAD:claude/step2-video-inbox
for r in qa app guide; do git clone -q "$tmp/origin.git" "$tmp/$r"; done

as() {      # ROLE COMMAND ...: in that session
  local r=$1; shift
  (cd "$tmp/$r" && CLAUDE_CODE_REMOTE_SESSION_ID="session_S$r" CLAUDE_PROJECT_DIR="$tmp/$r" "$@")
}
send() { local from=$1 to=$2; echo "$3" | as "$from" bash "$here/talk.sh" send t-1 "$from" $to; }
listen() { as "$1" timeout 60 bash "$here/role.sh" news; }

# 1. a message says whom to ring, and only that one gets it
out=$(send qa app "do the menu")
has "the sender gets the number of the message" "message t-1:qa:1" "$out"
has "and whom to ring" 'RING app:x NOW, nobody listens: send_message, session_id session_Sapp, message "inbox: message t-1:qa:1"' "$out"
hasnt "nobody else is rung" "x-guide" "$out"
out=$(listen app)
has "the one it is for reads it" "do the menu" "$out"
hasnt "another one of the talk doesn't see it" "do the menu" "$(listen guide)"

# 2. nothing twice, and one look only: nothing waits
start=$SECONDS; out=$(listen app)
has "with nothing new it says so" "nothing new" "$out"
[ $((SECONDS - start)) -lt 5 ] && ok "and ends at once" || bad "it waited"
has "the old listener ends at once too, and says not to start it again" "DON'T start this again" "$(as app timeout 20 bash "$here/role.sh" listen)"

# 3. nobody looked (busy): the messages wait, and come together, oldest first
send qa app "first" > /dev/null; send qa app "second" > /dev/null
out=$(listen app)
has "a waiting message is delivered" "message t-1:qa:3" "$out"
[ "$(grep -o 'first\|second' <<< "$out" | tr '\n' ' ')" = "first second " ] && ok "oldest first" || bad "order: $out"

# 4. without a receiver: all of the talk
out=$(send qa "" "for all")
has "both are to be rung" "RING app:x" "$out"; has "both" "RING guide:x" "$out"; hasnt "not the sender" "RING qa:x" "$out"
has "app gets it" "for all" "$(listen app)"
has "guide gets it, and not what was for app" "for all" "$(out=$(listen guide); echo "$out")"

# 5. an answer comes back, and the number it answers with it
send app qa "done, answers t-1:qa:1" > /dev/null
has "the QA reads the answer" "answers t-1:qa:1" "$(listen qa)"

# 6. talk.sh wait (the computer at home) filters the same way
send qa guide "only guide" > /dev/null; send qa app "only app" > /dev/null
out=$(as guide bash "$here/talk.sh" wait t-1 guide)
has "wait: my message" "only guide" "$out"
hasnt "wait: not the other's" "only app" "$out"

# 7. a session with a message that it hasn't read is named; an idle one with nothing unread is not
cd "$tmp/seed" && git fetch -q origin claude/step2-video-inbox && git reset -q --hard origin/claude/step2-video-inbox
mkdir -p runs; echo "last: $(($(date +%s) - 9000))" > runs/x-app.md; echo "last: $(($(date +%s) - 9000))" > runs/x-guide.md
printf 'title: manager\nsession: Sm\nstate: working since 2026-01-01 00:00 UTC\n' > roles/manager.md; echo "last: 1" > runs/manager.md
{ printf '## %s UTC, from qa, to app, message t-1:qa:99\n\nold\n\n' "$(date -u -d '-1 hour' '+%Y-%m-%d %H:%M:%S')"; } > talks/t-1/qa.md; : > talks/t-1/app.md
git add -A && git commit -q -m runs && git push -q origin HEAD:claude/step2-video-inbox
out=$(as qa bash "$here/role.sh" silent)
has "silent: the one that hasn't read its message" "app:x has not read: t-1:qa:99" "$out"
hasnt "silent: not one that is only idle" "x-guide" "$out"
hasnt "silent: not the manager" "manager" "$out"
sed -i 's/^state: .*/state: ready to end/' roles/x-guide.md; git add -A && git commit -q -m ended && git push -q origin HEAD:claude/step2-video-inbox
out=$(send qa guide "later"); has "a session that has ended is not rung" "guide:x is not at work" "$out"; hasnt "no ring" "RING" "$out"

# 8. the context: a session asks itself for a clear, once, at 350,000
export HOME="$tmp/home"; mkdir -p "$HOME/.claude/projects/p"; step() { echo "{\"type\":\"assistant\",\"timestamp\":\"$(date -u +%FT%TZ)\",\"message\":{\"model\":\"claude-opus-x\",\"usage\":{\"input_tokens\":$1}}}" >> "$HOME/.claude/projects/p/one.jsonl"; as app env CLAUDE_CODE_SESSION_ID=one bash "$here/role.sh" step; }
has "new id: told at the first step" "Your role id is now app:x; the old name still works" "$(step 90000)"
[ -z "$(step 100000)" ] && ok "full: nothing at 25%" || bad "full: said something at 25%"
[ -z "$(step 349000)" ] && ok "full: nothing under the limit" || bad "full: said something under the limit"
has "full: at the limit" "now, also in the middle" "$(step 350000)"
[ -z "$(step 360000)" ] && ok "full: said once" || bad "full: twice"
step 9000 > /dev/null; has "full: after a clear it counts anew" "now, also in the middle" "$(step 355000)"
sleep 4; git -C "$tmp/seed" fetch -q origin claude/step2-video-inbox; has "step: the last step is noted" "context: " "$(git -C "$tmp/seed" show FETCH_HEAD:runs/x-app.md)"

# 9. clear requests: asked, ready (to the manager's queue), cleared (out of the queue), and when due again
mkdir -p "$tmp/seed/tools"; inbox() { git -C "$tmp/seed" fetch -q origin claude/step2-video-inbox; git -C "$tmp/seed" show "FETCH_HEAD:$1" 2>/dev/null; }
listen qa >/dev/null 2>&1; has "clear: the asker is told to ring" "RING qa:x" "$(as app bash "$here/role.sh" clear-ask x-qa)"
has "clear: the asked session reads it" "Clear request for qa:x" "$(listen qa)"
has "clear: noted as asked" "state: asked" "$(inbox clear/x-qa.md)"
start=$(as qa bash "$here/role.sh" who < /dev/null)
has "start: the page of every role" "# Every role, at its start" "$start"; has "start: the page of its job" "# QA" "$start"
hasnt "start: no list of long files" "Read these rules, and no others" "$start"; has "start: its talk" "talk.sh send t-1 qa" "$start"; hasnt "start: no talk.sh read" "talk.sh read" "$start"
long=$(cat "$here/../rules/start/all.md" "$here/../rules/start/qa.md" | wc -m)
[ "$long" -le 6000 ] && ok "start: both pages at most 6,000 characters" || bad "start: both pages are $long characters"
big=$(printf 'x%.0s' {1..4001})
has "memory: too long is refused" "NOT SAVED" "$(as qa bash "$here/role.sh" save <<< "$big")"
hasnt "memory: and really not saved" "xxxx" "$(inbox memory/x-qa.md)"
has "memory: 3,900 characters are saved" "Saved: qa:x" "$(as qa bash "$here/role.sh" save <<< "${big:0:3900}")"
(cd "$tmp/qa" && mkdir -p .claude tools && cp "$here/../.claude/settings.json" .claude/ && cp "$here/extras.py" tools/ && git add -A && git commit -q -m extras && python3 tools/extras.py on pages > /dev/null)
size() { echo "{\"type\":\"assistant\",\"timestamp\":\"$(date -u +%FT%TZ)\",\"message\":{\"model\":\"claude-opus-x\",\"usage\":{\"input_tokens\":5,\"cache_read_input_tokens\":$2,\"output_tokens\":0}}}" >> "$HOME/.claude/projects/p/$1.jsonl"; }
sized() { local r=$1; shift; as "$r" env CLAUDE_CODE_SESSION_ID="rec-$r" "$@"; }      # as(), in a session whose size is known
got=$(echo "memory of qa, first" | as qa bash "$here/role.sh" clear-ready); has "size: unknown, no request" "No request" "$got"; has "size: but saved" "memory of qa, first" "$(inbox memory/x-qa.md)"
size rec-qa 337000; got=$(echo "memory of qa, small" | sized qa bash "$here/role.sh" clear-ready); has "size: under the limit, no request" "No request: your context holds 337005" "$got"
has "size: and its memory is saved" "memory of qa, small" "$(inbox memory/x-qa.md)"; hasnt "size: the manager isn't told" "CLEAR REQUEST" "$(inbox manager/raw.md)"
size rec-qa 360000; ready=$(echo "memory of qa" | sized qa bash "$here/role.sh" clear-ready)
has "extras: clear-ready says it" "All extra tools are off" "$ready"; has "extras: and they are" "pages: off" "$(cd "$tmp/qa" && python3 tools/extras.py)"
has "clear: the manager is told" "CLEAR REQUEST: qa:x is ready" "$(inbox manager/raw.md)"
has "clear: with the line for Boaz" "type /clear" "$(inbox manager/raw.md)"
has "clear: it is in the list" "[Clear x qa]" "$(as app bash "$here/role.sh" clears)"
has "clear: a second request tells nobody" "nobody is told twice" "$(echo "memory of qa, newer" | sized qa bash "$here/role.sh" clear-ready)"
is1=$(inbox manager/raw.md | grep -c "CLEAR REQUEST: qa:x"); [ "$is1" = 1 ] && ok "clear: one message in the queue" || bad "clear: $is1 messages in the queue"
echo "memory of app" | as app env CLAUDE_CODE_SESSION_ID=one bash "$here/role.sh" clear-ready > /dev/null; rm -f "$tmp/app/.git/full-told"
[ -z "$(step 356000)" ] && ok "full: a request is open, the computer started again: not asked twice" || bad "full: asked twice"
has "clear: the watcher asks nobody who has asked" "has asked already" "$(as app bash "$here/role.sh" clear-ask x-qa)"
has "clear: but the memory is the new one" "memory of qa, newer" "$(inbox memory/x-qa.md)"
resume=$(echo '{"source":"resume"}' | as qa bash "$here/role.sh" who); has "resume: who it is" "still the role qa:x" "$resume"; hasnt "resume: not the rules again" "# Every role, at its start" "$resume"
has "resume: the request stays" "state: ready" "$(inbox clear/x-qa.md)"
compact=$(echo '{"source":"compact"}' | as qa bash "$here/role.sh" who); has "compaction: all is printed" "# Every role, at its start" "$compact"
# a compaction: out of the list at once; full again: a new request (Boaz, 2 January 2027: "the size is the only true")
has "compaction: the request is over" "state: smaller" "$(inbox clear/x-qa.md)"; hasnt "compaction: it is out of the list" "[Clear x qa]" "$(as app bash "$here/role.sh" clears)"
has "compaction: checked after done" "NOT NEEDED: qa:x" "$(as app bash "$here/role.sh" clear-check x-qa)"
echo '{"type":"system","subtype":"compact_boundary","compactMetadata":{"preTokens":360005,"postTokens":13219}}' >> "$HOME/.claude/projects/p/rec-qa.jsonl"; has "compaction: its size is known before the next answer" "holds 13219 tokens" "$(echo "memory of qa" | sized qa bash "$here/role.sh" clear-ready)"
size rec-qa 352000; has "full again: asked again" "Your context holds 352005 tokens" "$(sized qa bash "$here/role.sh" step)"
echo "memory of qa" | sized qa bash "$here/role.sh" clear-ready > /dev/null; has "full again: in the list again" "[Clear x qa]" "$(as app bash "$here/role.sh" clears)"
size rec-qa 200000; sized qa bash "$here/role.sh" step; for i in 1 2 3 4 5 6 7 8; do [ "$(inbox runs/x-qa.md | sed -n 's/^context: //p')" = 200005 ] && break; sleep 1; done; hasnt "smaller at the next message: out" "[Clear x qa]" "$(as app bash "$here/role.sh" clears)"; has "smaller at the next message: noted" "state: smaller" "$(inbox clear/x-qa.md)"
size rec-qa 361000; echo "memory of qa" | sized qa bash "$here/role.sh" clear-ready > /dev/null
echo '{"source":"clear"}' | as qa bash "$here/role.sh" who >/dev/null
has "clear: the clear is noted" "state: cleared" "$(inbox clear/x-qa.md)"
hasnt "clear: no message for it" "CLEARED" "$(inbox manager/raw.md)"; hasnt "clear: it is out of the list" "[Clear x qa]" "$(as qa bash "$here/role.sh" clears)"
has "clear: checked after done" "YES: qa:x was cleared" "$(as qa bash "$here/role.sh" clear-check x-qa)"
echo "memory of qa" | sized qa bash "$here/role.sh" clear-ready >/dev/null
has "clear: not cleared yet is said" "NO: qa:x is not cleared" "$(as qa bash "$here/role.sh" clear-check x-qa)"
add() { git -C "$tmp/seed" fetch -q origin claude/step2-video-inbox && git -C "$tmp/seed" checkout -q -f --detach FETCH_HEAD && (cd "$tmp/seed" && "$@" && git add -A && git commit -q -m x && git push -q origin HEAD:claude/step2-video-inbox); }
# the list of Boaz holds only sessions that are awake and still full (Boaz, 2 January 2027: "you have a clear requests on died sessions")
marks() { mkdir -p roles clear runs; printf 'title: z %s\nbranch: b\nsession: z%s\nstate: %s\n' "$1" "$1" "$2" > "roles/z-$1.md"; printf 'state: ready\nat: %s\n' "$(($(date +%s) - ${5:-100}))" > "clear/z-$1.md"; printf 'last: %s\ncontext: %s\n' "$(($(date +%s) - $3))" "$4" > "runs/z-$1.md"; }
grow() { sed -i "s/^context: .*/context: $2/" "runs/z-$1.md"; }; now="working since 2026-01-01 00:00 UTC"
zs() { marks awake "$now" 21000 360000; marks asleep "$now" 22000 360000 22500; marks ended "ready to end, 2026-01-01 00:00 UTC" 60 360000; marks freed "ready for a new session, since 2026-01-01 00:00 UTC" 60 360000; marks small "$now" 60 360000; marks grown "$now" 60 200000; marks unknown "$now" 60 ""; marks edge "$now" 60 350000; marks under "$now" 60 349999
  printf 'title: home\nbranch: b\nsession: \nstate: working\n' > roles/hw.md; cp clear/z-asleep.md clear/hw.md; printf 'effort: medium\ncontext: 355000\n' > runs/hw.md; }; add zs
add grow small 120000; add grow small 180000; add grow grown 352000; list=$(as qa bash "$here/role.sh" clears)
has "list: a session awake in the last 6 hours" "[Clear z awake]" "$list"; hasnt "list: not one that sleeps longer" "[Clear z asleep]" "$list"; hasnt "list: not one that is ready to end" "z ended" "$list"; hasnt "list: not one whose role is free" "z freed" "$list"
hasnt "list: not one that is smaller now" "z small" "$list"; hasnt "list: not one of unknown size" "z unknown" "$list"; hasnt "list: not one under 350,000" "z under" "$list"; has "list: one of exactly 350,000" "[Clear z edge]" "$list"; has "list: one that grew over it" "[Clear z grown]" "$list"; hasnt "list: the computer at home, silent for 6 hours" "Clear home" "$list"
step_of() { sed -i "s/^last: .*/last: $(date +%s)/" "runs/z-$1.md"; }; add step_of asleep; says() { mkdir -p talks/c-1; echo "## hello" > talks/c-1/hw.md; }; add says; list=$(as qa bash "$here/role.sh" clears)
has "list: the next step brings a sleeping one back" "[Clear z asleep]" "$list"; has "list: a new message brings the computer at home back" "Clear home" "$list"
hw_size() { sed -i "s/^context: .*/context: 61000/" runs/hw.md; }; add hw_size; hasnt "list: the computer at home, small now" "Clear home" "$(as qa bash "$here/role.sh" clears)"
# hw writes its own size, only when it passes the limit, up or down
at_home() { (cd "$tmp/qa" && CLAUDE_CODE_REMOTE_SESSION_ID= CLAUDE_CODE_SESSION_ID=rec-hw CLAUDE_EFFORT=medium CLAUDE_PROJECT_DIR="$tmp/qa" LISTEN_SECONDS=2 LISTEN_STEP=1 timeout 30 bash "$here/talk.sh" wait c-1 hw > /dev/null 2>&1); inbox runs/hw.md; }
size rec-hw 355000; has "hw: its size" "context: 355005" "$(at_home)"; size rec-hw 356000; has "hw: not each time" "context: 355005" "$(at_home)"; size rec-hw 61000; has "hw: smaller, at once" "context: 61005" "$(at_home)"; has "hw: and its effort still" "effort: medium" "$(at_home)"
has "list: clear-check works for one that isn't in it" "NO: z-small is not cleared" "$(as qa bash "$here/role.sh" clear-check z-small)"
due=$(cd "$here/sessions-watcher" && python3 -c '
import due
s = "working since 2026-01-01 00:00 UTC"; t = 1767225600      # that moment in seconds
full = {"last": t + 100, "context": 350000}
print(due.due(s, {}, full, t + 200), due.due(s, {}, {"last": t + 100, "context": 349999}, t + 200),
      due.due(s, {"state": "cleared", "at": t + 150}, full, t + 200),
      due.due(s, {"state": "smaller", "at": t + 60}, full, t + 200),
      due.due(s, {"state": "ready", "at": t + 60}, full, t + 90000), due.due(s, {"state": "asked", "at": t + 100, "used": 350000}, full, t + 200),
      due.due(s, {"state": "asked", "at": t + 100, "used": 350000}, full, t + 7400))')
out=$(cd "$here/sessions-watcher" && python3 -c '
import due
print(due.night(1767225600), due.night(1767225600 + 36000))')     # 02:00 and 12:00 in Jerusalem
has "clear: nobody is asked at night" "True False" "$out"
has "clear: due at 350,000, again after two hours with no answer, not while one is open" "350000 None None 350000 None None 350000" "$due"

# at a shut-down nothing may be lost: a long memory is saved all the same, and it says so
out=$(as guide bash "$here/role.sh" down <<< "$big")
has "memory: down says that it is too long" "Saved all the same" "$out"; has "memory: down keeps it" "xxxx" "$(inbox memory/x-guide.md)"

# a role taken in a short clone gets the newest main, also when the clone has no common commit of the two
(cd "$tmp/seed" && git switch -q main && git switch -q -c claude/role-x-app && echo app > app.txt && git add app.txt && git commit -q -m "work of the app" && git push -q origin claude/role-x-app
 git switch -q main; for n in 1 2 3 4; do echo $n > new.txt; git add new.txt; git commit -q -m "main $n"; done; git push -q origin main)
git clone -q --depth 1 --no-single-branch "file://$tmp/origin.git" "$tmp/short"
(cd "$tmp/short" && git merge-base origin/main origin/claude/role-x-app > /dev/null) && bad "take: the clone of the test is not short" || ok "take: no common commit in the short clone"
out=$(cd "$tmp/short" && CLAUDE_CODE_REMOTE_SESSION_ID=session_Sapp CLAUDE_PROJECT_DIR="$tmp/short" bash "$here/role.sh" take x-app 2>&1)
has "take: it says that main is in it" "The newest main is in it" "$out"
[ "$(cat "$tmp/short/new.txt" 2>/dev/null)$(cat "$tmp/short/app.txt" 2>/dev/null)" = 4app ] && ok "take: both are there" || bad "take: main or the work is missing: $out"

# the issues of a role: one line each, and the look is remembered only when GitHub answered
mkdir -p "$tmp/gh" "$tmp/qa/tools" "$tmp/app/tools"; cp "$here/issues.py" "$tmp/qa/tools/"; cp "$here/issues.py" "$tmp/app/tools/"
printf '#!/bin/sh\ncase "$2" in *state=open*) echo '"'"'[{"number":7,"title":"seven","state":"open","body":"","updated_at":"2099-01-01T00:00:00Z","labels":[{"name":"x-app"},{"name":"todo"}]},{"number":8,"title":"eight","state":"open","body":"","updated_at":"2020-01-01T00:00:00Z","labels":[{"name":"x-guide"},{"name":"todo"}]}]'"'"' ;; *) echo "[]" ;; esac\n' > "$tmp/gh/gh"; chmod +x "$tmp/gh/gh"
look() { as "$1" env PATH="$tmp/gh:$PATH" bash "$here/role.sh" issues; }
first=$(look qa); has "issues: the QA sees all jobs" "#8 guide: eight" "$first"; has "issues: the first look" "the first look" "$first"
second=$(look qa); has "issues: changed since the look" "* #7" "$second"; hasnt "issues: the old one isn't marked" "* #8" "$second"
hasnt "issues: the app sees only its own" "eight" "$(look app)"
before=$(inbox looks/x-qa.md); printf '#!/bin/sh\nexit 1\n' > "$tmp/gh/gh"; has "issues: no answer is said" "nothing is noted as seen" "$(look qa 2>/dev/null)"; [ "$before" = "$(inbox looks/x-qa.md)" ] && ok "issues: and not noted as seen" || bad "issues: noted as seen without an answer"

# a session that looks for the first time gets the newest first, at most 2,000 characters, not the whole history
look() { rm -rf "$tmp/new"; git clone -q "$tmp/origin.git" "$tmp/new"; again; }
again() { (cd "$tmp/new" && CLAUDE_CODE_REMOTE_SESSION_ID=session_Sguide CLAUDE_PROJECT_DIR="$tmp/new" bash "$here/role.sh" news); }
for n in 1 2 3 4 5 6; do send qa guide "history-$n $(printf 'y%.0s' {1..500})" > /dev/null; done
first=$(look)
has "the first look: the newest" history-6 "$first"; has "the first look: the third" history-4 "$first"
hasnt "the first look: not the fourth" history-3 "$first"; has "the first look: says that there are more" "older ones are in" "$first"
[ "$(grep -n history-6 <<< "$first" | cut -d: -f1)" -lt "$(grep -n history-5 <<< "$first" | cut -d: -f1)" ] && ok "the first look: the newest first" || bad "the first look: the order"
[ ${#first} -le 2300 ] && ok "the first look: short" || bad "the first look: ${#first} characters"
send qa guide after-first > /dev/null
second=$(again)
has "the second look: the new one" after-first "$second"; hasnt "the second look: nothing old" history-6 "$second"
send qa guide "long-one $(printf 'z%.0s' {1..5000})" > /dev/null
has "a later look: whole, never cut" "$(printf 'z%.0s' {1..5000})" "$(again)"
third=$(look); has "the first look: a long message is cut" "cut here" "$third"; [ ${#third} -le 2400 ] && ok "the first look: and then it is short too" || bad "the first look, cut: ${#third} characters"

# names: a role id works as well as the name in the talk; the talk of all roles reaches a role without a line for it; an unknown name is refused (1 January 2027)
common() { mkdir -p talks/c-1; : > talks/c-1/qa-x.md; sed -i 's/^talk: t-1:qa$/&\ntalk: c-1:qa-x/' roles/x-qa.md; }; add common
csend() { echo "$3" | as "$1" bash "$here/talk.sh" send c-1 "x-$1" $2 2>&1; }
for r in qa app guide; do listen $r > /dev/null; done
has "by the role id in the cube's talk: rung" "RING app:x NOW" "$(send qa x-app by-role-id)"; has "and shown" by-role-id "$(listen app)"
has "the other name in the common talk: rung" "RING qa:x NOW" "$(csend app x-qa to-the-role)"; csend app qa-x to-the-name > /dev/null; got=$(listen qa); has "shown by the role id" to-the-role "$got"; has "and by the name" to-the-name "$got"
has "a role without a line there: sent, it is not at work" "(guide:x is not at work" "$(csend app x-guide no-line-there)"; csend app "" for-all-there > /dev/null; got=$(listen guide); has "and shown" no-line-there "$got"; hasnt "but not what is for all" for-all-there "$got"; has "nothing twice" "nothing new" "$(listen guide)"
got=$(send qa nobody lost-words); has "an unknown name is refused" "NOT SENT" "$got"; has "and it says who is there" "app:x (app)" "$got"; hasnt "nothing was sent" lost-words "$(listen app)"
got=$(send qa usage tokens-5); hasnt "the skill usage can be answered (2 January 2027)" "NOT SENT" "$got"; has "and it is in the talk" tokens-5 "$(git -C "$tmp/seed" fetch -q origin claude/step2-video-inbox; git -C "$tmp/seed" show FETCH_HEAD:talks/t-1/qa.md)"
has "the manager has another way" "wake.sh add" "$(send qa manager x)"

# many at once (1 January 2027: five tries were not enough): three sessions send four messages each, none is lost
for r in qa app guide; do (for i in 1 2 3 4; do send $r "" "crowd-$r-$i" 2>&1 | grep "NOT SENT"; done) & done > "$tmp/crowd"; wait
git -C "$tmp/seed" fetch -q origin claude/step2-video-inbox; lost=0; for r in qa app guide; do for i in 1 2 3 4; do git -C "$tmp/seed" show "FETCH_HEAD:talks/t-1/$r.md" | grep -q "crowd-$r-$i" || lost=$((lost + 1)); done; done
[ "$lost" = 0 ] && [ ! -s "$tmp/crowd" ] && ok "many at once: all twelve are there" || bad "many at once: $lost lost; $(cat "$tmp/crowd")"
# the goodbye at the end of the work, and a shut-down without waking (2 January 2027)
c() { as qa bash "$here/role.sh" closable x; }
for r in qa app guide; do echo tools/ >> "$tmp/$r/.git/info/exclude"; as $r git fetch -q origin; as $r git switch -q -C work origin/main; as $r bash "$here/role.sh" news > /dev/null; done
has "no goodbye: it is woken" "WAKE  app:x  session_Sapp  (it didn't say" "$(c)"
echo new > "$tmp/app/new.txt"; has "goodbye: not with an uncommitted file" "NOT DONE: commit" "$(echo mem | as app bash "$here/role.sh" done)"
as app git add new.txt; as app git commit -q -m new; as app git push -q origin HEAD:main; has "goodbye: not with work that is only on its role's branch" "app.txt" "$(echo mem | as app bash "$here/role.sh" done)"
as app git push -q origin HEAD:main; has "goodbye: all is on main" "READY FOR SHUTDOWN" "$(echo "last memory" | as app bash "$here/role.sh" done)"
out=$(c); has "it is closed without waking" "CLOSE WITHOUT WAKING  app:x  session_Sapp" "$out"; has "the others are woken" "WAKE  guide:x" "$out"
git -C "$tmp/seed" fetch -q origin claude/step2-video-inbox; has "its memory is kept" "last memory" "$(git -C "$tmp/seed" show FETCH_HEAD:memory/x-app.md)"
send guide qa not-for-app > /dev/null; has "a message to another one changes nothing" "CLOSE WITHOUT WAKING  app:x" "$(c)"
send qa app one-more > /dev/null; has "a message for it: it is woken" "(a message waits for it" "$(c)"
has "goodbye: not before the message is read" "one-more" "$(echo mem | as app bash "$here/role.sh" done)"
echo mem | as app bash "$here/role.sh" done > /dev/null; has "read, and goodbye again" "CLOSE WITHOUT WAKING  app:x" "$(c)"
as app bash "$here/role.sh" step < /dev/null > /dev/null; has "it was woken: the goodbye is old" "WAKE  app:x" "$(c)"
# one more computer beside hw (2 January 2027): hw:NAME is the role hw-NAME
pc=$(cd "$tmp/qa" && git fetch -q origin && git switch -q -C work origin/main && CLAUDE_PROJECT_DIR="$tmp/qa" bash "$here/role.sh" new hw-pc "Second computer" c-1:pc 2>&1)
has "computer: the role is made" "hw:pc" "$pc"
pc=$(cd "$tmp/qa" && CLAUDE_PROJECT_DIR="$tmp/qa" bash "$here/role.sh" take hw:pc 2>&1)
has "computer: taken by hw:NAME, on a computer without a session number" "You are the role hw:pc" "$pc"
has "computer: told that it is not hw" "not hw itself" "$pc"
hasnt "computer: keeps its session name" "Give this session its name" "$pc"
echo mem | as app bash "$here/role.sh" done > /dev/null; echo mem | as app bash "$here/role.sh" save > /dev/null; has "it saved again: the goodbye is old" "WAKE  app:x" "$(c)"
echo mem | as app bash "$here/role.sh" done > /dev/null; as app git commit -q --allow-empty -m more; as app git push -q origin HEAD:claude/role-x-app; has "its branch changed: it is woken" "(its branch is not" "$(c)"
# the inbox takes nothing: said loudly
printf '#!/bin/sh\nexit 1\n' > "$tmp/origin.git/hooks/pre-receive"; chmod +x "$tmp/origin.git/hooks/pre-receive"; sed 's/^    \[ "$try" = 12 \].*/    :/' "$here/talk.sh" > "$tmp/talk.sh"
has "the inbox takes nothing: loud" "NOT SENT" "$(echo x | as qa bash "$tmp/talk.sh" send t-1 qa 2>&1)"

rm -f "$tmp/origin.git/hooks/pre-receive"
# the computers at home: only the manager rings them, each at its own chat (Boaz, 2 January 2027); in every list, though they have no session number
here_at() { (cd "$tmp/qa" && CLAUDE_CODE_REMOTE_SESSION_ID= CLAUDE_CODE_SESSION_ID="$1" CLAUDE_PROJECT_DIR="$tmp/qa" "${@:2}"); }
to_pc() { echo "for $2" | as qa bash "$here/talk.sh" send c-1 "$1" "$2"; }
has "computer: no number of its chat yet" "nobody knows the number" "$(to_pc manager hw:pc)"
has "computer: its number is said" "hw:pc is rung at session_01AAAAAAAAAAAA" "$(as qa bash "$here/role.sh" session hw:pc session_01AAAAAAAAAAAA)"; as qa bash "$here/role.sh" session hw https://claude.ai/code/session_01BBBBBBBBBBBB > /dev/null
hasnt "computer: only a computer has one" "is rung at" "$(as qa bash "$here/role.sh" session app:x 01CCCCCCCCCCCC)"
out=$(to_pc manager hw:pc); has "computer: the manager rings the right one" "RING hw:pc NOW: send_message, session_id session_01AAAAAAAAAAAA," "$out"; hasnt "computer: and not the other" 01BBBB "$out"
out=$(to_pc manager hw:boaz-hw); has "computer: the other one too" "RING hw:boaz-hw NOW: send_message, session_id session_01BBBBBBBBBBBB," "$out"; hasnt "computer: and not the first" 01AAAA "$out"
out=$(to_pc qa-x hw:pc); has "computer: a QA asks the manager" "ask the manager to ring hw:pc" "$out"; hasnt "computer: a QA rings nobody there" "RING" "$out"
here_at rec-pc env LISTEN_SECONDS=1 LISTEN_STEP=1 timeout 30 bash "$here/talk.sh" wait c-1 pc > /dev/null; for i in 1 2 3 4 5 6 7 8; do [ -n "$(inbox adopted/hw-pc.md)" ] && break; sleep 1; done
got=$(as qa bash "$here/role.sh" adopted); has "computer: in the trace" "hw:pc                  since" "$got"; has "computer: in list live, with its chat" "session_01AAAAAAAAAAAA" "$(as qa bash "$here/role.sh" list live)"
full_pc() { printf 'state: ready\nat: %s\n' "$(date +%s)" > clear/hw.md; sed -i 's/^context: .*/context: 355000/' runs/hw.md; }; add full_pc; has "computer: its clear entry has its link" "session_01BBBBBBBBBBBB , on that computer" "$(as qa bash "$here/role.sh" clears)"
# the ids as people see them (Boaz, 2 January 2027: "guide 3x3 the name is guide:3x3 but i can tell it your are 3x3 guide or what ever"); inside, all stays
wrong=; count=0; ways() { (. "$here/talk.sh"; for w in "$@"; do norm "$w"; done) | sort -u; }
for c in 2x2 3x3 2x2x3 4x4 big-cubes skewb polaris redi-barrel five-axis-5x5 bandaged bandaged-3x3-tiles; do for t in guide qa app video planner creator auditor; do
  case $c in bandaged) n=bandaged-5x5 ;; bandaged-3x3-tiles) n=bicube ;; *) n=$c ;; esac; w=${n//-/ }; count=$((count + 1))
  [ "$(ways "$t:$n" "$n-$t" "$n $t" "$t $n" "$w $t" "$t $w" "the $w $t" "the $t of the $w" "${t^^} ${w^^}" "$t : $n" "$t of $w" "$c-$t" "$t:$c" "${t}_$n")" = "$c-$t" ] && [ "$(. "$here/talk.sh"; shown "$c-$t")" = "$t:$n" ] || wrong+="$c-$t "; done; done
[ -z "$wrong" ] && ok "ids: $count roles, each in 14 ways, one file" || bad "ids: $wrong"
for i in manager infra designer cloud sessions-watcher token-saver hw-setup new-cube-creator all-planner; do [ "$(. "$here/talk.sh"; norm "${i//-/ }"; norm "$i"; norm "The ${i^^}"; shown "$i")" = "$i"$'\n'"$i"$'\n'"$i"$'\n'"$i" ] || bad "ids: $i"; done
[ "$(ways hw hardware "video server" hw:boaz-hw "the hardware server" HW)" = hw ] && [ "$(ways hw:boaz-laptop hw-boaz-laptop "hw boaz laptop")" = hw-boaz-laptop ] && [ "$(. "$here/talk.sh"; shown hw; shown hw-boaz-laptop)" = $'hw:boaz-hw\nhw:boaz-laptop' ] && ok "ids: the computers" || bad "ids: the computers"
has "ids: only a type isn't taken" "Which guide? There are: guide:x" "$(as guide bash "$here/role.sh" take guide)"; has "ids: an unknown one" "There is no role" "$(as guide bash "$here/role.sh" take guide:nothing)"
for to in app:x "x app" x-app app; do out=$(echo "by the way $to" | as qa bash "$here/talk.sh" send t-1 qa "$to"); [[ $out == *"RING app:x NOW"* ]] && [[ $(listen app) == *"by the way $to"* ]] || bad "ids: a message to $to: $out"; done; ok "ids: a message to the new id, the old one and the name in the talk"
echo "me by id" | as qa bash "$here/talk.sh" send t-1 qa:x > /dev/null; has "ids: who writes, said by its id" "from qa, message t-1:qa:" "$(listen app)"
echo "a line" | as app bash "$here/manager/wake.sh" add app:x > /dev/null; echo "b line" | as app bash "$here/manager/wake.sh" add x-app > /dev/null; [ "$(inbox manager/raw.md | grep -A1 'from app:x$' | grep -cE '(a|b) line$')" = 2 ] && ok "ids: the queue, new and old" || bad "ids: the queue, new and old"
list=$(as qa bash "$here/role.sh" list x); has "list: its columns" "role id " "$list"; has "list: type, cube, name, state, session" "app:x                  app               x " "$list"; hasnt "list: one cube" "z awake" "$list"; has "list: by type" "app:x" "$(as qa bash "$here/role.sh" list app)"
as qa bash "$here/role.sh" new guide:9x9 "9x9 guide" t-1:nine > /dev/null; has "ids: a new role by its new id" "title: 9x9 guide" "$(inbox roles/9x9-guide.md)"; live=$(as qa bash "$here/role.sh" list live); has "list live: one with a session" "session_Sapp" "$live"; hasnt "list live: not a role that nobody has" "nobody yet" "$live"; has "but the whole list has it" "nobody yet" "$(as qa bash "$here/role.sh" list)"
# the trace: who runs the new version; told once, also when the computer started again
for i in 1 2 3 4 5 6 7 8; do [ -n "$(inbox adopted/x-app.md)" ] && break; sleep 1; done
rm -f "$tmp/app/.git/adopted"; hasnt "trace: told once" "Your role id is now" "$(step 91000)"; got=$(as qa bash "$here/role.sh" adopted); has "trace: since when" "app:x                  since" "$got"
add() { git -C "$tmp/seed" fetch -q origin claude/step2-video-inbox && git -C "$tmp/seed" checkout -q -f --detach FETCH_HEAD && (cd "$tmp/seed" && "$@" && git add -A && git commit -q -m x && git push -q origin HEAD:claude/step2-video-inbox); }
newer() { sed -i 's/^session: .*/session: another/' roles/x-app.md; }; add newer; has "trace: another session of the role: not yet" "app:x                  not yet" "$(as qa bash "$here/role.sh" adopted)"
[ -z "$(git -C "$tmp/seed" ls-tree -r --name-only HEAD | grep :)" ] && [ -z "$(git -C "$tmp/origin.git" for-each-ref | grep ':')" ] && ok "ids: no file and no branch with a :" || bad "ids: a file or a branch with a :"

[ $fails = 0 ] && echo "all passed" || { echo "$fails failed"; exit 1; }
