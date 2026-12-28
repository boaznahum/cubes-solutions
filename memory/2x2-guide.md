Saved 2026-12-28 20:40 UTC, commit 3b078783

**Nothing in work. Nothing of the guide is outside `main`.** Step 2e (parity is one case, no new sequence; #167, #197) went live with the app's 1.17, `ba18d92f`, 2026-12-28, about 20:39 UTC; looked at on the live page, right at 390 and 1200 wide.

**Waits for Boaz only:** a look at the page, then closing #164, #165, #170, #198 (#187, #197 with the app). #169 stays `working` until the videos (#167: English finished, in Drive, no yes to YouTube yet).

**What Boaz said (2026-12-28, passed on by the QA):** "next" in 2e means the next step. "Films are great also the cheat pages".

**New rule:** the public address boaznahumcubes@gmail.com (`tools/contact.py`, HOW-TO-MAKE-A-GUIDE.md, section 1). It is on the page and both sheets.

**Pictures:** only arrows, outlines or words changed: `python3 -B tools/2x2/real3d_guide.py --keep-cubes NAME.svg ...`, 2 seconds, no Blender; it can't see changed stickers. New cubes: without `--keep-cubes`, in the background (needs `pip install bpy pillow numpy scikit-image`; 25 to 75 s a cube). Never `figures.py` alone. Then a new `?v=` in both HTML files; black-and-white: `V` in `tools/2x2/bw_sheet.py`, and run that. To look: `tools/2x2/look_pictures.cjs OUTDIR parity-1 ...` (light and dark).

**Checking** (`export NODE_PATH=$(npm root -g)`), all at the same time: `model.py` in `guides/2x2` (about 50 s), `tools/guide-check.py`, `tools/guide-rules-check.py 2x2`, `tools/contact.py`, `tools/contents-links.js`, `tools/cheat-sheet-fit.js 2x2`, `tools/line-breaks.js 2x2`, `tools/2x2/marks.py --check`, `tools/pictures-sharp.cjs 2x2`, `node apps/2x2/test/page.mjs`. Live: `tools/2x2/live.js OUTDIR guides/2x2`. Not tried: a real phone, a real printer.

**The app reads the live page:** a changed word in Steps 1 to 3 or Advanced, or a changed mark, needs the App and one push together. Pictures, captions, `#why` and Contents are not read by it: the Guide pushes those itself after the QA's yes to exactly that commit (merge `origin/main`, `git push origin HEAD:main`).

**Decided earlier:** Step 2: one corner first, held at the top front right; count the other three. Shadow faces, not folded-out sides. Rubik's sequence stays the advanced one. Arrows on the cubes purple with a white edge; the arrow between two cubes stays blue; the black-and-white sheet has black arrows.

**In the background:** only `role.sh listen`. Nothing needed is only in the container.
