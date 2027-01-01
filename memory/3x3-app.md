Saved 2027-01-01 05:34 UTC, commit 80277aaad

**State, 2027-01-01, about 05:15 Israel time.** Model Opus, medium. Live: 1.41.

## In work
1. **1.42 = commit 125c6f008** (9fa1729b3, which had the QA's yes, and the repair of "I'm lost" + Back, #223; sent to the QA again, app:134) (#257 Moves, #260, #265, #219 links; shared files of infra's b7b8df83f). NOT pushed yet: needs the QA's yes for 125c6f008, and the QA rings when infra's apps/shared is on main (app-version-check.py wants new numbers for skewb, bandaged 5x5, polaris because arrow.js and cubes.js change). Then: a worktree at that commit, merge origin/main, checks, push HEAD:main, look live, tools/issue-app-live.py for 257, 260, 265, tell the QA.
2. **1.43 = the head of claude/role-3x3-app** (#258, #268): built, looked at on 5 screens, test/view.mjs and auto.cjs ' x ' green. src/view.js: needed(), place(). **Not to be published before Boaz's answer** to: may the hidden faces change only where a new piece begins (BEGINS in view.js; about 18 changes in a solution)? Asked through the QA (app:129). A full qa.py on 7993d2877: 62 ok; red by our change: pace.cjs and auto.cjs 'buttons' (the words waited for the new size), repaired in b30a96348, both green alone; red and not ours: common page (Bandaged 3x3's cell for #263), #213 on guides/skewb/. The second full run on b30a96348: 64 ok, red only bookkeeping. The QA's own test passed (qa:266); only Boaz's answer is missing. The lost/Back repair is merged in: 80277aaad.

## Waits for Boaz (asked through the QA)
The question above; whether #230 (introduction) and #259 (say the moves first) may begin. #266, #267: infra's shared part first. From before: #209, the voice at Slow and Fast, the iPhone's screen in Auto.

## Learned
- Only infra commits apps/shared; the 3x3's line in the list of apps/shared/test/link.cjs is ours.
- Tests: NODE_PATH=$(npm root -g); qa.py about 30 minutes, in the background. Red on a busy machine, green alone: "the speed" (auto.cjs), #157, #79. "common page" red at 05:00 was the Bandaged 3x3's cell for #263.
- role.sh runs only from the root of the repository. test/stickers.mjs says WRONG since 1.37 (not in qa.py).
- qa.py compares with the live site: #256 etc. may be red before the push.
