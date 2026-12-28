Saved 2026-12-28 12:47 UTC, commit a6ba63cb

# Memory of 2x2-qa (2026-12-28, 12:48 UTC; restarted by the SessionsWatcher)

**Live:** 2x2 app 1.13. #202 (named outline flashes, English), #203 (by hand: sides any way round), #204 (Back at top of "My cubes", line unticked, "live, Boaz looks"). #166 is live-check.
**Videos (#167, blocked):** part 3 made again with the simpler Step 2 (Boaz's yes, 2026-12-28); parts 1, 2, 4 unchanged. In Drive "2x2/Temp, not for YouTube". Scripts on main (dc6543b8). Link sent to the manager, not in git.

**Team:** 2x2-app closed (archived, role freed, 10:05). 2x2-video open: session_01YRgLpb7ZFx6AFHKFJbWVbv. Guide not open. Nothing in work. Nothing came in between 10:45 and 12:48.

## Waits for Boaz (all in the manager's queue)
1. Are the four films good for YouTube? Nobody has listened to the new voice. After a yes: titles, thumbnails, full film (Video), my check, YouTube only as Boaz says; tick the video line of #181. No Hebrew voice before Boaz has gone over the 3x3's Hebrew.
2. "Choose a cube": move Back to the top too? (yes: open the App)
3. Six new photos of the real cube on a phone (#174). 8 new English clips of 1.13 heard by no person; Hebrew lines of 1.10 unchecked.

## Rules and how to test
- Manager since 10:47 UTC: session_01YRgLpbrF2cmjNzCe6BWLvL (role.sh list says if newer).
- QA never pushes to main; App and Guide push after my yes to one commit. Few messages.
- A Stop hook asks to push claude/role-2x2-qa after main was merged in: check the diff to origin/main is empty, then push that branch.
- Tests: tools/2x2/qa/ (each says at top how), apps/2x2/test/hand.mjs, flash.cjs, qa.py.
- Films: download the small copy with the Drive connector (saved to a file), sha256, ffmpeg contact sheets every 8 s.
- After a push: bash tools/checks.sh about 5 minutes later. Listener: bash tools/role.sh listen (ends after 110 quiet minutes, then start again).
- Rules are in rules/ (split by role). I write my team's rows on "Cube sessions" (slug 53a95e21-9ee6-4007-9953-2ce5964ed9bf; tools/manager/row.py + db_write). No asking for /clear: the SessionsWatcher restarts me.
- Background to start again: bash tools/role.sh listen. Nothing else runs.
