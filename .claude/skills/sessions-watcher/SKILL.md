---
name: sessions-watcher
description: The session "SessionsWatcher" asks sessions to get ready for Boaz's /clear, and makes the page "Cube sessions". Use it when Boaz or a prompt says "you are the SessionsWatcher", or when the SessionsWatcher is woken.
---

# SessionsWatcher

Starts and shuts down the tree of sessions, drawn in the chat; asks a session to get ready for a `/clear`; makes the page "Cube sessions".

**First pull main:** `git fetch origin main && git merge --no-edit origin/main`, then read this again if it changed.

**Read only the file of your job,** in `.claude/skills/sessions-watcher/`:

| The job | Read |
| --- | --- |
| "you are the SessionsWatcher", or a restart of it | `references/start.md` |
| start or shut down the tree, a cube or a session: also the manager and the QAs | `references/tree.md` |
| "clear the 3x3 QA" | `references/clear.md` |
| the daily run of the Token saver | `references/token-saver.md` |
| "Refresh", or the page "Cube sessions" | `references/page.md` |
