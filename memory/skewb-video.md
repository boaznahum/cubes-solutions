Saved 2027-01-02 07:40 UTC, commit c8dd4aca

**WHERE IT STANDS (2 January 2027): plan line 20 (#314, #216, #264) is done and waits for the yes of `skewb-qa`.** Commit `c8dd4aca` on `claude/role-skewb-video`, not on `main`. After its yes: merge the newest `main`, run the checks at the end of HOW-TO-MAKE-A-GUIDE.md, push to `main`, tell the QA.

**What there is:** `tools/skewb/video/` (README there has all commands): five scripts, one real solve (`solve.txt`, scramble 1591), Hebrew, texts, thumbnails; the Hebrew thumbnails' words are in `tools/thumb_he.py`. Lengths, guessed: 2:32, 4:28, 2:04, 1:32, 3:24; full 14:01.

**Previews in Drive:** My-Videos-ai / Skewb / "Temp, not for YouTube" (folder made by me): six files "Preview without voice, ...", the full one a small copy (960 wide), for Drive takes about 7 MB. Upload by file reference: `sha256:HASH:/absolute/path` in `base64Content`.

**Tested:** make.py --check for all five, check.py, check.py --words, full.py --check, model.py, guide-check, guide-rules-check skewb, contact, contents-links, cheat-sheet-fit skewb, app-versions, start-size, app-version. Stills looked at for most scenes; no whole film was watched.

**Not done:** the Hebrew is a draft, nobody has gone over it. Line 21 (#315: voice, realistic Skewb, 1920 x 1080, `tools/drive_videos.py`) waits for Boaz. No paid voice before his yes.

**Lessons**
- Look at the moving film, not only at stills: the hidden faces lay over the subtitle while the Skewb shrank. `check.py --words` finds that now.
- In step 2, two up: only one of the two twisted corners fits (the other one's yellow faces the right).
- Never a letter in a spoken sentence; letters only in the row under the Skewb.
- Files only in the container: none that matter (the films can be drawn again in three minutes).
