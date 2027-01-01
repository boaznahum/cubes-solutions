#!/bin/bash
# tools/extras.py, in a repository of its own in a temporary folder: on and off, a clear while one is on, and a pull that changes the settings while one is on.
#   bash tools/extras_test.sh
here=$(cd "$(dirname "$0")" && pwd); tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT
export GIT_AUTHOR_NAME=test GIT_AUTHOR_EMAIL=test@example.com GIT_COMMITTER_NAME=test GIT_COMMITTER_EMAIL=test@example.com GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_NOSYSTEM=1
unset CLAUDE_CODE_SESSION_ID CLAUDE_CODE_REMOTE_SESSION_ID CLAUDE_PROJECT_DIR TALK_TRAILER
fails=0; ok() { if [ "$1" = "$2" ]; then echo "ok    $3"; else echo "FAIL  $3: \"$1\", not \"$2\""; fails=$((fails + 1)); fi; }
git init -q --bare -b main "$tmp/origin.git"; git clone -q "$tmp/origin.git" "$tmp/other" 2> /dev/null; cd "$tmp/other" || exit 1
mkdir -p .claude tools; cp "$here/../.claude/settings.json" .claude/; cp "$here/extras.py" "$here/pull-main.sh" tools/      # no role.sh: pull-main.sh goes on without it
git add -A; git commit -q -m all; git push -q origin HEAD:main; git clone -q "$tmp/origin.git" "$tmp/mine"; cd "$tmp/mine" || exit 1
x() { python3 tools/extras.py "$@"; }; on() { x | sed -n 's/: on$//p' | tr '\n' ' '; }; denied() { grep -c '"mcp__claude-artifacts__\*"' .claude/settings.json; }

ok "$(on)" "" "at the start all are off"
ok "$(x off | tail -1)" "All extra tools are off: tell Boaz so in your chat." "off says what Boaz must hear"
x on pages > /dev/null; x on office > /dev/null
ok "$(on)" "pages office " "two are on"; ok "$(denied)" 0 "pages is not refused any more"
ok "$(git status --porcelain)" "" "git doesn't see it: nobody commits it"
(cd "$tmp/other" && echo 1 > a.txt && git add a.txt && git commit -q -m a && git push -q origin HEAD:main)
bash tools/pull-main.sh > /dev/null; ok "$(cat a.txt 2> /dev/null) $(on)" "1 pages office " "a pull of other files: main is in, both still on"
(cd "$tmp/other" && sed -i 's/"bashOutputMaxChars": [0-9]*/"bashOutputMaxChars": 7777/' .claude/settings.json && git commit -qam b && git push -q origin HEAD:main)
bash tools/pull-main.sh > "$tmp/out"; ok "$(grep -c 7777 .claude/settings.json) $(on)" "1 pages office " "a pull that changes the settings: main is in, both still on"
ok "$(grep -c 'could not be merged' "$tmp/out")" 0 "and no word of a conflict"
ok "$(x off | tail -1)" "All extra tools are off: tell Boaz so in your chat." "off again"; ok "$(on)$(denied)" 1 "pages is refused again"
sed -i 's/7777/6666/' .claude/settings.json; x off > /dev/null; ok "$(grep -c 6666 .claude/settings.json)" 1 "off leaves somebody's work on the settings alone"; git checkout -q .claude/settings.json
grep -v 'mcp__claude-artifacts__' .claude/settings.json > "$tmp/s" && python3 - "$tmp/s" .claude/settings.json <<'P'
import re, sys
open(sys.argv[2], 'w').write(re.sub(r',(\s*\])', r'\1', open(sys.argv[1]).read()))
P
ok "$(x off | tail -1)" "STILL ON: pages" "one that is not off is named"
[ $fails = 0 ] && echo "all passed" || { echo "$fails failed"; exit 1; }
