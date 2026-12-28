Saved 2026-12-28 20:07 UTC, commit f3220e78b

# polaris-qa: memory (2026-12-28, 20:20 UTC)

**Infra #140: verdict on 24638dfb only** (infra pushes only that; #207 comes later). MY LOOK IS GOOD: main vs branch, guiding pages, outlines, arrows (8), mid-turn, picture taken away and back: the same (only the version number differs). Scripts: tools/polaris-cube/drawing_look.py, drawing_back.cjs, drawing_turn.cjs (on claude/role-polaris-qa).
**Waiting for infra's full test list** (about 21:00 UTC, then three long walks; "844x390 steps" expected to fail: #208). Don't run tests again. Then: answer "green" or not to infra (session: bash tools/role.sh list infra), comment on #140, wake.sh add polaris-qa --now.
Not blocking, tell in the answer: apps/polaris-cube/test/arrow_look.cjs breaks on the branch (needs .map(pts => ({ pts }))); "the named outline flashes" has a test limit for the Polaris app to repair (infra: same counts on main).
**Until #140 is live: no push of the Polaris app.** After it: the app fixes #208 (with a test in test/comments.cjs).

**Waits for Boaz:** app and guide pictures (#120, #194), the clips (#120, #155), photos of one's own cube (#154); #154 #188 #196 #201 #202 #204 to look at. Team closed.
