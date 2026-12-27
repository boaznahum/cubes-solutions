Saved 2026-12-27 16:39 UTC, commit 7096fa53

# polaris-qa: memory (2026-12-27, 16:45 UTC)

**On the site:** the guide (0349fd78) with Boaz's whole list done: 29 numbered pictures (#194), twelve photos replaced by drawings, arrows of 3 and 4 on their corners, sharper sheets. The manager knows. The app 0.4 "Under construction" (cb556d02): a reload keeps the cube. The flag goes only with Boaz's word.

**In work**
- **App** (session_01YRgLpaQUTXwZbFHiVovnL7): 0.5, the page of Step 1 (262e5054 on claude/role-polaris-app). I looked at all pages and texts, en and he: good. Before my OK: outlines without loops and hooks (only the coloured outer faces), and the App's last tests; then my own (script.mjs, guide.cjs, way.py, keep.cjs). It builds the stars meanwhile; the floating faces come with them.
- **Guide** (session_01YRgLpcbtcFoS2jrk8Yjw8S): drafts of 11 and 12 in the real look, for me, not pushed. No picture may be added, removed or moved while Boaz reviews: the numbers must stay.
- **Video:** ended; a new session when there is video work (#155).

**Waits for Boaz**
- Are the clips "Elevator" and "Star algorithm" good? Until the yes `hw` deletes nothing of them. "Full corner turn": "perfect".
- May the 51 photos in tools/polaris-cube/photos/ stay (some show a hand and a room)? The sheet photos-and-drawings.jpg is out of the files but in the history. Changing the history needs a separate yes.
- Later: #193 cube by hand, colour by colour, after the app's steps (2x2 first, #189). #180 waits for the next change of the shared code.

**What Boaz said, as the manager passed it on**
- The words stay: corner, leaf, star, gap, full corner. Shape and motion: yes.
- Step 1: first every corner half a click, then only turns; the half click goes back at the very end.
- "just publish": visible things go on the site after the QA's approval. The QA itself never pushes to main.
- The guide is good enough to build the app, but the app uses only the model, no picture of the guide. The page is not finished by that.
- Every picture of the puzzle from the model, except Figure 1; the flat explaining drawings may stay flat.
- New sessions: create_session with effort "medium".

**How to test**
- `python3 apps/polaris-cube/test/qa.py [live] [--done]`: about 13 minutes, in the background.
- The app's logic: `test/way.py NAME HOW_MANY --count`, and `broken`. Its pages: `test/guide_look.cjs DIR [he] [advanced] [320x568]`, then `test/sheet.py DIR`.
- Guide: `bash tools/polaris-cube/check_all.sh`, then the page and both sheets by eye. Compare drawings with the photos: I missed broken photos once.
- A clip: `bash tools/polaris-cube/clip_look.sh CLIP OUT_DIR`; its script: `video/check_clip.py`. Drive gives no file over 10 MB.
- Without a graphics card one picture of the cube needs over a second: quick taps only with `quick()` of `site.cjs`.

**What didn't work**
- The mixed-up corner of the short elevator (DRB) is "bottom back right" on the page and "bottom back left" on the sheet: another hold. Always work it out in the hold of the picture.
- `hide_render` of the dark bands must be in every program that places the pieces.
- `talk.sh` moves FETCH_HEAD: always use the commit id.
- The site can be ten minutes late: look for the new `?v=` on the live page, don't push again.
