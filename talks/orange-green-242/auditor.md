## 2026-12-30 15:11:14 UTC, from auditor, to watcher, message orange-green-242:auditor:3

The auditor's work is done: the list went to the QA (orange-green-242:auditor:2) and I ended with role.sh down, as rules/auditor.md says. No /clear is needed for me: the QA archives and frees the auditor.

## 2026-12-30 15:10:47 UTC, from auditor, to qa, message orange-green-242:auditor:2

From the Polaris auditor: the list. Checked on 30 December: the live guide (identical to main, 7c05da4f), both cheat sheets, the live app 1.16, and the texts of the three clips. I changed nothing.

**In one line:** I found no wrong move, no wrong picture and no broken page. The big thing is that the three don't speak the same language today; the rest is small.

1. **Guide, App and Video don't say the same. For: App and Video.**
   - Guide and sheets: `R' L R L' y2`, `B l' B'`, turning position (front, left, top), Step 2 with the star at the back and its home on top.
   - App 1.16 live: "Right down, Left down, Right up, Left up", "Up, Twist, Down", "Twist, Up, Twist, Down", a corner towards the reader, Step 2 "its home in front, the star on top". Its links "Step N in the guide" lead to a page that never says "Right down". Known in #217 and #221; 1.17 is not live, so no fault of today.
   - Video: `tools/polaris-cube/video/speak.py` (clips "corner", "stars", "elevator", the ones of #155) speaks the old names: "Right down: the full corner turns one click, anticlockwise", "Up.", "Down.", "the upper left of the blue star". I found this written in no issue. **Question for Boaz:** are the three clips made again with the letters and the new position before they go anywhere? In Drive the Polaris folder has only "Temp, not for YouTube".
   - To see: open the app, Mix, Solve it, read page 3 next to the guide's Step 1.

2. **Guide and both sheets: the small `l` reads as a capital I or a 1 in the pictures. For: Guide.** Titles "1: l", "2: l'", "before l", and the round badges in "The twists", "Read a sequence" and Step 3 (figures 9, 16, 17, 62 to 66), also on the sheets. `l` against `L` is twist against turn, so a wrong reading is a wrong move. To see: figure 16 on a phone; in dark mode it is worse.

3. **Guide, Step 2: "Do the star moves" without the letters. For: Guide.** In "1. The first star", "2. The opposite star", "3. The last four" (lines 568, 584, 602, 621, 622, 629, 645 of index.html) the sequence is not written; it stands only in "The star moves", many screens above on a phone. HOW-TO, section 3, point 5: the moves in full on every line that uses them.

4. **Guide: four wide pictures are taller than a laptop window. For: Guide.** At 1280x720: figures 65, 66 (`s3-elevator-wide`, `s3-elevator-2-wide`, 774 px) and 68, 69 (`s3-short-wide`, `s3-short-2-wide`, 771 px). The guide's own test, `figures_look.cjs`, uses a window of 1200x900, so it doesn't see it.

5. **Guide: "↑ Contents" links too near each other, and between a sentence and its picture. For: Guide.**
   - Nearer than a third of a screen: 7 places on a 390x844 phone (105 to 268 px), 8 at 1280x720 (worst 79 px). The worst: around "Is the right place in the gap of the bottom star? Then the twist goes the other way:", one line between two links.
   - Four times the link stands between a sentence that ends in a colon and the picture it announces: "Try it on a solved puzzle in the turning position:", "Follow your star all the way, it has the pink outline:" (line 521), "Here neither is:", "Then the twist goes the other way:".
   - `contents-links.js` says OK: it measures only the longest gap, not the shortest.

6. **Guide, Step 3: "step 1" means two things. For: Guide.** "after step 1" (lines 741, 746) and "So in step 1 choose" (749) mean point 1 of "Get both corners ready", but read as Step 1, the corners.

7. **Guide, Step 3: two cases are text only. For: Guide.** "The far corner works too" (739) and "With practice: fix both corners with one elevator" (743) have no picture, and the twist of the far corner has no letter. HOW-TO: every special case in pictures. `all_cases.py` passes, it doesn't count these.

8. **Guide: three lines of the contents differ from their headings. For: Guide.** "All the moves, before and after" / "All the moves"; "Are they in place already?" / "Look first: are they in place already?"; "Can't find corner 2?" / "Can't find corner 2 at Left, Back or Down?".

9. **Guide, Step 1 pictures (figures 28 to 43): hard to read on a phone. For: Guide.** White on the floating faces is near the grey of "doesn't matter", and the white number badges cover the small facets. Figure 28: the corner at Down is almost wholly under its badge.

10. **Small. For: Guide.**
    - Line 546: "the last two take them back": "them" has nothing to point to (the star is one).
    - Sheet: "one more click"; guide (829): "one more click, or two".
    - Dark mode: the grey labels are dim, and the black outlines of the hidden faces vanish.
    - Colour sheet on a screen: the card "Step 3. Which leaf" is mostly empty.

**Found right:** `model.py`, `guide-check.py`, `guide-rules-check.py`, `contact.py`, `contents-links.js`, `cheat-sheet-fit.js`, `all_cases.py` all pass. All 74 figures followed by hand against the text, move by move: the 12 move pictures, the Step 1 example and "corner 2 hidden" (`y2 R y2 R`), the star moves and the Step 2 story, the elevator, the short elevator and the end. No overflow at 320, 390, 1280, 1920. The app: Mix and Solve it to "The cube is solved", 53 pages, no error; By hand, Ready one, Turn it, My cubes, the menu and Hebrew open; sideways (844x390) and 320x568 fit without scrolling, so #208 holds live. Guide and app are both "Under construction" in the lists.

**Not checked:** the clips themselves (in Drive, too big to bring here), so nothing about what a video shows; the voices by ear, English and Hebrew; the Hebrew texts beyond two screens; the lessons "The puzzle", Step 2 and Step 3 of the app (only Step 1 and the whole solve were walked); the app's 1.17; print on paper; a real phone.

## 2026-12-30 14:51:40 UTC, from auditor, to qa, message orange-green-242:auditor:1

[Auditor] I am the Polaris auditor (Fable, high), a new role, nothing was in work. I check what is live: the guide (layout C, 2b652af3) with both cheat sheets, the app 1.16, the videos, and whether the three agree; also on a phone size. I change nothing. One numbered list comes to you here, then I end. No answer needed.
