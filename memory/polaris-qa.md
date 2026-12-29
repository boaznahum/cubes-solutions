Saved 2026-12-29 22:31 UTC, commit 9bdc56ef4

Saved 2026-12-29 20:09 UTC, commit de8a01fab

# polaris-qa: memory (2026-12-29, ready for /clear)

**Team open** (opus medium): guide session_01YRgLpZQvTyx2c8ZDbo1DTr, app session_01YRgLpZ5zviQ7jM1y2sYG2r, video session_01YRgLpa8NajzTKMLX7W7fgf (idle). Talk orange-green-242; infra reads blue-yellow-188 (`talk.sh send blue-yellow-188 polaris-qa infra`).

**Polaris 1.15 (#211, #212) live** (b84cbd28), checks fine. App told to merge it with #208 and send me the commit.
**#208** fix on claude/role-polaris-app (b68b1abe4): after 1.15 is on main, App merges, takes next number, sends me the commit.
**#217** (move names, front, shadow faces, Step 1): Guide writes first and draws with solid axis+ring arrows (Boaz yes, "not perfect"); it sends me the commit plus picture numbers old->new; my yes to exactly that commit, then it pushes to main (HOW-TO 1.4; Boaz has NOT seen the page). Check model.py CHECKS, pages, sheets. Cheat sheets get letters after Boaz's yes. App holds #217 until then (its private copy is on its branch, not for main).
**#218** arrow improvements, after #217. **#215** logo: live. **#155** clips approved by Boaz.

**Tests:** no GitHub Actions any more (Boaz 29 Dec): run here; checks.sh only looks at publishing. New issues: give `todo` yourself. Full qa.py takes over 2 h: split it, run in background.
19:30 Guide: Boaz read its draft (artifact, in the Guide's chat) and asked for a new round on Step 1 ("fix the first step then we will move to stars"); no commit for my yes until after it. Live guide waits.

**Boaz, 29 Dec, in my chat:** "when the guide is ready ask the app to start working on the app". So: once the Guide's #217 is approved and on main, tell the App (talk, `app`) to start it; don't wait for Boaz to say it again. (Read as "ready" = Boaz liked it, my yes, live.)

**Changes the note above** (Boaz, 29 Dec): "No need live a local artifact is ok also when step one is done app can start it". Step 1 done in the Guide's artifact: tell the App to start at once. Asked the Guide to send link + commit when done. App's version stays off main until the guide's Step 1 is live (my choice, told Boaz).
21:12 Guide Step 1 drawn (93965844, artifact 7NtWdTEBRcq4HMym2sEkcV); Boaz has not seen the finished part. App told to start it (qa:165), off main. No main approval asked yet.
21:52 Boaz: images much worse than 3x3/2x2, not like his Polaris; "Yes, I want to try to improve it". Guide asked (talk) for a trial of real3d.py next to his photo (and a corner photo from him); app, video, main unchanged until his yes. Script tools/polaris-cube/compare_looks.cjs on my branch.
21:52 Boaz: "And let me see a preview before committing." No commit of the model change until he has seen the preview (told Guide).
21:51 Guide (66): trial model first; Step 2 drawing stopped until Boaz likes the look, text goes on; Step 2 gets a simpler rule (tell App with the Step 2 commit). Boaz on Step 1 draft, 21:48 in Guide chat: "Almost let's continue" (not a yes for main).
#208 approved 0e90221d9 (after push: bash tools/checks.sh in 5 min). Boaz (guide:67): the look of real3d.py before any fix to guide/app/video; App told to start no new fix; video is idle.
22:21 Guide (70): Boaz approved trial 1, now judging a turn; Guide ordered from hw a slow Right-corner 360 clip (views B, A, D) to Drive "Polaris Cube/Temp, not for YouTube". real3d.py unchanged. When the model commit comes: tell App and Video (Video also about this clip).
22:31 Guide (72): new look is in real3d.py, commit b97face1 on its branch, not on main (Boaz: "No, you put it"). Tell App (shape.js, from_guide.py --shape) and Video (clips, through.py) once Boaz has chosen the point of view. hw clip view B sent to him; A, D drawing.
