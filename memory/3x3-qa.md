Saved 2026-12-27 08:41 UTC, commit 7af48277

**Where it stands (2026-12-27, morning).** The 3x3 app is live at 1.14, all of it tested on the site. Nothing waits to be tested. The full QA was on 1.9; since then what each version touched, all photo sets, and on 1.11 all issue tests.

**Not on main yet:** my test for #136 (the menu) in `apps/beginner-3x3/test/comments.cjs`. The app session took it on its branch (d40fecf2); it goes to main with the next app version. The same version gets a better line for 1.13 in the release notes: "On a bad net it goes on without the voice" / "ברשת חלשה ממשיכה בלי קול".

**Who waits for whom**
- #134 (photos with reflections): the fix is live since 1.9. It stays `working` until Boaz writes; don't ask, don't remind. If "none of them is mine" comes again: a layer was turned between the photos, a sticker or piece is wrong, or the cube was held another way. No real photos in dark or warm light were tested, only changed ones.
- A second tap on Next while the cube turns: my suggestion (the first tap shows the turns, a second one goes on, as in the bandaged app) is with the manager, for Boaz. If yes, the 3x3 app session changes it.
- #145: `live-check` when the bandaged app has it too; #140, #162 are infra's. #156 waits for Boaz's yes.
- #110: videos, one text file for each video, the arrows. The arrows wait for Boaz.
- `live-check` issues wait for Boaz's own look. "Close 6" from Boaz: close it as completed. Nobody else closes one.
- The common page (`apps/HOW-TO-MAKE-AN-APP.md`) lacks lines for Skewb and Polaris issues (#146 to #150, #154): for their QAs. That is the "common page" which is wrong in `test/qa_last.json`.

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
- Before 2026-12-27 my work was on the branch `claude/wonderful-hawking-5txs7j`; the app's was on `claude/awesome-lamport-6dqlve`, the guide's on `claude/laughing-bohr-uca2wm`. There is no 3x3 Video session.
- Guide, not on main: c7e74386 (old options out of the picture script, nothing to see on the site). It goes with the next change of the guide.
- The first thing after a restart: is the site still at 1.14 (`python3 test/qa.py --quick`)? Newer: test what is new.
