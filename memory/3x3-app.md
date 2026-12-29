Saved 2026-12-29 16:42 UTC, commit d28382d9e

**State, 2026-12-29, 16:45 UTC, shut down by Boaz's order ("kill 3x3 tree"):** nothing is in work, no test was running, nothing is missing on `main`. The app was 1.33 (`src/version.js`).

## Waits for Boaz
- **#134** (photos of the white cube with reflections): live since 1.9, label `working` until Boaz has tried the photos again; a comment of today says so.
- **#209** numbers and trash on photos: live since 1.27, not ticked for the 3x3.
- Older `live-check` issues of the 3x3: Boaz's review list in `tools/manager/QUESTIONS.md`.
- Asked of Boaz, no answer seen: does the voice sound good at Slow and Fast, and does the iPhone's screen stay on in Auto.

## 29 December
- **#211 Auto and #212 the speed:** live since 1.30, ticked for the 3x3. Common files `apps/shared/auto.js` and `apps/shared/bar.js` (the row of buttons): only infra changes them. Design and steps: `apps/PLAY-MODE.md`. Test: `test/auto.cjs` (`ONLY='pattern'`, OUTDIR or `-`, address).
- Auto and one speed button are one group, 64 x 92, in the bottom start corner; four buttons don't fit on 320x568 and 667x331. The voice at .75 / 1 / 1.25, turns and pauses .6 / 1 / 1.7. The break goes by the clock.
- **#214 the logo:** infra built it for all apps. My own trial (9ca869eb in the history) is void.

## Tests
- On a busy machine look at a red one alone before you believe it. `tools/beginner-3x3/app_test/broken.py` serves broken versions, to see that a test still catches faults.
- `browser.cjs` parts 1 and 3 take 6 to 9 minutes; `qa.py` gives them 900 s. `qa.py` as a whole was not run here since that change.
- `comments.cjs live` in three parts at once takes about 6 minutes; without `live` it tests this checkout, not the site.
- `app-page-check.py`: known line, #134.
- After a new release note: `node ../shared/test/menu.cjs beginner-3x3`. After a push: `node tools/beginner-3x3/app_test/notes_live.cjs`.

## How to push
Clean worktree at origin/main in the scratch folder, merge the commit the QA approved, the four checks, push, remove the worktree. After a merge that fails, the hook can take the merge back: check `git diff --stat origin/main HEAD`.
