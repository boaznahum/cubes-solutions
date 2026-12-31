Saved 2026-12-31 18:16 UTC, commit beda61498

# Bandaged 3x3 app: memory, 31 December 2026, 20:25 Israel time
Branch claude/role-bandaged-3x3-tiles-app, all committed and pushed; beda61498 = main = live, app 0.2. QA: talk red-blue-458 (I am `app`), last read qa:24, last sent app:9.

**Done and live:** A1 #247, A2 #248, A3 #249 (live-check); app and guide in both lists, "Under construction" (Boaz: "Put in the list under construction so the guide"). Lines and labels in the All apps issues are set.

**Next job, open (Boaz: "we can meanwhile work on recognize cube from images"; QA qa:24: "go on with the shine"):** a lamp's shine on the tiles.
- Test: `python3 test/hard_photos.py [TIMES] [SEED]`, in the background; 3 takes about 1.5 minutes. With 3: the six kinds without shine 36 of 36; shine 1 of 6 right and sure, shine and own light 2 of 6, all at once 2 of 6 (together 10 right but not sure, 3 not right and said, 0 wrong in silence). In these every one of the six photos has shine: harder than real life. qa.py's part "real photos, made hard" is red until then; the QA allowed it.
- Boaz's own photos (tools/bandaged-3x3-tiles/photos, also the blurred ones with shine) are all read right and sure. He said "I already provided images to the qa": don't ask him for photos.
- Where: src/assemble.js: BENT = 30, GAP = 15; `shining` of apps/shared/light.js (shared: change it only through a cube-infra issue). Idea: right but not sure comes from BENT; a square made pale by shine should cost less against its colour. A layer turned between photos bends 34 and more: test/wrong_photos.mjs (parts 0 to 3) must stay without SILENT. Tools: build/measure/ (raw.py, tune.mjs, bent.mjs).
- A change in the app needs a higher version and a line in src/notes.js.

**Waits:** A4 #250 and #254 (Jaap Scherphuis's solutions as Advanced; Beginner stays ours; Boaz) until the guide's page (G3) is written: don't begin (qa:21). tools/bandaged-3x3-tiles/jaap.py: his 19 pair sequences work on our cube; his phase 1 and solution 2 are not checked. A5 #251: the voice.
**Known trap:** tools/app-page-check.py takes the first word of the app's name, so it looks at bandaged-live for us: write "todo", never "#225", in our column.
**Environment:** www.jaapsch.net is allowed since today.
