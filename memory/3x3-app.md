Saved 2027-01-01 09:01 UTC, commit c9f63fca1

**State, 2027-01-01, about 10:45 Israel time.** Model Opus, medium. **Live: 1.43** (e224e9805: #258, #268, #271). Lines, 3x3-live, CAPABILITIES.md are set, the QA knows (app:146). Boaz looks.

Boaz in my chat (1 January): **"Ok finish all"**: 1.43 (done), then #230 + #267, #259, #266 + #272. Each goes live by itself after the QA's yes.

## In work: ONE version, 1.45 = 2fa25be69, head of claude/role-3x3-app
Boaz (1 January, in my chat): "So do all with one version and test. I want to finish it today." In it: #230, #267, #259, #266, #272; it contains infra's e28a4d468, which must be on main first or with it.
Boaz (my chat, 1 January): "publish 1.45 when the tests are green". The QA's YES is here (qa:290, all five; a merge of main on top is fine). For Boaz to judge after: in Step 6 after a U' the four top edges keep the lock though their sides don't match. Missing: infra's answer who pushes its part, and its line in _settings.cjs (app:152), my full test (scratch worktree pub, log t/qa145c, ends with "END, red: [...]", started 08:27 UTC).
infra (infra:75): its part goes up inside my push, but only after its line "infra is green"; its test fix 069241ce0 is merged in my branch.
Then: merge origin/main in scratch/pub, app and shared must come out the same, push HEAD:main, look live (live.cjs, tutorial.cjs live, settings.cjs live, comments.cjs live issues), issue-app-live.py for the five, cells in CAPABILITIES.md, tell the QA, infra and Boaz.

My full test: 67 of 68 green; comments.cjs was red for old tests (#3, #136, #182), repaired in c9f63fca1, runs again in scratch/pub (log t/com). Head of the branch: c9f63fca1, no file of the app changed since 2fa25be69. The five issue lines, once it is live:
```
U=https://boaznahum.github.io/cubes-solutions/apps/beginner-3x3/
T="python3 tools/issue-app-live.py"
$T "3x3 app" 3x3 230 "1.45, the first screen: tap \"Tutorial\": how to read the moves, a turn that seems to break the cube, and the six steps with \"Try it\". A cube begins with the introduction, and \"Skip intro\" jumps over it"
$T "3x3 app" 3x3 267 "1.45, $U#ready=c06&step=2 : tap \"Read the moves\" beside the cube (in Step 6 \"Looks broken?\"), then \"To your step\": the same turn again"
$T "3x3 app" 3x3 259 "1.45, $U#ready=c06&step=2 : Beginner: the words and arrows first, then all moves of the row on one page. Step 1 stays turn by turn"
$T "3x3 app" 3x3 266 "1.45, $U#ready=c06&step=5 : small signs on the last layer in steps 4 to 6: tick, cross, lock"
$T "3x3 app" 3x3 272 "1.45, the menu, Settings: the switch takes the signs away, and they stay away after a reload"
```
**Benchmark (Boaz wants the result in my chat):** tools/beginner-3x3/bench.py. Ordered app:151; his computer runs it since 08:31 (talk white-white-324, hw:145: Core Ultra 7 265K, 20 processors), the QA in its container after its review, I here after the full test. Then one table for Boaz.

## Waits for Boaz
#209, the voice at Slow and Fast, the iPhone's screen in Auto; the looks of 1.43.

## Learned
- Home computer (Boaz, 1 January): tests have lower priority than video and voice there. Benchmark: same speed at 3 at a time, a third faster at 10. Full test there only when it is free (order to hw, white-white-324, folder ~/bench-3x3 in WSL2).
- Only infra commits apps/shared; the 3x3's line in apps/shared/test/link.cjs is ours.
- Tests: NODE_PATH=$(npm root -g); qa.py about 30 minutes, in the background, never edit these files meanwhile. fast.cjs alone over 2 minutes. Red on a busy machine, green alone: "the speed", #157, #79.
- English clips too are made here: voice_clips.py wants three columns with tabs (file, sentence, spoken), only the missing ones.
- After an app is live: issue-app-live.py, app-page-check.py (cells of CAPABILITIES.md).
- role.sh runs only from the root of the repository.
