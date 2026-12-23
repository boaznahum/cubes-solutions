# How to make a cube guide

Everything needed for one puzzle, from the first look to the videos: the story, the page, the pictures, the cheat sheets, the videos, the two languages, the files. It holds for every puzzle. What is true for one puzzle only is in that puzzle's `README.md`.

- The short list of rules every session loads by itself: [`CLAUDE.md`](CLAUDE.md). If the two ever disagree, tell Boaz; don't pick one.
- What each guide still lacks: [`TODO.md`](TODO.md). Folders and the site: [`README.md`](README.md).
- Good examples: step pages, Five Axis 5x5 and bandaged 5x5; realistic pictures, bandaged 5x5 and beginner 3x3; videos, beginner 3x3.

## 1. How we work

1. **Ask where the method comes from.** Every source is credited by name with a link.
2. **Story first** (section 2). Boaz agrees to it before any step is written.
3. **One step at a time:** model, text, pictures, checks, then show it.
4. **Preview or push?** When a visible change is ready and checked, ask Boaz with buttons. He decides each time.
5. **A question is not an order.** When Boaz asks or discusses, answer in short; change things when he says so.
6. **Order:** guide, cheat sheets, realistic pictures, videos. The cheat sheet waits until the guide is finished; the videos wait until the guide is final and on `main`.
7. **Every script goes in `tools/`** and is committed with the work. Videos never go in git.
8. Keep it simple: the fewest buttons, options and patterns to remember.

## 2. The story

Before any step in detail, write the story of the whole solution, and put it on the page:

- the steps in order; for each: what it **starts from**, its **goal**, and whether a **parity case** can come up;
- why it is done this way ("the left and right edges are the store").

How to split it:

- One step = one goal the reader can see on the puzzle. A big step gets sub-steps (1a, 1b), each with its own goal.
- The first layer is built on top, as in the 3x3 beginner method. Then the puzzle is turned over for the last layer.
- Related cases are one pattern, not a list: say what links them (the same sequence backwards, a mirror).
- **Test:** could a script that has only this page, and no model, solve the puzzle? Every condition must be something the reader can see on the puzzle. "Only when nothing else goes" is not.

## 3. The guide page

One folder per puzzle in `guides/`: `index.html`, `README.md`, `model.py`, `figures.py`, `img/`, `cheat-sheet.html`, `cheat-sheet-bw.html`. Copy the frame from `guides/star-square-1/index.html`.

From top to bottom:

1. Crumb line, with the "Cheat sheet" and "B&W cheat" buttons.
2. Title, and right under it the credit.
3. A few lines: what this puzzle is. A photo with its background removed.
4. The contents box, with every section and sub-section.
5. The cheat sheet section.
6. The notation, then the story, then the steps.
7. Sources. One plain line for a real assumption ("This page assumes ...").
8. Boaz's contact line.

Each step and sub-step, in this order:

1. **Goal:** what the puzzle looks like when it is done.
2. **Matters / Doesn't matter:** two short lines.
3. **The goal picture.**
4. **The cases:** each one before → after, with its moves in the picture.
5. **The recipe,** with the moves written out in full on every line that uses them.
6. `↑ Contents`. On a phone never more than 2 screens between two of these links.

The words:

- Short sentences, plain words, the answer first.
- Introduce a sequence where it is used. No "tools" section, no "do Algorithm 1".
- Wherever `y` is used, say there what it does: turn the whole cube like `U`, so the right face comes to the front.
- No text about the computer model, how something was checked, or Boaz. That goes in the `README.md`.

**Nothing goes on a page before the model has checked it:** every sequence is in the `CHECKS` table of `model.py`, and `python3 model.py` passes.

## 4. The pictures

**Drawn from the model** by `figures.py`, never by hand. When a picture changes, raise the `?v=` on its links.

- **View:** always from the front and right, a little above. "front" is written under the front face. Never a mirrored view.
- **Grey = the piece doesn't matter. Colour = it matters:** it is already solved, or it is being worked on now. Example: for the cross on top, the corners are grey. Only the last goal looks solved.
- **Before → after:** starts from the problem, ends in order, the moves next to the arrow.
- **Make it stand out:** a thick outline on the pieces that moved, orange for the one piece to follow. Arrows where the movement is hard to see.
- **Bring the moving piece to the front** first (`Dw`, `D2`), and use moves on faces the reader sees.
- **Hidden faces:** suggest shadow faces (the hidden face floats beside the puzzle, seen through it), as in the bandaged 5x5. Not all cases fit: show Boaz before and after, and change it only when he approves.
- The text and its picture show the same hold and the same pieces.
- Light and dark mode, and phone width.

**Realistic pictures: every guide gets them,** after its drawn pictures are final. `real3d_guide.py` uses the same `figures.py`, but Blender draws the cube; arrows, outlines and moves stay where they were.

