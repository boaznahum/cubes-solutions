# Bandaged 5x5 videos

A video is one small text file (the script) and one command. No Claude needed to change it:

1. Edit the script, e.g. `part1-story.txt`: the texts, the times, the moves.
2. Run `python3 make.py part1-story.txt`. It writes `part1-story.mp4`.

Needs Python with Pillow (`pip install pillow`) and `ffmpeg`. Every turn is checked on the guide's `model.py`: if a long tile blocks one, it stops and names the line. `--check` only checks, no video.

| Command | What it does |
|---|---|
| `title TEXT` | the line on top |
| `text TEXT` | what we say: the subtitle (`\|` = new line), read aloud when there is a voice |
| `show solved` / `show solve` | the solved cube / the scramble of `solve.txt` |
| `show solve_step1 Dw Rw` | the cube of `solve.txt` after step 1, then these turns |
| `show full:1:13 x y'` | another test scramble, turned with whole-cube turns |
| `colour step1` ... `step5`, `step6a` ... `step6c`, `all` | what is in colour; the rest is grey, as in the guide |
| `reveal step2` | like `colour`, and the pieces that get their colour now have an orange outline until the next `text` (write the `text` before it) |
| `wait 3` | hold the picture 3 seconds |
| `goal 2 step2 5` | the cube splits in two; on the right the goal of step 2 fades in (5 seconds), then shrinks beside the cube. The next `play` ends by merging the two |
| `play 2 4` | the whole of step 2 of `solve.txt` in 4 seconds, moves not written; turns of the whole cube are slower, so it takes a little longer |
| `speed 1`, then `do Fw d Fw'` | these moves, 1 second each, written under the cube. They wait until the `text` before them is said |
| `merge` | the goal beside the cube merges with it; it stops if the cube isn't at the goal |
| `outline yellow blue red` / `outline blocks U` / `outline none` | an orange outline on that edge or corner with its long tile / on the long tiles that block `U` / off. Write it after the `text` it belongs to |
| `lines on` / `lines off` | the big 3x3 drawn over the cube (`colour big3x3` = only its tiles in colour) |
| `shadows on` / `shadows off` | the left, back and bottom faces slide out next to the cube, seen through it, as in the guide / back in. In a turn, tiles travel between the cube and them |
| `cube 1-R:2` / `match 1-R` / `alone` | step 2: the second real cube of case 1 in `../step2_video_cubes.txt` (`R`: its slot right of the centre), with the guide's picture beside it and the guide's outlines on the cube / the picture beside the cube as it is now / the picture away. It stops if the case doesn't fit. `cube 1-R:2 source`: only the source outlined, no picture yet |
| `nofit 6-L`, `cube red-1-R` | the same for a cube that only looks like that case: a taken red outline is drawn thicker |
| `pic 1-R` / `pair 1-R 2-R` | the guide's own picture instead of the cube / two side by side (`guide-pictures/`, written by `python3 step2_cases.py pictures`) |
| `board on`, `board 1 blue`, `board off` | the recipe at the side; the line at work lit, the colour of the cases. In a `do` it lights Side or Dw itself |
| `row 1-R:2 It stands/cases 1 and 2 \| ...` | small cubes in a row, words under each |
| `mark free F14 F24`, `mark full B12 B22`, `mark purple B12 B22` | one slot outlined: cyan, a full dark line (occupied), or purple (a tile there comes down) |
| `show step2 48 Dw` | the scramble `full:1:48` with step 1 done, then these turns |
| `goal 2 step2 5 keep`, `goal off` | the goal, but the cube on the left stays in its real colours / the goal away |
| `cube L-back` / `match L-back` | the same for a swap of step 3, with arrows: `L-back`, `L-left` (left of centre: front and back / left face), `R-back`, `R-right`, `double` |
| `cube x-row4-R` / `match x-row4-R` | the same for a case of step 4, with an arrow from the yellow piece to its place: `x-row4-R`, `x-row4-L`, `x-white`, `t-row4`, `t-row3-R`, `t-row3-L`, `t-white`; `show cube full` = its place on top is yellow already |
| `outline centres todo` | outlines the small yellow pieces not on top yet; `x` / `t`: what is at the four X- / T-places on top; `outline case x-row4-R`: the pieces at that case's start and at its place on top |
| `go orange green` | step 5: an orange outline on that edge or corner, an arrow to its place, the place in light blue. Until the next move or `text` |
| `cube 6b-A2` / `match 6b-A2` | the same as above for a case of step 6: `6a-right`, `6a-left`; `6b-A`, `A2`, `B`, `B2` and their mirrors `6b-Am` ..., part 2 `6b-S`, `S2`, `Sm`, `Sm2`; `6c-x`, `xm`, `t2`, `t3`, `t3m` |
| `outline white up` / `halves swapped` / `front todo` / `spot 6c-t2` | the white edge middles with white on top / the white edge halves not home / the wrong small centres in front / the piece now at that case's goal |
| `play fix 26` | the end of the parity cube `6b-parity` (6a and 6b again), quickly |
| `outline tiles left` | outlines long tiles: `left` / `right` of centre, on a `wrong` face, or still `down` |
| `show cube L-left y'`, `show tiles F12 F22 blue; ...` | a real cube after these turns; a cube ready for step 2, from its 8 long tiles |
| `card TEXT\|TEXT` | an opening: big words beside the cube, in place of the title; `card off` takes it away |
| `note TEXT` | a small blue line above the subtitle, e.g. a link; `note` alone takes it away |
| `voice Umbriel` | who speaks (first line of the script; `af_heart` in the videos until 2026-12-24); leave it out for no voice |

