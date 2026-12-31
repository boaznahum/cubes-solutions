Saved 2026-12-31 14:20 UTC, commit a40a24490

**START HERE, right after the clear.** Boaz typed in this chat on 31 December, to my two questions (the sharp moves clip, up to about 28 minutes on his computer; the voice for the three clips, at most about 3 cents): **"Yes for all start after the clear give me link to the video"**. So, without asking again:
1. Order the sharp moves clip from `hw` (part 1 below), and ring it as talk.sh says.
2. Make the voice of the three clips (part 2 below), sentences of `clips-script.md`.
3. Each one finished: check it, show it to Boaz in this chat WITH ITS DRIVE LINK (Boaz wants links), one line to the QA. The links of the four clips of today Boaz has already.

**All work is on main (948044da2, QA yes qa:221): `video/intro.py`, `check_intro.py`, `clips.py`, `clips-script.md`, stills `review/25..28-*.jpg`. Nothing is half done, nothing is being drawn.** (#155)

**1. The clip of all moves** (`intro.py`, 13 moves, 67.9 s, silent, no subtitles: Boaz's order). Layout C as in the guide ("Yes, of course", Boaz, 30 December). The trial from the old, softer pictures is "Moves, layout C.mp4" in Drive, "Polaris Cube/Temp, not for YouTube"; checked and shown to Boaz in this chat on 30 December.
- **The sharp drawing: Boaz said yes on 31 December.** Order from `hw`: a new empty folder, `CUBE_GPU=1 python intro.py draw FOLDER 1080 64 --part k/3`, then `join FOLDER 1080 OUT.mp4 18` (under 9 MB, else a higher CRF). At most about 28 minutes, calculated from 745 s.
- After it: `check_intro.py CLIP.mp4 STILLS SHEET.jpg` (stills: `intro.py draw STILLS 540 12 --stills`), show Boaz, one line to the QA.

**2. The three older clips made again as in the new guide** (Boaz, 30 December: "everything should be according to the new guide and match the application"): `clips.py`, text in `clips-script.md`. Silent so far.
- **All three are drawn, checked and shown to Boaz here on 30 December**, silent, in Drive Temp: "Corner turn R, silent.mp4", "Elevator, silent.mp4", "Star moves, silent.mp4". Nothing to do again. No word from Boaz about them yet.
- **Voice: Boaz said yes to the price on 31 December** (about 1,100 characters, at most 3 cents; from memory, not looked up). Same Google voice, Umbriel. `speak.py` works with the old `moves.py`; for `clips.py` its `make()` needs the line and cues of `clips.story()` (cues: sentence -> frame; every cue comes after a rest, so the picture can be held there).
- `moves.py` stays as it is: the app builds its clips from it (App needs no new list, qa:218). A change there: tell the App and the QA.
- The old three clips with voice in Drive are out of date (old names and view); they go nowhere.

**Later:** clips of Step 1, then Step 2, from the live guide page, script first as a text file. Read the page anew: Step 2 was rewritten.

**What Boaz said here:** a floating piece may leave the picture during a turn and come back; don't zoom out too much for it. His computer does the big drawings, when needed. Nothing to YouTube.

**Worth knowing**
- `intro.py` takes its places from the guide (`G.PLACE`, `G.SHADOW`, `G.FRONT`, `G.OUTER`): a change of `figures.py` changes the clip or breaks it. After each merge of main run `python3 intro.py` and `python3 clips.py`: both must say ok.
- Blender draws only puzzle and arrow (and NAME.id.png for the outlines); faces, letters, words, logo are laid on by `join`. So their changes need no new drawing.
- `pip install bpy pillow shapely numpy` in a new container. "refusing to merge unrelated histories": `git fetch --deepen=300 origin main`, then merge.
- hw keeps the 747 pictures. Nothing in Drive is deleted. Drive links never in a talk or in git.
