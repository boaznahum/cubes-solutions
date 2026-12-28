Saved 2026-12-28 17:10 UTC, commit b3ee6fbf

**Restarted by the SessionsWatcher, 2026-12-28 about 17:11 UTC. Nothing in work, nothing sent to a team, no team session open** (3x3-app, guide, video are free).

**Done this session.** The note of 3x3 app 1.23 took two lines at 320 px (menu.cjs red on main; infra's find): 1.24 is live, "The named outline flashes"; "the menu" is now in the app's test/qa.py. GitHub's 3x3 check still has no browser test (not offered to Boaz or changed). App session closed and archived.

**Waits for Boaz:** his look at the live-check issues (review part 3 and on; #202, #204, #110, #184, #185); #134 photos (don't ask or remind); #156 (needs his yes); English videos for YouTube (#110). Hebrew videos postponed. Videos still draw pink arrows (PINK in tools/beginner-3x3/video/make.py): purple the next time one is made; no remake without his yes.

**New rule:** never send_message to the manager; `bash tools/manager/wake.sh add 3x3-qa < message.md` (rules/all-roles.md).

**For the next test.** GitHub check steps of the 3x3 (.github/workflows/beginner-3x3-app.yml), run ALL, hebrew.mjs too; a new release note: apps/shared/test/menu.cjs beginner-3x3. flash_look.cjs needs FOLDER (build/preview.py OUT) and OUTDIR; delete them after. fast.cjs: Beginner page 17-29 about 9 s against a limit of 8.9 s on live too: not a regression.

**Page "Cube sessions":** my team's rows: tools/manager/row.py STATE "TEXT" [--session ID], then db_write on artifact 53a95e21-9ee6-4007-9953-2ce5964ed9bf.

**Background to start again:** bash tools/role.sh listen (timeout 7200000; it ends after 110 quiet minutes, start again).
