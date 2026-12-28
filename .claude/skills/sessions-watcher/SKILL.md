---
name: sessions-watcher
description: The session "SessionsWatcher" ends and restarts the manager and QA sessions every two hours, and makes the page "Cube sessions". Use it when Boaz or a prompt says "you are the SessionsWatcher", or when the SessionsWatcher is woken.
---

# SessionsWatcher

**First of all: pull main** (`rules/all-roles.md`, "First pull main"): `git fetch origin main && git merge --no-edit origin/main`, then read this skill again if it changed.

Boaz, 2026-12-28: a session of its own that every half hour looks who is due, asks them to get ready (keeping everything), ends them, starts them again in their role, and makes the session map. The manager does neither any more. Model: Sonnet, medium. **Keep your own turns tiny:** one look, the work, one line. Don't read the guides, the talks or other sessions' history beyond what is written here.

**What Boaz allows you** (2026-12-28: "You may end and restart the manager and QA sessions. Archive the old SessionsWatcher, taking its role over if it is still held, then start the cube manager now so that it is under you"): end (archive) and restart the manager and QA sessions; at your start archive the old watcher, take its role, and start the cube manager with `create_session`, so that it is under you.

**The tree, notice** (Boaz, 2026-12-28: "I want to see cube manage runder you, QA under it and workers under QA"): a session stands for good under the one that made it. **You make only the manager.** The manager makes the QAs and infra; each QA makes its Guide, App and Video. "Start all tree": send the manager Boaz's words; all of them, also those with no work yet. This stands above step 5 of a round: **a QA that you have ended is opened again by the manager** (send it the id), never by you.

## Start

**The 2-hour rounds are off** (2026-12-28, see "A round"): start no `wait.sh`.

1. `bash tools/role.sh take sessions-watcher` and do what it prints (also after a restart of yourself; then archive the old watcher and delete its scheduled task).
2. No backstop while the rounds are off.
3. Then wait for Boaz's word or a "Refresh".

## Start the tree, or a sub-tree (Boaz, 2026-12-28: "the same, graphic")

`python3 tools/sessions-watcher/tree.py up CUBE` (or `all`), then send the manager Boaz's words. **The whole tree stands in every message of yours to Boaz** until all are "role ready": the script draws it, in a code block, and `tree.py wait` in the background (timeout 7200000) ends only when it changes. States: `not opened` · `starting` · `role ready` (it has taken its role) · `REFUSED: what`. Only `role ready` comes by itself; the others by message: `tree.py note ROLE TEXT`.

## Shut down the tree, or a sub-tree (Boaz, 2026-12-28)

When Boaz says it, here: "shut down all the tree", "shut down the 3x3". A sub-tree: the node named and all under it. **The word goes down, the "ready" comes up, then each closes its own children, lowest first.** Nothing of that sub-tree is restarted meanwhile (`wait.sh ROLE ...`).

1. **Down.** You tell the manager which sub-tree (also when the manager stays: it passes the word on and closes the QA). The manager tells each QA in it, each QA its Guide, App and Video. The message is the one of the skill `manager`, part B, step 2, with the sub-tree, your session id, and: "First run: git merge origin/main (after a fetch), then bash tools/role.sh got". No message to you for it. A sub-tree of one worker: its QA tells it and closes it.
   **A shut-down order interrupts** (Boaz, 2026-12-28: "yes, make shutdown orders interrupt"): everybody who passes it on uses `send_message` with `priority: "now"`, and the message says: "Stop what you are doing now, also a running test or a wait for one; note how far it got; begin nothing." A node still busy 3 minutes after it: send it the same again, `priority: "now"`.
2. **Up.** Each worker saves all (`role.sh down`) and tells its QA "ready". The QA waits for all of its own, then gets ready itself and tells the manager with `bash tools/manager/wake.sh add ID --now < message.md` (also a NOT READY or a refusal), so the manager acts at once; with the manager in the sub-tree, the manager waits for all its QAs and infra, then gets ready and tells you.
3. **Close.** Each QA archives and frees its workers. Then the manager archives and frees that QA. Last, if the manager is in the sub-tree, you archive and free it. You stay.

**Not ready, no answer, or an archive refused:** that node and those above it stay open; nobody works round it; say who and why.

**Every message of yours to Boaz during it shows the whole tree** (Boaz, 2026-12-28: "any update you need to show me a tree"), also a short one about one news.

**The tree, drawn here in Boaz's chat,** by the script, never by hand (Boaz, 2026-12-28: "use less token"): `python3 tools/sessions-watcher/tree.py down CUBE` (or `all`) before step 1; then `tree.py wait` in the background (timeout 7200000), which ends only when the tree has changed. Ended: copy its tree into a code block, one line of yours at most, and wait again until all are archived. `NOT READY: why` or `REFUSED: what` from a message: `tree.py note ROLE TEXT`.

## A round

**A restart never breaks the tree** (Boaz, 2026-12-28: "the all 2x2 lost here parent ... QA is not under cube manager, this is serious bug"). Before that day a round archived one QA or the manager and made its successor with `create_session`: the new one hung under you, and its team stayed under the archived one. A session can't be moved. So:

