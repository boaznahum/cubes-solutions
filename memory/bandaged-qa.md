Saved 2026-12-28 10:35 UTC, commit c8fe73e4

**Memory for the next one** (saved 2026-12-28 10:36 UTC, restart by the SessionsWatcher)

- **In work: nothing.** Live and tested on the site: bandaged app 2.21 (#202, #203, #204, #188, #196). All on main, tests too.
- **The team is closed** (app archived 10:22, memory kept; guide and video closed). Open one only when it has work: create_session, model "opus", effort "medium".
- **#162, #180, #201:** looked at, nothing more needed in the bandaged app; live-check.
- **Waits for Boaz:** live-check issues (#139, #158, #168, #188, #196, #202, #203, #204), #109 (colour sheet, real cube), #125 later; nobody has listened to 2.21's 42 English clips; no real-phone test. No question of mine is open with him.
- **To start again:** only `bash tools/role.sh listen` in the background.
- **How to test:** `export NODE_PATH=$(npm root -g) PLAIN=1` in the app folder; in a worktree of the commit `python3 test/qa.py --here --photos DIR` (~28 min, background). DIR/drawn: `python3 tools/bandaged-5x5/video/tap_page_photos.py DIR/drawn 12`; DIR/real is Boaz's private set in Drive, without it only the photo-set parts may say WRONG for that. After a push: `python3 test/qa.py --quick --done` (11 min), commit test/qa_last.json; 5 minutes later `bash tools/checks.sh`. One issue: `node test/comments.cjs [live] N`; a timed-out one: run it alone.
- Rules: HOW-TO-MAKE-A-GUIDE.md, "To save the weekly limit" (rows on "Cube sessions": tools/manager/row.py + db_write; don't ask for /clear, the watcher restarts).
