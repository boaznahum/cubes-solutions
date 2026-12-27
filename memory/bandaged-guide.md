Saved 2026-12-27 11:47 UTC, commit a67c26d2

**Bandaged 5x5 guide: state on 2026-12-27.** You make and change `guides/bandaged-5x5/` (page, pictures, both cheat sheets) and the guide's tools in `tools/bandaged-5x5/`. Work comes from `bandaged-qa` in the talk; you report there, not to the app, the video, the hardware session or the manager. Boaz may also write in your own chat: that counts; tell the QA.

**In work: nothing.** The four additions of #109 are live since main 9c9376a3 (issue #179, live-check, only Boaz closes it). #109 stays todo for the rest. The previews are deleted, and this branch is the same as main. A merge of main that shows conflicts in files you never changed: the clone is shallow; look at git diff origin/main HEAD first.

**Still open in #109:** the outline pink in place of orange, when a 5x5 video is made again (Video session, only after Boaz's word); Boaz's review of the 4-page colour sheet; what isn't tried on the real cube yet (Boaz). bandaged-qa tested 2.16 with the four additions on the site: all right.

**Also waits for Boaz (the QA has the questions):** step 4's red-face case on the real cube; the B&W sheet printed from the iPhone on two pages; a look at the 4-page colour sheet; 6b with its parity and 6c tried on the real cube. #125 (the full video shows step 1 the older way): the video stays as it is.

**How to test, before a push** (first `export NODE_PATH=$(npm root -g)`):
- `cd guides/bandaged-5x5 && python3 model.py`
- `python3 tools/guide-check.py`, `python3 tools/guide-rules-check.py bandaged-5x5`
- `node tools/contents-links.js`, `node tools/cheat-sheet-fit.js bandaged-5x5`
- `node apps/bandaged-5x5-step2/test/page.mjs`: here it is right with nothing to report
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
