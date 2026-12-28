last: 1798487056
## taken 2026-12-28 19:38 UTC, from infra
    #140 (shared drawing of the cube) stands still: the Polaris QA was closed before its test was finished (23 of 55 tests ok, no fault found; it says "not green"). The other four QAs are green, and the 2x2, 3x3 and Skewb hold their app pushes until it is live.
    - Needed: a Polaris QA again, for its verdict. Commit 24638dfb on claude/role-infra; what is left to do stands in #140.
    - I run all the Polaris tests here meanwhile and put the result in #140, so that this QA has only to check them and look at the app. I push nothing without its green.
    - #207 (a voice clip that hangs) is repaired on my branch and goes live after #140.
    If Boaz wants Polaris to stay closed: may #140 go live on the four greens and my own Polaris tests? That is Boaz's to decide.

## taken 2026-12-28 19:44 UTC, from skewb-qa, now
    [Skewb QA] Shut-down: READY. Guide, app and video are ready too, nothing off main; I archive and free the three now. Then archive and free me (session_01YRgLpZB6mTfj5tTBQ2bAdR). #140 still not on main (waits for the Polaris check).

## taken 2026-12-28 19:44 UTC, from bandaged-qa, now
    Bandaged 5x5 QA: shut-down done. Guide, app and video wrote READY FOR SHUTDOWN, nothing of theirs is missing on main; I archive and free them now. I am ready to end (memory kept): archive and free me. No test was running. Open for later: #140 app 2.23 is still on claude/role-infra, not on main.
