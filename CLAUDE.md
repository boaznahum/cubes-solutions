# Cube Solutions

Boaz's website of twisty-puzzle solutions (GitHub Pages from `main`): https://boaznahum.github.io/cubes-solutions/guides/

Read `README.md` first (purpose, layout, how to add a puzzle). Then read the README of the puzzle folder you're working on.

## Rules

- The website lives in `guides/`; the root `index.html` only redirects there. Keep other future content (docs, tools) in its own top-level folder.
- One folder per puzzle in `guides/`: `index.html`, `README.md`, `model.py`, `figures.py`, `img/` (with `icon.svg`). The main `guides/index.html` is a menu with one icon + name entry per puzzle (`img/icon.svg`); the root `README.md` has one table row per puzzle.
- Never publish a move sequence that the model hasn't checked. Every sequence on a page goes in that folder's `model.py` `CHECKS` table, and `python3 model.py` must pass before you push.
- Pictures are generated: change `figures.py` and re-run it rather than editing SVGs by hand.
- If the model rests on an assumption about the puzzle (piece shapes, turn angles, which half the slice turns), say so on the page and in the folder README.
- Credit every reference in the opening of the page: each video, web page, book or person a guide is built on is named with a link right under the title, in a `<p class="credit">`. A Sources or Credits section at the end can add detail, but it does not replace the opening credit. Ask Boaz where a method came from if you don't know.
- Every new page (a puzzle page or any sub page) goes into `sitemap.xml` in the repository root, and gets a `<meta name="description">` and an absolute `<link rel="canonical">` in its `<head>`. If a page is renamed or removed, update `sitemap.xml` too. Never delete `googlec6abcc18119706a3.html` (Google's ownership check).
- Pages are plain HTML using `guides/assets/style.css`. They must work at phone width and in dark mode. No build step and no external scripts.
- Writing: short sentences, lead with the answer, plain words, no over-claiming. Use the move notation the page defines.
- Commit with clear messages and push to `main`. The site updates from `main` in about a minute, so check the live page after pushing.
