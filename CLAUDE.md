# Cube Solutions

Boaz's website of twisty-puzzle solutions (GitHub Pages from `main`): https://boaznahum.github.io/cubes-solutions/guides/

Read `README.md` first (purpose, layout, how to add a puzzle). Then read the README of the puzzle folder you're working on.

## Rules

- The website lives in `guides/`; the root `index.html` only redirects there. Keep other future content (docs, tools) in its own top-level folder.
- One folder per puzzle in `guides/`: `index.html`, `README.md`, `model.py`, `figures.py`, `img/` (with `icon.svg`). The main `guides/index.html` is a menu with one icon + name entry per puzzle (`img/icon.svg`); the root `README.md` has one table row per puzzle.
- Never publish a move sequence that the model hasn't checked. Every sequence on a page goes in that folder's `model.py` `CHECKS` table, and `python3 model.py` must pass before you push.
- Pictures are generated: change `figures.py` and re-run it rather than editing SVGs by hand. When a picture changes, bump the `?v=` on the page's picture links (e.g. `img/goal4.svg?v=1218c`): phones keep old pictures for 10 minutes otherwise.
- Photos of a puzzle on a page have the background removed (Boaz, 2026-12-16): cut out with `rembg` (`pip install rembg onnxruntime`, model `isnet-general-use`), save as PNG in `img/`, at most 800 px on the long side, and say "background removed" in the caption. Look at the result: if the cut-out keeps other things (a box, a barcode) or loses part of the puzzle, don't patch it by hand; ask Boaz for a photo on a plain background with nothing else in the frame.
- If the model rests on an assumption about the puzzle (piece shapes, turn angles, which half the slice turns), say so on the page and in the folder README.
- Credit every reference in the opening of the page: each video, web page, book or person a guide is built on is named with a link right under the title, in a `<p class="credit">`. A Sources or Credits section at the end can add detail, but it does not replace the opening credit. Ask Boaz where a method came from if you don't know.
- Every new page (a puzzle page or any sub page) goes into `sitemap.xml` in the repository root, and gets a `<meta name="description">` and an absolute `<link rel="canonical">` in its `<head>`. If a page is renamed or removed, update `sitemap.xml` too. Never delete `googlec6abcc18119706a3.html` (Google's ownership check).
- Pages are plain HTML using `guides/assets/style.css`. They must work at phone width and in dark mode. No build step and no third-party or remote scripts. Our own scripts are fine: the shared animation player `guides/assets/player.js`, and per-page data that `figures.py` generates from the model (e.g. `anim.js`; never edit it by hand). A page must still make sense without JavaScript: every animation sits next to a static picture of the same thing, and players are hidden in print.
- Every guide page (puzzle or technique) has, like `guides/star-square-1/index.html`:
  - a Print button in the crumb line: `<button type="button" class="print-btn" onclick="window.print()">Print</button>`;
  - a contents box right after the opening text: `<nav class="toc-box" id="contents">` with `<h2 id="contents-title">Contents</h2>` and an `<ol class="toc">` linking every section **and every sub-section** (each `<h3>`, in a nested `<ol>` under its section). Every `<h2>` and `<h3>` has an `id`;
  - a `<p class="back"><a href="#contents">↑ Contents</a></p>` at the end of each section **and each sub-section**, so the reader is never more than a screen or two from the contents (Boaz, 2026-12-18).
  - a one-page printable cheat sheet, `cheat-sheet.html` (like `guides/void-cube-pyraminx/cheat-sheet.html`: every sequence with its before → after picture, `body class="cheat"`, checked to print on one A4 page). The guide links it in three places: a "Cheat sheet" button in the crumb line, a `<h2 id="cheat-sheet">` section right after the contents box, and the first line of the contents list (Boaz, 2026-12-18).
  When you add, rename or remove a section or sub-section, update the contents list and the back links. Print styles and page numbers ("Page N of M") come from `style.css`; keep them working.
- Figures' dark-mode colours go in `@media screen and (prefers-color-scheme: dark)` in `figures.py`, never plain `prefers-color-scheme`, so printed figures stay dark-on-white.
- Show what a sequence does with a picture (before and after, drawn from the model), not a table or a list of arrows in words. Humans read pictures; a table of "RD → L, L → LD" is no use to them.
- In every before → after picture, write the moves in the picture, next to the arrow, so the reader sees the sequence and what it does together (Boaz, 2026-12-18). The text can repeat them, but never only the text.
- Pictures of a sequence start from the problem it fixes and end with the pieces in order (before = the bad state, after = the good one), never the other way round.
- In every picture, make the affected pieces stand out so the reader doesn't have to compare frames: a thick outline on the pieces that moved (not on pieces that only rode along with a whole-layer turn), and one other colour (orange) for a piece or pair the reader is tracking.
- Every step of a method opens by saying its target: what the puzzle looks like when the step is done (for example "Goal: all blue pieces in the front layer"). Put it first in the step, before any moves.
- Every goal says, right under it, what **matters** and what **doesn't matter** (a short two-line list), and the goal picture shows the same: e.g. "Doesn't matter: which middle is where; a white edge on top is fine" (Boaz, 2026-12-18).
- No separate "tools" section: introduce each sequence inside the (sub)step that uses it, and write the moves out in full in every recipe line that uses it, never "do the right tool" (Boaz, 2026-12-18).
- Build a layer where the reader sees it: the first layer is built on top, as in a 3x3 beginner method, with the other layer as the store, then the puzzle is turned over for the last layer. If a source builds it at the bottom, turn its sequences over (and mirror them) to fit, and check them on the model (Boaz, 2026-12-18).
- Draw the puzzle the way the reader holds and looks at it. To show a hidden face (e.g. the bottom), say how to turn the puzzle (e.g. over like a steering wheel) and draw that view; never an x-ray or "seen from below" view. If the reader works with the puzzle turned, give the sequences named for that hold, checked on the model (Boaz, 2026-12-18).
- Keep text and messages short. Lead with what to do.
- Every step **and every sub-step** (1a, 1b, ...) that states a goal has its own goal picture. In it, and in every other picture of that (sub)step (tools, cases, examples), the pieces that don't matter yet are grey, so nothing looks more solved than that step makes it (Boaz, 2026-12-17 and 2026-12-18). Only the last step's goal looks solved.
- Before writing any step in detail, lay out the story of the whole solution on the page: for each step, what it starts from, its goal, and whether a parity case can come up there (Boaz, 2026-12-18).
- Writing: short sentences, lead with the answer, plain words, no over-claiming. Use the move notation the page defines.
- Commit with clear messages and push to `main`. The site updates from `main` in about a minute, so check the live page after pushing.
