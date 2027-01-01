Saved 2027-01-01 07:29 UTC, commit 90bc11706

**State, 2027-01-01, about 09:30 Israel time.** Model Opus, medium. **Live: 1.42** (aead9a52d: #257, #260, #265, #223, links #219). Issues' lines and 3x3-live are set; Boaz looks.

## In work
1. **1.43 = head of claude/role-3x3-app** (#258, #268; src/view.js needed(), place()). New since the QA's yes (80277aaad): 8a6d69e6d, the smooth zoom (draw.js film(), PACE.zoom 700 ms), asked by Boaz through qa:276. The QA must say yes again. Full qa.py was started on it at 09:27.
2. Boaz tries it in the private artifact https://claude.ai/artifact/KrfdYQBzVNE3nqiDfgZATZ (slug 98b3bf49-025f-499e-99aa-8f810b992ff8), made with apps/beginner-3x3/build/preview.py OUTDIR, then publish_files. Boaz asked "Let me see the app on private".
3. Zoom: 61 / 34 / 21 pictures a second at 1, 4, 6 times slower (before: 6 / 5 / 4), on a computer without a graphics chip. tools/beginner-3x3/zoom_sample.cjs films and measures.
The zoom question to Boaz has the id Q-db49; #230/#259 = Q-d4b8; #266/#267 = Q-e0dc. No words of Boaz on the hidden faces are in any chat (qa:279, app:139). One question covers all: Q-38ce, may 1.43 go on the site as in the private page? His answer here: ANSWERED Q-38ce with tools/manager/wake.sh add 3x3-app, and tell the QA.
**Not to be on the site before Boaz's answer:** the zoom, and may the hidden faces change only where a new piece begins (BEGINS in view.js; about 18 changes in a solution)? After his yes and the QA's: a worktree, merge main, checks, push HEAD:main, look live, tools/issue-app-live.py for 258 and 268, the cells in CAPABILITIES.md, tell the QA.

## Waits for Boaz (asked through the QA)
Whether #230 (introduction) and #259 (say the moves first) may begin. #266, #267: infra's shared part first. From before: #209, the voice at Slow and Fast, the iPhone's screen in Auto.

## Learned
- Only infra commits apps/shared; the 3x3's line in the list of apps/shared/test/link.cjs is ours.
- Tests: NODE_PATH=$(npm root -g); qa.py about 30 minutes, in the background. fast.cjs alone takes over 2 minutes. Red on a busy machine, green alone: "the speed" (auto.cjs), #157, #79.
- The checks before a push: the end of HOW-TO-MAKE-A-GUIDE.md. The site has the new version about a minute after the push.
- After an app is live, app-page-check.py wants its cells in CAPABILITIES.md to say yes.
- role.sh runs only from the root of the repository. test/stickers.mjs says WRONG since 1.37 (not in qa.py).
