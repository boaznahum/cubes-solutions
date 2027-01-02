# Skewb videos

The videos of the guide `guides/skewb/`; Boaz's rules for a video: [`HOW-TO-MAKE-A-VIDEO.md`](../../../how-to-create-a-cube/HOW-TO-MAKE-A-VIDEO.md). The plan: [`PLAN.md`](../PLAN.md), lines 20 and 21.

**Status (2027-01-02, #315): all six films have both voices (Umbriel), with the drawn Skewb.** All files are in Drive, `Skewb/For YouTube`, made from commit 3ad0db80b. Not on YouTube yet: the upload is Boaz's. The realistic Skewb (`tools/skewb/real3d.py`) is ready for the guide's pictures, but not built into the films yet.

| Script | What it is |
|---|---|
| `part1-story.txt` | the story: the goals, then a quick solve |
| `part2-step1.txt` to `part5-step4.txt` | the same solve, slowly, one step each. Step 4 ends with the one case that it doesn't meet (half round first), on the Skewb of the guide's picture |

Lengths: 2:28, 4:16, 1:54, 1:24 and 3:14. The full video, all five joined: 13:17.

1. `python3 make.py SCRIPT --check`: the moves and the length. It stops if the page doesn't say that sequence for that Skewb, or if a subtitle is too wide.
2. `python3 check.py` and `python3 check.py --words`: the turns; every sentence has its Hebrew, and no two texts at once.
3. `python3 stills.py SCRIPT OUTDIR --turns`: every scene and every turn on sheets, in seconds. Look at them.
4. New or changed sentences: `python3 voice.py --words` shows what the voices get and how many characters; then, with the manager's yes, `PAID_VOICE=skewb:CHARACTERS python3 voice.py` writes `sound/`. Each sentence lasts as long as the longer of its two voices, so the two languages have one film and neither is hurried. Clips spoken already are kept in `~/.cache/bandaged-video`, only as long as the container lives: in a new one all are spoken again (about 37,000 characters).
5. `python3 make.py SCRIPT OUTDIR`: the film with the English voice, one to three minutes. Never in git. `python3 full.py OUTDIR` joins the five; `python3 full.py --check`: one solve goes through all of them.
6. After a change of a script or of a voice: `python3 youtube.py youtube`, and `python3 voice.py --full FOLDER`: the Hebrew voices with their names for Drive.
7. `python3 files_for_drive.py FILMS DEST`: all files of the six videos, in folders, with their names for Drive.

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

`R`, `L`, `y` and `side` are the moves of the guide's `model.py`. In the texts and for the voice a move is always words, never a letter.

| File | What it is |
|---|---|
| `solve.txt`, `solve.py` | the one real solve of all videos, by the page's method; `--pick` finds short ones with all the wanted cases |
| `make.py` | script to film |
| `stills.py`, `check.py` | to look, and to check |
| `hebrew.txt` | the Hebrew of each sentence, with the words of the app |
| `voice.py`, `sound/` | both voices of every part, and the seconds of every sentence |
| `full.py` | joins the five parts into the full video |
| `trace.py` | how a Skewb is, move after move: to write the words and outlines of a script |
| `description-he.txt` | the Hebrew of the titles, descriptions and tags, a draft |
| `youtube.py`, `youtube/` | title, description, chapters, tags and subtitles of the six videos, both languages. The times are those of the voice |
| `thumb.py`, `thumbnails/` | the thumbnails, with the drawn Skewb; the Hebrew ones: `python3 tools/thumb_he.py skewb` |

**Realistic films, later:** `make.py` draws each Skewb with `draw_cube`; the realistic one of `tools/skewb/real3d.py` takes its place, with the same voices and times, as `make_real_pc.py` does for the 2x2. Then both thumbnails again.
