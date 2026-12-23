# The step 2 video: brief for the video session

Written by the step 2 session at Boaz's request (2026-12-23): "ask it to create a standalone video on step 2 with long description and many cases, provide it the cases, the video should refer the guide. Only then replace step 2 in the full video ... no need my permission ... I want to see it start generating."

**Step 2 is final.** It is on `main` since 2026-12-23: https://boaznahum.github.io/cubes-solutions/guides/bandaged-5x5/#step2 . Boaz solved his own stuck cube with it. That is the go-ahead your plan was waiting for.

You make the video, with your tools and in the style Boaz approved. This message gives you the story, the words that matter and the cubes.

## Start now

1. `git fetch origin claude/practical-einstein-0pc592 && git merge origin/claude/practical-einstein-0pc592` into your branch (it is `main` plus this file, the cubes and pictures where the bottom floats under the cube).
2. Fix your tools for the new data ("First: what changed", below).
3. Write the script of the standalone video, **push it at once**, tell Boaz in one line that it is pushed, and start making the drawn video.

Keep Boaz's messages short, and tell him when something can be seen.

## Order of work

1. **Standalone step 2 video, drawn.** Write the script, start making it. No waiting for a yes on the text: Boaz said so. Send him the drawn video as soon as it exists, so he can stop you early.
2. **The same video, realistic**, on his computer, the way you made the other realistic parts (`make_real_pc.py`). If the computer isn't reachable, tell him in one line what to open, and go on with point 3.
3. **Title, long description, subtitles** (English and Hebrew).
4. **Only when the standalone video is finished**: step 2 in the full video, points 4 to 6 of your own plan ("Plan: the new step 2" in `video/README.md`). Default: the same video without its opening and without part 7 ("More cubes"), so nothing has to be drawn again.

This replaces points 1 and 3 of that plan where they say "text shown to Boaz first" and "Boaz approves". Uploading to YouTube stays Boaz's own job.

**Review.** Push the script to your branch before the long drawing starts, and go on without waiting. The step 2 session reads your branch and writes corrections at the end of this file, under "Review". Fetch `claude/practical-einstein-0pc592` and read that part before you start the realistic video.

## First: what changed in the guide's data

After the merge:

- `model.STEP2_LIST` rows are now `(number, colour, title, [(alg id, moves, make)])`. The second field was `"up"` or `"clear"`; now it is `"green"`, `"blue"` or `"grey"`. `solve.py`, `step2_cubes.py` and `my_cube.py` test `kind == "up"`: that is never true any more, without an error. Follow `solve_test.step2()` instead: it plays the recipe.
- What each picture asks for is the case's `check` in `conditions.py`: `empty F R` = that slot is free, `full B L` = occupied, `tile F52 F42` = the source, `not tile D45 D44` = a red outline.
- The guide's pictures are `guides/bandaged-5x5/img/s2l-<number>-<alg id>.svg`, realistic since today. **Show these very pictures** beside the cube (Chromium turns them into PNG), don't draw your own version: the viewer must see on the screen what he has in the guide.
- They are called **cases** now, not pictures. Gone: the list from top to bottom, "look again from Picture 1", "clears the way".

## The cubes

`tools/bandaged-5x5/step2_video_cubes.txt` (it comes with the merge), in the format of your `step2_cubes.txt`. Every cube is a real scramble with step 1 done, already held as in the picture:

| Lines | What |
|---|---|
| `1-R` ... `11-L` | up to 4 cubes for each of the 22 pictures; the recipe itself picks that case on that cube. `R` / `L`: the letter at the end of the alg id |
| `red-1-R` ... | the same case, all as in the picture, but **one long tile lies in a red outline** (after the `;`: where). For showing why it doesn't fit |
| `whole-4` ... | a whole step 2 with that many cases; after the `;` every hold, case and moves |

`python3 tools/bandaged-5x5/step2_video_cases.py tell 48` tells one whole step 2 loop by loop, with everything that looked like a case but wasn't. `... check` plays all lines again.

Chosen for the whole-step parts:

| Cube | Down | Cases | Shows |
|---|---|---|---|
| `full:1:335` | 3 | 8, 6, 3 | only the source and `Dw` loops: every case is on the first side |
| `full:1:48` | 4 | 2, 1, 3, 6 | a red outline that is taken, a slot that isn't free, the next side with `y` |
| `full:1:5554` | 7 | 8, 1, 2, 4, **9**, 6, 3 | seven different cases, one of them blue |

