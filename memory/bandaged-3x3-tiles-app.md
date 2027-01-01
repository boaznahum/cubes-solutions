Saved 2027-01-01 00:17 UTC, commit 5eb53cc0

# Bandaged 3x3 app: memory, 1 January 2027
QA: talk red-blue-458 (I am `app`). Read up to qa:36. Its session is in `role.sh list`; ring it with `inbox: message red-blue-458:app:N`.
**Round one of A4 #250 with #254, app 0.4:** reported to the QA (app:14), commit 398b7f60, not live. The QA: "Publish only after my yes". Boaz has not said "publish" for the guide's new page, and my branch holds the guide's branch: never push my branch to main as it is without that word (said to the QA).
**Round two, in work, on the same branch, later commits, not reported yet:** the row of buttons (shared/bar.js, auto.js, pace.js, arrow.js, voice.js without sound), rolling text, flashing outlines, arrows, "I'm lost", "Start again", EN/עב, a reload in the middle, links `#ready=ID&step=2.1` (src/link.js, ids in cubes.json). src/parts.js: pages, steps, sub-steps. Test: test/guiding.cjs (12 jobs, ONLY=number).
**Still to do:** the whole test/qa.py all ok; README, PLAN, the column in HOW-TO-MAKE-AN-APP.md; version 0.5 and a note; report to the QA. Tell the QA: the guide may now link to a ready cube (#219). Then the Tutorial's lessons (empty page now), then A5 #251, the voice (then add this app to shared/test/_auto.cjs and _back.cjs).
**Trap:** don't edit files of the app while qa.py runs. same_face.py on the *solved* photos says "twice" rightly.
