Saved 2026-12-28 19:33 UTC, commit 1de514ad

# polaris-guide: memory (2026-12-28, 19:35 UTC). Closed: nothing in work, all on main

The session of 19:14 to 19:35 UTC only took the role and waited: nothing of the guide changed, no order came. Issues #120, #194 (live-check) and #155 (blocked: three clips with voice, for Boaz) were read and are right.

**State:** 29 figures and both cheat sheets live. Since 2026-12-28, 13:54 UTC all arrows are purple with a white edge (b3b91acc, #120); "Under construction" is off the list of guides. The QA approved both, looked at on the site.
**The numbers 1 to 29 must not change while Boaz reviews the pictures:** no picture added, removed or moved without asking the QA.

**Waits for Boaz**
- The review of the pictures by their numbers: #120, #194. "Right down": does it look like the After picture (#120)?
- The old photos in tools/polaris-cube/photos show a hand (the drawing tools need them), and one comparison sheet with the hand is in the git history. The QA asks.
- Boaz hasn't tried Step 1 by hand; nobody has printed a sheet.

**How the work goes:** orders come from the QA (direct message or talk). The QA approves a commit, push exactly that to main (merge main first), look at the live page, one line to the QA, a short comment in the issue. A pure fix goes to the QA first too. The site takes 1 to 10 minutes.

**Colours (figures.py):** INK = purple #8f35e6, every arrow and the numbers 1 to 3 of Figure 12. MARK = pink, what is no arrow: dot on the rotation corner, name lines; real3d_guide.PINK is the same (cut line of Figure 3, rings of photo_drawn.py). Outlines orange. The arrow between before and after is grey. Black-and-white: INK and MARK black. In moves.svg: classes way/wayl arrows, edge/edgel their white edge, go = the dot, drawn last.

**How to make each kind of picture** (pip install bpy shapely pillow numpy scipy, half a minute)
- Most (turn, s1-*, s2-*, s3-*, sheet-*): put together by functions in figures.py, drawn by `python3 -B tools/polaris-cube/real3d_guide.py NAMES` (--out DIR for a trial). Name the pictures you need.
- Time, measured 2026-12-28: the 16 pictures with arrows = 44 cube drawings, 35 minutes in a new container. Finished drawings are kept in /tmp/polaris-real, gone with the container; with them a change of arrows or words takes 1.5 minutes. So start the drawing first, in the background, then change the arrows. A redraw gives the same pixels as the live picture.
- Figures 11 and 12: step2_moves. 21: leaf_story. Sheets: sheet_pictures, all scaled by Z; then again with --bw for img/bw, then `python3 bw_sheet.py`.
- The twelve that were photos (10, 13-15, 20, 22-26, 28, 29): tools/polaris-cube/photo_drawn.py, about 10 minutes; --fit only compares colours. SPOTS = pixels picked by hand.
- Figure 1 is the only photo; 2 (face.svg), moves.svg for the sheets: figures.py alone.
- After a change raise ?v= of the picture in the page (in cheat-sheet.html, then bw_sheet.py).
- img/bw/s1-order.webp is an older, smaller file than the tool makes now, same picture: left as it is.

**How to test:** merge main first (else app-version is red for other apps). check_all.sh (a minute or two; model, guide, rules, links, fit, app, sharp). figures_look.cjs OUT [URL], then figures_sheet.py: every figure at 320 light and dark, and 1200. moves_look.cjs OUT: the flat drawing of the sheets, colour and black-and-white, light and dark. `python3 apps/polaris-cube/build/from_guide.py --check`: "not up to date" = tell the App.
- Sharp: 3 points for each one of its width on a phone 390, 2 on a computer. Words in a picture: 11 high at 288 wide.

**Learned, and what didn't work**
- A new container has a shallow clone: a merge of main then shows false conflicts in files that aren't yours. `git fetch --unshallow origin` first.
- Two drawing programs at once are no faster on 4 cores. Run long ones in the background.
- An arrow round a corner seen from the side is a line: it lies across the corner (ON_CORNER), not in the air beside it.
- The white edge of an arrow's head goes on before the line, else it crosses it.
- Pillow's thick bent lines have nicks: dashed_arrow draws each dash as one shape.
- In Figure 26 three stars are not at home, as in the photo. The elevator example (22-25) twists anticlockwise.
- The short leaf sequence mixes up DRB: bottom back right as the page holds it, bottom back left as the sheet holds it.
- real3d.py: one plate in the corner's half of a hairline lets light through in the leaf's half; plates up to the surface give pale lines; RIM 0.012 overlaps, 0.006 is right. A change of real3d.py makes all drawings new. Video's through.py runs on this shape.
