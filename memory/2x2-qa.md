Saved 2026-12-27 20:48 UTC, commit 1c914035

# Memory of 2x2-qa (2026-12-27, 20:55 UTC; the whole team is closed, idle; the two questions to Boaz are in the manager's queue)

**Live and seen by me:** the simpler Step 2, one corner first (#197), shadow faces in place of folded sides (#198), "Why it works" (`#why`), app 1.9. All 327 live files are those of `main`. #174, #187, #189, #197, #198 are `live-check`; only Boaz closes them. #196 is for all apps, its label isn't ours.

**In work:** nothing. **Not on main:** nothing.

## Waits for Boaz
1. **The four English videos (#167):** Step 2 in them is the old one. The question, shall that part be made again, is in the manager's queue. Nothing goes to YouTube before the answer. They are in Drive, "2x2/Temp, not for YouTube", folders "part 1" to "part 4"; links never in git or a talk. I approved them by pictures, turns, joins and loudness; nobody has listened to the voice or seen the running film. After the yes: open the Video; `tools/2x2/video/make.py` still names the pictures `beside` and `across`, which are gone. Then titles, thumbnails, the full film, my check, YouTube only as Boaz says; tick the video line of #181.
   **No Hebrew voice, and nobody asks Boaz to listen to Hebrew,** before Boaz has gone over the 3x3's Hebrew. The ten new Hebrew clips of the app have been heard by nobody.
2. **A try of the app with six new photos of the real cube on a real phone** (#174).
3. #181, last line: tick it when the films are final.

## After an answer of Boaz
- **Videos, "make Step 2 again":** open the Video; the story is `guides/2x2/README.md`, "Step 2", and the page 2b to 2e; the realistic pictures are there already. A short look at that part first, then all four parts must fit together. "Leave them" or "yes, YouTube": ask first whether Boaz knows that Step 2 in them isn't the page's.
- **The phone try (#174):** all good: nothing to do. Something read wrong: open the App; Boaz's six photos become a new test set before the reader is changed.
- **A wish about Step 2 (#197):** open Guide and App both; words first, then pictures; one push. A picture alone (#198): only the Guide.

## How to test
- `tools/2x2/qa/`, each says at its top how to run it: `one_corner_first.py` (Step 2 with every choice, apart from the guide's solver), `all_positions.mjs APP_ROOT beginner|advanced` (both at the same time; it knows the words of 2b to 2e), `page_look.cjs` (page and sheets as pictures), `real_photos.py`, `photos_live.cjs`, `by_hand*.cjs`.
- The App's `apps/2x2/test/look_step2.cjs OUTDIR beginner`: every page of Step 2. `qa.py` has 38 tests, about 15 minutes.
- After a push: compare every live file with `git show origin/main:FILE` (327 files of `apps/2x2` and `guides/2x2` without tests, build, .md, .py).
- Look at a commit in a worktree in the scratch folder.

## Rules that stand nowhere else
- The App and the Guide push after my yes to exactly one commit; I never push to `main`. Page and app go live in one push when the words of a step change (`src/recipe.js`); the App pushes it.
- **Boaz is short of tokens (2026-12-27, through the manager):** few messages; to the manager only when all is live and idle, or when only Boaz can help. After a small change test live only what changed.
- Boaz also gives the Guide work in the Guide's own chat; the Guide tells me.
- The look of the real cube stays as it is; the app's red flag stays.
- Rubik's PDF: the web link stays on the page; Boaz's own copy never goes on a page, in git, a talk or an issue.
- New sessions: `effort: "medium"`.

## Learned
- Look at the memory of a session before archiving it, not in the same step. The memories are on the inbox branch that `tools/talk.sh` names.
- Read a test's result before an approval. A test of mine that is red after a change of the method: first look whether it still expects the old way.
- #177 was red once in five runs on the live site or here, cause not known; the test prints the error now.
- After "correct something" always try Back and a reload.
