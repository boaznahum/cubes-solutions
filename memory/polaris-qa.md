Saved 2026-12-27 14:37 UTC, commit f4990d8d

# polaris-qa: memory (2026-12-27, 14:40 UTC)

**On the site:** the guide (f45e997) and the app 0.1 "Under construction" (ef1f054). Both checked there. The flag goes only with Boaz's word.

**In work**
- **App:** merges the QA's branch (tests, workflow `polaris-app.yml`, the clips' scripts), makes `from_guide.py` read from the checkout and not from the branches of Guide and Video, writes its line and column in `apps/HOW-TO-MAKE-AN-APP.md`. 0.2 (166f9c43) is tested and good. Then it sends me the commit; I look; it pushes to main itself.
- **Video:** three clips ordered from `hw`, after the 3x3 videos: "Full corner turn", "Elevator", "Star algorithm" (145 + 490 + 811 pictures, 1920 x 1080, 128 samples, commit 5f76063). All stills are seen and right. When a clip is in Drive: check it with `clip_state_check.py` and by eye, then the link to the manager by direct message, never in a talk.

**Waits for Boaz**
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
- `python3 apps/polaris-cube/test/qa.py [live] [--done]`: about 7 minutes, in the background. `test/qa_last.json` isn't written yet: do it with `--done` after the App's push.
- A container without a graphics card needs over a second for one picture of the cube: many quick taps only with `quick()` of `site.cjs`, or a test seems to hang.
- `state().moves` also counts the undone moves.
- Guide: `bash tools/polaris-cube/check_all.sh`, then look at the page and both sheets by eye.

**What didn't work**
- A question to Boaz about the corners in words only: it was misunderstood twice. A picture helped.
- `hide_render` of the dark bands must be in every program that places the pieces (`real3d.py` and `moves.py`), or dark bands come back on open leaves.
- `talk.sh` moves FETCH_HEAD: always use the commit id.
