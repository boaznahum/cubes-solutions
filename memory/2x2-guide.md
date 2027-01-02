Saved 2027-01-02 09:53 UTC, commit e190242a6

**Nothing in work. The 2x2 guide is finished; nothing of it is outside `main`.** For Boaz to look at: #285, #287, #219 (live since 2 January 2027, `e3358a093`), #215 (the logo).

**Plan lines 14 to 16, live:** the number pictures `times-round`, `times-twist` (numbers from `times_round`, `times_twist` in `model.py`, checked there); larger small words in the pictures with two cubes; 15 links into the app. On both sheets the number picture replaces "once" and "twice" (both together: two pages). The choices and why: `tools/2x2/PLAN.md`.

**Waits for the QA, line 18:** the links once more on app 2.0: `node tools/2x2/app_cases.mjs` (each opens the case that it names), then `node tools/beginner-3x3/app_links.cjs OUT 2x2` (in a browser). A link is wrong: `tools/2x2/app_examples.mjs` lists which ready cube shows which case; the links are in `index.html`, inside `figcaption`.

**The app reads the live page,** but not what stands inside `<figure>`: pictures, captions and links there need no new app. A changed word outside, in Steps 1 to 3 or Advanced, or a changed mark: the App and one push together.

**Pictures:** only arrows, outlines or words changed, or a cube moved: `python3 -B tools/2x2/real3d_guide.py --keep-cubes NAME.svg ...`, seconds, no Blender; it can't see changed stickers. New cubes: without it (`pip install bpy scikit-image`; 10 to 75 s a cube). Never `figures.py` alone. Then a new `?v=` in both HTML files; black-and-white: `V` in `tools/2x2/bw_sheet.py`, and run that.

**Checking:** the list at the end of HOW-TO-MAKE-A-GUIDE.md, also `tools/line-breaks.js 2x2`, `tools/2x2/marks.py --check`, `tools/pictures-sharp.cjs 2x2`, `tools/buttons-check.js`, `tools/logo/look.cjs OUTDIR 2x2`, `apps/2x2/test/page.mjs`, `link.mjs`, `tools/2x2/app_cases.mjs`. Side by side about a minute, but `tools/app-versions-test.cjs` alone: beside eight others it failed once. `tools/scratch-scripts-check.py` waits for input: `echo '{}' |` before it. Live: `cmp` the site's files with git, then `tools/2x2/live.js OUTDIR guides/2x2`. Not tried: a real phone, paper.

**Decided earlier, don't bring up again:** the order of 2c, 2d, 2e (Boaz: "at end you explain how to roate so it is ok"); his logo C4, never the plain-colour B. Step 2: one corner first, at the top front right, then count the other three. Shadow faces, not folded-out sides. Rubik's sequence stays the advanced one. Arrows on cubes purple with a white edge; the arrow between two cubes blue; black on the black-and-white sheet.

**A new container can be a shallow clone:** merge says "unrelated histories": `git fetch --unshallow origin main claude/role-2x2-guide`, then merge, then read the rules.
