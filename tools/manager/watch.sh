#!/bin/bash
# Watches the open teams without tokens: it ends, and so wakes the manager, only when something may be wrong (Boaz, 2026-12-28:
# "if something is broke again, or all application are idle, make sure the manager call me").
#   bash tools/manager/watch.sh [MINUTES]      in the background, timeout 7200000; one at a time; only while teams are open
# QUIET: no open team has pushed or written in its talk for MINUTES (45). Look with get_session and list_events: does one wait for a
#        permission, or has it stopped? Get it going again; it can't without Boaz: queue, page, a message in the chat, call.py until.
# FAILED: GitHub's checks on main have been red for two looks, 20 minutes. Ask the QA; nobody repairs it: the same.
# NOBODY: no team is open any more: queue, page, a message in the chat, call.py until.
# WRONG: a session is not on the model and effort of its role (Boaz, 2026-12-28: "I want to get alert ... call me"): check with
# get_session, then a message in the chat and call.py until. Each one is told once. It reads what the sessions wrote in their
# roles (role.sh), so it knows only what they recorded. The computer at home records nothing: it is asked in its git inbox, the
# talk white-white-324, every two hours (Boaz, 2026-12-28), and its line "MODEL-CHECK: model effort" is read. No answer in 30
# minutes: it ends too, "NO ANSWER" (its computer may be off: say so in the chat, no call).
cd "$(git rev-parse --show-toplevel)" || exit 1
told="$(git rev-parse --absolute-git-dir)/watch-told"; touch "$told"
wrong() {   # "ID MODEL EFFORT" of every session that is not on what its role wants and wasn't told yet
  git fetch -q origin claude/step2-video-inbox || return 0
  local f role id m e want
  for f in $(git ls-tree --name-only origin/claude/step2-video-inbox roles/); do
    role=$(git show "origin/claude/step2-video-inbox:$f"); id=$(basename "$f" .md)
    grep -q '^session: .' <<<"$role" || continue
    m=$(sed -n 's/^model: //p' <<<"$role"); e=$(sed -n 's/^effort: //p' <<<"$role")
    case $id in manager|*-qa) want=sonnet ;; *) want=opus ;; esac
    { [ -z "$m" ] || [[ $m == claude-$want-* ]]; } && { [ -z "$e" ] || [ "$e" = medium ]; } && continue
    grep -qxF "$id $m $e" "$told" || echo "$id $m $e"
  done
}
asked="$(git rev-parse --absolute-git-dir)/watch-hw-asked"      # one line: when it was asked, and "open" until the answer
hw() {      # asks, or reads the answer; prints only when something is wrong
  local t=0 open="" now line m e; [ -f "$asked" ] && read -r t open < "$asked"; now=$(date +%s)
  if [ -n "$open" ]; then
    git fetch -q origin claude/step2-video-inbox || return 0
    line=$(git log -p --since="@$t" --format= origin/claude/step2-video-inbox -- talks/white-white-324/hw.md | grep -m1 '^+.*MODEL-CHECK: ')
    if [ -n "$line" ]; then
      read -r m e <<<"${line#*MODEL-CHECK: }"; e=${e%%[^a-z]*}; echo "$t" > "$asked"
      [[ $m == claude-opus-* && $e = medium ]] || echo "WRONG model or effort: hw $m $e"
    elif [ $((now - t)) -gt 1800 ]; then echo "$t" > "$asked"; echo "NO ANSWER from hw about its model and effort"; fi
  elif [ $((now - t)) -ge 7200 ]; then
    printf '**For `hw`, from the manager\x27s watcher:** your model and effort now? Look, do not answer from memory (`echo $CLAUDE_EFFORT`, your model). Answer here with one line, exactly: `MODEL-CHECK: claude-... effort`. Change nothing.\n' |
      timeout 60 bash tools/talk.sh send white-white-324 manager > /dev/null 2>&1 && echo "$now open" > "$asked"
  fi
}
quiet=${1:-45}; last=""; since=$(date +%s); red=0; round=0
while :; do
  bad=$(wrong)
  [ -z "$bad" ] || { echo "$bad" >> "$told"; echo "WRONG model or effort:"; echo "$bad"; exit 0; }
  answer=$(hw)
  [ -z "$answer" ] || { echo "$answer"; exit 0; }
  roles=$(bash tools/role.sh list 2>/dev/null) || roles=""
  if [ -n "$roles" ]; then
    open=$(grep 'session_' <<<"$roles" | awk '{print $1}' | grep -vx -e manager -e hw)
    [ -n "$open" ] || { echo "NOBODY: no team is open any more"; exit 0; }
    refs=(refs/heads/main refs/heads/claude/step2-video-inbox); for r in $open; do refs+=("refs/heads/claude/role-$r"); done
    now=$(git ls-remote origin "${refs[@]}" 2>/dev/null)
    if [ -n "$now" ] && [ "$now" != "$last" ]; then last=$now; since=$(date +%s); fi
    [ $(( $(date +%s) - since )) -lt $(( quiet * 60 )) ] || { echo "QUIET: nothing new for $quiet minutes from:" $open; exit 0; }
  fi
  if [ $((round % 2)) = 0 ]; then
    out=$(bash tools/checks.sh 2>/dev/null); [ $? = 1 ] && red=$((red + 1)) || red=0
    [ $red -lt 3 ] || { echo "FAILED on main:"; grep -v -e success -e running <<<"$out"; exit 0; }
  fi
  round=$((round + 1)); sleep 300
done
