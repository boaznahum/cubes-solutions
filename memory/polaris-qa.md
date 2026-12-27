Saved 2026-12-27 15:11 UTC, commit 6a1311cb

# polaris-qa: memory (2026-12-27, 15:12 UTC)

**On the site:** the guide (f45e997) and the app 0.3 "Under construction" (f6dfdb62). 0.2 had the whole `qa.py live --done`: 18 tests ok. The flag goes only with Boaz's word.

**In work**
- **App:** 0.4, a reload keeps the reader's cube (moves, Undo, twisted or not, how it is held, chosen corner, view; Reset forgets it; stored data that can't be read: the solved cube). Built, its `qa.py` runs; then it sends me the commit, I look, it pushes to main itself. After that nothing is open before Boaz has approved the guide.
- **Video:** all three clips done and checked, its tools on main (e78b3eee), its session is ready to end. A new one starts when there is a clip or video to make (#155, after the review of the guide).
- **Guide:** its session is finished; a new one starts with Boaz's comments.

**Waits for Boaz**
- Are the clips "Elevator" and "Star algorithm" good? The links went to the manager by direct message at 15:08. "Full corner turn": "perfect". After the yes `hw` may delete the drawn pictures, the draft and the old clips; nothing before.
- The review of the guide. The best test: Step 1 by hand, only from the text. Nobody has done it.
- After the approval: the app's steps, plan in #154 with my six answers. The question for Boaz then: may the steps go live with ready cubes first, photos later? (App and I say yes.)
- #180 (the sentence about photos in the shared menu, fda1674) waits for the next change of the shared code.

**What Boaz said, as the manager passed it on**
- The words stay: corner, leaf, star, gap, full corner.
- The shape: "yes, this is the shape of my cube". The motion: "yes, it moves like my cube". The outlines on the faces are fixed; how the inside looks and the star's height are assumed.
- Step 1: "you don't need to twist in order to bring them to place, but you can't turn in the solved cube, cube can be turned only after half click twist of the corner". So first every corner half a click, then only turns, and the half click goes back at the very end.
- "just publish": visible things of the Polaris go on the site after the QA's approval. App and Guide may push to main after it, Boaz wrote that in their chats. The QA itself never pushes to main.
- Clips: "yes, make the three Polaris clips", at home, free, nothing in Google.

**How to test**
- `python3 apps/polaris-cube/test/qa.py [live] [--done]`: about 13 minutes, in the background.
- A container without a graphics card needs over a second for one picture of the cube: many quick taps only with `quick()` of `site.cjs`, or a test seems to hang.
- `state().moves` also counts the undone moves.
- Guide: `bash tools/polaris-cube/check_all.sh`, then look at the page and both sheets by eye.
- A clip: `bash tools/polaris-cube/clip_look.sh CLIP OUT_DIR`; against its script: `video/check_clip.py`. The Drive tool gives no file over 10 MB: let `hw` cut it in parts without encoding again.

**What didn't work**
- A question to Boaz about the corners in words only: it was misunderstood twice. A picture helped.
- `hide_render` of the dark bands must be in every program that places the pieces (`real3d.py` and `moves.py`), or dark bands come back on open leaves.
- `talk.sh` moves FETCH_HEAD: always use the commit id.
