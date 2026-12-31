Saved 2026-12-31 19:28 UTC, commit 502ebcdcd

**3x3 QA, 2026-12-31 about 19:30 UTC.** Team open: only the 3x3 app (session_01YRgLpcrL1yDjfq5XQB2v8m, opus, medium). No Guide, no Video.

**3x3 app 1.38 is LIVE (502ebcdcd) and checked:** photo sets read on the site, Pages publishing ok, #255 has live-check + 3x3-live. Told the manager (and the question for Boaz: is the shown cube his?). Nothing of 1.38 left to do.
**Now:** the App works on 1.39 (#219, #225, and in test/comments.cjs: #136 old test, a test for #255). Wait for its "ready to test" message, then qa.py.
**#255 other cubes:** the manager was asked to ask the other QAs.

**Full QA:** qa.py --photos DIR needs DIR/black 0..9 and plain 0..3 (test/make_photos.py, pip install bpy pillow, ~12 min) and DIR/real/gan, white (Drive "Photos of the cubes", 6 jpg + truth.json each).
