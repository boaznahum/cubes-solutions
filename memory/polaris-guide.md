Saved 2026-12-29 23:09 UTC, commit 19ee9b52

# polaris-guide: memory (2026-12-29, 22:55 UTC). In work: the point of view, then all pictures anew, then the new guide (#217)

Boaz asked this session to save all so that he can start a new one. Nothing is uncommitted. **The branch is NOT on main and must not go there before the QA's yes:** it holds the draft of the new guide up to Step 1 and the model with the new look.

## Boaz's order of work (his words, in my chat, 2026-12-29)
"Your goal is to improve the core component that generate images and it's responsible to the quality of images in the video. Guide and application. This is the goal before any fix to the guide, application, or video." And through the QA: "let me see a preview before committing."
So: first the look of `tools/polaris-cube/real3d.py`, then the guide. Boaz writes in the Guide's chat himself: each thing he types goes to the manager (`bash tools/manager/wake.sh add polaris-guide --boaz`) and to the QA in the talk.

## 1. The look of the model: done, in real3d.py since commit b97face1 (2026-12-29, 22:50 UTC)
- Boaz approved the trial ("I approve it, ...") and said "No, you put it." real3d.py has the new look itself: grooves with rounded lips and a floor (GAP, LIP, FLOOR), pointed star tips, thicker star with a stem (STEM), rounder edges (BEVEL), soft shine, lighter inside, no dark bands, PROFILE anew for the thicker star (`twist_room.py` prints it; overlap must be 0.0000). Checked: `python3 real3d.py`, model.py.
- `look_trial.py` now changes nothing (it sees R.STEM) and only draws the sheets: `OUT old`, `OUT sheet` (model beside the photos), `OUT old-moves`, `OUT views`, `OUT turn-views`. Boaz's 5 sharp photos: `tools/polaris-cube/photos/corner-solved-red-blue-white-1..5.jpg`.
- **Not on main; the QA has the commit (talk message guide:72).** The pictures up to Step 1 (turn, twist, n-*, s1-*) are drawn anew in the new look, view B (commit 19ee9b52), and Boaz's private artifact has them (version 1798585765-b7e8). Steps 2 and 3 pictures are still in the old look. The App's shape.js and the Video's clips follow through the QA.
- The flat shadow faces read their shapes (STAR, CORNER, LEAF) and colours from real3d.py (figures.py imports it as REAL; Boaz: "Why not the same component? ... It might be mismatch, no?"). face.svg, icon.svg and moves.svg come from the same numbers and are not made anew yet. The app: on the site its hidden faces are the 3D drawing mirrored; its flat faces on its branch read real3d.py through from_guide.py (qa:174).
- Still unlike the photo: the real red is more coral, the real blue lighter; colours were not touched.

## 2. The point of view is open again
- Today he chose "Always B" (yaw 28, pitch 24, `EYE` in figures.py; rule in HOW-TO-MAKE-A-GUIDE.md "One point of view for all figures of a page"). Then, on the turn preview: "The rotation before and after the rotation, the cube is the same." "Maybe the point of view is confusing me. We need to find a better point of view that the right corner move will can be shown. This is the most used move in the guide." "the right corner is the corner of the top right." He also asked for the Polaris in the 3x3's point of view (A = yaw 45, pitch 35.26) "and let me choose": he has both sheets (views, turn-views with A, B, C = 8/18, D = -25/22) and has not chosen.
- **Clips from hw for him to choose the point of view** (his words: "I want a clip made on my hardware computer. I want it soon." "360 degrees of the right corner, a full cycle." "slowly"; then "Do clips for corners L D B for all the views"; "I want to decide only after I see the four views" is from the call, unverified). Tool `tools/polaris-cube/video/turn_cycle.py OUT FRAMES 1280 32 YAW PITCH --corner=ULF`; orders in talk `white-white-324` as `guide-polaris` (messages 1 to 4). In Drive "Polaris Cube/Temp, not for YouTube": Right, Left and Down corner in views A, B, C, D, all given to him as tappable links (markdown links in the chat; a bare address he can't tap on the call). The Back corner (4 clips) was being drawn at 23:10 UTC: read the talk, give him the links. **He has not chosen the view.** When he has: set EYE in figures.py and the rule, draw again.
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
