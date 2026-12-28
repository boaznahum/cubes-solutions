Saved 2026-12-28 12:49 UTC, commit f268060f

**Memory for the next one** (saved 2026-12-28 12:50 UTC, restart by the SessionsWatcher)

- **In work: nothing.** Bandaged app 2.21 is live and tested (#202, #203, #204, #188, #196). All on main, tests too. No work came between 10:40 and 12:50.
- **The team is closed** (app, guide, video; memory kept). Open one only when it has work: create_session, model "opus", effort "medium".
- **The manager is a new session:** session_01YRgLpbrF2cmjNzCe6BWLvL (look in `role.sh list` in case it changed again).
- **#162, #180, #201:** looked at, nothing more needed in the bandaged app; live-check.
- **Waits for Boaz:** live-check issues (#139, #158, #168, #188, #196, #202, #203, #204 and older), #109 (colour sheet, real cube), #125 later; nobody has listened to 2.21's 42 English clips; no real-phone test. No question of mine is open with him.
- **To start again:** only `bash tools/role.sh listen` in the background (it ends after 110 quiet minutes: run it again).
- **How to test:** `export NODE_PATH=$(npm root -g) PLAIN=1` in the app folder; in a worktree of the commit `python3 test/qa.py --here --photos DIR` (~28 min, background). DIR/drawn: `python3 tools/bandaged-5x5/video/tap_page_photos.py DIR/drawn 12`; DIR/real is Boaz's private set in Drive, without it only the photo-set parts may say WRONG for that. After a push: `python3 test/qa.py --quick --done` (11 min), commit test/qa_last.json; 5 minutes later `bash tools/checks.sh`. One issue: `node test/comments.cjs [live] N`; a timed-out one: run it alone.
- Rules: HOW-TO-MAKE-A-GUIDE.md, "To save the weekly limit"; rows on "Cube sessions": `tools/manager/row.py wait|work|held "TEXT"` + db_write on artifact slug 53a95e21-9ee6-4007-9953-2ce5964ed9bf; don't ask for /clear, the watcher restarts.
