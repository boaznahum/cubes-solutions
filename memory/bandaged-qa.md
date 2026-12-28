Saved 2026-12-28 19:03 UTC, commit b8f78a41

**Memory for the next one** (saved 2026-12-28 19:05 UTC; Boaz ordered through the SessionsWatcher that ALL sessions end, no restart now)

- **In work: nothing.** No team session is open. Live: bandaged app 2.22 (#202), the guide's purple arrows (#206).
- **#140 (shared drawing, bandaged app 2.23):** tested 54be90b4 (branch claude/role-infra), I told infra "green" (private real photos not tested). Infra pushes it when all five apps' QAs are green; I hold nothing else. After it is live: compare the site, `qa.py --quick --done`, checks. The manager asked app teams not to push to apps/ until then.
- **Waits for Boaz:** live-check issues (#206, #204, #202, #196, #188, #168, #158, #139 and older), #109, #125 stays; 2.21's English clips not listened to; no real-phone test.
- **Background:** only `bash tools/role.sh listen`. No scheduled tasks of mine.
- **How to test a commit:** `bash tools/bandaged-5x5/qa_commit.sh COMMIT OUT` (~45 min, background; this generalized script itself was not run yet). Without Boaz's private photo set (OUT/photos/real, from Drive) only the photo-set parts say WRONG. #75, #80, #87, #102, #188 can time out in the parallel run: `node test/comments.cjs N` alone. After a push: `python3 test/qa.py --quick --done` in apps/bandaged-5x5-step2, commit test/qa_last.json; 5 minutes later `bash tools/checks.sh`.
- Manager: never send_message to it; `bash tools/manager/wake.sh add bandaged-qa < file`. Rows on "Cube sessions": `tools/manager/row.py` + db_write on artifact 53a95e21-9ee6-4007-9953-2ce5964ed9bf.
