#!/usr/bin/env python3
"""The one-time edit that left only two kinds of messages ringing the manager (Boaz, 2026-12-31): urgent and typed by Boaz.
Already applied (bc221f133), so a second run stops at its first check. Run from the root: python3 tools/manager/two_kinds_ring.py
"""
import re
def sub(p, old, new, count=1):
    s = open(p).read(); assert s.count(old) == count, (p, old, s.count(old)); open(p,'w').write(s.replace(old, new))
W='tools/manager/wake.sh'
s=open(W).read()
a=s.index('# An ordinary message rings only'); b=s.index('here=$(cd')
s=s[:a]+"# Only two kinds ring (Boaz, 2026-12-31): urgent (--now) and words he typed (--boaz). All else waits for the manager's next wake.\n# Untaken or unfinished items stay: a manager that was restarted in the middle gets them again.\n"+s[b:]
a=s.index('waits() {'); b=s.index('rings() {')
s=s[:a]+s[b:]
a=s.index('  added() {'); b=s.index('    echo "last: $(last "$old")"; [ -z "$(body "$old")" ]', a)
s=s[:a]+'  added() {\n'+s[b:]
a=s.index('  note=$(mktemp); save'); b=s.index('\ntake)', a)
s=s[:a]+'''  save "background queue: from $from" added || exit 1
  echo "in the manager's background queue"
  if [ -n "$ring" ]; then rings "$id"; else echo "(not urgent: the manager reads it at its next wake, don't ring)"; fi ;;'''+s[b:]
open(W,'w').write(s)
sub(W,'then ring, if it prints RING','no ring')
T='tools/manager/wake_test.sh'
s=open(T).read()
a=s.index('has "the first message rings"'); b=s.index("has \"Boaz's words always ring\"")
s=s[:a]+'''out=$(echo "the menu is done" | wake app add 3x3-app); hasnt "an ordinary message doesn't ring" "RING manager NOW" "$out"; has "and says so" "don't ring" "$out"
echo "the page too" | wake app add 3x3-app > /dev/null
'''+s[b:]
a=s.index('has "in the middle of a round'); b=s.index('wake manager done > /dev/null; has "it survives')
s=s[:a]+'echo "one more" | wake app add 3x3-app > /dev/null\n'+s[b:]
a=s.index('has "and doesn\'t keep the next one'); b=s.index('out=$(wake manager wait)')
s=s[:a]+s[b:]
open(T,'w').write(s)
R='rules/all-roles.md'
sub(R,'then ring it** (Boaz, 2026-12-31: "Yes, just no timers")','ring only if urgent or Boaz typed it** (Boaz, 2026-12-31: "Yes, just no timers"; "You wake only on imidatly and from Boaz")')
sub(R,'- **It prints "RING manager NOW ...": do that at once,** with exactly that line. It prints "don\'t ring": the manager was rung for an earlier message and reads yours with it.',
      '- **Only two kinds ring** (Boaz, 2026-12-31): `--now` and `--boaz`, below. For these it prints "RING manager NOW ...": do that at once, with exactly that line. All else waits in the queue until the manager\'s next wake: don\'t ring.')
sub('tools/role.sh','add "$id" --now && echo "Saved and told the manager.','add "$id" && echo "Saved; the manager reads it at its next wake.')
sub('tools/role.sh','add $1 < message.md and ring it if this prints RING.','add $1 < message.md (ring only if it prints RING: urgent, or typed by Boaz).')
sub('.claude/skills/manager/SKILL.md','who writes in it rings you with one line, "inbox: background queue, from ROLE". One ring for many messages.','only an urgent message (`--now`) and words Boaz typed (`--boaz`) ring you, with one line, "inbox: background queue, from ROLE" (Boaz, 2026-12-31). All else waits for your next wake.')
