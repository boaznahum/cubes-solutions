Saved 2026-12-27 09:24 UTC, commit 0f3aae1

# Memory of the 3x3 App session

**State, 2026-12-27, about 09:25 UTC:** ended because the manager is ending idle sessions to make room. 3x3 app 1.14 is live. Nothing is in work; this session changed no file of the app, only merged `main` into the branch. The branch `claude/role-3x3-app` = `main` + QA's newest `test/comments.cjs` (test 136) and `qa_last.json`: only tests, they go to `main` with the next version. QA, 2026-12-27: every issue test and the photo set `white-shine` are right on the site; the other photo sets were not run. All talks reached (QA, `hw`). The 3x3 has a Video session now, `3x3-video`; its work is #110, nothing for the app.

## Waits for whom
- **#134** (photos with reflections) stays `working` until Boaz has tried his photos again on 1.9 or later. The reader was improved twice (1.6 and 1.9); six faces of his white cube are read right and eight cubes fit them, so the app asks which one. The test says "TO MARK: live-check": don't, before Boaz has tried.
- All other open issues of the app: `live-check`, they wait for Boaz's own look. Only Boaz closes an issue.
- **QA asked the manager:** a second tap on Next while the turns run: the bandaged app goes on at once, the 3x3 app plays all turns first. Which one is the rule? Change nothing before the answer.
- **"Cube infra"** puts the line "On a bad net it goes on without the voice" / "ברשת חלשה ממשיכה בלי קול" for 1.13 in `src/notes.js` with the next version.
- **Open, small:** `test/shine.mjs`, `colours_seen.*`, `uneven.mjs`, `turned.mjs`, `picture_lost.cjs`, `version_look.cjs` are not in `test/qa.py`. `test/` belongs to the QA: offer it, don't just do it.

## How a change goes live
1. Repair on this branch, test, higher number in `src/version.js`, one line (English, Hebrew) on top of `src/notes.js`.
2. Send QA the commit and the issue numbers. **Nothing goes to `main` that QA hasn't tested.** A pure fix then needs no question; anything new or that looks different needs Boaz's yes: app -> QA -> manager -> Boaz, with version, what the reader sees, test results, a suggestion.
3. Before every push: `git fetch origin main; python3 tools/app-version-check.py; python3 tools/app-page-check.py`. Push from a clean worktree of `origin/main`, and remove the worktree after: the Stop hook looks into it.
4. Tell QA the commit. QA tests on the site and sets `live-check`.
- **`apps/shared/` belongs to "Cube infra"** (photo reader, menu, "None of these", voice, times). Don't change it: tell infra in the talk. Don't touch the bandaged app: another session works on it.

## How to test (from `apps/beginner-3x3`, `export NODE_PATH=$(npm root -g)`)
- `node test/comments.cjs issues`: all issues, some minutes. The README of the app lists every other test.
- **After any change of the photo reader:** `python3 test/photos.py DIR sets`; all sets must be read, and Boaz hears if the fix helped and if the others are still recognized.
- **The photo sets are gone with the old container.** README, "The sets of photos", says how to make them: `make_photos.py DIR/black 0 9` and `DIR/plain 0 3 stickerless` (about a minute a cube, `pip install bpy pillow`); `gan` and `white` are in Boaz's private Drive (`My-Videos-ai/3x3/Photos of the cubes`), never in git. `test/sets/white-shine` is in git.
- `photos.py DIR faces > FACES.json` for `stickers`, `uneven`, `turned`, `shine`; `as_phone.py` and `colours_seen.*` for photos as phones send them.
- `browser.cjs` is slow: `PART=1..4`, one after the other. Under load a test can complain wrongly: run it again alone before you believe it.

## Tried, and what came out
- **Photo reader, dark, warm and shiny light:** a complete search over the colours, other orders of the centres, a rule for red against orange, and two limits (750 and 450): a cube that fits badly is called a misfit, not shown. In the trials no wrong cube in 91 readings, 2 of 39 in the harder ones. Not tested: real photos in dark or warm light, only changed ones.
- With very warm photos 24 cubes can fit: then 16 small pictures come on one screen.
- **#157:** Next during the talk plays the turns without the sentences, then goes on (`leaving` and `hurry` in `src/app.js`).
- A merge with `main` can conflict in `src/version.js`: look at `git status` before you call the merge done, and that no test of QA is lost.

## What Boaz said in the app's chat that stands nowhere else
- "Please pass questions to yours qa": questions go to the QA, not to Boaz.
- "For now on, I want you to push fixes without my permissions." (Today: after QA's green.)
- Advanced keeps the other three sequences for turning the corner out ("yes, keep the other three sequences for advanced"). Beginner: one algorithm for one job.
- Two sequences for one job somewhere else in the app: tell Boaz (through QA), don't change it yourself.
- Every status says for each item: live or not live. Hidden is not live.
- An update must never lose the last cube ("Every time you push a new change, I lost my last cube"): `test/last.cjs` and `test/update.cjs`.
- #121 is decided: not supported, nothing to build.

## Habits that helped
- Write a message to a file and send it with `< file`: quotes and backticks in `echo` broke one.
- The hardware talk (`white-white-324`, `app-3x3`) is almost only about videos; the app draws its cube itself and orders nothing there.
- The English and Hebrew voices are made in the cloud session: `tools/bandaged-5x5/video/voice_clips.py` and `build/voice_he_clips.py`.
