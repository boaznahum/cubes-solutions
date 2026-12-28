Saved 2026-12-28 19:33 UTC, commit 0d056dcf

**State, 28 December 2026, 19:35 UTC:** 1.7 is live (main a263abd1; tests 1870d253, 8e622ddd). Nothing in work, all of the branch is on `main`. No scheduled tasks. The session of 19:14 to 19:35 UTC changed nothing: it only waited for #140, and ended because the QA wrote that Boaz ends the Polaris sessions.

**Next:** #208, "My cubes" on the first screen is cut off on a sideways phone (844x390). Not begun; only after #140 is live. (#140 at 19:23 UTC: passed the bandaged QA's test, not on the site yet.)

**HOLD: no push to `apps/` on `main` until the QA says that infra's #140 (shared drawing, all five apps) is live** (the QA, 28 December, 18:09 UTC).

**Since 1.4:** 1.6 all three steps in one cube, straight to a step, "The puzzle and how it moves", star algorithm and "wrong corner" in Step 2, the flash in Hebrew too (#202); 1.7 the voice, Google Chirp 3 HD, English and Hebrew, 531 clips (#154). Boaz allowed up to $1.50; about $0.95 used, at list price.

**What waits for whom**
- Boaz looks, any time: #154 and #202 (both say 1.7), #188, #196, #204. Only Boaz's word ticks a line.
- Nobody has listened to the clips; there was no recogniser for Hebrew. #154 says it.
- Not decided: photos of your own cube. #154 keeps `working`.
- infra: #207, a clip in `apps/shared/voice.js` has no time limit; seen in the code only, not tested. Leave it to infra.
- Older, not decided: "noindex" in index.html; Back in "Choose a cube" too (#204)?

**Photos (Boaz: "Crop"):** done, on main. `tools/polaris-cube/photos_cut.py` has the traced fingers (HANDS, ON_CUBE, KEEP) and the review sheets (SHEETS); the size of a photo stays, because tools hold points in pixels. The git history still has the old photos: Boaz's decision. `photo_drawn.py` skips what was cut; it found the same positions and cameras as before. Not run after the cut: still_match.py, photo_match.py.

**Decided:** no picture file of the guide in the app; steps, texts and moves come from the guide with `build/from_guide.py`. An English sentence that changes needs its key or pattern in `src/he.js`, and a new clip. Reasons in "by hand" two lines at most. Small cube beside the side: at least 55 points wide at 390, 45 at 320. Hebrew: turn = סיבוב, twist = פיתול, click = נקישה, gap = רווח.

**Pushing to `main`,** after the QA's yes: a worktree of the approved commit, merge `origin/main`, `app-version-check.py`, `app-page-check.py`, `from_guide.py --check`, `keys.mjs`, then `git commit-tree HEAD^{tree} -p origin/main`, push that commit, never forced, merge `main` back. The branch then shows merge commits to push: normal.

**How to test**
- `python3 test/qa.py` (or `live`): everything, about an hour, in the background, in a worktree of its own. Never change files that a test is reading.
- `one_voice.cjs`: about 1.5 minutes; `BRAKE=6` in front: one sixth of the speed. GitHub runs it (69 s). `real_voice.cjs live`: the real clips. `live_walk.cjs OUTDIR`: a whole cube on the site with the voice, 35 minutes, exit 0 on 1.7.
- With the voice on, "Next" is off until the page is spoken (#95).
- Playwright: NODE_PATH=$(npm root -g). `photo_drawn.py` needs `pip install bpy shapely scipy`.
- A new issue with the label `polaris-app` needs a test in `comments.cjs`, else WRONG.

**What didn't work**
- A page of the 3D drawing takes a minute on a slow computer: tests that don't look at pictures use `discs` of `site.cjs`.
- Starting GitHub's check by hand on a branch: 403. A failed run on main mails Boaz.
- `live.mjs` ("the row of taps") fails on a busy machine: run it again when it is quiet.
- `role.sh listen` ends after 110 quiet minutes with exit 1: start it again. It also brings the messages of others to `hw`.
- Not known: speed and look on a real phone.
