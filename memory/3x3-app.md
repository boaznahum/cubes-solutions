Saved 2027-01-01 12:33 UTC, commit fc3a7b2da

**State, 2027-01-01, about 14:20 Israel time.** Live: 1.48 (click #274, icons #275, Back in the ready cubes #256). 'Play with the cube' (Q-6de8): Boaz: "After" the app is finished.

## In work
- **1.49 (#277, yellow cross arrows, pink, sign, "After"): 7479516b0 + main's guide = my branch.** QA said YES (qa:317): push when qa.py has no red. qa149.txt in the scratchpad; the one red, "the comments", is only NO TEST #278 on the site; all issues are run again on the new version (comments_local.txt). Then push, look live, tell Boaz with links (he asked twice: "tell me when 1.49 is live"), text for #277 to the manager's queue. The guide part is live, he knows.
- **1.50 (#278, Boaz: one sequence F U R U' R' F' in Beginner, "don't try to optimize"): built**, branch claude/3x3-278, commit 469a57d34 (voice, Hebrew, the guide's 1eb7c7148 and recipe.js in it; guide and app go live TOGETHER after QA's yes). After 1.49: merge, full qa.py, QA. The guide session makes two tutorials of 4a: then the word number in recipe.js, and the guide's app links.

## Waits for Boaz
His look at the live issues; the click on a real iPhone, also on silent. To judge: in Step 6 after a U' the top edges keep the lock though their sides don't match. #209, the voice at Slow and Fast, the iPhone's screen in Auto.

## Learned
- Only the manager writes to the issues: text in its queue. Only infra commits apps/shared (our line in apps/shared/test/link.cjs is ours).
- Home computer: tests have lower priority than video and voice; full test there only when free (order to hw, white-white-324, ~/bench-3x3 in WSL2).
- Tests: NODE_PATH=$(npm root -g); qa.py about 30 minutes, in the background, don't edit these files meanwhile. Red on a busy machine, green alone: "the speed", #157, #79, "13 lights". A new issue needs its line in ELSEWHERE of comments.cjs.
- A test that taps Next quickly jumps over the turns: use >>, or wait.
- English clips too are made here: voice_clips.py wants three columns with tabs (file, sentence, spoken), only the missing ones.
- role.sh runs only from the root of the repository.
