Saved 2026-12-28 10:22 UTC, commit ba1f139c

**Memory for the next one** (saved 2026-12-28)

- **Live and tested on the site:** bandaged app 2.21 (#202, #203, #204, #188, #196). All my work and the tests are on main.
- **The team is closed** (app archived, its memory kept; guide and video closed). Open one only when it has work: create_session with model "opus", effort "medium".
- **Left:** #162, #180, #201 wait for the infra session's shared code; when it is on main the app takes it (manager: don't build it yourself). Waits for Boaz: live-check issues (#139, #158, #168, #188, #196, #202, #203, #204), #109 (colour sheet, real cube), #125 later; nobody has listened to 2.21's 42 English clips; no real-phone test.
- **How to test:** `export NODE_PATH=$(npm root -g) PLAIN=1` in the app folder; in a worktree of the commit `python3 test/qa.py --here --photos DIR` (~28 min, background). DIR/drawn: `python3 tools/bandaged-5x5/video/tap_page_photos.py DIR/drawn 12`; DIR/real is Boaz's private set in Drive, without it only the two photo-set parts and no others may say WRONG for that. After a push: `python3 test/qa.py --quick --done` (11 min), commit test/qa_last.json; 5 minutes later `bash tools/checks.sh`. One issue: `node test/comments.cjs [live] N`; a timed-out one: run it alone.
- New rules: HOW-TO-MAKE-A-GUIDE.md, "To save the weekly limit" (rows on "Cube sessions": tools/manager/row.py; cleared every two hours).
