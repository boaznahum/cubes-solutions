Saved 2027-01-01 13:11 UTC, commit 79c7e3cd8

# Bandaged 3x3 app: memory, 1 January 2027, afternoon
QA: talk red-blue-458 (I am `app`); its session is in `role.sh list`; ring it with `inbox: message red-blue-458:app:N`. Work: lines 1-10 of "The plan of 1 January 2027" in tools/bandaged-3x3-tiles/PLAN.md, in order (qa:57). Line 13 (voice) only after them. Not before Boaz's word: #271 #274 #275 #276 #279.
**0.11 waits for the QA (app:24): exactly commit dc94e253b.** Lines 1 (#280) and 2 (#263). Live is 0.10.
qa.py on 0.11: all ok but "issue by issue" (issues without a test: #271 #272 #274 #275 #276 #279 the QA's line 11; #281 #282 come with lines 9, 10) and "common page" (#278 of the 3x3 app is missing there): not from my change.
**Line 3 is done as 0.12, commit 79c7e3cd8 (#266, #272), on top of 0.11.** qa.py runs on it; the same two parts are WRONG for the reasons above, anything else is new. All right: tell the QA (commit; to look at: a lock on the floating bottom face, the sign's size .25 of a piece because this cube is drawn small).
**Then line 4 (#257):** src/moves.js like apps/2x2/src/moves.js, for apps/shared/moves.js list(); letters U F R B L x y; test apps/shared/test/moves_page.cjs calls test/site.cjs as own.open('', false), s.page('', {viewport}), own.ready(p, 5): ours has other arguments, adapt. Arrows: way() in src/arrows.js, x and y are in it.
**Line 5 (#267):** apps/shared/tutorial.js; the model is app.js of beginner-3x3 (hold, play, leave). We have our own section #tutorial in index.html.
**How a version goes to main:** after the QA's "approved" a worktree from origin/main, only the app's folder from the approved commit, its tools, and our cells in CAPABILITIES.md, one commit, `git push origin HEAD:main`. Auto mode refuses: ask Boaz here, no way round it. Then test/live.cjs, comments.cjs live NUMBERS.
**To test:** python3 apps/bandaged-3x3-tiles/test/qa.py, about 7 minutes, in the background, nothing heavy beside it, and don't edit the app meanwhile (a git worktree helps).
**Also only on my branch, not approved:** tools/bandaged-3x3-tiles/app_column.py and tools/page_text.py, if they aren't on main.
**Not tested:** a real phone; Boaz's own cube under a lamp (#248).
