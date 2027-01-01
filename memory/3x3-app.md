Saved 2027-01-01 12:07 UTC, commit b1f1fc6d0

Saved 2027-01-01 11:31 UTC, commit 7a4d407eb

**State, 2027-01-01, 13:40 Israel time.** **Live: 1.48** (9191a0a79): the click (#274, 1.47), icons at the top and the gear (#275), Back stays in the list of ready cubes (#256). Nothing is in work; no open 3x3 issue is left to build. The mended tests (7a4d407eb) are on main too. 'Play with the cube' (Q-6de8): Boaz: "After" the app is finished. Manager has the texts for #274, #275, #256. Waits for Boaz: his look at the live issues; the click on a real iPhone, also on silent.

## Waits for Boaz
His look at 1.43 and 1.45, and at the older live issues. To judge: in Step 6 after a U' the top edges keep the lock though their sides don't match. #209, the voice at Slow and Fast, the iPhone's screen in Auto.

## Learned
- Home computer (Boaz, 1 January): tests have lower priority than video and voice there. Benchmark: same speed at 3 at a time, a third faster at 10. Full test there only when it is free (order to hw, white-white-324, folder ~/bench-3x3 in WSL2).
- Only infra commits apps/shared; the 3x3's line in apps/shared/test/link.cjs is ours.
- Tests: NODE_PATH=$(npm root -g); qa.py about 30 minutes, in the background, never edit these files meanwhile. fast.cjs alone over 2 minutes. Red on a busy machine, green alone: "the speed", #157, #79.
- English clips too are made here: voice_clips.py wants three columns with tabs (file, sentence, spoken), only the missing ones.
- After an app is live: issue-app-live.py, app-page-check.py (cells of CAPABILITIES.md).
- role.sh runs only from the root of the repository.
- A red comments.cjs: read every line of it, also when some are only labels. For 1.43 I didn't, and #3 and #182 (old tests) stayed red.

Boaz: "Make sure the rounder is the default": soft1, said to infra, in #274 and DESIGN.md (on my branch). Check it in the app.
- **Only the manager writes to the issues** (rule of 1 January). When 1.47 is live: in the manager's queue, one message: #274, line "3x3 app" live, label working off, 3x3-live on, and "In work now, not ready yet" becomes "on main". issue-app-live.py is not for me any more.
- Boaz has a private page of 1.47: "3x3 app 1.47 preview" in his list of artifacts (made by build/preview.py; pages is off again). 
- Boaz: "the loudness of the click is right" (#274). QA, infra and manager have it.

## In discussion with Boaz, 1 January about 13:50: the purple arrows of step 4a
He: "There is a bug in doc and app. Last layer the cross ... The same move is used twice on the L and on the -" and "The bug is the presentation not in the result. You with purple what the move does [is] true only if you look in the yellow but actually it works on more pieces." Nothing is built, no issue yet (the manager opens it after the talk).
Checked: F R U R' U' F' always does the same: front edge -> right, turned over; right -> back, not turned; back -> front, turned over; left stays; the corners move too. The app's rolls() in src/guide.js draws only where yellow appears or goes: on the L "right up, back down", on the line "front up, back up". So two pictures for one move, and neither shows the real way. Proposed to him: one true picture, three arrows, the same on dot, L and line.
He: "Make, there is trade off maybe ... for the beginner it hide the final simple result, maybe a side small picture with the expected result". The sample is tools/beginner-3x3/cross_arrows_look.cjs (ring of three arrows + small "After" cube in the free corner); sent to him, Q-5e90, waits for his word. Yes: an issue from the manager, then guide.js rolls(), the small picture, 1.49; the guide page is the guide role.
The sample now, after his "three pieces are involved" and "And the highlighted pieces?": UF, UR, UB in pink; for each an arrow from the square of its yellow to the square where the yellow ends (kind "go" in the sample); small "After" cube in the free corner. The picture is with him, Q-5e90: build it?
