Saved 2026-12-28 19:04 UTC, commit f886d4fb

# Memory of 2x2-qa (2026-12-28, 19:05 UTC; ALL sessions ended by the SessionsWatcher, Boaz's order; no restart until Boaz asks)

**Live:** 2x2 app 1.14, guide without the parity change.

**In work, not on main (#167, #197): Boaz's "why parity is easy".** Final words at 2e: "Parity needs no new sequence: do the three-corner cycle of 2d, then U2, then the same cycle again, and U' at the end. You use the same cycle next, when none of the three is in its place. And if you know our 3x3 guide, you know it already. So there is nothing new to memorize." One case, one picture (parity-1).
- App commit 477b9ccb (app 1.16 + guide 880ae399; branch claude/role-2x2-app): tests good, content approved by me. Guide must not go live without the app.
- **Next:** infra's #140 (54be90b4, shared drawing; I sent GREEN) must be on main first (not yet at 19:05). Then app merges main, next version number, short checks, QA looks that nothing else changed, app pushes. Labels, live look, checks.sh.
- **Video:** film part 3 recorded with these words (spoken form), branch claude/role-2x2-video (6ccf16f8 and later); hw has the order, holds the file back from Drive. Waits for Boaz's answer: does "also be used in next" mean the next step of the 2x2, or bigger cubes later? Bigger cubes: third sentence changes in guide, app and film.
- Boaz on the four films: good; only this was the point. Nothing to YouTube without Boaz's word.
- Later version: ready cubes "Parity: two swapped corners, side by side / across" -> "Parity" and "Parity, then three corners go round".

**Also waiting for Boaz:** six phone photos (#174); live-check issues. #181 ticked, blocked only for the films.

**How to test:** apps/2x2/test/qa.py (about 15 min, background); tools/2x2/qa/page_look.cjs for the guide page.
**Background:** only `bash tools/role.sh listen`. No scheduled tasks. Team: 2x2-app, 2x2-guide, 2x2-video (ids: role.sh list).
**To the manager** only by tools/manager/wake.sh add 2x2-qa.
