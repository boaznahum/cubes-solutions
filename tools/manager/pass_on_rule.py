#!/usr/bin/env python3
"""The one-time edit of when a session passes Boaz's words to the manager (Boaz, 2026-12-31). The rule stands in rules/all-roles.md.
Already applied, so a second run stops at its first check. Run from the root: python3 tools/manager/pass_on_rule.py
"""
p = "rules/all-roles.md"
s = open(p).read()
a = s.index("- **Boaz typed it in your chat: tell the manager at once, yourself**")
b = s.index("  - What: his words exactly", a)
s = s[:a] + """- **Boaz typed it in your chat: the manager hears it only when it must** (Boaz, 2026-12-31: "only when my decision is needed or you need to pass something to other and is usually done by qa"). `bash tools/manager/wake.sh add YOUR-ROLE --boaz < message.md`, always a ring.
  - Only when: a decision of Boaz is needed that the manager has to ask him, or the manager has to pass something on to another cube or session. Also when Boaz says "tell the manager".
  - Passing on is usually the QA's job: Guide, App and Video tell their QA in the inbox, not the manager. A session that has a talk with the one concerned writes to it there.
  - All else stays where he typed it: a "good", "publish it", a comment on your own work.
""" + s[b:]
open(p, "w").write(s)
p = "rules/worker.md"
s = open(p).read()
old = "One exception: Boaz typed something to you that concerns the manager: `wake.sh add YOUR-ROLE --boaz` (`rules/all-roles.md`)."
assert old in s
s = s.replace(old, "What Boaz typed to you that concerns others goes to your QA; to the manager only as `rules/all-roles.md` says (\"the manager hears it only when it must\").")
open(p, "w").write(s)