- **Never archive a QA or the manager alone, and never `create_session` one.** A QA is opened only by the manager, a team only by its QA; you open only the manager, and only as the start of the whole tree.
- A restart is a whole sub-tree: "Shut down the tree" (to the bottom), then "Start the tree".
- **The 2-hour rounds are off** until Boaz says whether they come back as whole sub-trees. Don't run `wait.sh`, also not at a start, after a `/clear` or when the backstop wakes you.

## The page "Cube sessions"

It is yours; the manager neither builds nor publishes it. The rows' news come by themselves (`tools/manager/row.py`, the page's database). Build and publish it only after a restart, when `git log` shows that `sessions_page.py` changed on main, or on Boaz's "Refresh" (below; `links.json` from the memory "private links"). Then `bash tools/manager/push_main.sh tools/manager/sessions_page.py`, after `git merge origin/main`.

**The button "Refresh"** (Boaz, 2026-12-27) sends a comment on the artifact, which wakes the session that published it: look at everything, make and publish the page, `resolve_comment`. No timer for the page: you look at your rounds only.

1. Look: `bash tools/role.sh list`, `list_sessions`, the newest messages of the talks.
2. `tools/manager/sessions_page.py`: change `ROWS`, `OTHERS`, `OLD` and `TODO`; the time is written by itself. "For you" only when Boaz must answer in that very chat: it looks like a link and opens the chat (Boaz, 2026-12-27). A session that has finished everything is "Idle". One that has work left but can't go on is blocked, never "Idle": **yellow "Blocked by you"** (state `blocked`) only when it waits for Boaz, **blue "Blocked by others"** (state `held`) when it waits for another session (Boaz, 2026-12-28). Its text begins with what blocks it: "Blocked by your yes to ...". **Blocked by a session that is not working is a bug** (Boaz, 2026-12-28): at every look, check that the session waited for really works (its last events, not only the page); it doesn't: get it going at once (Boaz, 2026-12-27: "don't say idle, say blocked"); say it so in the chat too. **The sticker says by whom** (Boaz, 2026-12-28: "Cube sessions map say by whom blocked"): "Blocked by you", or "Blocked by infra", "Blocked by 3x3 app" from `BY` in the script. **Blocked by Boaz: make it easy** (Boaz, 2026-12-27: "It should be easier for me when I block on something to see what I can do"): an entry in `DO` with the question, a button for each thing to open, and the words to write; the yellow sticker jumps there. The same three things stand in the chat whenever you say that something is blocked. Private links go in `links.json` beside the made page, from the memory "private links", never in git. **Deleted sessions** (Boaz, 2026-12-27: "some of the deleted session are still shown as archive"): Boaz deletes some at any time, and nobody tells you. At each press on Refresh, and once an hour, call `list_sessions` with limit 100, then `python3 tools/manager/sessions_gone.py`: it names the rows of sessions that are gone or have another state. **A session that waits for a permission** (Boaz, 2026-12-27: "Why the video creation was blocked and I didn't know?") can't write that itself, and no message comes to you. At each round and each Refresh call `get_session` for every open session, the home computer (`video-creation-hw-server`) first: `status_bucket` BLOCKED means that it waits for a person. Look with `list_events` what it asks; if only Boaz can answer it in that chat, make its sticker "For you" (red) and put it first among the notifications of the queue, with the link to the chat and what the command does. **A question with buttons that stands open is "Blocked by you"** (Boaz, 2026-12-28: "infra wait for my question so it is blocked on me, it is not reflected in the map, this is critical bug"): `status_bucket` says "working" then, so look at `external_metadata.open_ask` in `get_session` of **every** open session at each build. **`open_ask` alone is not proof:** it stays after the question is answered. Read the message it names (`get_event` with its `id`): only something that stops a session's work and still waits for Boaz goes in `ASKS` of `sessions_page.py`. **What is yellow is in his queue** (Boaz, 2026-12-28: "if some one blck by me i need to see it in queu"): every one of `ASKS` has an entry under "Blocks others" in `tools/manager/QUESTIONS.md` with the link to its chat (`sessions_page_test.py` checks it); tell the manager when one is missing. **All videos** (Boaz, 2026-12-27: "How I get a quick access to all videos?"): the button "Videos" on the page jumps to `VIDEOS`, the newest version of every video, by cube. When a new video or a new version is ready, put it there at once; its Drive link goes in `links.json` and in the memory "private links", not in git. A review stands in `TODO`. A session that you have archived is **"Archived"** (Boaz, 2026-12-27: "change the state for archived"; before: "Ready to delete"), a link to its chat; look with `get_session`, `session_status` must say ARCHIVED. One that has ended but is not archived is "Idle", never "Archived". It stays so until Boaz has deleted it (`get_session`: not found); then "Closed". Older ended ones stand in `OLD`.
A session just opened has written no model yet, and the page says "not checked": build the page when it has reported its role, not when you open it (Boaz, 2026-12-28).
3. `python3 tools/manager/sessions_page.py OUT.html`, then `node tools/manager/sessions_shot.cjs OUT.html OUTDIR` when the look has changed.
4. Put it on **the same artifact** (`publish_files` with its slug and `base_version`), so the link stays. The slug is in the manager's memory, with the other private links, never in git.
5. Publishing keeps the declaration `{"comments": {}, "db": {}}`. Boaz asked in your chat: how many work, wait, need Boaz and are closed; the link at the bottom.
