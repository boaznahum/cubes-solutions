# To-do: bring every guide in line with the general rules

Checked 2026-12-23 against the rules (now in `HOW-TO-MAKE-A-GUIDE.md`) and Boaz's later rules, all 12 guides: by script (`python3 tools/guide-rules-check.py`) and by looking at every picture (`tools/contact-sheet.js` draws a guide's pictures on one sheet). Work on one guide at a time; Boaz sees a visible change before it goes to `main`. Tick a line when it is on `main`.

**Fine in all 12:** contents box, back links, credit under the title, contact line, page description and `sitemap.xml`, cheat sheet with Print button and full-screen pictures, every sheet fits its pages.

## Decided by Boaz (2026-12-23)

- [x] **Text about the model and about Boaz:** out of every guide, except one plain line for a real assumption.
- [ ] **Hidden faces:** wherever a picture has hidden elements, suggest shadow faces, as in the bandaged 5x5. Never change it automatically, because not all cases fit: show Boaz the picture before and after, and change it only when he approves.
- [ ] **Black-and-white cheat sheet for every guide.** Now the two Five Axis guides and the bandaged 5x5 have one; 9 to make.
- [ ] **Realistic pictures for every guide.** Now only the bandaged 5x5 and the beginner 3x3 have them; 10 to make.
- [ ] **Videos:** one text file per video; joined videos get one joined file. The 3x3 has one shared file (`tools/beginner-3x3/video/youtube/Titles and descriptions.txt`) to split.
- [ ] **Pink outline in videos.** The 5x5 tools still draw orange: change them when a 5x5 video is made again. Finished videos stay as they are.
- [x] **"Cube video" button on GitHub Actions:** removed.

## Close to the rules

### Bandaged 5x5
- [ ] Step 3 opens with how to read the pictures; the goal must come first.
- [ ] Step 6: no "Matters / Doesn't matter" and no goal picture of its own (6a, 6b and 6c have theirs).
- [ ] 6b part 2: no goal, no goal picture.
- [ ] Cheat sheet: the colour one is 4 pages, first version, waits for Boaz's review. The black-and-white one is one page, steps 2, 3, 4 and 6.
- [ ] Not tried on Boaz's cube yet: see "Open issues" in its README.
- [ ] The new videos (step 2, the full video, step 2 cases advanced 1) were made on 2026-12-24. When Boaz gives their YouTube links: put them on the page and take off the note `id="step2-video-note"`.

### ShengShou Five Axis 5x5
- [ ] Not confirmed on Boaz's puzzle: the new step 2 sequences, 4a, 4b.

### ShengShou Five Axis 3x3
- [ ] Not confirmed on Boaz's puzzle: 2b and step 3.

## Some work

### Beginner 3x3
- [ ] **The app, Boaz's comments of 2026-12-25.** They are in the Google Sheet "Beginner 3x3 app: comments" (Drive, `My-Videos-ai/3x3`), with a suggestion and where to check each. Claude marks "Fixed", Boaz marks "Checked"; he may add more.
  - [ ] 1. "The white layer" -> its place first: top layer, the white one; at the bottom when Advanced starts from a finished layer. New clips in both languages. Batch 2.
  - [x] 2. Arrows also for the turns that only set up: 4b (the first `U`, between the swaps, "Turn U back"), then steps 3, 4a and 2 (2026-12-25).
  - [x] 3. Step 5: the three corners that go round keep their outline during the moves; the same for the two edges of the swap. Arrows for every turn of the white cross and of the whole cube (2026-12-25).
  - [ ] 4. The language can be changed while solving (low priority). Batch 2.
  - [x] 5. My cubes is there also when the list is empty (2026-12-25).
  - [ ] 6. Stickers in wrong places: find it out and say it plainly, instead of asking for new photos. No batch yet.
  - [ ] 7. Android: a button that opens the camera, next to the gallery. No batch yet.
- [ ] **Step 1 is new (2026-12-25, Boaz's own way for the white cross, no `E`).** Step 5 has one sequence only, twice for the other way round. Still the old way: the videos (story and quick solve, step 1, step 5, full). The app follows the rules since 2026-12-25, on its branch.
- [ ] "Matters / Doesn't matter" in every step (only step 1 has it).
- [ ] A goal picture inside each step and in 4a and 4b (step 1 has one). Now one picture at the top shows all steps, and step 5 has no goal of its own there.
- [ ] 4a and 4b: say the goal of each.
- [ ] Write "front" on the cube pictures that don't have it (step 1's have it; `front=True` in `case_fig`).
- [ ] Moves next to the arrow, not under the picture.
- [ ] Write the moves out where it says only "swap" (4b) or "L shape, U, line" (the dot in 4a).
- [ ] Arrows on the pictures: made on branch `claude/wizardly-heisenberg-rv6qki`, waiting for Boaz's review; to be made again on today's realistic pictures.

