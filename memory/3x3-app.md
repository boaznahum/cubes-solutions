Saved 2027-01-01 10:05 UTC, commit ed40dae91

**State, 2027-01-01, 12:10 Israel time.** Live: 1.46. **In work: #274, the click sound** (Boaz: "Start the sound issue", and he wants a demo; the 3x3 is the first cube). Done: the lines in src/draw.js play() on my branch, not testable before infra's apps/shared/click.js (branch claude/role-infra-click, infra rings me). Left: merge it; in app.js drawing.sound, the option in settings(), unlock() beside voice.unlock(); tests of IMPLEMENTATION.md; pictures of Settings; version 1.47, notes; demo of the real app to Boaz; then the QA. When it is on main: write in #274 that the shared part is ready for the other apps. Boaz has the clip of the nine sounds.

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
