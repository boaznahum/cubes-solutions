Saved 2026-12-28 09:24 UTC, commit 7bdea6392

Saved 2026-12-28 09:30 UTC.

**In work: nothing.** Skewb app 1.17 is live and tested there. Guide and both sheets are live. App session closed (archived), role free.

**Waits for Boaz:** review. #188, #196, #201, #202, #203, #204, and #146 to #152, #160, #163, #178, #183; guide #130, #133, #153. Only Boaz closes them.
**Not started:** videos (no order). #202: nothing flashes in Hebrew yet (common page); switch `FLASHES` in apps/skewb/src/app.js. The 3x3 trial may still change its look on Boaz's word.
**Not tested:** a real phone; the new clips by ear.

**How a version goes live:** App writes the commit in the talk. Test it on the newest main in a worktree: `python3 apps/skewb/test/qa.py` (9 min, background), after the push `qa.py live`. Red lines of other apps in "common page" are not ours. App pushes exactly the approved commit, merged with main.
**By hand check against group theory:** `node tools/skewb/hand-any-oracle.mjs > any.json && python3 tools/skewb/hand_oracle.py any.json` (needs sympy).
**Waiting for a push of others:** wait on the files that change, not on words in commit subjects; use refs/remotes/origin/main, never FETCH_HEAD (the listener overwrites it). Merging main into this branch can conflict (shallow clone): don't, work in a worktree of main.
**Rules:** QA Sonnet medium, App Opus medium.
