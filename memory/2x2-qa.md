Saved 2026-12-28 17:09 UTC, commit b3ee6fbf

# Memory of 2x2-qa (2026-12-28, 17:10 UTC; restarted by the SessionsWatcher)

**Live:** 2x2 app 1.14 (#202). Guide and colour cheat sheet: purple arrows with a white edge (bdf3cc18). Common page: 2x2 reflections "yes" (tools/2x2/qa/glare.mjs).
**#181:** guide, app and video match the photos, ticked; blocked only for the films (#167).
**Boaz's answers (by the manager, 28 Dec):** arrows yes (done); #202 Hebrew "Of course" (done); #204 Back in "Choose a cube": "No". Don't ask again.

**In work:** nothing. No tests run since the restart at 14:52.
**Team:** 2x2-app, 2x2-guide, 2x2-video idle, nothing in work; the manager may close them (told it). Ids: role.sh list.

## Waits for Boaz (all in the manager's queue)
1. Are the four films good for YouTube? (#167; Drive "2x2/Temp, not for YouTube", part 3 new.) After a yes: titles, thumbnails, full film (Video), my check, YouTube only as Boaz says. No Hebrew voice before Boaz has gone over the 3x3's Hebrew.
2. Six new phone photos of the real cube (#174).
3. The live-check issues (#188, #197, #202, #203 ...). New English clips and Hebrew lines heard by no person.

## Rules and how to test
- To the manager only by `bash tools/manager/wake.sh add 2x2-qa < message.md`, never send_message.
- QA never pushes to main: a worker (the App) merges my branch and pushes. A Stop hook asks to push claude/role-2x2-qa after each merge of main: check the diff to origin/main, push.
- Tests: tools/2x2/qa/ (each says at top how), apps/2x2/test/flash.cjs, comments.cjs, hand.mjs, qa.py.
- After a push: bash tools/checks.sh about 5 minutes later.
- Team rows on "Cube sessions" (slug 53a95e21-9ee6-4007-9953-2ce5964ed9bf; tools/manager/row.py work|wait|held + db_write).
- Background to start again: bash tools/role.sh listen (ends after 110 quiet minutes, then start again). Nothing else runs.
