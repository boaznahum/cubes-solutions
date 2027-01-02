# Skewb videos

The videos of the guide `guides/skewb/`; Boaz's rules for a video: [`HOW-TO-MAKE-A-VIDEO.md`](../../../how-to-create-a-cube/HOW-TO-MAKE-A-VIDEO.md). The plan: [`PLAN.md`](../PLAN.md), lines 20 and 21.

**Status (2027-01-02, #314): on paper only.** No voice, no realistic Skewb, nothing on YouTube: line 21 (#315) waits for Boaz. The times are guessed from the length of each sentence, in English and in Hebrew.

| Script | What it is |
|---|---|
| `part1-story.txt` | the story: the goals, then a quick solve |
| `part2-step1.txt` to `part5-step4.txt` | the same solve, slowly, one step each. Step 4 ends with the one case that it doesn't meet (half round first), on the Skewb of the guide's picture |

Lengths, guessed: 2:32, 4:28, 2:04, 1:32 and 3:24. The full video, all five joined: 14:01.

1. `python3 make.py SCRIPT --check`: the moves and the length. It stops if the page doesn't say that sequence for that Skewb, or if a subtitle is too wide.
2. `python3 check.py` and `python3 check.py --words`: the turns; every sentence has its Hebrew, and no two texts at once.
3. `python3 stills.py SCRIPT OUTDIR --turns`: every scene and every turn on sheets, in seconds. Look at them.
4. `python3 make.py SCRIPT OUTDIR`: the drawn film, silent, about a minute. Never in git. `python3 full.py OUTDIR` joins the five; `python3 full.py --check`: one solve goes through all of them.
5. After a change of a script or of the Hebrew: `python3 youtube.py youtube`.

Needs `pillow`, `numpy` and `ffmpeg`. The letters, the background and the logo are those of the other videos, not copies.

| Command | What it does |
|---|---|
| `title`, `text`, `wait`, `card`, `speed` | as in the [2x2's](../../2x2/video/README.md); `\|` = new line |
| `show solved`, `show solve`, `show solve_step2`, `show picture s4-half` | the Skewb: solved, scrambled, after that step of `solve.txt`, or that of the guide's picture; turns may follow |
| `colour step1` to `step4`, `all` | what is in colour; the rest is grey |
| `goal 2 5`, `play 2 7` | the goal of a step fades in, with the hidden faces it needs; the whole step, quickly |
| `do MOVES` | slowly, written under the Skewb, with the name and the arrow of each move; a sequence only where the page says it |
| `demo MOVES` | how the Skewb turns, on a solved one |
| `outline URF U`, `outline URF:R`, `cyan ...` | pink or cyan round these pieces, or only the sticker on that side; by where they are now, and it travels with them |
| `place DRF` | this place in cyan, whatever lies there |
| `arrows BU UF FB` | a centre goes from the back to the top, and so on |
| `picture s2-two`, `picture off` | the guide's picture beside our Skewb; stops if ours is another case, or held another way. The names: `cheat_cases` in the guide's `figures.py` |
| `shadows left back bottom`, `shadows off` | the hidden faces beside the Skewb; `during shadows ...`: while the sentence is said. While it turns they fade away |
| `ticks on`, `ticks off` | a tick on each side centre that matches |
| `same solve_step1` | stops if the Skewb isn't that one |

`R`, `L`, `y` and `side` are the moves of the guide's `model.py`. In the texts and for a future voice a move is always words, never a letter.

| File | What it is |
|---|---|
| `solve.txt`, `solve.py` | the one real solve of all videos, by the page's method; `--pick` finds short ones with all the wanted cases |
| `make.py` | script to film |
| `stills.py`, `check.py` | to look, and to check |
| `hebrew.txt` | the Hebrew of each sentence, a draft, with the words of the app |
| `full.py` | joins the five parts into the full video |
| `trace.py` | how a Skewb is, move after move: to write the words and outlines of a script |
| `description-he.txt` | the Hebrew of the titles, descriptions and tags, a draft |
| `youtube.py`, `youtube/` | title, description, chapters, tags and subtitles of the six videos, both languages. The times change with the voice |
| `thumb.py`, `thumbnails/` | the thumbnails, drafts with the drawn Skewb; the Hebrew ones: `python3 tools/thumb_he.py skewb` |

**Before the films of line 21:** the voice, `1920 x 1080` (`OW`, `OH` in `make.py`) and the realistic Skewb (`tools/skewb/real3d.py`); then `youtube.py` and both thumbnails again, and the Skewb added to `tools/drive_videos.py`.
