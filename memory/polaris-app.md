Saved 2026-12-27 09:24 UTC, commit 8aedb4b

**In work: nothing. The app's cube is stopped by the QA** until Boaz has given a word on the Video session's draft clip ("Full corner turn, draft", with the manager since 2026-12-27 08:20 UTC), and the QA then says "go on" in the talk. The order itself: the plan in issue #154 and `apps/polaris-cube/PLAN.md`.

## What stands (branch claude/role-polaris-app, main merged 2026-12-27)
- `apps/polaris-cube/`: the page with "Under construction", the menu and "About" (from `apps/shared/menu.js`, which has "Made by Boaz Nahum and Claude" now). No cube and no buttons on the page. Nothing of it is on `main`.
- `src/cube.js`: the pieces, all moves with their motion, refuses a turn while a piece stands in the cut. `src/player.js`, `src/pace.js`: Next always plays the turn; fast; pace. `src/guide.js`, `src/shape.js`: written by `build/from_guide.py`, never by hand.
- `src/render.js`: a first live WebGL2 drawing with soft shadows. Not on the page, and made for the OLD shape.
- The QA has seen f352d7b (the still state before the stop), but has not tested it.

## The next steps, after the QA's word
1. Take the newest `real3d.py` of the Guide's branch. The shape on the faces is confirmed: Boaz, about "NEW 4": "yes, this is the shape of my cube". Colours and light are those of 93f9c0df, the inside of da0951c6. The Guide still changes hidden parts for the final clip (light through a hairline, a jagged skirt end, dark lines in the gaps, rim 0.0064 too deep at 24° of the twist): ask the QA which commit is the last one.
2. `from_guide.py --shape` exports only star, corner and leaf. It must also take their children: the skirts (the part under a leaf goes with that leaf) and the thin plates in the hairlines (`fins`, they go with the corner), and the dark inside. `real3d.py` needs `shapely` 2.2.0 and `bpy` now: `pip install shapely==2.2.0 bpy pillow numpy`.
3. Fit the lamps, sky and gloss in `render.js` again: there is a weak fourth light now, coat 0, roughness 0.5.
4. The still cube on the page, push the branch, tell the QA. Then motion. Then the two sequences (star algorithm, elevator) with "<<", Next, ">>", Slow/Normal/Fast and the floating back star.
5. For the QA's test: a function that returns after each step the moves so far and the 38 matrices by piece names; the QA compares with `clip_state_check.py`.
6. Then the files that every app needs (`tools/app-page-check.py` lists them: test/qa.py, comments, site, live, stress, one_voice, update), the row and column in `apps/HOW-TO-MAKE-AN-APP.md`, a GitHub workflow. That check has not been run yet.

## Rules of this order
- `main` only after the QA's word, when the QA has tested the commit on the branch. Then only `apps/polaris-cube/`; the list of apps and the sitemap are the manager's. The flag "Under construction" stays; what isn't there yet has no button.
- Not yet: guiding from a scrambled cube, photos, voice. No solution step that Boaz hasn't approved.
- Don't change `apps/shared` (Cube infra does). No pictures to Boaz from here: they go through the QA.
- Questions go to the QA.

## How to test
In `apps/polaris-cube`: `node test/player.mjs`, `python3 test/rests.py`, `node test/page.cjs [OUT_DIR]` (all pass after the merge of main), `node test/look.cjs STILLS_DIR OUT.png` (beside stills of the clip), `python3 build/from_guide.py --check`. Fetch the Guide's branch `claude/gallant-babbage-8ik2si` and the Video's `claude/polaris-video` first, or their role branches if they are newer: `from_guide.py` names the old ones.

## What didn't work
- `look.cjs`: its "outline" number means nothing, because the stills have a filled background. The mean difference was 10 to 13 of 255, ours a little darker (old shape).
- `python3 build/from_guide.py --check` was last right against the old shape; with the new one it will say "not up to date".
- `gh pr`, `gh issue` don't work here: only `gh api`.
- A test script left in the scratch folder stops the session at its end: it belongs in `test/`.

## Not said elsewhere by Boaz
Nothing: Boaz never wrote in this session's chat.
