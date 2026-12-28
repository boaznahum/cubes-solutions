Saved 2026-12-28 19:15 UTC, commit 980cc2a1

**Newest, 28 December, 19:35 UTC:** new session. The Polaris QA was asked to test 24638dfb (= 54be90b4 for the app). For #140 to main use COMMIT 24638dfb, not later: 980cc2a1 after it is #207, repaired and tested, which still needs the next version number and note in all five apps, and the green of the QAs, after #140 is live. "Not begun" below is old for #207.

**State on 28 December, about 19:05 UTC:** all sessions ended on Boaz's order (told by the SessionsWatcher). Everything is committed on `claude/role-infra`; nothing unfinished is on `main`.

**Done:** the purple arrows of the five guides without a team are live (f886d4fb), after Boaz's yes in the infra chat ("Push the purple arrows"). The live pages were looked at. The manager knows.

**In work, finished on the branch, not live: #140, drawing the cube** (`apps/shared/arrow.js`, `gl.js`, `drawing.js`, used by all five apps).
- The QAs tested commit 54be90b4: 2x2 1.15, 3x3 1.25, bandaged 2.23, Polaris 1.8, Skewb 1.19. GREEN: 2x2, 3x3, bandaged, Skewb. Polaris was still testing.
- Next step: get the Polaris QA's green (look up its id: `role.sh list polaris`). Then merge `main`. Did an app change on `main` since 54be90b4 (three Polaris test files did, harmless)? Then new version numbers and test that app again. `python3 tools/app-version-check.py`. One commit on `main` with `tools/cube-infra/for_main.sh`, look at the five apps on the site, tell the QAs (2x2, 3x3 and Skewb hold their app pushes until then) and the manager, put the state in #140.
- Boaz reviews Skewb and bandaged: nothing may change there in look or work. The pictures are the same as on main (`tools/cube-infra/same_drawing.cjs`; Polaris in light only). One change on purpose: Polaris keeps its last picture when WebGL can't come back at once; before there was an error.
- My own tests: right, or red on `main` too (bandaged #75, second_tap, 3x3 fast.cjs, Polaris "844x390 steps" = #208, for the Polaris team). The last run of the two Polaris walks "390x664" and "844x390" was stopped by this shutdown; both were right on the commit before the voice came in, and only hit the 15-minute limit after it.
- Not tested: a real phone, the private photo sets.

**After that is live:**
1. **#207:** `clip()` in `apps/shared/voice.js` has no time limit; a clip that hangs leaves Next off. Not begun. With a test in `apps/shared/test/voice.mjs`.
2. **#140, "My cubes"** and its buttons. Not begun.

**Seen, nobody told yet:** the bandaged app's stand-alone preview (`build/preview.py`) says "Step 6 could not be read from the guide", on `main` too; the app itself reaches step 6.

**Good to know**
- Write to the manager only with `bash tools/manager/wake.sh add infra < message.md`. Before a message to another session, look up its id with `role.sh list`.
- The mark in the code is still called `orange`, on purpose; the colours are in `apps/shared/marks.js`.
- A push to `main` can be refused by auto mode: then ask Boaz in this chat, no other way round.

**How to test:** `python3 apps/shared/test/all.py --only WORD`, in a worktree, in the background, in parts: a background command ends after 2 hours. Never two runs at once. A red one: alone, then on `main`. The long Polaris parts: `tools/cube-infra/guide_runs.sh`, without a time limit.

**Running or planned by me:** nothing, except the listener. No scheduled tasks. No files that are only in the container.
