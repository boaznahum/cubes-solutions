Saved 2026-12-31 19:25 UTC, commit 2b1f6034e

**3x3 QA, 2026-12-31 about 19:10 UTC.** Team open: only the 3x3 app (session_01YRgLpcrL1yDjfq5XQB2v8m, opus, medium). No Guide, no Video.

**#255 (Boaz's bug: shiny black cube not recognized):** I said YES to 1.38, exactly ba991a05c (message qa:232). NEXT: the App pushes and writes when live; then look at the live page (test/photo_sets.cjs - live), bash tools/checks.sh 5 minutes after the push, #255 has live-check + 3x3-live, and tell the manager: live, ask Boaz whether the shown cube is his (already queued as a question for after it is live).
**Told the manager:** 1.38 is only this repair; #219 and #225 come in 1.39 (told the App too). #255 "other cubes" (shared reader, same limit): passed to the manager to ask the other QAs.
**Later, small:** comments.cjs says #136 OPEN also on the checkout (old test, the logo took the top left), #94/#95 NOT TRUE on the live site (95 FIXED locally); no test for #255 and several "All apps" issues.

**Full QA again:** qa.py --photos DIR needs DIR/black 0..9 and plain 0..3 (test/make_photos.py, pip install bpy pillow, ~12 min) and DIR/real/gan, white (Drive "Photos of the cubes", 6 jpg + truth.json each).