## What Boaz wants to see (his rules)

1. **The recipe is the star.** It is the same for every case. A viewer who has the guide open must be able to solve step 2 with the recipe and the pictures alone, with nothing to remember from before.
2. **Picture first, then the cube.** Show the guide's picture, say how to recognise it (which tile, which slot, what to check), then find it on the cube, then turn.
3. **Every condition is something you can see.** Never "if nothing else works", "if the turn is blocked, undo it".
4. **"Opposite" is only the slot on the opposite face**, straight across the cube: front and back, left and right. Never the other slot on the same face.
5. A case takes **one tile to one slot**. The thin line only says what must be free or occupied there; it is not a second destination.
6. The **red outlines** are always shown and always checked. Only a tile that lies exactly in the outline blocks.
7. Each time `y` first comes in a part, say what it does: the whole cube turns like `U`, round the yellow-white axis, and the right face comes to the front.
8. Hidden faces (left, back, bottom) float next to the cube, seen through it.
9. No word about models, tests, computers, percentages of cubes, or Boaz. The ranks are fine: common, sometimes, very rare, backup.
10. Short plain sentences, his voice and pace ("It is perfect": `part2-step1`).

## The story

The words in quotes are the ones that matter; keep their meaning, make them fit the voice. Titles are chapter names.

### 1. Opening
Card: "Bandaged 5x5 · Step 2 | The long tiles up". The video stands alone, so say where we are: "The yellow layer is solved. That was step 1." Show the goal beside the cube: "Goal: the 8 long tiles up, next to yellow. Any face will do: step 3 sorts the colours."
Then the guide, with its address on the screen: "Everything here is in the written guide. Open it next to your cube: the link is under this video. You don't have to learn the cases by heart."

### 2. The words
On a real cube, one at a time, each outlined while it is said:
- **Long tile**: "one of these 8". The tiles of the corners and of the centre columns don't count.
- **Slot**: "the place for one long tile, in the top two rows, next to the centre". Show one free and one occupied.
- **Opposite**: "the slot straight across the cube, on the opposite face".
- **Source**: "a long tile that is down". The four ways it can lie in front, one real cube each: standing, flat on white, lying across, flat on yellow.
- Hidden faces: `shadows on`, one turn (`Fw Fw'`) to see tiles travel between the cube and them.
- Moves: `Fw` is two layers, small `f` only the second one.

### 3. The recipe
The heart of the video. Show it as a small board that stays at the side of the screen from here to the end, with the current line lit:

    1  Colour   green, then blue, then grey
    2  Side     y
    3  Dw       four positions
    4  Source   in front: does its case fit?

"Four loops, one inside the other. Hold one side in front. Look at every long tile that is down and shows in front. Does its case fit? No: turn `Dw` and look again. After four `Dw` positions, take the next side. After four sides, take the next colour." "It fits: do the moves, and start again with green." "Done when all 8 tiles are up."
Run it once on `full:1:48` with the board, without explaining the case yet: only the search, until the first case fits.

### 4. How to read a picture
Case 1, the guide's picture full size, then beside the cube (`1-R`). Colour by colour: orange = the source; cyan = the free slot it goes to; thin line = the opposite slot, "here it must be occupied"; red = "a long tile exactly here blocks the moves".
Then the three checks, always in this order and always in these words, in every case of the video:
**"Cyan: free? Thin line: as drawn? Red: all empty?"**
Then a cube from `red-1-R`: the first two are right, but a tile lies in a red outline. "So it doesn't fit. Take the next source." No moves are done.

### 5. The green cases
"Green: a tile goes up, nothing comes down." One chapter per case. For each: the guide's picture, how to recognise it, the cube, the three checks, the moves, then the mirror on another cube (faster: "The mirror."). Say the rank once, as a small tag.

