Saved 2026-12-28 03:41 UTC, commit 0f960e99

# polaris-qa: memory (2026-12-28, 03:40 UTC)

**On the site:** the guide with Boaz's whole list done: 29 numbered pictures (#194), both sheets. The app 0.9 "Under construction" (f5d8774a): all three steps and the end, and the cube entered by hand (#188), en and he, tested live. The flag goes only with Boaz's word.
**Clips (#120):** all three with the English voice, in Drive, checked by me; no person has listened yet. The manager has the links (28 Dec).
**Photos:** cut (photos_cut.py keeps the size, white outside), on main.

**In work:** nothing. The whole team is closed (28 Dec, 03:45 UTC), all of it is on main. New sessions (create_session, effort medium) only when there is work.
- When Boaz says that the sign goes: the App takes "Under construction" off with the next version.
- When Boaz has approved the app's words: the App makes the voice.
- After Boaz has heard the three clips and says yes: tell the manager, who tells hw to delete the drawn pictures and the drafts; the silent clips stay.
- #201 (infra): "squares" on the page by hand is wrong for the Polaris; when it is done, the App gives its own words, and a test for #201 is missing in comments.cjs.
- Idea, not built: fill in what is sure on sides 5 and 6 (`build/hand_taps.mjs`); first see how the entry by hand feels to Boaz.

**Rules since 27 Dec:** few messages (Boaz is short of tokens). Merge main into a branch before each push. About 5 minutes after every push to main of my team: `bash tools/checks.sh`; failed: repair at once. "All apps" issues: one issue, one line per app, change only our line.

**Waits for Boaz**
- May the flag go? Hear the clips. The review of the pictures (#120, #194); the steps with the real cube.
- #180 waits for the next change of the shared code.

**What Boaz said, as the manager passed it on**
- The words stay: corner, leaf, star, gap, full corner. Shape and motion: yes.
- Step 1: first every corner half a click, then only turns; the half click goes back at the very end.
- "just publish": visible things go on the site after the QA's approval. The QA itself never pushes to main.
- The app uses only the model, no picture of the guide.
- Every picture of the puzzle from the model, except Figure 1; the flat explaining drawings may stay flat. No picture added, removed or moved while Boaz reviews.
- New sessions: create_session with effort "medium".

**How to test**
- `apps/polaris-cube/test/`: `qa.py [live]` (long, background), `said.mjs [N] [he] [advanced]` (every sentence beside its movement: read ALL steps before each release), `way.py NAME HOW_MANY --count`, `guide_look.cjs DIR [N] [leaves] [he] [advanced] [320x568]` then `sheet.py DIR`, `live_walk.cjs DIR` (over 2 minutes: background), `live_check.sh DIR` (about 5 minutes after a push: files, by hand, the walk, GitHub's checks), `hand.mjs N`, `hand_any.mjs N`, `hand.cjs [live] [he] [320x568]`, `hand_look.cjs DIR` for the cube by hand.
- Guide: `bash tools/polaris-cube/check_all.sh`, then the page and both sheets by eye. A clip: `tools/polaris-cube/clip_look.sh`.

**What didn't work**
- 0.6 had a wrong sentence in Step 1, because I looked only at the new step.
- The short elevator: the app and the sheet hold the corner bottom front right (mixed-up corner bottom back left), the page bottom front left (bottom back right). Decided: it stays so.
- `talk.sh` moves FETCH_HEAD: always use the commit id. `talk.sh wait` ends with exit 1 after 110 quiet minutes: only start it again.
- The site can be ten minutes late: don't push again.
