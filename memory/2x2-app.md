Saved 2027-01-02 11:46 UTC, commit 326fbe17

# Memory of 2x2-app (2027-01-02)

## Live: 2x2 app 2.4, main 326fbe17f (a picture on a screen that isn't open also comes back after the background #100 #196)
#316: nothing to do, the 2x2 never said "home gate"; its test is in test/comments.cjs. Older choices: tools/2x2/PLAN.md, "What the app chose".

## In work: nothing. Not on main: nothing.

## The issues, today
They wait for Boaz to look: #230 #258 #259 #265 #266 #267 #268 #271 #272 #274 #275 #276 #286. #279 (play with the cube) waits for his word: it has no test, so "issue by issue" in the full test stays red.

## Not checked
Nobody has listened to the 7 clips of each language made for 2.0; no real phone.

## How to test
- `export NODE_PATH=$(npm root -g)`; everything: `python3 test/qa.py` (about 16 minutes, in the background, in a worktree: change no file meanwhile). Some at once: `tools/2x2/app_run.sh`.
- A new cube begins with the introduction: in a test call `begun(p)` (test/site.cjs) after #mixGo or #yes.
- #187 and photo_page can be red under load: run them alone.
- In a script of your own on the live page: wait for `#mine`.onclick before a tap, and for dir=rtl after the tap on Hebrew.

## Learned
- `apps/shared/` belongs to infra. Its `_settings.cjs`, `_top.cjs` take `2x2`; `_click.cjs` takes a folder for pictures, not an app.
- `tools/role.sh` works only from the repository's root.
- A tap on Next cuts the zoom and the outline fade short (`soon()` in app.js).
