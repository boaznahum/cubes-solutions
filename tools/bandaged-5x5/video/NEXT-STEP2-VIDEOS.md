# The next step 2 videos (bandaged 5x5): what to do

Asked by Boaz on 2026-12-24, after step 2 of the guide changed on `main`. For the session "Bandaged cube solution video"; the drawing is done by `video-creation-hw-server`. Delete this file when both jobs are done.

**Job 2, "advanced 1", goes first** (Boaz, 2026-12-24: "talk to session to create the advanced video"). The tools need purple for both jobs.

## Job 1: the step 2 video again, then the full video

What changed on the page since the step 2 video of 2026-12-23. The page is `guides/bandaged-5x5/index.html`; why it changed: the top of `guides/bandaged-5x5/HANDOFF-step2.md`.

1. **New order, so that the reader has none to remember.** Old 2 is now 1, old 1 is 2, old 4 is 3, old 3 is 4. 5 to 11 keep their numbers. The recipe says: "Go through its cases from the top, and take the first that fits."
2. **Cases 2 and 4: "the opposite is free or occupied".** They fit either way, and a tile in the opposite slot stays up. Cases 1 and 3: "both are free".
3. **No thin or dashed line any more. Purple** is the slot from which the moves bring a tile down, before and after. In the green cases it must be free; in case 10 a tile stands there.
4. **The three checks:** "Cyan: free? Purple: free? Red: all empty?"
5. **Cases 8 and 10:** "Flat on yellow, the opposite is free / occupied". In case 8 cyan is on the opposite slot, where the tile goes; the front slot has no mark.
6. **Cases 1, 3, 5 and 7** say which case to try when the purple slot is occupied.
7. **Cases 9, 10 and 11** say Changes, Stays, Check and Next: which tile goes up next, and with which case.

The tools:

- `../step2_video_cubes.txt` already has the new numbers (the same cubes; `python3 ../step2_video_cases.py check` passes).
- `part3-step2.txt` still has the old numbers, titles and "thin line" texts. `cube 1-R:2` in it now shows another case, so write it again.
- `make.py` and `step2_cases.py` still read and draw the thin line; purple is new for them. In short words for the voice: "Purple: a tile here would come down. So this slot must be free." After the moves: "Purple is where it would lie." In case 10: "Here a tile stands in purple. It comes down."
- In a green case more than one tile can go up at once on a real cube.

Then: the full video, the subtitles in both languages, the Hebrew voice, the chapter times, the descriptions. When the new videos are on YouTube, take the note `id="step2-video-note"` off the page.

## Job 2: a new series, only step 2 cases on real cubes

Boaz: "I want a special video only for step 2 cases even more then one video we will add cases when we find interesting one". The first video is about cubes where blue and grey cases are needed. Its title (Boaz, 2026-12-24): "Bandaged 5x5, step 2 cases: advanced 1".

The six cubes, easy to hard, are in `../step2_advanced_cubes.txt`: how many tiles are down, the start, every hold and case, and why the cube is interesting. More cubes: `python3 ../step2_advanced_cubes.py find`, add to `PICKS`, `write`, `check`. In 34,000 scrambled cubes none needed blue and grey together.

## For both

First the script and a few stills, and Boaz looks at them. Then the drawn video. Then, after Boaz says yes, the realistic one.
