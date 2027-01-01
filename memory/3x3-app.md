Saved 2027-01-01 13:20 UTC, commit 10cfc4741

**State, 2027-01-01, about 14:20 Israel time.** Live: 1.48 (click #274, icons #275, Back in the ready cubes #256). 'Play with the cube' (Q-6de8): Boaz: "After" the app is finished.

## In work
- **1.49 (#277) is LIVE** (cc45b5147), he was told, text in the manager's queue.
- **1.50 (#278, Boaz: one sequence F U R U' R' F' in Beginner)**: f30c19924 on branch claude/3x3-278 (worktree w278 in the scratchpad), guide and main in it. QA's YES 38f3c74c7 (qa:331), Boaz's yes Q-ef3f. Full qa.py had 69 ok; red: stress, stress is strict (old rule dot-L-line: mended, green), fast forward (rerun alone), #29 in comments.cjs (its cube is solved after Step 5 now: another cube). Then: QA's look at the test changes, push to main, look live, tell Boaz with links (here) and the guide session the commit, text for #278 to the manager. Then the team shuts down: begin nothing new, #276 and #279 wait.

## Waits for Boaz
His look at the live issues; the click on a real iPhone, also on silent. To judge: in Step 6 after a U' the top edges keep the lock though their sides don't match. #209, the voice at Slow and Fast, the iPhone's screen in Auto.

## Learned
- Only the manager writes to the issues: text in its queue. Only infra commits apps/shared (our line in apps/shared/test/link.cjs is ours).
- Home computer: tests have lower priority than video and voice; full test there only when free (order to hw, white-white-324, ~/bench-3x3 in WSL2).
- Tests: NODE_PATH=$(npm root -g); qa.py about 30 minutes, in the background, don't edit these files meanwhile. Red on a busy machine, green alone: "the speed", #157, #79, "13 lights". A new issue needs its line in ELSEWHERE of comments.cjs.
- A test that taps Next quickly jumps over the turns: use >>, or wait.
- English clips too are made here: voice_clips.py wants three columns with tabs (file, sentence, spoken), only the missing ones.
- role.sh runs only from the root of the repository.
