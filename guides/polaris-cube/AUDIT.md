# Polaris: the auditor's results

Two audits on 30 December 2026, by the Polaris auditor (role `polaris-auditor`, `rules/auditor.md`). The auditor changed nothing of the guide, the app or the videos: it only looked and wrote these lists. This file is where the results are kept; the same texts are the messages `orange-green-242:auditor:2` and `orange-green-242:auditor:4` in the Polaris talk.

**How it is handled** (Boaz, 30 December 2026): as **one** task, "go over the auditor's results", which the QA puts in the manager's queue. Not one entry for each point.

**How it stands on 30 December, 18:12 Israel time**

| | Checked on | Points | Open |
|---|---|---|---|
| Second audit | `1a13edcb` (what the site served) | 15 | all 15: nobody has worked on them yet |
| First audit | `7c05da4f` | 10 | point 1 (App and Video). Points 2 to 10 were done in `0548786b` and found right in the second audit |

Point 1 of the first audit: the app's new move names are its version 1.17, not live then; for the clips Boaz answered on 30 December: "everything should be according to the new guide and match the application", so the three clips are made again.

Who works on a point writes here, under the point, what was done and in which commit.

## Second audit: 15 points, the worst first

Since the first audit the guide had its points 2 to 10 fixed, 76 figures (two new: the far corner, the ring) and one new line on both cheat sheets. Not reported again, because known: the live app is 1.16 with the old move names, the three clips speak the old names, no video has the new position.

**Faults**

1. **Dark mode: Figure 2 lost its labels. For: Guide.** The new rule gives every picture a light card in dark mode, but `img/face.svg` has its own dark rule that turns its words and cut lines light. Light on light: "star centre (1)", "corner piece (4)", "leaf (8)" and the title are gone. See it: a phone in dark mode, "Check your puzzle". It came with the dark-mode fix.

2. **Figure 68 (the ring) shows places on the corner, the reader sees places on the puzzle. For: Guide.** With `B l' B'` the eye sees: the leaf in the top gap stays, the leaf from `d` lands in the **left** gap, and the leaf of the left gap goes to the front gap. The arrows 2 and 3 show the top gap and "top to front". The text under it explains it, the caption and the picture don't. Better: say it in the caption, or add the "after" picture, which would also show that both corners are finished.

3. **"The far corner works too": "The turn leaves three corners where they are". For: Guide.** It leaves four ("A turn, and what it cuts": 3 corners and the one straight through). Better: "cuts past three corners".

4. **Step 1 pictures change size from one to the next. For: Guide.**
   - Phone: in figures 32, 35, 40, 42 (`s1-ex-4`, `s1-ex-6`, `s1-hid-2`, `s1-hid-4`) the puzzle is about a third smaller than in the pictures before and after, and corner 3 at Back is a few pixels.
   - Laptop, 1280x720: figure 39 (`s1-hid-1`) is 686 px high, 716 with its caption; its neighbours are about 570.

5. **The five 2x2 pictures of Step 3 fit a window of 720 px with 30 px to spare. For: Guide.** Figures 65, 66, 67, 70, 71 are 684 to 691 px, 714 to 744 with the caption. A 1366x768 laptop shows about 650 px of page.

**Could be better: Guide**

6. **"The story" table on a phone.** Four columns in 350 px: one or two words a line. Its words also differ from the sections: "The last corner may need one more sequence" (section: in most solves, one or two corners), "gets one more click" (section and sheet: "one more click, or two").

7. **The half click: say the way in words.** The guide says "as the arrows show" and "the other way round than at the start". App and clips say "anticlockwise" and "clockwise".

8. **The far corner.** Point 1 twists a corner that has no letter and that you can't see. Say "by hand", and that the leaf must be out of the top star's gap here too (it is only in "Get both corners ready").

9. **Step 1: the sheet and the guide teach "which corner comes next" in two ways.** The sheet: from white, anticlockwise, with the picture `s1-order`. The guide: the map, and that rule only in a note, without the picture. The picture would help the note.

10. **Links to the contents.** 13 sub-sections end with one or two paragraphs after their last link, not with the link (rule: at the end of every sub-section): for example "All the moves", "The elevator", "With practice". Two links are nearer than a third of a screen: round "The first corner" (209 px phone, 158 px laptop) and "The turning position" (233 px laptop); both sections are one paragraph.

**Could be better: the cheat sheets**

11. **A4 has room.** The third column is 40% empty, while the pictures of Step 1 and Step 2 are small (the letters on the black and white star picture are very small). The grey word "front" touches the line under both Step 3 pictures.

