# 3x3 beginner videos

The videos of the guide `guides/beginner-3x3/`, made as the bandaged 5x5 ones (branch `claude/affectionate-shannon-ic7x4a`,
`tools/bandaged-5x5/video/`: its `PRINCIPLES.md` holds Boaz's rules for a video). A video is one small text file and one command:

1. Edit the script, e.g. `part1-story.txt`: the texts, the times, the moves.
2. `python3 make.py part1-story.txt` writes `part1-story.mp4` with the drawn cube: quick, to judge the story.
3. Only when the story is approved, the realistic cube: `python3 realistic.py part1-story.txt CUBES_DIR 0/4 --half` (and 1/4,
   2/4, 3/4 at the same time), then `python3 make.py part1-story.txt --real CUBES_DIR --half` writes `part1-story-real.mp4`.
   Same script, voice and timing.

Needs `pip install pillow numpy onnxruntime bpy`, `ffmpeg`, node and npm (the voice downloads about 120 MB from npm once).

| Command | What it does |
|---|---|
| `voice af_heart` | who speaks (first line); leave it out for no voice |
| `title TEXT` / `text TEXT` | the line on top / what we say: subtitle and voice (`\|` = new line) |
| `card TEXT\|TEXT`, `card off` | big words beside the cube, in place of the title |
| `show solved` / `show solve` / `show solve_step2` | the solved cube / the scramble of `solve.txt` / its cube after step 2; turns can follow |
| `colour step1` ... `step6`, `all` | what is in colour; the rest is grey, as in the guide |
| `outline centres` / `edges` / `corners` / `yellow blue red` / `none` | a pink outline (Boaz, 2026-12-22: orange was hard to see) on these pieces, until the next `text` |
| `wait 3` | hold the picture 3 seconds (longer if the voice needs it) |
| `goal 2 step2 5` | the cube splits in two; on the right the goal of step 2 fades in (5 seconds), then shrinks beside the cube |
| `goal 1 step1 5 keep`, `goal off` | the same, but the cube on the left stays in its real colours / the goal away (the slow parts) |
| `picture bottom-1 white red`, `picture off` | the guide's picture beside the cube; it stops if our white-red edge doesn't lie as in the picture (`PICTURES` in `make.py`) |
| `play 2 4` | the whole of step 2 of `solve.txt` in about 4 seconds, moves not written; ends by merging the two cubes |
| `speed 1`, then `do U R U' R'` | these moves, 1 second each, written under the cube |

| File | What it is |
|---|---|
| `solve.txt` | one whole solve, a line per step, by the guide's own method; `python3 solve.py 506` writes it, `--pick` finds short ones |
| `make.py` | script to video |
| `realistic.py` | the Blender cube of the guide's pictures (`../real3d_guide.py`), with turning layers |
| `voice.py` | the voice (the same file as the 5x5's) |
| `check.py` | checks: every turn ends as the cube after it; the realistic cube shows the right colours; a sheet of a finished video |
| `stills.py` | every scene of a script on sheets, in seconds, without voice: look before making the video |
| `speed.py` | how long Blender needs for one picture |
| `make_real_pc.py` | the realistic videos on Boaz's Windows computer with its NVIDIA card |
| `sound/`, `fonts/` | the voice of each finished script, with the seconds of every sentence (written by `make.py`); the letters |

## On Boaz's Windows computer

The way of the bandaged 5x5 videos (2026-12-22, about 50 pictures a minute there with the card, for the 5x5). The script and the
drawn video are made first in the cloud, which also saves the voice in `sound/`; commit both. Then on the computer, in this folder:

    set PYTHONUTF8=1
    python -m pip install bpy pillow numpy                # Python 3.13
    python make_real_pc.py D:\cube-video-3x3 --setup      # once: what WSL's Ubuntu-24.04 needs, into that folder
    python make_real_pc.py D:\cube-video-3x3 sample-step2 # the test: 84 pictures, 18 seconds of video
    python make_real_pc.py D:\cube-video-3x3 part2-step1  # then the real ones

Windows draws the cubes, Ubuntu puts the video together. OUTDIR outside the repository, and not the 5x5 videos' folder. Don't run
it while the 5x5 videos are being drawn: they share the card and the memory. Not tried on that computer yet for the 3x3.

## Plan

- **Part 1, the story** (`part1-story.txt`): made with the realistic cube, `part1-story-real.mp4` (2:26;
  496 cube pictures, 45 minutes here with `--half`), waiting for Boaz's review.
- **Part 2, the white cross** (`part2-step1.txt`, 5:03): the story approved by Boaz (2026-12-22, "part 2 is good, use pink, continue
  with part 3"); the realistic one is for the Windows computer. The four pictures of the
  guide, three met on the story's own solve, then the right-hand case and an edge on top but wrong.
- **Part 3, the white corners** (`part3-step2.txt`): the drawn version, for Boaz's review. The solve has white in front four
  times; two more cubes show the guide's other three pictures.
- Part 1 must be drawn again for the pink outline.
- **Parts 2 to 7**: one slow video per step (white cross, white corners, middle layer, yellow cross, yellow corners in place,
  turn the yellow corners). Real colours all the time, the moves written and then done, every case of the guide. For each
  case first the guide's picture and how to recognise it, then the turn (Boaz, 2026-12-22, about the 5x5 videos).
- **The full video**: all parts joined. Then titles, descriptions, subtitles and thumbnails for YouTube.

Rules: follow the guide, only its sequences; nothing on the website and no upload before Boaz says so; the drawing runs here,
not on GitHub Actions (Boaz, 2026-12-22); no video says how things were checked. Only finished realistic videos are in git (`git add -f`), on the branch
`claude/3x3-realistic-guide`, not on `main`.
