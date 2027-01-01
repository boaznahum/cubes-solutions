Saved 2027-01-01 12:09 UTC, commit 6a776d893

**State, 2027-01-01, about 14:10 Israel time.** Live: 1.48 (click #274, icons #275, Back in the ready cubes #256). In the app nothing is in work. 'Play with the cube' (Q-6de8): Boaz: "After" the app is finished.

## In discussion with Boaz: the yellow cross, step 4a (Q-5e90: build it?)
He: "The same move is used twice on the L and on the -", "The bug is the presentation not in the result ... true only if you look in the yellow but actually it works on more pieces", "three pieces are involved", "in all cubes and steps we also have the highlighted pieces"; a small side picture for the simple result.
- F R U R' U' F' always: front edge -> right, turned over; right -> back, not turned; back -> front, turned over; left stays. Today rolls() in src/guide.js shows only where yellow appears or goes: two pictures for one move. And no pink: pages_without_pink.mjs: every row of 4a has none, all other steps have (only the last U' of step 6 not).
- The sample (tools/beginner-3x3/cross_arrows_look.cjs), sent to him: UF, UR, UB in pink; for each an arrow from the square of its yellow to where it ends (kind "go"); a small "After" cube in the free corner. My advice: first pink and After, then the arrows.
- His yes: an issue from the manager (--boaz), then rolls(), arrows.js, the small picture, dot + L + line, both ways, Advanced's F U R U' R' F' the other way round; 1.49, QA. The guide page: the guide session, through the QA.

## Waits for Boaz
His look at the live issues; the click on a real iPhone, also on silent. To judge: in Step 6 after a U' the top edges keep the lock though their sides don't match. #209, the voice at Slow and Fast, the iPhone's screen in Auto.

## Learned
- Only the manager writes to the issues: text in its queue. Only infra commits apps/shared (our line in apps/shared/test/link.cjs is ours).
- Home computer: tests have lower priority than video and voice; full test there only when free (order to hw, white-white-324, ~/bench-3x3 in WSL2).
- Tests: NODE_PATH=$(npm root -g); qa.py about 30 minutes, in the background, don't edit these files meanwhile. Red on a busy machine, green alone: "the speed", #157, #79, "13 lights". A new issue needs its line in ELSEWHERE of comments.cjs.
- A test that taps Next quickly jumps over the turns: use >>, or wait.
- English clips too are made here: voice_clips.py wants three columns with tabs (file, sentence, spoken), only the missing ones.
- role.sh runs only from the root of the repository.