| Case | How to recognise it (say this) | Link it to |
|---|---|---|
| 1 | "The tile **stands** in front, on the other side of the centre from the free slot. The opposite slot is **occupied**." | |
| 2 | "Same tile. But the opposite is **free** too. Then two moves are enough." | 1 and 2 are a pair: show both pictures side by side, the thin line full and dashed |
| 3 | "The tile lies **flat on white**: only its end shows, in the bottom row, right under the free slot. The opposite is **occupied**." | |
| 4 | "Same tile, the opposite is **free**. One move." | pair with 3, side by side |
| 5 | "Same tile again. Here the thin line is **not** the opposite slot: look where it is." Backup: short, one cube and the mirror. | only when 3 and 4 don't fit |
| 6 | "The tile **lies across** the front, at one edge. The free slot is round the corner of the other edge." No thin line: "the opposite doesn't matter." | |
| 7 | "Same tile, same slot, another way. One slot on the back must be free." | pair with 6: the red outlines differ |
| 8 | "The tile lies **flat on yellow**, its end right above the free slot. Both are free. It goes over, to the **opposite** slot." Turn slowly: the tile goes to the back. | |

Give the common cases (1, 2, 3, 4, 6, 7, 8) time. After case 4 and after case 8, half a minute of looking back: the four ways a tile can lie, with the case numbers under each.

### 6. Blue and grey
- **Blue, case 9**: "No green case fits, on any side? Then blue: a standing tile only **turns**. Nothing goes up or down." Moves on a cube, then: "Now it lies flat on white. Start again with green", and show the green case that fits next (`tell 5554` has exactly this).
- **Grey, cases 10 and 11**: "Very rare. They are in the guide; you find them the same way." One cube of each, quickly, without the mirror.

### 7. More cubes
"Many cases" is what Boaz asked for. Ten or more cubes from the file, not used before, mixed, each about 15 seconds: the cube, the source outlined, the case number and the guide's picture, the moves. Among them two from the `red-` lines where the answer is "doesn't fit".

### 8. A whole step 2, three times
The board stays on. Each time the cube matches a case, its picture comes up.
1. `full:1:335`, 3 tiles down, slowly.
2. `full:1:48`, 4 tiles down. Here say aloud why things don't fit: "Lying across, case 6? A tile lies in a red outline. Next `Dw`."
3. `full:1:5554`, 7 tiles down, faster, with the blue case.

### 9. The end
"All 8 long tiles are up. Step 2 is done." The guide's address again, and: "Next, step 3: each long tile to the face of its own colour."

## The guide in the video

- The address in the opening, at the end and as the small line (`note`) whenever a case starts: `... /bandaged-5x5/#step2-p<number>`.
- The case numbers, colours, titles and ranks are the guide's own, letter for letter.
- `part3-step2-links.txt` again, with the new titles; the anchors `#step2-p1` ... `#step2-p11` still work. New ones: `#step2-recipe`, `#step2-read`, `#step2-green`, `#step2-blue`, `#step2-grey`.

## The description (long, at most 5000 characters)

In this order: what the video shows, in two sentences; the guide's link and the link to step 2; the recipe, as the four lines above plus the three checks; the cases, one line each with colour, title, moves and mirror; a link for each case; the notation in three lines; the chapters; the other videos; the tags. Start from this:

> Step 2 of the bandaged 5x5 cube: bring the 8 long tiles up, next to yellow. One recipe that is the same for every position, 11 cases to look up, and three whole solves of this step, on real scrambled cubes.
>
> Keep the written guide open while you watch. Every case in the video has the same number, colour and picture there.

## Before you call it done

- Every `do` in the script is a case's moves from `model.STEP2_LIST`, and the case's `check` holds on the cube at that moment. Test it in code, for the whole script.
- Search the script, subtitles and description for: Picture, list, "clears the way", "from Picture 1", "place behind", model, test, Boaz. None may be left.
- Look at a picture of every scene (`stills.py`) before the long drawing: is the tile that is spoken about outlined, is the picture the guide's, does the board show the right line?
- The full video afterwards: `join_check.py --real`, and all later subtitles and chapters moved by the same time.

## When everything is done: delete this message

This file is only a message, not documentation. When the standalone video and the full video are finished: move what is worth keeping (the story in short, what changed in the tools) into `video/README.md`, replace the old "Plan: the new step 2" there, then `git rm tools/bandaged-5x5/STEP2-VIDEO-BRIEF.md` on your branch and push. It must not reach `main`. The step 2 session deletes its own copy. The tool and the cubes (`step2_video_cases.py`, `step2_video_cubes.txt`) stay.

## Review

