#!/bin/bash
# The manager's background queue (wake.sh), with a repository of its own in a temporary folder: no network, nothing real is touched.
#
#     bash tools/manager/wake_test.sh
here=$(cd "$(dirname "$0")" && pwd)
tmp=$(mktemp -d); trap 'kill $(jobs -p) 2>/dev/null; rm -rf "$tmp"' EXIT
export GIT_AUTHOR_NAME=test GIT_AUTHOR_EMAIL=test@example.com GIT_COMMITTER_NAME=test GIT_COMMITTER_EMAIL=test@example.com
export GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_NOSYSTEM=1
unset CLAUDE_CODE_SESSION_ID CLAUDE_EFFORT CLAUDE_CODE_REMOTE_SESSION_ID CLAUDE_PROJECT_DIR TALK_TRAILER

fails=0
ok() { echo "ok    $1"; }
bad() { echo "FAIL  $1"; fails=$((fails + 1)); }
has() { if grep -qF -- "$2" <<< "$3"; then ok "$1"; else bad "$1: no \"$2\" in: $3"; fi; }
hasnt() { if grep -qF -- "$2" <<< "$3"; then bad "$1: \"$2\" is in: $3"; else ok "$1"; fi; }
is() { [ "$2" = "$3" ] && ok "$1" || bad "$1: $3, not $2"; }

git init -q --bare -b main "$tmp/origin.git"
git clone -q "$tmp/origin.git" "$tmp/seed" 2>/dev/null; cd "$tmp/seed" || exit 1
git commit -q --allow-empty -m main && git push -q origin HEAD:main
git switch -q --orphan claude/step2-video-inbox && mkdir roles
role() { printf 'title: %s\nsession: %s\nstate: working since 2026-12-31 07:00 UTC\nmodel: claude-%s-5\neffort: medium\n' "$1" "$2" "$3" > "roles/$1.md"; }
role manager Mm sonnet; role 3x3-app Aa opus; role 3x3-qa Qq opus      # the QA is on the wrong model
git add -A && git commit -q -m inbox && git push -q origin HEAD:claude/step2-video-inbox
for r in manager app; do git clone -q "$tmp/origin.git" "$tmp/$r"; done
wake() { local r=$1; shift; (cd "$tmp/$r" && timeout 60 bash "$here/wake.sh" "$@"); }

RING='RING manager NOW, nobody listens: send_message, session_id session_Mm, message "inbox: background queue, from 3x3-app"'
out=$(wake manager take)
has "one look at the teams comes with the take" "3x3-qa claude-opus-5 medium" "$out"
hasnt "who is right isn't in it" "3x3-app claude" "$out"
wake manager done > /dev/null
is "told once, then nothing waits" "nothing waits" "$(wake manager take)"

out=$(echo "the menu is done" | wake app add 3x3-app); hasnt "an ordinary message doesn't ring" "RING manager NOW" "$out"; has "and says so" "don't ring" "$out"
echo "the page too" | wake app add 3x3-app > /dev/null
out=$(printf '"make the buttons bigger"\nThe manager should know.\n' | wake app add 3x3-app --boaz); hasnt "his words to this session don't ring the manager" "RING manager NOW" "$out"; has "but they wait in the queue" "NO RING" "$out"
has "his words in Hebrew ring" "$RING" "$(printf '"תשלח למנהל"\n' | wake app add 3x3-app --boaz)"
has "send to the manager: rings" "$RING" "$(printf '"good, now the 2x2, send to the manager"\nThe 2x2 is yours to start.\n' | wake app add 3x3-app --boaz)"
has "--now always rings" "$RING" "$(echo ready | wake app add 3x3-app --now)"

out=$(wake manager take)
has "marked as from Boaz, with the session" "from 3x3-app, Boaz, now" "$out"
has "his words are there" '"good, now the 2x2, send to the manager"' "$out"
has "the one without a ring is there too" "make the buttons bigger" "$out"
has "the first one is there" "the menu is done" "$out"; has "and the one without a ring" "the page too" "$out"
echo "one more" | wake app add 3x3-app > /dev/null
wake manager done > /dev/null; has "it survives the end of the round" "one more" "$(wake manager take)"
wake manager done > /dev/null; is "after the round nothing waits" "nothing waits" "$(wake manager take)"

out=$(echo "a call is still needed" | wake manager add call); hasnt "the manager's own note rings nobody" "RING" "$out"
idle() { (cd "$tmp/manager" && CLAUDE_CODE_REMOTE_SESSION_ID=cse_Mm bash "$here/../role.sh" step < /dev/null); }
out=$(idle); hasnt "something waits: the hook doesn't say empty" "queue is empty" "$out"; has "it says that something waits" "waiting in your background queue: first" "$out"
wake manager take > /dev/null; wake manager done > /dev/null; has "nothing waits: the hook saves the look" "queue is empty" "$(idle)"
echo ready | wake app add 3x3-app --now > /dev/null; hasnt "urgent waits: the hook doesn't say empty" "queue is empty" "$(idle)"
wake manager take > /dev/null; wake manager done > /dev/null
out=$(wake manager wait); is "there is no waiting any more" 2 $?; has "it says why" "no timer" "$out"
echo "x" | wake app add 3x3-app --baoz > /dev/null 2>&1; is "a misspelled option is refused, not sent as ordinary" 2 $?

# the hook: only the ring gets through to the manager
hook() { echo "{\"tool_input\": $2}" | CLAUDE_PROJECT_DIR="$tmp/app" CLAUDE_CODE_REMOTE_SESSION_ID="cse_$1" python3 "$here/no_direct.py" 2> /dev/null; echo $?; }
line='"message": "inbox: background queue, from 3x3-app'
is "hook: the ring" 0 "$(hook Aa "{\"session_id\": \"session_Mm\", $line\"}")"
is "hook: the ring with more text" 2 "$(hook Aa "{\"session_id\": \"session_Mm\", $line. Please push\"}")"
is "hook: the ring with a second line" 2 "$(hook Aa "{\"session_id\": \"session_Mm\", $line\\n\"}")"
is "hook: the ring that interrupts" 2 "$(hook Aa "{\"session_id\": \"session_Mm\", \"priority\": \"now\", $line\"}")"
is "hook: another message" 2 "$(hook Aa '{"session_id": "session_Mm", "message": "the menu is done"}')"
is "hook: a QA to its parent" 2 "$(hook Qq '{"session_id": "@parent", "message": "done"}')"
is "hook: to another session" 0 "$(hook Aa '{"session_id": "session_Qq", "message": "done"}')"

git fetch -q origin claude/step2-video-inbox; git reset -q --hard FETCH_HEAD; sed -i 's/^state: .*/state: ended/' roles/manager.md; git commit -qam end; git push -q origin HEAD:claude/step2-video-inbox
out=$(echo x | wake app add 3x3-app --now); hasnt "no manager at work: no ring" "RING" "$out"; has "and it says so" "not at work" "$out"

[ $fails = 0 ] && echo "all passed" || { echo "$fails failed"; exit 1; }
