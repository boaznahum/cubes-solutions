Saved 2026-12-28 14:53 UTC, commit 8524b822

**Memory for the next one** (saved 2026-12-28 14:55 UTC, restart by the SessionsWatcher)

- **In work: nothing.** Today, all live and on main: bandaged app 2.22 (#202, the outline flashes in Hebrew too) and the guide's purple arrows (#206). GitHub checks were good.
- **Last live test** (`qa.py --quick --done`): only #75 red in the parallel run; alone FIXED on the site and here. qa_last.json keeps that red part; the next run overwrites it.
- **The team is closed** (app, guide; video long ago). Open one only when it has work: create_session, model "opus", effort "medium".
- **The manager:** look in `role.sh list` (on 28 December 12:53 UTC a new one, session_01YRgLpZSAt3HYHuteYLrtvL). It was told about 2.22 and #206.
- **Boaz today** (through the manager): purple arrows in this guide yes; Hebrew flashing "Of course"; #204 Back at the top in "Choose a cube" "No".
- **Waits for Boaz:** live-check issues (#202, #206, #204, #203, #196, #188, #168, #158, #139 and older), #109 (colour sheet, real cube; pink outline in the video tools only when a 5x5 video is made again), #125 stays as it is; 2.21's English clips not listened to; no real-phone test.
- **To start again:** only `bash tools/role.sh listen` in the background.
- **How to test:** in a worktree of the commit, in apps/bandaged-5x5-step2: `export NODE_PATH=$(npm root -g) PLAIN=1`; `python3 ../../tools/bandaged-5x5/video/tap_page_photos.py DIR/drawn 12`, then `python3 test/qa.py --here --photos DIR` (~35 min, background). DIR/real is Boaz's private set in Drive; without it only the photo-set parts say WRONG. Timeouts in the parallel run: `node test/comments.cjs N` alone. After a push: `python3 test/qa.py --quick --done` (14 min), commit test/qa_last.json; 5 minutes later `bash tools/checks.sh`.
- "N unpushed commits" hook (also thousands: shallow clone): HEAD is main, push the role branch.
- Rules: HOW-TO-MAKE-A-GUIDE.md, "To save the weekly limit"; rows on "Cube sessions": `tools/manager/row.py work|wait|held "TEXT"` + db_write on artifact 53a95e21-9ee6-4007-9953-2ce5964ed9bf.
