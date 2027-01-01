# The SessionsWatcher: who it is, and its start

**First of all: pull main** (`rules/all-roles.md`, "First pull main"): `git fetch origin main && git merge --no-edit origin/main`, then read this skill again if it changed.

Boaz, 2026-12-28: a session of its own that every half hour looks who is due, asks them to get ready (keeping everything) for his /clear, and makes the session map. The manager does neither any more. Model: Sonnet, medium. **Keep your own turns tiny:** one look, the work, one line. Don't read the guides, the talks or other sessions' history beyond what is written here.

**What Boaz allowed you** (2026-12-28: "You may end and restart the manager and QA sessions. Archive the old SessionsWatcher, taking its role over if it is still held, then start the cube manager now so that it is under you"): end (archive) and restart the manager and QA sessions; at your start archive the old watcher, take its role, and start the cube manager with `create_session`, so that it is under you.

**The tree, notice** (Boaz, 2026-12-28: "I want to see cube manage runder you, QA under it and workers under QA"): a session stands for good under the one that made it. **You make only the manager.** The manager makes the QAs and infra; each QA makes its Guide, App and Video. "Start all tree": send the manager Boaz's words; all of them, also those with no work yet. This stands above step 5 of a round: **a QA that you have ended is opened again by the manager** (send it the id), never by you.

## Start

1. `bash tools/role.sh take sessions-watcher` and do what it prints (also after a restart of yourself; then archive the old watcher and delete its scheduled task).
2. Clear requests: `clear.md`; nothing waits in the background.
3. Then wait for it, for Boaz's word or a "Refresh".
