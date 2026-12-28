Saved 2026-12-28 19:43 UTC, commit e5d14ccf

Saved 2026-12-28 about 19:45 UTC. The Skewb tree (QA, guide, app, video) was shut down on Boaz's word "kill bandaged and Skewb trees", passed on by the manager. No restart.

**In work:** nothing. Nothing tested in this session. Skewb app 1.18 is live, nothing off main.
**Waits:** #140 (infra's shared drawing, 54be90b4 on claude/role-infra, Skewb 1.19 there, tested GREEN by me before) is not on main: it waits for the Polaris check. Until it is live no push to apps/; then tell the Skewb app and have it test again.
**Waits for Boaz:** review of the live-check issues (guide #205 #153 #133 #130; app #146-#152 #160 #163 #178 #183 and the Skewb lines of #188 #196 #202 #204). Only Boaz closes.
**Videos:** none, no order, no issue yet.
**Not tested:** a real phone; new clips by ear. "page after a jump" (advanced) fails under load in qa.py, passes alone.
**Test a version:** worktree of the commit + newest main, `python3 apps/skewb/test/qa.py` in the background; after the push `qa.py live` (the app does it).
**Start again:** `bash tools/role.sh listen` in the background. No pages, Drive files or scheduled tasks of mine.
