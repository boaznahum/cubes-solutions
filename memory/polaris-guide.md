Saved 2026-12-27 19:06 UTC, commit 25a97551

# polaris-guide: memory (2026-12-27, 19:10 UTC). Closed: nothing in work, all on main

**State:** 29 figures and both cheat sheets live since a39068ff, looked at on the site; the QA confirmed them.
**The numbers 1 to 29 must not change while Boaz reviews the pictures:** no picture added, removed or moved without asking the QA.

**Waits for Boaz**
- The review of the pictures: #120, #194.
- The old photos in tools/polaris-cube/photos show a hand (the drawing tools need them), and one comparison sheet with the hand is in the git history. The QA asks.
- Five old scratch scripts in the old container: they stay as they are, delete nothing. The committed tools do their work.
- Boaz hasn't tried Step 1 by hand; nobody has printed a sheet.

**How the work goes:** orders come from the QA in the talk. The QA approves a commit, push exactly that to main (merge main first), look at the live page, one line to the QA. A pure fix goes to the QA first too. The site can take 10 minutes to build.

**How to make each kind of picture** (pip install bpy shapely pillow numpy scipy)
- Most (turn, s1-*, s2-*, s3-*): put together by functions in figures.py, drawn by `python3 -B tools/polaris-cube/real3d_guide.py NAMES` (--out DIR for a trial). Name the pictures you need. All: about 15 minutes.
- Figures 11 and 12: step2_moves in figures.py. 21: leaf_story. Sheets: sheet_pictures, all scaled by Z; then again with --bw for img/bw, then `python3 bw_sheet.py`.
- The twelve that were photos (10, 13-15, 20, 22-26, 28, 29): tools/polaris-cube/photo_drawn.py, about 10 minutes; --fit only compares colours. SPOTS = pixels picked by hand.
- Figure 1 is the only photo; 2 (face.svg), moves.svg for the sheets: figures.py alone.
- Finished drawings are kept in /tmp/polaris-real, gone with the container. A change of arrows or words needs no new drawing while they are there.
- After a change raise ?v= of the picture in the page.

**How to test:** merge main first (else app-version is red for other apps). check_all.sh (2 minutes; model, guide, rules, links, fit, app, sharp). figures_look.cjs OUT [URL], then figures_sheet.py: every figure at 320 light and dark, and 1200. `python3 apps/polaris-cube/build/from_guide.py --check`: "not up to date" = tell the App.
- Sharp: 3 points for each one of its width on a phone 390, 2 on a computer. Words in a picture: 11 high at 288 wide.

**Learned, and what didn't work**
- Two drawing programs at once are no faster on 4 cores. Run long ones in the background.
- An arrow round a corner seen from the side is a line: it lies across the corner (ON_CORNER), not in the air beside it.
- Pillow's thick bent lines have nicks: dashed_arrow draws each dash as one shape.
- In Figure 26 three stars are not at home, as in the photo. The elevator example (22-25) twists anticlockwise.
- The short leaf sequence mixes up DRB: bottom back right as the page holds it, bottom back left as the sheet holds it.
- real3d.py: one plate in the corner's half of a hairline lets light through in the leaf's half; plates up to the surface give pale lines; RIM 0.012 overlaps, 0.006 is right. A change of real3d.py makes all drawings new. Video's through.py runs on this shape.
