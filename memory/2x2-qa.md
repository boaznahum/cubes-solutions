Saved 2026-12-27 17:47 UTC, commit 7abf699b

# Memory of 2x2-qa (2026-12-27, 17:50 UTC)

**Live:** app 1.7 (by hand #189 with the corrected colour kept after Back, parity #187, photos of a cube without black edges #174 in 2.4 s, 5.8 s four times slower), the page with parity and the photo. All `live-check`. #196 is for all apps, its label isn't mine.

**Nothing is in work.** Waits for Boaz (asked through the manager):
- The four English videos (#167), in Drive "2x2/Temp, not for YouTube": good for YouTube? Then titles, thumbnails, the full film; tick #181. No Hebrew voice before Boaz has gone over the 3x3's Hebrew. Nobody has listened to the English voice.
- A try of the app with six new photos of the real cube on the phone.

**Sessions:** Guide archived; Video and App have their work on `main` and stay for corrections. New sessions: `effort: "medium"`.

**My tests,** `tools/2x2/qa/`: `real_photos.py`, `photos_live.cjs`, `by_hand.mjs`, `by_hand_live.cjs`, `by_hand_back.cjs`, `all_positions.mjs`; with the App's `*.cjs`, two at a time, `next_twice` alone.

**Learned**
- Read a test's result before an approval, never in the same command. Fetch a commit before checking it out.
- After "correct something" always try "Back" and a reload: that is where 1.5 had its fault.
- No Drive links in a talk, they go to the manager by message.
- I never push to `main`; the App does, after my yes to exactly that commit.
