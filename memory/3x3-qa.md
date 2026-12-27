Saved 2026-12-27 12:40 UTC, commit 2b4fec6b

**Where it stands (2026-12-27, 12:40 UTC).** The 3x3 app 1.14 and the guide are live, tested, and wait for Boaz's review. App, Guide and Video sessions are closed; ask the manager to start one when there is work.

**Done today:** #171 (buttons over the title of the cheat sheets, all guides) is live. Asked for the other cubes' bugs, and the 3x3 app has none of them: #87, #168, #178, stickerless cube (drawn ones only; the real GAN photos in Drive were not repeated today).

**Not on main yet, for the next app version:** `test/lines_cut.cjs`, `test/texts_fit.cjs` and their README lines, on `claude/role-3x3-qa`; a better line for 1.13 in the release notes: "On a bad net it goes on without the voice" / "ברשת חלשה ממשיכה בלי קול". The test for #136 is on main.

**Videos (#110): wait for Boaz's answer through the manager. Nothing is drawn, spoken, ordered or changed in Drive before it.**
- A = all seven parts and the full one, one voice (my suggestion); B = story, step 1, step 5, full; C = not now.
- The scripts are ready and checked, with Hebrew, on `claude/role-3x3-video` (e8055bf), `tools/beginner-3x3/video/*-v2.txt`; steps 4 and 6 keep the old ones. The realistic check (`check.py --real`) was run by Video, not by me.
- After a yes: `hw` counts the old pictures at home first; then a short realistic sample of step 1 with shadow faces for Boaz; then the rest. All seven: 1752 of 4379 pictures if the old ones are there, else all 4379.

**Who waits for whom**
- #134 (photos with reflections): live since 1.9, stays `working` until Boaz writes; don't ask, don't remind. If "none of them is mine" comes again: a layer was turned between the photos, a sticker or piece is wrong, or the cube was held another way.
- For Boaz's yes: #156; a second tap on Next while the cube turns goes on at once; the arrows in #110.
- `live-check` issues wait for Boaz's own look. "Close 6" from Boaz: close it as completed. Nobody else closes one.
- Since 2026-12-27: push after the QA's approval, without asking Boaz. Every new bug: does it touch the other cubes? Write it in the issue and tell the manager.
- Guide, not on main: c7e74386 (picture script, nothing to see). It goes with the next change of the guide.

**What Boaz said, for the QA**
- Test alone, listen and answer alone. Write to Boaz only when a fix is live and tested, or when something needs them. 2026-12-26: too many questions; so questions go to the manager, with the picture beside them.
- Every photo set of theirs that is read wrong: agree on the right cube first, then a test set in the repo, an issue, the fix; before publishing, the new set AND all others must be read right; then tell Boaz if it helped and if the others are still recognized.
- A layer is named by its role first, then its colour. A face is named by its centre (cubes with an odd number of layers). Beginner avoids back moves.
- ">>" and Next stay two buttons (#83). A wish for all apps that is shared code is one issue "cube infra: ...".
- Each new issue gets its own test; it must say OPEN on the old app before it is trusted.
- The session keeps the name of its role; Boaz sees it renamed by itself now and then: set the title again.

**Small screens:** `node test/texts_fit.cjs live` (a minute), `node test/lines_cut.cjs live DIR` (20 minutes, in the background), `node tools/buttons-check.js live` for all guides.

**How to test** (`apps/beginner-3x3/README.md` has all of it; `export NODE_PATH=$(npm root -g)`)
- The photo sets are not in the container of a new session. DIR/black: `python3 test/make_photos.py DIR/black 0 9`; DIR/plain: `python3 test/make_photos.py DIR/plain 0 3 stickerless` (needs `pip install bpy pillow`, about a minute a cube). DIR/real/gan and DIR/real/white: Drive, `My-Videos-ai/3x3/Photos of the cubes`, each with its truth.json (never in git). `test/sets/white-shine` is in the repo.
- A new version: `node test/photo_sets.cjs DIR live`, `node test/comments.cjs live NUMBERS`, `update.cjs`, `python3 tools/app-version-check.py`; a big one: `python3 test/qa.py --photos DIR --done`.
- A commit that isn't on main yet: in a temporary git worktree in the scratch folder, and remove it before the turn ends (a Stop hook looks).
- Four cores: at most two or three heavy tests at once. With more, 46, 51, 54, 66, 157, one_voice, fast and last fail only by their time limits; repeat them alone before you call it a bug.
- `browser.cjs` part 1 takes about nine minutes: run it in the background.

**Good to know**
- `role.sh listen` ends after about two hours without a message ("nothing new in 110 minutes" or a time limit). That is normal: read the talks, start it again. In the hardware talk (`white-white-324`) most messages are for other cubes.
- The first thing after a restart: is the site still at 1.14 (`python3 test/qa.py --quick`)? Newer: test what is new.
