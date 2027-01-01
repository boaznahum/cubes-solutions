Saved 2027-01-01 02:34 UTC, commit 2819efa97

**State, 2027-01-01, 04:45 Israel time: shut down on Boaz's order (through the QA).** Model Opus, medium.

## Live
- **1.41** (a9f63fe3c, yes qa:254): #256, #231, #263. 1.40: #223. Lines and 3x3-live are set; Boaz looks.

## In work, all on claude/role-3x3-app, NOT on main
1. **1.42 = commit fa5adccb3: built, NOT approved, not to be pushed to main.** #257 (button "Moves"), #260 (axis and ring for a whole turn), #265 (arrows in Step 2 and for the next corner). With only infra's shared files of 847ed6d98. My full qa.py: 62 ok; red only "the speed" (busy machine; alone green) and #256 on the live 1.40. The QA's own test of it was stopped. Waits for the QA's yes; then publish exactly that commit: a worktree at it, merge origin/main, tools/app-version-check.py and the checks, push HEAD:main, look live, tools/issue-app-live.py for 257, 260, 265, tell the QA.
2. **Commit 4f4f51314, for 1.43: #258, #268, half done and NOT tested.** src/view.js: needed(steps) = the hidden faces for each page, place() = the largest cube that leaves the buttons free; draw.js: faces, look() = the soft change; app.js, index.html (#cube fills #cubebox), render.js (floating, outlines with faces). Only moves.mjs ran. My look at the pages (390, 320, 740 wide) was cut off after 3 pictures, not looked at. To do: look at them in both languages; the tests that know the old size of #cube (auto, browser, fast, last, lines_cut, pace_look, picture_lost, reload, which, and the shared _auto, cubes, menu); a test that the faces never change inside a piece; version, notes, qa.py.

## What Boaz said, and waits for him
- #258/#268, 1 January, on my four pictures (build/near.cjs OUT.png): "3 and 4 (but 4 is case if 3), but we need to decide it can't jump any time what is the boundaries, in step in move ?" = only the hidden faces that matter, none when none does. I suggested: a change only when a new piece begins, softly, never during the moves (about 18 changes in a solution; once per step gives almost nothing). **He hasn't answered yet.** The boundary is one line, BEGINS in src/view.js.
- His /goal in my chat: "finish app all issues fixed".
- #230 (introduction) and #259 (say the moves first): large, need his go-ahead. #266, #267: infra's shared part first. #261, #262: the 3x3 has them.
- From before: #209, the voice at Slow and Fast, the iPhone's screen in Auto.

## Learned
- Tests: NODE_PATH=$(npm root -g); test/qa.py takes about 30 minutes, in the background. Red on a busy machine, green alone: "the speed" (auto.cjs), #157, #79.
- "working" on an All apps issue: tools/issue-app-live.py takes it off only when no other app works on it.
- role.sh runs only from the root of the repository. screen('photos') clears the address.
- test/stickers.mjs says WRONG since 1.37 (not in qa.py). Made-up set 2 in "bright" light gives a wrong cube since 1.37.
- "Seem to show the same face" is said only by the 2x2 and Bandaged 3x3 apps (app:113).
- The guide's links (#219) are the Guide session's part. The weak wait in apps/shared/test/_auto.cjs line 66 is infra's.
