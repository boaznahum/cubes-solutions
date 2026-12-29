# 3x3 beginner videos

The videos of the guide `guides/beginner-3x3/`, made as the bandaged 5x5 ones (`tools/bandaged-5x5/video/`: its `PRINCIPLES.md` holds Boaz's rules for a video). A video is one small text file and one command:

1. Edit the script, e.g. `part1-story.txt`: the texts, the times, the moves.
2. `python3 make.py part1-story.txt` writes `part1-story.mp4` with the drawn cube: quick, to judge the story.
3. Only when the story is approved, the realistic cube: `python3 realistic.py part1-story.txt CUBES_DIR 0/4 --half` (and 1/4,
   2/4, 3/4 at the same time), then `python3 make.py part1-story.txt --real CUBES_DIR --half` writes `part1-story-real.mp4`.
   Same script, voice and timing.

Needs `pip install pillow numpy onnxruntime bpy` (and `scikit-image` for `nets.py`), `ffmpeg`, node and npm (the voice downloads about 120 MB from npm once).

| Command | What it does |
|---|---|
| `solve solve-v2.txt` | another solve than `solve.txt`, for `show solve`, `goal` and `play`; before the first of them |
| `voice Umbriel` | who speaks (first line; `af_heart` in the videos until 2026-12-24); leave it out for no voice |
| `title TEXT` / `text TEXT` | the line on top / what we say: subtitle and voice (`\|` = new line) |
| `card TEXT\|TEXT`, `card off` | big words beside the cube, in place of the title |
| `show solved` / `show solve` / `show solve_step2` | the solved cube / the scramble of `solve.txt` / its cube after step 2; turns can follow |
| `colour step1` ... `step6`, `all` | what is in colour; the rest is grey, as in the guide |
| `outline centres` / `edges` / `corners` / `yellow blue red` / `none` | a pink outline (Boaz, 2026-12-22: orange was hard to see) on these pieces, until the next `text` |
| `wait 3` | hold the picture 3 seconds (longer if the voice needs it) |
| `goal 2 step2 5` | the cube splits in two; on the right the goal of step 2 fades in (5 seconds), then shrinks beside the cube |
| `goal 1 step1 5 keep`, `goal off` | the same, but the cube on the left stays in its real colours / the goal away (the slow parts) |
| `picture bottom-1 white red`, `picture off` | the guide's picture beside the cube; its caption says by itself when it has other colours than our cube; it stops if our white-red edge doesn't lie as in the picture (`PICTURES` in `make.py`) |
| `picture top-line` (`top-L`, `top-dot`, `top-swap`, `top-cycle-1 yellow green orange`) | the guide's pictures seen from above, with their arrows; it stops if the picture's moves don't solve our cube too (`TOPS`) |
| `shadows back`, `shadows left bottom`, `shadows off` | these hidden faces float beside the cube, seen through it, as in the guide / back in; while the cube has some, the guide's pictures show theirs too |
| `meanwhile shadows off`, `meanwhile picture ...` | the same, but it moves while the sentence before it is spoken, so the video gets no longer |
| `picture above cross` (`yellow`, `corners`) | our own cube seen from above, after each turn: no corners / only yellow / everything |
| `play 2 4` | the whole of step 2 of `solve.txt` in about 4 seconds, moves not written; ends by merging the two cubes |
| `speed 1`, then `do U R U' R'` | these moves, 1 second each, written under the cube |

| File | What it is |
|---|---|
| `solve.txt` | one whole solve, a line per step, by the guide's own method; `python3 solve.py 506` writes it, `--pick` finds short ones |
| `solve-v2.txt` | written and checked by `solve_v2.py`: the same solve with the guide's white cross of today: another scramble, the same cube after step 1, so steps 2 to 6 are the same turns |
| `sample-step1.txt` | the sample of the new videos: "White and green" of step 1, with shadow faces and turns; its cubes are used again in step 1 |
| `make.py` | script to video |
| `realistic.py` | Boaz's GAN cube as in the guide's pictures (`../cube3d.py`, `look.json`; until 2026-12-27 `../black_cube.py`), with turning layers |
| `nets.py`, `nets.npz` | the shapes of its pieces, ready made, so that the drawing computer needs no scikit-image; run `nets.py` after a change of `look.json` or `../cube3d.py` |
| `voice.py` | the voice (the same file as the 5x5's) |
| `check.py` | checks: every turn ends as the cube after it; the realistic cube shows the right colours; a sheet of a finished video |
| `check_finished.py` | the finished videos: flicker, sound to the end, loudness, every sentence at its subtitle, and the joins of the full video |
| `check_table.py` | the shadow under the cube comes and goes softly, in all scripts; seconds, before the drawing |
| `stills.py` | every scene of a script on sheets, in seconds, without voice: look before making the video; `--real CUBES_DIR 5 12+20`: some of them with the realistic cube |
| `turn_frames.py` | five frames of a turn with a floating face, also as another checkout draws them, to compare |
| `new_pictures.py` | how many new cube pictures a corrected script needs |
| `drawn_already.py` | how many realistic cubes the new scripts need that the finished videos don't have: look before ordering the drawing |
| `full.py` | joins the seven finished parts into the full video, with a chapter for each |
| `youtube.py`, `hebrew.txt` | the title, description, chapters and tags of every video, one text file each in English and Hebrew, named as in Drive, and its subtitles: `python3 youtube.py youtube` writes `youtube/` |
| `thumb.py`, `thumbnails/` | the YouTube thumbnails, before → after, in the look of the 5x5 ones. New ones get the logo (`tools/logo_on.py`, also for new videos); the finished ones have none |
| `speed.py` | how long Blender needs for one picture |
| `make_real_pc.py` | the realistic videos on Boaz's Windows computer with its NVIDIA card |
| `he_all.sh` | the Hebrew voice of the parts, and which sentences are too long |
| `voice_he_full.py` | the Hebrew voice of the full video from those of the parts (`sound/PART.he.m4a`), all eight with their names for Drive |
| `spoken_he.py` | what the Hebrew voice gets: numbers and moves as words, a few pointed words; alone it shows every sentence, and speaks nothing |
| `files_for_drive.py` | one folder per video for Drive: texts, subtitles, thumbnails, and the video with the Hebrew voice |
| `sound/`, `fonts/` | the voice of each finished script, with the seconds of every sentence (written by `make.py`); the letters |

## On Boaz's Windows computer

The way of the bandaged 5x5 videos (2026-12-22, about 50 pictures a minute there with the card, for the 5x5). The script and the
drawn video are made first in the cloud, which also saves the voice in `sound/`; commit both. Then on the computer, in this folder:

    set PYTHONUTF8=1
    python -m pip install bpy pillow numpy                # Python 3.13
    python make_real_pc.py OUTDIR --setup      # once: what WSL's Ubuntu-24.04 needs, into that folder
    python make_real_pc.py OUTDIR sample-step2 # the test: 84 pictures, 18 seconds of video
    python make_real_pc.py OUTDIR part2-step1  # then the real ones

Windows draws the cubes, Ubuntu puts the video together. OUTDIR is `D:\dev\code\python\cube-solutions\not-worktrees\video-output\beginner-3x3` (not the 5x5 videos' folder); which Python: `tools/local-machine-remote-control/STATE.md`. Don't run
it while the 5x5 videos are being drawn: they share the card and the memory.
The 3x3 needs about 3 to 5 minutes a part there.

## Plan

- **Parts 1 to 3** (`part1-story.txt`, 2:26; `part2-step1.txt`, 5:03; `part3-step2.txt`, 3:54): approved by Boaz (2026-12-22),
  drawn with the realistic cube and the pink outline on the Windows computer: `PART-real.mp4`.
- **Parts 4 to 7** (`part4-step3.txt`, `part5-step4.txt`, `part6-step5.txt`, `part7-step6.txt`): made in one go, without a stop
  for each review (Boaz, 2026-12-22: "please finish the full video"). The same solve as part 1; the cases it doesn't meet come
  after it, on other cubes.
- **Parts 2 to 7**: one slow video per step (white cross, white corners, middle layer, yellow cross, yellow corners in place,
  turn the yellow corners). Real colours all the time, the moves written and then done, every case of the guide. For each
  case first the guide's picture and how to recognise it, then the turn (Boaz, 2026-12-22, about the 5x5 videos).
- **The full video** (`full-real.mp4`, 24:19, made by `full.py`): done 2026-12-22, for Boaz's review. All of it, with titles, descriptions and
  subtitles, is kept in Boaz's Google Drive, `My-Videos-ai/3x3/Temp, not for YouTube/3x3 v1, old, black cube`. Where the new ones are: `UPLOAD.md`.
  Thumbnails: `thumbnails/`.
- **The new videos** (2026-12-27, #110; Boaz: "yes, draw the 3x3 videos at home", then "sample is ok"): `PART-v2.txt`, all seven parts and the
  full video (25:19), as the guide is since 2026-12-26: its own white cross without back moves, one sequence in step 5, twice if needed,
  shadow faces, "second layer". Both voices are Umbriel, equally loud. `youtube/` and `thumbnails/` belong to them; the texts of the old videos
  are in git before that day. The old scripts stay as they are. Where they are in Drive: `UPLOAD.md`.
  The Hebrew sound: `bash he_all.sh OUT PART-v2 ...`, then `files_for_drive.py`. The moves alone, without speaking: a copy without the
  `voice` line, `python3 make.py COPY --check`.
- **With the GAN cube** (from 2026-12-27, #110): the same scripts, voices and times, drawn again by `realistic.py`; English only, in Drive in
  `3x3/For YouTube`. The Hebrew voices were spoken again on 2026-12-29 (`sound/PART-v2.he.m4a`), a sound file for each film. The films "with the Hebrew voice" in Temp are still the black cube, with the old voices. **All black ones have a fault that
  the new ones don't:** in part 3 at 198.77 s, and there in the full video, the shadow under the cube flashes for one frame. Joining the Hebrew ones
  again with the new pictures takes it away.

Rules: follow the guide, only its sequences; nothing on the website and no upload before Boaz says so; the drawing runs here,
not on GitHub Actions (Boaz, 2026-12-22); no video says how things were checked. The tools, scripts and texts are on `main`; the
videos are not in git, they are kept in Google Drive (Boaz, 2026-12-23). Those made until 2026-12-22 are also on the old branch
`claude/3x3-realistic-guide`. A tool that needs a finished video (`full.py`, `check.py`) looks for it beside its script:
`python tools/drive_videos.py restore` brings them from Drive.
