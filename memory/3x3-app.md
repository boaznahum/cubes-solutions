Saved 2027-01-02 13:35 UTC, commit f4fc7204d

**State, 2027-01-02, 13:40 UTC.** Live: 1.55 (#276, the signs ride with their pieces), 1.54 (#285, the numbers of the guide's new captions), 1.53 (#279, play with the cube). All is on main.

## In work: nothing
#250 and #316: nothing to build in the 3x3, the QA agreed. The team's part of tools/manager/GOAL.md is done. New work comes from the QA.

## Waits for Boaz
Look at the live issues #276, #279, #285; the click and the play page on a real iPhone. To judge: in Step 6 after a U' the top edges keep the lock though their sides don't match. #209, the voice at Slow and Fast, the iPhone's screen in Auto.

## Learned
- Only the manager writes to the issues: text in its queue. Only infra commits apps/shared (our line in apps/shared/test/link.cjs is ours).
- Tests: NODE_PATH=$(npm root -g); don't edit files while they run. Independent tests in parallel, each about a minute. test/play.cjs has PART= and SLOW=6. Red on a busy machine, green alone: "the speed", #157, #79, "13 lights". A new issue needs its line in ELSEWHERE of comments.cjs.
- c06 is solved after Step 5 in Beginner: tests of Step 6 take c07. In app.js `history` is the guide's function: use window.history.
- tools/cube-infra/same_drawing.cjs fails for beginner-3x3 (the arrow kind 'drop' is gone), also in old versions; infra wasn't told yet.
- A test that taps Next quickly jumps over the turns: use >>, or wait.
- voice_clips.py wants three columns with tabs (file, sentence, spoken), only the missing ones.
- role.sh runs only from the root of the repository. main moves often: fetch, merge, push, never forced.
- test/signs.mjs: each sign on its piece at every turn; test/look_signs.cjs: pictures in the middle of a turn; tools/beginner-3x3/app_test/signs_live.cjs OUT live: on the site. frame_time.cjs with SLOW=6.
- qa.py takes about 90 minutes here, on a copy (git worktree); it ends with exit 1 when the checkout isn't what is on the site: that alone is no fault.
