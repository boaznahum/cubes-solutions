Saved 2027-01-01 13:19 UTC, commit 57b2e7770

# Bandaged 3x3 app: memory, 1 January 2027, 15:40 Israel time
QA: talk red-blue-458 (I am `app`); its session is in `role.sh list`; ring it: `inbox: message red-blue-458:app:N`.
**Goal of Boaz (in the QA's chat, on main at the top of tools/bandaged-3x3-tiles/PLAN.md): the app is finished today, all open issues,** in the order of that table. Small versions; the QA tests, I push after "approved".
**Waiting for the QA:** 0.11 = dc94e253b (#280 #263); 0.12 = 79c7e3cd8 (#266 #272); 0.13 = 57b2e7770 (#257). Live is 0.10. 0.13 holds all three.
qa.py on 0.11 and 0.12: all ok but "issue by issue" (issues without a test, the QA's line 11 and #281 #282) and "common page" (#278 of the 3x3 app). Anything else is new. On 0.13 it runs; not reported to the QA yet if this line is still here.
**Asked (app:25):** does Boaz's "all issues today" mean #279 (free play) too, before the 3x3? Its issue says "after the 3x3, when he says so". Not begun before the answer.
**Next, in order:** #267 lessons in the middle of a step: apps/shared/tutorial.js, model: app.js of beginner-3x3 (hold, play, leave, help); our section #tutorial is in index.html, its buttons go beside the cube above "Moves" (#beside, bottom 50px). Then #231 (Back in "I'm lost", on the corners page, and from "Is this your cube?" with nothing kept; tests sideways.cjs, _back.cjs). Then #260 #265 #259, #258 #268, #271; #275 #274 #276; #230 #281 #282; #279; #251 (voice, words frozen).
**How a version goes to main:** after the QA's "approved" a worktree from origin/main, only the app's folder from the approved commit, its tools, the shared files I changed and our cells in CAPABILITIES.md, one commit, `git push origin HEAD:main`. Auto mode refuses: ask Boaz here, no way round it. Then test/live.cjs, comments.cjs live NUMBERS.
**Shared file changed by me:** apps/shared/test/moves_page.cjs waits 1 second after Pause (the turn under way ends first). Infra's file: tell the QA.
**To test:** python3 apps/bandaged-3x3-tiles/test/qa.py, about 7 minutes, in the background, nothing heavy beside it; don't edit the app meanwhile, work in a git worktree. Pictures: tools/bandaged-3x3-tiles/app_screens.cjs, outline_shots.cjs.
**Also only on my branch, not approved:** tools/bandaged-3x3-tiles/app_column.py and tools/page_text.py, if they aren't on main.
**Not tested:** a real phone; Boaz's own cube under a lamp (#248).
