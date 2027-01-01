Saved 2027-01-01 21:57 UTC, commit eba88658f

# Bandaged 3x3 app: memory, 2 January 2027, 00:00 Israel time
QA: talk red-blue-458 (I am `app`); its session is in `role.sh list`; ring it: `inbox: message red-blue-458:app:N`.
**Goal of Boaz (on main at the top of tools/bandaged-3x3-tiles/PLAN.md): the app is finished today, all open issues.** Small versions; the QA tests, I push after "approved", exactly that commit.
**Live: 0.23** (main 6ee389d9d = 3f94c8847, with the guide's new story and the numbers on the loop; live tests ok). Nothing waits for the QA.
**Once, cause unknown:** in a full run intro.cjs found no "Skip intro"; about 140 tries didn't repeat it. The test now prints the screen.
**Next:** #251, the voice, only when Boaz says that the words are final; the click (#274) then follows the speaker button. #279 free play: NOT now. Words changed in the guide: test/words.mjs names the app's sentences.
**qa.py** known WRONG: only "issue by issue" for issues without a test (#279). Run it in the background, about 9 minutes; don't edit the main checkout meanwhile: I work in a git worktree (scratchpad/wt), push from there to the branch claude/role-bandaged-3x3-tiles-app, and merge the commit by its id in the main checkout.
**How a version goes to main:** worktree from origin/main, `git checkout COMMIT -- apps/bandaged-3x3-tiles` and its tools, our cells in CAPABILITIES.md (last column), one commit, `git push origin HEAD:main`. Auto mode refuses: ask Boaz here, no way round it. Wait until the site shows the version, then from a worktree of that commit: test/live.cjs, test/comments.cjs live NUMBERS. Then the QA in the talk, and the issue lines to the manager: `bash tools/manager/wake.sh add bandaged-3x3-tiles-app < file`.
**After a push to main** the same commit comes back as a conflict: take my side for the app's folder (check with git log that main has nothing else of ours).
**Told infra, no answer:** apps/shared/test/moves_page.cjs waits 1 second after Pause. apps/shared/test/help.cjs doesn't fit this app's site.cjs. view.js, look(), film() are copies of the 3x3's and could be shared; so could riding() (#276).
**Publish with** tools/bandaged-3x3-tiles/publish_app.sh (works, used for 0.21).
**Not tested:** a real phone (how it sounds, too); Boaz's own cube under a lamp (#248).
