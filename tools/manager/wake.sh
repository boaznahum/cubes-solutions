#!/bin/bash
# The manager is woken at most once in T minutes (Boaz, 2026-12-28). T: tools/manager/period on main.
# Whatever is for it waits in one background queue, manager/raw.md on the inbox branch: one writer at a time, because a push
# that lost the race is made again from the new file.
#
#     bash tools/manager/wake.sh add YOUR-ROLE < message.md   # every session and watcher, in place of send_message
#     bash tools/manager/wake.sh add YOUR-ROLE --now < message.md   # handle at once, T doesn't count (a shut-down's steps)
#     bash tools/manager/wake.sh add YOUR-ROLE --boaz < message.md  # Boaz typed it in your chat, his words in it: at once too
#     bash tools/manager/wake.sh wait      # the manager, in the background (timeout 7200000): runs watch.sh; ends when
#                                          # something waits AND T has passed since the manager's last wake, or for --now, --boaz
#     bash tools/manager/wake.sh take      # the manager, first at every wake, also when Boaz writes: prints all that waits
#     bash tools/manager/wake.sh done      # the manager, after the round: removes what it took
#     bash tools/manager/wake.sh show      # the background queue as it is
#
# Untaken or unfinished items stay: a manager that was restarted in the middle gets them again.
here=$(cd "$(dirname "$0")" && pwd)
cd "$(git rev-parse --show-toplevel)" || exit 1
. "$here/../talk.sh"
file=manager/raw.md

period() { local p; p=$(git show origin/main:tools/manager/period 2>/dev/null || cat "$here/period"); [[ $p =~ ^[0-9]+$ ]] || p=30; echo "$p"; }
last() { local n; n=$(sed -n '1s/^last: //p' <<<"$1"); echo "${n:-0}"; }      # when the manager last took the queue
body() { [ -z "$1" ] || sed '1{/^last: /d}' <<<"$1"; }
save() {    # text of the commit, function that prints the new file from the old one ($old)
  local n; for n in 1 2 3; do put "$file" "$1" "$2" >/dev/null && return 0; sleep $((RANDOM % 5 + 2)); done
  echo "the background queue could not be written" >&2; return 1
}
now_is() { get; old=$(git show "$ref:$file" 2>/dev/null); }

case $1 in
add)
  from=$2; [[ $from =~ ^[a-z0-9-]+$ ]] || { echo "bash tools/manager/wake.sh add YOUR-ROLE < message.md"; exit 2; }
  at="at its next wake (at most $(period) minutes)"
  case $3 in "") ;; --now) from="$from, now" at="within a minute" ;; --boaz) from="$from, Boaz, now" at="within a minute" ;; *) echo "unknown: $3 (--now or --boaz)" >&2; exit 2 ;; esac
  block=$(sed 's/^/    /'); [ -n "${block// /}" ] || { echo "no message"; exit 1; }
  added() {
    echo "last: $(last "$old")"; [ -z "$(body "$old")" ] || printf '%s\n\n' "$(body "$old")"
    [[ "$old"$'\n\n' == *"from $from"$'\n'"$block"$'\n\n'* ]] || printf '## new %s, from %s\n%s\n' "$(date -u '+%Y-%m-%d %H:%M UTC')" "$from" "$block"
  }
  save "background queue: from $from" added && echo "in the manager's background queue; it reads it $at" ;;
take)
  bash "$here/../role.sh" beat >/dev/null 2>&1      # the manager's own context, for due.py
  now=$(date +%s)
  taken() { echo "last: $now"; body "$old" | sed 's/^## new /## taken /'; }
  save "manager: took the background queue" taken || exit 1
  if grep -q '^## ' <<<"$old"; then body "$old" | sed 's/^## \(new\|taken\) /## /'; else echo "nothing waits"; fi ;;
done)
  rest() { echo "last: $(last "$old")"; body "$old" | awk '/^## /{ skip = /^## taken / } !skip'; }
  save "manager: round done" rest && echo "done" ;;
wait)
  bash "$here/watch.sh" >/dev/null 2>&1 & watcher=$!
  trap 'kill $watcher 2>/dev/null' EXIT
  while listening; do                 # 55 minutes, as every listener (talk.sh)
    git fetch -q origin main 2>/dev/null; now_is
    new=$(grep '^## new ' <<<"$old")   # at night, Boaz's time, a phone call that still waits wakes nobody
    [ "$(TZ=Asia/Jerusalem date +%-H)" -ge 7 ] || new=$(grep -v ', from call$' <<<"$new")
    if grep -q ', now$' <<<"$new" || { [ -n "$new" ] && [ $(($(date +%s) - $(last "$old"))) -ge $(($(period) * 60)) ]; }; then
      echo "WAKE: $(grep -c '^## new ' <<<"$old") new in the background queue. Run: bash tools/manager/wake.sh take"; exit 0
    fi
    sleep "${LISTEN_STEP:-20}"
  done
  echo "nothing to wake you for: run bash tools/manager/wake.sh wait again"; exit 1 ;;
show) now_is; echo "T: $(period) minutes"; echo "${old:-empty}" ;;
*) sed -n '2,15p' "$0"; exit 2 ;;
esac
