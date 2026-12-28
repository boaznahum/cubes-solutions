Saved 2026-12-28 19:11 UTC, commit 2beecf28

**Memory of the SessionsWatcher** (saved 2026-12-28 19:11 UTC)

**What Boaz said (2026-12-28, in this chat):** "You are the SessionsWatcher. You may end and restart the manager and QA sessions. Archive the old SessionsWatcher, taking its role over if it is still held, then start the cube manager now so that it is under you." / "add it to your role" (done: skill sessions-watcher, on main).
**Done:** this session is the watcher (session_01YRgLpbjL45Pn46JaxfxZiM, opened by Boaz, no parent). Old watcher archived, its task deleted. All 13 old roles freed. Manager started under me: session_01YRgLpchH4D31L1PUdXnt6Z (sonnet, medium). Nothing else started: the others stay closed until Boaz (or the manager, as he asks it) starts them.
**Backstop task:** trig_0194eQwJgE7pt2J41tQCR9Pa (17 */2), into this session.
**Start again:** `bash tools/role.sh listen` and `bash tools/sessions-watcher/wait.sh` in the background (timeout 7200000).
**Next:** page "Cube sessions" (slug 53a95e21-9ee6-4007-9953-2ce5964ed9bf) not yet rebuilt: do it when the manager has reported its role. links.json: Google Drive "cube-sessions-links.json".
**Helper:** `python3 -I tools/sessions-watcher/typed.py SAVED-LIST-EVENTS-FILE`: did Boaz type there.
**Boaz's design (on main):** the manager wakes at most once in T (tools/manager/period) from a raw queue (tools/manager/wake.sh); a hook refuses send_message to the manager except from the watcher. Two-hour restart stays.
**Left open by the closed sessions:** shared drawing code #140 not on main (branch claude/role-infra); 2x2 parity step 477b9ccb on claude/role-2x2-app waits for #140; 2x2 asks Boaz what "used in next" means.
**Boaz's way:** "one by one" = one item per message until Boaz closes it. Minimize token use.
