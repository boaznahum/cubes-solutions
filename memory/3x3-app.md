Saved 2027-01-01 10:51 UTC, commit d9914f553

**State, 2027-01-01, 12:20 Israel time.** Live: 1.46. **In work: #274, the click sound: 1.47 = 3f840b6cd on my branch,** infra's b353bbedb inside, sent to the QA. Full qa.py done, green (see app's last message to the QA). Boaz has the film of the real app (tools/beginner-3x3/app_film.cjs), no answer yet. After the QA's yes: push to main, live page, live-check, and in #274 change 'In work now, not ready yet' to 'on main'. Not tried: a real phone. Also his word, passed to the manager: open the designer.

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
- **Next job: #275** (open since 12:43), icons at the top: infra draws the picture for Boaz first (after his /clear of infra), then builds apps/shared/top.js: top({ lost, again, back, home, settings: set }). Mine: the call, and the texts and help that name "I'm lost", "Start again", "Back", "Home". Boaz: "tell infra the icons are right" (Q-eea7): compass, round arrow, arrow, house, gear. Infra builds now and sends form and commit.
- Boaz: "the loudness of the click is right" (#274). QA, infra and manager have it.