### Skewb
- [ ] "Matters / Doesn't matter" in every step.
- [ ] Goal pictures for steps 2, 3 and 4 (only step 1 has one).
- [ ] Steps 3 and 4: the pictures say "star algorithm"; write the moves.
- [ ] Steps 3 and 4: grey for what doesn't matter yet.
- [ ] A story at the start: each step's start, its goal, parity or not.
- [ ] "front" on the case pictures (they say "as held").
- [ ] `?v=` on the picture links (19).
- [ ] Arrows: on the same branch, waiting for review.
- [ ] Nobody has solved a real Skewb from the page yet.

### Void Cube Pyraminx
- [ ] "Matters / Doesn't matter" in every step.
- [ ] A goal picture for step 3.
- [ ] A story at the start.
- [ ] `?v=` on the picture links (14).
- [ ] Arrows: on the same branch, waiting for review.

## Much work

### 3x3 Octahedron
- [ ] "Matters / Doesn't matter" in every step.
- [ ] Goal pictures: no step has one.
- [ ] Steps 1 and 4 have no picture and send the reader to the beginner page; write the moves here.
- [ ] Step 2's picture (`sides.svg`) is too small to read; split it.
- [ ] The tip fix: write the moves in the picture.
- [ ] A story at the start.
- [ ] Take "Open items" off the page (it belongs in the README).
- [ ] Arrows: on the same branch, waiting for review.

### Centre Orientation
- [ ] "Matters / Doesn't matter" in every step.
- [ ] Step 3 has no picture; steps 2 and 4 have no goal picture.
- [ ] Cases 1 and 3: before → after pictures with the moves.
- [ ] Case 2's picture is 9 small frames, too small to read; split it.
- [ ] A story at the start.

### Meffert's Pocket Cube
- [ ] The full "Matters / Doesn't matter" list in every step.
- [ ] Goal pictures for steps 1 to 4 (only step 5 has one of its own).
- [ ] Pictures say "Algorithm 1", "Algorithm 2"; write the moves.
- [ ] Cases show only the "before"; add the "after".
- [ ] Step 1's cases (A to K): moves too small to read.
- [ ] Take the section "How it was checked" off the page.
- [ ] `?v=` on the picture links (11).
- [x] Bigger labels on the cheat sheet (on `main` 2026-12-23).

### Star Square-1
- [ ] "Matters / Doesn't matter" in every step.
- [ ] Goal pictures: no step has one.
- [ ] Step 3 has a separate section "The tool: A", and later lines say "do A"; write the moves out where they are used.
- [ ] Step 2 lists in words where each piece goes ("D: back RU → front LD"); use arrows on the picture.
- [ ] Too much text inside the pictures.
- [ ] `?v=` on the picture links (17).
- [ ] Arrows: on the same branch for the cheat sheet, waiting for review; the guide's own step 3 pictures still need them.

### Void Cube
- [ ] "Matters / Doesn't matter" and a goal picture for the fix and its middle layer.
- [ ] Grey for what doesn't matter yet (every picture is in full colour).
- [ ] Moves next to the arrow; the example has an arrow with no moves.
- [ ] Write "front" on 4 pictures.
- [ ] `?v=` on the picture links (7).
- [x] Bigger labels on the cheat sheet (on `main` 2026-12-23).
- [ ] Arrows on the cheat sheet: on branch `claude/wizardly-heisenberg-rv6qki`, waiting for review.

### Polaris Cube (unfinished)
- [ ] "Matters / Doesn't matter" and goal pictures for the stars and the leaves.
- [ ] The steps use photos; the drawings Boaz is reworking come first. The question to him ("Right down": does it look like the After picture?) is open.
- [ ] Some photo cut-outs lost part of the puzzle or kept background (`demo-before`, `demo-after-1`, `leaves-setup`, `round-after`): ask Boaz for new photos on a plain background.
- [ ] Moves in the cheat sheet's pictures, not only in the captions.
- [ ] `?v=` on the picture links (3).
- [ ] The corners step is a link to the Skewb page (Boaz's choice, 2026-12-17): keep.

## Not about one guide

- [ ] The general document, `HOW-TO-MAKE-A-GUIDE.md`: first version, waits for Boaz's review. (`CLAUDE.md` is short since 2026-12-23 and points to it.)
- [x] `tools/bandaged-5x5/video/sample-step2.txt` passes its check again (2026-12-24).
- [x] The eight realistic 5x5 videos that were missing (the story, step 1, steps 3 to 6c) are in Boaz's Drive, folder `Bandaged Cube/For YouTube` (2026-12-23).
- [x] The Hebrew voice of the full 5x5 video is in Drive (2026-12-24).
- [ ] For YouTube, still missing in Drive: the English `TAGS` in the 3x3's texts.
