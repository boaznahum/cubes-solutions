Saved 2027-01-02 11:39 UTC, commit 74b08b96

**State, 2027-01-02.** Live: 1.53 (#279, play with the cube, with its 16 voice clips). The QA (message 337) gave, in this order: #276, #250, #316 (tools/manager/GOAL.md). Don't stop for a question that is not critical: decide, tell the QA. New sentences: ask the QA for the paid clips first, one run when the words are frozen, never in a test.

## In work: #276, the signs ride with their pieces (1.54)
On the branch claude/role-3x3-app, committed, not pushed to main. Done: `ridden` and `standing` in src/signs.js, `badges` and `riding` in src/draw.js, src/app.js, version, notes, README, comments.cjs, test/signs.mjs (green, 200 solutions), test/look_signs.cjs (pictures).
To do: look at the pictures (390 en, 320 he, in the middle of a turn), the full test (qa.py, about 30 minutes, in the background, on a separate copy), the slow phone, then the commit to the QA; push on its "approved"; look at the live page; "Live in 1.54" to the manager's queue.

## After it
#250 (lessons on the page of the guiding). #316 ("Launch position", "עמדת זינוק", in place of "Home gate"): look first if the 3x3 says it at all.

## Waits for Boaz
Look at the live issues; the click and the play page on a real iPhone. To judge: in Step 6 after a U' the top edges keep the lock though their sides don't match. #209, the voice at Slow and Fast, the iPhone's screen in Auto.

## Learned
- Only the manager writes to the issues: text in its queue. Only infra commits apps/shared (our line in apps/shared/test/link.cjs is ours).
- Tests: NODE_PATH=$(npm root -g); don't edit files while they run. Independent tests in parallel, each about a minute. test/play.cjs has PART= and SLOW=6. Red on a busy machine, green alone: "the speed", #157, #79, "13 lights". A new issue needs its line in ELSEWHERE of comments.cjs.
- c06 is solved after Step 5 in Beginner: tests of Step 6 take c07. In app.js `history` is the guide's function: use window.history.
- tools/cube-infra/same_drawing.cjs fails for beginner-3x3 (the arrow kind 'drop' is gone), also in old versions; infra wasn't told yet.
- A test that taps Next quickly jumps over the turns: use >>, or wait.
- voice_clips.py wants three columns with tabs (file, sentence, spoken), only the missing ones.
- role.sh runs only from the root of the repository. main moves often: fetch, merge, push, never forced.
