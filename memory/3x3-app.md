Saved 2027-01-01 10:01 UTC, commit bf31b318c

**State, 2027-01-01, after the clear.** Live: 1.46: the Tutorial #230, help lessons #267, a row on one page #259, signs #266, Settings #272, infra's shared part. **Nothing is in work.** All open 3x3-app issues are live except #274 (click sound): Boaz said not to start it yet, design in how-to-create-a-cube/designs/click-sound/. Next work comes from the QA. src/tutorial.js is now apps/shared/tutorial.js. Take main before the next change.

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
