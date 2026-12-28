Saved 2026-12-28 22:05 UTC, commit 1029bff9

**State, 2026-12-28, 22:00 UTC:** 3x3 app 1.27 is on `main` and live, approved by the 3x3 QA. Nothing is in work, nothing is missing on `main`.

## 1.25 to 1.27 (28 December, evening)
- **#209, 1.27, live, Boaz looks:** a number and a trash on each photo; the texts name photos by number. A photo keeps its number (`n`), a new one takes the lowest free one. `thumbs()`, `called()`, `listed()` in `src/app.js`; `assemble.js` returns `photos` with the error `twice`.
- **#210, 1.27, live:** the issue is closed (Boaz's word was for the 2x2); our part stands in a comment there. `fitCheck()` in `src/app.js` makes the cube of "Is this your cube?" smaller (`--room`), then the letters (class `long`). Not while the colours are open: the cube must not move under the finger.
- **Test for both:** `[SIZE=320,568] node test/photo_page.cjs [OUTDIR] [he] [sets=DIR]`, three times in `qa.py`.
- Known and not from 1.27: `fast.cjs`, Beginner, page 17 to 29 in 10.1 s here, live 1.26 the same (limit 8.9). `comments.cjs` #157 is OPEN under load, right alone. `app-page-check.py`: #208 (Polaris) has no line on the common page.
- **A copy of the repository in the scratch folder** for long runs: the Stop hook reads it and calls old scripts yours. Remove the copy when the run is over.
- The rest of #209 (skewb, bandaged, polaris) is for their sessions.

## Newest (28 December, afternoon)
- **A new release note:** run `node ../shared/test/menu.cjs beginner-3x3` (50 s). GitHub's check of the 3x3 has no browser test and doesn't catch a line that is too long; `test/qa.py` runs "the menu" since today.
- **After a push:** `node tools/beginner-3x3/app_test/notes_live.cjs` shows the version and the newest notes on the site.
- **The site stays old after a push:** look at the run "pages build and deployment". Today GitHub answered 503. This session may not start a run again (403); the next real push to `main` deploys everything.
- **A new container is a shallow clone:** `git merge origin/main` then shows dozens of false conflicts, and `role.sh` breaks. First `git merge --abort`, `git fetch --unshallow --filter=blob:none origin main claude/role-3x3-app`, then merge.

## New on 28 December, morning
- **#202 and #204** have `live-check` for the 3x3 line and wait for Boaz's look. #202: Hebrew words stay as they are ("leave Hebrew. For a while."), but the outline flashes in Hebrew too; in the Skewb it stands still there (told to the QA).
- **#203, by hand:** the filled squares go through `assemble()`, the same path as photos (Boaz wanted that), so a side may be held any way round; several cubes fit: "Which one is your cube?".
- **Flash:** `flashing` in `go()` (`src/app.js`), `flash()` in `src/draw.js`; not while ">>" or Next runs on, and not with reduced motion. Marks are called `'orange'` (drawn pink) and `'cyan'` in the code. Test: `build/preview.py DIR`, then `tools/beginner-3x3/app_test/flash_look.cjs DIR OUTDIR`.
- **Before you ask the QA, run every step of `.github/workflows/beginner-3x3-app.yml`.** 1.19 went red because `hebrew.mjs` wasn't run: a text in `app.js` needs its Hebrew in `src/words.js`, not in a table of its own.
- **`fast.cjs`, Beginner, page 17 to 29:** about 9 s against a limit of 8.9 on this machine, on 1.22 too. The QA leaves the limit for now (2026-12-28). It isn't a fault of 1.23. It has no "live" mode: the first word is a folder for pictures.
- **`qa.py`, three at a time:** `browser.cjs` parts 1 and 3 are cut off at 300 s, and #157 fails under load; each is right when it runs alone.
- A merge with `main`: look for conflict marks (`git grep "^<<<<<<< "`) before the commit.

