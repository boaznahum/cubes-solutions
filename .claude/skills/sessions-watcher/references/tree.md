# The tree

## Start the tree, or a sub-tree (Boaz, 2026-12-28: "the same, graphic")

`python3 tools/sessions-watcher/tree.py up CUBE` (or `all`), then send the manager Boaz's words. One session named ("start the 3x3 app"): only it and its QA, `tree.py up 3x3 app` (Boaz, 2026-12-31). **The whole tree stands in every message of yours to Boaz** until all are "role ready": the script draws it, in a code block, and `tree.py wait` in the background (timeout 7200000) ends only when it changes. States: `not opened` · `starting` · `role ready` (it has taken its role) · `REFUSED: what`. Only `role ready` comes by itself; the others by message: `tree.py note ROLE TEXT`.

## Shut down the tree, or a sub-tree (Boaz, 2026-12-28)

When Boaz says it, here: "shut down all the tree", "shut down the 3x3". A sub-tree: the node named and all under it. **The word goes down, the "ready" comes up, then each closes its own children, lowest first.**

1. **Down.** You tell the manager which sub-tree (also when the manager stays: it passes the word on and closes the QA). The manager tells each QA in it, each QA its Guide, App and Video. The message is the one of the skill `manager`, part B, step 2, with the sub-tree, your session id, and: "First run: git merge origin/main (after a fetch), then bash tools/role.sh got". No message to you for it. A sub-tree of one worker: its QA tells it and closes it.
   **A shut-down order interrupts** (Boaz, 2026-12-28: "yes, make shutdown orders interrupt"): everybody who passes it on uses `send_message` with `priority: "now"`, and the message says: "Stop what you are doing now, also a running test or a wait for one; note how far it got; begin nothing." A node still busy 3 minutes after it: send it the same again, `priority: "now"`.
2. **Up.** Each worker saves all (`role.sh down`) and tells its QA "ready". The QA waits for all of its own, then gets ready itself and tells the manager with `bash tools/manager/wake.sh add ID --now < message.md` (also a NOT READY or a refusal), so the manager acts at once; with the manager in the sub-tree, the manager waits for all its QAs and infra, then gets ready and tells you.
3. **Close.** Each QA archives and frees its workers. Then the manager archives and frees that QA. Last, if the manager is in the sub-tree, you archive and free it. You stay.

**Not ready, no answer, or an archive refused:** that node and those above it stay open; nobody works round it; say who and why.

**Every message of yours to Boaz during it shows the whole tree** (Boaz, 2026-12-28: "any update you need to show me a tree"), also a short one about one news.

**The tree, drawn here in Boaz's chat,** by the script, never by hand (Boaz, 2026-12-28: "use less token"): `python3 tools/sessions-watcher/tree.py down CUBE` (or `all`) before step 1; then `tree.py wait` in the background (timeout 7200000), which ends only when the tree has changed. Ended: copy its tree into a code block, one line of yours at most, and wait again until all are archived. `NOT READY: why` or `REFUSED: what` from a message: `tree.py note ROLE TEXT`.
