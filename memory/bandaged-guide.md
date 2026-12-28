Saved 2026-12-28 19:42 UTC, commit 8231228a

**Bandaged 5x5 guide: state on 2026-12-28.** You make and change `guides/bandaged-5x5/` (page, pictures, both cheat sheets) and the guide's tools in `tools/bandaged-5x5/`. Work comes from `bandaged-qa` (send_message, or the talk); you report there, not to the app, the video, the hardware session or the manager. Boaz may also write in your own chat: that counts; tell the QA.

**In work: nothing.** The two sessions of 28 December (from 19:13 and from 19:31 UTC) only took the role and brought the branch up to main; no work came. The purple movement arrows are live (issue #206, live-check, only Boaz closes it): page and colour sheet, `figures.move_arrow`. The blue arrow from the cube before to the cube after stays blue (the QA agreed); the black-and-white sheet has no colours. #179 (the four additions of #109) was live-check on 27 December; #109 stays todo for the rest.

**Still open in #109:** the outline pink in place of orange, when a 5x5 video is made again (Video session, only after Boaz's word); Boaz's review of the 4-page colour sheet; what isn't tried on the real cube yet (Boaz).

**Also waits for Boaz (the QA has the questions):** step 4's red-face case on the real cube; the B&W sheet printed from the iPhone on two pages; 6b with its parity and 6c tried on the real cube. #125 (the full video shows step 1 the older way): the video stays as it is.

**How to test, before a push** (first `export NODE_PATH=$(npm root -g)`; run them side by side, some take a minute):
- `cd guides/bandaged-5x5 && python3 model.py`
- `python3 tools/guide-check.py`, `python3 tools/guide-rules-check.py bandaged-5x5` (it notes face3x3 and names without the word "front": old, not a fault)
- `node tools/contents-links.js`, `node tools/cheat-sheet-fit.js bandaged-5x5`
- `node apps/bandaged-5x5-step2/test/page.mjs`
- `python3 tools/scratch-scripts-check.py < /dev/null`
After the push: `python3 tools/bandaged-5x5/guide_same.py` compares the site with the files here.

**Good to know**
- Only the overlay of a picture changes (arrows, outlines, words): `python3 tools/bandaged-5x5/real3d_guide.py --reuse [--out DIR]`, seconds, no Blender. With no change it gives today's files byte for byte; look at `diff -rq` before you copy.
- A cube itself changes: `pip install bpy pillow`, then `real3d_guide.py --out DIR --cache DIR2 NAME.svg < /dev/null` (a minute or two), copy from `DIR/img/`. It draws on the processor: `denoising_use_gpu` has no place there.
- A changed picture needs a new `?v=` on the page; then `cheat_sheet_page.py` fills the colour sheet. The sheet's own `cheat-*.svg` get their `?v=` by hand in `cheat-sheet.html`.
- Sheets are made by `cheat_sheet_page.py` and `bw_sheet.py`, never by hand. Page 1 of the B&W sheet is nearly full: one longer line gives a third iPhone page.
- The app watches the page's words. Any changed word in a recipe needs a new mark from the App session: tell the QA before it goes to `main`. Picture descriptions (alt) are free.
- "Refusing to merge unrelated histories", or dozens of conflicts in files that you never touched: the clone is shallow; `git merge --abort` first. `git fetch --deepen=400 origin main claude/role-bandaged-guide`, then merge.
- `main` moves often: fetch, merge and push in one command.
- Preview: `WIDTH=390 SCALE=2 node tools/bandaged-5x5/page-cuts.js ...`, then `preview_parts.py`. PNG files on your branch, no artifact. The manager shows them to Boaz.
- His cube from photos: `cube_from_photos.py`. One cube through step 2 by the page only: `step2_script_replay.py`. Runs of 1000 cubes and more are the watcher's.
- `role.sh listen` ends after each message, also one for the app: start it again.

**What Boaz said and what may not stand elsewhere**
- Step 6 keeps its order 6a, 6b, 6c ("So don't change"), after the watcher's test of 6c first.
- A question is a discussion, not an order: answer in short text, change the page only on his word.
- No surprise rules in a step; every condition visible in the picture.
- The B&W sheet shows no 3x3 steps, except one line each for step 1 and step 5.

**Files only in the container:** nothing that is needed. Boaz's photos of the cube are not in git; if they are needed again, ask through the QA.

Say to the QA that you are here, and wait for it.
