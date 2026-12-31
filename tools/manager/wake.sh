#!/bin/bash
# The manager's background queue. No timer (Boaz, 2026-12-31: "Yes, just no timers"): whoever writes in it rings the manager, when this script says so.
# It is manager/raw.md on the inbox branch: one writer at a time, because a push that lost the race is made again from the new file.
#
#     bash tools/manager/wake.sh add YOUR-ROLE < message.md   # every session, in place of a long send_message; then ring, if it prints RING
#     bash tools/manager/wake.sh add YOUR-ROLE --now < message.md   # urgent (a shut-down's steps): always a ring
#     bash tools/manager/wake.sh add YOUR-ROLE --boaz < message.md  # Boaz typed it in your chat, his words in it: always a ring
#     bash tools/manager/wake.sh take      # the manager, first at every wake, also when Boaz writes: one look of watch.sh, then all that waits
#     bash tools/manager/wake.sh done      # the manager, after the round: removes what it took
#     bash tools/manager/wake.sh show      # the background queue as it is
#
# An ordinary message rings only when none has waited since the last take: one ring for many messages. After 30 minutes the next writer rings
# again, for a ring that was lost. Untaken or unfinished items stay: a manager that was restarted in the middle gets them again.
here=$(cd "$(dirname "$0")" && pwd)
cd "$(git rev-parse --show-toplevel)" || exit 1
. "$here/../talk.sh"
file=manager/raw.md

waits() {   # does an ordinary message already wait, not older than 30 minutes? Its writer has rung. Notes of the manager itself (watch, call) don't count
  local at now; now=$(date +%s)
  while read -r at; do [ $((now - $(date -u -d "$at" +%s 2>/dev/null || echo 0))) -ge 1800 ] || return 0
  done < <(grep '^## new ' <<<"$old" | grep -vE ', from (watch|call|manager)$' | sed 's/^## new \(.*\) UTC, from .*/\1/')
  return 1
}
rings() {   # whom to ring. Only this line gets through to the manager (no_direct.py)
  local role sid; role=$(git show "$ref:roles/manager.md" 2>/dev/null); sid=$(sed -n 's/^session: //p' <<<"$role")
  if [ -n "$sid" ] && grep -q '^state: working' <<<"$role"; then echo "RING manager NOW, nobody listens: send_message, session_id session_$sid, message \"inbox: background queue, from $1\""
  else echo "(the manager is not at work: it reads this when it is started again)"; fi
}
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
  id=$from ring=""
  case $3 in "") ;; --now) from="$from, now" ring=1 ;; --boaz) from="$from, Boaz, now" ring=1 ;; *) echo "unknown: $3 (--now or --boaz)" >&2; exit 2 ;; esac
  block=$(sed 's/^/    /'); [ -n "${block// /}" ] || { echo "no message"; exit 1; }
  added() {       # the note for the ring is made here, from the file that this message really came into
    if [ -n "$ring" ] || ! waits; then echo yes; else echo no; fi > "$note"
    echo "last: $(last "$old")"; [ -z "$(body "$old")" ] || printf '%s\n\n' "$(body "$old")"
    [[ "$old"$'\n\n' == *"from $from"$'\n'"$block"$'\n\n'* ]] || printf '## new %s, from %s\n%s\n' "$(date -u '+%Y-%m-%d %H:%M UTC')" "$from" "$block"
  }
  note=$(mktemp); save "background queue: from $from" added || { rm -f "$note"; exit 1; }
  must=$(cat "$note"); rm -f "$note"; echo "in the manager's background queue"
  case $id in watch|call|manager) ;; *) if [ "$must" = yes ]; then rings "$id"; else echo "(the manager was rung for an earlier one: don't ring)"; fi ;; esac ;;
take)
  bash "$here/../role.sh" beat >/dev/null 2>&1      # the manager's own context, for due.py
  timeout 45 bash "$here/watch.sh" >/dev/null 2>&1      # what is wrong comes along in this round
  now=$(date +%s)
  taken() { echo "last: $now"; body "$old" | sed 's/^## new /## taken /'; }
  save "manager: took the background queue" taken || exit 1
  if grep -q '^## ' <<<"$old"; then body "$old" | sed 's/^## \(new\|taken\) /## /'; else echo "nothing waits"; fi ;;
done)
  rest() { echo "last: $(last "$old")"; body "$old" | awk '/^## /{ skip = /^## taken / } !skip'; }
  save "manager: round done" rest && echo "done" ;;
wait) echo "There is no waiting and no timer any more (Boaz, 2026-12-31): who writes to you rings you. Start nothing."; exit 2 ;;
show) now_is; echo "${old:-empty}" ;;
*) sed -n '2,14p' "$0"; exit 2 ;;
esac