`solve.txt` is one whole solve, a line per step, following the guide with only its sequences. `python3 solve.py 21` writes it for another scramble.

Voice: the script's `voice` line, or `--voice am_michael` to try another (see `voice.py` for what it needs; the first run downloads about 120 MB).

Two helpers: `python3 check_video.py X.mp4 sheet.png` checks the drawing and puts the whole video on one picture; `python3 pick_scramble.py 300` lists the scrambles with the shortest solves.

The ideas behind the video, and how to use this for another cube: [`HOW-TO-MAKE-A-VIDEO.md`](../../../how-to-create-a-cube/HOW-TO-MAKE-A-VIDEO.md).

## Where the videos are

The tools, scripts and texts are here, on `main` (since 2026-12-23). **The videos are not in git: they are kept in Google Drive**
(Boaz, 2026-12-23), and git ignores `*.mp4`. A tool that needs a finished video looks for it beside its script (`--old-sound` and
`make_real_pc.py` take the sound of the drawn `PART.mp4`): `python tools/drive_videos.py restore` brings them all from Drive, or make it again with `make.py`. The videos made
until 2026-12-23 are also on the old branch: `git show origin/claude/affectionate-shannon-ic7x4a:tools/bandaged-5x5/video/PART.mp4 > PART.mp4`.

## The plan (Boaz, 2026-12-21)

