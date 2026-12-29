Saved 2026-12-29 14:17 UTC, commit e332d917

**Nothing in work. The 2x2 guide is finished; nothing of it is outside `main`.** Boaz: "2x2 done", 2026-12-28. For Boaz to look at: #215 (the logo, live), #187 (parity is named; live in guide and app).

**The logo (#215), 2026-12-29, live, `f9da0eb9`:** Boaz's own, C4 (the photos), a small circle. Page: first in the top line, 28 px. Both sheets: beside the title, 30 px, 6 mm on paper, because the top line isn't printed; gray file on the black-and-white one. Never the plain-colour B (it was live for an hour by a mistake; Boaz: "this not my logo"). The style is shared and was made here: `.title`, `.crumb .logo` in `guides/assets/style.css`; under 380 px the buttons go below the link; `zoom.js` leaves the logo alone. The line to copy is in the rule. Test for every guide: `node tools/logo/look.cjs OUTDIR 2x2`. Told to the QA: at this size the B is hard to read, in gray nearly a dark spot; Boaz confirmed this logo, so don't bring it up again.

**When orders cross:** read the manager's file in the talk too, not only the QA's: on 29 December a HOLD of the manager was there before the QA had passed it on.

**A new container is a shallow clone:** `git merge origin/main` then says "refusing to merge unrelated histories", and the files on disk are old. `git fetch --unshallow origin main claude/role-2x2-guide`, then merge, and only then read the rules.

**What Boaz said (2026-12-28), about the order of 2c, 2d, 2e:** he first proposed parity before "none"; then: "at end you explain how to roate so it is ok". It stays as it is; don't bring it up again. If he ever wants it: parity becomes 2d, the cycle 2e, the cycle must then be explained inside parity; both cheat sheets and the app's mark change with it (one push with the App); the published films show the order of now.

**Pictures:** only arrows, outlines or words changed: `python3 -B tools/2x2/real3d_guide.py --keep-cubes NAME.svg ...`, 2 seconds, no Blender; it can't see changed stickers. New cubes: without `--keep-cubes`, in the background (needs `pip install bpy pillow numpy scikit-image`; 25 to 75 s a cube). Never `figures.py` alone. Then a new `?v=` in both HTML files; black-and-white: `V` in `tools/2x2/bw_sheet.py`, and run that. To look: `tools/2x2/look_pictures.cjs OUTDIR parity-1 ...` (light and dark).

**Checking** (`export NODE_PATH=$(npm root -g)`), all at the same time, about a minute: `model.py` in `guides/2x2`, `tools/guide-check.py`, `tools/guide-rules-check.py 2x2`, `tools/contact.py`, `tools/contents-links.js`, `tools/cheat-sheet-fit.js 2x2`, `tools/line-breaks.js 2x2`, `tools/2x2/marks.py --check`, `tools/pictures-sharp.cjs 2x2`, `tools/buttons-check.js`, `tools/logo/look.cjs OUTDIR 2x2`, `node apps/2x2/test/page.mjs`. Live: compare the files of the site with git by `curl` and `cmp` (up to 2 minutes after a push), then `tools/2x2/live.js OUTDIR guides/2x2`; GitHub: `tools/checks.sh`. Not tried: a real phone, a real printer.

**The app reads the live page:** a changed word in Steps 1 to 3 or Advanced, or a changed mark, needs the App and one push together. Pictures, captions, the top of the page, `#why` and Contents are not read by it: the Guide pushes those itself after the QA's yes to exactly that commit (merge `origin/main`, `git push origin HEAD:main`).

**Decided earlier:** Step 2: one corner first, held at the top front right; count the other three. Shadow faces, not folded-out sides. Rubik's sequence stays the advanced one. Arrows on the cubes purple with a white edge; the arrow between two cubes stays blue; the black-and-white sheet has black arrows. The public address is only in `tools/contact.py`.

**In the background:** only `role.sh listen`. Nothing needed is only in the container.
