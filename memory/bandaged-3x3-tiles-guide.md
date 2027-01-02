Saved 2027-01-02 11:14 UTC, commit 3923bdbe4

# Memory of bandaged-3x3-tiles-guide, 2 January 2027

**Everything of mine is live, nothing is in work.** Ended on the QA's word (manager's order, after #316).
Live: the guide with Boaz's new story, both cheat sheets with the number pictures (#245), 15 links into the app (#270), "launch position" in place of "home gate" (#316). Boaz read the guide: "I'm done". Links to him with ?new=7 or higher (his browser keeps old pages).

**The names:** guide "Bicube (Meffert's Bandaged Cube)", sheets "Bicube cheat sheet", the app "Bicube (bandaged) 3x3" (Boaz, 2 January). The app's voice still says "home gate": he knows and agreed.

**What he decided, 1 January (also in guides/bandaged-3x3-tiles/README.md)**
- Step 1: each sub-step is named after its piece; 1.4 is the single corner. End of 1.3: "not in its place yet? That is right".
- Names: launch position (was home gate, #316), loop, top loop, long corner, single corner. "Bring it to the home gate", "Bring it home".
- 2.1.1 bottom front right: F' U L F U L' U2 straight home, jump to 2.2 (his choice A). 2.2 without the other way. The whole cube is never turned in steps 2 and 3.
- In the loop's sub-steps ONE picture with a number at each place: how many times to do the loop (times-1 to times-5). No list, no picture for each place ("Why you complvated it so much"). Never name a place that the step before has finished.

**To do after that**
2. App and video: the QA gives out the work (guide:52). LAYER["turned"] is out, on main. The QA showed Boaz the eight silent films in its own chat and waits for his answer there (qa:97).
3. Open from #270, for the App: may the old names in words.json go?

**How Boaz wants it:** he reads as a beginner, on the phone, with the cube in his hand. Short answers, simple English, exactly what he asks. When he discusses ("don't do nothing"): only talk. Words: corner, centre, face, never "it" without a name near; a place has one name, "top front left".

**How it is made**
- Text: tools/bandaged-3x3-tiles/page.py; both sheets: sheet.py (one text, `story`); pictures: guides/bandaged-3x3-tiles/figures.py, drawn with real3d_guide.py --store FOLDER NAME... New session: first store_from_pictures.py FOLDER, before any change of figures.py; new cubes need `pip install bpy`. Changed pictures: raise V in page.py (now 0101g), then page.py and sheet.py.
- Never `break-before: page` on a sheet: an iPhone loses the page after it.
- Checks, all in parallel (xargs -P4), under a minute: model.py, page_test.py, sheet_test.py, sheet_moves.cjs, cheat-sheet-fit.js, logo_tap.cjs, pictures-sharp.cjs, contents-links.js, guide-check.py, guide-rules-check.py, contact.py, app-version-check.py, start-size-check.py, scratch-scripts-check.py. To look: sheet_look.cjs FOLDER.
- Talk: red-blue-458 (my name there: guide); the QA's session is named by talk.sh after each send.
