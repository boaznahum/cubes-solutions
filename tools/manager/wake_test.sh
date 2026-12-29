#!/bin/bash
# The manager's background queue (wake.sh), with a repository of its own in a temporary folder: no network, nothing real is touched.
#
#     bash tools/manager/wake_test.sh
here=$(cd "$(dirname "$0")" && pwd)
tmp=$(mktemp -d); trap 'kill $(jobs -p) 2>/dev/null; rm -rf "$tmp"' EXIT
export GIT_AUTHOR_NAME=test GIT_AUTHOR_EMAIL=test@example.com GIT_COMMITTER_NAME=test GIT_COMMITTER_EMAIL=test@example.com
export GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_NOSYSTEM=1 LISTEN_STEP=1 LISTEN_SECONDS=6
unset CLAUDE_CODE_SESSION_ID CLAUDE_EFFORT CLAUDE_CODE_REMOTE_SESSION_ID CLAUDE_PROJECT_DIR TALK_TRAILER

fails=0
ok() { echo "ok    $1"; }
bad() { echo "FAIL  $1"; fails=$((fails + 1)); }
has() { if grep -qF -- "$2" <<< "$3"; then ok "$1"; else bad "$1: no \"$2\" in: $3"; fi; }
is() { [ "$2" = "$3" ] && ok "$1" || bad "$1: $3, not $2"; }

git init -q --bare -b main "$tmp/origin.git"
git clone -q "$tmp/origin.git" "$tmp/seed" 2>/dev/null; cd "$tmp/seed" || exit 1
mkdir -p tools/manager; echo 30 > tools/manager/period
git add -A && git commit -q -m main && git push -q origin HEAD:main
git switch -q --orphan claude/step2-video-inbox && git commit -q --allow-empty -m inbox && git push -q origin HEAD:claude/step2-video-inbox
for r in manager app; do git clone -q "$tmp/origin.git" "$tmp/$r"; done
wake() { local r=$1; shift; (cd "$tmp/$r" && timeout 60 bash "$here/wake.sh" "$@"); }

wake manager take > /dev/null                                   # the manager was awake just now: the 30 minutes begin

echo "the menu is done" | wake app add 3x3-app > /dev/null
wake manager wait > /dev/null; is "an ordinary message waits for the period" 1 $?

LISTEN_SECONDS=40 wake manager wait > "$tmp/wait.out" & w=$!
sleep 3; start=$SECONDS
out=$(printf '"good, now the 2x2"\nThe 2x2 is yours to start.\n' | wake app add 3x3-app --boaz)
has "the sender is told that it goes at once" "within a minute" "$out"
wait $w; is "Boaz's words wake the manager" 0 $?
[ $((SECONDS - start)) -lt 15 ] && ok "at once ($((SECONDS - start)) s)" || bad "only after $((SECONDS - start)) s"
has "it says what to run" "wake.sh take" "$(cat "$tmp/wait.out")"

out=$(wake manager take)
has "marked as from Boaz, with the session" "from 3x3-app, Boaz, now" "$out"
has "his words are there" '"good, now the 2x2"' "$out"
has "what waited comes along" "the menu is done" "$out"
wake manager wait > /dev/null; is "taken: it wakes nobody again" 1 $?
wake manager done > /dev/null
is "after the round nothing waits" "nothing waits" "$(wake manager take)"

echo "ready" | wake app add 3x3-app --now > /dev/null
wake manager wait > /dev/null; is "--now still wakes at once" 0 $?
echo "x" | wake app add 3x3-app --baoz > /dev/null 2>&1; is "a misspelled option is refused, not sent as ordinary" 2 $?

[ $fails = 0 ] && echo "all passed" || { echo "$fails failed"; exit 1; }
