# How to make a cube guide

Everything needed for one puzzle, from the first look to the videos: the story, the page, the pictures, the cheat sheets, the videos, the two languages, the files. It holds for every puzzle. What is true for one puzzle only is in that puzzle's `README.md`.

- **The rules are here, and only here.** [`CLAUDE.md`](CLAUDE.md), which every session loads by itself, holds only what must never be missed and points here. A new rule from Boaz goes in this file, with its date. If the two ever disagree, tell Boaz; don't pick one.
- What each guide still lacks: its GitHub issue, "NAME guide: what is still missing"; [`TODO.md`](TODO.md) links them all. Folders and the site: [`README.md`](README.md).
- Good examples: step pages, Five Axis 5x5 and bandaged 5x5; realistic pictures, bandaged 5x5 and beginner 3x3; videos, beginner 3x3.

## 1. How we work

1. **Ask where the method comes from.** Every source is credited by name with a link.
2. **Story first** (section 2). Boaz agrees to it before any step is written.
3. **One step at a time:** model, text, pictures, checks, then show it.
4. **Push, don't ask.** Check it, push to `main`, look at the live page, tell Boaz. So since 2026-12-25 for fixes, 2026-12-26 for documents ("Push we don't need to ask"), and since 2026-12-27 for everything new:
   **"All sessions can push after qa approval"** (Boaz, 2026-12-27, in the manager's chat). So an App, Guide or Video session pushes to `main` when its QA has approved exactly that commit, and doesn't wait for a word of Boaz in its own chat. `.claude/settings.json` allows it in this form: `git push origin HEAD:main` (or a commit in place of `HEAD`), as a command of its own; never forced.
   **New things are not shown first any more: publish, and Boaz reviews on the site** (Boaz, 2026-12-27: "in case of doubt just push , you know what just publish make sure all issues finished then lets me review app and dic"). So: the QA approves, the session pushes, the issue gets `live-check`, and the manager tells Boaz what is new and where to look. When all issues of an app or a guide are done, Boaz reviews it as a whole. Not covered: what costs money, what deletes something, closing an issue, a video for YouTube, `need-confirmation`.
5. **A question is not an order.** When Boaz asks or discusses, answer in short; change things when he says so.
6. **Order:** guide, cheat sheets, realistic pictures, videos. The cheat sheet waits until the guide is finished; the videos wait until the guide is final and on `main`.
7. **No session leaves a script behind** (Boaz, 2026-12-21). Every script written for the work (searches, tests, figure or screenshot helpers) goes in `tools/<guide>/`, shared ones in `tools/`, from the start. It imports the guide's `model.py`, never a copy, opens with a docstring (what it is for, how to run it), and is committed with the work that used it. The scratch folder is only for output. A Stop hook runs `tools/scratch-scripts-check.py` and stops the session until this is right. Videos never go in git.
8. Keep it simple: the fewest buttons, options and patterns to remember.
9. **An app that reads photos keeps its sets of photos** (Boaz, 2026-12-25): the made-up ones and those of each of his own cubes. After every change of the reader, all of them must still be read. The 3x3 app: `apps/beginner-3x3/README.md`, "The sets of photos". Its first real sets stay in his private Drive.
   - **Every set that he loads and that is read wrong goes into the repository** (Boaz, 2026-12-26: "every time I load a set that fails, add it to the test set"), in `apps/<app>/test/sets/NAME/`: six photos, about 1200 px wide, without EXIF (it holds the place), and a `truth.json`. The repository is public: nothing but the cube and the table may be in the photo; a person or a private paper: ask him first.
   - **In this order:** agree with him on the right cube; add the set, and see that the test fails; an issue; the app session makes the fix; **before it is published** the new set and all other sets must be read right; tell him if the fix helped and if the others are still recognized.

### Rules that moved (Boaz, 2026-12-28: each role reads only what it needs)

- Boaz's comments are GitHub issues: [`rules/issues.md`](rules/issues.md).
- The sessions of a cube, and two sessions that talk: [`rules/sessions.md`](rules/sessions.md).
- To save the weekly limit: [`rules/all-roles.md`](rules/all-roles.md).

### The public address (Boaz, 2026-12-28)

**Boaz's public address is written by hand in one place only: `EMAIL` in [`tools/contact.py`](tools/contact.py).** No other address of his goes on a page, a sheet, an app, a video or a description, and no document types it. To change it, or the words: edit that file, then `python3 tools/contact.py --write`, which rewrites every copy (the pages, the style of a printed page, the apps' menu, the README, the stored video descriptions). `python3 tools/contact.py` says what is wrong. The video tools read it from the file. An app whose menu changed gets a new version, and published YouTube descriptions are Boaz's to change.

