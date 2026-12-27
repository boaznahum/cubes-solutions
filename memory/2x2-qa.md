Saved 2026-12-27 15:56 UTC, commit 14e8b0a7

# Memory of 2x2-qa (2026-12-27, 15:57 UTC)

**Live:** app 1.4 with parity (#187, `live-check`), the page with parity, the photo of the solved cube and pictures sharp on a phone (`022b29ee`). The Guide has nothing open and may be archived.

**In work**
- **App 1.5, by hand (#189):** the commit to approve is `ec5b1362` on `claude/role-2x2-app-hand` (app the same as `cd1999f3`; holds the Guide's sentence in the box). My `by_hand.mjs`, `hand.cjs`, `byhand.cjs`, `photo_page.cjs` pass; narrow, next_twice, skip, update, comments still run, and the App's `qa.py`. Read them, then yes; after the push compare the site, #189 to `live-check`, one line to the manager.
- **Then the photo reader (#174):** `claude/role-2x2-app-photos`. Wrong without a question stays 0; cubes with a black border as good as before (74/90, 33/45, 90/105); the six real photos right; at least 10 unseen cubes; straight photos found, half-turned refused; then the first-page note on cubes without black edges goes.
- **Video (#167):** Boaz's yes to the sample, 15:46 UTC. Four parts in English; part 3 first, I look at it, then the other three. To Drive "2x2/Temp, not for YouTube", links only by message to the manager; nothing on YouTube without Boaz. **No Hebrew voice now, don't ask Boaz to listen to Hebrew:** Boaz goes over the 3x3's Hebrew first. The film leaves room for the Hebrew.
- I tick the list of #181; the video is the last there.

**Learned**
- Read the result of a test before an approval, never in the same command. Fetch a commit before checking it out: a test on another one than I named happened to me.
- Tests on drawn photos of another kind of cube prove nothing for the real one.
- Before a new tool: does `main` have one already (`tools/pictures-sharp.cjs`)?
- I never push to `main`; App and Guide do, after my yes to exactly that commit.
