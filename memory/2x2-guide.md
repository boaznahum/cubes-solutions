Saved 2026-12-27 20:48 UTC, commit 1c914035

**Everything of the guide is live since 2026-12-27, 20:12 UTC, `bb5aa721` on `main`:** Boaz's shorter Step 2 (#197), shadow faces in place of folded-out sides (#198), "Why it works" (`#why`), both cheat sheets. Compared with the site byte for byte. Nothing is in work.

**What Boaz decided (2026-12-27):** Step 2: one corner in its place, best at the front right or beside it, held at the top front right; count the other three: all: Step 3; none: the cycle once or twice; only one: parity, cycle U2 cycle U', count again. "Guide should use shadow faces and not folded". "Add this explanation to the guide" (why none is a circle and one a swap). "Push it live when the app is ready": done. Rubik's sequence stays the advanced one. Longer than before: 16.0 turns on average in Step 2, at most 35 (before 13.2 and 20); Boaz was told.

**Open:** #164, #165, #169, #170, #187, #197, #198: only Boaz closes. **The English videos (#167) show the old Step 2,** and `tools/2x2/video/make.py` still names the pictures `beside` and `across`, which are gone: it waits for Boaz's answer about the videos.

**The app reads the live page:** a changed word in Steps 1 to 3 or Advanced, or a changed mark (`tools/2x2/marks.py`, 9: `places` and `places-parity`, both at UFR, `places-swap`, ...), needs the App, and both go live in one push. `node apps/2x2/test/page.mjs` tells. Pictures and captions, `#why`, Contents: not read by the app; the Guide pushes those itself after the QA's yes: merge `origin/main`, then `git push origin HEAD:main`.

**Pictures:** `tools/2x2/flat.py OUTDIR` draws Step 2 flat in a second for the layout; then `python3 -B tools/2x2/real3d_guide.py NAME.svg ...` in the background (needs `pip install bpy pillow numpy scikit-image`; a cube with two shadow faces 25 to 75 s; files are copied only at the very end; two at the same time go well). Then `?v=` in both HTML files (new ones `1227h`) and `V` in `tools/2x2/bw_sheet.py`, and run that. `side_by_side.cjs`, `part.cjs`, `sheets.sh` to look. The look is `look.json`, also for app and videos.

**Checking** (`export NODE_PATH=$(npm root -g)`): `model.py` in `guides/2x2` (about 30 s), `tools/guide-check.py`, `tools/guide-rules-check.py 2x2`, `tools/contents-links.js` (tall pictures need a Contents link between them), `tools/cheat-sheet-fit.js 2x2`, `tools/line-breaks.js 2x2`, `tools/2x2/marks.py --check`, `tools/pictures-sharp.cjs 2x2`; after a push `tools/2x2/live.js OUTDIR guides/2x2`. Preview: `tools/guide-preview.py`, pushed from a worktree of `origin/main`, only `preview/2x2/`. Not tried: a real phone, a real printer.

**After an answer of Boaz:**
- **The English videos (#167), "make Step 2 again":** it is the Video's work; the story is README, "Step 2", and the page 2b to 2e. The Guide only gives new pictures if asked (`hold`, `count-1` to `-3`, `cycle-1/-2`, `parity-1/-2`). "Leave them": nothing for the Guide.
- **The try on a real phone (#174):** the App's work, nothing for the Guide.
- **A changed word in Step 2 after Boaz has read it (#197):** tell the QA first; the App must follow, one push.
- **A picture (#198):** the Guide alone, then the QA's yes.
Last on `main` from here: `1c914035`, three test tools of the QA in `tools/2x2/qa/`.
