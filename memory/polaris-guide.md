Saved 2026-12-29 22:24 UTC, commit ac12cbb9

# polaris-guide: memory (2026-12-29, 22:30 UTC). In work: the look of the drawing model, then the new guide (#217)

Boaz asked this session to save all so that he can start a new one. Nothing is uncommitted. **The branch is NOT on main and must not go there yet:** it holds the draft of the new guide up to Step 1 and the trial of the look.

## Boaz's order of work (his words, in my chat, 2026-12-29)
"Your goal is to improve the core component that generate images and it's responsible to the quality of images in the video. Guide and application. This is the goal before any fix to the guide, application, or video." And through the QA: "let me see a preview before committing."
So: first the look of `tools/polaris-cube/real3d.py`, then the guide. Boaz writes in the Guide's chat himself: each thing he types goes to the manager (`bash tools/manager/wake.sh add polaris-guide --boaz`) and to the QA in the talk.

## 1. The look of the model
- **real3d.py is unchanged.** The trial is `tools/polaris-cube/look_trial.py`: it changes real3d's numbers while it runs (dict NEW: pointed star tips, wider grooves with rounded lips and a coloured floor, thicker star with a stem under it so that nobody sees through the puzzle, soft shine). Run: `python3 -B tools/polaris-cube/look_trial.py OUT old|new`, then `OUT sheet` (photo | now | trial), `OUT new-moves`/`old-moves`/`moves` (turn and twist on their way), `OUT views` (two points of view), `OUT turn-views` (the Right turn in four points of view). Each drawing run is 1 to 2 minutes here: in the background.
- Boaz's 5 sharp photos of the real puzzle from a corner: `tools/polaris-cube/photos/corner-solved-red-blue-white-1..5.jpg` (5 is the one the sheet uses).
- Boaz on the first trial sheet: **"I approve it, but I want to see a preview of rotation of corner and twist of corner."** After that the trial got pointed tips, groove floors and shine (from his new photos); he has seen that sheet and has said nothing against it. **Not yet done: move NEW into real3d.py** (its numbers, the bevel on corner and leaf pieces, the stems, the skirts under a wider star, the dark bands off). Then: check(), `python3 model.py`, tell the QA the commit (the App's shape.js and the Video's clips follow), redraw all pictures. Before that, ask him once: "the look is as in the clip: shall I put it in the model now?"
- Still unlike the photo: the real red is more coral, the real blue lighter; colours were not touched.

## 2. The point of view is open again
- Today he chose "Always B" (yaw 28, pitch 24, `EYE` in figures.py; rule in HOW-TO-MAKE-A-GUIDE.md "One point of view for all figures of a page"). Then, on the turn preview: "The rotation before and after the rotation, the cube is the same." "Maybe the point of view is confusing me. We need to find a better point of view that the right corner move will can be shown. This is the most used move in the guide." "the right corner is the corner of the top right." He also asked for the Polaris in the 3x3's point of view (A = yaw 45, pitch 35.26) "and let me choose": he has both sheets (views, turn-views with A, B, C = 8/18, D = -25/22) and has not chosen.
- **A clip is ordered from hw, his words: "I want a clip made on my hardware computer. I want it soon." "360 degrees of the right corner, a full cycle." "Yes, slowly, so I can see."** Tool: `tools/polaris-cube/video/turn_cycle.py` (trial look, three turns of 4 s, 21.8 s). Order: talk `white-white-324` as `guide-polaris`, message 1, commit ac12cbb9; hw answered (hw:96) that it draws view B, then A and D, and puts each in Drive "Polaris Cube/Temp, not for YouTube" as "Right corner full cycle, view B.mp4" (A, D). **Next: read that talk (`bash tools/talk.sh read white-white-324 guide-polaris`), find the files in Drive, give Boaz the links in the chat, ask which point of view.** Then set EYE and the rule, and redraw.
- My reading: in stills no view shows the turn, because the turning position is a jumble of colours before and after. Ideas not yet shown to him: the half that stays in pale colours; an arrow round the corner; two stills only (before, after) with the three stars marked.

## 3. The new guide (#217), paused
- Draft on this branch: text and 25 pictures up to the end of Step 1 in view B (commit 19a138bb); Steps 2 and 3 still have the old pictures in mixed views. Live guide unchanged.
- Boaz saw it as a private artifact (slug 33a53220-a326-42a0-a520-59c68bafa2de, last version 1798580624-20b9; made with `python3 tools/guide-preview.py polaris-cube HEAD OUT "Draft. ..." moves`, then publish_files). He can't open GitHub links. His verdict on the part up to Step 1: "Almost let's continue"; what is missing he didn't say: ask.
- Step 2 (stars): one hold instead of the table of cases, tried in `tools/polaris-cube/star_rule_try.py`: **home on top, the star at the back, a wrong third star in front if there is one**: always ends, at most 4 runs, mean 2.8, over all 360 arrangements. Not yet in model.py CHECKS, not on the page. The words "Down, down, up, up" (index.html, about line 390) clash with the corner names: new words, and tell the QA and the App. No `#ready=` links yet.
- Notation of the new guide: Right = URF (R), Left = ULF (L, l), Back = URB (B), Down = DRF (d); capital = turn, small = twist; ' = anticlockwise.
- Shadows: each hidden face slides straight out of its side (left to the left, back to the upper right, bottom down), flat, as large as the faces, with its name (FAR and far_for in figures.py).
- An arrow ring seen from its edge leans to the reader (arrows3d.TILT).
- Going live: the QA approves the exact commit with a list of picture numbers old (29 figures) → new (34); merge main; `git push origin HEAD:main`, never forced; look at the live page; comment in #217 without saying that Boaz saw or approved it; then one line to the manager (`wake.sh add polaris-guide`): Step 1 live, /effort medium.

## How to draw and test (unchanged from before)
- `pip install bpy shapely pillow numpy scipy`. Pictures: functions in guides/polaris-cube/figures.py, drawn by `python3 -B tools/polaris-cube/real3d_guide.py NAMES` (--out DIR for a trial); finished drawings are kept in /tmp/polaris-real, gone with the container (16 pictures with arrows = 35 minutes anew). A change of real3d.py makes every drawing new.
- `bash tools/polaris-cube/check_all.sh` (model, guide, rules, links, fit, sharp, app). Sharp: 3 per phone point at 390, 2 on a computer. Raise ?v= of a changed picture.
- Model of this session: Boaz set claude-fable-5-2 himself.

## Learned
- Two drawing runs at once take twice as long on 4 cores; a foreground command over a minute is moved to the background.
- A waiting loop with `pgrep -f` finds itself: wait for a file.
- Under the star's tips a root has no room (the leaf sweeps there): the stem goes under the star's middle.
- A thicker star plate needs a lower SKIRT_TOP (0.84 with STAR_DEPTH 0.09), else the skirts shrink.
- Old: a shallow clone shows false merge conflicts (`git fetch --unshallow origin`); #120, #194, #155 wait for Boaz.
