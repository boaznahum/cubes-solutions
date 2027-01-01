Saved 2027-01-01 07:49 UTC, commit b18ac1b0c

**State, 2027-01-01, about 09:30 Israel time.** Model Opus, medium. **Live: 1.42** (aead9a52d: #257, #260, #265, #223, links #219). Issues' lines and 3x3-live are set; Boaz looks.

## In work
1. **1.43 = head of claude/role-3x3-app** (#258, #268; src/view.js needed(), place()). New since the QA's yes (80277aaad): 8a6d69e6d, the smooth zoom (draw.js film(), PACE.zoom 700 ms), asked by Boaz through qa:276. The QA must say yes again. Full qa.py was started on it at 09:27.
2. Boaz tries it in the private artifact https://claude.ai/artifact/KrfdYQBzVNE3nqiDfgZATZ (slug 98b3bf49-025f-499e-99aa-8f810b992ff8), made with apps/beginner-3x3/build/preview.py OUTDIR, then publish_files. Boaz asked "Let me see the app on private".
3. Zoom: 61 / 34 / 21 pictures a second at 1, 4, 6 times slower (before: 6 / 5 / 4), on a computer without a graphics chip. tools/beginner-3x3/zoom_sample.cjs films and measures.
**Boaz's yes for the site: "Publish" (Q-38ce, 1 January, typed in my chat); the zoom: "Beautiful".** The manager has it (and opens an issue for the zoom on other cubes), the QA too (app:140). The QA's yes for 8a6d69e6d is here (qa:282). Missing only: the end of qa.py (rest of it: scratch t/qa143b). The push is ready: main and the role branch merged in the worktree scratchpad/pub, all checks of the guide's list exit 0. Then: push HEAD:main, look live, tools/issue-app-live.py for 258 and 268, the cells in CAPABILITIES.md, tell the QA and Boaz in my chat.
Ids: #230/#259 = Q-d4b8; #266/#267 = Q-e0dc.

## Next, after 1.43 is on main (qa:281; Boaz to the manager, Q-d4b8: "Begin both")
Boaz in my chat (1 January): "Ok finish all": 1.43 live, then #230+#267, #259, #266+#272. Worktree for it: scratchpad/w (branch w230, pushed to claude/role-3x3-app only when 1.43 is on main).
#230: one link "Tutorial" on the first screen, Back at the top. Boaz in my chat: "Yes, build the tutorial page with these lessons": Introduction (can be skipped), Read the moves, Steps 1 to 6 (goal and a ready cube), The cube looks broken (Step 6); the 2nd and the last also by a button during a step (#267). Plan in #230. Model: apps/bandaged-3x3-tiles/src/lesson.js. I asked infra who builds the shared page; no answer: I do, in the 3x3. #259: arrows that say what the moves will do before they turn, then all moves on one page. Both as in Polaris.
Then #266: Boaz chose version B, "Build smaller as you suggested": signs on the last layer only, radius .13 of a piece (sample: tools/beginner-3x3/signs_sample.cjs). With #272: a settings icon from infra, a switch for the signs, on by default. Infra builds the shared part first (app's message to infra, 1 January).

## Waits for Boaz (asked through the QA)
#267 (help lessons): Boaz said yes, infra builds the frame, with the one of #230; I asked infra whether that frame comes from them before I begin #230. Lessons I suggested: Read the moves; The cube looks broken (Step 6). From before: #209, the voice at Slow and Fast, the iPhone's screen in Auto.

## Learned
- Only infra commits apps/shared; the 3x3's line in the list of apps/shared/test/link.cjs is ours.
- Tests: NODE_PATH=$(npm root -g); qa.py about 30 minutes, in the background. fast.cjs alone takes over 2 minutes. Red on a busy machine, green alone: "the speed" (auto.cjs), #157, #79.
- The checks before a push: the end of HOW-TO-MAKE-A-GUIDE.md. The site has the new version about a minute after the push.
- After an app is live, app-page-check.py wants its cells in CAPABILITIES.md to say yes.
- role.sh runs only from the root of the repository. test/stickers.mjs says WRONG since 1.37 (not in qa.py).
