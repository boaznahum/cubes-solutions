Saved 2027-01-01 12:24 UTC, commit bdf078e3d

**State, 2027-01-01, about 14:20 Israel time.** Live: 1.48 (click #274, icons #275, Back in the ready cubes #256). 'Play with the cube' (Q-6de8): Boaz: "After" the app is finished.

## In work: 1.49, the yellow cross 4a (Boaz: "Yes, build it like the picture", Q-5e90)
Built: guide.js ways(), arrows.js `go`, app.js after() + #after, view.js: 4a shows only the back face; pictures with tools/beginner-3x3/cross_arrows_look.cjs. Commit 7479516b0 on my branch, with QA (with the sign for "turns over", Q-7c31: "Yes, add the sign"; issue #277). qa.py runs in the background -> scratchpad qa149.txt.
Then: QA's yes -> push that commit to main -> look live -> tell Boaz with the links (c07 4a.1 L, c07 4a.2 line, c04 4a.1 dot; he asked "Give me link to the step") -> text for #277 to the manager's queue. The guide part of #277 is LIVE (e8517de60) and Boaz was told here; my Q-dc02 is settled by his yes there (Q-7cd2). QA said YES for 7479516b0 (qa:317), push when qa.py has no red; main is newer: merge it first, guide files only, tell the QA.

## Waits for Boaz
His look at the live issues; the click on a real iPhone, also on silent. To judge: in Step 6 after a U' the top edges keep the lock though their sides don't match. #209, the voice at Slow and Fast, the iPhone's screen in Auto.

## Learned
- Only the manager writes to the issues: text in its queue. Only infra commits apps/shared (our line in apps/shared/test/link.cjs is ours).
- Home computer: tests have lower priority than video and voice; full test there only when free (order to hw, white-white-324, ~/bench-3x3 in WSL2).
- Tests: NODE_PATH=$(npm root -g); qa.py about 30 minutes, in the background, don't edit these files meanwhile. Red on a busy machine, green alone: "the speed", #157, #79, "13 lights". A new issue needs its line in ELSEWHERE of comments.cjs.
- A test that taps Next quickly jumps over the turns: use >>, or wait.
- English clips too are made here: voice_clips.py wants three columns with tabs (file, sentence, spoken), only the missing ones.
- role.sh runs only from the root of the repository.
