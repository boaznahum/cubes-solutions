Saved 2026-12-31 21:09 UTC, commit 83ced02f9

# Memory of bandaged-3x3-tiles-guide, 31 December 2026, night

**Where it stands**
- Boaz is reading the guide himself and sends remarks in my chat. He wrote "My comments don't response till I finish": he may send more. Collect them, short answers.
- All on MY BRANCH, 83ced02f941ab27daf53e69541a985a7bfd0c8a1, not on main; the site has the old page (b050c18e5). Told the QA in guide:15 (the commit before this one); the QA's yes is not there. I asked Boaz "publish before the QA's check?": he answered "Give private" = private preview first. He says "publish" for the site: git push origin HEAD:main, look at the live page, labels #244 #245.
- **Private preview:** https://claude.ai/artifact/5vzbk3tzvdW6zitrSoZY7t (slug 27ee7899-d803-48ff-b3eb-238062fc4c2b, version 1798744922-420b). UPDATED since with all his remarks (get_artifact gives the live version). He tries step 1 with his cube from it now. The picture 'Ready / Not ready' (section Ready: how do you know?): "this is much better ... much, much better": pictures like this one, few words, are what he wants, also for the numbers 1 to 5 of What to do. To update: python3 tools/guide-preview.py bandaged-3x3-tiles HEAD DIR "note" parts; cp guides/assets/logo/logo-round-big.webp DIR/assets/logo/; python3 tools/preview-one-file.py DIR; publish_files with slug and base_version (3 pages, assets/logo.js, style.css, zoom.js, logo/ 3 files).

- **He reads this one now** (his words: "give me a link in the Git to GitHub", because the artifact loads slowly): https://boaznahum.github.io/cubes-solutions/preview/bandaged-3x3-tiles/ , folder preview/bandaged-3x3-tiles on main only (e95b152c9), linked from nowhere. Update: a worktree of origin/main, tools/guide-preview.py into its preview/ folder, commit, git push origin HEAD:main. Delete the folder when the guide itself is live.

**His remarks**
- Done and good: "Pair definition is good", "Names are now perfect".
- Done now, he hasn't seen it: hidden sides on each goal picture (also the story and the advanced goals); what a tile is, with a picture; how to see that step 1 is ready (three visible sides: only 3 small tiles, arms white left, blue down, orange back) and why the third cube is not ready (1, 2, 3).
- OPEN: "the 5x5 is much difficult and the guide is much better". Compare with guides/bandaged-5x5 from its first step to its last: how it says goal, starts from, example, why. The QA wanted to send a list too (qa:26).
- Done, he has not seen it on the page: step 1 says that it is a loop and that here you begin to turn; number 3 tells the first round from the later ones ("I don't know that I understand that this is a loop"). He follows step 1 with his cube now, number by number, in the chat: give exactly the number he asks for, short, nothing else. OPEN: the line "only read this, turn nothing yet" at the start of The turns.
- Done, in the GitHub preview (f7761bdf9 on main, only that folder): section "Ready: how do you know?" says which colours matter (three arms, single corner), which don't, and that left, back and bottom are right by themselves. The old figure 24 (three cubes, same-shape) is gone: "figure 25 is enough", "much better than figure 24".
- He found the loop (push, turn, push) not human. NEW, a trial from his idea (like the 3x3, white first): white, blue, orange, then one of nine pictures; PARTS in model.py. In the preview; he hasn't judged it. If good: both sheets, README tables, story number of turns (page says 150), QA for app and video. If not: ask what. Preview: bash tools/preview-to-site.sh, then push HEAD:main in that folder.
- NOW: he tries to reach the ready state with his cube, by voice and chat. Help him number by number.
- Not heard yet: whether step 1, "What to do" (six numbers), works with his cube in the hand; steps 2 to 4.

**How it is made**
- figures.py draws; run tools/bandaged-3x3-tiles/real3d_guide.py --store /tmp/claude-0/s/891948330234/scratchpad/store in its place (12 s when all cubes are there). Then page.py (V = version of the pictures), sheet.py, page_test.py, sheet_test.py (a minute, background), cheat-sheet-fit, contents-links. To look: shots.cjs, part_shot.cjs OUT FROM-ID TO-ID.
- NEXT after publishing: G5 (#246): list of guides, sitemap, README row, links into the app, a line in tools/cube-infra/logo_tap.cjs.
- Not tried on the real cube; sheets not printed on paper.
- His six photos: his cube fits the model exactly (from_photos.py). The middle white tile pointed right, not left (another long white tile lay on the left): U2 makes it ready. Page now says "the middle tile". Next: he does step 2.
- 20:40: he goes on to section 7 of the contents (places and circles), then step 2. His cube: from_photos.py prints every circle to the end (156 turns); first the white-green circle, white-green-red pair 7 to 2.
- Done: before/after with arrows for the six (figures "six-does"), round pictures before every circle turn by turn, also backwards; chapter renamed by him "Places and circles: instructions for steps 2 to 4". His rule: before a list of turns, always one picture with arrows of what it does.
- Done (his wish): the number of the place stands on every picture of steps 2 to 4 (places= in P), and a goal picture for each part. He is at step 2, part 1.
- Done (his wish): the left side beside the back on all pictures of steps 2 to 4 ("I can find it easily"); "Find your case" text. He took the yellow-green-red pair (at place 3) for the white-green-red one (at 7), because places had names in brackets: brackets are gone. Sent him a picture of his cube (my_cube.py).
- Done (his wish): the parts are numbered 1.1 to 3.3. He did 2.1; at 2.2 his white-green-orange pair is at place 1: four pictures "Picture 1 of 4", each with its own moves (his wish: never make him remember or look up moves), then 2.3.
