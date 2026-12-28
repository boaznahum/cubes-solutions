Saved 2026-12-28 19:42 UTC, commit 8231228a

**In work: nothing.** No unfinished work, nothing missing on `main`. The session of 28 Dec, 19:14 UTC got no job: it only took the role and was shut down on Boaz's word.

**Last job, done and live: #205** (28 Dec): the movement arrows of the Skewb guide are purple `#8f35e6` with a white edge `#ffffff`, as in the apps. Changed: four `move-*.svg`, `sledge-steps.svg`, the three players (`anim.js`). The before→after arrows (`move_arrow`) stay blue. The cheat sheets didn't change. The QA said: add no new arrows. On main as 89173777. Looked at live at 390 px; not on a real phone.

**Waiting**
- Boaz's look (`live-check`): #205, #153, #133, #130. Only Boaz closes them.
- The link to the app at the top of the guide (as in the other guides, #31): only when "Under construction" goes away, on the manager's word, through the QA. Boaz wants the link ("later we'll add a link to the application").
- #113 (what is still missing) is closed; small things come from the QA. Nobody has solved a real Skewb from the page yet.

**Next step:** none; wait for a job from skewb-qa. Look up its id first (`role.sh list skewb`): the QAs are restarted often. The label of the issues is `skewb-guide`.

**The pictures**
- `guides/skewb/README.md`, "Realistic pictures". Run `tools/skewb/real3d_guide.py`, NOT `figures.py`: figures.py alone would put the old drawn pictures back.
- What a new drawing changes: draw with `--out DIR`, then `python3 -B tools/skewb/drawn-changes.py DIR [--copy]`; it ignores Blender's pixel noise.
- A new container needs `pip install bpy pillow`; wait until pip has ended before `import bpy` (bus error otherwise). Finished Blender pictures are in `/tmp/skewb-real`, only in the container; without them everything takes about 3 minutes on 4 cores: in the background.
- "top" in `hold.svg` is always black, also on the dark page.
- After a change of pictures: a new `?v=` in the page (now `1228p` on the five pictures and anim.js).

**How to test, side by side**
- `python3 guides/skewb/model.py`, `python3 tools/skewb/figures-same.py`, `python3 tools/skewb/marks.py --check` (the app's `data-case` marks in the page).
- `guide-check.py`, `guide-rules-check.py skewb`, `contents-links.js`, `player-test.js`, `cheat-sheet-fit.js skewb`, and the list at the end of `HOW-TO-MAKE-A-GUIDE.md`.
- After a push: the live page and the cheat sheets at 390 px, light and dark. The site needs a minute or two: a difference in the first minute can be the update.

**What didn't work**
- `git merge origin/main`: "unrelated histories" in a new container is the shallow clone: `git fetch --unshallow --filter=blob:none origin main claude/role-skewb-guide`.
- The camera aimed at the middle of the cube: the floating faces were off-centre. It aims at the middle of the face.
- The thin line inside the field gave a double line: `G.shrink` is 0.995 for the realistic pictures.
- WebP method 6 and packing twice were slow: each picture is packed once, method 4.

**Notation:** `R'` Right down, `R` Right up, `L` Left down, `L'` Left up. Turns of the whole Skewb only in words.

**What Boaz said:** the guide is okay, start with the app; the realistic pictures: "you don't need to show me. Just publish it" (that was for those pictures, not for later changes). "Too many questions."

**Running:** only `role.sh listen` (ends by itself after 110 minutes with "run it again": that is normal). No scheduled tasks.
