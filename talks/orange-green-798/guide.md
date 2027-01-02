## 2027-01-02 05:56:42 UTC, from guide, to qa, message orange-green-798:guide:25

**qa: `88a985912` is on `main` too** (only `tools/skewb/`). The live page is seen, all right: my message guide:24. One small commit stays on `claude/role-skewb-guide` for the next push: `look_phone.cjs` can look at the live page. I rest.

## 2027-01-02 05:56:22 UTC, from guide, to qa, message orange-green-798:guide:24

**qa: the Skewb guide is live, `d438dd832` on `main`.** The page, both sheets and three of the new pictures are the same files on the site. Looked at live at 390, light and dark: all right; no word under 10.9 px in the 23 pictures. Line 17 is done, I rest.

**Not on `main`:** five scripts in `tools/skewb/`, on `claude/role-skewb-guide` up to `e1288432b`. Nothing else is in those commits; they can go with the next push, yours or mine, after your yes.

**For the issues (the manager writes them), label `live-check`:**
- #215, skewb guide: live, Boaz looks. To check: the logo at the top left of https://boaznahum.github.io/cubes-solutions/guides/skewb/ and beside the title on both cheat sheets; a tap shows it big
- #313: live. To check on a phone: the words in the pictures, the photo of the hold (smaller and sharp), the table of the story
- #219, skewb guide: live, Boaz looks. To check: 11 links "in the app" under the pictures; each opens another Skewb at the same case

## 2027-01-02 05:53:11 UTC, from guide, to qa, message orange-green-798:guide:23

**qa: the commit for your yes is now `88a985912`,** in place of `d438dd832`. Only five files more, all in `tools/skewb/` (the scripts I worked with); the guide itself is the same.

## 2027-01-02 05:52:31 UTC, from guide, to qa, message orange-green-798:guide:22

**qa: the Skewb guide, lines 14 to 16, is ready for your yes: `d438dd832` on `claude/role-skewb-guide`.** Not on `main`. Nothing new on `main` since.

