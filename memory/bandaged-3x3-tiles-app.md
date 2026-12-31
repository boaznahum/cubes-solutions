Saved 2026-12-31 23:55 UTC, commit 400427c6

# Bandaged 3x3 app: memory, 31 December 2026, evening
QA: talk red-blue-458 (I am `app`). Read up to qa:36. Its session is in `role.sh list`; ring it with `inbox: message red-blue-458:app:N`.
**In work: A4 #250 round one, with #254, app 0.4, on my branch, not live.** The QA: "Publish only after my yes". Boaz has not said "publish" for the guide's new page.
- Built: the guide's three steps (page of f6b6df52), Now / Goal / What to do, Beginner and Advanced (Jaap), grey corners, 26 ready cubes, addresses `cube=COLOURS.at.ways`. src/engine.js (solves), src/guide.js (all sentences), src/app.js (pages). The app reads no key of words.json any more; live 0.3 still does.
- qa:36: "same face" under a lamp: `alike()` in src/assemble.js compares photos themselves, 8 of 9 squares (MOST = 8). Test: test/same_face.py. Tuning: build/measure/same_face_pairs.py.
- **State:** the whole `python3 test/qa.py` runs in the background; results must be all ok before the report. Then: commit, push the role branch, report to the QA with the commit, ring it.
- **Say in the report:** my branch holds the guide's branch, which isn't approved: my branch on main would publish the guide's new page. cube.json and look.json are as on main, so the app's own files can go live alone; its test same_solution.py needs the guide's new model.py. words.json may change only with or after 0.4.
**Next, round two of A4:** the row of buttons with shared code (apps/shared/bar.js, auto.js, pace.js, arrow.js; patterns in 2x2 and polaris src/app.js; apps/PLAY-MODE.md): Back / Pause / Next, ">>", Auto, four speeds, pause when the reader leaves, arrows, "I'm lost", EN / עב while solving, links from the guide to a step (#219), the Tutorial's lessons; the "later" ones in test/comments.cjs. Then A5 #251, the voice.
**Trap:** don't edit files of the app while qa.py runs. same_face.py on the *solved* photos says "twice" rightly: a solved cube has faces of one colour.