12. **Black and white: B and R are a colour and a move.** "Letters are colours" in the legend, but `B` in a ring is the Back corner, and `B`, `R` in the text are turns. One more phrase in the legend: letters in a ring are corners.

13. **The new line is very short.** "Leaf belongs at the bottom back left: twist its place into the back star's gap." Better: "The leaf belongs at the corner at the bottom back left: twist that corner until ...".

**Video** (new: I could open two clips, "Elevator, English voice" and "Full corner turn, English voice")

14. **For the new clips. For: Video.**
   - Nothing marks the leaf, its place or the three corners: no pink, no cyan, no letters, no hidden faces. After the elevator you can't see what moved. Guide and app outline it.
   - The text on the picture is 40 px high on 1080: about 8 px on a phone.
   - The elevator clip shows a still cube for its first 9 seconds, and has no voice in its last 7 (of 37).
   - It is held with the blue star in front; the guide's Step 3 has yellow in front.
   - `speak.py`, stars: the whole puzzle goes half way round once; the guide's star moves end with a second `y2`.

**App** (1.16, live)

15. **Words that differ from the guide's, beyond the move names. For: App.** Check that 1.17 has them right.
   - Step 3 says "at an opposite corner", "the opposite corner of one of its stars"; the guide says "diagonal corner".
   - The end: the app gives a wrong corner its click before closing, the guide after it. Both work; say it one way.
   - On a 390x664 phone the puzzle of the lessons is about 190 px wide, with about 110 px empty under it.

**Found right:** the first audit's points 2 to 10 are done: the small `l` has a tail in every picture, the star moves stand in full in all seven places, no link between a sentence and its picture, "step 1" has one meaning, the contents equal the headings, the two text cases have pictures. `check_all.sh`: all checks pass (model, cases, guide, rules, links, fit, sharp, app). `B' l' B`, `B' l B` and the ring of three leaves: followed in the model against the text, the two new pictures and the new line of both sheets. No overflow at 320, 390, 768, 1280, 1920; no broken link, no double id. Both sheets: one page on A4, good on a phone, also in dark mode. App: the lessons "The puzzle" (7 pages) and "If you turn the wrong corner" open without an error; every sentence of the four lessons and of one Step 3 solve read.

**Not checked:** "Star algorithm, English voice" (15.9 MB, the connector stops at 10); the voices by ear (only loudness and pauses of one clip); the trial clips in "Temp, not for YouTube"; the app's Hebrew, its Step 1 and Step 2 pages this time (walked in the first audit), its 1.17; print on paper; a real phone.

**The Guide's points, 31 December 2026** (branch `claude/polaris-audit-fixes`):

- Done: 1 (no dark colours in `face.svg`), 5 (the two elevator pictures 540 px wide), 6 (the table is a list on a phone; the same words as the sections), 7 (anticlockwise at the start, clockwise at the end, on both sheets too), 9 (`s1-order` in the guide, now figure 31, so every later number is one higher), 10 (every section ends with the link), 12.
- 4: done. The pictures of Step 1's examples keep only the hidden faces that show something of their subject, so the puzzle is larger on a phone, and equally large on a computer.
- 10, left as it is: links near each other round a section of one paragraph, and in "Get both corners ready", where a phone needs both.
- 3 and 8: gone, the new Step 3 (#227) has no far corner. 2 and 13: their picture and line were made new with #227.
- 11: done. Larger pictures on both sheets on paper, and room under the word "front". Larger text too would need a second page on Letter.

## First audit: 10 points

Checked: the live guide (identical to `7c05da4f`), both cheat sheets, the live app 1.16, and the texts of the three clips.

**In one line:** no wrong move, no wrong picture and no broken page. The big thing was that guide, app and video didn't speak the same language; the rest was small.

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

## To check again

- Everything at once: `bash tools/polaris-cube/check_all.sh` (over a minute). Is the site a commit: `python3 tools/polaris-cube/live_same.py COMMIT`.
- The guide as a phone reader: `python3 tools/polaris-cube/phone_page.py OUTDIR`, and look at every sheet.
- Picture heights, links to the contents, contents against headings, at five window sizes: `NODE_PATH=$(npm root -g) node tools/polaris-cube/audit_measure.cjs`.
- Dark mode on a phone and both sheets as A4: `NODE_PATH=$(npm root -g) node tools/polaris-cube/audit_look.cjs OUTDIR`.
- Every sentence the app says, without walking it: `node tools/polaris-cube/audit_said.mjs`.
- A clip under 10 MB: fetch it from the Drive folder "Polaris Cube", then `ffmpeg` for a sheet of stills (`fps=1/3,scale=640:-1,tile=4x3`) and `silencedetect` for the pauses.
