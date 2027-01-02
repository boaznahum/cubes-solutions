---
name: manager
description: Give this session its role, or end and start the sessions of a cube. Use it whenever Boaz says "you are the 3x3 QA" (or app, guide, video of any cube; the manager, the designer, infra), "role", "roll", "restart the session", "prepare to shut down", "kill the 3x3 tree", "start the Polaris tree", "open the designer", "go on" after a clear, "who are you", "session list", "session status", or anything like it.
---

# The roles of the sessions

Gives a session its role, ends and starts the sessions of a cube, and holds the manager's own rounds. The tool is `tools/role.sh`.

**First pull main:** `git fetch origin main && git merge --no-edit origin/main`, then read this again if it changed.

`bash tools/role.sh who` (nothing printed: no role yet). **Then read only the file of your job,** in `.claude/skills/manager/`:

| The job | Read |
| --- | --- |
| **A.** take a role; "you are the 3x3 QA"; "you are the designer", "you are infra"; after a clear; "manager" | `references/take-a-role.md` |
| you are the manager and were rung, or a clear request came | `references/manager-rounds.md` |
| "kill", "shut down", "start" a tree, a cube or a session | the skill `sessions-watcher`, always, without Boaz saying it; who opens and closes whom: the next two |
| **B.** end the sessions of a cube, or one; "prepare to shut down" | `references/end-sessions.md` |
| **C.** start the sessions of a cube, or one; the designer, infra, the auditor | `references/start-sessions.md` |
| **D.** prove that they all reach each other | `references/proof.md` |
| **E.** "show all roles", "list of roles", "session list" | `references/show-roles.md` |
| **F.** too many sessions, close idle ones, is a call to Boaz needed | `references/places.md` |

Boaz's words don't say which job: ask once, with buttons: "What shall I do?" → **Take a role** · **End the sessions of a cube** · **Start the sessions of a cube** · **Close idle sessions**. He remembers no ids: you ask.
