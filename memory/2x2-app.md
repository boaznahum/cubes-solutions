Saved 2027-01-02 09:52 UTC, commit e190242a6

# Memory of 2x2-app (2027-01-02)

## Live: 2x2 app 2.1, main 967606f43 (2.1: a new cube no longer waits for cubes.json)
Lines 1 to 12 of tools/2x2/PLAN.md: #258 #268 #271 #259 #265 #266 #276 #272 #274 #275 #230 #267 #286. My choices are in the plan, "What the app chose". The QA runs qa.py live next.

## In work: nothing. Not on main: nothing.

## The issues of this work, today
All live since 2.0, they wait for Boaz to look: #230 #258 #259 #265 #266 #267 #268 #271 #272 #274 #275 #276 #286. #279 (play with the cube) is not begun in this app.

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
