Saved 2027-01-01 07:56 UTC, commit f4681f6db

**State, 2027-01-01, about 10:30 Israel time.** Model Opus, medium. **Live: 1.43** (e224e9805: #258, #268, #271). Lines, 3x3-live, CAPABILITIES.md are set, the QA knows (app:146). Boaz looks.

Boaz in my chat (1 January): **"Ok finish all"**: 1.43 (done), then #230 + #267, #259, #266 + #272. Each goes live by itself after the QA's yes.

## In work: the Tutorial, #230 + #267
Boaz: "Yes, build the tutorial page with these lessons": a link "Tutorial" on the first screen, Back at the top; Introduction (can be skipped), Read the moves, Steps 1 to 6 (goal, and a ready cube to try), The cube looks broken (Step 6); the 2nd and the last also by a small button beside the cube during a step, and back to that step.
Branch claude/role-3x3-app-tutorial (worktree scratchpad/w): src/lesson.js (course, alone, pageAt), test/lesson.mjs green, Hebrew in he.js, titles in words.js, all 29 + 29 clips made, voice_list.mjs knows TELL. Still to do: index.html (section "tutorial", link under "My cubes"), app.js (learn(), alone() in the middle of a step, paint for stage "lesson", view.js needed() must take s.faces, guide.js matters() must take s.grey, link.js #learn=...), voice index, tests, README, version 1.45 (1.44 is infra's menu change), a note in notes.js. Model: apps/bandaged-3x3-tiles/src/app.js learn().
Infra (talk, app's news): "When it is live, tell me the file, and I move it to apps/shared."

## Then
- #259: arrows that say what the moves will do before they turn, then all moves on one page, as in Polaris.
- #266 version B ("Build smaller as you suggested"): signs on the last layer only, radius .13 of a piece; sample tools/beginner-3x3/signs_sample.cjs. With #272. Infra built both on claude/role-infra-settings: badge(g, [x, y], 'yes' | 'no' | 'safe', r, alpha) of shared/signs.js; settings(KEEP, { signs: true }, changed) of shared/settings.js, menu({ settings: set }); signs only when set.now.signs.

## Waits for Boaz
#209, the voice at Slow and Fast, the iPhone's screen in Auto; the looks of 1.43.

## Learned
- Only infra commits apps/shared; the 3x3's line in apps/shared/test/link.cjs is ours.
- Tests: NODE_PATH=$(npm root -g); qa.py about 30 minutes, in the background, never edit these files meanwhile. fast.cjs alone over 2 minutes. Red on a busy machine, green alone: "the speed", #157, #79.
- English clips too are made here: voice_clips.py wants three columns with tabs (file, sentence, spoken), only the missing ones.
- After an app is live: issue-app-live.py, app-page-check.py (cells of CAPABILITIES.md).
- role.sh runs only from the root of the repository.