The message asks for comments, fixes and suggestions for improvements. Where it is:

- **Every page and sub-page:** right after its first lines (`<p class="lead">`), and the contact line at the end. Hebrew text gets the Hebrew sentence.
- **Cheat sheets:** one short line at the end on the screen; on paper the address is in the bottom margin, beside "Page N of M", so it takes no room.
- **The lists** of guides and of apps: "Is your puzzle not here? Write to me". The list of apps also says that they are safe, in the words of the apps' first screen.
- **Each app's "About"** (`apps/shared/menu.js`).
- **Every video description**, English and Hebrew (what else is in it: section 8, "The description").
- **New videos:** the address small and pale in the bottom right corner (`contact.on_video`), under the subtitles. No finished video is drawn again for it.

### The logo (Boaz, 2026-12-29, #214)

One logo for everything, in `guides/assets/logo/` ([how it is made](tools/logo/README.md)): **the one Boaz chose, "C4": the B of photos of his cubes, with his shelf of cubes behind it** (`logo-*.png`). In apps, documents, videos and thumbnails it is a small, modest circle at the top left (Boaz: "צנוע place top left and make it circle"): `logo-round*.png`. **Never the B in plain colours or the letter alone** (Boaz, 2026-12-29: "this not my logo"), even where it is small. Sizes: app and guide page 28 px (`logo-round-96.png`, small and sharp), black-and-white sheet 30 px (`logo-round-gray-96.png`), video 88 of 1280 px (Boaz, 29 December: twice the first size; it must hide nothing), thumbnail 76 of 1280 px.

