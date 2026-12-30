Saved 2026-12-30 06:42 UTC, commit 6017ee4b8

Saved 2026-12-30 05:03 UTC, commit 63ea0ea52

# polaris-qa: memory (2026-12-30, ready for /clear)

**Team** (opus medium): guide session_01YRgLpZQvTyx2c8ZDbo1DTr (said "ready to end" 29 Dec 22:25, Boaz wanted a new one; it went on working until 23:09; check `bash tools/role.sh list polaris`), app session_01YRgLpZ5zviQ7jM1y2sYG2r, video session_01YRgLpa8NajzTKMLX7W7fgf (idle). Talk orange-green-242; infra reads blue-yellow-188.

**Goal first** (Boaz in the Guide chat, 29 Dec): improve the look of the model (tools/polaris-cube/real3d.py) "before any fix to the guide, application, or video". App told: no new fixes until he says yes to the look.
- New look: real3d.py b97face1 on claude/role-polaris-guide (Boaz: "No, you put it"). Step 1, 23 pictures with it: 19ee9b52, Boaz's private artifact 7NtWdTEBRcq4HMym2sEkcV. Nothing on main; no main approval asked.
- Open with Boaz: the point of view (A 45/35 as 3x3, B 28/24, C, D); hw turn clips are with him in the Guide chat.
- When he has chosen: tell App (from_guide.py --shape; its flat faces have own grey/lines/sharp points, app:68, ~10 lines + a test) and Video (clips, through.py).
- Guide suggested nothing else; Step 2 text/pictures wait (simpler rule: tell App with the Step 2 commit). No #ready link in the guide.

**Boaz, 29 Dec, my chat:** "when step one is done app can start it", "No need live a local artifact is ok". "And let me see a preview before committing" (about the model).
**#217** my yes to exactly the commit before the Guide pushes to main. Check model.py CHECKS, pages, sheets. Cheat sheets get letters after Boaz's yes.
**#208** live, app 1.16 (0e90221d9), checks fine; #208 live-check is Boaz's to close. **#219** links from the guide: trial on the App branch, blocked until Boaz says. **#218** after #217. **#155** clips approved.
**Page "Cube sessions":** slug 53a95e21-9ee6-4007-9953-2ce5964ed9bf; rows with tools/manager/row.py + db_write.
**Tests:** no GitHub Actions: run here; full qa.py over 2 h, in background.

30 Dec 06:45: all on main 59d27a95 (Guide pushed on Boaz's order; view D = yaw -25 pitch 22 chosen for guide, app, video; new look live). QA has NOT reviewed the live page. Guide finishing the whole guide as one piece for my check; App: introduction + Step 1 after a preview; Video (qa:175): clip of "How we write the moves" only, preview first. Opened #220 (guide links into the app, blocked). App and Guide run on effort high.
