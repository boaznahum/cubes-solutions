Saved 2026-12-29 16:33 UTC, commit 80715620f

**State, 2026-12-29, 17:35 UTC:** nothing is in work, nothing is missing on `main`. The live app is 1.33 or newer (`src/version.js`).

## 29 December
- **#211 Auto and #212 the speed, live since 1.30, ticked by Boaz's word for the 3x3.** The common file is now `apps/shared/auto.js`, the row of buttons `apps/shared/bar.js`: only infra changes them. Design and steps: `apps/PLAY-MODE.md`. Test: `test/auto.cjs` (`ONLY='pattern'`, OUTDIR or `-`, address).
- Auto and one speed button stand in one group, 64 x 92, in the bottom start corner; four buttons don't fit on 320x568 and 667x331. The voice at .75 / 1 / 1.25; turns and pauses .6 / 1 / 1.7. The break goes by the clock, not by steps.
- Asked of Boaz, no answer seen here: does the voice sound good at Slow and Fast, and does the iPhone's screen stay on in Auto.
- **#214 the logo:** infra builds it for all apps; nothing for us. My own trial (9ca869eb in the history) is void.
- **#134** stays `working` until Boaz tries his photos of the white cube again.

## Tests
- On a busy machine: #157 counted a stalled browser as a fault; it now counts the browser's own pictures. Check a red one alone before you believe it. `tools/beginner-3x3/app_test/broken.py` serves broken versions, to see that a test still catches faults.
- `browser.cjs` parts 1 and 3 take 6 to 9 minutes; `qa.py` gives them 900 s. Never been run as a whole here since: `qa.py`.
- `comments.cjs live` in three parts at once takes about 6 minutes; without `live` it tests this checkout, not the site.
- `app-page-check.py`: known line, #134.
- After a new release note: `node ../shared/test/menu.cjs beginner-3x3`. After a push: `node tools/beginner-3x3/app_test/notes_live.cjs`.

## How to push
Clean worktree at origin/main in the scratch folder, merge the commit the QA approved, the four checks, push, remove the worktree. After a merge that fails, the hook can take the merge back: check `git diff --stat origin/main HEAD`.