- **On a guide page** it is first in the top line, before "← All puzzles": `<div class="crumb"><img class="logo" src="../assets/logo/logo-round-96.png" width="28" height="28" alt=""><a href="../">...`. **On both cheat sheets** beside the title, because the top line isn't printed: `<div class="title"><img class="logo" src="../assets/logo/logo-round-96.png" width="30" height="30" alt=""><h1>...</h1></div>`, on the black-and-white one `logo-round-gray-96.png`. `style.css` does the rest (6 mm on paper). Look at it: `tools/logo/look.cjs`.
- **A tap on it shows it big** (Boaz, 2026-12-29: "in doc can it be tappable", then "Yes"): every page with the logo has `<script src="../assets/logo.js" defer></script>` after `zoom.js`, the black-and-white sheet too (in its generator). Test: `tools/cube-infra/logo_tap.cjs`, where a new guide gets its line.
- Profile picture (Boaz sets it): `google-profile-logo.png`.
- The name beside the logo is **"Boaz Cubes"** (Boaz, 29 December), not "Cube Solutions". The pictures `*-wide*.png` have it (Boaz saw them: "Yes").
- **New videos and thumbnails** get it by themselves (`tools/logo_on.py`: size and place for every guide; the 2x2, 3x3 and bandaged 5x5 use it, a new guide's `make.py` and `thumb.py` too). `tools/thumb_he.py` gives the Hebrew thumbnail the logo only if the English one has it.
- The browser tab keeps `guides/assets/favicon.svg`.
- A finished video is made again only after Boaz's yes.

## 2. The story

Before any step in detail, write the story of the whole solution, and put it on the page:

- the steps in order; for each: what it **starts from**, its **goal**, and whether a **parity case** can come up;
- why it is done this way ("the left and right edges are the store").

How to split it:

- One step = one goal the reader can see on the puzzle. A big step gets sub-steps (1a, 1b), each with its own goal.
- The first layer is built on top, as in the 3x3 beginner method, with the other layer as the store. Then the puzzle is turned over for the last layer. If a source builds it at the bottom, turn its sequences over (and mirror them), and check them on the model.
- If the reader works with the puzzle turned, give the sequences named for that hold.
- Related cases are one pattern, not a list: say what links them (the same sequence backwards, a mirror).
- **The order on the page is the order to try** (Boaz, 2026-12-24): put the easiest case first, so that the reader only goes from top to bottom and has no order to remember.
- **Test:** could a script that has only this page, and no model, solve the puzzle? Every condition must be something the reader can see on the puzzle. "Only when nothing else goes" is not.

## 3. The guide page

One folder per puzzle in `guides/`: `index.html`, `README.md`, `model.py`, `figures.py`, `img/`, `cheat-sheet.html`, `cheat-sheet-bw.html`. Copy the frame from `guides/star-square-1/index.html`.

From top to bottom:

1. Crumb line, with the "Cheat sheet" and "B&W cheat" buttons.
2. Title, and right under it the credit: every video, web page, book or person the guide is built on, by name (never "the PDF"), with a link. A Sources section at the end can add detail but doesn't replace it.
3. A few lines: what this puzzle is, and under them the line that asks for comments ("The public address", section 1). A photo with its background removed.
4. The contents box, with every section and sub-section. (The Bicube's has only the sections, steps and sub-steps, `data-short`: Boaz agreed to it on 1 January 2027. For another guide ask him.)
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

- **The name of a layer: its role first, then its colour** (Boaz, 2026-12-25 for the 3x3 app, 2026-12-26 for the bandaged guide: "Second layer and the color of the layer. That's the rule I said"): "the first layer, the white one", "the second layer", "the last layer, the yellow one". Not "top", "bottom" or "middle layer": they change when the cube is turned over. The full name in a heading, a goal and at the first mention in a step; then a short one is fine. `M`, `E` and `S` turn "the middle layer". On a big cube, the thin layer that a small letter turns (`u`, `r`) is "the layer next to the outer one, alone", never "the second layer".
- Short sentences, plain words, the answer first.
- Introduce a sequence where it is used. No "tools" section, no "do Algorithm 1".
- Wherever `y` is used, say there what it does: turn the whole cube like `U`, so the right face comes to the front.
- No text about the computer model, how something was checked, or Boaz. Status such as "not tried on the real puzzle" goes in the folder's `README.md`, and so does every assumption (piece shapes, turn angles). The credit links and the contact line stay. Only "About" in the menu of the apps names the makers: Boaz and Claude (Boaz, 2026-12-26, #161).
- No over-claiming. Use the notation the page defines.

**Nothing goes on a page before the model has checked it:** every sequence is in the `CHECKS` table of `model.py`, and `python3 model.py` passes.

**The frame, exactly:**

- Contents: `<nav class="toc-box" id="contents">` with `<h2 id="contents-title">Contents</h2>` and `<ol class="toc">`; sub-sections in a nested `<ol>`. Every `<h2>` and `<h3>` has an `id`. Update it with every section added, renamed or removed.
- Back link: `<p class="back"><a href="#contents">↑ Contents</a></p>` at the end of every section and sub-section, and more inside long ones. `tools/contents-links.js` measures the 2 screens. Put an extra one at a natural break: before a heading, before "How:" or a sequence, or between rows of a picture grid (close the `<div class="grid2">`, open a new one, two pictures per row). Never between a picture and its player, nor within a third of a screen of another link. Only one item that is itself taller than 2 screens may leave a bigger gap.
- Contact line, last in `<main>`, on the menu too: `<footer class="contact">Questions or corrections: <a href="mailto:EMAIL">EMAIL</a></footer>` (`python3 tools/contact.py --write` puts it there, with the address)
- Plain HTML with `guides/assets/style.css`: no build step, no scripts from other sites. Our own are fine (`assets/player.js`, `assets/zoom.js`, and `anim.js`, which `figures.py` writes; never edit it by hand). The page must make sense without them: every animation has a still picture beside it, and players don't print. Print styles and "Page N of M" come from `style.css`.
- In `<head>`: `<meta name="description">` and an absolute `<link rel="canonical">`. Every page, sub-pages and sheets too, is in `sitemap.xml`; change it when a page is renamed or removed. Never delete `googlec6abcc18119706a3.html` (Google's ownership check).

## 4. The pictures

**Drawn from the model** by `figures.py`, never by hand. When a picture changes, raise the `?v=` on its links.

- **View:** always from the front and right, a little above. "front" is written under the front face. Never a mirrored view.
- **Grey = the piece doesn't matter. Colour = it matters:** it is already solved, or it is being worked on now. Example: for the cross on top, the corners are grey. Only the last goal looks solved.
- **Show it, don't describe it:** a picture of what a sequence does, never a table or arrows in words.
- **Every step and sub-step with a goal has its own goal picture,** and it shows what matters and what doesn't.
- **Before → after:** starts from the problem, ends in order, the moves in the picture next to the arrow. The text may repeat them, but never only the text.
- **Make it stand out:** a thick outline on the pieces that moved (not on those that only rode along with a layer), orange for the one piece or pair to follow.
- **Arrows are a must where the movement is hard to see** (a piece crossing the puzzle, a cycle of look-alike pieces): from each piece to where it goes, on the before picture. Draw a cycle where it shows best, e.g. the top from above with its side rows folded out.
- **Arrows and a highlight on the same cube have different colours** (Boaz, 2026-12-28), in every guide.
- **Bring the moving piece to the front** first (`Dw`, `D2`), and use moves on faces the reader sees.
- **Draw the puzzle as the reader holds it.** To look at the bottom, the reader tips the top away: left stays left, and on a prism the bottom's front corner points up. Say how to turn it. A hidden face drawn beside the puzzle has its front edge marked "front edge".
- **One point of view for all figures of a page** (Boaz, 2026-12-29, Polaris draft: "front is not same pov in all figures"): the front looks at the reader. On the Polaris that needs an eye that isn't high up, else "the front is looking down". **Polaris: view D for the guide, the app and the videos** (Boaz, 2026-12-30, after 16 clips of the four corners turning in four views: "From now I want D for all app guide and video , but remember the other options when asked Polaris other view options"). D: front in front, top on top, the eye 25° round to the left and 22° up (real3d's yaw -25, pitch 22), so the front, the left and the top are seen and the hidden faces are right, back and bottom. The other options, to show when he says "Polaris other view options": A = as the 3x3 guide (yaw 45, pitch 35.26), B = 28 / 24 (his choice of 2026-12-29, "Always B"), C = 8 / 18, straight at the front; `tools/polaris-cube/look_trial.py OUT views` and `OUT turn-views` draw them, `tools/polaris-cube/video/turn_cycle.py` makes the clip of a corner's full cycle in any view. Only a close look at one corner or one face may differ.
- **Hidden faces: always draw shadow faces** (the hidden face floats beside the puzzle, seen through it, as in the bandaged 5x5) **where they matter for the move or sequence of the picture** (Boaz, 2026-12-26: "Don't ask. Always show the shadow faces if they are relevant to the current movement"). No second version, no question. Where nothing that matters is hidden, leave them out. **As in the 3x3 guide: each hidden face slides straight out of its own side, in the 3x3's view left to the left, back to the upper right, bottom straight down (in Polaris view D right to the right, back to the upper left), as large as the cube's own faces, flat (2D, plain colours) also beside a realistic cube, with its name** (Boaz, 2026-12-29, on the Polaris draft: "shadows are too small and back is missing, see shadow in 3x3 guide"). **The Polaris stands otherwise since 2026-12-30** (Boaz's choice "C", app and guide): the three faces nearer to the cube, only the back one smaller (0.8), "front" at the lower right of the cube, so the cube comes out larger. The numbers: `PLACE` in `guides/polaris-cube/figures.py`.
- The text and its picture show the same hold and the same pieces.
- **The list of moves shows every move before and after** (Boaz, 2026-12-30, Polaris: "reader need to know before and after , a lot of images but that what is required"). Whole-cube moves (y, y2) are in it too when a step uses them, and only those ("Only needed moves").
- **An example that starts from a given state says so, and shows it:** the start, then one picture after each move, with the arrow of the next one. After one move is before the next, so no pairs there: "we are now in the figure above" (Boaz, 2026-12-30). A special case gets the same, not only text: "I want to see examples, not just text. It's a beginner."
- **First say what the moves will do, then show them** (Boaz, 2026-12-30: "say what the move will do. ... This star will come to here. ... With arrows with highlighted pieces in two different colors"): one picture with an arrow, the piece outlined in pink and its place in cyan, as in the apps; then the moves, the piece outlined all the way.
- **Every special case has an example in pictures, not only text** (Boaz, 2026-12-30: "It's a beginner guys"), and a program finds the cases: it solves many mixed puzzles by the page's own rules and fails when a case has no place on the page. Pattern: `tools/polaris-cube/all_cases.py`.
- **On a phone never two pictures side by side** (Boaz, 2026-12-30: "too small in iPhone"): one below the other, and a `-wide` file beside each other for a computer. Hidden faces that show nothing of the picture's subject make the cube small: leave them out.
- **Drawn from the model everywhere, not photos** (Boaz, 2026-12-27: if the model can draw the pictures, "let's use it everywhere"), in the real look when there are photos of the puzzle to take it from. The one photo of a page is the real puzzle at the top.
- **Sharp on a phone** (27 December 2026: Boaz found Figure 6 of the Polaris guide blurred; the drawing was good, its file only 389 points wide): a pixel file (webp, png) has 3 points for each one of its width on a phone, 2 on a computer. Photos that are soft themselves are drawn from the model instead. And not taller than the screen of a computer.
- **A number under each picture,** "Figure 12", at the start of its caption, made by the page itself (a CSS counter), so that Boaz can name a picture (Boaz, 2026-12-27). Now only in the Polaris guide (#194); the other guides later, when Boaz says so (#195). A new guide has it from the start.
- Light and dark mode, and phone width. Dark colours go in `@media screen and (prefers-color-scheme: dark)` in `figures.py`, never without `screen`, so that printed pictures stay dark on white.
- **`?v=`:** e.g. `img/goal4.svg?v=1218c`. Phones keep the old picture for 10 minutes otherwise.

**Photos** have their background removed: `rembg` (`pip install rembg onnxruntime`, model `isnet-general-use`), PNG in `img/`, at most 800 px on the long side, "background removed" in the caption. Look at the result. If a box stays or a part of the puzzle is gone, don't patch it by hand: ask Boaz for a photo on a plain background with nothing else in the frame.

**Realistic pictures: every guide gets them,** after its drawn pictures are final. **The guide session makes them** (App and Video take its drawing of the cube). `real3d_guide.py` uses the same `figures.py`, but Blender draws the cube; arrows, outlines and moves stay where they were.

- **No photos of Boaz's own puzzle, no realistic pictures** (Boaz, 2026-12-27, about the 2x2: "I didn't upload my images so how one create realistic"). First ask Boaz for photos of that puzzle, solved and scrambled, on a plain table. Never take the look of another cube. The manager checks that the photos are there before the word "start"; then one sample beside the photo, for Boaz.
- Copy `tools/beginner-3x3/real3d_guide.py` (or the 5x5's) to `tools/<guide>/`, and fit the look to photos of Boaz's own puzzle. Another shape needs its own Blender drawing.
- Start with one step as a sample.
- From then on run `real3d_guide.py` **instead of** `figures.py`: `figures.py` alone would put the flat pictures back.

## 5. The cheat sheets

For someone who only wants to remember the sequences: pictures in a grid, the moves, one short line per step.

- **Two for every guide:** colour (`cheat-sheet.html`) and black-and-white (`cheat-sheet-bw.html`), linked to each other. Boaz prints in black and white.
- **One page,** on A4 and Letter with 15 mm margins (`tools/cheat-sheet-fit.js` measures it), and from an iPhone, which prints everything 1.2 times bigger (Boaz printed the bandaged 5x5 sheet from his, 2026-12-25). Too long only there: `<body class="cheat phone-fit">` prints it from a phone at the computer's size. No `break-before: page`: an iPhone can lose the page after it. Black areas are borders or pictures, never a CSS background: phones don't print those. Doesn't fit: cut the sources, then text, and only then make pictures smaller. A sheet that fits may keep its sources.
- **More pages only where Boaz said so,** with `<meta name="print-pages" content="2">`: both sheets of the Five Axis 5x5 and of the Five Axis 3x3 (2), the bandaged 5x5 (4, first version; its black-and-white sheet 2, for the mirror pictures, 2026-12-25).
- **`M`, `E`, `S`:** say what the letter is at every picture whose moves use it: "`E` = middle row, like `D`" (Boaz, 2026-12-26).
- One picture with arrows and the moves may replace before → after to save space. The guide keeps before → after.
- `body class="cheat"`, `../assets/zoom.js` (a tap shows a picture full screen), and the Print button in its crumb line: `<button type="button" class="print-btn" onclick="window.print()">Print</button>`. The guide itself has no Print button.
- **The guide links it in three places:** the crumb line (`<a class="print-btn" href="cheat-sheet.html">Cheat sheet</a>`, with "B&W cheat" before it in the HTML, so it shows to its right), `<h2 id="cheat-sheet">` right after the contents box, and the first line of the contents.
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
4. The realistic video: same script, voice and timing. Drawn here or on Boaz's Windows computer (`make_real_pc.py`; the session there starts with the skill `video-server`), never on GitHub Actions. A short sample first.
5. The Hebrew voice, one sound file per video (section 7). A video isn't finished without it (Boaz, 2026-12-24).
6. The files of section 8.

## 7. English and Hebrew

| | English | Hebrew |
|---|---|---|
| Title, description, tags | yes | yes |
| Thumbnail | `thumb.py` | `tools/thumb_he.py`, from the English one: Hebrew words, the cube before the step on the right, the arrow to the left |
| Subtitles | `.srt` | `.ytt`, because YouTube puts a Hebrew `.srt` on the left |
| Voice, new videos (Boaz, 2026-12-24) | Umbriel, a man (Google): `voice Umbriel` in the script | Umbriel too: a sound file of its own, `.m4a`, for YouTube's Hebrew audio track |
| Voice, videos finished before that; they stay as they are for now | `af_heart`, a woman | Kore, a woman |

- One text for voice and subtitles: the voice reads the subtitles.
- **Every video needs both voices** (Boaz, 2026-12-24). **All voices can be made in the cloud session** (Boaz, 2026-12-26), for videos and apps: the environment "cubes-solutions" has the Google key as a network secret. Don't wait for Boaz's computer; it can make them too:
  - English: `voice.py`, through `make.py`. Works on his computer too; how: `tools/local-machine-remote-control/STATE.md`.
  - Hebrew: `tools/bandaged-5x5/video/voice_he.py VIDEO.mp4 HEBREW.srt OUT.m4a --voice Umbriel`, for every cube. The Google key it needs is on Boaz's computer since 2026-12-24 (how to run it there: `tools/local-machine-remote-control/STATE.md`), and in the cloud. The key is never in git, in Drive or in a chat.
- New words or new timing in a video: make its Hebrew voice again too, also the full video's.
- The Hebrew description is the whole one: links, chapters, moves.
- **Every video has the logo, and every description (English and Hebrew) has boaznahumcubes@gmail.com and links to all guides and all apps** (Boaz, 2027-01-01; #216, #264). New videos only; published ones stay as they are (Boaz, the same day).
- The Hebrew thumbnail goes in YouTube Studio, on the video's Languages page, beside the Hebrew audio: add the audio first. (From guides on the web, not tried yet; not every channel has it.)
- **Vowel points (ניקוד) for the Hebrew voice: only a few** (Boaz, 2026-12-25, after a sample of three: all points "sound awful", a few "is the best"). Only on a word that can be read in two ways: פונֶה, עולָה, שלָהּ, אותָהּ, עֲשו. The list of the 3x3 app: `ONLY` in `apps/beginner-3x3/src/he.js`.
- Hebrew words: slot = משבצת, case = מקרה, source = מקור, recipe = מתכון.
- `tools/srt_to_ytt.py` makes the `.ytt`; `tools/youtube_description_he.py` makes the Hebrew description. Check the subtitles on the normal YouTube page, not in the Studio preview.

## 8. The files that come with each video

**Whatever must not be lost is in git or in Google Drive, never only on a computer** (Boaz, 2026-12-24). Text, scripts and tools: git. Videos and other big files: Drive.

On Boaz's computer everything for the cubes is in one folder, `D:\dev\code\python\cube-solutions` (Boaz, 2026-12-24): the repository, its worktrees, and `not-worktrees/` for all that isn't git, sorted by cube too (`video-output/<guide>/`). Nothing is put elsewhere on the disk. What takes long to make again also gets a backup in Drive, in `Needed by the tools, keep`; many small files as one zip.

Drive is sorted by cube, and Boaz must see at once what to upload (Boaz, 2026-12-24). The main folder is `Puzzles/Cubic-Solvig/My-Videos-ai`:

```
<cube>/For YouTube/<video>/          one folder per video, e.g. "1 The story": only the final files of the table below
<cube>/Temp, not for YouTube/        everything else: old versions, photos, trials
    Needed by the tools, keep/       what a new video is made from (the 5x5's drawn videos with the voice); don't delete
```

- A file's name starts with its video's: `1 The story.mp4`, `1 The story, English title, description, tags.txt`, `..., English subtitles.srt`, `..., Hebrew title, description, tags.txt`, `..., Hebrew subtitles.ytt`, `..., Hebrew voice.m4a`, `..., thumbnail.png`, `..., Hebrew thumbnail.png`.
- One version of each file. A new one replaces the old one; no "(new)" or "(1)" in a name. Not final yet: it goes in Temp.
- **Boaz approves a film: its files leave Temp the same day,** into `<cube>/For YouTube/<video>/`, moved, not copied, before Boaz is told that it is ready to publish (Boaz, 2026-12-28). A folder "..., for YouTube when Boaz says so" inside Temp is not the place. The Drive connection can't move these files: the session on Boaz's computer does. The QA checks where they are.
- `python tools/drive_videos.py` (on Boaz's computer) says what is missing; with `restore` it brings the videos back to a new folder. Run it after every change in Drive. A new cube is added to its list.

| File | How many |
|---|---|
| The video, `.mp4` | one |
| `..., English title, description, tags.txt`: title, description with links and chapters, tags. The name says what is in it, so that Boaz finds it (Boaz, 2026-12-24) | one per video |
| `..., Hebrew title, description, tags.txt`: the same in Hebrew | one per video |
| English subtitles, `.srt` | one per video |
| Hebrew subtitles, `.ytt` | one per video |
| Thumbnail, English | one per video |
| Thumbnail, Hebrew (Boaz, 2026-12-24) | one per video |
| Hebrew voice, `.m4a` | one per video |

**The description** (Boaz, 2026-12-28: every one has the line to all guides and applications). Written by the cube's `youtube.py`, never by hand; the same in English and Hebrew, in this order:

1. One or two sentences: what this video shows.
2. The links of this cube: the written guide, the cheat sheet, the app if there is one, and for a step video its place in the guide.
3. **"All guides and applications: "** and the address of the list of guides. In every description, of every cube. Typed in one place: `ALL` and `ALL_HE` in `tools/contact.py`.
4. The line that asks for comments, with the public address: `LINE` and `LINE_HE` there. `contact.DESCRIPTION` holds 3 and 4 together.
5. The chapters: the first at 0:00, at least three, each 10 seconds or longer.
6. The other videos of the series, then the hashtags.

At most 5000 characters, the title 100, and no `<` or `>`.

- Five parts = five text files in each language, and one more for the full video, with the parts as its chapters.
- Tags: commas between them, no `#`, at most 500 characters for both languages together.
- The Drive connection takes files up to about 7 MB, so the videos are copied there on Boaz's Windows computer (by Boaz, or by the session that works there: `tools/local-machine-remote-control/STATE.md`).
- When a step changes, the full video changes too: join it again, and make its subtitles and chapter times again, in both languages.
- Nothing is uploaded, and no video goes on the website, before Boaz says so.

## 9. Checklist for a new cube

Its sessions: [The sessions of a cube](#the-sessions-of-a-cube-boaz-2026-12-26).

- [ ] Photos and the source of the method, from Boaz
- [ ] The story, agreed
- [ ] `model.py`, with every sequence in `CHECKS`
- [ ] Every step: goal, matters / doesn't matter, goal picture, cases, recipe
- [ ] Menu line and `img/icon.svg`, row in `README.md`, `sitemap.xml`, description and canonical link
- [ ] Shadow faces wherever a hidden face matters for the move or sequence
- [ ] Colour and black-and-white cheat sheets
- [ ] Photos of Boaz's own puzzle are there (before any realistic picture)
- [ ] Realistic pictures
- [ ] Videos: story, steps, full, each with the files of section 8, the Hebrew voice too

Checks before every push:

```
cd guides/<puzzle> && python3 model.py
python3 tools/guide-check.py
python3 tools/guide-rules-check.py <puzzle>
python3 tools/contact.py                         # the public address and its message, everywhere
export NODE_PATH=$(npm root -g)
node tools/contents-links.js
node tools/cheat-sheet-fit.js
node apps/bandaged-5x5-step2/test/page.mjs      # after a change of the bandaged 5x5's or the beginner 3x3's page: its app reads both
python3 tools/app-version-check.py              # an app that changed has a higher version number (git fetch origin main first)
node tools/app-versions-test.cjs                # after a change of a list of apps or of the box "open the app": it shows the app's version
```

Then ask: preview or push? (Not for a fix: push it.) For an app say its version in the question, "Push 3x3 app 1.4?", and give each push a new one (Boaz, 2026-12-26; `apps/HOW-TO-MAKE-AN-APP.md`, section 8). After a push, look at the live page.
