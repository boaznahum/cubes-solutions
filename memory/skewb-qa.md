Saved 2026-12-28 17:58 UTC, commit a68e7516

Saved 2026-12-28 about 17:55 UTC, for the SessionsWatcher's restart.

**First job (not begun):** infra asked at 17:58 UTC (session_01YRgLpchxF7NCEkxpKV3vPN): test commit 54be90b4 (branch claude/role-infra), Skewb app 1.19, #140: drawing now shared (apps/shared arrow.js, gl.js, drawing.js); nothing may change in look or work. Test the branch, not the site: outlines, arrows, turns, picture after background. The purple guide arrows there are not part of it. Answer infra "green" or what is wrong; infra pushes when all five QAs are green.
**Waits for Boaz:** review of the live-check issues. Only Boaz closes issues.
**Not started:** videos (no order). **Not tested:** a real phone; new clips by ear. This session ran no tests.
"page after a jump" (advanced) failed once under load in qa.py, passes alone.
**Common page red:** other apps' cells only (last known: 2x2 #166, 3x3 #202).
**Manager:** never send_message; `bash tools/manager/wake.sh add skewb-qa < message.md`. Page "Cube sessions": own team's rows with tools/manager/row.py and db_write.
**Test a version:** worktree of the commit + newest main, `python3 apps/skewb/test/qa.py` in the background; after the push `qa.py live` (the app does it).
**Start again:** `bash tools/role.sh listen` in the background (ends with code 1 after 110 quiet minutes: start it again). No pages, Drive files or private files.
