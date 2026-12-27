Saved 2026-12-27 13:48 UTC, commit 0ead94d4

**Where it stands (2026-12-27, 13:50 UTC).** The 3x3 app 1.14 and the guide are live and wait for Boaz's review. App works on 1.15, Video makes the videos; the guide's session is closed.

**Done today:** #171 (buttons over the title of the cheat sheets, all guides) is live. Asked for the other cubes' bugs, and the 3x3 app has none of them: #87, #168, #178, stickerless cube (drawn ones only; the real GAN photos in Drive were not repeated today).

**App 1.15, in work by App:** #182 (voice off, a second tap on Next while the cube turns goes at once to the next move) and a clearer line for 1.13 in the release notes. My order is in the talk blue-yellow-188. It gives me a commit; I test exactly that one: `test/second_tap.cjs`, `comments.cjs` 157, 182, 83 and the usual ones; then App pushes, I look at the site and tell the manager. If its push is stopped: tell the manager.

**Videos (#110): Boaz typed "sample is ok" (through the manager). All are being made.**
- Video makes the voices (Umbriel, English and Hebrew, equally loud: -16 LUFS); hw joins them at home from 4338 pictures, all drawn (about 12 minutes on the card, $0; the Google test about $0.27). Seven parts and the full one.
- I get: the list of Hebrew sentences that were too long, then each part. I check: moves, words with the picture, floating back face, captions ("the guide's picture, in other colours" where the colours differ), loudness, sound to the end, the joins and chapters of the full one. Compare the sha256.
- Files: Drive, "3x3/Temp, not for YouTube". Nothing finished there is replaced or deleted, nothing goes to YouTube. At the end the manager gets the list of files with links and what Boaz has to do.

**Who waits for whom**
- #134 (photos with reflections): live since 1.9, stays `working` until Boaz writes; don't ask, don't remind. If "none of them is mine" comes again: a layer was turned between the photos, a sticker or piece is wrong, or the cube was held another way.
- For Boaz's yes: #156; the arrows in #110.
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
