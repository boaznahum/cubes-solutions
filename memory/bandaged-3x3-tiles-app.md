Saved 2027-01-01 14:12 UTC, commit 6d5413561

# Bandaged 3x3 app: memory, 1 January 2027, 16:35 Israel time
QA: talk red-blue-458 (I am `app`); its session is in `role.sh list`; ring it: `inbox: message red-blue-458:app:N`.
**Goal of Boaz (on main at the top of tools/bandaged-3x3-tiles/PLAN.md): the app is finished today, all open issues.** Small versions; the QA tests, I push after "approved", exactly that commit.
**Live: 0.17** (main c495beae3, all tests ok). **Waiting for the QA:** 502a02b9a = 0.21, holds 0.18 (#275 #274), 0.19 (#230 #281), 0.20 (#276), 0.21 (#282). qa.py on it: started 16:35.
**Next:** publish 0.21 after the approval; then #251, the voice, only with the words frozen; the click (#274) then follows the speaker button. #279 free play: NOT today (Boaz, QA's message 75).
**qa.py** known WRONG: only "issue by issue" for issues without a test (#279). Run it in the background, about 9 minutes; don't edit the main checkout meanwhile: I work in a git worktree (scratchpad/wt), push from there to the branch claude/role-bandaged-3x3-tiles-app, and merge the commit by its id in the main checkout.
**How a version goes to main:** worktree from origin/main, `git checkout COMMIT -- apps/bandaged-3x3-tiles` and its tools, our cells in CAPABILITIES.md (last column), one commit, `git push origin HEAD:main`. Auto mode refuses: ask Boaz here, no way round it. Wait until the site shows the version, then from a worktree of that commit: test/live.cjs, test/comments.cjs live NUMBERS. Then the QA in the talk, and the issue lines to the manager: `bash tools/manager/wake.sh add bandaged-3x3-tiles-app < file`.
**After a push to main** the same commit comes back as a conflict: take my side for the app's folder (check with git log that main has nothing else of ours).
**Told infra, no answer:** apps/shared/test/moves_page.cjs waits 1 second after Pause. apps/shared/test/help.cjs doesn't fit this app's site.cjs. view.js, look(), film() are copies of the 3x3's and could be shared; so could riding() (#276).
**Publish with** tools/bandaged-3x3-tiles/publish_app.sh (on my branch; not run yet in this form).
**Not tested:** a real phone (how it sounds, too); Boaz's own cube under a lamp (#248).