- Copy `tools/beginner-3x3/real3d_guide.py` (or the 5x5's) to `tools/<guide>/`, and fit the look to photos of Boaz's own puzzle. Another shape needs its own Blender drawing.
- Start with one step as a sample.
- From then on run `real3d_guide.py` **instead of** `figures.py`: `figures.py` alone would put the flat pictures back.

## 5. The cheat sheets

For someone who only wants to remember the sequences: pictures in a grid, the moves, one short line per step.

- **Two for every guide:** colour (`cheat-sheet.html`) and black-and-white (`cheat-sheet-bw.html`), linked to each other. Boaz prints in black and white.
- **One page,** on A4 and Letter. More pages only where Boaz says so. Doesn't fit: cut the sources, then text, and only then make pictures smaller.
- **Black-and-white:** no colours at all. A piece that matters has its colour's letter; one that doesn't is light grey with no letter. One big "before" picture for each sequence, with arrows on it and the moves above. Swaps go round the outside; the arrows of a 3-cycle all bow outward.
- It is made from the colour sheet: `bw_sheet.py`, as in `guides/shengshou-five-axis-5x5/`.

## 6. The videos

Tools, scripts and texts: `tools/<guide>/video/`, on `main`. All the principles: [`PRINCIPLES.md`](tools/bandaged-5x5/video/PRINCIPLES.md). The commands: the READMEs of the [3x3](tools/beginner-3x3/video/README.md) and the [5x5](tools/bandaged-5x5/video/README.md). For a new cube, copy the 3x3 folder.

**The split:** part 1 is the story: every step's goal, then a quick solve. Then one slow video per step. Then all parts joined into one full video. Same steps, names and sequences as the guide, and one real solve through all of it.

**In the picture:**

- Grey and colour as in the guide, in the story and in the step videos.
- **Pink outline** = the pieces to look at now. (Finished videos change only when they are made again.)
- For each case: first the guide's picture and how to recognise it, then the turns.
- The cube never jumps. Whole-cube turns are slow, and said in words.

**The order of work:**

1. The script: a small text file Boaz can edit himself.
2. `make.py SCRIPT --check` checks every move; `stills.py` shows every scene in seconds.
3. The drawn video. Boaz approves the story here.
4. The realistic video: same script, voice and timing. Drawn here or on Boaz's Windows computer (`make_real_pc.py`), never on GitHub Actions. A short sample first.
5. The files of section 8.

## 7. English and Hebrew

| | English | Hebrew |
|---|---|---|
| Title, description, tags | yes | yes |
| Subtitles | `.srt` | `.ytt`, because YouTube puts a Hebrew `.srt` on the left |
| Voice | `af_heart`, a woman | being tried (`tools/bandaged-5x5/video/voice_he.py`); Boaz hasn't chosen a voice yet |

- One text for voice and subtitles: the voice reads the subtitles.
- The Hebrew description is the whole one: links, chapters, moves.
- Hebrew words: edge = צלע, slot = משבצת, case = מקרה, source = מקור, recipe = מתכון.
- `tools/srt_to_ytt.py` makes the `.ytt`; `tools/youtube_description_he.py` makes the Hebrew description. Check the subtitles on the normal YouTube page, not in the Studio preview.

## 8. The files that come with each video

All in Google Drive, in one main folder, a folder per puzzle. One version of each file.

| File | How many |
|---|---|
| The video, `.mp4` | one |
| English text, `.txt`: title, description with links and chapters, tags | one per video |
| Hebrew text, `.txt`: the same | one per video |
| English subtitles, `.srt` | one per video |
| Hebrew subtitles, `.ytt` | one per video |
| Thumbnail | one per video |

- Five parts = five text files. When they are joined into one video, their texts are joined into one file too.
- Tags: commas between them, no `#`, at most 500 characters for both languages together.
- The Drive connection takes files up to about 7 MB, so Boaz saves the videos there by hand.
- When a step changes, the full video changes too: join it again, and make its subtitles and chapter times again, in both languages.
- Nothing is uploaded, and no video goes on the website, before Boaz says so.

## 9. Checklist for a new cube

- [ ] Photos and the source of the method, from Boaz
- [ ] The story, agreed
- [ ] `model.py`, with every sequence in `CHECKS`
- [ ] Every step: goal, matters / doesn't matter, goal picture, cases, recipe
- [ ] Menu line and `img/icon.svg`, row in `README.md`, `sitemap.xml`, description and canonical link
- [ ] Shadow faces suggested where something is hidden
- [ ] Colour and black-and-white cheat sheets
- [ ] Realistic pictures
- [ ] Videos: story, steps, full, each with the files of section 8

Checks before every push:

```
cd guides/<puzzle> && python3 model.py
python3 tools/guide-check.py
python3 tools/guide-rules-check.py <puzzle>
export NODE_PATH=$(npm root -g)
node tools/contents-links.js
node tools/cheat-sheet-fit.js
```

Then ask: preview or push? After a push, look at the live page.
