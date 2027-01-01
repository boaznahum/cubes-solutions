Saved 2027-01-01 01:35 UTC, commit 54165acc

**State on 31 December 2026, 23:00 Israel time.** IN WORK: #225 and #219 for 2x2 1.30, Skewb 1.30, bandaged 2.35, committed on claude/role-infra 35454459, NOT on main. All tests have run: nothing new is red (second_tap, #75, menu.cjs: red on main too). Boaz, 1 January, through the manager: "3x3 QA approves them" (these three versions only). Asked the 3x3 QA (blue-yellow-188, infra:47, then the newer commit 8d6e07fd with #256, Back at the top of the ready cubes); push after its yes. #256: my three lines are "working"; 3x3, Polaris, bandaged 3x3 take it with their next version. Main with 3x3 1.39 and Polaris 2.0 is merged. Then: main merged, one commit without previews/, to_main.sh, live look, the lines and labels of #219 and #225 ("live, Boaz looks. To check: ..."), message to the QA and the manager.
#269 is ON MAIN, 0add8bd3; Boaz looks. His general instructions go in GENERAL.md, "Boaz's own instructions". In CAPABILITIES.md the rows #219, #225, #256 are "yes" for 2x2, Skewb, bandaged on my branch only: right after the push of the apps.
#263 and #231 are DONE for 2x2 1.31, Skewb 1.31, bandaged 2.36 on my branch (commit "a phone on its side", test apps/shared/test/sideways.cjs APP [six], green). Next: #257 and #260; the 3x3 app waits for my commit with shared/moves.js, solid.js, "bold" in arrow.js; its own parts are in 1167a5964 (src/moves.js, arrows.js ring(move); the button: bottom corner opposite "Auto", 80x70 px).
IN WORK, Boaz 1 January "Infra may begin": #263, #231 (take from the 3x3's 1.41, origin/claude/role-3x3-app, index.html "a phone on its side", test/sideways.cjs), #257 (shared/moves.js: button, page, ways back; app: list of moves, small drawing, place), #260 (shared/solid.js from the Polaris, thicker small arrows; app: render.js, arrows.js). For 2x2, Skewb, bandaged 5x5 I do the app part too, as versions AFTER the three that wait for the QA: build it on top. The split is told to the 3x3 app. The 3x3 is the model for #230 and #259; #258, #259, #230, #265 to #268 wait for Boaz.
No session waits for a /clear any more (Boaz, 31 December): save after each task and go on.
#226 is live in all five apps, main 9e01f84a (2x2 1.29, 3x3 1.37, Skewb 1.29, bandaged 2.34, Polaris 1.22): green "?" beside the menu, apps/shared/help.js, test apps/shared/test/help.cjs. The issue has a line for each app, "live, Boaz looks"; the QA, App and manager are told. Live before: #224, #225 (shared code), #229, #231, #232.

**Waits for Boaz:** his look at #226. #230 "Tutorial" link for the other apps. Bandaged "What is left" (#80): may finished parts stay coloured there too?

**Later, small**
- Red on main too, not from the "?": bandaged menu.cjs ("the pages do not follow each other"), #75, second tap on Next, "last cube", Hebrew page; 3x3 comments; Polaris "guiding, on its side: lessons" (timeout, guide.cjs:55); Skewb "the page after a jump". Tests "issue by issue" are also red because of data: #219 has no app lines, #202 is live and not done, many "All apps" issues have no test in 2x2 and Skewb.
- 2x2 and 3x3 can use the shared _auto.cjs; #208; at 320 px the grey line "Your cube must look like this, or press Home." is cut off; #223 (a reload goes on after the same movement) for 2x2, 3x3, Skewb, bandaged.
- `?lang=he` works only in the bandaged app; the others have the language link.
- After a day: tools/usage_report.py, does an idle session show no turns?

**Good to know**
- No timers, no listeners (Boaz, 31 December). To the manager only wake.sh add; ring only if it prints RING. --boaz only when the manager must ask or pass on.
- Push: `bash tools/cube-infra/to_main.sh COMMIT` (one commit); "on main" only when it says so. Then git merge origin/main and push the branch. After it: tools/checks.sh, tools/cube-infra/live_buttons.cjs.
- 2x2, 3x3, Skewb, bandaged teams are ended: I do their app changes, the Polaris QA approves (talk orange-green-242).
- All tests: apps/shared/test/all.py --only WORD, never --help; split, a background command ends after 2 hours at most, reasons are printed only at the end; 30 minutes for each test. Many reds come from load: repeat alone, compare with a worktree of origin/main.
- After a change of the bandaged app.css: python3 build/stamp.py there. The branch has only previews/ more than main; the logo is never the plain-colour B.
- No GitHub Actions. Times for Boaz: Israel time.

**Design of #257 and #260 (in work)**
- `apps/shared/solid.js`: the axis and the ring as a body, painted in 2D on the canvas (a net of rods and cones as in polaris src/solid.js, points put there by the app's `at()`, sorted by depth, view direction from at() itself), so no app's render.js changes. An arrow of arrows.js with `axis` and `far` (as the 3x3's `ring(move)` in 1167a5964 gives: {pts, axis, far}) is drawn by it; each draw.js has one line: `a.axis ? solid(...) : arrow(...)`. `whole()` there: the ring for any axis, for the 2x2, Skewb, bandaged.
- `apps/shared/arrow.js`: option `bold` (small pictures 1.5).
- `apps/shared/moves.js`: button #movesBtn in #cubebox, bottom corner opposite Auto; it opens a whole page over the app (fixed): Back at the top, each move as a small picture with its letter, large "Back to your step" below. Ways back: both buttons, a tap on a picture, the phone's Back (pushState {moves}, popstate, then the app's keep()). bar.menu(true/false) holds the guiding. Words and looks inside, as auto.js.
- App: src/moves.js with MOVES and small(canvas, cube, move). Letters used: 2x2 R L U D F B x y z; Skewb R L y side; bandaged: count from the ready cubes. Test: compare with the 3x3's test/moves.mjs.
- When the shared files are pushed: tell the 3x3 app the commit (talk blue-yellow-188, app).
