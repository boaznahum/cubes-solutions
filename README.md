# cubes-solutions

Solutions for my twisty puzzles, published as a website:
**https://boaznahum.github.io/cubes-solutions/guides/**

Comments, fixes or ideas to make this better? Write to me: boaznahumcubes@gmail.com

Everything for the website lives in `guides/`, so other things can sit next to it later. Each puzzle gets its own folder there with a page of step-by-step instructions, pictures, and a small computer model. The model checks every move sequence on the page, so nothing is published untested.

## Puzzles

| Puzzle | Folder | Page |
| --- | --- | --- |
| 2x2 Cube: Beginner's Method | [`guides/2x2/`](guides/2x2/) | [page](https://boaznahum.github.io/cubes-solutions/guides/2x2/) |
| 2x2x3 Tower Cube: Beginner's Method | [`guides/2x2x3/`](guides/2x2x3/) | [page](https://boaznahum.github.io/cubes-solutions/guides/2x2x3/) |
| 3x3 Cube: Beginner's Method (Layer by Layer) | [`guides/beginner-3x3/`](guides/beginner-3x3/) | [page](https://boaznahum.github.io/cubes-solutions/guides/beginner-3x3/) |
| 3x3 Octahedron | [`guides/3x3-octahedron/`](guides/3x3-octahedron/) | [page](https://boaznahum.github.io/cubes-solutions/guides/3x3-octahedron/) |
| 4x4 Cube: Beginner's Method (Reduction) | [`guides/4x4/`](guides/4x4/) | [page](https://boaznahum.github.io/cubes-solutions/guides/4x4/) |
| Bandaged 5x5 | [`guides/bandaged-5x5/`](guides/bandaged-5x5/) | [page](https://boaznahum.github.io/cubes-solutions/guides/bandaged-5x5/) |
| Big cubes: commutators and edge pairing | [`guides/big-cubes/`](guides/big-cubes/) | [page](https://boaznahum.github.io/cubes-solutions/guides/big-cubes/) |
| Bicube (Meffert's Bandaged Cube) | [`guides/bandaged-3x3-tiles/`](guides/bandaged-3x3-tiles/) | [page](https://boaznahum.github.io/cubes-solutions/guides/bandaged-3x3-tiles/) |
| Meffert's Pocket Cube | [`guides/mefferts-pocket-cube/`](guides/mefferts-pocket-cube/) | [page](https://boaznahum.github.io/cubes-solutions/guides/mefferts-pocket-cube/) |
| Polaris Cube | [`guides/polaris-cube/`](guides/polaris-cube/) | [page](https://boaznahum.github.io/cubes-solutions/guides/polaris-cube/) (in progress) |
| Redi Barrel: Beginner's Method | [`guides/redi-barrel/`](guides/redi-barrel/) | [page](https://boaznahum.github.io/cubes-solutions/guides/redi-barrel/) |
| ShengShou Five Axis 3x3 (3-Layer Pentahedron) | [`guides/shengshou-3-layer-pentahedron/`](guides/shengshou-3-layer-pentahedron/) | [page](https://boaznahum.github.io/cubes-solutions/guides/shengshou-3-layer-pentahedron/) |
| ShengShou Five Axis 5x5 (5-Layer Pentahedron) | [`guides/shengshou-five-axis-5x5/`](guides/shengshou-five-axis-5x5/) | [page](https://boaznahum.github.io/cubes-solutions/guides/shengshou-five-axis-5x5/) (in progress) |
| Skewb | [`guides/skewb/`](guides/skewb/) | [page](https://boaznahum.github.io/cubes-solutions/guides/skewb/) |
| Star Square-1 | [`guides/star-square-1/`](guides/star-square-1/) | [solution](https://boaznahum.github.io/cubes-solutions/guides/star-square-1/) |
| Void Cube | [`guides/void-cube/`](guides/void-cube/) | [page](https://boaznahum.github.io/cubes-solutions/guides/void-cube/) |
| Void Cube Pyraminx / Ivy Mastermorphix (same puzzle) | [`guides/void-cube-pyraminx/`](guides/void-cube-pyraminx/) | [page](https://boaznahum.github.io/cubes-solutions/guides/void-cube-pyraminx/) |

## Techniques

Pages that work for many puzzles. Same folder layout as a puzzle, listed under "Techniques" on the main page.

| Technique | Folder | Page |
| --- | --- | --- |
| Centre Orientation | [`guides/centre-orientation/`](guides/centre-orientation/) | [page](https://boaznahum.github.io/cubes-solutions/guides/centre-orientation/) |

## Layout

```
guides/                     the puzzle guides website
  index.html                main page: a menu, one icon + name per puzzle, linking to its page
  assets/style.css          shared look for every page (light and dark)
  assets/favicon.svg        browser-tab icon for the main page
  assets/zoom.js            tap a picture to see it full screen (added to every guide page)
  <puzzle>/                 one folder per puzzle, e.g. star-square-1/
    index.html              the solution page (linked from the main page)
    README.md               notes for that puzzle: build, assumptions, open items
    model.py                computer model + asserts for every sequence on the page
    figures.py              draws the pictures into img/
    img/                    icon.svg (64x64, for the menu), photo.png (background removed), and the generated *.svg pictures
apps/                       web pages that do something with a guide
  PROMPT-beginner-3x3-app.md  how the 3x3 app began (history; a new app: the skill cube)
  PROMPT-beginner-3x3-simple-rules.md  for the same session: the simple rules (2026-12-25)
  2x2/                      reads a 2x2 from six photos and guides to the solved cube (see its README)
  2x2x3/                    reads a 2x2x3 from six photos and guides to the solved cube (see its README)
  beginner-3x3/             reads a 3x3 from six photos and guides to the solved cube (see its README)
  bandaged-5x5-step2/       reads a bandaged 5x5 from six photos and guides through all steps, from a full scramble (see its README)
  skewb/                    reads a Skewb from six photos and guides to the solved one (see its README)
how-to-create-a-cube/       everything needed for a new cube, and to check an old one (the skill cube)
  GENERAL.md                read first: the general instructions
  CAPABILITIES.md           the one list of what a cube must have: guide, app, videos
  HOW-TO-MAKE-A-GUIDE.md, HOW-TO-MAKE-AN-APP.md, HOW-TO-MAKE-A-VIDEO.md
  NEW-CUBE.md, NEW-APP.md, QA-PROMPT.md, CHECK-A-CUBE.md, DISCUSS-A-CUBE.md, SYNC-CAPABILITIES.md    what the skill does, step by step
tools/                      working scripts that are not part of the website
  polaris-cube/             searches and drawings for the Polaris Cube (see its README)
  bandaged-5x5/photos/      Boaz's photos of his bandaged 5x5 (resized, no EXIF)
  bandaged-5x5/video/       makes the bandaged 5x5 videos
  beginner-3x3/video/       makes the 3x3 videos (see its README)
  beginner-3x3/bw_sheet.py  makes the 3x3's black-and-white cheat sheet
  beginner-3x3/app_test/    tests that the 3x3 app solves by the simple rules: commit.sh COMMIT (rules.py is the referee)
  app-page-check.py         is the common page for all apps complete and true?
  app-webgl-lost.cjs        is the cube still drawn after a phone took the WebGL picture away? Both apps
  talk.sh                   two sessions talk through git (how-to-create-a-cube/HOW-TO-MAKE-A-GUIDE.md, section 1)
                            the videos themselves are in Google Drive, not in git
```
Plain HTML and CSS, no build step. GitHub Pages serves the `main` branch root (the `.nojekyll` file turns off Jekyll).

## Adding a new puzzle

1. Make a folder in `guides/` named after the puzzle in lower case with dashes, e.g. `skewb/` or `mirror-cube/`.
2. Add `<puzzle>/img/icon.svg`: a small, simple 64×64 drawing of the puzzle for the menu. Optional: `img/photo.png`, a photo of the puzzle with the background removed (see `how-to-create-a-cube/HOW-TO-MAKE-A-GUIDE.md`), at most 800 px on the long side.
3. Write `<puzzle>/model.py`: a model of the puzzle's pieces and moves, plus a `CHECKS` table of each sequence the page uses and what it must do. Running `python3 model.py` must pass.
4. Write `<puzzle>/figures.py` to draw the pictures as SVG into `img/`, then run it. Copy `guides/star-square-1/figures.py` as a starting point.
5. Write `<puzzle>/index.html`, starting from `guides/star-square-1/index.html`. Link back to `../`. Keep the `<link rel="icon" href="img/icon.svg">` line so the browser tab shows the puzzle's icon. Right under the title, credit every reference the guide is built on (video, web page, book, person) with a link, in a `<p class="credit">`. A Sources or Credits section at the end can add detail. Copy the Cheat sheet button, the Contents box (`id="contents"`) and the `↑ Contents` link at the end of each section from the Star Square-1 page; every guide page has them.
6. Write `<puzzle>/README.md` with the puzzle's build, the assumptions behind the model, and any open questions.
7. Add an `<li>` for it to the menu in `guides/index.html` (icon, name, one-line note, sorted by name) and a row to the table above. Add the page's address to `sitemap.xml` in the repository root, and give the page a `<meta name="description">` and a `<link rel="canonical">` in its `<head>` (copy them from another puzzle page).
8. Commit, push to `main`, and check the live page.

## Starting a new Claude session here

Open a session on this repository and say which puzzle you're working on. `CLAUDE.md` sends the session to the rules in `how-to-create-a-cube/HOW-TO-MAKE-A-GUIDE.md`. Useful openers:

- "New puzzle: here's a photo of my X. Add it to the site."
- "Star Square-1: my puzzle does Y, update the page."

To check that everything still holds:

```
cd guides/star-square-1 && python3 model.py && python3 figures.py
cd guides/3x3-octahedron && python3 model.py && python3 figures.py
cd guides/centre-orientation && python3 model.py && python3 figures.py
cd guides/polaris-cube && python3 model.py && python3 figures.py     # flat drawings and photos; the others: tools/polaris-cube/real3d_guide.py
cd guides/void-cube && python3 model.py && python3 figures.py
cd guides/beginner-3x3 && python3 model.py && python3 ../../tools/beginner-3x3/real3d_guide.py   # not figures.py: it puts the flat cubes back
cd guides/2x2 && python3 model.py && python3 ../../tools/2x2/real3d_guide.py   # not figures.py: it puts the drawn cubes back
cd guides/2x2x3 && python3 model.py && python3 figures.py && python3 ../../tools/2x2x3/bw_sheet.py
cd guides/void-cube-pyraminx && python3 model.py && python3 figures.py
cd guides/skewb && python3 model.py && python3 figures.py
cd guides/shengshou-five-axis-5x5 && python3 model.py && python3 figures.py
cd guides/shengshou-3-layer-pentahedron && python3 model.py && python3 figures.py
cd guides/mefferts-pocket-cube && python3 model.py && python3 figures.py   # model.py takes about 2 minutes
```

## Work in progress

- **How to make a guide, from the story to the videos:** [`how-to-create-a-cube/HOW-TO-MAKE-A-GUIDE.md`](how-to-create-a-cube/HOW-TO-MAKE-A-GUIDE.md).
- **To-do list per guide:** [`TODO.md`](TODO.md): one GitHub issue for each guide says where it doesn't follow the general rules yet.
- **Cheat sheets:** done for every guide (rule in `how-to-create-a-cube/HOW-TO-MAKE-A-GUIDE.md`, Boaz 2026-12-18: every guide has a one-page printable `cheat-sheet.html`, linked from its crumb line, a section after the contents box and the first contents line). When a guide gets a new step or sequence, add it to the sheet too. The Polaris Cube sheet covers only the steps written so far. The Five Axis 5x5 sheet covers steps 1 to 4, and has a black-and-white twin, `cheat-sheet-bw.html` (letters for colours, for black-and-white printers; Boaz 2026-12-19); so does the Five Axis 3x3 sheet. Check that every sheet (every `cheat-sheet*.html`) prints on one page with `NODE_PATH=$(npm root -g) node tools/cheat-sheet-fit.js` (A4 and Letter, 15 mm margins). On 2026-12-19 eight sheets lost their sources box to pass it (Boaz: only where a sheet doesn't fit).
- **Arrows on four more cheat sheets: waiting for Boaz's review (2026-12-20; the 3x3 Octahedron one is on `main` since 2026-12-23).** Done on branch `claude/wizardly-heisenberg-rv6qki` only, not on `main`, as on the Five Axis sheets: arrows from each piece to where it goes, where the movement is hard to see. Models, `tools/guide-check.py` and the fit check pass. Per guide:
  - Beginner 3x3: done on `main` since 2026-12-28, in its own way (#110); take nothing from the branch.
  - Skewb: the step 1 corners and the centre swaps of steps 3 and 4.
  - Star Square-1: step 2 (green and blue changing layers) and the swaps and 3-cycles of steps 3 and 4. Open: the guide's own step 3 pictures still have no arrows; the sheet fits Letter with little room to spare.
  - Void Cube: the parity case (two corners swapped) and the middle-layer re-solve.
  - Void Cube Pyraminx: each step 1 case and both step 2 sequences.
  To publish: show Boaz one guide at a time, then copy only that guide's folder from the branch onto `main` (the branch also holds work already on `main`). The 5x5 rules from its review (one big before picture with the moves above it on a sheet, swaps between faces round the outside, every 3-cycle arrow bowed outward, a swap as one two-headed arrow) may apply here too.
- **Polaris Cube:** all three steps are on the page, with realistic pictures and both cheat sheets. The full state is in [`guides/polaris-cube/README.md`](guides/polaris-cube/README.md), section "Since 30 December 2026". Read it before continuing.

## Sources

Each puzzle page credits its references in its opening, right under the title (Boaz's rule, 2026-12-04). The Star Square-1 page has no outside source: Boaz said (2026-12-04) "I don't know where it comes from, I think Claude found the algorithm", and the Claude Doc it started from names none. Its opening says so.

- The Star Square-1 page started as a Claude Doc: https://claude.ai/artifact/HNtGP32FrAnxrRhCPxPfif. The page in this repository is now the main copy.

## Google search

Set up on 2026-12-04, at Boaz's request ("how to add the main page to Google search"):

- `sitemap.xml` in the repository root lists the main page and every puzzle page. Each page has a `<meta name="description">` and an absolute `<link rel="canonical">`.
- A `robots.txt` here would do nothing: Google only reads it at the top of the domain (`boaznahum.github.io/robots.txt`), which is another repository. None exists, so nothing is blocked.
- The site starts at `guides/`. The root address `https://boaznahum.github.io/cubes-solutions/` has no page: its redirect to `guides/` was removed on 2026-12-25 (Boaz). Always give out the `guides/` address.
- The rest is done by Boaz in Google Search Console (https://search.google.com/search-console): add the property `https://boaznahum.github.io/cubes-solutions/` (type "URL prefix"), verify it with the HTML file Google gives (put the file in the repository root and push), submit `sitemap.xml` under Sitemaps, then use URL inspection on `https://boaznahum.github.io/cubes-solutions/guides/` and press "Request indexing". Status: the verification file `googlec6abcc18119706a3.html` is in the repository root since 2026-12-04. **Never delete it**: Google re-checks it to keep the property verified. On 2026-12-04 Boaz verified the property, submitted `sitemap.xml` and requested indexing of the main page (Google: "Page can be indexed", "Indexing requested"). Nothing more to do but wait; progress shows in Search Console under Sitemaps and Pages.
