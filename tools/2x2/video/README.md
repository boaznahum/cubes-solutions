# 2x2 videos

The videos of the guide `guides/2x2/`, made like the [3x3's](../../beginner-3x3/video/README.md); Boaz's rules for a video: [`HOW-TO-MAKE-A-VIDEO.md`](../../../how-to-create-a-cube/HOW-TO-MAKE-A-VIDEO.md).

**Status (2026-12-28, #167, #197):** all four parts are made, **English only**, in Drive, "2x2/Temp, not for YouTube". Part 3 is made again with the new Step 2, one corner first and then the other three (Boaz said yes). The solve is the same, so parts 1, 2 and 4 stay as they are. Nothing goes to YouTube.

Part 3 was made once more on the same day: parity is one case, and the film says why it needs no new sequence.

| Part | Length |
|---|---|
| 1, the story | 2:09 |
| 2, step 1 | 4:17 |
| 3, step 2 | 4:36 |
| 4, step 3 | 2:34 |

The full video, all four joined: 13:35.

**Boaz said yes to all four parts on 2026-12-28.** Titles, descriptions, tags and English subtitles are in `youtube/`, the thumbnails in `thumbnails/`.

Hebrew, because Boaz asked for it on 2026-12-28: subtitles (`subtitles_he.py`), descriptions (`description-he.txt`), thumbnails (`tools/thumb_he.py`) and the voice (`voice_he.py`, `voice_he_full.py`). Nobody has gone over `hebrew.txt` yet; after a change there, make the subtitles and the voice again.

| Script | What it is |
|---|---|
| `part1-story.txt` | the story: three goals, then a quick solve |
| `part2-step1.txt`, `part3-step2.txt`, `part4-step3.txt` | the same solve, slowly, one step each; part 3 has one more cube, for parity |
| `sample-step3.txt` | the sample: one corner of step 3; its words are those of part 4 |

1. `python3 make.py SCRIPT --check`: the moves, and the length, guessed. Nothing is spoken.
2. `python3 stills.py SCRIPT OUTDIR`: every scene on sheets, in seconds. Look at them.
3. `python3 make.py SCRIPT`: the drawn video with the voice.
4. After the yes: `realistic.py`, then `make.py SCRIPT --real CUBES_DIR --half`; on Boaz's computer `make_real_pc.py` does both.

**The realistic film without Boaz's computer,** in a cloud session, free (tried 2026-12-28: `pip install bpy` works with Python 3.13; 4 processors drew a picture in about 5.6 s, so the 701 of part 3 take a bit more than an hour; stopped after about 45, because the computer at home was back and has them all). In the background; a stopped run goes on where it was:

    for i in 0 1 2 3; do python3 realistic.py part3-step2.txt CUBES_DIR $i/4 --half & done; wait
    python3 realistic.py part3-step2.txt CUBES_DIR --half          # what is left over
    python3 make.py part3-step2.txt --real CUBES_DIR --half --old-sound

Needs `pip install pillow numpy`, `ffmpeg`, `bpy` for the realistic cube, and `scikit-image` only for `nets.py`. The voice and the letters are the 3x3's own files, not copies.

The commands of a script are the 3x3's. Different here:

| Command | What it does |
|---|---|
| `colour step1`, `step2`, `step3`, `all` | what is in colour; the rest is grey |
| `outline white blue red, white blue orange: blue` | a pink outline round these corners; after a colon only the sides in these colours. `corners`: all, `none` |
| `picture corner-1 white blue orange` | the guide's picture beside the cube: `first`, `corner-1` to `-4`, `twist-1`, `twist-2`; it stops if our corner doesn't lie as in it, or isn't the next one |
| `picture count-1` to `-3`, `cycle-1`, `cycle-2`, `parity-1` | the guide's pictures of 2c to 2e, with ticks, arrows, the left side and the back; it stops if other corners are in their places on our cube, before or after the moves |
| `picture off`, `picture off keep` | our cube alone again; `keep`: with its outline |
| `ticks on`, `ticks off` | a tick on each corner of our cube that is in its place, as in the guide; not in the middle of a sequence, where it would only flash |
| `during shadows bottom`, `during picture ...` | the same, but it comes while the sentence before it is said, not after it |
| `room hebrew` | each sentence gets the time that its Hebrew will need, reckoned from its length in `hebrew.txt`; so the Hebrew voice fits over the same film later |
| `same solve_step1` | stops if the cube isn't the one after step 1 of the story |

| File | What it is |
|---|---|
| `solve.txt`, `solve.py` | the whole solve, by the guide's own `Solver`; `--pick` finds short ones that meet every case. Number 1525 has all four cases of step 1, the sequence twice in step 2, and both cases of step 3 |
| `make.py` | script to video |
| `realistic.py` | the cube of `../cube3d.py`, made once; for each picture it is painted and turned. The middle with the screws turns with the white-red-green corner |
| `nets.py`, `nets.npz` | the shape of a piece, saved, so that the computer that draws needs no `scikit-image`. Run it after a change of `look.json` or `cube3d.py` |
| `trace.py` | where every corner is, move after move: to write the words and outlines of a script |
| `check.py` | every turn ends as the cube after it; `--words`: no frame of any script holds two texts; `--real SHEET.png`: the realistic cube shows the right colours |
| `turn_stills.py` | three frames of each turn of a script on one sheet, to look at before the film is made |
| `new_pictures.py` | how many new cube pictures a changed script needs |
| `film_sheets.py` | a finished film: sheets with a picture of each sentence and of each turn, to look at; and it measures that no text fades into the next |
| `hebrew.txt` | the Hebrew of each sentence, a draft |
| `description-he.txt` | the Hebrew of the YouTube titles, descriptions and tags; `python3 ../../youtube_description_he.py ENGLISH.txt description-he.txt HEBREW.txt` for each video |
| `subtitles_he.py` | the Hebrew subtitles for YouTube, aligned to the right (`.ytt`), from `youtube/`'s English ones and `hebrew.txt` |
| `subtitles.py` | the subtitles in both languages, and the seconds of the turns |
| `full.py` | joins the four finished parts into the full video, a chapter for each; it uses the 3x3's `full.py` |
| `youtube.py`, `youtube/` | title, description, chapters, tags and English subtitles of the five videos: `python3 youtube.py youtube`, again after every change of a film |
| `thumb.py`, `thumbnails/` | the YouTube thumbnails, before and after, in the look of the 3x3's |
| `voice_he.py` | the Hebrew voice, into `sound/`; at normal speed, only long pauses are made short |
| `voice_he_full.py` | the four Hebrew voices joined for the full video, and all five with their names for Drive |