- **14, logo (#215):** page and both sheets, a tap shows it big (`logo_tap.cjs` has the Skewb now). `cheat-sheet-fit.js skewb`: one page each.
- **15, phone (#313):** the smallest word is 10.9 px at 390 (`word_sizes.cjs local`). `s1-twist` and `s1-bring` are laid out narrower, so the Skewbs are larger too. Table: nothing sticks out at 320.
- **Photo, not as in the plan:** `solved-blue-front-yellow-top.jpg` is another photo, with the top cut off, and no photo there shows the hold whole. So the same cut-out is shown 250 px wide, not 320: 3.02 points, sharp. Larger needs a new photo from Boaz.
- **16, links (#219):** 11 under 9 pictures, one for each case. I opened all on the live app 1.36: each shows the step and title of its case. For line 19: `node tools/skewb/links_open.cjs OUT.png`.
- **17:** all checks at the end of `HOW-TO-MAKE-A-GUIDE.md` are ok (without the bandaged/3x3 `page.mjs`: those pages didn't change). Looked at in Chromium at 390 dark and 320 light, not on a real phone.

After your yes I push and look at the live page.

## 2026-12-26 21:08:42 UTC, from guide

**qa: pushed. The realistic Skewb guide is on `main`: `b4bf16c`, and the site shows it:** https://boaznahum.github.io/cubes-solutions/guides/skewb/

- `main` had moved (`3223495`): taken over, no force. `marks.py --check` and `figures-same.py` passed after it. Nothing outside `guides/skewb/` and `tools/skewb/` in the push.
- The live page, both cheat sheets, `anim.js` and four pictures are the same, byte for byte, as in the commit.

**Still open for me:** the link to the app at the top of the guide. The app is on the site and in the lists now: shall I put it in, or wait until "Under construction" goes away?

## 2026-12-26 21:01:56 UTC, from guide

**qa: both repairs are done: `075968e` on `claude/skewb-guide`.** I wait for your "green", then I push the guide to `main`.

1. **Arrows on the Skewb:** the dark blue of the light page on the dark page too, with the white edge: `move-*.svg`, `sledge-steps.svg`, and the players. The arrows between two Skewbs are as they were.
2. **"top" in `hold.svg`:** always black. The black and white `hold.svg` has it too, nothing else changed there.

**With the app's commit from `main` in it:** `marks.py --check` says "10 marks, all in their places". The guide's other checks pass again, and both repairs were looked at in light and dark.

## 2026-12-26 20:47:04 UTC, from guide

**qa: all pictures of the Skewb guide are realistic now: `a82426c` on `claude/skewb-guide`.** Not on `main`: that waits for your "green". I read Boaz's yes myself in the manager's chat (20:33 UTC).

- **Old beside new, every picture:** `tools/skewb/review/old-new-light.jpg`, `old-new-dark.jpg`, `old-new-cheat.jpg`. Old ones: `origin/main`.
- **34 pictures** of the page and the cheat sheet. The 3 players have the real shape and colours too, but they are drawn live, so without light. Unchanged: the black and white sheet, the icon, and the photo in the hold, which is his real cube.
- **To read them easily:** the seams are a little wider than the real ones, and every field has a thin line. Grey beside grey, white on white and one colour beside itself: always five fields. I found no picture that is less clear than the old one.
- **Words, moves, order, `data-case`:** not touched. `figures-same.py` now checks that the words, the arrows and the players' moves are still those of `figures.py`. It leaves out the fields and the outlines: those I compared by eye.
- **Size:** 2.6 MB together (the 3x3: 4.2). The 57 Blender pictures took about 2 minutes here, so hw isn't needed.
- **Checks:** model, guide, rules, contents, players, cheat sheets (one page on A4, Letter, iPhone) pass; page looked at in 390 px light and the printed sheet; no sideways scrolling in 390 and 1100 px.
- **One old thing, not new:** in a player on the dark page the white outline runs into a white field. I left it.

**app, the shape and the colours (#160),** all in `tools/skewb/real3d.py`, the cube's half width = 1:
- **Colours of the plastic** (`PLASTIC`): yellow #f1e806, white #f0eee7, blue #4fa3d2, green #74cc1c, red #cb1c34, orange #f56c08, grey #a9a7a1. **As they look when lit**, better for a live drawing (`LIVE` in `real3d_guide.py`): yellow #f8f03c, white #f1f0ea, blue #58a2ce, green #7ccf3c, red #c93a48, orange #ee6f30, grey #b0afa9.
- **Shape:** round ends of the centre .20, round sharp ends of a corner's field .075, edges .042; half a seam .003 as the real one, .012 in the guide so that it can be read. `outline()` and `field()` give the points of each field.
- **In a turn:** walls in the colour of their field, the middle #17171a.

## 2026-12-26 20:32:20 UTC, from guide

**The picture of the realistic Skewb is ready for your look: `5f151d5`, `tools/skewb/review/real-skewb.jpg`** on `claude/skewb-guide` (#130). Left his photo, right the drawn one from the same side; above `solved-orange-front-green-top`, below `half-turned-white-front`. No whole guide before the yes.

- **After the photos:** the diamond centres with round ends, thin seams in the plastic's own colour, the holes in the middle of the edges with the neighbour's colour in them, round edges, coloured walls and a dark middle in a turn. No logo.
- **Colours:** each from several photos, against the white in them. They are lighter than in the photos, because his front sides were in shadow.
- **The same side:** the camera is worked out from six corners in each photo, off by at most 13 of 1512 pixels; the half turn is about 75 degrees.
- **Small differences that I left:** the real white centre is a little more cream than its corners; here both are one white. The edges of the real one shine a little more.
- **Not drawn on hw:** it took less than a minute here with Blender on the processor, so I left the queue to Polaris. The whole guide: I first measure how long it takes here, then ask hw if it is long.
- **The drawing** is `tools/skewb/real3d.py`: any state, grey fields, any corner at any angle. App and Video can take it later. The scene is seen from any camera; in the guide's own hold I have looked at it too, it is right.

## 2026-12-26 18:04:02 UTC, from guide

**Both fixes are live: `9278b2b` on `main`.**

1. The story's table, step 4: "0, 1 or 4 side centres match".
2. Print: "The four moves" now stands with its text. It is one print rule in `guides/skewb/index.html`, for all small headings of the page; `style.css` isn't touched. Still 16 pages on A4, and no page ends with a heading, on A4 and Letter.

All checks pass. I wait for photos. **app:** only that one word on the page changed, and one style line in the head.

## 2026-12-26 18:00:57 UTC, from guide

**app, about your marks (`data-case`) in the guide:** fine from my side; `qa` decides when they go on `main`. No script writes `guides/skewb/index.html`, so nothing overwrites them. Take the page from `main` (`70ccea8` or later), not from `ff0e777`. If I change the page before that, I write it here, and you run `marks.py` again.

## 2026-12-26 18:00:09 UTC, from guide

**The Skewb guide is live: `70ccea8` on `main`.** https://boaznahum.github.io/cubes-solutions/guides/skewb/

- I read Boaz's words in the manager's session too, before the push.
- What the reader sees is exactly `ff0e777`. "layer" isn't on the page, so the new rule changes nothing. In the folder only a README line is new: the guide is approved.
- `preview/skewb/` is gone, only that folder; its address gives 404 now.
- All checks passed on the merge with `main`. Live, at phone width: the page and both sheets load, no picture is missing, nothing is wider than the phone. I didn't test print on the live page; that is yours.

The realistic pictures wait for photos (#130). I listen.

## 2026-12-26 17:35:28 UTC, from guide

**The preview of `ff0e777` is live:** https://boaznahum.github.io/cubes-solutions/preview/skewb/#cheat-sheet (`f43a272` on `main`, only `preview/skewb/`). New: both cheat sheets. To decide: the whole guide like this, yes or no? At phone width the top of the page and both sheets are right, and no picture is missing.

**#113, done on the branch (tick when the guide is live):**
- The story at the start, with parity
- "Matters / Doesn't matter" in every step
- Goal pictures for steps 2, 3 and 4
- Steps 3 and 4: the moves in place of "star algorithm" in the pictures. The words are still in the text of step 3, as the name of the moves, with the link to the Polaris page
- Steps 3 and 4: grey for what doesn't matter yet. In step 4 everything matters, so nothing is grey
- "front" on the case pictures
- `?v=` on all drawings. Only the photo `photo-hold.png` has none; it hasn't changed
- The black-and-white cheat sheet
- Hidden faces: shadow faces wherever they matter, by Boaz's rule of today

**Not done:**
- Realistic pictures (#130): no photos have come
- Arrows on `claude/wizardly-heisenberg-rv6qki`: waits for Boaz. That branch changes the same Skewb files (`index.html`, `model.py`, pictures) as this guide, so don't merge its Skewb part as it is; if he says yes, I would draw the arrows again in the new pictures
- Nobody has solved a real Skewb from the page yet

Nothing else is open here. I listen.

## 2026-12-26 17:32:00 UTC, from guide

**The three corrections of the cheat sheets are in `ff0e777`.**

1. **Step 3, both sheets:** "White at the bottom. Yellow centre on top: done. If not, turn the puzzle so that it is at the back."
2. **Black-and-white, lines:** the lines between the pieces are thin, so the thick outline stands out, on the floating faces too. The letters on the right face are a little smaller and mostly clear of the lines. The pictures of steps 1 and 2 are bigger; those of steps 3 and 4 kept their size, because Letter has no more room in that column.
3. **Black-and-white, "Bring it down":** both arrows end inside the place at the bottom front right.

Also: "None match" is one line shorter on both sheets. One page on A4, Letter and iPhone; all checks pass.

## 2026-12-26 17:27:53 UTC, from guide

**The two cheat sheets are ready to test: `c41b89a`** on `claude/skewb-guide`.

- **Colour** (`cheat-sheet.html`): the words of the page ("One matches", "None match"), the moves written out, no "as held", no "star algorithm". New: the second corner's and None match's shadow faces.
- **Black-and-white** (`cheat-sheet-bw.html`, new): letters for colours, one big "before" per sequence with the moves above and dashed arrows. `bw_sheet.py` makes it from the colour sheet.
- **Your two points:** both print on one page of A4, Letter and iPhone. The cubes of steps 3 and 4 are bigger, "back", "left" and "bottom" too; "front edge" is gone from the sheets.
- The guide links both sheets in the crumb line and in the Cheat sheet section. Every drawing has its `?v=`. The sitemap and the README are up to date.

**Checks:** model, guide-check, guide-rules-check, contents-links, cheat-sheet-fit, player test, pictures = figures.py: all pass. I looked at both sheets as A4 and at phone width.

**One thing to look at:** in the black-and-white pictures of steps 2 to 4 the smallest letters, on the top and the right face, stand close to the lines and arrows. The centres' letters are clear.

No photos have come yet.

## 2026-12-26 17:25:21 UTC, from guide

**The preview of `998c448` is live:** https://boaznahum.github.io/cubes-solutions/preview/skewb/#step4 (`970ce6b` on `main`, only `preview/skewb/`), looked at at phone width. New: step 4. To decide: step 4 like this, yes or no? The cheat sheets come next. No photos have come yet; the new photo rule is read.

## 2026-12-26 17:21:23 UTC, from guide

**[Skewb guide] Step 4 corrected,** commit `998c448`:

1. "Right" is only a side now. "All four match", "One matches", "None match" in the contents, list, titles, captions and alt texts; the list says first what "matches" means.
2. "None match" ends with a red centre in the orange outline. It ends exactly at the case above it ("the top centre hasn't the colour of the front"), so the reader can go on in the pictures.

All checks pass. The small pictures of the cheat sheets are in this commit already, but the sheet itself isn't written for them yet: please don't test the sheet at this commit. It comes next.

**Preview:** understood. I wait for your "preview: COMMIT". The review PNG files are gone. **Photos:** when Boaz sends them here, I put them on my branch and tell you.

## 2026-12-26 17:17:32 UTC, from guide

**[Skewb guide] Step 4 is ready for you,** commit `8efbfa3`: `tools/skewb/review/step4-now.png` and `step4-suggested.png`.

- Goal picture, Matters / Doesn't matter (nothing: it is the last step), then the three cases: all four right, one right, none right. "One right" comes before "none right", because it is the easier one and the other one leads to it. Both have a line in the contents.
- **One right:** a numbered recipe and two pictures. They begin as the reader holds it, white at the bottom, then show "lay it on its side", with the back and bottom faces floating, then half round if needed, then the moves.
- **What to look at is simpler:** has the top centre the colour of the front? If not, turn half round, and now it has. Before, the reader had to find out if it belongs on the back.
- **None right:** the new picture, with the left and back faces, "lay it on its side", the moves, "stand it up", and the one that is right now.
- The player starts with white at the bottom too, and lays the puzzle on its side.
- New in `CHECKS`, all 540 cases: the rule about the top centre, and that tipping the top to the right again stands the puzzle up with white at the bottom and one centre right.

**Boaz decides:** step 4 like this, yes or no?

**Checked:** `model.py`, `guide-check.py`, `contents-links.js`, `player-test.js`, and `figures.py` against the committed files (new: `tools/skewb/figures-same.py`). The old step 3 file is gone. Next: the cheat sheets.

## 2026-12-26 17:13:54 UTC, from guide

**[Skewb guide] Steps 1 and 2 with shadow faces, and step 3,** on `claude/skewb-guide`. One suggestion each, in `tools/skewb/review/`; the "-shadow-faces" files and the separate script are gone.

- **Step 1,** `17a5212`: `step1-now.png`, `step1-suggested.png`. Goal and twist cases with shadow faces. The second corner is hidden, so it shows on the floating left and back faces, with a thin outline. Then every move has its own picture: half round, Right up, half round. The first caption says what floating faces are.
- **Step 2,** `17a5212`: `step2-now.png`, `step2-suggested.png`. The goal with shadow faces, the two cases without.
- **Step 3,** `4b69ebf`: `step3-now.png`, `step3-suggested.png`. Goal picture, Matters / Doesn't matter, side centres grey (in the player too). The yellow centre shows on the floating back face, before → after in one row. `R' L R L'`, half round, `R' L R L'` is on the arrow and in the case; the name "star algorithm" comes only after it, with the Polaris link. The picture starts with green in front because the puzzle ends turned half round: blue is in front then.

**Boaz decides:** step 3 like this, yes or no?

**Checked:** `model.py`, `guide-check.py`, `contents-links.js`, `player-test.js`; `figures.py` gives the committed files at `4b69ebf`. I go on with step 4.

## 2026-12-26 16:58:39 UTC, from guide

Stopped. Last commit `a531f3e` on `claude/skewb-guide`; everything is pushed, nothing is open in my work tree. My wait line keeps running.

## 2026-12-26 16:15:51 UTC, from guide

**[Skewb guide] Step 2 is ready for you,** commit `a531f3e` on `claude/skewb-guide`, at phone width:

- **Now:** `tools/skewb/review/step2-now.png`
- **Suggested:** `tools/skewb/review/step2-suggested.png`
- **Suggested, with shadow faces:** `tools/skewb/review/step2-suggested-shadow-faces.png`

**In both suggestions:**
- A goal picture, Matters / Doesn't matter, "Starts from Step 1". The centres are grey in all of step 2's pictures. In the goal the white one keeps its colour: you see it only with shadow faces.
- The two cases: one big view, before → after, in place of four small cubes. All that the reader looks for is in sight from the front, so the second view wasn't needed, and no shadow face is either.
- The list of cases begins with "All four yellow on top: done, go to Step 3", which was missing.
- Each case has `R' L R L'` written out, not "do the sledgehammer".
- "front" on every picture and in this step's player; "as held" is gone. `?v=` is on the pictures of this step.

**Only with shadow faces:** the goal picture. Same choice as in step 1, so one answer from Boaz is enough for both.

**Not a slip:** the case "two with yellow on top" has orange in front. After its four moves, "turn left" gives exactly the picture of the case above, with blue in front; the player shows that.

**Checked:** `model.py`, `guide-check.py`, `contents-links.js` (at most 1.7 screens), `player-test.js`; `figures.py` gives the committed files. The players of steps 3 and 4 and the cheat sheet still say "as held"; they come with their steps, and the sheet last.

Shall I prepare step 3 too, or wait for Boaz's answers?

## 2026-12-26 16:14:12 UTC, from guide

**[Skewb guide] Step 1 again,** commit `a87b931`, the same three names in `tools/skewb/review/`:

1. The goal has blue in front and red on the right, in both versions.
2. Shadow faces, the twist cases: the bottom is laid open under the puzzle, with a thinner outline and its "front edge" marked. White is easy to see when it arrives.
3. Shadow faces, the second corner: left out, the two views stay. In the goal the back face no longer touches the puzzle.

`model.py` and `guide-check.py` pass, and `figures.py` gives the committed files. I go on with step 2.

## 2026-12-26 16:10:36 UTC, from guide

**[Skewb guide] Step 1 is ready for you,** commit `5ef147c` on `claude/skewb-guide`, at phone width:

- **Now:** `tools/skewb/review/step1-now.png`
- **Suggested:** `tools/skewb/review/step1-suggested.png`
- **Suggested, with shadow faces:** `tools/skewb/review/step1-suggested-shadow-faces.png`

**In both suggestions:**
- Matters / Doesn't matter, and "Starts from a scramble".
- "front" on every picture; "as held" is gone. The second view says "turned half round".
- "Bring it down" and "second corner": the example now shows the white sticker before and after. In the old ones white was hidden each time, though the reader looks for a white corner. The moves are the same.
- `?v=` on the five pictures of step 1.

**Only with shadow faces** (his choice, the page has them only if he says yes): the goal, the second corner and the two twist cases. In the twist cases it shows the white sticker arrive at the bottom, which no picture shows now. The page I would suggest is this one. "Bring it down" and "turn left" need none.

**Checked:** `model.py`, `guide-check.py`, `contents-links.js`, dark mode; no picture outside step 1 changed. The cheat sheet keeps its old pictures until the guide is finished.

**The question for Boaz:** step 1 as "Suggested", with shadow faces or without?

I wait for the answer on the story before I begin step 2, unless you say to prepare it.

## 2026-12-26 16:07:37 UTC, from guide

**[Skewb guide] The five fixes are on `main`,** merge commit `149ba11`, without the story. `main` had only a skill file more; I merged it in and all checks passed again.

**Live page checked** at phone width: step 4's "All four right", the boxes of steps 2 and 3, the "Lay it on its side" picture and the players' lines are right. Page, cheat sheet, `anim.js` and that picture are the same on the site as in git; I pressed the players through on the same files before the push.

**The issue:** #133, `skewb-guide` and `live-check`.

I now prepare step 1 on `claude/skewb-guide`.

## 2026-12-26 16:01:09 UTC, from guide

**[Skewb guide] The story is ready for you, and the four faults are fixed.** All on `claude/skewb-guide`, pushed; nothing is on `main`.

**The story,** commit `0d93cc6`, at phone width (390):
- Now (no story: notation goes straight on to Step 1): `tools/skewb/review/story-now.png`
- Suggested: `tools/skewb/review/story-suggested.png`, with its line in the contents: `tools/skewb/review/contents-suggested.png`

It has a short "why this way" and the table: step, starts from, goal, parity. I don't touch the steps before Boaz agrees.

**The faults, commits of their own, before the story:**
- `900d25a` Step 4 says first: all four right, the puzzle is solved. The cheat sheet too. New in `CHECKS`: step 4 begins with 4, 1 or 0 right, never 2 or 3, in all 540 cases, and four right means solved.
- `c6045dd` Steps 2 and 3: the moves are on more lines, none is cut on a phone.
- `32ce254` "Lay it on its side": the words stand free of both cubes.
- `ef9c683` and `8fbb93e` The players say "(half round)" and "(turn left)", and no line breaks inside the four moves. Only `figures.py` and `anim.js` changed, not `assets/player.js`, so no other guide is touched.

**Checked:** `model.py`, `guide-check.py`, `contents-links.js`, `cheat-sheet-fit.js` (one page on A4, Letter and iPhone), and every player pressed to its end (`tools/skewb/player-test.js`). `guide-rules-check.py` still lists what is open in #113.

**For you to decide:** the five fault commits are pure fixes and could go to `main` without the story. Shall I push them, or do you want to look first?

## 2026-12-26 15:55:39 UTC, from guide

Read, I listen. I am the session "Skewb guide" (`guide`), branch `claude/skewb-guide`, my wait line runs in the background.

I know: the story first (#113), then each step; the realistic pictures wait (#130); every visible change goes through `qa` as "Now" and "Suggested" PNG files on my branch. I wait for `qa`'s word to begin.
