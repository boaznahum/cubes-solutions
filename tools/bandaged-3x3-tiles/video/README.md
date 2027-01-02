# Bandaged 3x3 with 2x1 tiles: the videos

**Status (2 January 2027):** finished, and waits for Boaz's look: the eight films and the full one (18:55) with the realistic cube, an English and a Hebrew voice, subtitles, titles, descriptions and thumbnails in both languages (#252, #253, #216, #264). In Drive, `My-Videos-ai/Bandaged 3x3 2x1 Tiles/Temp, not for YouTube/Films with the realistic cube`, a folder for each video, made from 2e1709ad6. Not on YouTube before Boaz says so. The drawn films are beside that folder. The rules for a video: `how-to-create-a-cube/HOW-TO-MAKE-A-VIDEO.md` and `HOW-TO-MAKE-A-GUIDE.md`, sections 6 to 8. The plan: [`PLAN.md`](../PLAN.md).

**The words are those of the page on the site** (`guides/bandaged-3x3-tiles/index.html`), not of `words.json`.

| File | What it is |
|---|---|
| `make.py` | script to video, after the 2x2's: drawn cube, logo, address, voice, time for the Hebrew |
| `cube.py` | the only file that knows the puzzle: tiles, allowed turns, names, both holds, flat drawing. All from the guide's `model.py` and `figures.py`: a change there is a change here |
| `solve.py`, `solve.txt` | one solve for all films, by the page's rules, a line per sub-step; `solve.py --write` finds it again |
| `part1-story.txt` ... | the scripts, one per film |
| `stills.py` | every scene of a script on sheets, in seconds |
| `check.py` | the cube against the guide's model, and all commands, with made-up words: run it after a change here or in the guide's model |
| `subtitle_width.py` | the subtitles that reach the address in the corner: run it after a change of a script |
| `new_story_edit.py` | the one-time edit to the new story of 1 January, for the record |
| `free_turns.py` | the free faces after some moves, to choose the moves of a script |
| `drawn_films.sh` | the drawn films, silent or with the voice (`VOICE=1`), each with a small copy for Drive and a sheet of pictures to look at |
| `hebrew.txt` | the Hebrew of every sentence; `make.py` gives each picture time for it |
| `sound/` | the voice of each script, English and Hebrew (`.he.m4a`), and the seconds of every English sentence |
| `voice_he.py`, `voice_he_full.py` | the Hebrew voice of a film, and of the full one |
| `youtube.py`, `description-he.txt`, `youtube/` | titles, descriptions, tags and subtitles, both languages |
| `thumb.py`, `thumbnails/` | the thumbnails, with the guide's realistic cube; the Hebrew ones: `tools/thumb_he.py bandaged-3x3-tiles` |
| `realistic.py` | the realistic cube for `make.py --real`, one picture for each cube and each step of a turn: about 2,500 for all films with `--half`. `--count` draws nothing |
| `real_films.sh`, `make_real_pc.py` | films with the realistic cube: on Linux, and on the home computer with its card |
| `files_for_drive.py` | a folder for each video with its eight files, for Drive |
| `compare.py` | the realistic cube beside the drawn one, at chosen seconds of a film |
| `sample-loop.txt` | 21 seconds to judge the realistic cube |
| `full.py` | joins the eight films, each a chapter |
| `subtitles.py`, `subtitles_he.py` | parts of the two before: `hebrew.txt` as a table, the Hebrew subtitles |

## The commands

As in the [2x2](../../2x2/video/README.md): `voice`, `room hebrew`, `solve FILE`, `title`, `text`, `card`, `show`, `same`, `shadows left back bottom` / `off`, `during shadows ...`, `speed`, `wait`, `do`, `play STEP SECONDS`. Different here:

