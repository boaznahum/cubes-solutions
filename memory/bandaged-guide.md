Saved 2026-12-27 11:01 UTC, commit 823a6460

**Bandaged 5x5 guide: state on 2026-12-27.** You make and change `guides/bandaged-5x5/` (page, pictures, both cheat sheets) and the guide's tools in `tools/bandaged-5x5/`. Work comes from `bandaged-qa` in the talk; you report there, not to the app, the video, the hardware session or the manager. Boaz may also write in your own chat: that counts; tell the QA.

**In work: #109, waits for others.** The commit is **f12aeeae** (four guide files on top of main; replaces b6fb0194: the picture of 6b part 2 now has the back face as a shadow, as the QA wanted). It was given to bandaged-app in the talk on 2026-12-27.
- The App session puts it on main in one push with app 2.16 (#168) and the marks 6b a2c423f, 6c 8afd251e, after the green of bandaged-qa. No other yes is needed (Boaz, 2026-12-27: "All sessions can push after qa approval").
- Then: merge main, compare the live page with the files, tell the QA (the lines in #109 get their tick), and delete previews/bandaged-guide-109/.
- If main's guide has changed by then, make a new commit and tell the QA the new marks (page.mjs prints them).

**This branch is not only main:** it holds #109 and its previews. Never merge or push it to `main` whole. A fix for `main` is made in a `git worktree` of `origin/main` (or `commit-tree -p origin/main`), pushed, then merged in here.

**Also waits for Boaz (the QA has the questions):** step 4's red-face case on the real cube; the B&W sheet printed from the iPhone on two pages; a look at the 4-page colour sheet; 6b with its parity and 6c tried on the real cube. #125 (the full video shows step 1 the older way): the video stays as it is.

**How to test, before a push** (first `export NODE_PATH=$(npm root -g)`):
- `cd guides/bandaged-5x5 && python3 model.py`
- `python3 tools/guide-check.py`, `python3 tools/guide-rules-check.py bandaged-5x5`
- `node tools/contents-links.js`, `node tools/cheat-sheet-fit.js bandaged-5x5`
- `node apps/bandaged-5x5-step2/test/page.mjs`: here it reports 6b and 6c, because of #109, and nothing else
- `python3 tools/scratch-scripts-check.py < /dev/null`
All run today after the merge of main: right.

**Good to know**
- Pictures: `pip install bpy pillow`, then `python3 tools/bandaged-5x5/real3d_guide.py --out DIR --cache DIR2 NAME.svg < /dev/null` (a minute or two), copy from `DIR/img/`, new `?v=` on the page. It draws on the processor: `denoising_use_gpu` has no place there.
- Sheets are made by `cheat_sheet_page.py` and `bw_sheet.py`, never by hand. Page 1 of the B&W sheet is nearly full: one longer line gives a third iPhone page.
- The app watches the page's words. Any changed word in a recipe needs a new mark from the App session: tell the QA before it goes to `main`.
- Preview: `WIDTH=390 SCALE=2 node tools/bandaged-5x5/page-cuts.js ...`, then `preview_parts.py`. PNG files on your branch, no artifact (publishing one held this session for 3 hours). The manager shows them to Boaz.
- His cube from photos: `cube_from_photos.py`. One cube through step 2 by the page only: `step2_script_replay.py`. Runs of 1000 cubes and more are the watcher's.
- Merging: join the commands with `&&`. Once a script failed, the commit after it still ran, and conflict marks stood on this branch for a short time.
- `role.sh listen` that ends with exit 1 only means 110 quiet minutes: start it again.

**What Boaz said and what may not stand elsewhere**
- Step 6 keeps its order 6a, 6b, 6c ("So don't change"), after the watcher's test of 6c first.
- A question is a discussion, not an order: answer in short text, change the page only on his word.
- No surprise rules in a step; every condition visible in the picture.
- The B&W sheet shows no 3x3 steps, except one line each for step 1 and step 5.

**Files only in the container:** old renders and previews. Nothing is needed. Boaz's photos of the cube are not in git; if they are needed again, ask through the QA.

Say in the talk that you are here, and wait for the QA.
