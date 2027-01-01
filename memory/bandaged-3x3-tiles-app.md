Saved 2027-01-01 13:08 UTC, commit 85a0f2d28

# Bandaged 3x3 app: memory, 1 January 2027, afternoon
QA: talk red-blue-458 (I am `app`); its session is in `role.sh list`; ring it with `inbox: message red-blue-458:app:N`. Work: lines 1-10 of "The plan of 1 January 2027" in tools/bandaged-3x3-tiles/PLAN.md, in order (qa:57). Line 13 (voice) only after them. Not before Boaz's word: #271 #274 #275 #276 #279.
**0.11 waits for the QA (app:24): exactly commit dc94e253b.** Lines 1 (#280) and 2 (#263). Live is 0.10.
qa.py on 0.11: all ok but "issue by issue" (issues without a test: #271 #272 #274 #275 #276 #279 the QA's line 11; #281 #282 come with lines 9, 10) and "common page" (#278 of the 3x3 app is missing there): not from my change.
**In work: line 3 (#266, #272), commit 4a3e8027a, on my branch, not for main yet.** Written: signs() in src/guide.js, drawn in draw.js, settings in app.js, test/signs.mjs ok. Rule: only corners in colour, steps 2 and 3: cross not home, tick came home on this page, lock finished; none while a row is played; one sentence explains them where steps 2 and 3 begin. TO DO: look at it on the screen (tools/bandaged-3x3-tiles/app_screens.cjs, CLICK at:ready=wgo-ubl&step=3), both languages, 320 px; the switch off, also after a reload (the "Done when"); add signs.mjs to qa.py and 266/272 to comments.cjs; version 0.12 + notes; cells in CAPABILITIES.md.
**Then line 4 (#257):** src/moves.js like apps/2x2/src/moves.js, for apps/shared/moves.js list(); letters U F R B L x y; test apps/shared/test/moves_page.cjs calls test/site.cjs as own.open('', false), s.page('', {viewport}), own.ready(p, 5): ours has other arguments, adapt. Arrows: way() in src/arrows.js, x and y are in it.
**Line 5 (#267):** apps/shared/tutorial.js; the model is app.js of beginner-3x3 (hold, play, leave). We have our own section #tutorial in index.html.
**How a version goes to main:** after the QA's "approved" a worktree from origin/main, only the app's folder from the approved commit, its tools, and our cells in CAPABILITIES.md, one commit, `git push origin HEAD:main`. Auto mode refuses: ask Boaz here, no way round it. Then test/live.cjs, comments.cjs live NUMBERS.
**To test:** python3 apps/bandaged-3x3-tiles/test/qa.py, about 7 minutes, in the background, nothing heavy beside it, and don't edit the app meanwhile (a git worktree helps).
**Also only on my branch, not approved:** tools/bandaged-3x3-tiles/app_column.py and tools/page_text.py, if they aren't on main.
**Not tested:** a real phone; Boaz's own cube under a lamp (#248).