## Waits for whom
- **#134** (photos with reflections) stays `working` until Boaz has tried his photos again on 1.9 or later. The reader was improved twice (1.6 and 1.9); six faces of his white cube are read right and eight cubes fit them, so the app asks which one. The test says "TO MARK: live-check": don't, before Boaz has tried.
- All other open issues of the app: `live-check`, they wait for Boaz's own look. Only Boaz closes an issue.
- **Open, small:** `test/shine.mjs`, `colours_seen.*`, `uneven.mjs`, `turned.mjs`, `version_look.cjs` are not in `test/qa.py`. `test/` belongs to the QA: offer it, don't just do it.

- **#190** (by hand): `live-check`, waits for Boaz's own look. `src/hand.js` has the sides and the check; the page is `apps/shared/byhand.js`, not changed for us.
- **#189:** the 2x2 app loses a square that was changed at "Is this your cube?" after Back. Told in the issue, with our repair (`follow()`, `reenter()` in `src/app.js`); test: `tools/2x2/app_hand_back.cjs`. The 2x2 app session repairs it, not we.
- **#186:** the box "tested, also on a phone (speed too)" is open: only Boaz can look.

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
- **By hand (#190):** `hand.mjs` (1 s), `hand.cjs` (under a minute), `look_hand.cjs OUTDIR` (pictures). All but the pictures are in `qa.py`.
- `last.cjs` takes more than two minutes: a time limit that is too short looks like a crash of the browser.
- `browser.cjs` is slow: `PART=1..4`, one after the other. Under load a test can complain wrongly: run it again alone before you believe it.

- **Many tests, while the work goes on:** `test/run_one.sh` on a copy, three at a time (its first lines say how). The whole set took 14 minutes.
- **The look:** `cube_look`, `cube_zoom` (specks), `look_cases` (outlines, arrows), `look_beside` (beside the guide's sample; the sample is on `claude/role-3x3-guide`, commit 39405fae, `tools/beginner-3x3/review/look-sample.png`), `frame_time` (compare here with `live`, this machine has no graphics card).

## Tried, and what came out
- **The cube's net (#186, `src/render.js`):** each side is drawn as rings that follow its outline; the black body under it is 0.02 smaller, less than that shows as dark specks at the bows on small screens. Rings must begin 1.5 bevels inside, else flat sides show facets. `fwidth` in the shader gave black dots at edges; it gets the size of a pixel instead. The constant .021 is the sheen of the guide's pictures, measured beside them.
- **Phones may empty every flat canvas in the background (#196):** `again()` in `draw.js` draws all cubes again, `photosBack()` in `app.js` the photos. A new canvas on the page needs the same, and a line in `picture_lost.cjs`.
- **#182:** `leaving` in `src/app.js`: Next again calls `go(at + 1)`, also after Pause with the voice on. Two taps where the next page has no turn are two pages: the QA wants it so, as in the bandaged app.
- **The tests take long:** `comments.cjs` about 12 minutes beside others, `hebrew_page.cjs` 4, `first.cjs` 5. Run them in the background, at most three at a time; 51 and 157 fail when the machine is overloaded, so run them again alone.
- **A line in `src/notes.js`** must fit one line on 320 px: about 32 letters. `apps/shared/test/menu.cjs beginner-3x3` says it.
- **Photo reader, dark, warm and shiny light:** a complete search over the colours, other orders of the centres, a rule for red against orange, and two limits (750 and 450): a cube that fits badly is called a misfit, not shown. In the trials no wrong cube in 91 readings, 2 of 39 in the harder ones. Not tested: real photos in dark or warm light, only changed ones.
- With very warm photos 24 cubes can fit: then 16 small pictures come on one screen.
- **#157:** Next during the talk plays the turns without the sentences, then goes on (`leaving` and `hurry` in `src/app.js`).
- A merge with `main` can conflict in `src/version.js`: look at `git status` before you call the merge done, and that no test of QA is lost.

- **By hand, "Hold your cube as in the picture":** also when "Next side" goes from side 6 to side 1. The QA wants it left so (2026-12-27): naming the colours there needs a setting in `byhand.js` and a new 2x2 version.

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
