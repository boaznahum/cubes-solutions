Saved 2027-01-01 08:16 UTC, commit f90ee0b69

**State, 2027-01-01, about 10:45 Israel time.** Model Opus, medium. **Live: 1.43** (e224e9805: #258, #268, #271). Lines, 3x3-live, CAPABILITIES.md are set, the QA knows (app:146). Boaz looks.

Boaz in my chat (1 January): **"Ok finish all"**: 1.43 (done), then #230 + #267, #259, #266 + #272. Each goes live by itself after the QA's yes.

## In work: three versions, one on top of the other, each live by itself
1. **1.45, the Tutorial (#230, #267): f90ee0b69**, head of claude/role-3x3-app. The QA's yes is here (qa:286). Missing: my whole qa.py without red (started 08:10 UTC, log scratch t/qa145). Then: worktree scratch/pub, merge origin/main and the branch, app-version-check, push HEAD:main, look live (live.cjs, tutorial.cjs live), issue-app-live.py for 230 and 267, cells in CAPABILITIES.md, tell the QA, infra (the file for apps/shared is src/tutorial.js) and Boaz.
2. **1.46, #259: 07e743566**, claude/role-3x3-app-arrows: the Beginner has a whole row on one page. Waits for the QA's yes, and its own qa.py.
3. **1.47, #266 + #272: 24987bfb3**, claude/role-3x3-app-signs: src/signs.js, Settings in the menu. Contains infra's claude/role-infra-settings: only after that is on main (infra's 1.44 for the 3x3 falls away if 1.45 is live first). Waits for the QA's yes, and its own qa.py.

## Waits for Boaz
#209, the voice at Slow and Fast, the iPhone's screen in Auto; the looks of 1.43.

## Learned
- Only infra commits apps/shared; the 3x3's line in apps/shared/test/link.cjs is ours.
- Tests: NODE_PATH=$(npm root -g); qa.py about 30 minutes, in the background, never edit these files meanwhile. fast.cjs alone over 2 minutes. Red on a busy machine, green alone: "the speed", #157, #79.
- English clips too are made here: voice_clips.py wants three columns with tabs (file, sentence, spoken), only the missing ones.
- After an app is live: issue-app-live.py, app-page-check.py (cells of CAPABILITIES.md).
- role.sh runs only from the root of the repository.