- **Part 1, the story** (`part1-story.txt`): from a scramble, each main step's goal, then a quick animation to it. Made, waiting for Boaz's review.
- **Then each step slowly**, one script and one video per step. `part2-step1.txt` is step 1: made, approved by Boaz 2026-12-21 ("It is perfect"): keep its pace and style for the next steps. `python3 pieces.py` lists step 1's moves piece by piece, for writing it.
- `full-part1-story.txt`, `full-part2-step1.txt`, `full-part4-step3.txt` ... `full-part9-step6c.txt` (written by `python3 full_parts.py`, don't edit them): the parts for the full video with the voice Umbriel; the separate videos keep their old voice. The full video is these eight and `part3-step2-short.txt`. The pictures are the same, only the timing is new. After a change of a part: `full_parts.py`, `voice_lengths.py`. For the computer that draws them: `make.py PART.txt --sound-only PART.mp4`, and there `--old-sound`.
- `part3-step2.txt` is step 2, written again on 2026-12-24 for the page of that day (new order of the cases, purple marks, voice Umbriel); it stands alone, with its own opening and "More cubes". `part3-step2-short.txt` (written by `python3 step2_short.py`, don't edit it) is the same without those two, for the full video. Every picture of the short one is in the long one, so nothing is drawn twice. `part3-step2-links.txt`: the links for the description. After a change: `python3 step2_script_check.py` (the recipe finds the same cases, the guide's titles, forbidden words), `stills.py`, `voice_lengths.py`. If the guide's pictures change: `python3 step2_cases.py pictures`.
- `part4-step3.txt` is step 3 (4:53), approved by Boaz 2026-12-22 ("Step 3 video is good, start step 4"). Its real cubes: `python3 step3_cubes.py 400` (a few seconds) writes `step3_cubes.txt`.
- `part5-step4.txt` is step 4 (6:38): made, waiting for Boaz's review. Its real cubes: `python3 step4_cubes.py 300` (a few seconds) writes `step4_cubes.txt`.
- `step2-advanced-1.txt` (2026-12-24, Boaz: "a special video only for step 2 cases"): "Bandaged 5x5, step 2 cases: advanced 1", six real cubes that need blue and grey cases, from `../step2_advanced_cubes.txt`; the first script with purple marks and the voice Umbriel. `python3 step2_script_check.py step2-advanced-1.txt` also checks that every "No: the purple slot is occupied" is the real reason on that cube. Boaz approved the drawn video 2026-12-24; `sample-advanced-1.txt` (the start of cube 5) is the short realistic sample before the whole realistic one. Its texts: `youtube.py OUTDIR step2-advanced-1` (it is in `EXTRA`, beside the nine), then `youtube_he.py`; its thumbnail: `thumb.py CUBES_DIR OUTDIR 10`.
- `part6-step5.txt` (step 5), `part7-step6a.txt`, `part8-step6b.txt`, `part9-step6c.txt` (step 6, three videos): the rest, asked for by Boaz 2026-12-22 ("I want to finish the video. The whole video"). Real cubes of step 6: `python3 step6_cubes.py 120` (20 seconds) writes `step6_cubes.txt`; `python3 stages.py` lists step 5 turn by turn; `python3 last_centres.py` finds the last centres face by face. `python3 stills.py part8-step6b.txt OUTDIR` shows every scene of a script in seconds, without voice: look at it before making the video. `sh make_part.sh part8-step6b OUTDIR` makes one part, checks it and puts pictures of it on sheets.
- **`my_cube.py`: step 2 on your own cube, without Claude** (Boaz, 2026-12-22). Write the 8 long tiles in `my-cube.txt` (how: see there), run `python3 my_cube.py`: it follows the guide's recipe and writes the script and the video (`my-cube-step2.mp4`). `--check` only prints the solution, `--test 1000` checks the tool on test scrambles (300 of 300 solved, at most 9 cases). When the guide's recipe changes it follows by itself; run `--test` again.
- **Realistic pictures (preview, 2026-12-22)**: `real3d.py` draws the cube with Blender to look like Boaz's real one (raised tiles, shiny black body, colours by eye from six photos); `real3d_compare.py` puts it beside the video's drawing to check it. `real3d_clip.py` makes a clip of a few seconds (turns that end solved, about 16 s a frame at 24 samples). About 30 s a picture (1280 wide, 48 samples) on 4 processors, so stills and thumbnails, not whole videos, unless on a graphics card. Not used in any video yet: waiting for what Boaz thinks of the preview.
- **Whole videos with the realistic cube (Boaz, 2026-12-22)**: part 1 first; after Boaz approves it, the other parts and the full video. `realistic.py SCRIPT CUBES_DIR` draws every cube the video needs (part 1: 1,513 pictures, about 2 hours here), then `make.py SCRIPT --real CUBES_DIR` makes `...-real.mp4` (1920 x 1080). Same script, voice and timing, so the subtitles fit both. `realistic_look.py` shows a few frames first. The hidden faces are part of Blender's picture; marks and arrows are drawn on top (`on_screen` = Blender's camera). `--half` (for both commands) draws turns with 15 pictures a second: parts 2 to 9 then need about 12,800 pictures, about 18 hours here (4 processors), instead of 24,500. **Not on GitHub Actions** (Boaz, 2026-12-22: the account must not be put at risk; GitHub's terms allow Actions only for the repository's software and forbid a disproportionate load). `sample-step2.txt` is a short sample of step 2.

