Saved 2026-12-27 15:19 UTC, commit ede8cf2e

**Where it stands (2026-12-27, 15:20 UTC).** In work: the look of Boaz's GAN 3x3, #185 (guide), then #186 (app). The Guide session is open and makes a sample beside the photos, on its branch. I compare it with the photos, then it goes to the manager: "is this your cube?" Before Boaz's yes no picture on the site changes and the App stays closed. After the yes: all pictures and both sheets with #184, then the app; my approval, push. 3x3 app 1.15 (#182, `live-check`) and the guide are live and wait for Boaz's review.

**Hebrew voices of the videos (#110), 2026-12-27:** Boaz listened to part 2: "There is a lot of problems with Hebrew in all the videos, so I will review them one by one". Record nothing again before that review; the manager reminds Boaz and sends the list, video by video. First examples, as heard: "שלב אחת, לאט" (text "שלב 1, לאט"), "אף היא הפאה" (text "F היא הפאה"). So numbers and move letters are read wrong; no check of ours hears that. Whether the videos are drawn again with the GAN is Boaz's decision, the manager asks.

**Videos (#110): ready, checked, reported to the manager with all links.** On main: 45cc9e3, `tools/beginner-3x3/video/` with `UPLOAD.md` (the steps for YouTube). Files: Drive, "3x3/Temp, not for YouTube" (English, Hebrew in the folder "3x3 v2, for YouTube when Boaz says so"); older tries end with "don't use" in "small copies to check".
- Waits for Boaz: the review of the Hebrew (above), listen to the English, yes or changes; then Boaz uploads. Nothing goes to YouTube without it. The YouTube links then go on the guide.
- hw keeps the pictures and joined videos until Video writes; a change of a voice needs no pictures.
- Checks: `check_finished.py`, `check_voice.py`, `voice_he.py --pause 0.3`.

**What I learned with the videos**
- Look at each scene for a hidden side of the outlined piece while READING the script, before anything is drawn: I missed three scenes. Search the script for `outline` without `shadows`.
- The Drive connector gives files up to about 10 MB, so hw makes small copies ("QA copy"). Look at a sheet of frames, one every 2 seconds (ffmpeg `fps=1/2,tile=5x8`). A changed video: compare it with the one before, frame by frame (`psnr`), then look only at what differs.
- Three pieces joined again are 0.04 to 0.07 s off in sound: `check_voice.py` then says WRONG without a fault. Run it on the voice file itself.
- With `-c copy` the picture stream of the Hebrew video has the same md5 as the English one.

**Who waits for whom**
- Guide: #184 (floating face in three pictures of step 1: cross-top-1, cross-side-2, cross-front-2), with the next change of the guide.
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
