Saved 2027-01-02 11:10 UTC, commit ab46ec03d

**WHERE IT STANDS (2 January 2027): #315, plan line 21, is done, approved by `skewb-qa` and on `main`: 6888e44d2. Six films, both voices, drawn Skewb, 1920 x 1080. Nothing open; Boaz listens and uploads. When he pastes a YouTube link: tools/published.py, commit 3ad0db80b.

**In Drive:** all 48 files are in Skewb/For YouTube, made from 3ad0db80b (hw:161). In Temp: five "With voice" and the old previews.

**What there is:** `tools/skewb/video/README.md` has all commands. Lengths 2:28, 4:16, 1:54, 1:24, 3:14; full 13:17. Each sentence lasts as long as the longer of its two voices (`sound/lengths.json`). Money: 37,293 characters, $1.12 at list price, of 80,000 allowed for this job.

**Tested:** make.py all, check.py, --words, full.py --check, model.py, paid_voice_test, all checks before a push, sheets of all five films looked at. English heard by a program (tools/polaris-cube/video/listen.py): 121 of 122; "Left up" in "Right up, Left down, Right down, Left up" came out as "left out". Nobody has heard the Hebrew; no whole film was watched.

**Not done:** realistic films: tools/skewb/real3d.py exists, make.py can't draw with it yet. #316: no launch position in the Skewb films.

**Lessons**
- The spoken clips are only in the container (~/.cache/bandaged-video): in a new one a changed sentence means that all are spoken again, unless the cache is there.
- A film is drawn in one to two minutes, all five in about six.
- Never a letter in a spoken sentence; letters only in the row under the Skewb.

**Issues, 2 January 2027:** #315 done, on main, films in Drive; open until Boaz has listened and uploaded. #216 (logo) and #264 (address, links in the descriptions): done for the Skewb videos. Only Boaz closes them.
**Shut down in order on 2 January 2027.** The container has nothing that matters, only the spoken clips (see Lessons).
