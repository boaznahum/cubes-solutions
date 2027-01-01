Saved 2027-01-01 22:12 UTC, commit db4550183

# Memory of bandaged-3x3-tiles-guide, 1 January 2027, late evening Israel time

**Live now** (main b23ff5e5f, 1 January): the NEW story in the guide and both cheat sheets. Boaz: "Publish and give me link I want to read in browser". He got the links with ?new=3; next time a higher number (his browser keeps old pages). He is reading it: wait for his comments.
**His order** "Tell qa ti fix the app and the video": given to the QA in guide:52, with the list of changes.

**Also live** (cbb1af75a): the number pictures on both cheat sheets; he got links with ?new=4. Nothing of mine is open. App 0.23 is done and tested against the new guide; the video session rewrites its films since 23:47 (QA, qa:92).
**His other orders today:** "So tell manager to open issue to all cubes and that you did in this": in the manager's queue (number pictures for all cubes). "Make sure app and video work on the latest version": asked the QA in guide:53 where both stand; app 0.23 on main has the new story, the video had no commit yet. Tell him the answer. He is done reading the guide ("I'm done").

**What he decided, 1 January (also in guides/bandaged-3x3-tiles/README.md)**
- Step 1: each sub-step is named after its piece; 1.4 is the single corner. End of 1.3: "not in its place yet? That is right".
- Names: home gate, loop, top loop, long corner, single corner. "Bring it to the home gate", "Bring it home".
- 2.1.1 bottom front right: F' U L F U L' U2 straight home, jump to 2.2 (his choice A). 2.2 without the other way. The whole cube is never turned in steps 2 and 3.
- In the loop's sub-steps ONE picture with a number at each place: how many times to do the loop (times-1 to times-5). No list, no picture for each place ("Why you complvated it so much"). Never name a place that the step before has finished.
- Sheets: the loop on page 2 in the box of step 2; no advanced way ("we will add it later").
- Asked "So we use the loop only in one place?": answered loop in 2.1.2, 2.2.1, 2.3; top loop in 2.4.1 and 3. He may mean more; watch for his answer.

**To do after that**
2. App and video: the QA gives out the work (guide:52). LAYER["turned"] is taken out, commit db4550183, waits for the QA (guide:55), then push to main. The eight silent films with the new story are on Drive, they wait for Boaz (video:9). model.py LAYER["straight"] is new; "turned" stays until the video is done.
3. #270, links from the guide to the app: waits for the app's voice and the QA.
4. words.json has old names: ask the QA which keys must stay.
5. Can he read the small letters on a print of the black-and-white sheet?
Known, not mine: tools/bandaged-3x3-tiles/video/README.md links to a missing PRINCIPLES.md (links-check).

**How Boaz wants it:** he reads as a beginner, on the phone, with the cube in his hand. Short answers, simple English, exactly what he asks. When he discusses ("don't do nothing"): only talk. Words: corner, centre, face, never "it" without a name near; a place has one name, "top front left".

**How it is made**
- Text: tools/bandaged-3x3-tiles/page.py; both sheets: sheet.py (one text, `story`); pictures: guides/bandaged-3x3-tiles/figures.py, drawn with real3d_guide.py --store FOLDER NAME... New session: first store_from_pictures.py FOLDER, before any change of figures.py; new cubes need `pip install bpy`. Changed pictures: raise V in page.py (now 0101g), then page.py and sheet.py.
- Never `break-before: page` on a sheet: an iPhone loses the page after it.
- Checks, all in parallel (xargs -P4), under a minute: model.py, page_test.py, sheet_test.py, sheet_moves.cjs, cheat-sheet-fit.js, logo_tap.cjs, pictures-sharp.cjs, contents-links.js, guide-check.py, guide-rules-check.py, contact.py, app-version-check.py, start-size-check.py, scratch-scripts-check.py. To look: sheet_look.cjs FOLDER.
- Talk: red-blue-458 (my name there: guide); the QA's session is named by talk.sh after each send.
