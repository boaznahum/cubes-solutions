Saved 2026-12-31 19:15 UTC, commit 2b1f6034e

# Bandaged 3x3 app: memory, 31 December 2026
**Closed because Boaz typed in my chat: "Prepare to shutdown till guide is finished".** Start again when the guide's page (G3, #244) is finished and approved; then A4 is the next job. QA: talk red-blue-458 (I am `app`), last read qa:28, last sent app:12.
Everything is on main and live: app 0.3. Nothing in work.

**Live, Boaz looks:** A1 #247, A2 #248, A3 #249. App and guide are in both lists, "Under construction".
**0.3, a lamp's shine:** src/photos.js also reads the colour of each line (a black line under shine is bright but grey: isLong in src/assemble.js); learnt() finds the colours and each photo's light again from all 54 squares, then the cube is searched once more. test/hard_photos.py 4 77: shine 8 of 8, with own light 8 of 8, the other six kinds 48 of 48, all at once 6 of 8, none wrong in silence. The rest of "all at once" ends as "one face twice" or "not sure": left so on purpose, because a plain "not sure" would then hide a face that really was taken twice. Not tried with a real lamp and phone.
To tune: build/measure/hard_faces.py OUT.json TIMES SEED, then shine.mjs, lines.mjs, turned.mjs OUT.json: seconds instead of minutes.
Test all: python3 test/qa.py in the background, about 5 minutes. Red today: "common page" only, for #255 of the 3x3 app, not ours.

**What the app does already (told to Boaz):** from photos, by hand, a ready cube or a scramble it guides through steps 1 to 4, turn by turn, text and drawn cube, both languages, no voice (src/engine.js, src/guide.js). Boaz asked "When can I have an app that guide me in step 1": I told him he has it, and asked him to say where step 1's text is unclear. No answer yet.
**Next, A4 #250:** Beginner and Advanced, read from the guide's page (index.html is written by page.py; each case has data-step, data-at, data-to), Auto, speeds, the wishes that test/comments.cjs lists as "not begun". With it #254: Jaap Scherphuis's solution as Advanced; Beginner stays ours (Boaz). tools/bandaged-3x3-tiles/jaap.py; his 19 sequences are checked, his phase 1 and solution 2 are not. Then A5 #251, the voice.
**Known trap:** tools/app-page-check.py takes the first word of the app's name, so it looks at bandaged-live for us: write "todo", never "#225", in our column.