`make_real_pc.py` does the same on Boaz's Windows computer with its NVIDIA card, about 50 pictures a minute instead of about 15 (its docstring says how). There `make.py --old-sound` copies the sound of the drawn video and takes the timing from `voice_lengths.json`; run `voice_lengths.py` again when a script's words change. `realistic_speed.py` measures a computer. `realistic_turns.py` shows every kind of turn beside the drawn one: run it after any change to `real3d.py` (until 2026-12-22 half turns such as F2 and y2 went the other way; the videos made before that were made again). `realistic_compare.py PART OUTDIR` checks a finished realistic video against the drawn one: size, length, sound, and the direction of its half turns.

`sh make_real_all.sh CUBES_DIR LOG_DIR` makes parts 2 to 9 one after the other; run it again after a stop, it goes on where it was.
- **YouTube thumbnails**: `python3 thumb.py CUBES_DIR thumbnails` makes all ten in `thumbnails/` (0 full video, 1 story, 2 to 9 the steps): the realistic cube before and after the step, the step's name in orange.
- **To do, maybe, not now (Boaz, 2026-12-22)**: the same realistic pictures for the guide page, from the guide's model.
- **Done in step 2, still open for `my_cube.py` (Boaz, 2026-12-22, after the video of a real scan)**: the video names "Picture 1" before showing it, and shows the picture only once the cube already matches. The hard part is seeing *which* picture fits. So: show the guide's picture first, then how to recognise it on your cube (which tile, which empty place, what turns bring them there), then turn. The first real scan worked (one tile left down). His work phone blocks github.com in the browser and the app doesn't show the file; this container can't download it either (blob host), but the run's log has the tiles: make the video here with `my_cube.py --tiles` and send it in the chat.
- **From a phone**: the tap page (`tap-page.html`, written by `python3 tap_page.py` from `tap-page.template.html`; private copy: https://claude.ai/artifact/RGXmXBnnRnc4WgvWjpCWxu) gives the 8 tiles as one line, from six photos, one per face, in any order and any way round (read in the browser, nothing is sent), or by tapping. Boaz has a Fly.io account and asked about one link for everything (photos in, video out): not now (2026-12-22). Paste that line into a session, which runs `my_cube.py --tiles`. The "Cube video" button on GitHub Actions was removed (Boaz, 2026-12-23: no videos drawn there). Check the page: `python3 tap_page_photos.py DIR 100` draws test photos, `tap_page_check.js OUT DIR` reads them (2026-12-22: 54 of 54 right, 6 of 6 with a face twice told); `tap_page_real.js` reads one face of a real photo (25 of 25 squares; a whole real cube not tried yet).
- **Voice**: Umbriel (a man, Google), in English and Hebrew, for new videos, chosen by Boaz 2026-12-24. The finished videos have `af_heart` and, in Hebrew, Kore; they stay so for now.
- **Transcript**, later (Boaz asked 2026-12-21, not now): made by `make.py` from the script's `text` and `do` lines, with their times.

Not on the website yet.

## YouTube

`python3 youtube.py OUTDIR` writes, for each part, one text file (title, description with links and chapters, tags, script)
and the subtitles (`.srt`, upload "With timing"). `python3 youtube.py OUTDIR full` joins the nine videos into one, with
its own text and subtitles. All the files are kept in Google Drive, `My-Videos-ai/Bandaged Cube/For YouTube`,
one folder per video (names: `how-to-create-a-cube/HOW-TO-MAKE-A-VIDEO.md`. The Drive connection takes files up to about 7 MB: the videos are copied on Boaz's computer.

Every title-and-description file that goes to Drive also has a `TAGS` part (the words for YouTube's Tags box, with commas
between them), and its name ends in `.txt` (Boaz, 2026-12-23). The scripts write it; the words are `VIDEO_TAGS` in `youtube.py`.

**The title, description and tags of all eleven films are in [`youtube/`](youtube/)**, English and Hebrew (#264): `python3 youtube_texts.py` writes
and checks them in seconds, without a video; `--check` only compares. The cubes of the step 2 films have their step 1 moves in `step2_film_cubes.txt`
and `../step2_advanced_cubes.txt`: the 3x3 solver finds other moves when the 3x3 guide changes.

**Hebrew needs four things for every video: subtitles, title, description and tags** (Boaz, 2026-12-23).
`python3 youtube_he.py YTDIR OUTDIR` makes them all, one `.ytt` (subtitles) and one `.txt` per video, and an `.srt` with the same subtitles.
**On YouTube use the Hebrew `.ytt`, not the `.srt`**: YouTube shows a Hebrew `.srt` aligned to the left; the `.ytt` says "right" (it works, Boaz, 2026-12-23). The words are in `subtitles-he.txt`,
`youtube-he.txt` (titles, opening lines) and `description-he.txt` (links, chapters, moves, tags); the word list was approved
by Boaz, 2026-12-22. It stops when an English line has no Hebrew.
The 3x3: `python3 tools/youtube_description_he.py ENGLISH.txt tools/beginner-3x3/video/description-he.txt HEBREW.txt`.
Any other `.srt`: `python3 tools/srt_to_ytt.py IN.srt OUT.ytt`.

Hebrew voice (every video needs it; Boaz, 2026-12-24): Umbriel for new videos; sound files with Kore made for all the 3x3 and 5x5 videos, 2026-12-23
(`OUT.m4a`; a sentence too long for its time is said shorter, in `SHORTER`). `voice_he.py` reads the Hebrew subtitles with Google Cloud
Text-to-Speech, each at its own time, so the pictures stay as they are. Its docstring says how, and where the key is kept.
To compare all 38 Hebrew voices: `voice_he_samples.py OUTDIR`; its samples are in Drive, `Bandaged Cube/Temp, not for YouTube/Hebrew voice samples` (2026-12-24).

To upload Hebrew subtitles: YouTube Studio, the video, Languages, Hebrew; delete the old subtitles; Upload file, With timing,
the `.ytt`; Publish. Check on the normal YouTube page: the Studio preview doesn't show the alignment.

`python3 videos_page.py YTDIR OUTDIR` makes a private page (artifact) with all the finished videos: play, save to the
phone, copy the title and description. It is https://claude.ai/artifact/QpdTkgCTg5gTa6sP6cCCAH (only Boaz can open it), with a link to
the full video's own page, https://claude.ai/artifact/5rbLeGzR7BTSt3NUKJFtor. The realistic full video is on https://claude.ai/artifact/SHtTDWDLndMKxRTAu79xMU.
`join_check.py` compares a joined video with its nine parts, frame by frame.
Both scripts take `--real` for the realistic videos: the text and subtitles are the same for both.
`node videos_page_check.js OUTDIR shot.png` checks that every video saves whole.

## When a step changes (done for step 2 on 2026-12-23)

1. The guide first, final and on `main`. Then the script, `--check`, the stills, the drawn video, the realistic one (`make_real_pc.py`), the texts.
2. The whole step is shown on other cubes than the one of `solve.txt`, so the other parts keep their pictures. Don't say "the cube we started with".
3. The full video: `python3 youtube.py OUTDIR full --real` joins the parts and writes its text; `join_check.py --real` compares every frame.
4. **All** its subtitles again, in both languages, and the chapter times: everything after the changed part moves. `python3 full_shift_check.py OLD.srt NEW.srt NEW-Hebrew.srt` checks it. The other separate videos keep theirs.
5. One version of each file in Drive, and the new drawn video in `Temp, not for YouTube/Needed by the tools, keep`; then `python tools/drive_videos.py`. YouTube can't replace a video: upload again, set the old one private.
6. Step 2 rules (Boaz): the recipe is the star; the guide's picture first, then the cube, then the turns; three checks, always "Cyan: free? Purple: free? Red: all empty?" (since 2026-12-24; there is no thin line any more, in case 10 a tile stands in the purple slot); go through a tile's cases from the top; "opposite" is only the slot on the opposite face; they are cases, not pictures; say what `y` does where it first comes. In Hebrew: slot = משבצת, case = מקרה, source = מקור, recipe = מתכון.

