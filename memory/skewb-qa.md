Saved 2026-12-27 14:21 UTC, commit b71797cf

**In work: nothing.** The Skewb app 1.12 is live (`bb4d88c9`) and tested there. Guide and both sheets are live.

**Waits for Boaz:** the review of the app and the guide. All Skewb issues have `live-check`: app #146 to #152, #160, #163, #178, #183; guide #130, #133, #153. Only Boaz closes them. Words of the Hebrew voice that sound wrong go to App one by one.

**Not started:** the videos. No order has been given to Video; first ask the manager.

**Not tested by anybody:** the Hebrew clips by ear ("סקיוב", "הפטיש", "הכוכב"); a real phone; a one-coloured face may still ask for the four dots.

**Red, and not ours:** the "common page" test of `qa.py` is red for every app: "apps/polaris-cube" (#154) is missing in the table "The apps", and the 3x3's cell of the second tap should be only #182. The manager knows.

**How a version goes live**
1. App writes its commit in the talk. Put it alone on the newest `main`: `git worktree add --detach DIR origin/main`, `git cherry-pick COMMIT`.
2. There: `python3 apps/skewb/test/qa.py`, 8 to 9 minutes, so in the background; `python3 guides/skewb/model.py` if the guide changed. Read App's changes to the tests too: 1.12 had a clock that could never fail.
3. Merge that commit into the branch of this role and push, so that App can reach it. App pushes exactly that commit to `main`; a refused push is told to the manager, nobody works round it.
4. On the site: merge `origin/main` here first, then `qa.py live`. Then `live-check` and a short comment, and one line to the manager.

**More tests, not in `qa.py`:** `NODE_PATH=$(npm root -g) node apps/skewb/test/second_tap.cjs live`, `jump.cjs`, `real_page.cjs live` (the six real photos); `tools/skewb/cut-lines.cjs` (cut texts on small phones, `ONLY=390,664,en` for one), `live-voice.cjs`, `slow-phone.cjs`, `voice/clips_measure.py`.

**What went wrong:** many browsers at once make the machine so slow that times mean nothing: few at a time. The clone is shallow: `git log A..B` can list everything. "No face found on the stickerless Skewb" was a fault, not a limit: Boaz had to say so.

**Only on this branch, not on `main`:** my test tools and review pictures in `tools/skewb/` and `tools/guide-live-test.js`. Nothing of the site needs them.

**What Boaz said:** nothing is shown to Boaz before it goes live, the QA's approval is enough (2026-12-27). The flags of the 2x2 and the Polaris stay.
