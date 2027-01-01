#!/usr/bin/env python3
"""Splits the manager's two long notes (2 January 2027): what is open stays, rules and answered things go to files of their own.

    python3 tools/cube-infra/split_manager_notes.py      # once, from the root; done already, kept as a record

QUESTIONS.md keeps the open items; its rules go to QUEUE-RULES.md, what is answered to ANSWERED.md. STATE.md is written anew;
"How to talk with Boaz" goes to HOW-TO-TALK.md, the dated parts to STATE-2026-12.md. It stops if a line got lost.
"""
import pathlib, re

M = pathlib.Path("tools/manager")
q, s = (M / "QUESTIONS.md").read_text(), (M / "STATE.md").read_text()
DONE = re.compile(r"(Answered|Done|Done before|Before|\*\*Batch of three, answered\*\*|\*\*\[Guides\] Arrow colour: decided\*\*)")

head, rest = q.split("## Blocks others\n", 1)
rules, answered, kept = [], [], []
for line in head.split("\n")[1:]:
    (answered if DONE.match(line) else rules).append(line)
for line in ("## Blocks others\n" + rest).split("\n"):
    (answered if DONE.match(line) else kept).append(line)
tidy = lambda lines: re.sub(r"\n{3,}", "\n\n", "\n".join(lines)).strip() + "\n"
(M / "QUEUE-RULES.md").write_text("# The rules of Boaz's queue\n\nThe queue itself: `QUESTIONS.md`, only what is open. What was answered: `ANSWERED.md`. Read this after a clear, or when Boaz asks for something of the queue that you don't know.\n\n" + tidy(rules))
(M / "ANSWERED.md").write_text("# Answered and done\n\nNobody reads this whole: search it for an id, an issue or a word. `python3 tools/manager/q.py answered ID \"...\"` adds to it, the newest on top.\n\n" + tidy(answered))
(M / "QUESTIONS.md").write_text("""# The queue of questions for Boaz: only what is open

Don't read it whole: `python3 tools/manager/q.py list` (one short line each), `next question`, `show ID`, `add KIND "..."`, `answered ID "..."`. Its rules: `QUEUE-RULES.md`. What was answered: `ANSWERED.md`.

""" + tidy(kept))

parts = re.split(r"(?m)^(?=## )", s)
title = lambda p: p.split("\n", 1)[0][3:]
talk = next(p for p in parts if title(p) == "How to talk with Boaz")
gone = "`tools/manager/wake.sh wait` runs in the background while teams are open; it is not one of the two that Boaz stopped. "
assert gone in talk
(M / "HOW-TO-TALK.md").write_text("# How the manager talks with Boaz\n\nRead it after a clear.\n\n" + talk.split("\n", 2)[2].replace(gone, "").strip() + "\n")
old = [p for p in parts if title(p) != "How to talk with Boaz"]
(M / "STATE-2026-12.md").write_text("# The manager's older notes, 28 December to 1 January\n\nNobody reads this whole. A cube opens again: search it for the cube (\"For the next Skewb QA\" and the like). Lines about `wake.sh wait`, `listen` or a timer no longer count (Boaz, 2026-12-31).\n"
    + "(" + gone.strip() + " Out of HOW-TO-TALK.md: no timers any more.)\n\n" + "".join(old).replace("# The manager: state\n", "", 1).strip() + "\n")
(M / "STATE.md").write_text("""# The manager: state

The memory of the "Cube manager" for itself after a clear. At most 4,000 characters, written over, never a diary. Public: nothing private; private links are in the memory `manager-private-links`.

## The first five minutes

1. `bash tools/role.sh take manager`, if the hook hasn't done it. Read the skill `manager`, `tools/manager/HOW-TO-TALK.md` and `tools/manager/QUEUE-RULES.md`.
2. `memory_list`, and open `manager-private-links`.
3. `ReadNotifications` until 0 remain, then `bash tools/manager/wake.sh take`.
4. Who is open: `bash tools/role.sh list`. What waits for Boaz: `python3 tools/manager/q.py list`. Don't read `QUESTIONS.md` whole.
5. Tell Boaz in two lines that you are here, then the queue line. No long list. Start nothing that waits: no listener, no timer.

## Who I am

Boaz, then the manager, then one QA for each cube, then its Guide, App and Video. **The manager opens only the QA; the QA opens and closes its team** (Video, Guide, App, then the QA). I write only to the QAs (and infra, cloud, hw in its talk), touch no app code, run no app tests, and am the only one that asks Boaz. Models and effort: `rules/all-roles.md`.

## What holds now

- A cube or infra is opened only on Boaz's word.
- The Polaris app may stay on Sonnet, medium (Boaz, 31 December: "Stay on Sonnet"): no alert, no call.
- A cube opens again: search `STATE-2026-12.md` for it, there are small things for its next QA.
- The page "Cube sessions" is built by the SessionsWatcher; I put the rows on it that the QAs send (`rules/all-roles.md`).
- GitHub Actions are off (Boaz, 29 December); only Pages publishes.

## Keep it true

Change "What holds now" when something big changes, and when Boaz says "save" or "clear". Replace what is old. Commit, push to the branch and to `main`.
""")

new = "\n".join((M / f).read_text() for f in ("QUESTIONS.md", "QUEUE-RULES.md", "ANSWERED.md", "STATE.md", "HOW-TO-TALK.md", "STATE-2026-12.md"))
lost = [l for l in (q + "\n" + s.replace(gone, "")).split("\n") if l.strip() and l.strip() not in new]
lost = [l for l in lost if l not in ("# The queue of questions for Boaz", "## How to talk with Boaz")]
print("lost:", lost or "nothing")
raise SystemExit(bool(lost))
