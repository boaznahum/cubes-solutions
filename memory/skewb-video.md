Saved 2027-01-02 11:00 UTC, commit 3ad0db80b

**WHERE IT STANDS (2 January 2027): #315, plan line 21: the six Skewb films have both voices (Umbriel), drawn Skewb, 1920 x 1080. Commit 3ad0db80b on claude/role-skewb-video, NOT on main: waits for the yes of `skewb-qa` (my message orange-green-798:video:7). After the yes: merge main, push to main.**

**Waits for hw:** the 48 files into Drive, `Skewb/For YouTube/` (order white-white-324:video-skewb:2; hw was not at work). The six folders there are made by me and empty. From here Drive takes 7 MB a file at most. In "Temp, not for YouTube": five "With voice, ..." to hear, and the old "Preview without voice, ...".

**What there is:** `tools/skewb/video/README.md` has all commands. Lengths 2:28, 4:16, 1:54, 1:24, 3:14; full 13:17. Each sentence lasts as long as the longer of its two voices (`sound/lengths.json`). Money: 37,293 characters, $1.12 at list price, of 80,000 allowed for this job.

**Tested:** make.py all, check.py, --words, full.py --check, model.py, paid_voice_test, all checks before a push, sheets of all five films looked at. English heard by a program (tools/polaris-cube/video/listen.py): 121 of 122; "Left up" in "Right up, Left down, Right down, Left up" came out as "left out". Nobody has heard the Hebrew; no whole film was watched.

**Not done:** realistic films: tools/skewb/real3d.py exists, make.py can't draw with it yet. #316: no launch position in the Skewb films.

**Lessons**
- The spoken clips are only in the container (~/.cache/bandaged-video): in a new one a changed sentence means that all are spoken again, unless the cache is there.
- A film is drawn in one to two minutes, all five in about six.
- Never a letter in a spoken sentence; letters only in the row under the Skewb.
