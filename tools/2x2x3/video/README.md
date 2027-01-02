# 2x2x3 videos

The videos of the guide `guides/2x2x3/`; Boaz's rules for a video: [`HOW-TO-MAKE-A-VIDEO.md`](../../../how-to-create-a-cube/HOW-TO-MAKE-A-VIDEO.md). The plan: [`PLAN.md`](../PLAN.md), lines 18 and 21.

**Status (2027-01-02, #307): on paper only.** No voice, no realistic cube, nothing on YouTube: line 21 (#310) waits for Boaz. The times are guessed from the length of each sentence, in English and in Hebrew.

| Script | What it is |
|---|---|
| `part1-story.txt` | the story: the goals, then a quick solve |
| `part2-step1.txt`, `part3-step2.txt`, `part4-step3.txt` | the same solve, slowly, one step each; then the cases it doesn't meet, on the cubes of the guide's pictures |

Lengths, guessed: 2:31, 3:55, 2:52 and 4:17. The full video, all four joined: 13:38.

1. `python3 make.py SCRIPT --check`: the moves and the length. It stops if the page doesn't say that sequence for that cube, or if a subtitle is too wide.
2. `python3 check.py` and `python3 check.py --words`: the turns; every sentence has its Hebrew, and no two texts at once.
3. `python3 stills.py SCRIPT OUTDIR --turns`: every scene and every turn on sheets, in seconds. Look at them.
4. `python3 make.py SCRIPT OUTDIR`: the drawn film, silent, about a minute. Never in git. `python3 full.py OUTDIR` joins the four; `python3 full.py --check`: one solve goes through all of them.
5. After a change of a script or of the Hebrew: `python3 youtube.py youtube`.

Needs `pillow`, `numpy` and `ffmpeg`. The letters, the background and the logo are those of the other videos, not copies.

| Command | What it does |
|---|---|
| `title`, `text`, `wait`, `card`, `speed` | as in the [2x2's](../../2x2/video/README.md); `\|` = new line |
| `show solved`, `show solve`, `show solve_step2a`, `show picture two-1 2` | the cube: solved, mixed, after that step of `solve.txt`, or the second cube of the guide's picture `two-1`; turns may follow, not after a picture |
| `colour step1`, `step2a`, `step2b`, `step3`, `all` | what is in colour; the rest is grey |
| `goal 2a 5`, `play 2a 6` | the goal of a step fades in; the whole step, quickly |
| `do MOVES` | slowly, written under the cube; a sequence only where the page says it |
| `demo MOVES` | how the cube turns, on a solved one |
| `outline UFL FR`, `outline UFL:U`, `cyan UFL:L UBL:L` | pink or cyan round these pieces, or only the sticker on that side; by where they are now, and it travels with them |
| `marks two-1 2` | the outlines and arrows of the guide's picture, on our cube, which is that cube |
| `arrow UFR:U UBR:U` | these two change places |
| `picture pair-a 1`, `picture off` | the guide's picture beside our cube; stops if ours is another case, or held another way |
| `shadows left back`, `shadows off` | the hidden faces beside the cube; `during shadows ...`: while the sentence is said |
| `ticks on`, `ticks off` | ticks on the middle pieces that fit |
| `same solve_step1` | stops if the cube isn't that one |

| File | What it is |
|---|---|
| `solve.txt`, `solve.py` | the one real solve of all videos, by the guide's own `Solver`; `--pick` finds short ones with the wanted cases |
| `make.py` | script to film |
| `stills.py`, `check.py` | to look, and to check |
| `hebrew.txt` | the Hebrew of each sentence, a draft |
| `full.py` | joins the four parts into the full video |
| `trace.py` | how a cube is, move after move: to write the words and outlines of a script |
| `description-he.txt` | the Hebrew of the titles, descriptions and tags, a draft |
| `youtube.py`, `youtube/` | title, description, chapters, tags and subtitles of the five videos, both languages. The times change with the voice |
| `thumb.py`, `thumbnails/` | the thumbnails, drafts with the drawn cube; the Hebrew ones: `python3 tools/thumb_he.py 2x2x3` |

**Before the films of line 21:** the app's address is in every description, so the app must be live; the voice, `1920 x 1080` (`OW`, `OH` in `make.py`) and the realistic cube as in the [2x2's](../../2x2/video/README.md); then `youtube.py` and both thumbnails again, and the cube added to `tools/drive_videos.py`.
