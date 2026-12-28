Saved 2026-12-28 17:11 UTC, commit f092c9df

**Memory for the next one** (saved 2026-12-28 17:13 UTC, restart by the SessionsWatcher)

- **In work: nothing.** No team session is open; nothing waits from the talk. Live: bandaged app 2.22 (#202), the guide's purple arrows (#206). GitHub checks were good at 14:55 (the last Pages run was still running then).
- **Last live test** (`qa.py --quick --done`, before this session): only #75 red in the parallel run; alone FIXED on the site. qa_last.json keeps that red part; the next run overwrites it.
- **The team is closed.** Open one only when it has work: create_session, model "opus", effort "medium".
- **The manager:** never send_message to it. `bash tools/manager/wake.sh add bandaged-qa < message.md` (rules/all-roles.md). I wrote nothing there yet.
- **Waits for Boaz:** live-check issues (#202, #206, #204, #203, #196, #188, #168, #158, #139 and older), #109 (colour sheet, real cube; pink outline in the video tools only when a 5x5 video is made again), #125 stays; 2.21's English clips not listened to; no real-phone test.
- **To start again:** only `bash tools/role.sh listen` in the background (it ends after 110 quiet minutes: run it again).
- **How to test:** in a worktree of the commit, in apps/bandaged-5x5-step2: `export NODE_PATH=$(npm root -g) PLAIN=1`; `python3 ../../tools/bandaged-5x5/video/tap_page_photos.py DIR/drawn 12`, then `python3 test/qa.py --here --photos DIR` (~35 min, background). DIR/real is Boaz's private set in Drive; without it only the photo-set parts say WRONG. Timeouts in the parallel run: `node test/comments.cjs N` alone. After a push: `python3 test/qa.py --quick --done` (14 min), commit test/qa_last.json; 5 minutes later `bash tools/checks.sh`.
- "N unpushed commits" hook: main was pulled into the role branch; push the role branch.
- Rows on "Cube sessions": `python3 tools/manager/row.py work|wait|held "TEXT"` + db_write on artifact 53a95e21-9ee6-4007-9953-2ce5964ed9bf.
