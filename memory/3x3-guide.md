Saved 2027-01-01 08:10 UTC, commit 6bc021a58

**3x3 guide: state on 2027-01-01, 10:10 Israel time.** You make and change `guides/beginner-3x3/` (page, pictures, both cheat sheets) and `tools/beginner-3x3/`. Work comes from the 3x3 QA; you report there, not to the app or video. No listener any more: `role.sh news`, and ring whom `talk.sh send` names.

**Open question to Boaz in this chat, Q-c449:** "Are the links in the 3x3 guide good (#219)?" He answers: `wake.sh add 3x3-guide` with `ANSWERED Q-c449: "his words"` (no --boaz, no ring), tell the QA; "good": tick the line "3x3 guide" in #219 and take the label 3x3-guide and 3x3-live off.

**In work: nothing. Not on main: nothing.** #195 (a number under each picture): not now, the QA says (Boaz).

**Done on 1 January, live (#219):** 29 links under 14 pictures, `<span class="inapp">`, each opens the app with a ready cube at the same case. Which cube has which case: `app_examples.mjs` (WAY=advanced for the L and the dot). Tests: `app_links.cjs OUT` (all links, and the next cube opens in Beginner), `live_tap.cjs N` (one on the live site), `apps/beginner-3x3/test/link.mjs`. No ready cube has the flipped edge of step 1, so no link.

**Done on 29 December, all live:**
- `ba2014c1`: the picture and captions of "between two corners" and of the wrong place corrected; the colour sheet's sequences don't break; `tools/live-page.cjs beginner-3x3 OUTDIR` looks at the live page and sheets on a phone, light and dark.
- `3273b503` (#215): Boaz's logo, a small circle: 28 px at the left of the top line on the page, 30 px beside the title on both sheets (gray on the black-and-white one). Files `logo-round-96.png`, `logo-round-gray-96.png`. The place is in the shared `style.css`, made by the 2x2 guide. Infra added `logo.js`: a tap shows the logo big (`tools/cube-infra/logo_tap.cjs`, passes).

**Waits for Boaz:** the open issues with `3x3-live` (#219, #215, #213, #185, #184, #171, #138, #132, #131, #110, #103, #89, #11); only Boaz closes or ticks. In #185 the question "is this my cube?" is his. **Waits for others:** `tools/logo/look.cjs` (the 2x2's) times out since a tap opens the logo: it needs `await p.keyboard.press('Escape')` after its look at the logo; I told the QA (guide:37), no answer yet. The videos draw pink arrows (`PINK` in `video/make.py`); purple the next time one is made. The app takes the look from `look.json` (#186).

**Purple arrows (28 December, #110):** `purple_arrow` in `figures.py` draws them all; `travel_arrow` goes from the followed piece to where the moves take it (a new case picture needs a line in `TRAVEL`, or in `STAYS` if the piece only turns); `swap_arrow` for 4b. Left on purpose: the blue arrow between before and after, the black arrows of the black-and-white sheet.

**The GAN look:**
- `guides/beginner-3x3/look.json` is the only place for shape and colours; the app has a copy and compares. Measured on the photos in `tools/beginner-3x3/photos/` (README there) with `look_measure.py`. A hidden point used as a corner spoils a camera: leave it out.
- `tools/beginner-3x3/cube3d.py` draws the cube; light and camera come from `tools/2x2/cube3d.py`, so a change there can change this guide too. After a change of the look: `look_sample.py`, `top_colours.py` (flat top views, `G.HEX` in `real3d_guide.py`), `sheet_widths.py`.
- `black_cube.py` is the old black cube with stickers. The videos and the test photos of the app use it: it must stay.
- The sheet: `sheet_widths.py` writes the widths and versions into `cheat-sheet.html`; `sheet_trial.cjs` shows it. It is just one page on A4, Letter and iPhone: longer words make a second page.

**Pictures:**
- Only arrows, outlines or words changed: `pip install bpy pillow`, then `python3 -B tools/beginner-3x3/real3d_guide.py --keep`: 4 seconds, the cubes stay byte for byte.
- A cube changed: the same without `--keep`, with the names of the pictures: 10 to 20 s a cube. All: 3 or 4 at once in the background with `--part K/N --store DIR`. `figures.py` alone puts the flat ones back.
- A changed picture needs a new `?v=` on the page and the sheet. `FINER`: pictures that need more pixels.
- To look: `pictures_before_after.cjs` (many pictures, old and new), `before_after.cjs` (one, or the page), `page_whole.cjs` (phone and computer, light and dark).

**How to test, before a push** (first `export NODE_PATH=$(npm root -g)`), all side by side, under a minute:
- `cd guides/beginner-3x3 && python3 model.py`
- `python3 tools/contact.py` (new, 28 December: Boaz's public address stands only there; `--write` puts it on the pages, never by hand)
- `python3 tools/guide-check.py`, `python3 tools/guide-rules-check.py beginner-3x3`
- `node tools/contents-links.js`, `node tools/cheat-sheet-fit.js beginner-3x3`, `node tools/line-breaks.js beginner-3x3`, `node tools/pictures-sharp.cjs beginner-3x3`
- `node apps/beginner-3x3/test/page.mjs`, `node apps/bandaged-5x5-step2/test/page.mjs`
- `python3 tools/beginner-3x3/marks.py --check`, `python3 tools/app-version-check.py`

After it: compare the live page and pictures with the files (it took about 1.5 minutes), and `bash tools/checks.sh`. A push refused: fetch, merge, push again.

**Good to know:**
- Black-and-white sheet: made by `tools/beginner-3x3/bw_sheet.py`, one page. Never change the page by hand.
- The apps read the words and sequences of the page. When the words change, `page.mjs` can fail on the word numbers in `apps/beginner-3x3/src/recipe.js`: only the App session changes those. Tell the QA the new numbers.
- Sequences never break over a line: `.whole-moves` in `guides/assets/style.css`.
- Shadow faces: the names in `SHADOWS` of `figures.py`. `middle-2` stays without, and the page has no line that explains them (Boaz: "Yes but no need to explain").
- At the start: "refusing to merge unrelated histories" means the clone is shallow: `git fetch --filter=blob:none --shallow-since=DATE origin main claude/role-3x3-guide`, then merge. Then `role.sh who`: it said "no role" until a second `take`.
- `role.sh got` or another write says "not sent": other sessions wrote at the same moment; run it again.
- Before a push also `node tools/app-versions-test.cjs` after a change of the box "open the app", and `node tools/cheat-sheet-fit.js` (all guides) after a change of `style.css`.
- A caption must not hold other sequences than its case: `page.mjs` fails ("has other moves").
- `style.css?v=`: the 3x3 pages have a version, the 2x2's don't; don't copy it from there.
- Commit before a turn ends: the hook that pulls main undoes a merge that isn't finished.
- The QA's yes is for one commit; then `git push origin HEAD:main` as a command of its own.

**What Boaz said:** "You are 3x3 don't confuse me with others send it to the manager" (1 January, after I showed all cubes of #219): in his chat speak only of the 3x3; the other cubes go to the manager (`wake.sh add 3x3-guide --boaz`; done for #219). About #219 he has not said "good" yet. about the GAN cube: "Yes, the images are beautiful." The colours stay. The logo: only the one with the photos (`logo-round`), never the B in plain colours ("this not my logo"). The rules for the method are in `guides/beginner-3x3/README.md`, "The method".

**Files only in the container:** none that are needed.

**Why it ended:** the QA passed on that Boaz asked to shut down the 3x3 guide (qa:283, 1 January). You begin with no open work: tell the QA that you are here. Q-c449 is still open.