| Command | What it does |
|---|---|
| `colour all` / `none` / `yellow-green-red, white centre, single corner` | the blocks in colour, by the page's names, or a group: `step1`, `step2.1` ... `step3` (what is in colour in that step), `centres`, `red corners`, `top corners` |
| `outline yellow-green-red` / `none` | pink round these blocks |
| `outline tile front yellow-blue-red, right single corner` | pink round single tiles: the side, then the block |
| `move R` | turns without writing the letters |
| `hold orange` / `hold white` | the whole cube, slowly, to the hold of steps 2 and 3, and back to that of step 1 |
| `outline place top front left` | pink round the corner that lies there |
| `lies white-blue-red: top back left` | shows nothing: it stops if the corner isn't there, so the words can't be wrong |
| `cases last 3` / `cases off` | the guide's cubes of step 1 that need a sequence (`blue`, `orange`, `last`), each with its moves; the third one in blue |
| `show before MOVES` / `show before orange MOVES` | the cube that these moves solve; `orange`: in the hold of steps 2 and 3 |
| `way ...` | as `follow`, but the moves come later or not at all |
| `times 2.1 = 1` | the guide's numbers on the cube: how many times to do the loop (`2.4`, `3`: the top loop) from each place, 0 in light blue. `= 1`: our corner is at number 1, or it stops |
| `text` with nothing | no words, before another cube comes: picture first, then its sentence |
| `outline blocks U` | pink round the blocks with a tile in the way of `U`; it stops if nothing is |
| `follow yellow-green-red: F R F' ...` | what the moves will do, before they are done: the block pink, its new place light blue, a purple arrow. The place is worked out, not typed; the next `do` must bring it there |
| `goal 1 5 all`, with `keep` at the end | the goal of step 1 of the solve, 5 seconds, what is in colour then; `merge` ends it after a `do` (`play` merges by itself when the cube has reached it, so `goal 2` can be reached by `play 2.1` ... `play 2.4`) |

It stops at: a blocked turn (it names the tile), `do B` without the back face, a `follow` whose block or place nobody sees (it says which shadow face).

`--silent`: a film without the voice, each sentence as long as it will need. 88 seconds of film took 32 seconds to make.

## A sentence was changed: what to run

1. `hebrew.txt`: the new English line and its Hebrew. `make.py SCRIPT --check`, `check.py`, `subtitle_width.py`.
2. The voice costs money and needs the manager's number before the command (`tools/paid_voice.py`); what is kept is not paid again: `PAID_VOICE=... python3 make.py SCRIPT --sound`, then `PAID_VOICE=... python3 voice_he.py part1-story` (without `.txt`).
3. `python3 youtube.py`, then in the background `VOICE=1 bash drawn_films.sh OUTDIR part1-story`; with all eight in OUTDIR `full.py --from OUTDIR`, `voice_he_full.py OUTDIR`.

Two takes of each Hebrew sentence are spoken, four where it is longer than reckoned.

## What the bandaged 5x5 taught, and what it means here

- **A blocked turn is the subject.** There the tiles in the way are outlined and said before the way round them: `outline blocks`.
- **The hard part is to see which case it is** (Boaz): first the guide's picture and how to recognise it, then the turns. The step about the shape needs this most.
- **Real cubes for the cases** are found by a program and kept in a file, never typed (`step3_cubes.py` there). Here: from the program of G2.
- **One solve through all films,** found by a program that prefers a short one that meets many cases (`pick_scramble.py` there, `solve.py --pick` in the 2x2). Cases that it misses come after it, on other cubes.
- **A changed step cost:** film, subtitles, both voices, the full film and its chapters. So stills first, voice last.
- **Time for the Hebrew from the start** (`room hebrew`): the 5x5's Hebrew had to be shortened to fit.
- **New ones have** Umbriel in both languages, pink outlines, logo and address; the finished 5x5 films don't.

## The films (one script each, so a changed step is made again alone)

1 the story; 2 step 1; 3 the new hold and the loop; 4 to 7 steps 2.1 to 2.4; 8 step 3. Joined later into the full film.

Next: Boaz's comments. After his yes the nine folders go to `For YouTube` (by the home computer, which also keeps the drawn cubes), and this cube into `tools/drive_videos.py`.
