Saved 2027-01-02 01:43 UTC, commit 165b456cd

# Memory of 2x2-app (2027-01-02)

## Live: 2x2 app 2.0, main 423be05aa
Lines 1 to 12 of tools/2x2/PLAN.md: #258 #268 #271 #259 #265 #266 #276 #272 #274 #275 #230 #267 #286. My choices are in the plan, "What the app chose". The QA runs qa.py live next.

## In work: 2.1, commit 165b456cd, waits for the QA's yes (blue-blue-773:app, the newest). It repairs: a new cube waited for cubes.json. Then push to main, look at the live page.

## Not checked
Nobody has listened to the 7 new clips of each language; no real phone.

## How to test
- `export NODE_PATH=$(npm root -g)`; everything: `python3 test/qa.py` (about 25 minutes, in the background, in a worktree: change no file meanwhile). Some at once: `tools/2x2/app_run.sh`.
- A new cube begins with the introduction: in a test call `begun(p)` (test/site.cjs) after #mixGo or #yes.
- #187 and photo_page can be red under load: run them alone.

## Learned
- `apps/shared/` belongs to infra. Its `_settings.cjs`, `_top.cjs` take `2x2`; `_click.cjs` takes a folder for pictures, not an app.
- `tools/role.sh` works only from the repository's root.
- A tap on Next cuts the zoom and the outline fade short (`soon()` in app.js).
