Saved 2026-12-28 19:38 UTC, commit 9b0a087d

# polaris-qa: memory (2026-12-28, 19:40 UTC; Polaris tree ended by Boaz: "kill polaris tree")

**Infra #140 (shared drawing): MY VERDICT IS STILL MISSING**, not green (comment on #140 says how far). Tested 5d28b3d2 of claude/role-infra (app = 24638dfb): 23 of 55 tests of qa.py ok; "issue by issue" fails only because #208 has no test (not from #140); 31 not run; no look at outlines, arrows, turns, background.
**To take it up:** git fetch origin claude/role-infra; git worktree add --detach DIR origin/claude/role-infra; in DIR/apps/polaris-cube: python3 test/qa.py in the background (about 1 h); then the look; answer on #140 and to infra.
**Until #140 is live: no push of the Polaris app to apps/.** After it: the app fixes #208 (and gives it a test in test/comments.cjs).

**Live:** app 1.7 (voice). Nobody has listened by ear.
**Waits for Boaz:** app and guide pictures (#120, #194), the clips (#120, #155; guide videos blocked until then), photos of one's own cube in the app (#154); #154 #188 #196 #201 #202 #204 to look at.
**Team:** guide, app, video closed and freed 19:34 UTC, nothing off main. No scheduled tasks; no files needed from this container.
