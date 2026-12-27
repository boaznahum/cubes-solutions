Saved 2026-12-27 14:34 UTC, commit 8e0af50a

**Where it stands (2026-12-27, 14:40 UTC).** 3x3 app 1.15 is live and tested on the site (#182, `live-check`); the guide too. Both wait for Boaz's review. The App session can be closed, the guide's is closed. In work: only the videos (#110).

**Videos (#110): Boaz typed "sample is ok" (through the manager).** Video writes, hw joins at home, I check.
- English, seven parts and the full one: checked, right, but part 2 lacked a floating face in three scenes ("On top, but in the wrong place", "On the left, white on the side", "On the left, white in front"). Ordered: commit 63906ad on `claude/role-3x3-video`, 214 new pictures, then "3x3 v2, part 2, English, corrected.mp4" and "3x3 v2, full video, English, corrected.mp4". I look at these three scenes, the six joins (145.60, 534.00, 763.27, 1018.33, 1243.40, 1386.37 s), sha256, check_finished.py.
- Hebrew: 36 sentences made shorter (a42ee05), I said yes with two changes. New voices of the parts, a new full voice from them, and all eight "with the Hebrew voice" follow. I check: `tools/beginner-3x3/video/check_voice.py` (my branch), the same pictures as the English one, subtitles. Nobody has listened to a voice; say so.
- Files: Drive, "3x3/Temp, not for YouTube"; for YouTube the folder "3x3 v2, for YouTube when Boaz says so"; small copies in "3x3 v2, small copies to check" (the connector takes about 10 MB a file). Nothing finished before is replaced or deleted, nothing goes to YouTube.
- At the end the manager gets: the files with links, and `UPLOAD.md` (video folder, branch of Video; look that it names the corrected files). Numbers: 4338 pictures, about 12 minutes on the card, $0 at home, the Google test about $0.27; 7 Hebrew sentences were up to 1.35 times as fast.

**Who waits for whom**
- Guide: #184 (floating face in three pictures of step 1: cross-top-1, cross-side-2, cross-front-2) and c7e74386, together with the next change of the guide.
- #134 (photos with reflections): live since 1.9, stays `working` until Boaz writes; don't ask, don't remind. If "none of them is mine" comes again: a layer was turned between the photos, a sticker or piece is wrong, or the cube was held another way.
- For Boaz's yes: #156; the arrows in #110.
- `live-check` issues wait for Boaz's own look. "Close 6" from Boaz: close it as completed. Nobody else closes one.
- Push after the QA's approval, without asking Boaz. Every new bug: does it touch the other cubes? Write it in the issue and tell the manager.

**What Boaz said, for the QA**
- Test alone, listen and answer alone. Write to Boaz only when a fix is live and tested, or when something needs them. 2026-12-26: too many questions; so questions go to the manager, with the picture beside them.
- Every photo set of theirs that is read wrong: agree on the right cube first, then a test set in the repo, an issue, the fix; before publishing, the new set AND all others must be read right; then tell Boaz if it helped and if the others are still recognized.
- A layer is named by its role first, then its colour. A face is named by its centre (cubes with an odd number of layers). Beginner avoids back moves.
- ">>" and Next stay two buttons (#83). A wish for all apps that is shared code is one issue "cube infra: ...".
- Each new issue gets its own test; it must say OPEN on the old app before it is trusted.
- The session keeps the name of its role; Boaz sees it renamed by itself now and then: set the title again.

**How to test** (`apps/beginner-3x3/README.md` has all of it; `export NODE_PATH=$(npm root -g)`)
- The photo sets are not in the container of a new session. DIR/black: `python3 test/make_photos.py DIR/black 0 9`; DIR/plain: `python3 test/make_photos.py DIR/plain 0 3 stickerless` (needs `pip install bpy pillow`, about a minute a cube). DIR/real/gan and DIR/real/white: Drive, `My-Videos-ai/3x3/Photos of the cubes`, each with its truth.json (never in git). `test/sets/white-shine` is in the repo.
- A new version: `node test/photo_sets.cjs DIR live`, `node test/comments.cjs live NUMBERS`, `update.cjs`, `python3 tools/app-version-check.py`; a big one: `python3 test/qa.py --photos DIR --done`.
- A commit that isn't on main yet: in a temporary git worktree in the scratch folder, and remove it before the turn ends (a Stop hook looks).
- Four cores: at most two or three heavy tests at once. With more, 46, 51, 54, 66, 157, one_voice, fast and last fail only by their time limits; repeat them alone before you call it a bug.
- `browser.cjs` part 1 takes about nine minutes: run it in the background.

**Good to know**
- `role.sh listen` ends after about two hours without a message ("nothing new in 110 minutes" or a time limit). That is normal: read the talks, start it again. In the hardware talk (`white-white-324`) most messages are for other cubes.
- The first thing after a restart: is the site still at 1.15 (`python3 test/qa.py --quick`)? Newer: test what is new.
