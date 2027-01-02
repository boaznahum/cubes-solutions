"""The edits that added the role hw:NAME, one more computer beside hw (Boaz, 2027-01-02). Ran once, in this order; kept as the record.
A second run stops at the first text that is changed already. Run from the repository root: python3 tools/manager/add_computer_role.py"""
import re
def sub(p, a, b, n=1):
    s = open(p, encoding='utf-8').read()
    assert s.count(a) == n, (p, a, s.count(a))
    open(p, 'w', encoding='utf-8', newline='\n').write(s.replace(a, b))
p = 'tools/role.sh'
sub(p, "field() { sed -n", 'computer() { [[ $1 == hw || $1 == hw-* ]]; }      # a role on a computer at home: no cloud session, no page, never closed from here\nfield() { sed -n')
sub(p, '[ "$1" != hw ] || last=', '! computer "$1" || last=')
sub(p, "'talks/*/hw.md')      #", '"talks/*/$(cut -d: -f2 <<< "$(field talk | head -1)").md")      #')
sub(p, '[ "$i" != hw ] || { where=$(field session); where="Open', '[[ $i != hw-* ]] || where="In the Claude window of that computer, type /clear."; [ "$i" != hw ] || { where=$(field session); where="Open')
sub(p, '$i != manager && $i != hw ]]', '$i != manager ]] && ! computer "$i"')
sub(p, '[ "$id" = hw ] || full "$id"', 'computer "$id" || full "$id"')
sub(p, '[ "$i" != hw ] && [ -n "$(field session)" ]', '! computer "$i" && [ -n "$(field session)" ]')
sub(p, 'case $1 in sessions-watcher|hw)', 'case $1 in sessions-watcher|hw|hw-*)')
sub(p, '[ "$id" = hw ] && [ -n "$session" ] && { echo "The role hw is only for Boaz\'s computer at home: there the skill video-server."', 'computer "$id" && [ -n "$session" ] && { echo "The role $id is only for Boaz\'s computer at home."')
s = open(p).read().replace('(manager|hw|cloud|sessions-watcher)$', '(manager|hw|hw-.*|cloud|sessions-watcher)$'); open(p,'w').write(s)
sub(p, '''  echo "- With this role Boaz allows''', '''  [[ $id != hw-* ]] || echo "- Keep the session name you were started with; don't use the title as a name."
  echo "- With this role Boaz allows''')
sub(p, '''  echo "- Give this session its name:''', '''  [[ $id == hw-* ]] || echo "- Give this session its name:''')
sub(p, '''  [ "$job" != qa ] ||''', '''  if [[ $1 == hw-* ]]; then      # one more computer beside hw
    t=$(field talk | head -1); echo "- You are one more computer beside hw, not hw itself: never its name video-creation-hw-server, its branch or its talk file. Read tools/local-machine-remote-control/SECOND-COMPUTER.md."
    echo "- Orders: only those sent to you by name (${t##*:}) and what Boaz asks here. An order to hw is not yours. Wait for them in the background: bash tools/talk.sh wait ${t/:/ }, and again after each."
  fi
  [ "$job" != qa ] ||''')
p = 'tools/talk.sh'
sub(p, 'case $id in hw) [', 'case $id in hw|hw-*) [')
sub(p, '(hw reads its inbox', '($id reads its inbox')
p = '.claude/skills/video-server/SKILL.md'
sub(p, "**In the cloud, or on another computer: stop here.** This session can't be the server; it can ask the server.", "**In the cloud, or on another computer: stop here.** This session can't be the server; it can ask the server.\n**\"You are hw:NAME\"** is a second computer, not this skill: `bash tools/role.sh take hw:NAME`.")
p = 'rules/sessions.md'
sub(p, '| Hardware | | `hw` |', '| Hardware | | `hw`; `hw-boaz-laptop` (typed hw:boaz-laptop), a second computer |')
open('tools/local-machine-remote-control/SECOND-COMPUTER.md','w',encoding='utf-8',newline='\n').write('''# A second computer beside `hw`

**Start it:** in its folder, `git pull`, then `claude`, and say `you are hw:boaz-laptop`. It runs `bash tools/role.sh take hw:boaz-laptop`.
Later starts in the same folder know the role by themselves.

It takes only orders sent to it by name (`boaz-laptop` in the talk `white-white-324`) or asked in its chat. Who sends what to which computer isn't decided yet.

## Set up (Windows 11, done 2 January 2027)

- Folders, beside each other: `cube-solutions-main` (the clone) and `hw-worker-boaz-laptop` (its worktree).
- Git and Claude Code. `git config --global user.name` and `user.email`, and one sign-in to GitHub at the first push.
- WSL2: as administrator `wsl --install --no-distribution`, restart, then `wsl --install -d Ubuntu-24.04 --location DRIVE:\\FOLDER\\Ubuntu-24.04`.
  Swap file: `swapFile=` under `[wsl2]` in `.wslconfig`. Check: `wsl -d Ubuntu-24.04 -- nvidia-smi`.
- Tests of the apps: in Ubuntu, never Windows (`STATE.md`, "Tests of the apps").

## Still to do for videos

Python 3.13 with `bpy==5.3.1 pillow numpy shapely==2.2.0` in a `not-worktrees\\video-python` (as `STATE.md`, "Where things are"), Google Drive for desktop, the Google voice key (`save-google-key.ps1`, typed on the computer only).
''')

# the tests, in tools/talk_test.sh
p='tools/talk_test.sh'
s=open(p).read()
L=s.rstrip('\n').split('\n')
add=r'''# one more computer beside hw (2 January 2027): hw:NAME is the role hw-NAME
pc=$(cd "$tmp/qa" && git fetch -q origin && git switch -q -C work origin/main && CLAUDE_PROJECT_DIR="$tmp/qa" bash "$here/role.sh" new hw-pc "Second computer" c-1:pc 2>&1)
has "computer: the role is made" "hw-pc" "$pc"
pc=$(cd "$tmp/qa" && CLAUDE_PROJECT_DIR="$tmp/qa" bash "$here/role.sh" take hw:pc 2>&1)
has "computer: taken by hw:NAME, on a computer without a session number" "You are the role hw-pc" "$pc"
has "computer: told that it is not hw" "not hw itself" "$pc"
hasnt "computer: keeps its session name" "Give this session its name" "$pc"'''.split('\n')
i=len(L)-1
while not L[i].startswith(('[ "$fails"','echo','exit','if')): i-=1
while L[i-1].startswith(('[ "$fails"','echo')): i-=1
L[i:i]=add
open(p,'w').write('\n'.join(L)+'\n')
