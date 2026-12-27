Saved 2026-12-27 09:24 UTC, commit 6610530

**In work: nothing.** The Skewb guide (story, 4 steps, both cheat sheets) and all its realistic pictures (#130) are on `main` since 2026-12-26 (`b4bf16c`), tested live by the QA. Nothing is unpushed.

**Waiting**
- The link to the app at the top of the guide (as in the other guides, #31): only when "Under construction" goes away, on the manager's word, through the QA. Boaz wants the link ("later we'll add a link to the application").
- #113: small things as they come from the QA.
- The app (1.5 to 1.8, with voice) is the work of `app` and `qa`, not of the guide.

**The pictures**
- `guides/skewb/README.md`, "Realistic pictures". Run `tools/skewb/real3d_guide.py`, NOT `figures.py`: figures.py alone would put the old drawn pictures back.
- A new container needs `pip install bpy pillow`. Finished Blender pictures are kept in `/tmp/skewb-real`, only in the container; without them the 57 are drawn anew in about 2 minutes on 4 cores, the rest takes about 15 seconds.
- Arrows on the Skewb are always dark blue `#1f62c8`, and "top" in `hold.svg` is always black: also on the dark page (QA's repairs).
- After a change of pictures: a new `?v=` in the pages.

**How to test, side by side**
- `python3 guides/skewb/model.py`, `python3 tools/skewb/figures-same.py`, `python3 tools/skewb/marks.py --check` (the app's `data-case` marks in the page).
- `guide-check.py`, `guide-rules-check.py skewb`, `contents-links.js`, `player-test.js`, `cheat-sheet-fit.js skewb`, and the list at the end of `HOW-TO-MAKE-A-GUIDE.md`.
- After a push: the live page and the cheat sheets at 390 px, light and dark.

**What didn't work**
- The camera aimed at the middle of the cube: the floating faces were off-centre. It aims at the middle of the face.
- The thin line inside the field gave a double line: `G.shrink` is 0.995 for the realistic pictures.
- WebP method 6 and packing twice were slow: each picture is packed once, method 4.

**Notation:** `R'` Right down, `R` Right up, `L` Left down, `L'` Left up. Turns of the whole Skewb only in words.

**What Boaz said:** the guide is okay, start with the app; the realistic pictures: "you don't need to show me. Just publish it" (that was for those pictures, not for later changes). "Too many questions."
