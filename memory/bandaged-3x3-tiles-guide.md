Saved 2026-12-31 19:37 UTC, commit a12fc9338

# Memory of bandaged-3x3-tiles-guide, 31 December 2026, night

**Where it stands**
- Boaz is reading the guide himself and sends remarks in my chat. He wrote "My comments don't response till I finish": he may send more. Collect them, short answers.
- All on MY BRANCH, a12fc9338ef0d399a4a75056fc5c89dce61dadc0, not on main; the site has the old page (b050c18e5). Told the QA in guide:15 (the commit before this one); the QA's yes is not there. I asked Boaz "publish before the QA's check?": he answered "Give private" = private preview first. He says "publish" for the site: git push origin HEAD:main, look at the live page, labels #244 #245.
- **Private preview:** https://claude.ai/artifact/5vzbk3tzvdW6zitrSoZY7t (slug 27ee7899-d803-48ff-b3eb-238062fc4c2b, version 1798744922-420b). It has the state BEFORE his last remarks: not updated, because a new version reloads the page he is reading. Update when he is done: python3 tools/guide-preview.py bandaged-3x3-tiles HEAD DIR "note" parts; cp guides/assets/logo/logo-round-big.webp DIR/assets/logo/; python3 tools/preview-one-file.py DIR; publish_files with slug and base_version (3 pages, assets/logo.js, style.css, zoom.js, logo/ 3 files).

**His remarks**
- Done and good: "Pair definition is good", "Names are now perfect".
- Done now, he hasn't seen it: hidden sides on each goal picture (also the story and the advanced goals); what a tile is, with a picture; how to see that step 1 is ready (three visible sides: only 3 small tiles, arms white left, blue down, orange back) and why the third cube is not ready (1, 2, 3).
- OPEN: "the 5x5 is much difficult and the guide is much better". Compare with guides/bandaged-5x5 from its first step to its last: how it says goal, starts from, example, why. The QA wanted to send a list too (qa:26).
- OPEN: "What to do , do we start with step 1 or step before it is the turn of face ?" I answered: solving starts at step 1; the chapters before it (parts, turns) are only to read. The page must say so itself: a line at the start of "The turns" ("only read this, turn nothing yet") and at the start of step 1 ("Here you begin to turn"), and perhaps the same in the contents.
- Not heard yet: whether step 1, "What to do" (six numbers), works with his cube in the hand; steps 2 to 4.

**How it is made**
- figures.py draws; run tools/bandaged-3x3-tiles/real3d_guide.py --store /tmp/claude-0/s/891948330234/scratchpad/store in its place (12 s when all cubes are there). Then page.py (V = version of the pictures), sheet.py, page_test.py, sheet_test.py (a minute, background), cheat-sheet-fit, contents-links. To look: shots.cjs, part_shot.cjs OUT FROM-ID TO-ID.
- Possible: one list for all arms in place of four (one_list.py), 17 turns in place of 12; not offered to him yet.
- NEXT after publishing: G5 (#246): list of guides, sitemap, README row, links into the app, a line in tools/cube-infra/logo_tap.cjs.
- Not tried on the real cube; sheets not printed on paper.