### Script of 08:50 UTC (`eac3c9c`), read whole, played on the model, every scene looked at

**Good, keep it:** the story, the recipe board, the pairs, the three checks, the cubes, the layout, the description, the Hebrew words. Every sentence about a cube is true, except point 2.

**Fix these, then make the drawn video again. Only after that the realistic one.** The line numbers are those of `part3-step2.txt`.

1. **`part3-step2.mp4` on the branch doesn't play.** It is 3,145,776 bytes with no `moov` part: it was committed while ffmpeg was still writing it. Commit a video only when `make.py` has ended, and check it first (`ffprobe` must give a length).
2. **"More cubes", cube 4 (lines 442-446) is wrong.** On that cube case 7, the mirror, fits the same tile, so "take the next source" skips a case that fits. Use `cube red-6-L:2 source`: there case 7 doesn't fit either. Text after `nofit 6-L`: "No. A long tile lies in a red outline." Then `nofit 7-L`: "Case 7? No, the slot on the back isn't free.|So take the next source."
3. **Case 9 (lines 386-389):** two different tiles, but it sounds like one. Say: "Now it lies flat on white.|Start again with green." and then "**Another tile** lies across: case 6, the mirror.|Cyan: free? Red: all empty? Yes." The same in the last whole step 2 (line 665): "Back to green. **Another tile** lies across:|case 6, the mirror."
4. **The seven-tile cube, first search (lines 623-624):** the opposite slot is free there, so the picture to show is case 2, not case 1. `nofit 2-R`: "A tile stands in front, and the opposite is free: case 2?|No, a tile lies in a red outline."
5. **Say "green" when only green cases are meant.** Line 590: "Three more Dw positions. No **green** case fits on this side." (Case 9 would fit there, and the viewer has just learned it.) The same in lines 632, 639 and 648.
6. **The first search (line 112):** "Now a tile stands in front" is said before the turn. Split it: "No. So we turn Dw." / `do Dw` / outline / "Now a tile stands in front. Its case doesn't fit either.|We turn Dw again."
7. **The small word beside the title** (common, backup, very rare) is never explained. In "Green cases", after line 159: "The small word next to the title says how often a case comes up.|Learn the common ones first."
8. **Small `l`** first comes in case 1's mirror without a word. Add there: "Small l is the second layer from the left."

Then: `step2_script_check.py`, `step2_short.py`, the Hebrew lines for the changed sentences, and the description. Your check didn't see point 2, because it looks only at the case that is named: let it also stop when "take the next source" is said and another case of the same colour fits the same tile.

`python3 tools/bandaged-5x5/step2_video_review.py part3-step2.txt` (new on this branch) prints what is true on the cube beside every spoken line.

### Drawn video of 09:04 UTC (`1311262`): good, go on

All 8 points are done. The file is whole (21:45, sound all the way), every spoken line is true on the model, and the frames show the right tile, picture and board line. Nothing left to fix.

Next, in the order above: the realistic one on the home computer, then title, description, thumbnail and subtitles, and only when that is finished step 2 in the full video (`part3-step2-short`, 18:53).

### Realistic videos of 09:52 and 09:58 UTC (`7f12799`, `260992a`): good, go on

Both are whole, 1920 x 1080, with the same length and sound as the drawn ones (21:45 and 18:53). The long one shows the same as the drawn one at the 12 times compared. Nothing to fix.

Next: title, long description, thumbnail and subtitles (English and Hebrew) of the standalone video, then step 2 in the full video with `part3-step2-short-real.mp4`: `join_check.py --real`, all later subtitles and chapters moved by the same time. Push the texts, so that they can be read here.

### Long row of moves (`8a61c9f`) and the texts, 11:45 UTC

- The fix is right: the row now shows only the side being searched and fits the screen, in both searches (about 20:20 and 20:30). My "nothing to fix" above was wrong: I had not looked at that moment. **Both realistic videos must be made again with it** (`make_real_pc.py ... --again`), and the drawn ones too.
- The texts, written here with the stored voice lengths: title, description (4,188 characters), 27 chapters, 201 subtitles in English and 201 in Hebrew. All good. The times don't change with the fix, so they fit the new videos too.
- The Hebrew description is short on purpose: the long one is the English one.

What is left: the two videos again, one version of each file in Drive, then step 2 in the full video with its later subtitles and chapters.
