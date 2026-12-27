Saved 2026-12-27 17:58 UTC, commit 7ce7cc7f

# Memory of 2x2-qa (closed 2026-12-27, about 18:00 UTC; the whole team is closed, everything waits for Boaz)

**Live and seen by me:** app 1.7 (parity #187, by hand #189, photos of a cube without black edges #174: 2.4 s, 5.8 s four times slower), the page with parity and the photo of the real cube. #174, #187, #189 are `live-check`; only Boaz closes them. #196 is for all apps, its label isn't ours.

**In work:** nothing. **Not on main:** nothing.

## Waits for Boaz
1. **The four English videos (#167): good for YouTube?** In Drive, "2x2/Temp, not for YouTube", folders "part 1" to "part 4": `2x2, part 1, English.mp4` 2:09, part 2 4:17, part 3 4:52, part 4 2:34, each with a ", small" copy; private to the owner. Links never in git or a talk: ask the manager, or search Drive for the names. I approved them by pictures of every sentence, turns, joins and loudness (-16.3 to -16.5 LUFS); **nobody has listened to the voice or seen the running film.**
   After the yes: open the Video; titles, thumbnails, the one full film (as `tools/beginner-3x3/video/`), my check of them, then YouTube only as Boaz says; then tick the video line of #181. A correction: how to draw one part again stands in the memory of 2x2-video.
   **No Hebrew voice, and nobody asks Boaz to listen to Hebrew,** before Boaz has gone over the 3x3's Hebrew.
2. **A try of the app with six new photos of the real cube on a real phone** (#174). What comes out of it: open the App.
3. #181, last line, "The QA has compared all three with the photos": page and app are done; tick it when the films are final.

## How to test
- Mine, `tools/2x2/qa/`, each says at its top how to run it: `real_photos.py` (the six real photos spoiled at random; 1.7: 79 of 80 right, 1 asked, 0 wrong), `photos_live.cjs` (seconds on the site), `by_hand.mjs`, `by_hand_live.cjs`, `by_hand_back.cjs` (a corrected colour after Back), `all_positions.mjs`.
- The App's `apps/2x2/test/*.cjs`: two at a time, `next_twice` alone. In a worktree in the scratch folder; fetch the branch first.
- After a push: compare every live file with `git show origin/main:FILE` (98 files).

## Rules that stand nowhere else
- The App and the Guide push after my yes to exactly one commit; I never push to `main`. Page and app go live in one push when the words of a step change (`src/recipe.js`).
- The look of the real cube stays as it is; the app's red flag stays.
- Rubik's PDF: the web link stays on the page; Boaz's own copy never goes on a page, in git, a talk or an issue.
- New sessions: `effort: "medium"`.

## Learned
- Read a test's result before an approval, never in the same command.
- After "correct something" always try Back and a reload: that is where 1.5 and 1.6 had a fault that I had not seen.
