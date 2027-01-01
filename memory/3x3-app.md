Saved 2027-01-01 09:38 UTC, commit 9b8498c70

AFTER THE CLEAR, FIRST: run python3 tools/designer/context_look.py, write in your chat "Context after the clear: N tokens" (first step, and now), and send the same line to the manager: bash tools/manager/wake.sh add 3x3-app. Then take this line out of the memory.

**State, 2027-01-01, about 11:20 Israel time.** Model Opus, medium. **Live: 1.46** (1.45 = ab1f5fcb9, then infra moved the Tutorial frame to apps/shared): the Tutorial #230, help lessons #267, a row on one page #259, signs #266, Settings #272, and infra's shared part. Lines, 3x3-live, CAPABILITIES.md are set; QA (app:156), infra (app:157) and Boaz know. **Nothing is in work.** Next work comes from the QA. Since 1.46 src/tutorial.js is now apps/shared/tutorial.js, nothing else visible. Take main before the next change.

## Waits for Boaz
His look at 1.43 and 1.45, and at the older live issues (46 on 1 January). To judge: in Step 6 after a U' the top edges keep the lock though their sides don't match. #209, the voice at Slow and Fast, the iPhone's screen in Auto.

## Learned
- Home computer (Boaz, 1 January): tests have lower priority than video and voice there. Benchmark: same speed at 3 at a time, a third faster at 10. Full test there only when it is free (order to hw, white-white-324, folder ~/bench-3x3 in WSL2).
- Only infra commits apps/shared; the 3x3's line in apps/shared/test/link.cjs is ours.
- Tests: NODE_PATH=$(npm root -g); qa.py about 30 minutes, in the background, never edit these files meanwhile. fast.cjs alone over 2 minutes. Red on a busy machine, green alone: "the speed", #157, #79.
- English clips too are made here: voice_clips.py wants three columns with tabs (file, sentence, spoken), only the missing ones.
- After an app is live: issue-app-live.py, app-page-check.py (cells of CAPABILITIES.md).
- role.sh runs only from the root of the repository.

- A red comments.cjs: read every line of it, also when some are only labels. For 1.43 I didn't, and #3 and #182 (old tests) stayed red.
