#!/bin/bash
# The manager's background queue. No timer (Boaz, 2026-12-31: "Yes, just no timers"): whoever writes in it rings the manager, when this script says so.
# It is manager/raw.md on the inbox branch: one writer at a time, because a push that lost the race is made again from the new file.
#
#     bash tools/manager/wake.sh add YOUR-ROLE < message.md   # every session, in place of a long send_message; no ring
#     bash tools/manager/wake.sh add YOUR-ROLE --now < message.md   # urgent (a shut-down's steps): always a ring
#     bash tools/manager/wake.sh add YOUR-ROLE --boaz < message.md  # Boaz said "send to the manager" in your chat, his words in quotes: a ring
#     bash tools/manager/wake.sh take      # the manager, first at every wake, also when Boaz writes: one look of watch.sh, then all that waits
#     bash tools/manager/wake.sh done      # the manager, after the round: removes what it took
#     bash tools/manager/wake.sh show      # the background queue as it is
#
# Only two kinds ring (Boaz, 2026-12-31): urgent (--now) and words he sends to the manager (--boaz; Boaz, 2027-01-01: "I need to explicitly say send to the manager"). All else waits for the manager's next wake.
# Untaken or unfinished items stay: a manager that was restarted in the middle gets them again.
here=$(cd "$(dirname "$0")" && pwd)
cd "$(git rev-parse --show-toplevel)" || exit 1
. "$here/../talk.sh"
file=manager/raw.md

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
  from=$(shown "$(norm "$2")"); [[ $from =~ ^[a-z0-9:-]+$ ]] || { echo "bash tools/manager/wake.sh add YOUR-ROLE < message.md"; exit 2; }
  id=$from ring=""
  case $3 in "") ;; --now) from="$from, now" ring=1 ;; --boaz) from="$from, Boaz, now" ring=1 ;; *) echo "unknown: $3 (--now or --boaz)" >&2; exit 2 ;; esac
  block=$(sed 's/^/    /'); [ -n "${block// /}" ] || { echo "no message"; exit 1; }
  if [ "$3" = --boaz ] && ! grep -qiE '["“][^"”]*(manager|מנהל)[^"”]*["”]' <<<"$block"; then      # his own words must name the manager
    from="$id, Boaz" ring=""; echo "NO RING: in his words, in quotes, Boaz didn't say to send it to the manager. It waits in the queue. Is it urgent, tell him: say \"send to the manager\"."
  fi
  added() {
    echo "last: $(last "$old")"; [ -z "$(body "$old")" ] || printf '%s\n\n' "$(body "$old")"
    [[ "$old"$'\n\n' == *"from $from"$'\n'"$block"$'\n\n'* ]] || printf '## new %s, from %s\n%s\n' "$(date -u '+%Y-%m-%d %H:%M UTC')" "$from" "$block"
  }
  save "background queue: from $from" added || exit 1
  echo "in the manager's background queue"
  if [ -n "$ring" ]; then rings "$id"; else echo "(not urgent: the manager reads it at its next wake, don't ring)"; fi ;;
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
listen)     # the manager only, in the background (timeout 7200000), again after each end: since 2027-01-02 no cloud session can ring it (it may reach the computers, so it takes messages only from a trusted device).
  # Ends when something urgent waits (--now, --boaz), or after nearly 2 hours. No tokens meanwhile (Boaz, 2027-01-02: "use the git inbox")
  while [ $SECONDS -lt "${LISTEN_SECONDS:-7000}" ]; do git fetch -q origin "+refs/heads/claude/step2-video-inbox:refs/remotes/origin/claude/step2-video-inbox" 2>/dev/null
    git show origin/claude/step2-video-inbox:manager/raw.md 2>/dev/null | grep -qE '^## new .*, now$' && { echo "urgent: bash tools/manager/wake.sh take"; exit 0; }; sleep "${LISTEN_STEP:-30}"; done; echo "nothing urgent: listen again"; exit 0 ;;
wait) echo "There is no waiting and no timer any more (Boaz, 2026-12-31): who writes to you rings you. Start nothing."; exit 2 ;;
show) now_is; echo "${old:-empty}" ;;
*) sed -n '2,14p' "$0"; exit 2 ;;
esac
