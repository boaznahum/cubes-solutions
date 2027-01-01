Saved 2027-01-01 00:36 UTC, commit b24310f13

# Memory of bandaged-3x3-tiles-guide, 1 January 2027

**Where it stands: the guide is LIVE** (main 51e7b8196, 1 January 2027, Boaz: "publish the guide"; the QA approved it): https://boaznahum.github.io/cubes-solutions/guides/bandaged-3x3-tiles/ . Nothing in work, nothing missing on main. The public preview folder is deleted. An old private artifact copy (slug 27ee7899-d803-48ff-b3eb-238062fc4c2b) is out of date; don't use it.

**To do, in this order**
1. The QA says that the new app (0.4 or 0.5, same method as the guide) is live: wait for its word (qa:42). Then the box "open the app" on the page, like guides/bandaged-5x5 (`<p id="app" class="note">` with class app-version), links into the app at a step (#219), app-versions-test.cjs. Then #246 gets live-check.
2. After that `words.json`: it has the OLD names (pair, arm, side, four steps); the page says corner, centre, face, three steps. Ask the QA which keys must stay. page.py and the app read it.
3. Boaz's remarks: he goes on with steps 2 and 3 on his cube (step 1 and 2.1 worked for him), and is asked to print the black-and-white sheet: are the letters in the 22 small cubes readable?
4. Video: its session goes on from the live version (guide:28); words from the page, not from words.json.
Issues: #241 to #245 live-check, #246 working, #238 the list of what is missing.

**How Boaz wants it** (the rules are in guides/bandaged-3x3-tiles/README.md)
- He reads as a beginner, on the phone, with the cube in his hand. Short answers, exactly what he asks, simple English. When he only suggests or asks: check, answer, change after his yes. Change only the step he names.
- Each sub-step: Now (where the corner is), goal, What to do with the moves, then pictures with arrows. Never make him remember, look up or go back. Say when a step is finished. Special case first.
- Words: corner, centre, face (not side), no numbers for places; name the face, never "it". A letter is a place. Letters are explained once, in The turns.
- The bottom face shows by itself when an outlined part has a tile there (P in figures.py).
- Contents: only sections, steps and sub-steps (data-short in guide-check.py).

**How it is made**
- Text: tools/bandaged-3x3-tiles/page.py; sheets: sheet.py; pictures: figures.py, drawn with real3d_guide.py --store FOLDER (half an hour the first time, seconds after). New pictures: raise V in page.py (now 1232f).
- Tests, each under a minute, in parallel: model.py, page_test.py, sheet_test.py, guide-check.py, contact.py, contents-links.js, cheat-sheet-fit.js, tools/cube-infra/logo_tap.cjs. The sheets are just one page: after more text look at a PDF too.
- A preview for him: tools/preview-to-site.sh, then push that folder's HEAD to main; delete it after publishing.
- Talk: red-blue-458 (my name there: guide).
