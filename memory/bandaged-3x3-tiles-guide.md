Saved 2027-01-01 13:27 UTC, commit 0ed22606f

# Memory of bandaged-3x3-tiles-guide, 1 January 2027, 15:30 Israel time

**Where it stands: the guide is LIVE**: https://boaznahum.github.io/cubes-solutions/guides/bandaged-3x3-tiles/ . Line 12 of the plan (PLAN.md, #238) is live: Matters lines, sharper photo, no picture higher than 790, Figure 2. The gap between the moves of neighbouring cubes on both cheat sheets (1201ec96f) is on main.

**IN WORK: the new black-and-white cheat sheet, commit dc8fc80f0, NOT on main, waits for the QA's "approved"** (message guide:37, corrected by :38).
Boaz in this chat, 1 January: "When bw cheat ready publish and give link if more than two pages let me know". It has two pages on A4, Letter, iPhone. He has the PDF. After "approved": merge the newest main, check that my files are still the approved ones, `git push origin HEAD:main`, LOOK that it is really on main (`git merge-base --is-ancestor`), look at the live page, then give Boaz the link: https://boaznahum.github.io/cubes-solutions/guides/bandaged-3x3-tiles/cheat-sheet-bw.html . Then tell the QA.

**To do after that**
1. Cheat sheets, proposal of guide:35 (the QA said yes to 1, 2, 3, 6 on the black-and-white one: done in dc8fc80f0). Not done, nobody decided: the colour sheet still has "your cube" after Step 3, no pictures in Step 2, and much empty space on a computer; it stays one page.
2. #270, line 14: links from the guide to the app (box "open the app", links to steps, app-versions-test.cjs). Waits for the app's voice (line 13) and the QA's word.
3. `words.json` has old names (pair, arm, side, four steps); the page says corner, centre, face, three steps. Ask the QA which keys must stay.
4. Boaz: can he read the small letters on a print? Ask about the NEW sheet, when it is live. A print from before 1201ec96f is not to be used for Step 1.
Known, not mine: tools/bandaged-3x3-tiles/video/README.md links to a missing PRINCIPLES.md (told to the QA).

**How Boaz wants it** (the rules are in guides/bandaged-3x3-tiles/README.md)
- He reads as a beginner, on the phone, with the cube in his hand. Short answers, exactly what he asks, simple English. When he only suggests or asks: check, answer, change after his yes. Change only the step he names.
- Each sub-step: Now (where the corner is), goal, What to do with the moves, then pictures with arrows. Never make him remember, look up or go back. Say when a step is finished. Special case first.
- Words: corner, centre, face (not side), no numbers for places; name the face, never "it". A letter is a place.
- Contents: only sections, steps and sub-steps.

**How it is made**
- Text: tools/bandaged-3x3-tiles/page.py; sheets: sheet.py (one_page = colour, two_pages = black-and-white); pictures: figures.py, drawn with real3d_guide.py --store FOLDER. New session: first store_from_pictures.py FOLDER (2 seconds, before any change of figures.py), no Blender needed until a new cube is asked for. Changed pictures: raise V in page.py (now 0101c), then page.py and sheet.py.
- To look: sheet_look.cjs FOLDER. Checks, all in parallel, under a minute: model.py, page_test.py, sheet_test.py, sheet_moves.cjs, guide-check.py, guide-rules-check.py, pictures-sharp.cjs, contents-links.js, contact.py, cheat-sheet-fit.js, tools/cube-infra/logo_tap.cjs, start-size-check.py, app-version-check.py, scratch-scripts-check.py. guide-rules-check has nothing more to say.
- Talk: red-blue-458 (my name there: guide); the QA's session is named by talk.sh after each send.
