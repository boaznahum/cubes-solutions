Saved 2026-12-28 19:23 UTC, commit 2a42cb5e

**Memory for the next one** (2026-12-28, 19:25 UTC; Boaz typed "shutdown bandaged": the whole bandaged team was closed, no restart)

- **In work: nothing.** Guide, app and video archived and freed. Live: bandaged app 2.22 (#202), the guide's purple arrows (#206).
- **#140 (shared drawing, app 2.23):** I told infra "green" for 54be90b4 (private real photos not tested); not on main yet. Infra pushes it. After it is live: compare the site, `qa.py --quick --done`, checks.
- **Waits for Boaz:** the live-check issues (#206, #204, #202, #196, #188, #179, #168, #158, #139, #126 and older); #125 yes/no on the "second layer" line of the YouTube description (in tools/manager/QUESTIONS.md). #109 stays todo. No real-phone test.
- **How to test a commit:** `bash tools/bandaged-5x5/qa_commit.sh COMMIT OUT` (~45 min, background; not run yet). Without Boaz's private photo set only the photo parts say WRONG. #75, #80, #87, #102, #188 can time out in parallel: `node test/comments.cjs N`. After a push: `python3 test/qa.py --quick --done` in apps/bandaged-5x5-step2, commit test/qa_last.json; then `bash tools/checks.sh`.
- Manager: never send_message to it; `bash tools/manager/wake.sh add bandaged-qa < file`. Team rows on "Cube sessions": `tools/manager/row.py` + db_write on artifact 53a95e21-9ee6-4007-9953-2ce5964ed9bf.
